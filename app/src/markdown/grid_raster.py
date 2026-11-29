# 中文维护说明：实现 grid_raster 对应的产品渲染或验证职责；边界见下方模块说明。
"""Device-pixel coverage for a grid in a root or independent scroll layer."""
import math
from utils.qt_compat import QtCore, QtGui


def grid_image(origin, layer, scale, rows, columns, x, y, width, height, color):
    phase_x = math.floor(layer.x()*scale)-layer.x()*scale
    phase_y = math.floor(layer.y()*scale)-layer.y()*scale
    left = (origin.x()+x)*scale+phase_x
    top = (origin.y()+y)*scale+phase_y
    bounds = QtCore.QRect(math.floor(left), math.floor(top),
                         math.ceil(left+width*scale)-math.floor(left),
                         math.ceil(top+height*scale)-math.floor(top))
    image = QtGui.QImage(bounds.size(), QtGui.QImage.Format_ARGB32_Premultiplied)
    image.fill(0)
    painter = QtGui.QPainter(image)
    bands = [QtCore.QRectF(left, (origin.y()+math.floor(row))*scale+phase_y,
                          width*scale, scale) for row in rows]
    bands += [QtCore.QRectF((origin.x()+min(round(col),x+width-1))*scale+phase_x,
                           top, scale, height*scale) for col in columns]
    for band in bands:
        for py in range(math.floor(band.top()), math.ceil(band.bottom())):
            cy = max(0, min(py+1,band.bottom())-max(py,band.top()))
            for px in range(math.floor(band.left()), math.ceil(band.right())):
                cx = max(0, min(px+1,band.right())-max(px,band.left()))
                ink = QtGui.QColor(color)
                ink.setAlphaF(ink.alphaF()*cx*cy)
                painter.fillRect(px-bounds.x(),py-bounds.y(),1,1,ink)
    painter.end()
    image.setDevicePixelRatio(scale)
    return image, bounds
