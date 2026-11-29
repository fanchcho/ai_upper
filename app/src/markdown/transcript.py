# 中文维护说明：实现 transcript 对应的产品渲染或验证职责；边界见下方模块说明。
"""Keep generated message boundaries without changing the Markdown string API."""


class Transcript(str):
    def __new__(cls, text, sections):
        value = super().__new__(cls, text)
        value.sections = tuple(sections)
        return value


def message(role, heading, body):
    text = ('%s\n\n%s' % (heading, body)).rstrip()
    return Transcript(text, [(role, heading[3:] if heading.startswith('## ') else heading, body)])


def join(parts):
    sections = []
    for part in parts:
        sections.extend(getattr(part, 'sections', [(None, '', str(part))]))
    return Transcript('\n\n'.join(parts), sections)
