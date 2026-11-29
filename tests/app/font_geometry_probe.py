"""记录各 Qt 后端的固定字体和表格度量；诊断不替代任何测试断言。"""
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'app' / 'src'))
from PySide6 import QtCore, QtGui
from pinned_fonts import install
from markdown.document import render_markdown
from markdown.inline import browser_font_metrics
from markdown.table_rows import prepare_table_rows


def measure():
    _app = QtGui.QGuiApplication([])
    install()
    font = QtGui.QFont('DejaVu Sans')
    font.setPixelSize(14)
    raw = QtGui.QRawFont.fromFont(font)
    result = {'platform': sys.platform, 'qt': QtCore.qVersion(),
              'font': raw.familyName(),
              'head_sha256': hashlib.sha256(bytes(raw.fontTable('head'))).hexdigest(),
              'table_sha256': {tag: hashlib.sha256(bytes(raw.fontTable(tag))).hexdigest()
                               for tag in ('hhea', 'hmtx', 'glyf', 'loca')},
              'raw_metrics': [raw.ascent(), raw.descent(), raw.xHeight()],
              'metrics': {str(d): browser_font_metrics(font, d) for d in (1, 1.25, 1.5)}}
    doc = QtGui.QTextDocument()
    render_markdown(doc, '| A | B |\n| --- | --- |\n| one | two |', content_width=300)
    doc.setTextWidth(300)
    prepare_table_rows(doc, 1)
    rows = []
    for row in doc._fractional_cells[0]:
        cells = []
        for cell in row:
            modes = {}
            for design in (False, True):
                cell.setUseDesignMetrics(design)
                option = cell.defaultTextOption()
                option.setWrapMode(QtGui.QTextOption.NoWrap)
                cell.setDefaultTextOption(option)
                cell.documentLayout().documentSize()
                block = cell.begin()
                line = block.layout().lineAt(0)
                modes[str(design)] = line.horizontalAdvance()
            cells.append({'text': cell.toPlainText(), 'width': cell.textWidth(), 'advance': modes})
        rows.append(cells)
    result['cells'] = rows
    text = json.dumps(result, ensure_ascii=True, sort_keys=True)
    print(text)
    # 公开日志 API 没权限时仍可通过运行页注解获得原始度量。
    print('::notice title=font-geometry-probe::' + text.replace('%', '%25'))


if __name__ == '__main__':
    measure()
