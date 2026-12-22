"""Build the offline selection for prompt 37. The modular chapters remain authoritative."""
from collections import defaultdict
from html import escape
from pathlib import Path
import re
import argparse

from edition_register import edition_stamp
from corpus import ROOT, require
from edition_math import TAG, MATH
from foreword_reader import fragment
from proof_records import (Records, Render, anchor, chapter_math, raw_section,
                           clip_key, unit_key, load_unit, FOLD)

TOOLS=ROOT/'Tools'
CUTS={'CH02.THM001':201,'CH25.COR001':550,'CH25.THM004':978,'CH26.THM005':974,
      'CH27.PROP009':3029,'CH24.COR001':230}
GROUPS=[
 ('wheel','How eight sites disappear',
  'Keep the histograms, but forget which readings came from the same integer. How small can the resulting blind spot be?',
  'CH24.LEM001 CH24.THM001 CH24.PROP001 CH24.COR001 CH24.CONJ001'),
 ('cells','From digits to probability',
  'Read one more digit. Each old class splits into equally many daughter classes. Which quantities survive the split?',
  'CH01.LEM001 CH01.THM001 CH10.THM001 CH10.THM002'),
 ('lenses','What the demon must remember',
  'A single step determines the whole orbit. Then six marks on a wheel of thirty let us compare a broken symmetry, a gain of information and a record that lets us undo a sort.',
  'CH02.THM001 CH23.LEM013 CH23.THM019 CH23.COR015 CH23.LEM014'),
 ('currents','Conservation and hidden information',
  'Which changes can we measure at the boundary? What do repeated answers reveal about an integer that stays hidden?',
  'CH13.THM001 CH23.LEM009'),
 ('paths','What one colour can tell us',
  'Count legal paths first. Then weigh the distinct odd integers reached from 1. The last theorem gives a test for full coverage and identifies the recurrence it would take to pass it.',
  'CH08.THM001 CH24.LEM007 CH24.THM007'),
 ('prices','The cost of an empty window',
  'Slide a window through a full period. How unusual would the count at its actual position have to be if a prime pattern failed?',
  'CH25.LEM001 CH25.COR001 CH25.COR002 CH25.THM004 CH26.THM005'),
 ('waiting','A score of one and a proof',
  'An exceptional set of probability zero can still meet every finite cell. How long might we have to wait for certainty?',
  'CH27.PROP009 CH27.THM017')]
A=(0,90,112,132)
B=(35,55,77,167)
WHEELS=(35,55,77,385)


def diagram(m):
    """Match the two lists by residue while preserving their numerical order."""
    top=[x%m for x in A]
    bottom=[x%m for x in B]
    pairs=[(j,bottom.index(x)) for j,x in enumerate(top) if x in bottom]
    require(len(pairs)==(0 if m==385 else 4) and len(set(top))==len(set(bottom))==4,'wheel')
    names='The two lists modulo '+str(m)
    text=f'List I gives {", ".join(map(str,top))}. List II gives {", ".join(map(str,bottom))}.'
    s=[f'<div class="pt-panel view{m}"><svg viewBox="0 0 640 224" role="img" aria-labelledby="tit{m} desc{m}">',
       f'<title id="tit{m}">{names}</title><desc id="desc{m}">{text}</desc>']
    x=[118,258,398,538]
    colours=['#006c69','#9e2858','#814d08','#4459a1']
    curves=[f'M{x[j]},73 C{x[j]},116 {x[k]},108 {x[k]},151' for j,k in pairs]
    for j,d in enumerate(curves):
        s.append(f'<path d="{d}" stroke="#fdfcf8" stroke-width="10" fill="none"/>'
                 f'<path d="{d}" stroke="{colours[j]}" stroke-width="3.5" fill="none"/>')
    if not pairs:
        s.append('<path d="M66 112H591" stroke="#adadb4" stroke-dasharray="5 6" fill="none"/>')
    for row,(name,nums,values,y,v) in enumerate([('I',A,top,27,64),('II',B,bottom,214,160)]):
        s.append(f'<text x="35" y="{y}" text-anchor="middle" fill="#6c746f" font-size="21">{name}</text>')
        for j,(n,r) in enumerate(zip(nums,values)):
            col=colours[top.index(r)] if pairs else ('#006c69','#9e2858')[row]
            s.append(f'<text x="{x[j]}" y="{y}" text-anchor="middle" fill="#172c3c" font-size="29">{n}</text>'
                     f'<rect x="{x[j]-35}" y="{v-20}" width="70" height="40" rx="20" fill="{col}"/>'
                     f'<text class="pt-digit" x="{x[j]}" y="{v+8}" text-anchor="middle" fill="white" font-size="23">{r}</text>')
    result=('<strong>Four matches.</strong> Both rows give '+', '.join(map(str,sorted(top)))+'.'
            if pairs else '<strong>No matches.</strong> All eight residues are different.')
    return ''.join(s)+'</svg><div class="pt-match">'+result+'</div></div>'


def cover():
    choices=''.join(f'<input type="radio" name="wheel" class="pt-pick" id="mod{m}" value="{m}"'
                    +(' checked' if m==35 else '')+f'><label for="mod{m}">{m}</label>' for m in WHEELS)
    panels=''.join(map(diagram,WHEELS))
    links=''.join(f'<a href="#{key}"><span>{j:02}</span>{name}</a>'
                  for j,(key,name,_,_) in enumerate(GROUPS,1))
    return f'''<header class="pt-cover" id="experiment">
<p>Chapter 24 &nbsp; / &nbsp; An experiment with 5, 7 and 11</p>
<h1>Two lists, the same answers</h1>
<div class="pt-intro">The lists share no integers. Divide by the product of any two of the three primes and compare the remainders. Can you tell the lists apart?</div>
<figure class="pt-wheel"><fieldset><legend>Divide by</legend>{choices}{panels}</fieldset>
<figcaption>Each coloured number is a remainder. A line joins equal remainders. Try <strong>385</strong> to read all three primes together.</figcaption></figure>
<div class="pt-intro pt-question">Why does it take <a href="#CH24.LEM001">eight sites</a> to hide a difference? And why does the shortest span fall from <a href="#CH24.PROP001">167</a> to <a href="#CH24.COR001">145</a> when we allow more sites?</div></header>
<nav class="pt-links" id="contents" aria-label="Contents"><a href="#foreword"><span>Foreword</span>Before Euclid added one</a>
<div>{links}</div><div><a href="#notes"><span>Index</span>Related results</a><a href="#sources"><span>Lean</span>Checked sources</a></div>
</nav>
<div class="pt-guide">This selection keeps the book’s numbering. Follow a result number to its proof or to a short account in the index. Each Lean excerpt checks the step described beside it. Open the declaration for the code or follow the file link for its full context. <a href="#experiment">Return to the experiment ↑</a></div>'''


def routes():
    plan=(ROOT/'Foundations/ASSEMBLY.md').read_text()
    out={k:v.split(', ') for k,v in re.findall(r'^\| (fw-[a-z]+) \| (CH.*?) \|$',plan,re.M)}
    require(len(out)==5 and sum(map(len,out.values()))==19,'foreword routes')
    out['fig-F.1']=out['fw-tensor']
    out['fig-F.2']=out['fw-principles']
    return out


READ_AS={
 'CH01.LEM001':'Residue addresses','CH01.THM001':'Refining a class',
 'CH10.THM001':'Conservation','CH10.THM002':'The cost of a new digit',
 'CH02.THM001':'Why only rotations?', 'CH23.LEM013':'The parking bill',
 'CH23.THM019':'Tariffs in bits', 'CH23.COR015':'When parking is impossible',
 'CH23.LEM014':'Short recipes and reversible sorting','CH13.THM001':'Boundary currents',
 'CH23.LEM009':'The hidden integer','CH08.THM001':'Pascal and Muhammad',
 'CH25.LEM001':'Whole windows','CH25.COR001':'Twin primes','CH25.COR002':'Goldbach',
 'CH25.THM004':'Polignac','CH26.THM005':'Robin and Riemann',
 'CH27.PROP009':'Certainty','CH27.THM017':'Waiting for a certificate'}


def connect(plan):
    fw=fragment()
    back=defaultdict(list)
    for k,ids in plan.items():
        name='Figure '+k[4:] if k.startswith('fig-') else 'Foreword · '+('Maxwell’s demon' if k=='fw-perspectives' else k[3:])
        for i in ids:
            back[i].append(anchor(k,name))
        if k=='fw-perspectives':
            for start,subset in [('On the circle of thirty',ids[:1]),('Exactly one mark survives',ids[1:4]),
                                 ('Here is the second parking',ids[4:5]),('Put these questions together.',ids[5:])]:
                label=' '.join(anchor(i,READ_AS[i]) for i in subset)
                local=f'<nav class="pt-tools pt-forward" aria-label="Proofs for {READ_AS[subset[0]]}">{label}</nav>'
                fw,n=re.subn(r'(<p>'+re.escape(start)+r'.*?</p>)',lambda m:m[1]+local,fw,flags=re.S)
                require(n==1,start)
            continue
        links=' '.join(anchor(i,READ_AS[i]) for i in ids)
        nav=f'<nav class="pt-tools pt-forward" aria-label="From {name}"><span>Read the proofs</span> {links}</nav>'
        pattern=(rf'(<figure id="{re.escape(k)}".*?)(</figure>)' if k.startswith('fig-') else
                 rf'(<h2 id="{k}">.*?</h2>)()')
        fw,n=re.subn(pattern,lambda m:m[1]+nav+m[2],fw,flags=re.S)
        require(n==1,k+' route')
    return fw,back


def introductions(r):
    def take(ch,a,b):
        return raw_section(r.lines['CH'+ch],a,b)
    return {
     'CH24.LEM001':take('24',66,66)+r"""

In the opening experiment $d=3$ and $t=2$. Give each list mass $1/4$ at each of its four sites. The total variation distance $\operatorname{TV}(\mu,\nu)=\tfrac12\sum_x|\mu(x)-\nu(x)|$ is one, its largest possible value. Yet every two-coordinate histogram agrees.

**Where the lists come from.** Form every sum of a subset of $35,55,77$. The empty sum and the three sums of two terms make list I. The three singletons and the sum of all three terms make list II. To match residues modulo 55, put 55 in the subset if absent, or take it out if present. This switches lists and leaves the remainder unchanged. Each of the other two divisors gives its own pairing. The three pairings disagree about which entries belong together.""",
     'CH01.THM001':take('01',164,183),
     'CH10.THM001':r"""A complete block visits each residue once. Its entropy is the largest the resolution permits. The next theorem asks how much of the new capacity a fixed population actually uses. Here $G_Q$ is the residue group modulo $Q$, $U_Q$ its uniform law and logarithms are natural.""",
     'CH02.THM001':r"""Write $N=\prod_{q\in F}m_q$ with $m_q$ the full power of prime $q$ in $N$. A shift on one axis changes just that prime-power residue. Their sum recovers the successor.""",
     'CH23.LEM013':take('23',3258,3272),
     'CH23.COR015':r'''A public reading at an odd prime $q$ asks whether $2[n]_q<q$. The answer word $Y$ is the list of replies for one hidden integer $n$. Use the list from CH23.THM016 for a sufficiently large integer $u$ and fixed integer $A\ge1$. Write $N_*=4u^2$, $T=\lceil\log_2 N_*\rceil$ and split the integers from one to $N_*$ into $b=T^{A+1}$ consecutive tiles as evenly as possible. The tile label is $Z(n)=\lfloor(n-1)b/N_*\rfloor$. On intervals of length at least $\lambda N_*$ for fixed $0<\lambda\le1$, CH23.THM017 gives $I_2(Y;Z)\ll_{\lambda,A}T^{-A}$. The restriction to families selected using the published replies is essential.''',
     'CH08.THM001':take('08',61,69).removeprefix('**Statement.** ').split(' With $')[0],
     'CH24.LEM007':r"""On odd integers the inverse operations are $A(x)=(2x-1)/3$ and $C(x)=(4x-1)/3$ when integral, and $V(x)=4x+1$."""+'\n\n'+take('24',1171,1171).split(' The VX stages')[0],
     'CH25.COR001':r"""For a twin pair, let $S_z(u)$ count the translated starts $n+u$ whose two endpoints avoid all prime divisors through $z$. The physical window has $u=0$."""+'\n\n'+take('25',464,480).removeprefix('**Statement.** '),
     'CH25.COR002':take('25',564,579).removeprefix('**Statement.** ')+r"""

Write $V_G$ for the fraction of surviving distances in a full period and $\mu_b=H_b V_G$ for the mean core count.""",
     'CH25.THM004':take('25',867,885).removeprefix('**Statement.** '),
     'CH26.THM005':r"""For $n=\prod_q q^{a_q}$ write $\sigma(n)$ for its divisor sum and $R(n)=\sigma(n)/n$. The product of the projective spaces over the prime fields has $\sigma(n)$ equally likely points under $\mathsf H_n$. Its open chart $C_n$ has $n$ points. Let $\mu_n$ be uniform on this chart. The gain $g(q,j)$ is the increase in $\log R$ when the exponent of $q$ rises from $j-1$ to $j$. A record beats every smaller integer in $R$.""",
     'CH27.PROP009':take('27',2569,2589)+r"""

In increasing order let $q_j$ be the odd primes and $M_k$ the product of the first $k$. The cell $C_k(a)$ fixes a residue modulo $M_k$. Its score is $U(A\cap C_k(a))/U(C_k(a))$. The stopping time $\tau$ is the first stage when **every** continuation in the cell gives the same answer, with value infinity if no stage decides."""
    }
def return_links(ids):
    return '<nav class="pt-tools">'+' '.join(anchor(i,i) for i in ids)+'</nav>'


def notes(r,refs):
    raw={}
    for i in sorted(refs):
        title=r.sources[i].splitlines()[0].split(' · ',1)[1]
        line=r.lines[i[:4]][int(r.index[i]['plain'])-1]
        text=re.sub(r'^\*\*In plain English[.:]?\*\*\s*','',line)
        raw[i]=(title,FOLD.sub(lambda m:m[1],text))
    table=chapter_math('Notes','\n\n'.join(v for row in raw.values() for v in row))
    def inline(t):
        result=[]
        a=0
        for match in MATH.finditer(t):
            result.extend([escape(t[a:match.start()]),table[match[0]]])
            a=match.end()
        result.append(escape(t[a:]))
        return re.sub(r'\*+([^*]+)\*+',r'<em>\1</em>',''.join(result))
    out=[heading('notes','Related results','These are the manuscript’s plain-English accounts of results cited elsewhere in this selection. The links below each entry lead back to the passages that use it.')]
    for i,(title,body) in raw.items():
        out.append(f'<section class="pt-entry" id="note-{i}"><div class="pt-face">{i} · {r.state(i)}</div>'
                   f'<h3>{inline(title)}</h3><p>{inline(body)}</p>{return_links(refs[i])}</section>')
    return '\n'.join(out)+'</section>'


def heading(key,title,lead):
    return (f'<section class="pt-reading" id="{key}"><div class="pt-byline"><span>Primorial Theory</span>'
            f'{anchor("contents","Contents ↑")}</div><h2>{escape(title)}</h2><p class="pt-lead">{escape(lead)}</p>')


def sources(r,contexts):
    out=[heading('sources','Checked sources',f'Each file is reproduced in full. Follow a declaration back to see the mathematical step it checks. The files were checked with Lean {r.toolchain}.')]
    for p in sorted(contexts):
        back=' '.join(anchor(clip_key(c),c['claim']+' · '+c['ordinal']) for c in contexts[p])
        out.append(f'<section class="pt-entry" id="{unit_key(p)}"><div class="pt-face">Lean · {Path(p).name}</div>'
                   f'<nav class="pt-tools">{back}</nav><details><summary>Read the full file</summary>'
                   f'<pre tabindex="0"><code>{escape(load_unit(p),quote=False)}</code></pre></details></section>')
    return '\n'.join(out)+'</section>'


def build(foreword_first=False):
    r=Records()
    plan=routes()
    fw,back=connect(plan)
    order=[i for *_,items in GROUPS for i in items.split()]
    active=set(order)
    require(len(order)==len(active)==26 and set(back)<active,'selection')
    require(set(r.scope)=={(i,c['ordinal']) for i in order for c in r.clips[i]},'scope of checks')
    intro=introductions(r)
    pieces={i:r.section(i,CUTS.get(i)) for i in order}
    paths={p for i in order for p in r.figures(i)}
    pics={'fig-'+r.plates[p]['label'] for p in paths}
    contexts=defaultdict(list)
    for i in order:
        for c in r.clips[i]:
            contexts[c['unit']].append(c)
    engines={}
    rest=defaultdict(list)
    for ch in sorted({i[:4] for i in order}):
        rows=[i for i in order if i.startswith(ch)]
        source='\n\n'.join(intro.get(i,'')+'\n\n'+pieces[i] for i in rows)
        for p in sorted({p for i in rows for p in r.figures(i)}):
            if '../'+p+')' in source and re.search(r'^!\[.*?\]\(\.\./'+re.escape(p)+r'\)$',source,re.M):
                continue
            n=int(r.plates[p]['line'])
            cap=raw_section(r.lines[ch],n,n+2)
            require(cap.startswith('![') and '../'+p+')' in cap,'outside plate '+p)
            rest[next(i for i in rows if p in r.figures(i))].append(cap)
            source+='\n\n'+cap
        eq={ch+'-eq-'+t for t in TAG.findall(source)}
        engines[ch]=Render(r,ch,chapter_math(ch,source),active,eq,pics,contexts)
    sections=[]
    refs=defaultdict(list)
    for j,(key,title,lead,items) in enumerate(GROUPS):
        parts=[heading(key,title,lead)]
        ids=items.split()
        for k,i in enumerate(ids):
            obj=engines[i[:4]]
            obj.external.clear()
            if i in intro:
                parts.append('<div class="pt-setup" id="setup-'+i+'"><div class="pt-face">Setting</div>'+
                             obj.blocks(intro[i])+'</div>')
            links=list(back[i])
            if key=='wheel':
                links.append(anchor('experiment','The two lists'))
            links.append(anchor('contents','Contents ↑'))
            if k+1<len(ids):
                links.append(anchor(ids[k+1],'Next · '+ids[k+1]+' ↓'))
            elif j+1<len(GROUPS):
                links.append(anchor(GROUPS[j+1][0],GROUPS[j+1][1]+' ↓'))
            footer='<footer class="pt-tools">'+' '.join(links)+'</footer>'
            setting=i if i in intro else {'CH24.THM007':'CH24.LEM007','CH27.THM017':'CH27.PROP009',
                                         'CH10.THM002':'CH10.THM001','CH23.THM019':'CH23.LEM013'}.get(i)
            if key=='wheel':
                setting='CH24.LEM001'
            article=obj.article(i,pieces[i],footer,'setup-'+setting if setting else None)
            landmarks={'CH02.THM001':('Peano rigidity','peano-rigidity'),
                       'CH23.LEM014':('The Kolmogorov layer','kolmogorov-layer'),
                       'CH23.THM019':('Comparing bits with escaping moves','lift-price')}
            if i in landmarks:
                label,target=landmarks[i]
                mark='<p><strong>'+label+'.</strong>'
                require(article.count(mark)==1,i+' heading')
                article=article.replace(mark,f'<p id="{target}"><strong>{label}.</strong>')
                article=article.replace('</nav></header>',' '+anchor(target,label)+'</nav></header>')
            parts.append(article)
            for cap in rest[i]:
                parts.append(obj.blocks(cap))
            for u in sorted(obj.external):
                refs[u].append(i)
        sections.append('\n'.join(parts)+'</section>')
    require(sorted(p for obj in engines.values() for p in obj.pics)==sorted(paths),'plate coverage')
    css='\n'.join((TOOLS/f).read_text() for f in ('foreword.css','math_reader.css','proof_reader.css'))
    js=(TOOLS/'primorial_tensor.js').read_text()
    version,stamp,iso=edition_stamp()
    line=('<a href="#fw-perspectives">Maxwell’s demon</a> · <a href="#contents">Contents</a>'
          if foreword_first else 'Selected proofs')
    mast=f'<div class="fw-mast pt-title"><strong>Primorial Theory</strong><span>{version} · {line}</span></div>'
    front=[fw,cover()] if foreword_first else [cover(),fw]
    turn=('<div class="pt-turn"><a href="#foreword">Foreword ↑</a>' if foreword_first else
          '<div class="pt-turn"><a href="#contents">Contents ↑</a>')
    content='\n'.join([mast,*front,turn+'<a href="#wheel">First proof ↓</a></div>',
                       *sections,notes(r,refs),sources(r,contexts)])
    print(len(order),'results,',len(paths),'plates,',len(refs),'notes,',len(contexts),'Lean files,',
          len(r.scope),'checks,',content.count('<math '),'math nodes')
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="version" content="{version}">
<meta name="date" content="{iso}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'">
<title>Primorial Theory · {version} · Foreword and selected proofs</title><style>{css}</style></head>
<body><main id="start">{content}
<footer class="fw-mast"><span>Primorial Theory · {version} · {stamp}</span><a href="#contents">Contents ↑</a></footer>
</main><script>{js}</script></body></html>
'''


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--foreword-first',action='store_true')
    args=parser.parse_args()
    dest=args.output.resolve()
    require(ROOT not in dest.parents and dest.suffix=='.html','Write an HTML selection outside the source tree')
    dest.write_text(build(args.foreword_first),encoding='utf-8')
