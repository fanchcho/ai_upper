import QtQuick

// 软件光栅投影：Canvas 上生成覆盖率 mask，三个 box pass 计算 Gaussian 近似，
// 最后应用阴影颜色。避免原生 shadowBlur 提前量化颜色并截断尾部。
//
// 画法：把卡片自身的圆角矩形从画布里挖掉（evenodd 裁剪），只画「卡片外」那一圈，
// 否则半透明阴影会叠在卡面上把它压暗。
//
// 默认参数取自原版 tokens.css 的 `--shadow`：浅色 `0 6px 24px rgba(0,0,0,.12)`（:82）、
// 深色 `0 8px 30px rgba(0,0,0,.5)`（:149）。颜色用 Theme.shadow（Theme.qml:67 已按深浅
// 取 0.12 / 0.50），blur / offsetY 在这里按深浅分别取。
Item {
    id: root

    // 被投影的卡片：位置、尺寸、圆角全部跟着它走（同一父级坐标系）。
    property Item target: null
    // 目标不可见时不能继续画影子：Canvas 不会随 target.visible 自动隐藏，
    // 否则空态（composer.visible=false）会在页面底部留下一个 780×146 的灰色幻影。
    visible: target !== null && target.visible
    property real radius: target && target.radius !== undefined ? target.radius : Theme.radiusLg
    property color color: Theme.shadow
    property real blur: Theme.dark ? 30 : 24
    property real offsetY: Theme.dark ? 8 : 6
    // CSS blur radius maps to sigma=blur/2. Keep the three-sigma support
    // plus the offset on either side; a fixed 38px canvas cuts dark tails.
    property real pad: Math.ceil(1.5 * blur + Math.abs(offsetY))

    x: target ? Math.floor((target.x - pad) * deviceScale) / deviceScale : 0
    y: target ? Math.floor((target.y - pad) * deviceScale) / deviceScale : 0
    width: target ? Math.ceil((target.width + 2 * pad) * deviceScale) / deviceScale : 0
    height: target ? Math.ceil((target.height + 2 * pad) * deviceScale) / deviceScale : 0

    onXChanged: canvas.requestPaint()
    onYChanged: canvas.requestPaint()
    onDeviceScaleChanged: canvas.requestPaint()
    onWidthChanged: canvas.requestPaint()
    onHeightChanged: canvas.requestPaint()
    onRadiusChanged: canvas.requestPaint()
    onColorChanged: canvas.requestPaint()
    onBlurChanged: canvas.requestPaint()
    onOffsetYChanged: canvas.requestPaint()
    Connections {
        target: Theme
        function onDarkChanged() { canvas.requestPaint() }
    }

    // A fractional device-pixel texture extent resamples the entire mask.
    // Keep the backing extent integral and filter in physical pixels.
    readonly property real deviceScale: Screen.devicePixelRatio

    Canvas {
        id: canvas
        anchors.fill: parent
        onPaint: {
            var ctx = getContext("2d")
            ctx.reset()
            ctx.scale(1 / root.deviceScale, 1 / root.deviceScale)
            var scale = root.deviceScale
            var width = Math.ceil(canvas.width * scale), height = Math.ceil(canvas.height * scale)
            var pad = root.pad * scale
            var box = { x: Math.round(Math.round(root.target.x) * scale) - root.x * scale,
                        y: Math.round(Math.round(root.target.y) * scale) - root.y * scale,
                        w: Math.round((Math.round(root.target.x) + root.target.width) * scale) - Math.round(Math.round(root.target.x) * scale),
                        h: Math.round((Math.round(root.target.y) + root.target.height) * scale) - Math.round(Math.round(root.target.y) * scale), r: root.radius * scale }
            function ringPath(c) {
                // 圆角矩形（arcTo 顺序：右上 → 右下 → 左下 → 左上）
                c.moveTo(box.x + box.r, box.y)
                c.arcTo(box.x + box.w, box.y, box.x + box.w, box.y + box.h, box.r)
                c.arcTo(box.x + box.w, box.y + box.h, box.x, box.y + box.h, box.r)
                c.arcTo(box.x, box.y + box.h, box.x, box.y, box.r)
                c.arcTo(box.x, box.y, box.x + box.w, box.y, box.r)
                c.closePath()
            }
            // Build an opaque mask first, then blur its coverage. Keeping
            // coverage and shadow colour separate avoids Canvas shadowBlur's
            // exponential filter and its early 8-bit colour quantization.
            var actualWidth = Math.ceil(width), actualHeight = Math.ceil(height)
            var window = Math.max(1, Math.floor(root.blur * scale / 2 * 3 * Math.sqrt(2 * Math.PI) / 4 + 0.5))
            var sizes = [window, window, window % 2 ? window : window + 1]
            var support = (sizes[0] + sizes[1] + sizes[2] - 3) / 2
            // Beyond the finite filter support, straight edges repeat exactly.
            // Compute one centre pixel and stretch only that constant region.
            var minimum = 2 * Math.ceil(pad + box.r + support + Math.abs(root.offsetY * scale) + 2) + 1
            var w = Math.min(actualWidth, minimum), h = Math.min(actualHeight, minimum)
            var stretchX = actualWidth - w, stretchY = actualHeight - h
            var centreX = Math.floor(w / 2), centreY = Math.floor(h / 2)
            var maskWidth = box.w - stretchX, maskHeight = box.h - stretchY
            var values = new Float64Array(w * h)
            for (var yy = 0; yy < h; ++yy) {
                for (var xx = 0; xx < w; ++xx) {
                    var x = xx + .5 - box.x, y = yy + .5 - box.y - root.offsetY * scale
                    if (x >= 0 && x < maskWidth && y >= 0 && y < maskHeight) {
                        var dx = Math.max(box.r - x, x - (maskWidth - box.r), 0)
                        var dy = Math.max(box.r - y, y - (maskHeight - box.r), 0)
                        values[yy * w + xx] = dx * dx + dy * dy <= box.r * box.r ? 255 : 0
                    }
                }
            }
            var i

            // Three box passes approximate the Gaussian with Skia's window
            // plan. Even windows alternate their centres; round only after
            // all three passes in each dimension, preserving low alpha tails.
            function pass(input, size, horizontal, shift) {
                var output = new Float64Array(input.length)
                var length = horizontal ? w : h
                var count = horizontal ? h : w
                var left = Math.floor((size - 1) / 2) + shift
                var right = size - left - 1
                for (var row = 0; row < count; ++row) {
                    var sum = 0
                    var stride = horizontal ? 1 : w
                    var base = horizontal ? row * w : row
                    for (var pos = 0; pos <= right && pos < length; ++pos)
                        sum += input[base + pos * stride]
                    for (var col = 0; col < length; ++col) {
                        output[base + col * stride] = sum / size
                        if (col - left >= 0)
                            sum -= input[base + (col - left) * stride]
                        if (col + right + 1 < length)
                            sum += input[base + (col + right + 1) * stride]
                    }
                }
                return output
            }
            for (var axis = 0; axis < 2; ++axis) {
                for (var stage = 0; stage < 3; ++stage)
                    values = pass(values, sizes[stage], axis === 0,
                                  window % 2 === 0 && stage === 1 ? 1 : 0)
                for (i = 0; i < values.length; ++i)
                    values[i] = Math.floor(values[i] + 0.5)
            }
            var alpha = Math.round(root.color.a * 255)
            for (i = 0; i < values.length; ++i)
                values[i] = Math.floor((values[i] * alpha + 127) / 255)
            ctx.clearRect(0, 0, width, height)
            ctx.beginPath()
            ctx.rect(0, 0, width, height)
            ringPath(ctx)
            ctx.clip("evenodd")
            for (yy = 0; yy < h; ++yy) {
                var start = 0, previous = values[yy*w]
                for (xx = 1; xx <= w; ++xx) {
                    var current = xx < w ? values[yy*w+xx] : -1
                    if (current !== previous) {
                        if (previous > 0) {
                            ctx.fillStyle = Qt.rgba(root.color.r,root.color.g,root.color.b,previous/255)
                            var x1 = start + (start > centreX ? stretchX : 0)
                            var x2 = xx + (xx > centreX ? stretchX : 0)
                            var y1 = yy + (yy > centreY ? stretchY : 0)
                            ctx.fillRect(x1,y1,x2-x1,yy === centreY ? 1+stretchY : 1)
                        }
                        start=xx;previous=current
                    }
                }
            }
        }
    }
}
