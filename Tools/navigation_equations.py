"""Render one chapter's numbered displays for a navigation preview.

The caller supplies text after the Manuscript marker and owns visible labels,
anchors and return links. This module emits only native display MathML. Running
it directly cross-checks the edition manifest in memory and writes no book.
"""
from html import escape
import json
import re
import xml.etree.ElementTree as ET

from corpus import ROOT, require, sha
from math_probe import FENCE, MATH, TAG
from physical_mirror_reader import NS, convert_math


def convert(chapter_id, body):
    """Return {local_tag: bare_mathml} in physical reading order."""
    clean = FENCE.sub('\n', body)
    originals = {}
    for match in MATH.finditer(clean):
        tags = TAG.findall(match[0])
        if not tags:
            continue
        require(match[1] and len(tags) == 1, chapter_id+' ambiguous equation '+str(tags))
        label = tags[0]
        require(re.fullmatch(r'\d+[a-z]?', label) and label not in originals,
                chapter_id+' invalid or repeated equation '+label)
        originals[label] = match[1].strip()
    require(list(originals) == TAG.findall(clean), chapter_id+' tag outside a display')
    if not originals:
        return {}
    # Use isolated math nodes. A tag belongs to the navigation, never the glyphs.
    inputs = {k: '$$'+TAG.sub('', s)+'$$' for k,s in originals.items()}
    blocks, count = convert_math('\n'.join(inputs.values()))
    require(count == len(inputs), chapter_id+' numbered display count')
    result = {}
    for label, source in originals.items():
        key = chapter_id+' ('+label+')'
        block = blocks[inputs[label]]
        # Drop the standalone reader's scrolling container before embedding.
        display = re.findall(r'<math\b.*?</math>', block, re.S)
        require(len(display) == 1, key+' display wrapper')
        # Preserve the source in the annotation, including its original tag
        # and notation before math_probe.normalize made any substitutions.
        math, n = re.subn(r'(<annotation encoding="application/x-tex">).*?(</annotation>)',
                          lambda m: m[1]+escape(source, quote=False)+m[2], display[0], flags=re.S)
        root = ET.fromstring(math)
        require(root.tag == NS+'math' and root.get('display') == 'block'
                and all('id' not in e.attrib for e in root.iter()), key+' native display')
        require(n == 1 and root.findtext('.//'+NS+'annotation') == source, key+' annotation')
        require(not TAG.search(math.partition('<annotation')[0]), key+' tag in visible math')
        result[label] = math
    return result


def check():
    manifest = json.loads((ROOT/'Ledger/edition-manifest.json').read_text(encoding='utf-8'))
    total = size = 0
    for ch in manifest['chapters']:
        ident = ch['id']
        raw = (ROOT/ch['path']).read_text(encoding='utf-8')
        body = raw.split('## Manuscript\n', 1)[1]
        require(sha(body.encode()) == ch['sha256'], ident+' manuscript digest')
        equations = convert(ident, body)
        require(list(equations) == ch['tags'], ident+' equation order')
        total += len(equations)
        size += sum(len(s.encode()) for s in equations.values())
        if ident == 'CH08':
            require(equations['25'].partition('<annotation')[0].count('∑') == 2,
                    'CH08 (25) requires both summations')
        if ident == 'CH11':
            require({'66a','67a'} <= equations.keys(), 'CH11 suffixed tags')
    require(total == manifest['totals']['equations'], 'Edition equation count')
    print(len(manifest['chapters']), 'chapters,', total, 'numbered displays,', size, 'MathML bytes')


if __name__ == '__main__':
    check()
