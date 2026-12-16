"""Make one standalone Book VIII, Chapters 23–24 reading copy, using Pandoc only at build time.

python3 -B Tools/book8_reader.py /tmp/Primorial_Theory_Book_VIII.html
"""
import argparse
from html import escape
from pathlib import Path
import re

from book1_reader import REF, jump, unit_id, render_book
from corpus import ROOT, require, sha
from physical_mirror_reader import convert_math
from register_notation import html_text

CH = {'CH23': 'The master theorem of arithmetic Haarness',
      'CH24': 'Applications, exact limits and research frontier'}


def addresses():
    """Calculate output parity of the two launch pairs in the chapter opening."""
    yields=(9,1,1,9)
    out=['<svg viewBox="0 0 280 218" role="img" aria-labelledby="sample-title sample-desc">',
         '<title id="sample-title">Two launches with equal input parity</title>',
         '<desc id="sample-desc">The first yields nine even copies and one odd copy. The second yields one even and nine odd.</desc>',
         '<g font-family="system-ui,sans-serif">']
    for i,c in enumerate(('#00675c','#af492b')):
        out.append(f'<circle cx="{56+i*102}" cy="18" r="6" fill="{c}"/>'
                   f'<text x="{70+i*102}" y="23" font-size="15" font-weight="600" fill="{c}">{("Even","Odd")[i]}</text>')
    for i in (0,2):
        digits=[j%2 for j in (i,i+1) for _ in range(yields[j])]
        require(len(digits)==10,'Parity counts')
        y=63+42*i
        out.append(f'<text x="12" y="{y}" fill="#405866" font-size="15">Sites {i} and {i+1}</text>'
                   f'<text x="268" y="{y}" fill="#00675c" text-anchor="end" font-weight="650" font-size="16">{digits.count(0)*10}% even</text>')
        for j,odd in enumerate(digits):
            color=('#00675c','#af492b')[odd]
            out.append(f'<rect x="{12+26*j}" y="{y+12}" rx="3" width="22" height="32" fill="{color}"/>')
    return ''.join(out)+'</g></svg>'


def front():
    return """.device svg{max-width:245px}
    #proof-paths h3 a{font:500 1rem var(--ui)}
    .states p{max-width:66ch}.states h3{margin-top:1.55em}
    @media(max-width:620px){h1{font-size:clamp(1.9rem,10vw,2.5rem)}.device{display:block;margin:1.3rem auto 0}.device svg{max-width:235px}}
    </style></head>
<body id="top"><a href="#CH23" class="skip">Skip to Chapter 23</a><div class="wrap">
<header><div class="top"><a href="#contents">Primorial Theory</a><span>Book VIII &nbsp; / &nbsp; Chapters 23–24</span></div>
<div class="mast"><div><div class="label">Book VIII &nbsp; · &nbsp; Reading copy &nbsp; · &nbsp; 16 December 2026</div>
<h1>Synthesis and the master theorem</h1>
<p>Two populations each start half even and half odd. Every descendant keeps its parent’s parity. Yet one population ends up 90% even and the other 10% even. Which information disappeared when we counted the parents?</p>
<div class="jump"><a href="#CH23">23 · Arithmetic Haarness ↓</a><a href="#CH24">24 · Applications and exact limits ↓</a><a href="#CH23.COR008">Master theorem</a><a href="#CH24.COR007">One-colour criterion</a><a href="#inventory">Closing inventory</a><a href="#CH24.CONJ001">Open conjectures</a><a href="#analytic">Hypotheses and limits</a></div>
</div><div class="device">"""+addresses()+"""Output of ten votes per pair</div></div></header>
<div class="shelf"><nav id="contents" aria-label="Contents"><div class="eyebrow">Book VIII &nbsp; / &nbsp; Contents</div>"""


def analytic():
    src = (ROOT/'Foundations/Review/Book_VIII_Inputs.md').read_text().strip()
    maths, _ = convert_math(src)
    out = ['<section id="analytic" class="states"><div class="label">Book VIII · Reference</div>']
    for block in src.split('\n\n'):
        tag = 'h2' if block.startswith('# ') else 'h3' if block.startswith('## ') else 'p'
        parts = re.split(r'(\$[^$]+\$)', block.lstrip('# '))
        html = ''.join(maths[s] if s.startswith('$') else re.sub(
            r'CH[0-9]{2}\.[A-Z]{3,4}\d{3}', lambda m: jump(m[0],m[0]), escape(s,quote=False)) for s in parts)
        out.append(f'<{tag}>{html}</{tag}>')
    return ''.join(out)+'</section>'


def notation():
    text=r"""The reference on the quotient $G_Q=\mathbb Z/Q\mathbb Z$ is $U_Q$, uniform probability. A fixed coset has its own uniform probability. Write $[L]_Q$ for the least nonnegative remainder.

Total variation between two probabilities is $\tfrac12\sum_x|\mu(x)-\nu(x)|$. This is the largest difference in probability on a single event. An observed cell can collect many input votes. Unless otherwise specified, each address supplies one vote.

A positive odd integer $x=2u-1$ has moves $A(x)=(2x-1)/3$, $C(x)=(4x-1)/3$ and $V(x)=4x+1$, used only when integral. Either of the first two is an X move. A trit is a base-three digit. A V wait advances along its ternary clock. The physical mass of an odd integer is $(3x+1)^{-s}$ with working exponent $s=9/8$.

For a progression the moving period is $R=Q/\gcd(Q,d)$. For the survivor experiment the product $P$ runs over all primes through $p$. One row is drawn before any labels are read. In Chapter 23 H the column yields are the sums of the output masses, so normalization takes place after the votes have been added.

In Chapter 23 I–K a private clock keeps its identity hidden. A public clock discloses the prime chosen. The number of questions and the cost of choosing their addresses are separate quantities. Entropy in bits uses base two. A natural logarithm measures divergence in nats.

Write $M_x=2^x-1$. Part N tests a candidate prime exponent $p$ and uses the smaller primes $q<p$. Part P includes the last prime $q=p$. In both cases $P$ multiplies the included primes and $W$ multiplies their $M_q$. The exponent is read modulo $P$, the assembled image modulo $W$."""
    maths,_=convert_math(text)
    return ''.join('<p>'+re.sub(r'\$[^$]+\$',lambda m:maths[m[0]],p)+'</p>' for p in text.split('\n\n'))


def dependencies(db,root='CH23.COR008'):
    """Breadth-first traversal gives a shortest return path for each premise."""
    claims={row['id']:row for row in db}
    parent={root:None}
    pending=[root]
    for node in pending:
        row=claims[node]
        require(row['status']=='proved',node+' has an unresolved premise')
        for k in row['uses']:
            if k not in parent:
                parent[k]=node
                pending.append(k)
    return {k:claims[k] for k in parent},parent


def proof_index(db,back):
    chain,parent=dependencies(db)
    root='CH23.COR008'
    master=set(chain)
    require(len(master)==335,'Master theorem dependencies')
    # The other parts of Book VIII have additional premises.
    # Preserve the shortest master paths, then find shortest paths into the chapter.
    all_claims={r['id']:r for r in db}
    queue=[k for k in all_claims if k[:4] in CH]
    visited=set(queue)
    for k in queue:
        for dep in all_claims[k]['uses']:
            if dep not in visited:
                visited.add(dep)
                queue.append(dep)
                if dep not in master:
                    parent[dep]=k
    # The closing inventory also discusses earlier results outside the proof graph.
    inventory=sorted(set(back)-visited)
    for k in inventory:
        parent[k]='inventory'
        visited.add(k)
    for k in inventory:
        for dep in all_claims[k]['uses']:
            if dep not in visited:
                parent[dep]=k
                visited.add(dep)
                inventory.append(dep)
    require(set(inventory)=={'CH08.THM014','CH19.THM003','CH19.LEM003'},'Review the inventory')
    prior={k:all_claims[k] for k in visited if k[:4] not in CH}
    require(len(prior)==345 and all(c['status']=='proved' for c in prior.values()),'Review earlier premises')
    require({k for k in back if k[:4] not in CH}<=prior.keys(),'Earlier reference outside the chapter graph')
    groups=sorted({k[:4] for k in prior})
    def field(t):
        if '$' not in t:
            return html_text(t)
        formulas,_=convert_math(t)
        return ''.join(formulas[part] if part.startswith('$') else html_text(part)
                       for part in re.split(r'(\$[^$]+\$)',t))
    def refs(ids):
        return ' '.join(jump(k,k) for k in ids)
    out=['<section id="proof-paths" class="states"><div class="label">Book VIII · Dependency index</div>',
         '<h2>Following a proof to its inputs</h2>',
         '<p>The master theorem cites '+str(len(chain[root]['uses']))+' results directly. Following their inputs reaches '+
         str(len(chain)-1)+' distinct results in total. The register marks each as proved. Each has partial Lean coverage.</p>',
         '<p>Chapters 1–22 contribute '+str(len(prior))+' entries below. Each gives the hypotheses of an earlier result and links to its own inputs. Of these, 304 feed the master theorem. Their return links follow shortest paths to it. Another 38 lead to other arguments in this book. The final three are included for the closing inventory. The full proofs of earlier results are in their original books.</p>',
         '<p class="related">'+jump(root,'Read the master theorem')+' '+jump('analytic','Check the assumptions')+'</p>',
         '<div class="jump">'+''.join(jump('inputs-'+ch,'Ch. '+str(int(ch[-2:]))) for ch in groups)+'</div>']
    for ch in groups:
        out.append(f'<h3 id="inputs-{ch}">Chapter {int(ch[-2:])} &nbsp; · &nbsp; '+jump('proof-paths','Index ↑')+'</h3><ul class="refs">')
        for k,row in sorted(prior.items()):
            if k[:4]!=ch:
                continue
            via=parent[k]
            users=sorted({q for q in back.get(k,[]) if q!=via})
            links='Inputs &nbsp; '+refs(row['uses']) if row['uses'] else 'No earlier manuscript result required.'
            out.append(f'<li id="{k}"><span>{k}</span><div><strong>{field(row["title"])}</strong><br>'
                       +field(row['hypotheses'])+f'<div class="related">{links}</div>'
                       +'<div class="related">'+('Toward the master theorem' if k in master else 'Inventory reference' if k in inventory else 'Toward Book VIII')+' &nbsp; '+jump(via,via+' →')+'</div>'
                       +('<div class="related">Also used here &nbsp; '+refs(users)+'</div>' if users else '')
                       +'</div></li>')
        out.append('</ul>')
    return ''.join(out)+'</section>'


def earlier_equation(match):
    """Distinguish explicit references to other chapters from local equation numbers."""
    if match[0]=='(9)' and match.string[match.end():].startswith(' there.'):
        return 'CH07.LEM002'
    if match[0]=='(5)' and ('CH05.PROP001, equation ' in match.string[:match.start()] or
                            match.string[match.end():].startswith(' in CH05.PROP001')):
        return 'CH05.PROP001'
    after=re.match(r' (?:of|in) Chapter (\d+)\b',match.string[match.end():])
    before=re.search(r'Chapter (\d+) $',match.string[:match.start()])
    if before or after:
        ch=int((after or before)[1])
        eq=int(match[0][1:-1])
        return {(5,11):'CH05.LEM004',(5,20):'CH05.THM002',
                (22,55):'CH22.COR007',(22,19):'CH22.THM003',(5,5):'CH05.PROP001',(5,7):'CH05.LEM002',(5,19):'CH05.THM002',
                (5,23):'CH05.THM003',(7,10):'CH07.LEM002',(21,30):'CH21.PROP004'}[ch,eq]


def appendix(db, back, files, texts, refs, cites):
    aliases={f'Chapters/CH{i:02}.md':f'inputs-CH{i:02}' for i in range(1,23)}
    aliases['Chapters/CH23.md']='CH23'
    # The opening also cites earlier results as examples.
    for ch,src in texts.items():
        key=ch
        for line in src.splitlines():
            if line.startswith('### CH'):
                key=line[4:].split(' · ')[0]
            elif line.startswith(('#### ','## ')):
                key=ch
            for ref in re.findall(r'\bCH\d\d\.\w+\d\d\d\b',line):
                if ref[:4] not in CH and key not in back[ref]:
                    back[ref].append(key)
    for path in re.findall(r'\]\(\.\./(Figures/Original/[^)]+\.svg)\)',''.join(texts.values())):
        aliases[path]='fig-'+Path(path).stem
    for path in files:
        if path.endswith('.lean'):
            aliases['Lean/'+Path(path).stem+'.md']=unit_id(path)
    appendix=[analytic(),'<section id="notation" class="states"><div class="label">Book VIII · Reference</div>',
              '<h2>Notation</h2>',notation(),'</section>',proof_index(db,back)]
    extra=sorted(set(re.findall(r'\b(?:DIA|VX|GEN|PFM|ISO)\.U\d\d\b','\n'.join(texts.values()))))
    for k in extra:
        require(k in refs,'Source location missing for '+k)
        if k not in cites:
            cites.append(k)
    cites.sort()
    pattern=REF.pattern.replace('THM|COR','THM|COR|EX|CONJ').replace('[LRPCT]','[LRPCTU]')
    options=dict(aliases=aliases,references=re.compile(pattern),extra_sources=extra,outside_equations=earlier_equation)
    sections=re.findall(r'<a id="([a-z-]+)"></a>\s+#### ([I-P]) · ([^\n]+)',texts['CH23'])
    require(len(sections)==8,'Chapter 23 second half')
    menu=''.join(jump(anchor,letter+' · '+title) for anchor,letter,title in sections)
    menu+=jump('applications-a','24 · Recovering a population')+jump('applications-d','SG and ACV addresses')+jump('applications-g','Hurwitz equilibrium')
    menu+=jump('inventory','24 · Closing inventory')+jump('CH24.CONJ001','Polynomial stability')+jump('CH24.CONJ002','Late Hurwitz mass')
    return options,''.join(appendix),menu+jump('analytic','Hypotheses and limits')+jump('notation','Notation')+jump('proof-paths','Proof dependencies')


def section_map(texts, data):
    """Make both chapter tables navigable without changing the manuscript."""
    for ch in CH:
        for letter in 'ABCDEFGH':
            prefix='master' if ch=='CH23' else 'applications'
            name=f'{prefix}-{letter.lower()}'
            title='#### '+letter+' · '
            cell='| '+letter+' |'
            require(texts[ch].count(title)==1 and cell in texts[ch],ch+' section '+letter)
            texts[ch]=texts[ch].replace(title,f'<a id="{name}"></a>\n\n'+title,1).replace(
                cell,f'| [{letter}](#{name}) |',1)
    return texts, data


def render():
    page=render_book('Book VIII',CH,(131,75,146),front(),appendix,select=section_map)
    require(not re.search(r'<object|<script| (?:href|src)="(?!#)',page),'External dependency')
    require(page.count('class="eqmark"')==386,'Equation inventory')
    return page


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('output',type=Path)
    target=cli.parse_args().output.resolve()
    require(target.suffix=='.html' and ROOT not in target.parents,'Use a scratch HTML outside the repository.')
    doc=render()
    target.write_text(doc,encoding='utf-8')
    print(target,len(doc.encode()),sha(doc.encode()))
