"""Protect the book's mathematics before parsing prose.

Each dictionary key is an entire original dollar-delimited span. Each value
is a single native MathML node, without numbering or layout. The adjoining
chapter ID and the original tag identify a numbered display in the reader.
The command-line census makes no HTML book and requires no network.
"""
from collections import Counter
from html import escape
import json
import re
import xml.etree.ElementTree as ET

from corpus import ROOT, require, sha
from math_probe import FENCE, MATH, TAG
from navigation_equations import convert as numbered
from physical_mirror_reader import NS, convert_math

# The only padded inline span in the edition. Give it a real fraction bar.
RATIO = ' (g+c+1)(t-c)/((g+2c-t+1)(g+2c-t+2))'
STACKED = r'\frac{(g+c+1)(t-c)}{(g+2c-t+1)(g+2c-t+2)}'


def spans(source):
    """Use only the manuscript's inline/display syntax. Fenced code is opaque."""
    body = FENCE.sub('\n',source)
    matches = list(MATH.finditer(body))
    require(sum(4 if m[1] is not None else 2 for m in matches)==body.count('$'),
            'Unmatched dollar before typesetting')
    return matches


def original(match):
    # Display layout whitespace follows the convention of navigation_equations.
    # An opening space *inside* an inline span is part of the original spelling.
    return match[1].strip() if match[1] is not None else match[2]


def prepare(chapter, source, equations=None):
    """All formulas isolated before Markdown. Supply a tag map for a partial chapter."""
    formulae, isolated, inputs = {}, {}, {}
    matches = spans(source)
    if equations is None:
        equations = numbered(chapter,source)
    for m in matches:
        raw = original(m)
        if m[0] in formulae or m[0] in inputs:
            continue
        tag = TAG.findall(raw)
        if tag:
            require(m[1] and len(tag)==1, chapter+' unexpected tag')
            formulae[m[0]] = equations[tag[0]]
        else:
            adapted = '$'+STACKED+'$' if chapter=='CH19' and raw==RATIO else m[0]
            inputs[m[0]] = adapted
            isolated.setdefault(adapted,None)

    if isolated:
        converted, count = convert_math('\n'.join(isolated))
        require(count==len(isolated), chapter+' isolated count')
        for token,key in inputs.items():
            nodes = re.findall(r'<math\b.*?</math>',converted[key],re.S)
            require(len(nodes)==1,chapter+' invalid math wrapper')
            # The annotation records the source before any TeX dialect adaptation.
            raw = original(MATH.fullmatch(token))
            value,n = re.subn(r'(<annotation encoding="application/x-tex">).*?(</annotation>)',
                              lambda m:m[1]+escape(raw,quote=False)+m[2],nodes[0],flags=re.S)
            require(n==1,chapter+' invalid annotation count')
            formulae[token] = value

    for token,value in formulae.items():
        m = MATH.fullmatch(token)
        check_math(chapter,m,value)
    return formulae


def check_math(chapter,m,value):
    raw = original(m)
    flag = chapter+' '+raw[:75]
    root = ET.fromstring(value)
    nodes = root.findall('.//'+NS+'annotation')
    mode = 'block' if m[1] is not None else 'inline'
    require(root.tag==NS+'math' and root.get('display')==mode and
            root.find('.//'+NS+'merror') is None, 'Invalid native math '+flag)
    require(len(nodes)==1 and nodes[0].get('encoding')=='application/x-tex'
            and nodes[0].text==raw, 'Source mismatch '+flag)
    require(all('id' not in e.attrib for e in root.iter()), 'Nested identifier '+flag)
    visible = value.partition('<annotation')[0]
    require(not TAG.search(visible),'Tag in math '+flag)
    for cmd,symbol in [('sum','∑'),('prod','∏'),('int','∫')]:
        require(visible.count(symbol)>=len(re.findall(r'\\'+cmd+r'(?![a-zA-Z])',raw)),
                'Missing operator '+flag)


def census():
    manifest = json.loads((ROOT/'Ledger/edition-manifest.json').read_text())
    totals = Counter()
    for ch in manifest['chapters']:
        ident = ch['id']
        source = (ROOT/ch['path']).read_text().split('## Manuscript\n',1)[1]
        require(sha(source.encode())==ch['sha256'],ident+' manifest is stale')
        equations = numbered(ident,source)
        require(list(equations)==ch['tags'],ident+' wrong equation order')
        table = prepare(ident,source,equations)
        matches = spans(source)
        require(set(table)=={m[0] for m in matches},ident+' missing span')
        for m in matches:
            totals['displays' if m[1] else 'inline'] += 1
            if m[2] and m[2]!=m[2].strip():
                require(ident=='CH19' and m[2]==RATIO,ident+' new padded inline span')
                totals['padded'] += 1
        totals['tagged'] += len(equations)
        print(ident,len(matches),'expressions,',len(equations),'external labels',flush=True)
    require(totals['tagged']==manifest['totals']['equations'],'Equation total')
    require(totals['padded']==1,'Check the Chapter 19 ratio')
    print('PASS |',dict(totals),totals['inline']+totals['displays'],'source occurrences')


if __name__=='__main__':
    census()
