"""Build the three-chapter Book I reading copy in scratch. Requires Pandoc at build time.

python3 -B Tools/book1_reader.py /tmp/Primorial_Theory_Book_I.html
Native MathML, original accessible SVGs, escaped Lean and certificate sources.
"""
import argparse
from collections import defaultdict
from html import escape, unescape
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

from corpus import ROOT, require, sha
from math_probe import FENCE, MATH, TAG
from physical_mirror_reader import convert_math, HEAD
from register_notation import html_text
from registry import read_table

CH = {'CH01':'The hereditary Primorial fractal and its conservation laws',
      'CH02':'The Primorial symmetry algebra',
      'CH03':'μ-arithmetic and Diophantine potential'}
LINKS = re.compile(r'\[([^\[\]\n]+)\]\(\.\./([^)]+)\)')
SOURCE = r'(?:ARC\.S\d\d\.\d\d|(?:DIA|GEN|VX|PFM|ISO)\.[LRPCT]\d\d)'
REF = re.compile(r'\b(?:(?:CH\d\d\.)?(?:PROP|LEM|THM|COR)\d{3}|'+SOURCE+r'|Figure \d+\.\d+[a-z]?)\b|(?<!\w)\(\d+[a-z]?\)')
SVG_NS = '{http://www.w3.org/2000/svg}'
CSS = """
h1{font-size:clamp(2.5rem,4.7vw,4.4rem)}
.mast{grid-template-columns:minmax(0,1fr) 235px}
nav details{margin:.35rem 0;border:0;border-bottom:1px solid var(--rule)}
nav summary{padding:.8rem 0;color:var(--ink);font:600 .94rem/1.45 var(--ui)}
nav summary b{color:var(--teal)}
nav details a{padding:.45rem 0;border-top:1px solid var(--rule);font-size:.85rem}
nav details[open] summary{color:var(--rust)}
nav a:hover,summary:hover{text-decoration:underline}
.mini{font:500 .7rem/1.6 var(--mono);letter-spacing:.025em;display:block;color:var(--teal)}
article .byline{flex-wrap:wrap;gap:.45rem}
h4.bridge{padding-top:1.75rem;border-top:3px double var(--rule);font-size:1.78rem;line-height:1.26}
h3{margin:.5rem 0 1.1rem}
.inputs a, .formal a{display:inline-block}
.inputs{line-height:1.75}
.eq:not([id]){grid-template-columns:minmax(0,1fr)}
.eqmark,.eqcite{font-variant-numeric:tabular-nums}
dd{margin:0}
.unit summary{font-family:var(--mono);font-size:.88rem;overflow-wrap:anywhere}
.unit pre{max-height:68vh;overflow:auto}
details:target summary{background:#fff1cf}
.trail{border-top:1px solid var(--rule);margin-top:1.35rem;padding-top:1rem;
 font:500 .84rem/1.65 var(--ui);color:var(--grey);display:flex;gap:.8rem;justify-content:space-between}
.next{text-align:right}
.related{font:400 .84rem/1.65 var(--ui);margin-top:.95rem;color:var(--grey)}
.related a{display:inline-block;white-space:nowrap;margin-right:.45rem}
figure:target{border-top:2px solid var(--gold)}
.fignav{margin-top:1rem;font:500 .82rem var(--ui)}
.evidence-link{font:500 .82rem/1.5 var(--ui)}
.refs li{font-size:.9rem;gap:.4rem}
.refs code{font:400 .76rem/1.5 var(--mono);color:var(--grey);display:block;overflow-wrap:anywhere}
#evidence h3{margin-top:1.4rem}
#references a, .wrap a{overflow-wrap:anywhere}
@media (max-width:900px){.mast{grid-template-columns:1fr 160px}.shelf nav{display:block}}
@media (max-width:620px){.mast{display:block}.trail{flex-wrap:wrap}.refs li{display:block}}
@media screen{figure svg{min-width:660px}
 p:has(math),li:has(math){overflow-x:auto;padding-block:.22em;margin-block:.6rem}
 p.plain{padding-block:1.12rem;margin-block:1.25rem}
 .scroll{scrollbar-width:thin} .unit pre{scrollbar-width:thin}}
@media print{.trail,.related,.unit,.fignav{display:none}.eq{break-inside:avoid}}
"""
def jump(dest, text):
    return '<a href="#'+escape(dest)+'">'+escape(text)+'</a>'


def picture():
    # The window 6,...,25. Columns are residues mod 5 and rows are the quotient.
    cells=['<svg viewBox="0 0 220 208" role="img" aria-labelledby="sample-title sample-desc">',
           '<title id="sample-title">Twenty observations in thirty cells</title>',
           '<desc id="sample-desc">Exactly four integers per column lie between 6 and 25 inclusive. The other ten cells are pale.</desc>']
    for i in range(30):
        x,y=18+(i%5)*46,16+(i//5)*35
        chosen=6<=i<=25
        color=('#a74624' if i in (6,25) else '#08685f') if chosen else '#e4ebea'
        ink='white' if chosen else '#536773'
        cells.append(f'<circle cx="{x}" cy="{y}" r="15" fill="{color}"/>'
                     f'<text x="{x}" y="{y+4}" text-anchor="middle" fill="{ink}" font-family="Georgia,serif" font-size="13">{i}</text>')
    return ''.join(cells)+'</svg>'


def tokenize(src, chapter):
    """Use placeholders to preserve whole formulas inside tables and emphatic text."""
    code=[]
    def stash(m):
        kind,body=m[0][3:-3].strip('\n').split('\n',1)
        require(kind in {'lean','text'},kind)
        code.append((kind,body))
        return f'ZZCODE{len(code)}ZZ'
    src=FENCE.sub(stash,src)
    rendered,_=convert_math(TAG.sub('',src))
    pieces=[]
    eqs=[]
    def token(m):
        raw=m[1] or m[2]
        typ='EQ' if m[1] else 'M'
        out=rendered[TAG.sub('',m[0])]
        # Retain exact source spelling, including equation tags, for independent comparison.
        out=re.sub(r'(<annotation encoding="application/x-tex">).*?(</annotation>)',
                   lambda z:z[1]+escape(raw.strip(),quote=False)+z[2],out,flags=re.S)
        if TAG.search(raw):
            num,=TAG.findall(raw)
            if chapter in ('CH25','CH26','CH27') and re.fullmatch(r'[1-9]\d*[a-z]',num):
                # The review follows the original derivation, sometimes after several displays.
                n, suffix = num[:-1], num[-1]
                predecessor = n if suffix=='a' else n+chr(ord(suffix)-1)
                require(predecessor in eqs,chapter+' secondary equation '+num)
            elif num.isdecimal():
                require(int(num)==1+sum(label.isdecimal() for label in eqs),chapter+' equation '+num)
            else:
                # A proof can sharpen the first of a pair of displayed statements.
                previous = eqs[-1] if eqs else ''
                require(previous and (num==previous+'a' or
                        (chapter=='CH23' and len(eqs)>1 and num==eqs[-2]+'a' and previous.isdecimal()) or
                        (re.fullmatch(r'[1-9]\d*[a-y]',previous) and
                         num==previous[:-1]+chr(ord(previous[-1])+1))),
                        chapter+' secondary equation '+num)
            eqs.append(num)
            target=f'{chapter}-eq-{num}'
            out=out.replace('<div class="eq',f'<div id="{target}" class="eq',1)
            out=out[:-6]+f'<a class="eqmark" href="#{target}">({num})</a></div>'
        pieces.append(out)
        s=f'ZZ{typ}{len(pieces)}ZZ'
        return '\n\n'+s+'\n\n' if typ=='EQ' else s
    body=MATH.sub(token,src)
    require(len(eqs)==len(set(eqs)) and '$' not in body,chapter+' equation labels')
    return re.split(r'\n\s*\n',body.strip()),pieces,code


def table(block,inline):
    rows=[row.strip()[1:-1].split('|') for row in block.splitlines()]
    require(len(rows)>=3 and all(len(r)==len(rows[0]) for r in rows) and
            all(re.fullmatch(r':?-+:?',cell.strip()) for cell in rows[1]),'Table syntax')
    def cells(row,tag):
        attr=' scope="col"' if tag=='th' else ''
        return '<tr>'+''.join(f'<{tag}{attr}>'+inline(item.strip())+f'</{tag}>' for item in row)+'</tr>'
    return '<div class="scroll tablebox" tabindex="0"><table><thead>'+cells(rows[0],'th')+'</thead><tbody>'+''.join(
        cells(row,'td') for row in rows[2:])+'</tbody></table></div>'


def art_id(path):
    return 'fig-'+Path(path).stem


def unit_id(path):
    return ('lean-' if path.endswith('.lean') else 'calc-')+Path(path).stem


def body(ch, src, data, order, files, back, published, *, titles=CH, book="Book I",
         aliases=None, references=REF, extra_sources=(), forward_eq=None, outside_equations=None):
    """Render a chapter using its own book's contents and internal destinations."""
    aliases = aliases or {}
    forward_eq = forward_eq or {}
    original_titles = dict(re.findall(r'^### (CH\d+\.\w+) · (.+)$',src,re.M))
    source_pattern = re.compile(SOURCE)
    blocks,maths,programs=tokenize(src,ch)
    def ref(m):
        val=m[0]
        if val[0]=='(':
            target=(outside_equations(m) if outside_equations else None) or ch+'-eq-'+val[1:-1]
        elif val.startswith('Figure '):
            target=published[val.split()[1]]
        elif source_pattern.fullmatch(val) or val in extra_sources:
            target=val
        else:
            target=val if val.startswith('CH') else ch+'.'+val
        return jump(target,val)

    def inline(t):
        if ch=='CH24':
            # Whole-chapter links in the inventory use the corresponding input index.
            t=t.replace('[CH19.THM003 and THM008](CH19.md)','CH19.THM003 and CH19.THM008')
            t=re.sub(r'\[(CH\d{2}\.\w+\d{3})\]\(CH\d{2}\.md\)',lambda z:z[1],t)
            t=re.sub(r'\]\((CH\d{2}\.md)\)',lambda z:'](../Chapters/'+z[1]+')',t)
        # Resolve Markdown links separately to keep IDs out of attributes and code.
        def render(part):
            a=references.sub(ref,escape(part,quote=False))
            a=re.sub(r'\[([A-Z]|closing inventory)\]\(#([a-z-]+)\)',lambda z:jump(z[2],z[1]),a)
            a=re.sub(r'\*\*(.*?)\*\*',r'<strong>\1</strong>',a)
            a=re.sub(r'\*([^*]+?)\*',r'<em>\1</em>',a)
            a=re.sub(chr(96)+r'(.+?)'+chr(96),r'<code>\1</code>',a)
            return re.sub(r'ZZM(\d+)ZZ',lambda m:maths[int(m[1])-1],a)
        parts=[]
        pos=0
        for match in LINKS.finditer(t):
            name,path=match.groups()
            parts.append(render(t[pos:match.start()]))
            if path in files:
                anchor=unit_id(path)
            elif path in aliases:
                anchor=aliases[path]
            else:
                anchor={'Ledger/discussion.json':'references','THEOREM_LEDGER.md':'references','Lean/README.md':'evidence'}[path]
            parts.append(jump(anchor,name))
            pos=match.end()
        parts.append(render(t[pos:]))
        return ''.join(parts)
    def close(key):
        if not key:
            return ''
        ix=order.index(key)
        used=' '.join(jump(k,k) for k in back[key] if (k,key) not in forward_eq)
        targets=''.join(jump(art_id(p),'Figure '+name) for p in data[key]['figures']
                        for name,a in published.items() if a==art_id(p))
        require(targets,key+' has no figure in this reader')
        end='<div class="related">'+targets+'</div>'
        if aliases:
            article=''.join(parts).rsplit('<article ',1)[-1]
            extra=[k for k in data[key]['sources'] if f'href="#{k}"' not in article]
            if extra:
                end+='<div class="related">Additional source links &nbsp; '+''.join(jump(k,k) for k in extra)+'</div>'
            require(all(f'href="#{k}"' in article for k in data[key]['uses']),key+' missing input link')
        for (reader,target),num in forward_eq.items():
            eq = target[:4]+'-eq-'+str(num)
            if reader==key:
                end+='<div class="related">See '+jump(eq,'Chapter '+str(int(target[2:4]))+', equation '+str(num))+' in '+jump(target,target)+'</div>'
            if target==key:
                end+='<div class="related">'+jump(reader,'Return to '+reader)+'</div>'
        if used:
            end+='<div class="related">Used later in '+book+' &nbsp; '+used+'</div>'
        nextlink=jump(order[ix+1],'Next result →') if ix+1<len(order) else jump('evidence','Verification →')
        return end+f'<div class="trail">{jump(ch,"Chapter opening ↑")}{jump("contents","Contents ↑")}{nextlink}</div></article>'

    parts=[f'<section id="{ch}"><div class="label">Chapter {int(ch[2:])} &nbsp; / &nbsp; {book}</div><h2>{escape(titles[ch])}</h2>']
    key=None
    j=0
    while j<len(blocks):
        b=blocks[j].strip()
        j+=1
        if b.startswith('### '):
            parts.append(close(key))
            key,title=b[4:].split(' · ',1)
            record=data[key]
            expected_status='open' if '.CONJ' in key else 'proved'
            require(original_titles[key]==record['title'] and record['status']==expected_status and record['lean_status']=='partial',key+' title or status')
            first=art_id(record['figures'][0])
            if record['status']=='open':
                title='Open conjecture · '+title
            parts.append(f'<article id="{key}"><div class="byline">{jump(key,key)}{jump(first,"View figure")}</div><h3>{inline(title)}</h3>')
        elif b.startswith(('## ','#### ','##### ')):
            parts.append(close(key))
            key=None
            title=b.split(' ',1)[1]
            if title!=titles[ch]:
                parts.append('<h4 class="bridge">'+inline(title)+'</h4>')
        elif b.startswith('<a id='):
            require(re.fullmatch('<a id="[a-z-]+"></a>',b),'Unexpected anchor')
            if j<len(blocks) and blocks[j].strip().startswith(('#### ','## ')):
                parts.append(close(key))
                key=None
            parts.append(b)
        elif b.startswith('!['):
            alt,path=re.fullmatch(r'!\[(.*?)\]\(\.\./(Figures/Original/CH\d\d-\d+[a-z]?\.svg|Tools/Graft/fork\.svg)\)',b).groups()
            caption=blocks[j].strip()
            j+=1
            require(caption.startswith(('*Figure ','**Figure ')),path+' caption')
            svg=(ROOT/path).read_text().strip()
            xml=ET.fromstring(svg)
            require(all(xml.find(SVG_NS+t) is not None for t in ('title','desc')),path+' SVG description')
            parts.append(f'<figure id="{art_id(path)}"><div class="scroll" tabindex="0" aria-label="{escape(alt)}">{svg}</div>'
                         f'<figcaption>{inline(caption)}</figcaption></figure>')
        elif b.startswith('ZZCODE'):
            kind,s=programs[int(b[6:-2])-1]
            piece='<pre tabindex="0"><code>'+escape(s)+'</code></pre>'
            if kind=='lean':
                hits=[p for p in data[key]['lean'] if s in files[p]]
                require(hits,key+' excerpt not in assigned Lean file')
                label=' · '.join(jump(unit_id(p),Path(p).name) for p in hits)
                parts.append('<details class="snippet"><summary>Lean 4.36.0 · '+escape(Path(hits[0]).stem)+
                    ' · Checked excerpt</summary><p class="formal">Definitions and context &nbsp; '+label+'</p>'+piece+'</details>')
            else:
                parts.append(piece)
        elif b.startswith('ZZEQ'):
            parts.append(maths[int(b[4:-2])-1])
        elif b.startswith('- '):
            entries = re.split(r'\n- ',b[2:])
            while j<len(blocks) and blocks[j].startswith('- '):
                entries.extend(re.split(r'\n- ',blocks[j][2:]))
                j+=1
            parts.append('<ul>'+''.join('<li>'+inline(t)+'</li>' for t in entries)+'</ul>')
        elif b.startswith('* '):
            items=[]
            while True:
                item=inline(b[2:])
                if j<len(blocks) and blocks[j].startswith('ZZEQ'):
                    item+=maths[int(blocks[j][4:-2])-1]
                    j+=1
                items.append('<li>'+item+'</li>')
                if j==len(blocks) or not blocks[j].startswith('* '):
                    break
                b=blocks[j]
                j+=1
            parts.append('<ul>'+''.join(items)+'</ul>')
        elif b.startswith('|'):
            parts.append(table(b,inline))
        elif re.match(r'^1\. ',b):
            items=b.splitlines()
            require(all(line.startswith(f'{i}. ') for i,line in enumerate(items,1)),'Ordered list')
            # In Theorem 3.4 the second item ends with a numbered equation.
            line_items=[inline(line[3:]) for line in items]
            if j+1<len(blocks) and blocks[j].startswith('ZZEQ') and blocks[j+1].startswith('3. '):
                line_items[-1]+=maths[int(blocks[j][4:-2])-1]
                line_items.append(inline(blocks[j+1][3:]))
                j+=2
            parts.append('<ol>'+''.join('<li>'+line+'</li>' for line in line_items)+'</ol>')
        else:
            cls=('plain' if b.startswith('**In plain English.') else
                 'formal' if b.startswith(('**Lean.','**Figure and Lean.')) else
                 'inputs' if b.startswith('**Inputs.') else 'prose')
            parts.append(f'<p class="{cls}">'+inline(b)+'</p>')
    parts.extend([close(key),'</section>'])
    return '\n'.join(parts)


def render_book(book, chapters, counts, front, addon=None, *, forward=(), select=None):
    """Render a reading copy of one book. Verify chapter objects before writing."""
    results, plates, snippets = counts

    db=json.loads((ROOT/'Ledger/claims.json').read_text())
    data={c['id']:c for c in db if c['id'][:4] in chapters}
    texts={ch:(ROOT/'Chapters'/f'{ch}.md').read_text().split('## Manuscript\n',1)[1].strip() for ch in chapters}
    if select is not None:
        # A reading copy can end at a named section within a chapter.
        texts, data = select(texts, data)
    order=[k for s in texts.values() for k in re.findall(r'^### (CH\d\d\.\w+) · ',s,re.M)]
    require(len(order)==len(data)==results and set(order)==data.keys(),book+' result inventory')
    published={}
    art_paths={}
    for s in texts.values():
        for path,label in re.findall(r'^!\[.*?\]\(\.\./(Figures/Original/[^)]+\.svg|Tools/Graft/fork\.svg)\)\s+\*{1,2}Figure (\d+\.\d+[a-z]?)\.',s,re.M):
            published[label]=art_id(path)
            art_paths[label]=path
    require(len(published)==plates,book+' plates')
    files={p:(ROOT/p).read_text() for c in data.values() for p in c['lean']+c['certificates']}
    back=defaultdict(list)
    for k in order:
        for dep in data[k]['uses']:
            if addon and dep not in order:
                require(dep[:4]<k[:4] or (k,dep) in forward,'External input out of order '+dep)
            else:
                require(dep in order and (order.index(dep)<order.index(k) or (k,dep) in forward),'Input out of order '+dep)
            back[dep].append(k)
    refs={row['id']:row for row in read_table('Ledger/source-review.tsv')}
    cites=sorted({source for c in data.values() for source in c['sources']})
    options,aside,sidebar={},'',''
    if addon:
        options,aside,sidebar=addon(db,back,files,texts,refs,cites)
    # Supplementary passages have locations but are outside the numbered claim register.
    # Record their actual in-chapter links for the return path without editing the ledger.
    supplement_users=defaultdict(list)
    for src in texts.values():
        for block in src.split('\n### ')[1:]:
            key=block.split(' · ',1)[0]
            for ref in options.get('extra_sources',()):
                if ref in block:
                    supplement_users[ref].append(key)
    sections=[body(ch,texts[ch],data,order,files,back,published,titles=chapters,book=book,**options)
              for ch in chapters]
    start=HEAD.replace('Physical mirrors · Primorial Theory',book+' · Primorial Theory')
    out=[start,(ROOT/'Tools/ch27_reader.css').read_text(),CSS,front]
    for ch,title in chapters.items():
        out.append(f'<a href="#{ch}" class="sect"><b>{ch[-2:]}</b><span>{escape(title)}</span></a>')
        keys=[i for i in order if i.startswith(ch)]
        out.append(f'<details><summary>Browse {len(keys)} results</summary>')
        for k in keys:
            name = data[k]['title']
            label = escape(name)
            if '$' in name:
                formulas,_ = convert_math(name)
                label = MATH.sub(lambda m:formulas[m[0]],label)
            out.append(f'<a href="#{k}"><span class="mini">{k}</span>{label}</a>')
        out.append('</details>')
    out+=['''<div class="minor">''' + sidebar + '''<a href="#plates">Figures</a><a href="#evidence">Lean and numerical checks</a>
<a href="#references">Source locations</a><a href="#top">Return to top ↑</a></div></nav><main>''',*sections,
          f'<section id="plates"><div class="label">{book} · Index</div><h2>Figures</h2><ul class="refs">']
    for name,key in published.items():
        root=ET.parse(ROOT/art_paths[name]).getroot()
        out.append('<li><span>Figure '+name+'</span>'+jump(key,root.find(SVG_NS+'title').text)+'</li>')
    conjectures=sum(row['status']=='open' for row in data.values())
    counts_text=(f'All {results} results have written proofs.' if not conjectures else
                 f'{results-1} results have written proofs. The open conjecture includes a proof of its restricted cases. Its Lean excerpts check only the indicated steps.' if conjectures==1 else
                 f'{results-conjectures} results have written proofs. The {conjectures} open conjectures include partial results and finite tests. Their Lean excerpts do not prove the conjectures.')
    out+=['</ul></section>'+aside+f'''<section id="evidence"><div class="label">{book} · Verification</div>
<h2>Lean and numerical checks</h2>
<p>{counts_text} Each Lean excerpt checks the declaration shown with its definitions and hypotheses in the linked unit. Each result includes links to its figures and subsequent uses within {book}. The formal coverage of each result is partial. The programs below are included as text. Nothing runs when the page opens.</p>''']
    for title,ext,scope in [('Lean units','.lean','Compiled with Lean 4.36.0. Open the unit to read its definitions, proofs and axiom checks.'),
                           ('Finite checks','.py','These programs check specified cases. Some read tables from the local manuscript or use other project files.')]:
        if ext=='.py':
            ext=('.py','.c')
        out.append(f'<h3>{title}</h3><p class="formal">{scope}</p>')
        for path in sorted(files):
            if path.endswith(ext):
                s=files[path]
                users=' '.join(jump(k,k) for k in order if path in data[k]['lean']+data[k]['certificates'])
                out.append(f'<details class="unit" id="{unit_id(path)}"><summary>{escape(Path(path).name)}</summary>'
                           f'<p class="related">{users}</p><pre tabindex="0"><code>{escape(s)}</code></pre></details>')
    out+=[f'''</section><section id="references"><div class="label">{book} · Provenance</div>
<h2>Source locations</h2><p>Each identifier names a passage in the six original files. The ranges use UTF-8 bytes with an exclusive upper limit. The first two discussions were reconstructed in the archive. Repeated VX passages also have a location in the Pascal–Muhammad appendix.</p><ul class="refs">''']
    for k in cites:
        r=refs[k]
        loc=escape(r['locator']+(' · '+r['parallel'] if r['parallel'] else ''))
        users=' '.join(jump(i,i) for i in order if k in data[i]['sources'] or i in supplement_users[k])
        out.append(f'<li id="{k}"><span>{k}</span><div>{html_text(r["title"])}<code>{loc}</code><div class="related">{users}</div></div></li>')
    out+=['</ul><a href="#top" class="back">Return to top ↑</a></section></main></div></div></body></html>']
    page='\n'.join(out)+'\n'
    ids=re.findall(r' id="([^"]+)"',page)
    links=set(re.findall(r' href="#([^"]+)"',page))
    require(len(ids)==len(set(ids)) and not links-set(ids),book+' unresolved links '+str(links-set(ids)))
    require(not re.search(r'ZZ(?:M|EQ|CODE)\d+ZZ|<script|<iframe|<img |<link ',page),'Unconverted object or script')
    require(page.count('<article ')==results and page.count('<figure ')==plates and page.count('class="snippet"')==snippets,'Object inventory')
    expected=[(m[1] or m[2]).strip() for src in texts.values() for m in MATH.finditer(FENCE.sub('',src))]
    found=[unescape(t) for t in re.findall(r'<annotation encoding="application/x-tex">(.*?)</annotation>',page.split('<main>')[1].split('<section id="plates">')[0],re.S)]
    require(expected==found,'Formula order or annotation changed')
    print(len(expected),'expressions,',len(cites),'source references,',len(ids),'unique identifiers')
    for article in page.split('<article ')[1:]:
        content=article.split('</article>')[0]
        headings=(('Open conjecture','Statement','Proved scope') if content.startswith('id="CH27.CONJ001"') else
                  ('Open conjecture','Status','Evidence and limit') if '.CONJ' in content.split('>')[0] else ('Statement','Proof'))
        require(all(tag in content for tag in headings+('class="plain"','class="snippet"','View figure')),'Article incomplete')
    return page


def render():
    front='\n'.join(['''</style></head>
<body id="top"><a href="#CH01" class="skip">Skip to Chapter 1</a><div class="wrap">
<header><div class="top"><a href="#contents">Primorial Theory</a><span>Book I &nbsp; / &nbsp; Chapters 1–3</span></div>
<div class="mast"><div><div class="label">Book I &nbsp; · &nbsp; Reading copy &nbsp; · &nbsp; 15 December 2026</div>
<h1>The universal geometry of Primorial Theory</h1>
<p>Take the integers from 6 to 25. Each residue modulo five occurs four times. Ten cells modulo thirty are empty. Which new observation first reveals the imbalance?</p>
<div class="jump"><a href="#CH01">Start reading ↓</a><a href="#CH02">Mirror symmetries</a><a href="#CH03">The paths to 31</a></div>
</div><div class="device">''',picture(),'''The twenty observations modulo 30</div></div></header>
<div class="shelf"><nav id="contents" aria-label="Contents"><div class="eyebrow">Book I &nbsp; / &nbsp; Contents</div>'''])
    return render_book('Book I',CH,(45,34,51),front)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('output',type=Path)
    target=cli.parse_args().output.resolve()
    require(target.suffix=='.html' and ROOT not in target.parents,'Use a scratch HTML outside the repository.')
    doc=render()
    target.write_text(doc,encoding='utf-8')
    print(target,len(doc.encode()),sha(doc.encode()))
