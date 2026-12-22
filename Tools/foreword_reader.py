"""Build the standalone foreword or supply its scoped fragment to the edition."""
from __future__ import annotations

import argparse
from edition_register import edition_stamp
from hashlib import sha256
from html import escape
from pathlib import Path
import re
from math import gcd
from xml.etree import ElementTree as ET

from math_probe import MATH
from edition_math import prepare, spans
from math_breaks import reflow, join_suffix

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
SOURCE = ROOT / 'Foundations/FOREWORD.md'
PRIMES = (2, 3, 5, 7, 11, 13)
W, H = 210, 143
P = W * H
INK, TEAL, ROSE = '#172c3c', '#006c69', '#ac245f'


def digits(n, q):
    out = ''
    while n:
        n, d = divmod(n, q)
        out = '0123456789ABC'[d] + out
    return out or '0'


def panel(full):
    """Two independent SVGs so the projection can flow below its source."""
    width = 552 if full else 350
    xs = [158, 310, 462] if full else [121, 209, 297]
    centers = [x + 14 for x in xs] if full else xs
    title = 'The primorial tensor' if full else 'The primorial matrix'
    d = '. '.join(f'Base {q}, ' + ', '.join(digits(n,q) if full else str(n%q)
                                           for n in (29,30,31)) for q in PRIMES[:3])
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="266" '
           f'viewBox="0 0 {width} 266" role="img" aria-label="{title}. {d}">',
           f'<title>{title}</title><desc>{d}.</desc>',
           f'<rect x="0" y="0" width="{width}" height="266" rx="5" fill="#faf8ef"/>',
           f'<path d="M16,87 H{width-16} M16,142 H{width-16} M16,197 H{width-16}" '
           'stroke="#dcdad0" fill="none"/>']

    def label(x,y,s,size=18,colour=INK,face='Georgia,serif',weight=400,anchor='middle'):
        svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{face}" '
                   f'font-size="{size}" font-weight="{weight}" fill="{colour}">{s}</text>')

    label(20,32,title,25,INK,anchor='start')
    label(42,72,'Base',16,TEAL,face='Arial,sans-serif',weight=600)
    for x,n in zip(centers,(29,30,31)):
        label(x,73,n,24,INK,weight=600)
    for q,y in zip(PRIMES,(115,170,225)):
        label(42,y+9,q,27)
        for x,n in zip(centers,(29,30,31)):
            s = digits(n,q)
            col = TEAL if n==30 else ROSE
            if full:
                # The last character is in the same position throughout its column.
                x += 34
                for j,val in enumerate(s[-2::-1],1):
                    label(x-4-19*j,y+9,val,26,INK,'Menlo,monospace')
            svg.append(f'<rect x="{x-17}" y="{y-20}" width="34" height="40" rx="5" '
                       f'fill="{col}" fill-opacity="{0.11 if full else 1}"/>')
            label(x,y+9,s[-1],26,col if full else '#ffffff','Menlo,monospace',700)
    svg.append('</svg>')
    ET.fromstring(''.join(svg))
    return ''.join(svg)


def first_plate():
    return f'''<figure id="fig-F.1" class="fw-plate fw-opening">
<div class="fw-kicker"><span>Fig. F.1</span> One product and its neighbours</div>
<div class="fw-panels">{panel(True)}<span aria-hidden="true">→</span>{panel(False)}</div>
<figcaption>Read each integer down its column. Keep only the coloured units digits to obtain the matrix.
The <b class="fw-zero">zeros</b> mark divisibility. Both <b class="fw-unit">outer columns</b> are coprime to 30.</figcaption>
</figure>'''


def grid():
    # One square per integer. Seams at 11 × 210 and 13 × 2310 are never counted twice.
    cells = {key: [] for key in ('keep','lose')}
    populations = [0]*H
    for n in range(P):
        if gcd(n,2310) != 1:
            continue
        j,a = divmod(n,W)
        key = 'keep' if n % 13 else 'lose'
        populations[j] += key=='keep'
        cells[key].append(f'M{a*4} {j*4}h4v4h-4z')
    assert (len(cells['keep']), len(cells['lose'])) == (5760,480)
    assert (min(populations),max(populations)) == (36,44)
    seams = ''.join(f'M0 {44*i}h840' for i in range(1,13))
    # A small pale square at each excluded position makes the two dimensions visible.
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="572" viewBox="0 0 840 572"
id="fw-grid" role="img" aria-label="Thirty thousand and thirty integers folded into 143 rows of 210">
<title>From eleven to thirteen</title>
<desc>Rose squares are coprime to the selected primorial. At thirteen, teal marks the 480 additional exclusions. Thin rules separate the thirteen periods through eleven.</desc>
<defs><pattern id="fw-dots" width="4" height="4" patternUnits="userSpaceOnUse"><rect x="0.5" y="0.5" width="3" height="3" fill="#dfe4df"/></pattern></defs>
<rect width="840" height="572" fill="#f3f4ed"/>
<rect width="840" height="572" fill="url(#fw-dots)"/>
<path id="fw-keep" d="{''.join(cells['keep'])}" fill="{ROSE}"/>
<path id="fw-lose" d="{''.join(cells['lose'])}" fill="{TEAL}"/>
<path d="{seams}" stroke="#fdfcf8" stroke-width="1.15"/>
<path d="M422 0v572" stroke="#132e43" stroke-dasharray="2 6" stroke-width="1.15"/>
<g id="fw-mark" transform="translate(422 286)" fill="none" stroke="{INK}">
<path d="M-840 0H840M0 -572V572" stroke-width="1" opacity=".62"/>
<circle r="10" stroke="white" stroke-width="6"/><circle r="10" stroke-width="3"/>
<circle r="2" fill="#fff" stroke-width="1.5"/></g></svg>'''
    ET.fromstring(svg)
    return svg


def matrix_band(n):
    """The unit-digit cut, enlarged for eleven consecutive integers."""
    window = range(n-5,n+6)
    labels = ''.join(f'<th scope="col">{m}</th>' for m in window)
    rows = []
    for q in PRIMES:
        items = []
        for m in window:
            kind = 'multiple' if m%q==0 else 'coprime' if gcd(m,P)==1 else 'other'
            items.append(f'<td class="fw-{kind}">{digits(m%q,q)}</td>')
        rows.append(f'<tr id="fw-band-{q}"><th scope="row">{q}</th>{"".join(items)}</tr>')
    return f"""<div class="fw-band">
<div class="fw-kicker">The primorial matrix</div>
<table aria-label="Primorial matrix. Eleven integers in columns and prime bases in rows">
<colgroup><col/>{"".join('<col class="fw-picked"/>' if m==n else '<col/>' for m in window)}</colgroup>
<thead><tr id="fw-band-labels"><th>Base</th>{labels}</tr></thead>
<tbody>{''.join(rows)}</tbody></table>
<div class="fw-desc">Each digit is in its row’s base. Teal zeros mark multiples. Rose columns are coprime to the selected primorial.</div></div>"""


def second_plate():
    n = 15015
    cells = []
    for q in PRIMES:
        num = digits(n,q)
        cl = 'fw-zero' if n%q==0 else 'fw-unit'
        cells.append(f'<tr id="fw-row-{q}"><th scope="row">{q}</th><td><code>{num[:-1]}'
                     f'<b class="{cl}">{num[-1]}</b></code></td><td class="{cl}">{n%q}</td></tr>')
    return f'''<figure id="fig-F.2" class="fw-plate fw-block">
<div class="fw-kicker"><span>Fig. F.2</span> The primorial block</div>
<div class="fw-legend"><span>30,030 integers</span>
<div class="fw-control" role="group" aria-label="Largest prime" hidden>
<button id="fw-11" aria-pressed="false">Through 11</button>
<button id="fw-13" aria-pressed="true">Through 13</button></div></div>
<div class="fw-key"><span class="fw-swatch" id="fw-total">5,760 coprime to 30,030</span>
<span class="fw-swatch" id="fw-loss">480 removed by 13</span>
<span class="fw-swatch">23,790 excluded through 11</span></div>
<div class="fw-layout"><div>
<div class="fw-scale"><span>0</span><span>105</span><span>209</span></div>
<div class="fw-map">{grid()}</div>
<div class="fw-desc" id="fw-period">One period of 30,030 · Lines mark steps of 2,310.</div>
</div><div class="fw-inspect">
<div class="fw-desc">Selected column</div>
<div id="fw-current">15,015</div>
<div id="fw-gcd">Greatest common divisor · 15,015</div>
<table aria-label="Selected primorial tensor column with primorial matrix residues">
<thead><tr><th>Base</th><th>Full numeral</th><th>Residue</th></tr></thead>
<tbody>{''.join(cells)}</tbody></table>
<div class="fw-desc">A, B and C stand for 10, 11 and 12. Residues are shown in decimal.</div>
</div></div>
<div class="fw-control fw-tools" hidden>
<div class="fw-group"><button id="fw-prev" aria-label="Previous integer">−1</button>
<label>n <input id="fw-value" type="number" min="0" max="30030" step="1" value="15015" aria-label="Selected integer"/></label>
<button id="fw-next" aria-label="Next integer">+1</button></div>
<div class="fw-group"><button id="fw-mirror">Mirror</button>
<button id="fw-middle">15,015</button><button id="fw-end">30,030</button></div>
</div>
<div id="fw-status" aria-live="polite">15,015 = 71 × 210 + 105. Row 71 has 36 survivors. Column 105 has none.</div>
{matrix_band(n)}
<figcaption>Each square represents one integer. Start at zero in the upper left and read from left to right. The next block starts at 30,030, outside the count. Reflection about 15,015 exchanges 0 with 30,030.<span class="fw-control" hidden> Select a square or enter an integer to read its whole column.</span></figcaption>
</figure>'''


PARTS = ('noematics','tensor','principles','perspectives','volumes','logic','integral')


def parking_table():
    """Three rotations of one six-site interval. The columns are residue classes."""
    options=[]
    tables=[]
    for a in (0,7,28):
        first=' checked' if a==0 else ''
        options.append(f'<input type="radio" name="fw-start" id="fw-at-{a}" value="{a}"{first}/>'
                       f'<label for="fw-at-{a}">{a}</label>')
        marked=[(a+j)%30 for j in range(6)]
        rows=[]
        for j in range(5):
            cells=[]
            for n in range(6*j,6*j+6):
                value=f'<strong aria-label="{n}, marked">{n}</strong>' if n in marked else str(n)
                cells.append('<td>'+value+'</td>')
            rows.append('<tr>'+''.join(cells)+'</tr>')
        line=', '.join(map(str,marked))
        cols=''.join(f'<th scope="col">{n}</th>' for n in range(6))
        tables.append(f'<div class="fw-case fw-at-{a}"><table aria-label="Run starting at {a}">'
                      f'<caption>Remainder on division by 6</caption><thead><tr>{cols}</tr></thead>'
                      f'<tbody>{"".join(rows)}</tbody></table><div class="fw-summary">'
                      f'<b>Six marked places</b> &nbsp; {line}</div></div>')
    return ('<fieldset class="fw-parking" id="fw-parking"><legend>Start the run at</legend>'+
            ''.join(options)+''.join(tables)+'</fieldset>')


def fragment():
    """Render the whole section, with separately embeddable CSS and script."""
    source = SOURCE.read_text(encoding='utf-8').strip()
    formulas = prepare('Foreword',source)
    reflow('Foreword',formulas)
    count = len(spans(source))

    def inline(s):
        def prose(x):
            x = re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',escape(x, quote=False))
            return re.sub(r'\*(.+?)\*',r'<em>\1</em>',x)
        out, i = [],0
        for match in MATH.finditer(s):
            out.extend((prose(s[i:match.start()]),formulas[match[0]]))
            i = match.end()
        return join_suffix(''.join(out)+prose(s[i:]))

    pieces = ['<article id="foreword" class="pt-foreword" aria-labelledby="fw-title">']
    titles = []
    for i, block in enumerate(source.split('\n\n')):
        if block.startswith('# '):
            assert i==0
            name = re.sub(r'\bone$',r'<em>one</em>',escape(block[2:]))
            pieces.append('<header><div class="fw-kicker">Foreword</div>'
                          f'<h1 id="fw-title">{name}</h1></header>')
        elif block.startswith('## '):
            name = escape(block[3:])
            key = PARTS[len(titles)]
            titles.append(name)
            pieces.append(f'<h2 id="fw-{key}"><span>{len(titles):02}</span>{name}</h2>')
        elif block == '<!-- fig-F.1 -->':
            pieces.append(first_plate())
        elif block == '<!-- fig-F.2 -->':
            pieces.append(second_plate())
        elif block == '<!-- parking-table -->':
            pieces.append(parking_table())
        elif block.startswith('$$'):
            pieces.append('<div class="eq"><div class="scroll" tabindex="0" role="group" '
                          'aria-label="Displayed formula">'+formulas[block]+'</div></div>')
        elif block.startswith('> '):
            pieces.append('<blockquote>'+inline(block[2:])+'</blockquote>')
        else:
            assert not block.startswith(('#','<!--')),block
            pieces.append(('<p class="fw-lead">' if i==1 else '<p>')+inline(block)+'</p>')
    pieces.append('</article>')
    body = '\n'.join(pieces)
    assert len(titles)==len(PARTS) and body.count('<math ')==count
    return body


def reader():
    css = (TOOLS/'foreword.css').read_text()
    script = (TOOLS/'primorial_tensor.js').read_text()
    version,stamp,iso=edition_stamp()
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="version" content="{version}">
<meta name="date" content="{iso}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'">
<title>Primorial Theory · {version} · Before Euclid added one</title>
<style>body{{margin:0;background:#fdfcf8;color:#172c3c}}{css}</style></head>
<body><main>
<div class="fw-mast"><strong>Primorial Theory</strong><span>{version}</span></div>
{fragment()}
</main><footer class="fw-mast"><span>Primorial Theory · {version} · {stamp}</span><a href="#foreword">Back to the foreword ↑</a></footer>
<script>{script}</script>
</body></html>
'''


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    path = parser.parse_args().output.resolve()
    if path.is_relative_to(ROOT):
        parser.error('Write the preview outside the manuscript repository.')
    content = reader().encode()
    path.write_bytes(content)
    print(path, len(content), sha256(content).hexdigest())
