# 中文维护说明：验证 test_task_checkbox_native_path 的既定行为；断言与产品语义一同维护。
"""Chromium 130 native checkbox path rendered through an independent SVG oracle."""
import pytest
from test_qml_settings_overlay import qapp as qapp


@pytest.mark.parametrize('dark', [True, False])
def test_checked_shape_matches_chromium_native_path(qapp, dark):
    from PySide6.QtCore import QByteArray, QRectF
    from PySide6.QtGui import QColor, QImage, QPainter
    from PySide6.QtQuick import QQuickItem
    from PySide6.QtSvg import QSvgRenderer
    from markdown.inline import TaskCheckbox
    parent = QQuickItem()
    item = TaskCheckbox(parent, QRectF(0, 0, 13, 13), True, dark)
    fill, ink = ('#757575', '#3b3b3b') if dark else ('#d1d1d1', '#ededed')
    # ui/native_theme/native_theme_base.cc:661-673; full rect, 20% vertices,
    # 16% stroke, SkPaint's default butt cap and miter join.
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="13" height="13"><rect width="13" height="13" rx="2" fill="{fill}"/><path d="M2.6 6.5 L5.2 9.1 L10.4 2.6" fill="none" stroke="{ink}" stroke-width="2.08" stroke-linecap="butt" stroke-linejoin="miter"/></svg>'
    images = []
    for render in [item.paint, lambda p: QSvgRenderer(QByteArray(svg.encode())).render(p)]:
        image = QImage(13, 13, QImage.Format_ARGB32)
        image.fill(QColor('white'))
        painter = QPainter(image)
        render(painter)
        painter.end()
        images.append(image)
    assert images[0] == images[1]
