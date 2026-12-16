"""Make one standalone Book VII, Chapters 20–22 reading copy, using Pandoc only at build time.

python3 -B Tools/book7_reader.py /tmp/Primorial_Theory_Book_VII.html
"""
import argparse
from html import escape
from pathlib import Path
import re

from book1_reader import REF, jump, unit_id, render_book
from corpus import ROOT, require, sha
from physical_mirror_reader import convert_math
from register_notation import html_text

CH = {'CH20': 'The Legendre window', 'CH21': 'The general short-window theorem',
      'CH22': 'Taboo spectra and collective arithmetic observables'}


def addresses():
    """Score paired shifts at the two cutoffs in the first experiment."""
    from math import gcd, prod
    primes = (2, 3, 5, 7, 11, 13)
    def score(t, fixed):
        return sum(gcd(n+t, prod(q for q in primes if fixed or q*q <= n)) == 1
                   for n in range(14, 170))
    values = [(t, score(t, True), score(t, False)) for t in (0, 1, 2, 3, 4)]
    require(values[0] == (0, 33, 33) and all(f < r for _, f, r in values[1:]), 'Paired starts')
    out = ['<svg viewBox="0 0 270 216" role="img" aria-labelledby="sample-title sample-desc">',
           '<title id="sample-title">Two counts at five translations</title>',
           '<desc id="sample-desc">Shift, fixed and moving counts. '+
           '. '.join(f'{a}, {f}, {r}' for a, f, r in values)+'.</desc>',
           '<g text-anchor="middle" font-family="system-ui,sans-serif">']
    for i, label in enumerate(['Shift', 'Fixed', 'Moving']):
        out.append(f'<text x="{45+90*i}" y="19" font-size="15" font-weight="600" fill="#435e68">{label}</text>')
    for i, row in enumerate(values):
        for j, v in enumerate(row):
            x, y = 90*j+3, 31+37*i
            fg, bg = [('#435e68','#e6eaeb'), ('#00665b','#d2ede6'), ('#1c5598','#e0ecfe')][j]
            if i == 0:
                fg, bg = '#933d18', '#fce5d5'
            out.append(f'<rect x="{x}" y="{y}" width="84" height="33" rx="4" fill="{bg}"/>'
                       f'<text x="{x+42}" y="{y+23}" fill="{fg}" font-weight="600" font-size="18">{v}</text>')
    return ''.join(out)+'</g></svg>'


def front():
    return """.device svg{max-width:245px}
    .states p{max-width:66ch}.states h3{margin-top:1.55em}
    @media(max-width:620px){h1{font-size:clamp(1.9rem,10vw,2.5rem)}.device{display:block;margin:1.3rem auto 0}.device svg{max-width:235px}}
    </style></head>
<body id="top"><a href="#CH20" class="skip">Skip to Chapter 20</a><div class="wrap">
<header><div class="top"><a href="#contents">Primorial Theory</a><span>Book VII &nbsp; / &nbsp; Chapters 20–22</span></div>
<div class="mast"><div><div class="label">Book VII &nbsp; · &nbsp; Reading copy &nbsp; · &nbsp; 16 December 2026</div>
<h1>The Legendre window and general short-window arithmetic</h1>
<p>Take the integers from 14 to 169. Test each for divisibility by every prime through 13, then test only the primes up to its square root. Both lists leave 33 survivors. What happens when we shift the integers and keep each row’s tests in place?</p>
<div class="jump"><a href="#CH20">20 · The Legendre window ↓</a><a href="#CH21">21 · Short windows ↓</a><a href="#CH22">22 · Taboo spectra ↓</a><a href="#fig-CH20-10a">All 30,030 shifts</a><a href="#CH21-eq-2a">Independent clocks</a><a href="#fig-CH21-11a">Numerical slices</a><a href="#fig-CH22-02a">Variance by prime</a><a href="#fig-CH22-14a">Last failures</a><a href="#analytic">Analytic inputs</a></div>
</div><div class="device">"""+addresses()+"""156 rows &nbsp; · &nbsp; 2 prime lists</div></div></header>
<div class="shelf"><nav id="contents" aria-label="Contents"><div class="eyebrow">Book VII &nbsp; / &nbsp; Contents</div>"""


def analytic():
    src = (ROOT/'Foundations/Review/Book_VII_Analytic.md').read_text().strip()
    maths, _ = convert_math(src)
    out = ['<section id="analytic" class="states"><div class="label">Book VII · Reference</div>']
    for block in src.split('\n\n'):
        tag = 'h2' if block.startswith('# ') else 'h3' if block.startswith('## ') else 'p'
        parts = re.split(r'(\$[^$]+\$)', block.lstrip('# '))
        html = ''.join(maths[s] if s.startswith('$') else re.sub(
            r'CH2[012]\.[A-Z]{3,4}\d{3}', lambda m: jump(m[0],m[0]), escape(s,quote=False)) for s in parts)
        out.append(f'<{tag}>{html}</{tag}>')
    return ''.join(out)+'</section>'


def notation():
    text=r"""The cutoff $p$ is an integer at least two. The primorial $P=\prod_{q\le p}q$ uses all primes through $p$. In the Legendre window $p<n\le p^2$ there are $L=p^2-p$ integers. The phase at $q$ is $[n]_q/q$ where brackets give the least nonnegative residue.

For an arithmetic progression $a+dt$, count indices $0\le t<L$. Its period at a divisor $Q$ of $P$ is $R=Q/\gcd(Q,d)$. The accessible cells form one coset. A consecutive run of $R$ indices visits it once.

For probability laws on the same finite set, total variation is $\tfrac12\sum_x|\mu(x)-\nu(x)|$. It equals the largest excess on an event. Angular discrepancy restricts the events to arcs. Clock averages and interval averages have different reference measures.

In a taboo menu $T_q$ exclude $\nu_q$ residues at prime $q$. Write $F$ for the surviving indicator, $\rho$ for its complete-period mean and $S_L(a,d)$ for its sum on the progression. After fixing the frozen tests, $V$ is the passing fraction of the active coordinates. A relative error divides by the positive reference count for that experiment.

Write $\mathrm e(t)=\exp(2\pi i t)$. Fourier energy sums squared coefficient magnitudes. A root mean square divides by the number of characters before taking the square root. Entropies use natural logarithms.

On positive odd integers $V(x)=4x+1$, $A(x)=(2x-1)/3$ and $C(x)=(4x-1)/3$. Read only integral moves. Each A or C consumes a ternary digit. An inverse word is written in chronological order."""
    maths,_=convert_math(text)
    return ''.join('<p>'+re.sub(r'\$[^$]+\$',lambda m:maths[m[0]],p)+'</p>' for p in text.split('\n\n'))


def appendix(db, back, files, texts, refs, cites):
    aliases={}
    texts['CH20']=texts['CH20'].replace('<a id="legendre-mixing"></a>','')
    texts['CH21']=texts['CH21'].replace('<a id="short-window"></a>','')
    texts['CH22']=texts['CH22'].replace('<a id="collective-rigidity"></a>','')
    # The opening also cites earlier results as examples.
    for ch,src in texts.items():
        key=ch
        for line in src.splitlines():
            if line.startswith('### CH'):
                key=line[4:].split(' · ')[0]
            elif line.startswith('#### '):
                key=ch
            for ref in re.findall(r'\bCH\d\d\.\w+\d\d\d\b',line):
                if ref[:4] not in CH and key not in back[ref]:
                    back[ref].append(key)
    for path in re.findall(r'\]\(\.\./(Figures/Original/[^)]+\.svg)\)',''.join(texts.values())):
        aliases[path]='fig-'+Path(path).stem
    for path in files:
        if path.endswith('.lean'):
            aliases['Lean/'+Path(path).stem+'.md']=unit_id(path)
    prior={c['id']:c for c in db if c['id'] in back and c['id'][:4] not in CH}
    appendix=[analytic(),'<section id="notation" class="states"><div class="label">Book VII · Reference</div>',
              '<h2>Notation and earlier results</h2>',notation(),'<h3>Inputs from Books I–VI</h3>',
              '<p>Each entry gives the scope of the earlier result and links to the arguments here that use it.</p><ul class="refs">']
    def title(t):
        if '$' not in t:
            return escape(t)
        formulas,_=convert_math(t)
        return re.sub(r'\$[^$]+\$',lambda m:formulas[m[0]],escape(t))

    for k,item in sorted(prior.items()):
        users=' '.join(jump(i,i) for i in back[k])
        appendix.append(f'<li id="{k}"><span>{k}</span><div><strong>{title(item["title"])}</strong><br>'
                        +html_text(item['hypotheses'])+f'<div class="related">{users}</div></div></li>')
    appendix.append('</ul></section>')
    extra=sorted(set(re.findall(r'\b(?:DIA|VX|GEN|PFM|ISO)\.U\d\d\b','\n'.join(texts.values()))))
    for k in extra:
        require(k in refs,'Source location missing for '+k)
        if k not in cites:
            cites.append(k)
    cites.sort()
    pattern=REF.pattern.replace('THM|COR','THM|COR|EX').replace('[LRPCT]','[LRPCTU]')
    options=dict(aliases=aliases,references=re.compile(pattern),extra_sources=extra)
    return options,''.join(appendix),jump('analytic','Analytic inputs and references')+jump('notation','Notation and earlier results')


def render():
    page=render_book('Book VII',CH,(96,52,107),front(),appendix)
    require(not re.search(r'<object|<script| (?:href|src)="(?!#)',page),'External dependency')
    require(page.count('class="eqmark"')==288,'Equation inventory')
    return page


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('output',type=Path)
    target=cli.parse_args().output.resolve()
    require(target.suffix=='.html' and ROOT not in target.parents,'Use a scratch HTML outside the repository.')
    doc=render()
    target.write_text(doc,encoding='utf-8')
    print(target,len(doc.encode()),sha(doc.encode()))
