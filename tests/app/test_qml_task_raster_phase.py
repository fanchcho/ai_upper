# 中文维护说明：验证 test_qml_task_raster_phase 的既定行为；断言与产品语义一同维护。
"""NativeTheme snaps the CSS control rect before the canvas transform."""
import pytest
from utils.qt_compat import QtCore, QtGui, QtQuick
from markdown.inline import TaskCheckbox, browser_font_metrics


@pytest.fixture(scope='module')
def qapp():
    return QtGui.QGuiApplication.instance() or QtGui.QGuiApplication([])


@pytest.mark.parametrize('scale', [1,2])
@pytest.mark.parametrize('phase', [0,.5,1])
def test_checkbox_snaps_css_phase_before_scale(qapp, scale, phase):
    parent = QtQuick.QQuickItem()
    item = TaskCheckbox(parent, QtCore.QRectF(0,0,13,13),True,False)
    image = QtGui.QImage(40*scale,40*scale,QtGui.QImage.Format_ARGB32)
    image.fill(QtCore.Qt.white)
    painter=QtGui.QPainter(image)
    painter.scale(scale,scale);painter.translate(phase,phase)
    item.paint(painter);painter.end()
    coords=[(x,y) for y in range(image.height()) for x in range(image.width())
            if 255-image.pixelColor(x,y).red() >=2]
    lo=0 if phase==0 else scale
    assert [min(x for x,y in coords),min(y for x,y in coords),max(x for x,y in coords)+1,max(y for x,y in coords)+1] == [lo,lo,lo+13*scale,lo+13*scale]


@pytest.mark.parametrize('dpi', [1,1.25,1.5])
def test_font_metrics_follow_linux_subpixel_descent_rule(qapp,dpi):
    font=QtGui.QFont('DejaVu Sans');font.setPixelSize(14)
    ascent,descent,xheight=browser_font_metrics(font,dpi)
    assert (ascent,descent)==((13,3) if dpi==1 else (12,4))
    assert xheight==(8 if dpi==1 else 7.65625)
