# 中文维护说明：模块职责 — Bundled original Humation 1.0.3, evaluated by Qt (no Node at runtime).
"""Bundled original Humation 1.0.3, evaluated by Qt (no Node at runtime)."""
import base64
import json
from pathlib import Path
from urllib.parse import quote, unquote
from utils.paths import assets_root


class Humation:
    def __init__(self):
        from utils.qt_compat import QtQml

        self.engine = QtQml.QJSEngine()
        path = assets_root() / 'humation' / 'runtime.js'
        if not path.exists(): path = Path(__file__).resolve().parents[3] / 'assets/humation/runtime.js'
        source = path.read_text(encoding='utf-8')
        result = self.engine.evaluate('var globalThis = this; Array.prototype.flatMap = function(f) { return [].concat.apply([], this.map(f)); };\n' + source)
        if result.isError(): raise ValueError(result.toString())
        self.cache = {}
        self.painted_cache = {}

    def image(self, seed, spec, pop):
        key = (seed, spec, pop)
        if key not in self.cache:
            try: parsed = json.loads(spec) if spec else None
            except ValueError: parsed = None
            result = self.engine.evaluate('renderHumation(' + json.dumps(seed) + ',' + json.dumps(parsed) + ',' + str(pop).lower() + ')')
            if result.isError(): raise ValueError(result.toString())
            self.cache[key] = 'data:image/svg+xml,' + quote(result.toString())
        return self.cache[key]

    def painted_image(self, seed, spec, pop, size):
        from utils.qt_compat import QtCore
        from mvvm.services.avatar_render import rasterize_avatar

        key = (seed, spec, pop, size)
        if key not in self.painted_cache:
            svg = unquote(self.image(seed, spec, pop).split(',', 1)[1])
            image, x, y = rasterize_avatar(svg, size)
            buffer = QtCore.QBuffer()
            buffer.open(QtCore.QIODevice.WriteOnly)
            image.save(buffer, 'PNG')
            self.painted_cache[key] = {
                'source': 'data:image/png;base64,' + base64.b64encode(bytes(buffer.data())).decode('ascii'),
                'x': x, 'y': y, 'width': image.width(), 'height': image.height(),
            }
        return self.painted_cache[key]
