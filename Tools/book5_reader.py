"""Make one standalone Book V reading copy, using Pandoc only at build time.

python3 -B Tools/book5_reader.py /tmp/Primorial_Theory_Book_V.html
"""
import argparse
from html import escape
from pathlib import Path
import re

from book1_reader import REF, jump, unit_id, render_book
from corpus import ROOT, require, sha
from physical_mirror_reader import convert_math
from register_notation import html_text

CH = {'CH13':'The Noetherian calculus of Primorial Theory',
      'CH14':'Gauss–Green and arithmetic fluid mechanics',
      'CH15':'Irreversibility and hereditary mixingness'}


def loop():
    """The actual 15-cell grid of CH14.THM001, with the central pair omitted."""
    out=['<svg viewBox="0 0 250 190" role="img" aria-labelledby="sample-title sample-desc">',
         '<title id="sample-title">Two loops, one charge</title>',
         '<desc id="sample-desc">Integer columns from 49 through 53. Primes 3, 5 and 7 increase upwards. '
         'The outside loop contributes two. The clockwise boundary of the hole contributes minus one.</desc>']
    charge=0
    for j,q in enumerate([7,5,3]):
        y=40+38*j
        out.append(f'<text x="15" y="{y+25}" font-size="15" fill="#435764" text-anchor="end">{q}</text>')
        for i,n in enumerate(range(49,54)):
            r=n%q
            sign=0 if r==0 else (1 if 2*r<q else -1)
            if (n,q)==(51,5):
                assert sign==1
                continue
            charge+=sign
            x=32+38*i
            bg=['#e6eaeb','#d2ede6','#fae2d5'][sign]
            fg=['#546675','#00665b','#a24020'][sign]
            out.append(f'<rect x="{x}" y="{y}" width="36" height="36" rx="3" fill="{bg}"/>'
                       f'<text x="{x+18}" y="{y+25}" fill="{fg}" font-size="20" text-anchor="middle">{["0","+","−"][sign]}</text>')
            if j==2:
                out.append(f'<text x="{x+18}" y="178" fill="#435764" font-size="14" text-anchor="middle">{n}</text>')
    require(charge==1,'Boundary diagram')
    out.append('<g fill="none" stroke-width="2.2" stroke-linejoin="round"><path stroke="#00665b" d="M25 33H227V159H25ZM135 27L124 33L135 39"/>'
               '<path stroke="#a24020" d="M109 79H143V113H109ZM122 73L132 79L122 85"/></g></svg>')
    return ''.join(out)


def front():
    return """.device svg{max-width:245px}
    .states p{max-width:59ch}.states h3{margin-top:1.55em}
    @media(max-width:620px){h1{font-size:clamp(1.9rem,10vw,2.5rem)}.device{display:block;margin:1.3rem auto 0}.device svg{max-width:195px}}
    </style></head>
<body id="top"><a href="#CH13" class="skip">Skip to Chapter 13</a><div class="wrap">
<header><div class="top"><a href="#contents">Primorial Theory</a><span>Book V &nbsp; / &nbsp; Chapters 13–15</span></div>
<div class="mast"><div><div class="label">Book V &nbsp; · &nbsp; Reading copy &nbsp; · &nbsp; 15 December 2026</div>
<h1>Conservation, vorticity and irreversibility</h1>
<p>Remove a single positive spin from the middle of a rectangle. Its outside boundary stays put, yet the total drops from two to one. How does the boundary detect the missing unit? The same accounting of lost mass will tell us how far a colour share can move in the arithmetic of A, C and V.</p>
<div class="jump"><a href="#CH13">Start reading ↓</a><a href="#CH13.THM001">Conservation</a><a href="#CH13-eq-22a">Repairing a permutation</a><a href="#CH14.THM001">Gauss–Green</a><a href="#CH14-eq-4a">The clockwise walk</a><a href="#CH14.THM008">Missing endpoints</a><a href="#CH15">Protected mixing</a><a href="#CH15.PROP009">Mirror pairs</a><a href="#CH15-eq-65">The 0.39-point bound</a></div>
</div><div class="device">"""+loop()+"""Outer loop +2 &nbsp; · &nbsp; Inner loop −1</div></div></header>
<div class="shelf"><nav id="contents" aria-label="Contents"><div class="eyebrow">Book V &nbsp; / &nbsp; Contents</div>"""


def notation():
    text=r"""Write $G_Q=\mathbb Z/Q\mathbb Z$ for the residue classes modulo $Q$. A move $g$ carries the mass of each input to its image. The signed defect $\mathcal B_g(\mu)=g_*\mu-\mu$ counts arrivals minus departures. When composing moves, $gh$ applies $h$ first.

On the grid, move right to increase the integer $n$ and up to increase the odd prime $q_j$. A spin is positive for $0<[n]_{q_j}<q_j/2$, negative for $q_j/2<[n]_{q_j}<q_j$, and zero at a multiple. Keep the occupied cells on the left. Outer boundaries run counterclockwise and boundaries of holes clockwise.

Read ACV words in chronological order on odd integers. A vertical move $V(x)=4x+1$ is always legal. The horizontal moves $A(x)=(2x-1)/3$ and $C(x)=(4x-1)/3$ require residues two and one modulo three respectively. Write $u=(x+1)/2$ for the half-coordinate. The working weight on positive endpoints is $(3x+1)^{-9/8}$.

In Chapter 15, letters A, B and C as colours refer to odd residues $2,0,1$ modulo three, in that order. Write $H$ for the weight of all positive odds in the closing calculation. At X budget $k$, include every reduced address from 1 using at most $k$ horizontal letters, with no bound on V moves. Count the root once. A colour error of $0.0039$ is 0.39 percentage points of normalized weight. Retain path labels whenever the population consists of words."""
    maths,_=convert_math(text)
    return ''.join('<p>'+re.sub(r'\$[^$]+\$',lambda m:maths[m[0]],p)+'</p>' for p in text.split('\n\n'))


def appendix(db, back, files, texts, refs, cites):
    aliases={'Archive/S08.md':'ARC.S08.06'}
    texts['CH14']=re.sub(r'\[([^]]+)\]\(CH05\.md\)',r'\1',texts['CH14'])
    texts['CH15']=texts['CH15'].replace('<a id="mirror-colours"></a>','')
    # The opening dictionary also cites earlier results as examples.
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
    appendix=['<section id="notation" class="states"><div class="label">Book V · Reference</div>',
              '<h2>Notation and earlier results</h2>',notation(),'<h3>Inputs from Books I–IV</h3>',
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
    page=render_book('Book V',CH,(97,52,102),front(),appendix)
    require(not re.search(r'<object|<script| (?:href|src)="(?!#)',page),'External dependency')
    require(page.count('class="eqmark"')==219,'Equation inventory')
    return page


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('output',type=Path)
    target=cli.parse_args().output.resolve()
    require(target.suffix=='.html' and ROOT not in target.parents,'Use a scratch HTML outside the repository.')
    doc=render()
    target.write_text(doc,encoding='utf-8')
    print(target,len(doc.encode()),sha(doc.encode()))
