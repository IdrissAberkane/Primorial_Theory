"""Make one standalone Book IV reading copy, using Pandoc only at build time.

python3 -B Tools/book4_reader.py /tmp/Primorial_Theory_Book_IV.html
"""
import argparse
from html import escape
from math import log
from pathlib import Path
import re

from book1_reader import REF, jump, unit_id, render_book
from corpus import ROOT, require, sha
from physical_mirror_reader import convert_math
from register_notation import html_text

CH = {'CH10':'The first and second principles',
      'CH11':'Pascal and Muhammad as thermodynamic transformations',
      'CH12':'Arithmetic path integrals and the principle of least action'}


def capacity():
    """Fraction of the available entropy used by the same hundred integers."""
    out=['<svg viewBox="0 0 250 210" role="img" aria-labelledby="sample-title sample-desc">',
         '<title id="sample-title">Two views of one hundred integers</title>',
         '<desc id="sample-desc">Normalized entropy falls from 99.7 percent modulo 30 to 86.1 percent modulo 210.</desc>']
    for i,(q,color) in enumerate([(30,'#006b63'),(210,'#a74624')]):
        a,b=divmod(100,q)
        frac=-sum((n/100)*log(n/100) for n in [a+1]*b+[a]*(q-b) if n)/log(q)
        y=40+90*i
        out.append(f'<g font-family="Georgia,serif" fill="#142f41" font-size="18"><text x="10" y="{y}">mod {q}</text>'
                   f'<text x="240" text-anchor="end" y="{y}" fill="{color}" font-size="23">{frac:.1%}</text></g>'
                   f'<rect x="10" y="{y+12}" width="230" height="22" fill="#dee4e3"/>'
                   f'<rect x="10" y="{y+12}" width="{230*frac:.3f}" height="22" fill="{color}"/>')
    return ''.join(out)+'</svg>'


def front():
    return """.device svg{max-width:245px}
    .states p{max-width:59ch}.states h3{margin-top:1.55em}
    @media(max-width:620px){h1{font-size:clamp(1.9rem,10vw,2.5rem)}.device{display:block;margin:1.3rem auto 0}.device svg{max-width:195px}}
    </style></head>
<body id="top"><a href="#CH10" class="skip">Skip to Chapter 10</a><div class="wrap">
<header><div class="top"><a href="#contents">Primorial Theory</a><span>Book IV &nbsp; / &nbsp; Chapters 10–12</span></div>
<div class="mast"><div><div class="label">Book IV &nbsp; · &nbsp; Reading copy &nbsp; · &nbsp; 15 December 2026</div>
<h1>Arithmodynamics</h1>
<p>Choose one of the first hundred nonnegative integers. Modulo 30 you can narrow the choice to three or four integers. Modulo 210 you can identify it exactly. Why does the second observation fill a smaller share of its entropy capacity?</p>
<div class="jump"><a href="#CH10">Start reading ↓</a><a href="#CH11">Pascal and Muhammad</a><a href="#CH11-eq-77">Two bits per horizontal move</a><a href="#CH12">Arithmetic path integrals</a><a href="#CH12.THM006">The Pascal–CCT theorem</a></div>
</div><div class="device">"""+capacity()+"""Share of entropy capacity used</div></div></header>
<div class="shelf"><nav id="contents" aria-label="Contents"><div class="eyebrow">Book IV &nbsp; / &nbsp; Contents</div>"""


def notation():
    text=r"""For a probability law $\rho$ on residues modulo $Q$, write $U_Q$ for the uniform law. Entropy is measured in nats with natural logarithms. For $Q>1$, normalized Haarness is $\mathcal S_Q(\rho)/\log Q$. Subtracting entropy from $\log Q$ gives the absolute deficit. One bit equals $\log 2$ nats.

Read the legal moves from left to right on odd integers. A vertical move $V(x)=4x+1$ is always legal. A horizontal move X is either $A(x)=(2x-1)/3$ on residue two or $C(x)=(4x-1)/3$ on residue one modulo three. On the reduced tree from 1 omit the fixed step at 1. The coordinate $Z(x)=3x+1$ gives the physical weight $Z(x)^{-9/8}$ on positive endpoints. In the band experiment at the close of Chapter 11, count each reached endpoint once.

For an odd prime $q$, read a positive spin for $0<[n]_q<q/2$, a negative spin for $q/2<[n]_q<q$ and zero for divisibility. A record specifies the neutral positions and the total spin change in each consecutive band. In Chapter 12, $W$ counts sign paths compatible with the record. The Chinese Central Theorem (CCT) enters when the spins belong to a particular integer on its own prime row."""
    maths,_=convert_math(text)
    return ''.join('<p>'+re.sub(r'\$[^$]+\$',lambda m:maths[m[0]],p)+'</p>' for p in text.split('\n\n'))


def appendix(db, back, files, texts, refs, cites):
    aliases={'Tools/ch11_pressure.py':'calc-crossing-plates'}
    for path in re.findall(r'\]\(\.\./(Figures/Original/[^)]+\.svg)\)',''.join(texts.values())):
        aliases[path]='fig-'+Path(path).stem
    for path in files:
        if path.endswith('.lean'):
            aliases['Lean/'+Path(path).stem+'.md']=unit_id(path)
    prior={c['id']:c for c in db if c['id'] in back and c['id'][:4] not in CH}
    appendix=['<section id="notation" class="states"><div class="label">Book IV · Reference</div>',
              '<h2>Notation and earlier results</h2>',notation(),'<h3>Inputs from Books I–III</h3>',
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
    plate=(ROOT/'Tools/ch11_pressure.py').read_text()
    appendix.append('</ul><details id="calc-crossing-plates" class="unit"><summary>Calculation for Figures 11.15 and 11.16</summary>'
                    +'<p>'+jump('CH11.PROP008','Return to the phase construction')+'</p>'
                    +'<pre tabindex="0"><code>'+escape(plate)+'</code></pre></details></section>')
    extra=sorted(set(re.findall(r'\b(?:DIA|VX|GEN|PFM|ISO)\.U\d\d\b','\n'.join(texts.values()))))
    for k in extra:
        require(k in refs,'Source location missing for '+k)
        if k not in cites:
            cites.append(k)
    cites.sort()
    pattern=REF.pattern.replace('THM|COR','THM|COR|EX').replace('[LRPCT]','[LRPCTU]')
    options=dict(aliases=aliases,references=re.compile(pattern),extra_sources=extra)
    return options,''.join(appendix),jump('notation','Notation and earlier results')


def render():
    page=render_book('Book IV',CH,(98,53,103),front(),appendix)
    require(not re.search(r'<object|<script| (?:href|src)="(?!#)',page),'External dependency')
    require(page.count('class="eqmark"')==203,'Equation inventory')
    return page


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('output',type=Path)
    target=cli.parse_args().output.resolve()
    require(target.suffix=='.html' and ROOT not in target.parents,'Use a scratch HTML outside the repository.')
    doc=render()
    target.write_text(doc,encoding='utf-8')
    print(target,len(doc.encode()),sha(doc.encode()))
