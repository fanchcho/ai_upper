# 中文维护说明：验证 test_grid_layer_raster 的既定行为；断言与产品语义一同维护。
"""Chromium default layer selection and device coverage across three DPRs."""
import pytest
from utils.qt_compat import QtCore, QtGui

@pytest.mark.parametrize('theme', ['dark', 'light'])
@pytest.mark.parametrize('scale,expected', [
    (1, [86,121,155,190,224]),
    (1.25, [108,151,194,238,280]),
    (1.5, [129,181,232,285,336]),
])
def test_grid_physical_coverage_preserves_reference_rows(theme, scale, expected):
    from markdown.grid_raster import grid_image
    layer = QtCore.QPointF(356,43) if scale >= 1.5 else QtCore.QPointF()
    rows = [305.984375,340.421875,374.859375,409.296875,443.734375]
    color = QtGui.QColor('#2f2f33' if theme == 'dark' else '#e6e6ea')
    image, bounds = grid_image(QtCore.QPointF(488,-219), layer, scale,
        rows, [0,115.640625,162.65625,300.671875], 0,305,300.671875,139,color)
    for logical, target in zip(rows, expected):
        center = round((logical-219)*scale)
        samples = [(y,image.pixelColor(round(590.4*scale)-bounds.x(), y-bounds.y()).alpha())
                   for y in range(center-3,center+4) if 0 <= y-bounds.y() < image.height()]
        assert max(samples,key=lambda v:v[1])[0] == target
    # Changing scroll position by a device pixel translates the same coverage;
    # this must not be a list of page-specific row coordinates.
    moved, mb = grid_image(QtCore.QPointF(488,-219-1/scale),layer,scale,
        rows,[0,115.640625,162.65625,300.671875],0,305,300.671875,139,color)
    assert mb.y() == bounds.y()-1
    assert moved == image
