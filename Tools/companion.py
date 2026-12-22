"""Offline front matter and indexes. This guide deliberately excludes chapter bodies.

python3 -B Tools/companion.py /tmp/Primorial_Theory_Companion.html
Build with the refreshed edition register and Pandoc. No runtime scripts.
"""
import csv
from collections import defaultdict, Counter
from html import escape, unescape
from html.parser import HTMLParser
import json
from math import gcd, sin, cos, tau
from pathlib import Path
import re
import sys
from corpus import ROOT, sha, require
from edition_register import read, ID, title_fields
from math_probe import MATH
from physical_mirror_reader import convert_math
from register_notation import html_text


def ledger(name):
    with (ROOT/'Ledger'/(name+'.tsv')).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))


def ring():
    # The circular gaps and dots are computed directly from the four divisibility tests.
    good=[n for n in range(210) if gcd(n*(n+2),210)==1]
    gaps=[(n,t) for n,t in zip(good,good[1:]+[210+good[0]]) if t-n>=30]
    require(len(good)==15 and gaps==[(71,101),(107,137)],'twin wheel')
    def point(a,r):
        return 200+r*sin(tau*a/210),200-r*cos(tau*a/210)
    def xy(a,r):
        x,y=point(a,r)
        return f'{x:.2f} {y:.2f}'
    svg=['<svg xmlns="http://www.w3.org/2000/svg" class="ring" viewBox="0 0 400 400" role="img" aria-labelledby="wheel-title wheel-desc">',
         '<title id="wheel-title">Fifteen passes in a period of 210</title>',
         '<desc id="wheel-desc">First members of pairs passing 2, 3, 5 and 7, clockwise from zero. The long gaps are from 71 to 101 and from 107 to 137. Passing residues are '+', '.join(map(str,good))+'.</desc>',
         '<circle cx="200" cy="200" r="151" fill="none" stroke="#adbfba" stroke-width="1.5"/>']
    for n in range(210):
        r=124 if n%30==0 else 134 if n%5==0 else 139
        color='#597b7b' if n%5==0 else '#bbc9c5'
        svg.append(f'<path d="M{xy(n,r)}L{xy(n,145)}" stroke="{color}" stroke-width="1.3"/>')
    for a,b in gaps:
        svg.append(f'<path d="M{xy(a,151)}A151 151 0 0 1 {xy(b,151)}" stroke="#ba5124" fill="none" stroke-width="4"/>')
    for n in good:
        x,y=point(n,151)
        a,b=point(n,177 if n not in (101,209) else 184)
        svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="6.3" fill="#00675e" stroke="#fcfaf5" stroke-width="2"/>')
        svg.append(f'<text x="{a:.2f}" y="{b+5:.2f}" font-family="Helvetica,Arial,sans-serif" text-anchor="middle" fill="#0c534d" font-size="15">{n}</text>')
    svg.append('''<g text-anchor="middle"><text x="200" y="201" font-size="61" font-family="Georgia,serif" fill="#172e3b">15</text>
      <text x="200" y="228" font-size="12" font-family="Helvetica,Arial,sans-serif" letter-spacing="2" fill="#425c63">PASSES IN 210</text>
      <path d="M169 247H231" stroke="#ba5124" stroke-width="2"/></g></svg>''')
    return ''.join(svg)


def anchor(key,title=None):
    return '<a href="#'+key+'">'+escape(title or key)+'</a>'


def refs(keys,label=''):
    keys=list(keys)
    if not keys:
        return ''
    text='<span>'+escape(label)+'</span>' if label else ''
    return '<div class="refs">'+text+''.join(anchor(i) for i in keys)+'</div>'


def top(key,title,number):
    return (f'<section id="{key}"><div class="row"><div><div class="step">{number}</div>'
            f'<h2>{title}</h2></div><a class="back" href="#start">↑ Top</a></div>')


def disclosure(i,t,status,body):
    c=' open' if status in ('open','qualified') else ''
    return (f'<details id="{i}"><summary><span class="code">{i}</span><span class="title">{t}</span>'
            f'<span class="status{c}">{status}</span></summary><div class="inner">{body}</div></details>')


class Check(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=Counter()
        self.targets=set()
        self.tags=Counter()

    def handle_starttag(self,tag,attrs):
        self.tags[tag]+=1
        require(tag not in {'script','iframe','object','link','embed','merror'},tag)
        for k,v in attrs:
            require(not k.startswith('on') and k not in ('src','srcset','action'),k)
            if k=='id':
                self.ids[v]+=1
            if k in ('href','xlink:href'):
                require(v.startswith('#') and len(v)>1,v)
                self.targets.add(v[1:])
            if k in ('aria-labelledby','aria-describedby'):
                self.targets.update(v.split())


def build():
    data=json.loads((ROOT/'Ledger/edition-manifest.json').read_text())
    chapters=data['chapters']
    stats=data['totals']
    db={c['id']:c for c in json.loads((ROOT/'Ledger/claims.json').read_text())}
    catalog={c['id']:c for c in ledger('edition-claims')}
    sources={s['id']:s for s in ledger('source-resolution')}
    terms,notation,quest,classic,forward=map(read,['glossary','notation','questions','classical','forward'])
    docs=[(ROOT/'Foundations'/(s+'.md')).read_text().strip() for s in ('FRONT_MATTER','OPEN_QUESTIONS','CLASSICAL_INPUTS')]
    clips=Counter(r['claim'] for r in ledger('edition-excerpts'))
    require(catalog.keys()==db.keys() and set(clips)==db.keys(),'Stale claim data')
    require([len(db),len(sources),len(chapters)]==[969,276,27],'Review companion introduction')
    strings=docs[:]
    for rows in (db.values(),sources.values(),terms,notation,quest,classic,forward,chapters):
        for row in rows:
            strings.extend(v for v in row.values() if isinstance(v,str) and '$' in v)
    raw='\n'.join(strings)
    matches=list(MATH.finditer(raw))
    require(raw.count('$')==sum(m[0].count('$') for m in matches),'Unbalanced formulas in indexes')
    unique=dict.fromkeys(m[0] for m in matches)
    formulas,_=convert_math('\n'.join(unique))
    for key in formulas:
        tex=MATH.fullmatch(key)
        original=(tex[1] or tex[2]).strip()
        formulas[key]=re.sub(r'(<annotation encoding="application/x-tex">).*?(</annotation>)',
                              lambda m:m[1]+escape(original,quote=False)+m[2],formulas[key],flags=re.S)
    sequence=[]
    def prose(s,ledger_field=False):
        def plain(v):
            def normal(t):
                if ledger_field:
                    return html_text(t)
                t=escape(t,quote=False)
                t=re.sub(r'\*\*(.*?)\*\*',r'<strong>\1</strong>',t)
                return re.sub(r'\*([^*]+)\*',r'<em>\1</em>',t)
            pos=0
            pieces=[]
            for hit in ID.finditer(v):
                pieces.extend([normal(v[pos:hit.start()]),anchor(hit[0])])
                pos=hit.end()
            return ''.join(pieces)+normal(v[pos:])
        out=[]
        start=0
        for match in MATH.finditer(s):
            out.extend((plain(s[start:match.start()]),formulas[match[0]]))
            sequence.append((match[1] or match[2]).strip())
            start=match.end()
        out.append(plain(s[start:]))
        return ''.join(out)

    def paragraph(s,first=False):
        result=[]
        for part in re.split(r'(\$\$.*?\$\$)',s,flags=re.S):
            part=part.strip()
            if part:
                cls=' class="lede"' if first else ''
                result.append(prose(part) if part.startswith('$$') else f'<p{cls}>{prose(part)}</p>')
        return ''.join(result)

    title,subtitle,byline,version,stamp,iso,body=title_fields(docs[0])
    author=escape(byline)
    css=(ROOT/'Tools/companion.css').read_text()
    out=['''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="author" content="'''+author+'''">
<meta name="version" content="'''+version+'''">
<meta name="date" content="'''+iso+'''">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Primorial Theory · Reader’s companion · '''+version+''' · '''+escape(stamp)+'''</title><style>'''+css+'''</style></head>
<body id="start"><header><div class="k"><span>Reader’s companion</span><span>Books I–IX &nbsp; / &nbsp; '''+version+''' · <time datetime="'''+iso+'''">'''+escape(stamp)+'''</time></span></div>
<div class="hero"><div><div class="step">A guide to the manuscript</div><h1>'''+escape(title)+'</h1><p>'+escape(subtitle)+'</p><p><strong>'+author+'</strong></p></div>'+
         '<a href="#wheel" aria-label="Read the example of the fifteen passing positions">'+ring()+'</a></div></header>']
    menu=[('opening','Overview'),('books','Books'),('notation','Notation'),('glossary','Glossary'),
          ('questions','Questions'),('classical','Classical inputs'),('results','Results'),('sources','Sources')]
    out.append('<nav aria-label="Sections"><div class="nav">'+''.join(anchor(*m) for m in menu)+'</div></nav><main>')
    out.append('<section id="opening" class="prose">')
    plate=(ROOT/'Figures/Original/CH25-01a.svg').read_text()
    for j,s in enumerate(body.split('\n\n')):
        if s.startswith('## '):
            out.append('<h2>Abstract</h2>' if j==0 else ('<h3 id="wheel">' if s.startswith('## One') else '<h3>')+escape(s[3:])+'</h3>')
        else:
            out.append(paragraph(s,j==1))
            if 'It follows that' in s:
                out.append('<figure><div class="scroll" tabindex="0" aria-label="Two windows of length thirty">'+plate+
                           '</div><figcaption>Figure 25.1a · Each orange arc on the opening wheel spans thirty steps. These rows start one place after its first endpoint. The lower bar counts all 210 windows.</figcaption></figure>')
    out.append('</section>')
    out.append(top('books','The nine books','01 · Reading order'))
    out.append('<p>Choose a chapter to see its results. Open a title for its hypotheses, inputs and later uses. The links throughout this guide point to entries in these indexes. Use your browser’s Find command to locate a title or a result number.</p><div class="toc">')
    books=defaultdict(list)
    for c in chapters:
        books[c['book']].append(c)
    for b,items in books.items():
        out.append('<div class="book"><div class="step">Book '+b+'</div><h3>'+prose(items[0]['book_name'])+'</h3>')
        for c in items:
            out.append('<a href="#'+c['id']+'"><b>'+c['id'][2:]+'</b><span>'+prose(c['title'])+'</span></a>')
        out.append('</div>')
    out.append('</div></section>')
    for key,label,sub,items,col,meaning in [('notation','Notation','02 · Symbols in context',notation,'symbol','meaning'),
                                             ('glossary','Glossary','03 · Terms and definitions',terms,'term','definition')]:
        out.append(top(key,label,sub))
        letters={}
        if key=='glossary':
            for j,t in enumerate(items,1):
                letters.setdefault(t[col][0].upper(),key+str(j))
            out.append('<div class="jump">'+''.join(anchor(value,k) for k,value in letters.items())+'</div>')
        else:
            out.append('<p>A symbol can change meaning with the experiment. Read each line with the population and reference law given there. The links locate the corresponding results.</p>')
        out.append('<dl>')
        for j,t in enumerate(items,1):
            out.append(f'<div id="{key}{j}"><dt>'+prose(t[col])+'</dt><dd><p>'+prose(t[meaning])+'</p>'+
                       refs(t['uses'].split())+'</dd></div>')
        out.append('</dl></section>')
    for ix,key,number,index in [(1,'questions','04 · Scope and limits',quest),(2,'classical','05 · Hypotheses and references',classic)]:
        blocks=docs[ix].split('\n\n')
        out.append(top(key,escape(blocks[0].lstrip('# ')),number))
        headings=[s[3:] for s in blocks[1:] if s.startswith('## ')]
        out.append('<div class="jump">'+''.join(anchor(key+'-s'+str(j),x) for j,x in enumerate(headings))+'</div><div class="prose">')
        entries=iter(index)
        sec=0
        current=None
        def close():
            if current:
                if ix==2:
                    out.append(refs(current['uses'].split(),'Related results'))
                out.append(f'<a href="#{key}" class="back">↑ {menu[ix+3][1]}</a></article>')
        for s in blocks[1:]:
            if s.startswith('## '):
                close()
                current=None
                out.append(f'<h3 id="{key}-s{sec}">'+escape(s[3:])+'</h3>')
                sec+=1
            elif s.startswith('### '):
                close()
                current=next(entries)
                require(s[4:]==current.get('name',current.get('question')),s)
                tag='input-'+current['key'] if ix==2 else current['key']
                name='Input '+str(index.index(current)+1).zfill(2) if ix==2 else tag+' · '+current['kind']
                out.append(f'<article class="question" id="{tag}"><div class="step">{name}</div><h4>'+prose(s[4:])+'</h4>')
            else:
                out.append(paragraph(s))
        close()
        require(next(entries,None) is None,key+' unfinished')
        out.append('</div></section>')
    out.append(top('results','Results and dependencies','06 · 969 entries'))
    out.append('<p>Of the 969 entries, 966 are proved under the stated assumptions. Three are open conjectures. The formal checks cover specific steps. A source number leads to its treatment in the manuscript. A result number leads to its place in the argument.</p>')
    out.append(refs([i for i in catalog if db[i]['status']=='open'],'Open conjectures'))
    out.append('<h3>When an argument looks ahead</h3>')
    for r in forward:
        out.append('<p>'+anchor(r['user'])+' · '+anchor(r['uses'])+'<br>'+prose(r['resolution'])+'</p>')
    destinations=defaultdict(list)
    for i,r in sources.items():
        for k in r['reviewed_destination'].split():
            if k!='NONE':
                destinations[k].append(i)
    further=defaultdict(list)
    for index,prefix,field in [(quest,'','question'),(classic,'input-','name')]:
        for row in index:
            for k in row['uses'].split():
                further[k].append(anchor(prefix+row['key'],row[field]))
    for c in chapters:
        k=c['id']
        out.append(f'<div class="chap" id="{k}"><div class="k"><span>Book {c["book"]} &nbsp; / &nbsp; Chapter {int(k[2:])}</span>'
                   '<a class="back" href="#books">↑ Books</a></div><h3>'+prose(c['title'])+'</h3>'
                   f'<div class="mini">{len(c["results"])} entries &nbsp; · &nbsp; {c["figures"]} figures &nbsp; · &nbsp; {len(c["tags"])} numbered equations</div></div>')
        for i in c['results']:
            r=db[i]
            fact=catalog[i]
            heading=prose(r['title'],True)
            text='<p>'+prose(r['hypotheses'],True)+'</p>'
            text+=refs(r['uses'],'Uses')+refs(fact['used_by'].split(),'Used by')+refs(r['sources'],'Cites')
            text+=refs([v for v in destinations[i] if v not in r['sources']],'Also treats')
            meta=[(len(r['figures']),'figure'),(clips[i],'Lean excerpt'),(len(r['certificates']),'computation')]
            text+='<p class="mini">'+' &nbsp; · &nbsp; '.join(f'{n} {s}'+('s' if n!=1 else '') for n,s in meta)+'</p>'
            if further[i]:
                text+='<p class="mini"><strong>In this guide</strong><br>'+'<br>'.join(further[i])+'</p>'
            text+=f'<a class="back" href="#{k}">↑ Chapter {int(k[2:])}</a>'
            out.append(disclosure(i,heading,r['status'],text))
    out.append('</section>')
    out.append(top('sources','Source comparisons','07 · 276 entries'))
    out.append('<p>Each entry records how the manuscript treats a passage in the six original texts. A checked passage holds in the reviewed setting. A translation gives the argument in another form. A qualification records a restriction or correction. A historical passage preserves context.</p>')
    groups={'DIA':'Diagonal hypercubes and Hurwitz compounding','GEN':'General Primorial Theory','ISO':'Isotropic Haar estimates',
            'PFM':'Pascal and Fibonacci–Muhammad','VX':'The VX Hurwitz histogram','ARC':'The founding discussion and approved roadmap'}
    out.append('<div class="jump">'+''.join(anchor('src-'+k,k) for k in groups)+'</div>')
    for k,title in groups.items():
        out.append(f'<div class="chap" id="src-{k}"><div class="step">{k}</div><h3>'+title+'</h3></div>')
        for i,r in sources.items():
            if not i.startswith(k+'.'):
                continue
            heading=prose(r['title'],True)
            text='<p>'+prose(r['finding'],True)+'</p>'
            if r['reviewed_destination']!='NONE':
                text+=refs(r['reviewed_destination'].split(),'Treatment')
            text+=refs([j for j in r['citations'].split() if j in db and j not in r['reviewed_destination'].split()],'Other citations')
            text+=f'<a class="back" href="#src-{k}">↑ {k}</a>'
            out.append(disclosure(i,heading,r['disposition'],text))
    out.append('</section></main><footer><div class="foot"><span>Primorial Theory &nbsp; · &nbsp; Reader’s companion</span><a class="back" href="#start">↑ Top</a></div></footer></body></html>')
    page='\n'.join(out)+'\n'
    checks=Check()
    checks.feed(page)
    checks.close()
    require(not checks.targets-checks.ids.keys(),str(checks.targets-checks.ids.keys()))
    require(max(checks.ids.values())==1,'Repeated anchor')
    require(checks.tags['details']==stats['results']+len(sources) and checks.tags['svg']==2,'Reader inventory')
    require([unescape(z) for z in re.findall(r'<annotation encoding="application/x-tex">(.*?)</annotation>',page,re.S)]==sequence,
            'Math annotations differ')
    print(len(sequence),'TeX expressions,',len(checks.ids),'anchors,',checks.tags['details'],'expandable entries')
    visible=unescape(re.sub(r'<[^>]+>','',re.sub(r'<(math|style|svg)\b.*?</\1>','',page,flags=re.S)))
    require(not any(ch in visible for ch in ['_','^',chr(92),'$','**','](',chr(96)]),'Unrendered markup')
    return page


if __name__=='__main__':
    dest=Path(sys.argv[1]).resolve()
    require(dest.suffix=='.html' and ROOT not in dest.parents,'Save a scratch HTML outside the project')
    dest.write_text(build())
    print(dest,dest.stat().st_size,sha(dest.read_bytes()))
