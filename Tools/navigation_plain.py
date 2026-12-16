"""Verbatim plain-English entries for the navigation preview.

Resolve the audited line within its own result, reading only the Manuscript
body. Strip source link destinations but leave their labels, emphasis and
math for the reader's internal link and MathML passes.
"""
from functools import lru_cache
import re

from corpus import require
from math_probe import MATH


@lru_cache(maxsize=1)
def _lines(body):
    return body.split('\n')


def extract(body, chapter_record, metadata):
    """Return one plain-English summary, without the opening label."""
    key = metadata['id']
    lines = _lines(body)
    base = int(chapter_record['first_line'])
    start = int(metadata['line']) - base
    line = int(metadata['plain']) - base
    require(key.startswith(chapter_record['id']+'.') and
            metadata['chapter'] == chapter_record['path'] and
            0 <= start < line < len(lines) and
            lines[start].startswith('### '+key+' · ') and
            not any(s.startswith('### CH') for s in lines[start+1:line]),
            key+' plain-English locator outside result')
    marker = '**In plain English.** '
    require(lines[line].startswith(marker) and
            (line+1 == len(lines) or not lines[line+1].strip()),
            key+' review plain-English paragraph boundary')
    text = lines[line][len(marker):]
    # Replace links only outside mathematics. Interval notation and other
    # square brackets inside an expression must reach the renderer intact.
    parts = []
    pos = 0
    for hit in MATH.finditer(text):
        parts.extend((_label(text[pos:hit.start()],key), hit[0]))
        pos = hit.end()
    parts.append(_label(text[pos:],key))
    return ''.join(parts)


def _label(text, key):
    clean = re.sub(r'\[([^][\n]+)\]\([^)\n]+\)', r'\1', text)
    require(not any(t in clean for t in ('../', '.md', '](', '://', '$', '<', chr(96))),
            key+' unexpected markup in plain-English summary')
    return clean
