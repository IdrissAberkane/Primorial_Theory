"""Make one standalone Book VI, Chapters 16–19 reading copy, using Pandoc only at build time.

python3 -B Tools/book6_reader.py /tmp/Primorial_Theory_Book_VI.html
"""
import argparse
from html import escape
from pathlib import Path
import re

from book1_reader import REF, jump, unit_id, render_book
from corpus import ROOT, require, sha
from physical_mirror_reader import convert_math
from register_notation import html_text

CH = {'CH16':'The geometry of arithmetic volumes',
      'CH17':'The multiscale boundary tensor',
      'CH18':'The integrated CCT and arithmetic volume rigidity',
      'CH19':'The grand cooperation of symmetries'}


def addresses():
    """The nine addresses of Figure 16.1 before reduction modulo five."""
    out=['<svg viewBox="0 0 250 190" role="img" aria-labelledby="sample-title sample-desc">',
         '<title id="sample-title">Two repeated integers</title>',
         '<desc id="sample-desc">Rows read 0, 1, 2 then 2, 3, 4 then 4, 5, 6. '
         'Both twos and both fours have a matching colour.</desc>']
    values=[]
    for j in range(3):
        for i in range(3):
            n=i+2*j
            values.append(n)
            x,y=39+58*i,9+58*j
            fg,bg={2:('#00665b','#d2ede6'),4:('#a24020','#fae2d5')}.get(n,('#344f61','#e6eaeb'))
            out.append(f'<rect x="{x}" y="{y}" width="54" height="54" rx="6" fill="{bg}"/>'
                       f'<text x="{x+27}" y="{y+36}" fill="{fg}" font-size="26" text-anchor="middle">{n}</text>')
    require((len(values),len(set(values)),len({x%5 for x in values}))==(9,7,5),'Opening address counts')
    return ''.join(out)+'</svg>'


def front():
    return """.device svg{max-width:245px}
    .states p{max-width:59ch}.states h3{margin-top:1.55em}
    @media(max-width:620px){h1{font-size:clamp(1.9rem,10vw,2.5rem)}.device{display:block;margin:1.3rem auto 0}.device svg{max-width:195px}}
    </style></head>
<body id="top"><a href="#CH16" class="skip">Skip to Chapter 16</a><div class="wrap">
<header><div class="top"><a href="#contents">Primorial Theory</a><span>Book VI &nbsp; / &nbsp; Chapters 16–19</span></div>
<div class="mast"><div><div class="label">Book VI &nbsp; · &nbsp; Reading copy &nbsp; · &nbsp; 16 December 2026</div>
<h1>Quantitative Haarness of arithmetic volumes</h1>
<p>Choose one of the nine squares with equal probability. Now choose one of the seven different numbers with equal probability. How do the frequencies change modulo five? Follow the same counting problem from a single clock to a window of primes, then ask which symmetries can share a vote.</p>
<div class="jump"><a href="#CH16">16 · Arithmetic volumes ↓</a><a href="#CH17">17 · Boundary tensor ↓</a><a href="#CH18">18 · Integrated CCT ↓</a><a href="#CH19">19 · Cooperation ↓</a><a href="#fig-CH18-15a">The fifth zero</a><a href="#CH19-eq-64a">Rare labels</a></div>
</div><div class="device">"""+addresses()+"""9 addresses &nbsp; · &nbsp; 7 integers &nbsp; · &nbsp; 5 residues</div></div></header>
<div class="shelf"><nav id="contents" aria-label="Contents"><div class="eyebrow">Book VI &nbsp; / &nbsp; Contents</div>"""


def notation():
    text=r"""Write $G_Q=\mathbb Z/Q\mathbb Z$ for the residue classes modulo $Q$ and $\mathrm e_Q(t)=\exp(2\pi i t/Q)$ for a phase. A step $h$ visits a coset of the subgroup it generates. Its period is $Q/\gcd(h,Q)$.

An address specifies a choice of all digits. A fibre collects the addresses of one output. Add their masses to compute its image mass. Divide by the total mass on a nonempty restriction of positive mass to obtain the conditional distribution.

For two probability laws on a finite set, total variation is $\tfrac12\sum_x|\mu(x)-\nu(x)|$. It equals the largest excess on an event, obtained by collecting the cells where $\mu(x)>\nu(x)$. The Haar law on a finite group gives every element the same mass.

At resolution $Q$, let $\mu_Q$ be the law obtained by grouping the votes modulo $Q$. Write $D_Q=Q\mu_Q-1$ for the signed density difference. Average its absolute value and divide by two to get the discrepancy $E_Q$. Average its square to get the energy $C_Q$. Both averages give each residue one vote.

Read ACV words in chronological order on odd integers. A vertical move $V(x)=4x+1$ is always legal. The horizontal moves $A(x)=(2x-1)/3$ and $C(x)=(4x-1)/3$ require residues two and one modulo three respectively. The half-coordinate is $u=(x+1)/2$."""
    maths,_=convert_math(text)
    return ''.join('<p>'+re.sub(r'\$[^$]+\$',lambda m:maths[m[0]],p)+'</p>' for p in text.split('\n\n'))


def appendix(db, back, files, texts, refs, cites):
    aliases={}
    texts['CH16']=texts['CH16'].replace('<a id="volume-theorem"></a>','')
    texts['CH17']=texts['CH17'].replace('<a id="compounded-energy"></a>','')
    texts['CH18']=texts['CH18'].replace('<a id="integrated-rigidity"></a>','')
    texts['CH19']=texts['CH19'].replace('<a id="grand-cooperation"></a>','')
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
    appendix=['<section id="notation" class="states"><div class="label">Book VI · Reference</div>',
              '<h2>Notation and earlier results</h2>',notation(),'<h3>Inputs from Books I–V</h3>',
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
    return options,''.join(appendix),jump('notation','Notation and earlier results')


def render():
    page=render_book('Book VI',CH,(128,69,140),front(),appendix)
    require(not re.search(r'<object|<script| (?:href|src)="(?!#)',page),'External dependency')
    require(page.count('class="eqmark"')==351,'Equation inventory')
    return page


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('output',type=Path)
    target=cli.parse_args().output.resolve()
    require(target.suffix=='.html' and ROOT not in target.parents,'Use a scratch HTML outside the repository.')
    doc=render()
    target.write_text(doc,encoding='utf-8')
    print(target,len(doc.encode()),sha(doc.encode()))
