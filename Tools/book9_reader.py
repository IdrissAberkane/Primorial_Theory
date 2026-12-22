"""Build the three chapters of Book IX in one offline HTML file.

python3 -B Tools/book9_reader.py /tmp/Primorial_Theory_Book_IX.html
"""
import argparse
from html import escape
from pathlib import Path
import math
import re

from book1_reader import REF, jump, unit_id, render_book
from corpus import ROOT, require, sha
from physical_mirror_reader import convert_math
from register_notation import html_text

CH = {ch:(ROOT/'Chapters'/f'{ch}.md').read_text().splitlines()[0].split(' · ',1)[1]
      for ch in ('CH25','CH26','CH27')}
BIBLIOGRAPHY = {
    'https://alpo.ge/remark.pdf': 'rh-proof',
    'https://leanprover-community.github.io/blog/posts/riemann-hypothesis/': 'rh-proof',
    'https://www.impan.pl/shop/en/publication/transaction/download/product/83792': 'nicolas',
}


def wheel():
    """The fifteen residues on the opening wheel. Mark an actual longest empty arc."""
    sites=[n for n in range(210) if math.gcd(n*(n+2),210)==1]
    length,start=max((b-a-1,a) for a,b in zip(sites,sites[1:]+[sites[0]+210]))
    require(len(sites)==15 and length<40,'Opening wheel')
    def at(j,r):
        angle=math.tau*(j-start-(length+1)/2)/210
        return f'{122+r*math.sin(angle):.3f}',f'{122-r*math.cos(angle):.3f}'
    svg=['<svg viewBox="0 0 244 244" role="img" aria-labelledby="wheel-title wheel-desc">',
         '<title id="wheel-title">Twin survivors in a complete block of 210</title>',
         f'<desc id="wheel-desc">The 15 green positions survive both taboos. The longest empty arc has {length} positions, marked in rust.</desc>',
         '<circle cx="122" cy="122" r="95" fill="none" stroke="#d4d7cc" stroke-width="1"/>']
    for j in range(210):
        selected=j in sites
        accent=1<=(j-start)%210<=length
        x,y=at(j,96)
        a,b=at(j,115 if selected else 108 if accent else 103)
        color='#046756' if selected else '#b74b26' if accent else '#a6b1b1'
        svg.append(f'<path d="M{x} {y}L{a} {b}" stroke="{color}" stroke-width="{2.8 if selected else 1.5}"/>')
        if selected:
            x,y=at(j,88)
            svg.append(f'<circle cx="{x}" cy="{y}" r="2.45" fill="{color}"/>')
    svg.extend(['<g text-anchor="middle" font-family="system-ui,sans-serif">',
                '<text x="122" y="106" fill="#046756" font-size="37" font-weight="550">15</text>',
                '<text x="122" y="129" fill="#294555" font-size="14">survivors in 210</text>',
                f'<text x="122" y="155" fill="#a63b1e" font-size="14" font-weight="600">{length} empty places</text>',
                '</g></svg>'])
    return ''.join(svg)


def front():
    return """.device svg{max-width:245px}
    #proof-paths h3 a{font:500 1rem var(--ui)}
    .states p{max-width:66ch;overflow-wrap:anywhere}.states h3{margin-top:1.55em}
    .minor details a{display:block}
    @media(max-width:620px){h1{font-size:clamp(1.9rem,10vw,2.5rem)}.device{display:block;margin:1.3rem auto 0}.device svg{max-width:235px}}
    </style></head>
<body id="top"><a href="#CH25" class="skip">Skip to Chapter 25</a><div class="wrap">
<header><div class="top"><a href="#contents">Primorial Theory</a><span>Book IX &nbsp; / &nbsp; Chapters 25–27</span></div>
<div class="mast"><div><div class="label">Book IX &nbsp; · &nbsp; Reading copy &nbsp; · &nbsp; 16 December 2026</div>
<h1>Arithmetic volumes, counterexamples and truth</h1>
<p>On a wheel of 210 places, fifteen starting points survive the twin-prime test through seven. How many consecutive places can we cross without seeing a survivor?</p>
<div class="jump"><a href="#CH25">25 · Arithmetic volumes ↓</a><a href="#CH26">26 · Robin’s inequality ↓</a><a href="#CH27">27 · Primorial Logic ↓</a><a href="#CH26.THM016">The sign of the gap</a><a href="#CH27.THM010">Opposite limits</a><a href="#CH27.CONJ001">The strong Primorial Conjecture</a><a href="#analytic">Guide to the proofs</a></div>
</div><div class="device">"""+wheel()+"""The longest empty stretch is marked in rust.</div></div></header>
<div class="shelf"><nav id="contents" aria-label="Contents"><div class="eyebrow">Book IX &nbsp; / &nbsp; Contents</div>"""


def guide():
    src = (ROOT/'Foundations/Review/Book_IX_Inputs.md').read_text().strip()
    maths,_=convert_math(src)
    out=['<section id="analytic" class="states"><div class="label">Book IX · Reference</div>']
    pattern=r'CH\d\d\.[A-Z]{3,4}\d{3}|(?:25|26|27)\.\(\d+[a-z]?\)'
    def render(m):
        k=m[0]
        if k.startswith('CH'):
            return jump(k,k)
        return jump('CH'+k[:2]+'-eq-'+k[4:-1],k)
    for block in src.split('\n\n'):
        tag='h2' if block.startswith('# ') else 'h3' if block.startswith('## ') else 'p'
        anchor={'## The proof of the Riemann hypothesis':' id="rh-proof"',
                '## Sources for Robin’s criterion':' id="sources-robin"',
                '## The signed prime product':' id="nicolas"',
                '## Trial laws and logical order':' id="trials"'}.get(block,'')
        html=''.join(maths[s] if s.startswith('$') else re.sub(pattern,render,escape(s,quote=False))
                     for s in re.split(r'(\$[^$]+\$)',block.lstrip('# ')))
        out.append(f'<{tag}{anchor}>{html}</{tag}>')
    return ''.join(out)+'</section>'


def proof_index(db,back):
    """Shortest paths to the first application, with incidental mentions kept distinct."""
    claims={r['id']:r for r in db}
    queue=[k for k in claims if k[:4] in CH]
    parent=dict.fromkeys(queue)
    def visit(items):
        for k in items:
            for dep in claims[k]['uses']:
                if dep not in parent:
                    items.append(dep)
                    parent[dep]=k
    visit(queue)
    cited=sorted(set(back)-parent.keys())
    for k in cited:
        parent[k]=back[k][0]
    visit(cited)
    prior={k:claims[k] for k in parent if k[:4] not in CH}
    require(all(c['status']=='proved' for c in prior.values()),'Review earlier premises')
    groups=sorted({k[:4] for k in prior})
    def field(t):
        if '$' not in t:
            return html_text(t)
        formulas,_=convert_math(t)
        return ''.join(formulas[part] if part.startswith('$') else html_text(part)
                       for part in re.split(r'(\$[^$]+\$)',t))
    def refs(ids):
        return ' '.join(jump(k,k) for k in ids)
    out=['<section id="proof-paths" class="states"><div class="label">Book IX · Dependency index</div>',
         '<h2>Following a proof to its inputs</h2>',
         f'<p>Chapters 1–24 contribute {len(prior)-len(cited)} earlier results on paths to these arguments. Each entry gives its hypotheses and links to its own inputs. Follow the return links for a shortest route to a use in this book. The full proofs appear in the earlier books.</p>',
         '<div class="jump">'+''.join(jump('inputs-'+ch,'Ch. '+str(int(ch[-2:]))) for ch in groups)+'</div>']
    if cited:
        out.append(f'<p>Another {len(cited)} entries give the context of other references in the text.</p>')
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
                       +'<div class="related">'+('Related passage' if k in cited else 'Toward Book IX')+' &nbsp; '+jump(via,via+' →')+'</div>'
                       +('<div class="related">Also cited here &nbsp; '+refs(users)+'</div>' if users else '')
                       +'</div></li>')
        out.append('</ul>')
    return ''.join(out)+'</section>'


def outside(m):
    """Resolve unlinked earlier equation references before treating numbers as local."""
    pre,post=m.string[:m.start()],m.string[m.end():]
    if m[0]=='(26)' and pre.endswith('Return to its equation '):
        return 'CH22.LEM004'
    if m[0]=='(170)' and pre.endswith('CH23.THM036, equation '):
        return 'CH23.THM036'
    if m[0]=='(19)' and post.startswith(' of Chapter 22'):
        return 'CH22.THM003'
    if pre.endswith('Chapter 5, '):
        return {'(7)':'CH05.LEM002','(9)':'CH05.LEM003','(10)':'CH05.LEM004','(12)':'CH05.LEM004'}[m[0]]
    if pre.endswith(('CH26.THM016, equation ','Chapter 26, equation ','Chapter 26, ')):
        return 'CH26-eq-'+m[0][1:-1]


def appendix(db,back,files,texts,refs,cites):
    aliases={f'Chapters/CH{i:02}.md':f'inputs-CH{i:02}' for i in range(1,25)}
    aliases.update({'Sessions/027.md':'sources-robin','Sessions/028.md':'trials'})
    aliases.update({'sources/'+key:key for key in BIBLIOGRAPHY.values()})
    for path in files:
        if path.endswith('.lean'):
            aliases['Lean/'+Path(path).stem+'.md']=unit_id(path)
    for path in re.findall(r'\]\(\.\./(Figures/Original/[^)]+\.svg)\)',''.join(texts.values())):
        aliases[path]='fig-'+Path(path).stem
    mapping={'master theorem':'CH23.COR008','Chapter 22, equation (3)':'CH22.THM001',
             'Chapter 21, equation (54)':'CH21.PROP007','Chapter 21, (54)':'CH21.PROP007',
             'Chapter 5, (10)':'CH05.LEM004','Chapter 23 N':'CH23.PROP015',
             'Chapter 26':'robin-threshold','Chapter 27':'CH27'}
    def address(m):
        name,path=m.groups()
        if path.startswith('https:'):
            require(path in BIBLIOGRAPHY,'Review bibliography for '+path)
            return '['+name.replace('*','')+'](../sources/'+BIBLIOGRAPHY[path]+')'
        if name.startswith('CH') and re.fullmatch(r'CH\d\d\.\w+\d\d\d',name):
            return name
        target=mapping.get(name,'inputs-'+path[:4])
        aliases['passage/'+target]=target
        return '['+name+'](../passage/'+target+')'
    menu=''
    for ch,src in texts.items():
        key=ch
        for line in src.splitlines():
            if line.startswith('### CH'):
                key=line[4:].split(' · ')[0]
            elif line.startswith(('#### ','## ')):
                key=ch
            for k in re.findall(r'\bCH\d\d\.\w+\d\d\d\b',line):
                if k[:4] not in CH and key not in back[k]:
                    back[k].append(key)
        for label,target in mapping.items():
            if '['+label+'](' in src and '.' in target and target[:4] not in CH and ch not in back[target]:
                back[target].append(ch)
        src=src.replace('[Chapter 27](../Sessions/028.md)','[Chapter 27](CH27.md)')
        src=src.replace('[Chapter 26](CH26.md), equation (2)','Chapter 26, equation (2)')
        src=src.replace('[Chapter 26](CH26.md#robin-threshold), equation (2)','Chapter 26, equation (2)')
        src=re.sub(r'\[([^\[\]\n]+)\]\((CH\d\d\.md[^)]*|https://[^)]+)\)',address,src)
        texts[ch]=src
        parts=re.findall(r'<a id="([a-z-]+)"></a>\s+#### ([IVX]+) · ([^\n]+)',src)
        require(len(parts)=={'CH25':6,'CH26':9,'CH27':13}[ch],ch+' section inventory')
        menu+=f'<details><summary>Chapter {ch[2:]} · {len(parts)} parts</summary>'
        menu+=''.join(jump(anchor,letter+' · '+title) for anchor,letter,title in parts)+'</details>'
    pattern=REF.pattern.replace('THM|COR','THM|COR|EX|CONJ').replace(r'\(\d+',r'\(\d{1,3}')
    options=dict(aliases=aliases,references=re.compile(pattern),outside_equations=outside)
    return options,guide()+proof_index(db,back),menu+jump('analytic','Guide to the proofs')+jump('proof-paths','Proof dependencies')


def render():
    page=render_book('Book IX',CH,(202,149,400),front(),appendix)
    require(not re.search(r'<object|<script| (?:href|src)="(?!#)',page),'External dependency')
    require(page.count('class="eqmark"')==722,'Equation inventory')
    return page


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('output',type=Path)
    target=cli.parse_args().output.resolve()
    require(target.suffix=='.html' and ROOT not in target.parents,'Use a scratch HTML outside the repository.')
    doc=render()
    target.write_text(doc,encoding='utf-8')
    print(target,len(doc.encode()),sha(doc.encode()))
