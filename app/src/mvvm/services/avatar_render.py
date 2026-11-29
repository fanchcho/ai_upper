# 中文维护说明：实现 avatar_render 对应的产品渲染或验证职责；边界见下方模块说明。
"""Rasterize Humation layers with their SVG clips and visible overflow.

QtSvg ignores clipPath. Apply the same SVG shapes as alpha masks instead;
the paint canvas comes from the clipped layer bounds, not a visual offset.
"""
import math
import xml.etree.ElementTree as ET

from utils.qt_compat import QtCore, QtGui, QtSvg

SVG = '{http://www.w3.org/2000/svg}'


def rasterize_avatar(svg, size):
    root = ET.fromstring(svg)
    view = [float(v) for v in root.get('viewBox').split()]
    scale = size / view[2]
    defs = root.find(SVG + 'defs')
    clips = {e.get('id'): e for e in defs} if defs is not None else {}
    layers = [e for e in root if e.tag != SVG + 'defs']

    def clip_for(element):
        ref = element.get('clip-path')
        return list(clips[ref[5:-1]]) if ref else None

    def bounds_for(elements):
        group = ET.Element(SVG + 'g', {'id': 'paint-bounds'})
        group.extend(elements)
        document = ET.Element(root.tag, root.attrib)
        document.append(group)
        return QtSvg.QSvgRenderer(ET.tostring(document)).boundsOnElement('paint-bounds')

    bounds = QtCore.QRectF(*view)
    for layer in layers:
        rect = bounds_for([layer])
        clip = clip_for(layer)
        if clip is not None:
            rect = rect.intersected(bounds_for(clip))
        bounds = bounds.united(rect)
    left = math.floor((bounds.x() - view[0]) * scale)
    top = math.floor((bounds.y() - view[1]) * scale)
    right = math.ceil((bounds.right() - view[0]) * scale)
    bottom = math.ceil((bounds.bottom() - view[1]) * scale)
    canvas = [view[0] + left / scale, view[1] + top / scale,
              (right - left) / scale, (bottom - top) / scale]

    def blank():
        image = QtGui.QImage(right - left, bottom - top, QtGui.QImage.Format_ARGB32_Premultiplied)
        image.fill(0)
        return image

    def raster(elements):
        document = ET.Element(root.tag, {'viewBox': ' '.join(map(str, canvas))})
        document.extend(elements)
        image = blank()
        painter = QtGui.QPainter(image)
        QtSvg.QSvgRenderer(ET.tostring(document)).render(
            painter, QtCore.QRectF(0, 0, image.width(), image.height()))
        painter.end()
        return image

    image = blank()
    painter = QtGui.QPainter(image)
    for layer in layers:
        pixels = raster([layer])
        clip = clip_for(layer)
        if clip is not None:
            mask = raster(clip)
            mask_painter = QtGui.QPainter(pixels)
            mask_painter.setCompositionMode(QtGui.QPainter.CompositionMode_DestinationIn)
            mask_painter.drawImage(0, 0, mask)
            mask_painter.end()
        painter.drawImage(0, 0, pixels)
    painter.end()
    return image, left, top
