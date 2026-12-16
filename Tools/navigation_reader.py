"""Build the standalone navigation atlas. No combined chapter or proof rendering.

python3 -B Tools/navigation_reader.py /tmp/Primorial_Theory_Navigation.html
The optional script assists with lookup. All links and destinations are static.
"""
from collections import Counter, defaultdict
from html import escape
import json
from pathlib import Path
import re
import sys

from corpus import ROOT, require, sha
from edition_register import read
from math_probe import MATH, TAG
from navigation import derive, manuscript, rows, terms
from navigation_equations import convert
from navigation_openings import select
from navigation_plates import image
from navigation_plain import extract
from physical_mirror_reader import convert_math
from register_notation import html_text

TYPES={'THM':'Theorem','LEM':'Lemma','PROP':'Proposition','COR':'Corollary','EX':'Example','CONJ':'Conjecture'}
FILES=('edition-manifest.json','edition-claims.tsv','edition-excerpts.tsv','edition-evidence.tsv')
TOOLS=ROOT/'Tools'


def link(k,label=None,css=''):
    c=f' class="{css}"' if css else ''
    return f'<a href="#{escape(k)}"{c}>{escape(label or k)}</a>'


def choices(pairs,css='jump'):
    return '<div class="'+css+'">'+''.join(link(k,name) for k,name in pairs)+'</div>'


def refs(label,ids,view=lambda x:x):
    content=''.join(link(i,view(i)) for i in ids)
    return '<div class="refs"><span>'+escape(label)+'</span>'+content+'</div>' if content else ''


def searchable(label):
    require(not any(ch in label for ch in '$\\'),label)
    return ' data-find="'+escape(label)+'"'


def findtext(label):
    return label.replace('$(p,p^2]$','from p to its square').replace(r'$K\log^2 K$','K log squared K')


def heading(k,num,title,sub=''):
    return f'''<section id="{k}"><div class="titleline"><div><span class="label">{num}</span>
<h2>{title}</h2></div>{link('toc','↑ Books','up')}</div>'''+(f'<p>{sub}</p>' if sub else '')


def caption(r):
    s=r['caption']
    key=r['label']
    lead=re.match(r'^\*+Figure '+re.escape(key)+r'\.\**\s*',s)
    require(lead,key+' caption prefix')
    s=s[lead.end():]
    if lead[0].strip().endswith('.'):
        require(s.endswith('*'),key+' caption suffix')
        s=s[:-1]
    return re.sub(r'\[([^][\n]+)\]\(\.\./[^)\n]+\)',r'\1',s)


def chart():
    # The upper row weighs windows. The lower row counts marks within windows.
    n=[36,108,66]
    visits=[(j+1)*v for j,v in enumerate(n)]
    require(sum(n)==210 and sum(visits)==450 and visits==[36,216,198],'Marked visit comparison')
    g=['''<svg viewBox="0 0 425 230" role="img" aria-labelledby="bars-t bars-d" xmlns="http://www.w3.org/2000/svg">
<title id="bars-t">One, two or three passing positions in a window of thirty</title>
<desc id="bars-d">Uniform windows yield counts 36, 108, 66 out of 210. Marked visits weight the same windows by their survivor counts, yielding 36, 216, 198 out of 450.</desc>
<g fill="#e1f3eb" font-family="system-ui,sans-serif" font-size="15">''']
    for i,(name,values) in enumerate([('Windows',n),('Marked visits',visits)]):
        y=24+i*91
        g.append(f'<text x="0" y="{y}">{name}</text><text x="424" y="{y}" text-anchor="end">{sum(values)} total</text>')
        x=0
        for val,color in zip(values,('#b8e4d7','#fcdfac','#ffac7e')):
            w=425*val/sum(values)
            g.append(f'<rect x="{x:.2f}" y="{y+12}" width="{w-2:.2f}" height="42" rx="2" fill="{color}"/>'
                     f'<text x="{x+w/2-1:.2f}" y="{y+39}" font-weight="650" fill="#132f37" text-anchor="middle">{val}</text>')
            x+=w
    for x,label,col in [(1,'1 pass','#b8e4d7'),(145,'2 passes','#fcdfac'),(294,'3 passes','#ffac7e')]:
        g.append(f'<rect x="{x}" y="198" width="13" height="13" rx="1" fill="{col}"/><text x="{x+21}" y="210">{label}</text>')
    return ''.join(g)+'</g></svg>'


def front():
    menu=[('toc','Books'),('definitions','Definitions'),('theorems','Results'),('dependencies','Dependencies'),
          ('equations','Equations'),('figures','Figures'),('formal','Lean')]
    return '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Primorial Theory · A reader’s atlas</title><style>'''+(TOOLS/'navigation.css').read_text()+'''</style></head>
<body id="top"><a class="skip" href="#toc">Skip to contents</a>
<header><div class="k"><span>A reader’s atlas</span><span>Books I–IX &nbsp; / &nbsp; 16 December 2026</span></div>
<div class="mast"><div><span class="label">The nine books in 27 chapters</span><h1>Primorial Theory</h1>
<p class="lede">Follow a question from its first definition to the equations, figures and checks behind a result.</p>
<p>Choose a chapter for its opening and a plain-English account of each result. This atlas indexes the manuscript. Full proofs belong to the book.</p>
<div class="refs"><a href="#toc">Browse the books ↓</a><a href="#conjectures">Three open conjectures</a></div>
</div><div class="cover"><h3>Which window does a survivor see?</h3>
<p>Test thirty consecutive pairs of integers two apart against the primes through seven. A window with three passes has three chances to be found when you start at a passing site.</p>'''+chart()+'''
<a href="#window">Follow the calculation through three books →</a></div></div></header>
<nav aria-label="Atlas"><div class="bar">'''+choices(menu,'navlinks')+'''
<form hidden id="lookup" role="search"><input type="search" id="query" placeholder="Title, ID or equation" autocomplete="off" aria-label="Find a result, figure, equation or term" aria-controls="search-results" aria-expanded="false">
<button type="submit">Find</button><div hidden id="search-results"><div aria-live="polite" id="matches-count"></div><ol id="matches"></ol></div>
</form></div></nav><main>'''


class Atlas:
    def __init__(self):
        raw={'Ledger/'+name:(ROOT/'Ledger'/name).read_text() for name in FILES}
        derive(raw)
        for f in ('navigation.tsv','navigation-links.tsv'):
            require((ROOT/'Ledger'/f).read_text()==raw['Ledger/'+f],f+' stale, run project.py refresh')
        self.reg={r['id']:r for r in rows(raw['Ledger/navigation.tsv'])}
        self.by=defaultdict(list)
        self.back=defaultdict(list)
        for r in rows(raw['Ledger/navigation-links.tsv']):
            a,b,k=r['source'],r['target'],r['relation']
            self.by[a,k].append(b)
            self.back[b,k].append(a)
        self.chapters=json.loads(raw['Ledger/edition-manifest.json'])['chapters']
        self.db={r['id']:r for r in json.loads((ROOT/'Ledger/claims.json').read_text())}
        self.ledger={r['id']:r for r in rows(raw['Ledger/edition-claims.tsv'])}
        self.terms={i:(label,meaning,uses) for i,label,meaning,uses in terms()}
        self.clips={'lean-'+r['claim']+'-'+r['ordinal']:r for r in rows(raw['Ledger/edition-excerpts.tsv'])}
        self.plates={'fig-'+r['label']:r for r in rows(raw['Ledger/edition-evidence.tsv'])
                     if r['kind'] in {'figure','supplement'}}
        self.forward=read('forward')
        self.openings={}
        self.summaries={}
        self.displays={}
        self.books={}
        self.labels={k:v['label'] for k,v in self.reg.items()}
        for ch in self.chapters:
            cid=ch['id']
            self.books['book-'+ch['book']]=ch['book']
            body=manuscript(ch)
            counts=Counter()
            for kind,pos,s in select(cid,body):
                counts[kind]+=1
                k=kind+'-'+cid+('-'+str(counts[kind]) if counts[kind]>1 else '')
                # An equation already has a unique atlas entry. Refer to it
                # from the opening, preserving the original in that entry.
                self.openings[k]=s
            for i in ch['results']:
                self.summaries[i]=extract(body,ch,self.ledger[i])
            self.displays[cid]=convert(cid,body)
        self.blocks={k:caption(r) for k,r in self.plates.items()}
        strings=[*self.openings.values(),*self.summaries.values(),*self.labels.values(),*self.blocks.values()]
        strings.extend(v[1] for v in self.terms.values())
        strings.extend(r['resolution'] for r in self.forward)
        strings.extend(r['hypotheses'] for r in self.db.values())
        s='\n'.join(strings)
        require(s.count('$')==sum(m[0].count('$') for m in MATH.finditer(s)),'Math boundaries in atlas')
        rawtex=dict.fromkeys(m[0] for m in MATH.finditer(s) if not TAG.search(m[0]))
        self.formulas,_=convert_math('\n'.join(rawtex))
        for key in self.formulas:
            m=MATH.fullmatch(key)
            source=(m[1] or m[2]).strip()
            self.formulas[key]=re.sub(r'(<annotation encoding="application/x-tex">).*?(</annotation>)',
                lambda hit:hit[1]+escape(source,quote=False)+hit[2],self.formulas[key],flags=re.S)

    def fmt(self,s,cid='',record=False):
        def words(s):
            v=html_text(s) if record else escape(s,quote=False)
            v=v.replace('[master theorem](CH23.md)',link('CH23','master theorem'))
            v=re.sub(r'\*\*(.*?)\*\*',r'<strong>\1</strong>',v)
            v=re.sub(r'\*([^*]+)\*',r'<em>\1</em>',v)
            if cid and not record:
                def jump(m):
                    label=m[0]
                    if label.startswith('Figure '):
                        dest='fig-'+label[7:]
                    elif label.startswith('('):
                        dest=cid+'-eq-'+label[1:-1]
                    elif label.startswith('CH'):
                        dest=label
                    else:
                        dest=cid+'.'+label
                    return link(dest,label) if dest in self.reg else label
                v=re.sub(r'\b(?:CH\d\d\.)?(?:PROP|LEM|THM|COR|EX|CONJ)\d{3}\b|Figure \d+\.\d+[a-z]?\b|(?<!\w)\(\d+[a-z]?\)',jump,v)
            return v
        out=[]
        start=0
        for match in MATH.finditer(s):
            out.append(words(s[start:match.start()]))
            tag=TAG.search(match[0])
            if tag:
                label=tag[1]
                out.append('<div class="display"><div class="scroll" tabindex="0">'+self.displays[cid][label]+'</div>'+
                           link(cid+'-eq-'+label,'('+label+')','code')+'</div>')
            else:
                out.append(self.formulas[match[0]])
            start=match.end()
        out.append(words(s[start:]))
        return ''.join(out)

    def aliases(self,i):
        out=[]
        for k in self.by[i,'alias']:
            # Both #old-name and the permanent result/section route are usable.
            out.append('<div class="small">'+link(k,'Section link')+
                       f' <span class="alias" id="{k}">'+link(i,'↩ '+k.replace('-',' '))+'</span></div>')
        return ''.join(out)

    def books_index(self):
        yield '''<section id="toc"><div class="titleline"><div><span class="label">01 · Contents</span>
<h2>The nine books</h2></div><a class="up" href="#top">↑ Top</a></div>
<p>Choose a chapter below. A result links to the arguments it uses and the results that use it. Each numbered display, illustration and Lean check has its own address.</p>
<div class="shelf">'''
        for book,n in self.books.items():
            yield f'<article class="book" id="{book}"'+searchable('Book '+n+' · '+self.labels[book])+'>'
            yield f'<div class="label">Book {n}</div><h3>'+self.fmt(self.labels[book])+'</h3>'
            for cid in self.by[book,'contents']:
                yield f'<a href="#{cid}"><b>{cid[2:]}</b><span>'+self.fmt(self.labels[cid])+'</span></a>'
            yield '</article>'
        yield '</div></section>'
        yield heading('window','From the whole window to a marked visit','A worked route · Books VII, VIII and IX')
        yield '''<p>A pair passes if neither member is divisible by 2, 3, 5 or 7. There are fifteen passing starts on the circle of 210. A window is a run of thirty consecutive starts on that circle.</p>
<p><strong>Book VII.</strong> The <a href="#CH22.THM001">joint law of translated windows</a> counts every start once. In <a href="#CH22-eq-3">Chapter 22 (3)</a> the coefficient of each power of the variable gives the fraction of windows with that many passes.</p>
<p><strong>Book VIII.</strong> Choose a window and one of its thirty positions, both uniformly. Only 450 of these 6,300 choices mark a pass. Condition on that event and each successful choice has the same weight. In the <a href="#CH23.THM036">price formula</a> of <a href="#CH23-eq-170">Chapter 23 (170)</a>, only the cost of the event enters because the law inside it is unchanged.</p>
<p><strong>Book IX.</strong> The three nonzero frequencies in <a href="#CH25-eq-4b">Chapter 25 (4b)</a> count windows. Weighting each count by its number of passes counts marked visits. Of the 450 possible marks, 198 lie in windows with three passes. Their share rises from 66 out of 210 to 198 out of 450.</p>'''
        yield choices([('fig-25.1a','See the windows'),('CH25-eq-4c','Read the polynomial'),('lean-CH25.LEM001-3','Check the counts'),('CH25.LEM001','Return to the lemma')])
        yield '</section>'
        yield heading('conjectures','Three open conjectures','Scope of the results')
        yield '<p>These are the three conjectures stated as such in the manuscript. A formal check beside one of them covers an auxiliary argument. The other results retain the assumptions shown in their entries.</p>'
        for i,k in zip(['CH24.CONJ001','CH24.CONJ002','CH27.CONJ001'],
                        ['Does control on small sets of coordinates bound the full error at polynomial cost?',
                         'How quickly does the weight of late arrivals decay among the odd integers reached from 1?',
                         'Can the logical problem itself determine the arithmetic trials used to measure it?']):
            require(self.db[i]['status']=='open',i+' status')
            yield '<p>'+link(i,self.labels[i])+'<br>'+k+'</p>'
        yield '</section>'

    def passage(self,cid,k):
        title=('Example' if k.endswith('-2') else 'Opening') if k.startswith('intro') else 'From Book VIII' if cid=='CH24' else 'Into Book IX'
        yield f'<div class="{self.reg[k]["kind"]}" id="{k}"><span class="label">{title}</span>'
        for block in self.openings[k].split('\n\n'):
            if block.startswith('#### '):
                yield '<h4>'+self.fmt(block[5:])+'</h4>'
            else:
                for s in re.split(r'(\$\$.*?\$\$)',block,flags=re.S):
                    if s.strip():
                        yield self.fmt(s,cid) if s.startswith('$$') else '<p>'+self.fmt(s.strip(),cid)+'</p>'
        yield '<div class="refs">'+link(cid,'Chapter '+str(int(cid[2:])))
        if k.startswith('bridge-'):
            yield link('bridge-CH25','Continue into Book IX →') if cid=='CH24' else link('bridge-CH24','← End of Book VIII')
        yield '</div></div>'

    def cross(self,i):
        for row in self.forward:
            if row['user']==i and row['uses'] in self.by[i,'uses']:
                k=row['uses']
                label=row['equation']
                yield '<p class="note">'+link(k[:4]+'-eq-'+label,'Chapter '+str(int(k[2:4]))+' ('+label+')')+' · '+self.fmt(row['resolution'],k[:4])+'</p>'

    def result(self,i):
        r=self.db[i]
        cid=i[:4]
        name=self.labels[i]
        title=findtext(name)
        kind=TYPES[i[5:-3]]
        yield f'<article class="result" id="{i}"'+searchable(i+' · '+kind+' · '+title)+'>'
        yield f'<div><div class="meta"><span class="code">{i}</span><span>{kind}</span><span class="status {r["status"]}">{r["status"]}</span></div>'
        yield '<h4>'+self.fmt(name)+'</h4><p>'+self.fmt(self.summaries[i],cid)+'</p>'
        yield '<details><summary>Hypotheses and scope</summary><p>'+self.fmt(r['hypotheses'],record=True)+'</p></details>'
        yield choices([(cid,'Chapter '+str(int(cid[2:]))),('item-'+i,'Result index'),('dep-'+i,'Dependencies')],'refs')
        yield self.aliases(i)+'</div><aside>'
        yield refs('Uses',self.by[i,'uses'])
        yield refs('Used by',self.back[i,'uses'])
        yield from self.cross(i)
        if i=='CH25.LEM001':
            yield choices([('window','Worked route'),('CH22-eq-3','22 (3)'),('CH23-eq-170','23 (170)')],'refs')
        yield refs('Equations',self.by[i,'equation'],lambda x:'('+self.labels[x]+')')
        yield refs('Figures',self.by[i,'figure'],lambda x:x[4:])
        yield refs('Lean checks',self.by[i,'check'],lambda x:'§'+x.split('-')[-1])
        yield refs('Units',self.by[i,'context'],lambda x:x[5:])
        yield refs('Definitions',self.back[i,'definition'],lambda x:self.labels[x])
        if i=='CH06.COR004':
            yield refs('Notation',['symbols'],lambda x:'Symbol index')
        yield refs('Symbols',self.back[i,'symbol'],lambda x:x[4:].replace('-',' '))
        yield '</aside></article>'

    def chapter(self,ch):
        cid=ch['id']
        book='book-'+ch['book']
        n=int(cid[2:])
        title=self.fmt(ch['title'])
        yield f'<section><div id="{cid}"'+searchable(f'Chapter {n} · '+findtext(ch['title']))+'>'
        yield f'<div class="titleline"><div><span class="label">Book {ch["book"]} &nbsp; · &nbsp; Chapter {n}</span><h2>{title}</h2></div>'+link(book,'↑ Book '+ch['book'],'up')+'</div>'
        jump=[(k,'Opening' if j==0 else 'Example') for j,k in enumerate(self.by[cid,'intro'])]
        jump.extend((k,'Book IX transition') for k in self.by[cid,'bridge'])
        yield choices(jump+[(prefix+'-'+cid,label) for prefix,label in
                            [('eqs','Equations'),('plates','Figures'),('checks','Lean'),('uses','Dependencies')]])
        for k in self.by[cid,'intro']:
            yield from self.passage(cid,k)
        if cid=='CH25':
            yield from self.passage(cid,'bridge-CH25')
        yield refs('Opening equations',self.by[cid,'equation'],lambda k:'('+self.labels[k]+')')
        yield '<h3>In this chapter</h3><ul class="toclist">'
        entries=sorted(self.by[cid,'section']+ch['results'],key=lambda x:int(self.reg[x]['line']))
        for key in entries:
            if key.startswith('sec-'):
                yield '<li class="group">'+link(key,self.labels[key])+'</li>'
            else:
                yield f'<li><span class="code">{key}</span><a href="#{key}">'+self.fmt(self.labels[key])+'</a></li>'
        yield '</ul></div>'
        for j,key in enumerate(entries):
            if key.startswith('sec-'):
                yield f'<div class="sec" id="{key}"'+searchable('Chapter '+str(n)+' · '+self.labels[key])+'><h4>'+escape(self.labels[key])+'</h4>'
                following=next((k for k in entries[j+1:] if not k.startswith('sec-')),None)
                previous=next((k for k in entries[:j][::-1] if not k.startswith('sec-')),None)
                yield choices([(cid,'Chapter '+str(n))]+[(k,k) for k in [previous,following] if k],'refs')
                yield self.aliases(key)+'</div>'
            else:
                yield from self.result(key)
        if cid=='CH24':
            yield from self.passage(cid,'bridge-CH24')
        prev=f'CH{n-1:02}' if n>1 else 'toc'
        nex=f'CH{n+1:02}' if n<27 else 'definitions'
        yield choices([(prev,'← '+('Chapter '+str(n-1) if n>1 else 'Books')),(cid,'↑ Chapter '+str(n)),
                       (nex,('Chapter '+str(n+1) if n<27 else 'Definitions')+' →')],'steps')+'</section>'
# More index views of the same address plan.

    def definitions(self):
        yield heading('definitions','Definitions and symbols','02 · Reference',
                      'Follow a result number to see where a term is used. Each result links back to the definitions and symbol groups that cite it.')
        groups=defaultdict(list)
        for k,r in sorted(self.terms.items(),key=lambda x:x[1][0].casefold()):
            if k.startswith('def-'):
                groups[r[0][0].upper()].append(k)
        yield choices([('letter-'+g,g) for g in groups]+[('symbols','Symbols')])
        groups['Symbols']=[k for k in self.terms if k.startswith('sym-')]
        for title,ids in groups.items():
            dest='symbols' if title=='Symbols' else 'letter-'+title
            yield f'<div class="paged" id="{dest}"><h3>{title}</h3>'+link('definitions','↑ Definitions','up')+'</div>'
            for k in ids:
                label,meaning,uses=self.terms[k]
                term='Symbols · '+k[4:].replace('-',' ') if k.startswith('sym-') else label
                yield f'<article class="term" id="{k}"'+searchable(term)+'><h4>'+self.fmt(label)+'</h4><div><p>'+self.fmt(meaning)+'</p>'
                yield refs('See',uses)+'</div></article>'
        yield '</section>'

    def theorem_index(self):
        yield heading('theorems','Result index','03 · By kind and title')
        group=defaultdict(list)
        for i in self.ledger:
            group[i[5:-3]].append(i)
        yield choices([('kind-'+k,TYPES[k]+'s · '+str(len(group[k]))) for k in TYPES])
        for kind,name in TYPES.items():
            yield f'<div class="paged" id="kind-{kind}"><h3>{name}s</h3>'+link('theorems','↑ Result index','up')+'</div>'
            yield '<ul class="items">'
            for i in sorted(group[kind],key=lambda k:self.labels[k].casefold()):
                yield f'<li class="item" id="item-{i}"><a href="#{i}"><span class="code">{i}</span><span>'+self.fmt(self.labels[i])+'</span></a></li>'
            yield '</ul>'
        yield '</section>'

    def atlas_menu(self,prefix):
        return choices([(prefix+'-'+c['id'],c['id'][2:]) for c in self.chapters])

    def page(self,ch,prefix):
        cid=ch['id']
        return (f'<div class="paged" id="{prefix}-{cid}"><div><span class="label">Chapter {int(cid[2:])}</span>'
                '<h3>'+self.fmt(ch['title'])+'</h3></div>'+link(cid,'↑ Chapter','up')+'</div>')

    def routes(self):
        yield heading('dependencies','Dependencies','04 · In both directions',
                      'Read “Uses” for the inputs to an argument and “Used by” for its direct consequences. The four forward references enter Chapter 9 from Chapter 8. Each destination provides a return link.')
        yield self.atlas_menu('uses')
        yield '<h3>Looking ahead to Chapter 9</h3>'
        for r in self.forward:
            i,j=r['user'],r['uses']
            if j in self.by[i,'uses']:
                yield '<p>'+link(i)+' → '+link(j)+' · '+link(j[:4]+'-eq-'+r['equation'],'Read ('+r['equation']+')')+'</p>'
        for ch in self.chapters:
            yield self.page(ch,'uses')
            for i in ch['results']:
                inputs=self.by[i,'uses']
                users=self.back[i,'uses']
                yield f'<div id="dep-{i}" class="routes"><div>'+link(i,i,'code')+'</div><div>'+self.fmt(self.labels[i])
                yield refs('Uses',inputs,lambda k:'→ '+k if k in self.ledger[i]['forward'].split() else k)
                yield refs('Used by',users)
                if not inputs and not users:
                    yield '<p class="note">No direct dependencies on other numbered results.</p>'
                yield '</div></div>'
        yield '</section>'

    def equations(self):
        yield heading('equations','Numbered equations','05 · In reading order',
                      'Numbers restart in each chapter. Follow the number below a formula to its result or to the chapter opening. A wide display scrolls horizontally.')
        yield self.atlas_menu('eqs')
        for ch in self.chapters:
            cid=ch['id']
            n=int(cid[2:])
            yield self.page(ch,'eqs')
            for num,math in self.displays[cid].items():
                k=cid+'-eq-'+num
                owner=self.reg[k]['owner']
                title=f'Chapter {n} · Equation ({num}) · '+findtext(self.labels[owner])
                yield f'<article class="equation" id="{k}"'+searchable(title)+'>'
                yield f'<div class="display"><div class="scroll" tabindex="0" aria-label="Equation {num}">{math}</div><span class="code">({num})</span></div>'
                yield '<div class="refs">'+link(owner,'Opening' if owner==cid else owner)+link('eqs-'+cid,'↑ Chapter '+str(n)+' equations')
                for r in self.forward:
                    if r['uses']==owner and r['equation']==num and owner in self.by[r['user'],'uses']:
                        yield link(r['user'],'Return to '+r['user'])
                if k in ('CH22-eq-3','CH23-eq-170','CH25-eq-4b','CH25-eq-4c'):
                    yield link('window','Back to the worked route')
                yield '</div></article>'
        yield '</section>'

    def figures(self):
        yield heading('figures','Illustrations','06 · Figures and captions',
                      'Open a title to see the drawing. A figure shared by several results appears once, with a link to each of them.')
        yield self.atlas_menu('plates')
        for ch in self.chapters:
            cid=ch['id']
            yield self.page(ch,'plates')
            plates=sorted((r for r in self.plates.values() if Path(r['chapter']).stem==cid),key=lambda r:int(r['line']))
            for r in plates:
                name='Figure '+r['label']
                k='fig-'+r['label']
                yield f'<details id="{k}" class="plate"'+searchable(name+' · '+r['title'])+'>'
                yield '<summary><span class="code">'+name+'</span>'+self.fmt(r['title'])+'</summary>'
                yield '<figure><div class="scroll" tabindex="0" aria-label="'+name+'">'+image(r)+'</div>'
                yield '<figcaption>'+self.fmt(self.blocks[k],cid)+'</figcaption></figure>'
                yield refs('Return to',self.back[k,'figure'])
                if k=='fig-25.1a':
                    yield link('window','Back to the worked route','backlink')
                yield '</details>'
        yield '</section>'

    def formal(self):
        yield heading('formal','Formal checks','07 · Lean excerpts',
                      'Each excerpt verifies a specific declaration in its Lean unit. The displayed hypotheses and conclusion set its scope. Coverage of the manuscript proofs is partial. For an open conjecture the checks concern proved auxiliary statements.')
        yield self.atlas_menu('checks')
        yield '<p class="note">Each snippet identifies its source unit and line range. It may depend on earlier definitions in that unit. '+link('units','Browse all units')+'.</p>'
        for ch in self.chapters:
            cid=ch['id']
            yield self.page(ch,'checks')
            lines=manuscript(ch).split('\n')
            for i in ch['results']:
                for k in self.by[i,'check']:
                    r=self.clips[k]
                    unit='unit-'+Path(r['unit']).stem
                    start=int(r['line'])-int(ch['first_line'])
                    stop=start+int(r['end'])-int(r['start'])+1
                    text='\n'.join(lines[start:stop])+'\n'
                    require(sha(text.encode())==r['sha256'] and lines[stop]==chr(96)*3,k+' stale code')
                    decl=r['declarations']
                    summary='Step '+r['ordinal']+' · '+decl
                    yield f'<details class="clip" id="{k}"'+searchable('Lean · '+i+' · '+decl)+'>'
                    yield '<summary><span class="code">'+i+'</span><code>'+escape(summary)+'</code></summary>'
                    yield '<pre tabindex="0"><code>'+escape(text,quote=False)+'</code></pre>'
                    yield '<div class="refs">'+link(i,'Return to '+i)+link(unit,self.labels[unit]+', lines '+r['start']+'–'+r['end'])+'<span>Partial check</span></div>'
                    if k=='lean-CH25.LEM001-3':
                        yield link('window','Back to the worked route','backlink')
                    yield '</details>'
        yield '<div class="paged" id="units"><h3>Lean units</h3>'+link('formal','↑ Checks','up')+'</div>'
        units=sorted(k for k in self.labels if k.startswith('unit-'))
        for unit in units:
            clips=self.back[unit,'unit']
            yield f'<article class="unit" id="{unit}"'+searchable('Unit · '+unit[5:])+'><h4>'+escape(unit[5:])+'</h4>'
            yield refs('Assigned to',self.back[unit,'context'])
            yield refs('Checks',clips,lambda k:k[5:].replace('-',' §')) if clips else '<p class="note">Supporting unit with no separate excerpt.</p>'
            yield '</article>'
        yield '</section>'

    def elements(self):
        yield front()
        yield from self.books_index()
        for ch in self.chapters:
            yield from self.chapter(ch)
        yield from self.definitions()
        yield from self.theorem_index()
        yield from self.routes()
        yield from self.equations()
        yield from self.figures()
        yield from self.formal()
        yield '''</main><footer><div class="foot"><span>Primorial Theory · A reader’s atlas</span>
<a href="#top">↑ Return to the top</a></div></footer><script>'''+(TOOLS/'navigation.js').read_text()+'</script></body></html>'


def build(dest):
    require(dest.suffix=='.html' and ROOT not in dest.parents and dest.name!='Primorial_Theory.html',
            'Save the separate atlas outside the manuscript')
    atlas=Atlas()
    page='\n'.join(atlas.elements())+'\n'
    ids=re.findall(r' id="([^"]+)"',page)
    require(len(ids)==len(set(ids)) and set(atlas.reg)<=set(ids),'IDs repeated or missing')
    missing=set(re.findall(r'href="#([^"]+)"',page))-set(ids)
    require(not missing,'Unresolved '+str(sorted(missing)[:10]))
    require(page.count('<img ')==len(atlas.plates) and page.count('class="clip"')==len(atlas.clips),'Atlas counts')
    dest.write_text(page,encoding='utf-8')
    print(len(ids),'anchors,',page.count('<math '),'formulas,',page.count(' data-find='),'search entries')
    print(dest,dest.stat().st_size,sha(dest.read_bytes()))


if __name__=='__main__':
    build(Path(sys.argv[1]).resolve())
