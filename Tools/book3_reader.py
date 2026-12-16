"""Build the offline reading copy of Book III, Chapters 7–9.

python3 -B Tools/book3_reader.py /tmp/Primorial_Theory_Book_III.html
"""
import argparse
from html import escape
from pathlib import Path
import re

from book1_reader import REF, jump, unit_id, render_book
from corpus import ROOT, require, sha
from physical_mirror_reader import convert_math
from register_notation import html_text

CH = {'CH07':'The universal hereditary Baker correspondence',
      'CH08':'The multidimensional Pascal–Muhammad vector field',
      'CH09':'Generalized Fibonacci–Muhammad'}

# Keep each forward use separate from references to local equation numbers.
LATER = {
    'CH09.THM011':('CH08.THM015',49,
        r'For a fresh $u>1$ and births at exactly eight X steps, the least common exact V budget covering every phase modulo $27$ from every start is ten when the C count can vary.'),
    'CH09.PROP002':('CH08.THM016',20,
        r'Stop at the instant of the $j$th V. Two words in this cut cannot strictly extend one another. Each word in a cut of order $i+j$ splits uniquely at its $i$th V.'),
    'CH09.THM008':('CH08.THM016',38,
        r'The potential on $3^{14}$ residues satisfies $10G_{19}\ge29f$, $f(3)=6740$ and $\max f=46512$. Each block chooses from $X^jV$ with $0\le j\le18$.'),
    'CH09.THM012':('CH08.THM016',54,
        r'From the reduced root keep the exact row label $t$ in $VX^{h_1}\cdots VX^{h_t}$, even when some horizontal lengths are zero. The result here samples a finite family.'),
}


def tree():
    out=['<svg viewBox="0 0 250 210" role="img" aria-labelledby="root-title root-desc">',
         '<title id="root-title">The first fork from one</title>',
         '<desc id="root-desc">V takes one to five. Then A takes five to three and V takes five to twenty-one.</desc>']
    nodes=[(125,29,1),(125,105,5),(48,180,3),(202,180,21)]
    for i,letter,dx,dy in [(1,'V',17,5),(2,'A',-14,-6),(3,'V',14,-6)]:
        x,y,_=nodes[0 if i==1 else 1]
        a,b,_=nodes[i]
        col='#a74624' if letter=='A' else '#006b63'
        out.append(f'<path d="M{x} {y} L{a} {b}" stroke="{col}" stroke-width="2.5"/>'
                   f'<text x="{(x+a)/2+dx}" y="{(y+b)/2+dy}" text-anchor="middle" fill="{col}" font-size="17" font-family="Georgia, serif">{letter}</text>')
    for x,y,n in nodes:
        col='#a74624' if n==3 else '#006b63'
        out.append(f'<circle cx="{x}" cy="{y}" r="23" stroke="{col}" stroke-width="2" fill="#fcfcf8"/>'
                   f'<text x="{x}" y="{y+7}" font-size="22" text-anchor="middle" font-family="Georgia,serif" fill="#142f41">{n}</text>')
    return ''.join(out)+'</svg>'


def front():
    return """ .device svg{max-width:245px}
    .states p{max-width:60ch}.states h3{margin-top:1.55em}
    @media(max-width:620px){.device{display:block;margin:1.3rem auto 0}.device svg{max-width:180px}}
    </style></head>
<body id="top"><a href="#CH07" class="skip">Skip to Chapter 7</a><div class="wrap">
<header><div class="top"><a href="#contents">Primorial Theory</a><span>Book III &nbsp; / &nbsp; Chapters 7–9</span></div>
<div class="mast"><div><div class="label">Book III &nbsp; · &nbsp; Reading copy &nbsp; · &nbsp; 16 December 2026</div>
<h1>The dynamics of coprime arithmetic exploration</h1>
<p>Start at 1. One vertical move takes us to 5. From there we can turn to 3 or climb to 21. How much of that journey can we recover from the last few digits of the endpoint?</p>
<div class="jump"><a href="#CH07">Start reading ↓</a><a href="#CH08">Pascal and Muhammad</a><a href="#CH09">Fibonacci–Muhammad</a><a href="#CH09.COR003">The 29-V count</a></div>
</div><div class="device">"""+tree()+"""The first choice on the reduced tree</div></div></header>
<div class="shelf"><nav id="contents" aria-label="Contents"><div class="eyebrow">Book III &nbsp; / &nbsp; Contents</div>"""


def math_text(text):
    maths,_=convert_math(text)
    return re.sub(r'\$[^$]+\$',lambda m:maths[m[0]],text)


def appendix(db, back, files, texts, refs, cites):
    aliases={'Tools/Graft/math.js':'CH07.PROP004','Sessions/020.1.md':'CH07.PROP004',
             'Chapters/CH03.md':'CH03.PROP002','Tools/Muhammad/diagonals.js':'fig-CH09-19',
             'Chapters/CH06.md':'CH06.COR001','Figures/Original/CH06-03.svg':'earlier-pair'}
    for path in files:
        if path.endswith('.lean'):
            aliases['Lean/'+Path(path).stem+'.md']=unit_id(path)
    prior={c['id']:c for c in db if c['id'] in back and c['id'][:4] not in CH}
    route={(reader,target):num for target,(reader,num,_) in LATER.items()}
    for (reader,target),num in route.items():
        src=texts[target[:4]].split('### '+target+' · ')[1].split('\n### ')[0]
        require(reader in back[target] and r'\tag{'+str(num)+'}' in src,target+' forward reference')

    appendix=['<section id="notation" class="states"><div class="label">Book III · Reference</div>',
       '<h2>Notation and related results</h2><p>',
       math_text(r'Read words from left to right. At an odd integer $x$, $V(x)=4x+1$, $A(x)=(2x-1)/3$ and $C(x)=(4x-1)/3$. Either horizontal move X requires an integral result. Delete the loop $C(1)=1$ on the reduced tree. Use $u=(x+1)/2$ for the half-coordinate, $Z=3x+1$ for physical weight $Z^{-9/8}$. Earlier calculations at $s=3/2$ retain their stated exponent.'),
       '</p><h3 id="later">Four inputs from Chapter 9</h3><p>Each entry links to the equation used in Chapter 8 and back to the argument that needs it.</p><ul class="refs">']
    for k,(user,num,note) in LATER.items():
        appendix.append(f'<li><span>{jump(k,k)}</span><div><strong>'+jump('CH09-eq-'+str(num),'Chapter 9, equation '+str(num))+'</strong><br>'
                        +math_text(note)+'<div class="related">'+jump(user,'Return to '+user)+'</div></div></li>')
    appendix.append('</ul><h3>Inputs from Books I and II</h3><ul class="refs">')
    for k,item in sorted(prior.items()):
        users=' '.join(jump(i,i) for i in back[k])
        appendix.append(f'<li id="{k}"><span>{k}</span><div><strong>{escape(item["title"])}</strong><br>'
                        +html_text(item['hypotheses'])+f'<div class="related">{users}</div></div></li>')
    appendix.extend(['</ul><h3 id="earlier-pair">Figure 6.3 · The paired outputs</h3><div class="scroll" tabindex="0">',
                     (ROOT/'Figures/Original/CH06-03.svg').read_text().strip(),'</div>',
                     jump('CH07.COR001','Return to the paired outputs in Chapter 7'),'</section>'])
    extra=sorted(set(re.findall(r'\b(?:DIA|ISO|VX|GEN|PFM)\.U\d\d\b','\n'.join(texts.values()))))
    for k in extra:
        require(k in refs,'Source location missing for '+k)
        if k not in cites:
            cites.append(k)
    cites.sort()
    pattern=REF.pattern.replace('THM|COR','THM|COR|EX').replace('[LRPCT]','[LRPCTU]')
    options=dict(aliases=aliases,references=re.compile(pattern),extra_sources=extra,forward_eq=route)
    return options,''.join(appendix),jump('notation','Notation and related results')+jump('later','Chapter 9 inputs')


def render():
    permitted={(v[0],k) for k,v in LATER.items()}
    page=render_book('Book III',CH,(110,77,115),front(),appendix,forward=permitted)
    for target,(reader,num,_) in LATER.items():
        before=page.split(f'<article id="{reader}">')[1].split('</article>')[0]
        after=page.split(f'<article id="{target}">')[1].split('</article>')[0]
        require(f'href="#CH09-eq-{num}"' in before and f'id="CH09-eq-{num}"' in after
                and f'href="#{reader}">Return to {reader}</a>' in after, target+' navigation')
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
