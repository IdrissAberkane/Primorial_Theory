"""Create the seven-result Physical mirrors reading copy outside the manuscript.

Usage: python3 -B Tools/physical_mirror_reader.py /tmp/Physical_Mirrors.html
Requires Pandoc at build time. The resulting HTML has no runtime dependencies.
"""
import argparse
from html import escape
import json
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET

from math_probe import FENCE, MATH, PANDOC, normalize

ROOT = Path(__file__).resolve().parents[1]
CONTENTS = {
    'CH02.LEM005': ('DIA.L09', 'The polar pincer'),
    'CH02.THM006': ('DIA.L10', 'Consecutive launches'),
    'CH02.PROP003': ('DIA.L12', 'The cost of a phase shift'),
    'CH03.PROP005': ('DIA.L22', 'The return to 31'),
    'CH03.THM006': ('DIA.L23', 'One family for each odd integer'),
    'CH07.PROP006': ('DIA.L24', 'Counting mirror histories'),
    'CH15.PROP009': ('DIA.L31', 'The weight of a colour'),
}
REF = re.compile(r'\b(?:CH\d\d\.[A-Z]+\d{3}|DIA\.L\d\d)\b')
NS = '{http://www.w3.org/1998/Math/MathML}'
CODE = chr(96)*3
INTRO = r"""The physical coordinate $x$ is a positive odd integer. Its colour records the residue of $x$ modulo three. In order, $0,1,2$ give B, C and A. The two horizontal actions, collectively called $X$, are
$$
 A(x)=\frac{2x-1}{3}\quad (x\equiv2\bmod3),\qquad
 C(x)=\frac{4x-1}{3}\quad (x\equiv1\bmod3).
$$
Every colour admits the vertical move $V(x)=4x+1$, which advances the residue by one. At a B site this is the only ACV move. The two binary maps are $S(x)=2x+1$ and $G(x)=2x-1$.

Read a word from left to right. Thus $VA$ sends $1$ to $5$ and then to $3$. A reduced address from $1$ omits the loop $C(1)=1$. We keep that loop when counting legal launch positions. In chapters that use $u=(x+1)/2$, the three maps become $2u/3$, $(4u-1)/3$ and $4u-1$ in the order $A,C,V$."""


def require(ok, message):
    if not ok:
        raise ValueError(message)


def excerpt(key):
    chapter = (ROOT / 'Chapters' / (key[:4]+'.md')).read_text().split('## Manuscript\n', 1)[1]
    starts = re.split(r'^### '+re.escape(key)+r' · ', chapter, flags=re.M)
    require(len(starts) == 2, 'Expected one manuscript heading for '+key)
    text = re.split(r'^(?:#{1,6} |<a id=)', starts[1], maxsplit=1, flags=re.M)[0]
    title, body = text.strip().split('\n', 1)
    return title, body.strip()


def convert_math(source):
    """Use a JSON math node for each expression to avoid Markdown delimiter ambiguities."""
    source = FENCE.sub('', source)
    matches = list(MATH.finditer(source))
    require(source.count('$') == sum(m[0].count('$') for m in matches), 'Unmatched dollar sign')
    api = json.loads(subprocess.check_output(
        ['pandoc', '-f', 'markdown', '-t', 'json'], input=b''))['pandoc-api-version']
    blocks = []
    for m in matches:
        mode = 'DisplayMath' if m[1] else 'InlineMath'
        tex = normalize((m[1] or m[2]).strip())
        blocks.append({'t':'Para', 'c':[{'t':'Math', 'c':[{'t':mode}, tex]}]})
    request = {'pandoc-api-version':api, 'meta':{}, 'blocks':blocks}
    proc = subprocess.run(PANDOC, input=json.dumps(request), text=True, capture_output=True, check=True)
    elements = re.findall(r'<p>(.*?)</p>', proc.stdout, re.S)
    require(len(elements) == len(matches), 'Unexpected MathML count')
    result = {}
    for m, block, rendered in zip(matches, blocks, elements):
        tex = block['c'][0]['c'][1]
        node = ET.fromstring(rendered)
        ann = node.find('.//'+NS+'annotation')
        require(node.tag == NS+'math' and node.find('.//'+NS+'merror') is None
                and ann is not None and ann.text == tex, 'MathML conversion failed for '+tex)
        visible = rendered.partition('<annotation')[0]
        for op, glyph in [('sum', '∑'), ('prod', '∏'), ('int', '∫')]:
            require(visible.count(glyph) >= len(re.findall(r'\\'+op+r'(?![a-zA-Z])', tex)), tex)
        if m[1]:
            style = 'eq key' if r'\boxed' in tex else 'eq'
            rendered = (f'<div class="{style}"><div class="scroll" tabindex="0" '
                        f'aria-label="Displayed formula">{rendered}</div></div>')
        result[m[0]] = rendered
    return result, len(matches)


def link(anchor, title):
    return f'<a href="#{anchor}">{escape(title)}</a>'


def text(value):
    """Parse only the emphasis, source references and local links used in these extracts."""
    value = escape(value, quote=False)
    value = re.sub(r'\[([^]]+)\]\(\.\./[^)]+\)', r'\1', value)
    value = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', value)
    value = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', value)
    value = re.sub(chr(96)+r'([^'+chr(96)+r']+)'+chr(96), r'<code>\1</code>', value)
    return REF.sub(lambda m:link(m[0], m[0]), value)


def inline(value, formulas):
    pieces = []
    pos = 0
    for m in MATH.finditer(value):
        pieces.extend((text(value[pos:m.start()]), formulas[m[0]]))
        pos = m.end()
    pieces.append(text(value[pos:]))
    return ''.join(pieces)


def prose(block, formulas):
    cls = ('inputs' if block.startswith('**Inputs.') else
           'plain' if block.startswith('**In plain English.') else '')
    return ''.join(formulas[part] if part.startswith('$$') else
                   f'<p class="{cls}">{inline(part.strip(), formulas)}</p>'
                   for part in re.split(r'(\$\$.*?\$\$)', block, flags=re.S) if part.strip())


def figure(key, image, caption, record, formulas):
    alt, path = re.fullmatch(r'!\[(.*?)\]\(\.\./(Figures/Original/CH\d\d-\d+[a-z]?\.svg)\)', image).groups()
    require(record['figures'] == [path], 'Figure mismatch for '+key)
    svg = (ROOT / path).read_text().strip()
    root = ET.fromstring(svg)
    require(all(root.find('{http://www.w3.org/2000/svg}'+tag) is not None
                for tag in ('title','desc')), 'Missing SVG description for '+key)
    label = re.match(r'\*+Figure (\d+\.\d+[a-z]?)\.', caption)[1]
    return (f'<figure id="fig-{key}"><div class="scroll" tabindex="0" aria-label="{escape(alt)}">'
            f'{svg}</div><figcaption>{inline(caption, formulas)}</figcaption></figure>'), label


def article(key, title, body, record, formulas, lean, seen):
    require(title == record['title'] and CONTENTS[key][0] in record['sources'],
            'Title or source mismatch for '+key)
    require(record['status'] == 'proved' and record['lean_status'] == 'partial',
            'Check proof status for '+key)
    parts = [f'<article id="{key}"><div class="byline">{link(key,key)}'
             f'{link("fig-"+key,"View figure ↓")}</div><h2>{inline(title, formulas)}</h2>']
    blocks = re.split(r'\n\s*\n', body)
    i = 0
    label = None
    while i < len(blocks):
        b = blocks[i].strip()
        i += 1
        if b.startswith('!['):
            item, label = figure(key, b, blocks[i].strip(), record, formulas)
            parts.append(item)
            i += 1
        elif b.startswith('**Lean.**'):
            snippets = []
            while i < len(blocks) and blocks[i].startswith(CODE+'lean'):
                code = blocks[i].split('\n',1)[1].removesuffix('\n'+CODE)
                require(code in lean and code not in seen, 'Unmatched Lean excerpt for '+key)
                seen.add(code)
                snippets.append('<pre tabindex="0"><code>'+escape(code)+'</code></pre>')
                i += 1
            require(snippets, 'Missing Lean excerpts for '+key)
            parts.append('<details><summary>Lean 4.36.0 · Checked excerpts</summary>'
                         '<p class="formal">Std &nbsp; / &nbsp; Primorial.PhysicalMirrors</p>'
                         f'<p class="formal">{inline(b, formulas)}</p>'+''.join(snippets)+'</details>')
        else:
            require(not b.startswith((CODE, '|', '<')), 'Unknown block '+b[:60])
            parts.append(prose(b, formulas))
    parts.append('<a href="#contents" class="back">Contents ↑</a></article>')
    output = '\n'.join(parts)
    for marker in ('<strong>Proof.</strong>', '<strong>Statement.</strong>', '<strong>Worked example.</strong>',
                   '<figure ', 'class="plain"', '<details>', '∎'):
        require(output.count(marker) == 1, 'Check '+marker+' in '+key)
    return output, label


HEAD = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>Physical mirrors · Primorial Theory</title><style>"""
MAST = """
article h2 {font-size:clamp(1.7rem,2.85vw,2.45rem)}
.eq {grid-template-columns:minmax(0,1fr); gap:0}
.device .pair {display:flex; align-items:center; justify-content:center; margin-bottom:.85rem}
.device .pair::before {content:""; order:1; width:27px; height:1px; background:var(--grey)}
.pair span {width:85px; aspect-ratio:1; display:grid; place-items:center; border-radius:50%;
            background:var(--teal); color:white; font:normal 2.4rem/1 var(--body)}
.pair span:last-child {order:2; background:var(--rust)}
nav a:hover {color:var(--rust)}
nav .sect {grid-template-columns:1.75rem minmax(0,1fr)}
.refs a {overflow-wrap:anywhere}
article .back {text-align:right}
@media (max-width:900px){.pair span {width:61px; font-size:1.85rem}}
@media (max-width:620px){.byline {gap:.6rem; flex-wrap:wrap}}
@media (max-width:900px) and (hover:none){.device {display:none}.mast {display:block}}
@media screen {figure svg {min-width:660px}
 p:has(math) {overflow-x:auto; padding-block:.28em; margin-block:.65rem}
 p.plain {padding-block:1.15rem; margin-block:1.3rem}}
</style></head>
<body id="top"><a href="#notation" class="skip">Skip to the text</a><div class="wrap">
<header><div class="top"><a href="#contents">Primorial Theory</a><span>Chapters 2, 3, 7 and 15</span></div>
<div class="mast"><div><div class="label">Reading copy &nbsp; · &nbsp; 15 December 2026</div>
<h1>Physical mirrors</h1>
<p>Start at 121. One path lands at 31, the other at 63. What keeps the two paths paired? How do their counterparts divide up the positive odd integers?</p>
<div class="jump"><a href="#notation">Start reading &nbsp; ↓</a><a href="#CH02.THM006">The alternating palindrome</a>
<a href="#CH15.PROP009">Colour weights</a></div></div>
<div class="device" aria-hidden="true"><div class="pair"><span>31</span><span>63</span></div>The two landings from 121</div>
</div></header>
<div class="shelf"><nav id="contents" aria-label="Contents"><div class="eyebrow">Contents</div>
<a class="sect" href="#notation"><b>•</b><span>Notation</span></a>"""
NAV_END = """<div class="minor"><a href="#evidence">Figures and checks</a>
<a href="#references">References</a><a href="#top">Return to top ↑</a></div>
</nav><main><section id="notation"><div class="label">Reading the paths</div><h2>Notation</h2>"""


def render():
    claims = {r['id']:r for r in json.loads((ROOT / 'Ledger/claims.json').read_text())}
    sources = json.loads((ROOT / 'Ledger/source-results.json').read_text())
    lean = (ROOT / 'Lean/Checked/PhysicalMirrors.lean').read_text()
    report = (ROOT / 'Lean/PhysicalMirrors.md').read_text()
    require('4.36.0' in report and 'import Std' in lean and 'namespace Primorial.PhysicalMirrors' in lean,
            'Check Lean version or context')
    entries = {key:excerpt(key) for key in CONTENTS}
    source = '\n\n'.join([INTRO]+[title+'\n\n'+body for title, body in entries.values()])
    refs = sorted(set(REF.findall(FENCE.sub('', source))) - set(entries))
    titles = {k:(claims if k.startswith('CH') else sources)[k]['title'] for k in refs}
    formulas, count = convert_math(source+'\n\n'+'\n\n'.join(titles.values()))
    out = [HEAD, (ROOT / 'Tools/ch27_reader.css').read_text(), MAST]
    for i, (k, (_, name)) in enumerate(CONTENTS.items(),1):
        out.append(f'<a class="sect" href="#{k}"><b>{i:02}</b><span>{escape(name)}</span></a>')
    out.append(NAV_END)
    out.extend(prose(b, formulas) for b in INTRO.split('\n\n'))
    out.append('</section>')
    figures = {}
    seen = set()
    for key, (title, body) in entries.items():
        html, label = article(key, title, body, claims[key], formulas, lean, seen)
        out.append(html)
        figures[key] = label
    out.append('<section id="evidence"><div class="label">Reading copy</div>'
               '<h2>Figures and checks</h2><ul class="refs">')
    for key, label in figures.items():
        out.append(f'<li><span>Figure {label}</span>{link("fig-"+key, CONTENTS[key][1])}</li>')
    out.append('</ul><h4>What the Lean excerpts check</h4>'
               f'<p>The seven proofs include {len(seen)} excerpts from the unit '
               '<code>Primorial.PhysicalMirrors</code>. Each expandable block identifies the steps '
               'checked with Lean 4.36.0. The mathematical arguments in the text give the full proofs. '
               'To check an excerpt separately, place this line above it.</p>'
               '<pre><code>import Std</code></pre></section>')
    out.append('<section id="references"><div class="label">Primorial Theory</div>'
               '<h2>References</h2><p class="small">The chapter identifiers locate results '
               'in the manuscript. DIA identifies the original lemmas in '
               '<cite>ACV · Diagonal Hypercubes and Hurwitz Compounding · V2 illustrated</cite>. '
               'Linked titles return to the corresponding proof in this reading copy.</p><ul class="refs">')
    destinations = {source_id:key for key,(source_id,_) in CONTENTS.items()}
    for key, title in titles.items():
        label = inline(title, formulas)
        if key in destinations:
            label = f'<a href="#{destinations[key]}">{label}</a>'
        out.append(f'<li id="{key}"><span>{key}</span><div>{label}</div></li>')
    out.append('</ul><a href="#top" class="back">Return to top ↑</a></section></main></div></div></body></html>')
    doc = '\n'.join(out)
    require(doc.count('<math ') == count, 'Unmatched mathematics')
    require(doc.count('<figure ') == doc.count('<svg ') == len(CONTENTS), 'Figure count')
    ids = re.findall(r'\bid="([^"]+)"', doc)
    require(len(ids) == len(set(ids)), 'Duplicate anchors')
    links = re.findall(r'href="([^"]+)"', doc)
    require(all(t.startswith('#') and t[1:] in ids for t in links), 'Unresolved or external link')
    require(all(t in ids for s in re.findall(r'aria-labelledby="([^"]+)"', doc) for t in s.split()),
            'Missing accessibility label')
    require(not any(k in doc for k in ('<script','<iframe','<img ','../','$','@import','<merror','@@',CODE)),
            'Unexpected external dependency, unexpanded placeholder or raw formula')
    print(f'{len(entries)} results, {count} formulas, {len(figures)} figures, {len(seen)} excerpts, '
          f'{len(ids)} unique IDs and {len(links)} local links')
    return doc


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    target = parser.parse_args().output.resolve()
    require(target.suffix == '.html' and ROOT not in target.parents, 'Use a new HTML file outside the project.')
    document = render()
    with target.open('x', encoding='utf-8') as stream:
        stream.write(document)
