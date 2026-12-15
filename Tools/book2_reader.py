"""Make one standalone Book II reading copy, using Pandoc only at build time.

python3 -B Tools/book2_reader.py /tmp/Primorial_Theory_Book_II.html
"""
import argparse
from html import escape
from math import cos, sin, tau
from pathlib import Path
import re

from book1_reader import REF, jump, unit_id, render_book
from corpus import ROOT, require, sha
from physical_mirror_reader import convert_math
from register_notation import html_text

CH = {'CH04': 'Recursive spirality and orientation conservation',
      'CH05': 'The Chinese Central Theorem',
      'CH06': 'The recursive Double Hypercube'}


def clock():
    """Place the four observed residues of 49 on one circle in positive tick order."""
    out=['<svg viewBox="0 0 240 235" role="img" aria-labelledby="turns-title turns-desc">',
         '<title id="turns-title">The four prime clocks at 49</title>',
         '<desc id="turns-desc">Read clockwise from the top. Primes 2, 3 and 5 give one half, one third and four fifths of a turn. Prime 7 adds the point at zero.</desc>']
    for r in (38,81):
        out.append(f'<circle cx="120" cy="117" r="{r}" fill="none" stroke="#bfd3cc"/>')
    def at(t,r):
        return 120+r*sin(t*tau),117-r*cos(t*tau)
    def line(t,r,s,shade,width):
        x,y=at(t,r)
        u,v=at(t,s)
        out.append(f'<path d="M{x:.3f} {y:.3f} L{u:.3f} {v:.3f}" stroke="{shade}" stroke-width="{width}"/>')
    for i in range(30):
        line(i/30,72 if i%5==0 else 76,81,'#7b9996',1.25)
    for p in (2,3,5,7):
        a=(49%p)/p
        ink='#a74624' if p==7 else '#006b63'
        line(a,38,81,ink,2)
        x,y=at(a,81)
        u,v=at(a,103)
        out.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="6" fill="{ink}"/>'
                   f'<text x="{u:.3f}" y="{v+6:.3f}" fill="{ink}" font-family="Georgia,serif" text-anchor="middle" font-size="19">{p}</text>')
    return ''.join(out)+('<text x="120" y="128" fill="#142f41" text-anchor="middle" '
                         'font-size="35" font-family="Georgia,serif">49</text></svg>')


def front():
    return '''.device svg{max-width:245px}
    .states p{max-width:59ch}.states h3{margin-top:1.55em}
    @media(max-width:620px){.device{display:block;margin:1.3rem auto 0}.device svg{max-width:195px}}
    </style></head>
<body id="top"><a href="#CH04" class="skip">Skip to Chapter 4</a><div class="wrap">
<header><div class="top"><a href="#contents">Primorial Theory</a><span>Book II &nbsp; / &nbsp; Chapters 4–6</span></div>
<div class="mast"><div><div class="label">Book II &nbsp; · &nbsp; Reading copy &nbsp; · &nbsp; 15 December 2026</div>
<h1>The elementary forces of Haarness</h1>
<p>Divide 49 by each prime up to seven and mark the fractional part of each quotient on a circle. Including seven adds a point at zero. How much does that one point move the mean? What happens to the balance of clockwise and anticlockwise turns?</p>
<div class="jump"><a href="#CH04">Start reading ↓</a><a href="#CH05.LEM001">The clocks at 49</a><a href="#CH06">The Double Hypercube</a></div>
</div><div class="device">'''+clock()+'''Prime labels in clockwise order from zero</div></div></header>
<div class="shelf"><nav id="contents" aria-label="Contents"><div class="eyebrow">Book II &nbsp; / &nbsp; Contents</div>'''


def notation():
    text=r"""For a prime $q$ the angle is $\theta_q(n)=[n]_q/q$, in turns. Write $K_\star$ for the number of primes satisfying $q\star\sqrt n$ with $\star$ fixed as either $<$ or $\le$. On a nonempty row, $C_\star$ is their mean angle and $\mathscr D_\star$ is the greatest absolute error in sector share, taking a supremum over all sectors. For odd primes the spin is $+1$ below the half-turn, $-1$ above it and zero at zero.

Read letters from left to right on the odd coordinate $x$. The step $V(x)=4x+1$ is always legal. The steps $A(x)=(2x-1)/3$ and $C(x)=(4x-1)/3$ require residues two and one respectively modulo three. Colours in residue order $0,1,2$ are B, C, A. The variable $u=(x+1)/2$ uses consecutive integers. For a positive endpoint $y$, use $Z=3y+1$ and weight $Z^{-9/8}$. The exponent $3/2$ occurs in comparisons with earlier calculations."""
    maths,_=convert_math(text)
    return ''.join('<p>'+re.sub(r'\$[^$]+\$',lambda m:maths[m[0]],p)+'</p>' for p in text.split('\n\n'))


def appendix(db, back, files, texts, refs, cites):
    aliases={'Archive/S04.md':'ARC.S04.00','Archive/S07.md':'ARC.S07.00',
             'Archive/S01.md':'ARC.S01.01','Foundations/NOTATION.md':'notation',
             'Sources/ACV_VX_Hurwitz_Histogram_Exact_Form.html#iteration':'VX.L01'}
    for path in re.findall(r'\]\(\.\./(Figures/Original/[^)]+\.svg)\)',''.join(texts.values())):
        aliases[path]='fig-'+Path(path).stem
    for path in files:
        if path.endswith('.lean'):
            aliases['Lean/'+Path(path).stem+'.md']=unit_id(path)
    prior={c['id']:c for c in db if c['id'] in back and c['id'][:4] not in CH}
    appendix=['<section id="notation" class="states"><div class="label">Book II · Reference</div>',
              '<h2>Notation and earlier results</h2>',notation(),'<h3>Inputs from Book I</h3>',
              '<p>Each entry gives the scope of the earlier result and links to the arguments here that use it.</p><ul class="refs">']
    for k,item in sorted(prior.items()):
        users=' '.join(jump(i,i) for i in back[k])
        appendix.append(f'<li id="{k}"><span>{k}</span><div><strong>{escape(item["title"])}</strong><br>'
                        +html_text(item['hypotheses'])+f'<div class="related">{users}</div></div></li>')
    appendix.append('</ul></section>')
    extra=sorted(set(re.findall(r'\bDIA\.U\d\d\b','\n'.join(texts.values()))))
    for k in extra:
        require(k in refs,'Source location missing for '+k)
        if k not in cites:
            cites.append(k)
    cites.sort()
    pattern=REF.pattern.replace('THM|COR','THM|COR|EX').replace('[LRPCT]','[LRPCTU]')
    options=dict(aliases=aliases,references=re.compile(pattern),extra_sources=extra)
    return options,''.join(appendix),jump('notation','Notation and earlier results')


def render():
    page=render_book('Book II',CH,(64,45,65),front(),appendix)
    require(not re.search(r'<object|<script| (?:href|src)="(?!#)',page),'External dependency')
    return page


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('output',type=Path)
    target=cli.parse_args().output.resolve()
    require(target.suffix=='.html' and ROOT not in target.parents,'Use a scratch HTML outside the repository.')
    doc=render()
    target.write_text(doc,encoding='utf-8')
    print(target,len(doc.encode()),sha(doc.encode()))
