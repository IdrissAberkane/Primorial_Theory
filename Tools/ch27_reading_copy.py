"""Render only the Chapter 27 I–XIII reading copy to a new file outside the repository.

Run with python3 -B Tools/ch27_reading_copy.py /tmp/Chapter_27_I_XIII.html.
Uses Pandoc's MathML writer. Does not assemble the book or edit the sources.
"""
from pathlib import Path
from html import escape
import argparse
import json
import math
import re
import subprocess
import xml.etree.ElementTree as ET
from math_probe import FENCE, MATH, TAG, normalize, PANDOC

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT/'Tools'
SECTIONS = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII']
EQUATIONS, FIGURES, EXCERPTS = 173, 44, 103
PREFIX = 'ch27-eq-'
MATHNS = '{http://www.w3.org/1998/Math/MathML}'
CODE = chr(96)*3


def require(ok, message):
    if not ok:
        raise ValueError(message)


def mathml(source):
    api = json.loads(subprocess.check_output(
        ['pandoc','-f','markdown','-t','json'], input=b''))['pandoc-api-version']
    matches = list(MATH.finditer(FENCE.sub('', source)))
    specs = []
    for m in matches:
        raw = m[1] or m[2]
        kind = 'DisplayMath' if m[1] else 'InlineMath'
        tex = normalize(TAG.sub('', raw).strip())
        specs.append({'t':'Para','c':[{'t':'Math','c':[{'t':kind},tex]}]})
    request = {'pandoc-api-version':api, 'meta':{}, 'blocks':specs}
    proc = subprocess.run(PANDOC, input=json.dumps(request), text=True, capture_output=True, check=True)
    elements = re.findall(r'<p>(.*?)</p>',proc.stdout,re.S)
    require(len(elements)==len(matches), 'MathML conversion changed the formula count')
    result = {}
    nums = []
    for m,block,x in zip(matches,specs,elements):
        tex = block['c'][0]['c'][1]
        xml = ET.fromstring(x)
        ann = xml.find('.//'+MATHNS+'annotation')
        require(xml.tag==MATHNS+'math' and ann is not None and ann.text==tex and
                xml.find('.//'+MATHNS+'merror') is None, 'Formula fallback or changed annotation '+tex)
        visible = x.partition('<annotation')[0]
        for op,glyph in [('sum','∑'),('prod','∏'),('int','∫')]:
            require(visible.count(glyph) >= len(re.findall(r'\\'+op+r'(?![a-zA-Z])',tex)), tex)
        if m[1]:
            num, = TAG.findall(m[1])
            nums.append(int(num))
            ident = PREFIX+num
            style = 'eq key' if r'\boxed' in tex else 'eq'
            x = (f'<div class="{style}" id="{ident}"><div class="scroll" tabindex="0" '
                 f'aria-label="Equation {num}">{x}</div><a class="eqmark" href="#{ident}">({num})</a></div>')
        result[m[0]]=x
    require(nums==list(range(1,EQUATIONS+1)), 'Unexpected Chapter 27 equation inventory')
    return result,len(elements)


def wheel():
    # A full revolution has one ray per residue. 0 is at twelve o’clock.
    parts=['<svg viewBox="0 0 220 220" role="img" aria-labelledby="wheel-title wheel-desc">',
           '<title id="wheel-title">Units modulo 105</title>',
           '<desc id="wheel-desc">Starting at zero at the top, the 48 residues coprime to 105 are the long green rays.</desc>']
    for i in range(105):
        a = i*math.tau/105
        x,y = math.sin(a),-math.cos(a)
        unit = math.gcd(i,105)==1
        color,r = ('#006b63',103) if unit else ('#b9cbc6',87)
        parts.append(f'<line x1="{110+62*x:.2f}" y1="{110+62*y:.2f}" x2="{110+r*x:.2f}" y2="{110+r*y:.2f}" stroke="{color}" stroke-width="2.15"/>')
    parts.append('<g fill="#142f41" text-anchor="middle" font-family="Georgia,serif" font-size="32">'
                 '<text x="110" y="100">48</text><text x="110" y="142">105</text></g>'
                 '<path d="M75 110H145" stroke="#a74624" stroke-width="1.5"/></svg>')
    return ''.join(parts)


def render():
    text=(ROOT/'Chapters/CH27.md').read_text().split('## Manuscript\n',1)[1]
    text=text.strip()
    formulas,nmath=mathml(text)
    blocks=text.split('\n\n')
    records=json.loads((ROOT/'Ledger/claims.json').read_text())
    titles={r['id']:r['title'] for r in records}
    open_ids={r['id'] for r in records if r['status']=='open'}
    ids=re.findall(r'^### (CH27\.\w+) · ',text,re.M)
    refs=sorted(set(re.findall(r'CH(?!27)\d\d\.[A-Z]+\d{3}',text)))
    sections=re.findall(r'^#### ([IVX]+) · (.*)$',text,re.M)
    require([a for a,_ in sections]==SECTIONS and len(ids)==50,'Unexpected sections or claims')
    scope={}
    for name in ('AnswerCosts','PrimeReadings','OrderedTrials','PrimeFiltration'):
        report=(ROOT/'Lean'/f'{name}.md').read_text()
        unit=(ROOT/'Lean/Checked'/f'{name}.lean').read_text()
        scope.update({n:(name,unit) for n in re.findall(r'^theorem (\w+)',unit,re.M)})
        require('4.36.0' in report and 'import Std' in unit,'Changed Lean context')
    def link(k,t):
        return f'<a href="#{k}">{escape(t)}</a>'
    def reference(m):
        # A numbered equation qualified by an earlier theorem belongs to that chapter.
        theorem, label = m.groups()
        if theorem:
            return link(theorem, m[0])
        require(1<=int(label)<=EQUATIONS, 'Unresolved equation '+label)
        return link(PREFIX+label,m[0])
    def plain(s):
        s=escape(s,quote=False)
        s=re.sub(r'\[([^]]+)\]\(\.\./[^)]+\)',lambda m:link('evidence',m[1]),s)
        s=re.sub(r'\*\*(.*?)\*\*',r'<strong>\1</strong>',s)
        s=re.sub(r'\*([^*]+)\*',r'<em>\1</em>',s)
        s=re.sub(r'(CH\d\d\.[A-Z]+\d{3})(?:, equation \(\d+\))?|\((\d{1,3})\)',reference,s)
        s=re.sub(r'Figure 27\.(\d+)',lambda m:link('ch27-fig-'+m[1],m[0]),s)
        return s
    def inline(s):
        out=[]
        pos=0
        for match in MATH.finditer(s):
            out.extend((plain(s[pos:match.start()]),formulas[match[0]]))
            pos=match.end()
        out.append(plain(s[pos:]))
        return ''.join(out)
    def prose(b):
        css=('inputs' if b.startswith('**Inputs.') else 'plain' if b.startswith('**In plain English.')
             else 'question' if b.startswith('**The Primorial Conjecture.') else '')
        return ''.join(formulas[part] if part.startswith('$$') else f'<p class="{css}">{inline(part.strip())}</p>'
                       for part in re.split(r'(\$\$.*?\$\$)',b,flags=re.S) if part.strip())
    out=['''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>Primorial Theory · The Primorial Conjecture and Primorial Logic · Chapter 27, I–XIII</title>
<style>''',(FOLDER/'ch27_reader.css').read_text(),'''</style></head>
<body id="top"><a href="#sec-X" class="skip">Skip to Section X</a><div class="wrap">
<header><div class="top"><a href="#contents">Primorial Theory</a><span>Book IX &nbsp; / &nbsp; Chapter 27 &nbsp; / &nbsp; I–XIII</span></div>
<div class="mast"><div><div class="label">Chapter reading copy &nbsp; · &nbsp; 15 December 2026</div>
<h1>The Primorial Conjecture and Primorial Logic</h1>
<p>Can every observation give a probability of one while leaving a question undecided? Two ways of reading prime residues connect this question to the sum of divisors and to the cost of finding a certificate.</p>
<div class="jump"><a href="#sec-X">Continue at Section X &nbsp; ↓</a><a href="#sec-I">Read from the start</a><a href="#CH27.THM017">Waiting times at score one</a><a href="#index">Result index</a></div></div>
<div class="device">''',wheel(),'''Units modulo 105</div></div></header>
<div class="shelf"><nav aria-label="Chapter contents" id="contents"><div class="eyebrow">Contents</div>''']
    for no,title in sections:
        out.append(f'<a class="sect" href="#sec-{no}"><b>{no}</b><span>{escape(title)}</span></a>')
    out.append('''<div class="minor"><a href="#index">49 results and one conjecture</a><a href="#illustrations">44 figures</a>
<a href="#evidence">Verification and sources</a><a href="#top">Return to top ↑</a></div></nav><main>''')
    article=section=False
    def close():
        nonlocal article
        if article:
            out.append('</article>')
            article=False
    figlist=[]
    leanlist=[]
    i=0
    while i<len(blocks):
        b=blocks[i].strip()
        i+=1
        if b.startswith('<a id='):
            continue
        if b.startswith('#### '):
            close()
            if ' · ' in b:
                if section:
                    out.append('<a class="back" href="#contents">Contents ↑</a></section>')
                no,title=b[5:].split(' · ',1)
                out.append(f'<section id="sec-{no}"><div class="label">Section {no}</div><h2>{escape(title)}</h2>')
                section=True
            else:
                out.append('<h4>'+escape(b[5:])+'</h4>')
        elif b.startswith('### '):
            close()
            k,title=b[4:].split(' · ',1)
            require(titles[k]==title, 'Claim title '+k)
            status=' · Open conjecture' if k in open_ids else ''
            out.append(f'<article id="{k}"><div class="byline">{link(k,k+status)}{link("row-"+k,"Result index")}</div><h3>{escape(title)}</h3>')
            article=True
        elif b.startswith('!['):
            alt,path=re.fullmatch(r'!\[(.*?)\]\(\.\./(Figures/Original/CH27-\d\d.svg)\)',b).groups()
            svg=(ROOT/path).read_text().strip()
            root=ET.fromstring(svg)
            num=str(int(path[-6:-4]))
            require(blocks[i].startswith(f'**Figure 27.{num}.**'),'Missing caption')
            figlist.append((num,root.find('{http://www.w3.org/2000/svg}title').text))
            out.append(f'<figure id="ch27-fig-{num}"><div class="scroll" tabindex="0" aria-label="{escape(alt)}">{svg}</div><figcaption>{inline(blocks[i])} {link("row-ch27-fig-"+num,"Figure index")}</figcaption></figure>')
            i+=1
        elif b.startswith('**Lean.**'):
            snippets=[]
            while i<len(blocks) and blocks[i].startswith(CODE+'lean'):
                code=blocks[i].split('\n',1)[1].removesuffix('\n'+CODE)
                n=code.split()[1]
                unit_name,unit=scope[n]
                require(code in unit and n not in leanlist, 'Unmatched Lean excerpt '+n)
                leanlist.append(n)
                snippets.append('<pre tabindex="0"><code>'+escape(code)+'</code></pre>')
                i+=1
            require(snippets,'No Lean excerpts')
            out.append('<details><summary>Lean 4.36.0 · Checked excerpts</summary>'
                       f'<p class="formal">Std &nbsp; / &nbsp; Primorial.{unit_name}</p>'
                       f'<p class="formal">{inline(b)}</p>'+''.join(snippets)+'</details>')
        elif b.startswith('|'):
            rows=b.splitlines()
            out.append('<div class="scroll tablebox" tabindex="0"><table>')
            for j,line in enumerate(rows):
                if j==1:
                    continue
                tag='th' if not j else 'td'
                cells=[f'<{tag}>'+inline(c.strip())+f'</{tag}>' for c in line.strip('|').split('|')]
                out.append(('<thead>' if not j else '<tbody>' if j==2 else '')+'<tr>'+''.join(cells)+'</tr>'+('</thead>' if not j else ''))
            out.append('</tbody></table></div>')
        else:
            require(not b.startswith(CODE),'Unhandled code')
            out.append(prose(b))
    close()
    out.append('<a class="back" href="#contents">Contents ↑</a></section>')
    def index(key,title,items):
        out.append(f'<section id="{key}"><div class="label">Chapter 27</div><h2>{title}</h2><ul class="refs">')
        for n,k,t in items:
            out.append(f'<li id="row-{k}"><span>{n}</span>{link(k,t)}</li>')
        out.append('</ul><a href="#top" class="back">Return to top ↑</a></section>')
    index('index','Result index',[(k,k,titles[k]+(' · Open' if k in open_ids else '')) for k in ids])
    index('illustrations','Figures',[(f'Figure 27.{n}',f'ch27-fig-{n}',title) for n,title in figlist])
    out.append('''<section id="evidence"><div class="label">Chapter 27</div><h2>Verification and sources</h2>
<p>This reading copy contains all thirteen sections of Chapter 27. The <a href="#CH27.CONJ001">strong Primorial Conjecture</a> asks whether each logical problem determines its own arithmetic experiment. Section VI proves that the strict bound (83) is equivalent to the Riemann hypothesis. The proof of the hypothesis by Levent Alpöge and Claude therefore gives the bound for every integer above 5040.</p>
<h4>Formal checks</h4>
<p>The 103 Lean excerpts in the chapter compiled jointly within each of their four units and separately with Lean 4.36.0. Each result identifies the part checked. Expand the Lean block beneath it to read the declarations. To check a declaration on its own, place this line above it.</p><pre><code>import Std</code></pre>
<p>Sections I–II use the namespace <code>Primorial.AnswerCosts</code>. Sections III–VI use <code>Primorial.PrimeReadings</code>. Sections VII–IX use <code>Primorial.OrderedTrials</code>. Sections X–XIII use <code>Primorial.PrimeFiltration</code>. The proofs in the text supply the real analysis, probability arguments and passages to infinite limits.</p>
<h4>Finite calculations</h4>
<p>For I–II the checks include all shifts on the 32 divisors of 2310, all 210 displacements of the twin test and all pairs of subsets on blocks of up to eight addresses. For III–VI they include the joint counts through the first six odd primes and 19,680 distance breakpoints for finite codes and interval endpoints through depth eight. Divisor sums and rational bounds for the threshold were checked at 5041, 6561, 8192 and 10080.</p>
<p>For VII–IX the checks cover 65,331 arrays of prime digits, 73,728 bounds for shared lists, all 16 entries in <a href="#ch27-fig-24">Figure 27.24</a>, and 187,956 comparisons on product events. Integer bounds rounded outwards certify the two examples at the 128th odd prime in <a href="#ch27-eq-123">(123)</a>. The proof of the rate in <a href="#ch27-eq-111">(111)</a> uses Mertens’ product estimate. The finite symmetry checks support the examples in the open conjecture.</p>
<p>For X–XIII the checks include all 32,768 predicates on fifteen addresses, both reading orders, the optimum under each integer product budget through 512 and all 1,143 possible sequences of occupied counts through modulus 105. The <a href="#CH27.THM017">construction at constant score one</a> works at every depth. Its countability argument and the comparison with prescribed closed sets are written proofs.</p>
<h4>Chapter plan</h4>
<p>The first two sections develop the costs of both answers. Sections III–VI compare two stopping rules and recover Robin’s inequality from their modulus of continuity. Sections VII–IX address quantifier order and the cost of changing a presentation. Section IX uses a bound per independent trial across matched resolutions. Sections X–XIII follow one address through successive observations. They distinguish conditional support from finite certainty, compare the cost of a certificate with the cost of finding it, and return to Robin’s criterion in <a href="#ch27-eq-172">(172)</a>.</p>
<h4>Earlier results cited in this chapter</h4>
<p class="small">These identifiers locate the inputs in the earlier books and chapters of Primorial Theory. Equation (170) cited alongside CH23.THM036 is in Chapter 23. The <a href="#ch27-eq-170">ceiling formula (170)</a> is in this chapter. ARC, GEN and ISO are source identifiers for the project dialogue, general theory and isotropic mixing manuscripts.</p><ul class="refs">''')
    for k in refs:
        out.append(f'<li id="{k}"><span>{k}</span>{escape(titles[k])}</li>')
    out.append('</ul><a href="#top" class="back">Return to top ↑</a></section></main></div></div></body></html>')
    doc='\n'.join(out)
    require(doc.count('<math ')==nmath and doc.count('class="eqmark"')==EQUATIONS,'Lost mathematics')
    require(len(figlist)==FIGURES and set(leanlist)==set(scope) and len(leanlist)==EXCERPTS,'Evidence mismatch')
    require(doc.count('<strong>Proof.</strong>')==49 and set(ids)&open_ids=={'CH27.CONJ001'},'Proof status mismatch')
    require(doc.count('∎')==doc.count('class="plain"')==doc.count('<details>')==len(ids),'Lost a result component')
    require(doc.count('<strong>Worked example.</strong>')==doc.count('<strong>Statement.</strong>')==len(ids),'Lost a statement or example')
    require(link('CH23.THM036','CH23.THM036, equation (170)') in doc,'Chapters 23 and 27 have distinct equation 170')
    id_list=re.findall(r'\bid="([^"]+)"',doc)
    require(len(id_list)==len(set(id_list)), 'Duplicate anchors')
    targets=re.findall(r'href="([^"]+)"',doc)
    require(all(t.startswith('#') and t[1:] in id_list for t in targets),'Invalid link')
    require(not any(k in doc for k in ('<script','<iframe','<img ','../','$$','@import','<merror')), 'Unexpected dependency or raw formula')
    print(f'{len(ids)} records, {nmath} formulas, {EQUATIONS} equation labels, {FIGURES} figures, {EXCERPTS} excerpts, {len(targets)} local links')
    return doc


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    target=parser.parse_args().output.resolve()
    require(target.suffix=='.html' and ROOT not in target.parents,'Use a new HTML file outside the project.')
    document=render()
    with target.open('x',encoding='utf-8') as stream:
        stream.write(document)
