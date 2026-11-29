"""Font-unit sizing keeps fractional CSS boxes and their selectable text."""
import pytest
from utils.qt_compat import QtGui
from markdown.document import INLINE_CODE_PROPERTY
from markdown.inline import prepare_inline_boxes


@pytest.mark.parametrize('text,width', [('README.md',73.984375), ('src/',39.546875), ('package.json',94.640625)])
def test_code_font_units_keep_css_width_and_selection(qapp, text, width):
    document = QtGui.QTextDocument()
    document.setDocumentMargin(0)
    cursor = QtGui.QTextCursor(document)
    fmt = QtGui.QTextCharFormat()
    fmt.setFont(QtGui.QFont('DejaVu Sans Mono'))
    fmt.setProperty(INLINE_CODE_PROPERTY,11.44)
    cursor.insertText('\u2002'+text+'\u2002',fmt)
    prepare_inline_boxes(document)
    document.size()
    assert document.begin().layout().lineAt(0).naturalTextWidth() == width
    cursor.select(QtGui.QTextCursor.Document)
    assert cursor.selectedText() == '\u2002'+text+'\u2002'


@pytest.fixture(scope='module')
def qapp():
    return QtGui.QGuiApplication.instance() or QtGui.QGuiApplication([])
