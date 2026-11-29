# 中文维护说明：验证 test_avatar_render 的既定行为；断言与产品语义一同维护。
"""Humation pop avatars preserve head overflow and mask the body by its SVG shape."""
import base64
from PySide6.QtGui import QImage
from mvvm.services.avatar_render import rasterize_avatar
from mvvm.services.humation import Humation
from test_humation_runtime import qapp as qapp
import pytest


def test_svg_clips_body_but_keeps_head_outside_viewport(qapp):
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48">
      <defs><clipPath id="body"><circle cx="24" cy="24" r="24"/></clipPath>
      <clipPath id="head"><rect x="0" y="-12" width="48" height="36"/></clipPath></defs>
      <g clip-path="url(#body)"><rect width="48" height="64" fill="red"/></g>
      <g clip-path="url(#head)"><rect x="20" y="-8" width="8" height="40" fill="blue"/></g>
    </svg>'''
    image, x, y = rasterize_avatar(svg, 48)
    pixel = lambda px, py: image.pixelColor(px - x, py - y)
    assert pixel(0, 0).alpha() == 0  # QtSvg alone leaves this opaque red.
    assert pixel(24, -5).name() == '#0000ff'  # Outside the nominal 48px image.
    assert pixel(24, 30).name() == '#ff0000'  # Head clip ends at y=24.
    assert y + image.height() == 48  # Body below the circle stays clipped.


@pytest.mark.parametrize('seed', ['analyst', 'designer', 'general', 'reviewer', 'tester', 'writer', 'xiaomajiang'])
def test_pop_avatar_preserves_protrusion_and_clips_lower_corners(qapp, seed):
    renderer = Humation()
    painted = renderer.painted_image(seed, '', True, 48)
    assert renderer.painted_image(seed, '', True, 48) is painted
    image = QImage.fromData(base64.b64decode(painted['source'].split(',', 1)[1]))
    assert not image.isNull()
    x, y = painted['x'], painted['y']
    assert any(image.pixelColor(px, py).alpha() > 0
               for py in range(-y) for px in range(image.width()))
    for px in [0, 1, 46, 47]:
        assert image.pixelColor(px - x, 47 - y).alpha() == 0
