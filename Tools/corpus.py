"""Lossless source controls and searchable views of the six frozen HTML files.

Python 3 standard library. Rules deliberately target the supplied, SHA-pinned
formats. A new source or edition gets a new identifier and importer.
"""
import csv
import hashlib
import html
import io
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
META = json.loads((ROOT/'Sources/manifest.json').read_text(encoding='utf-8'))
SHA_ARC = '73b4130d27d74a4d4e65633f08ae76881c408e5cc7dacf0e96a895d7725ebd99'
NS = 'http://www.w3.org/2000/svg'
TICKS = chr(96)*3
SOURCES = {k:'Sources/'+m['filename'] for k,m in META.items()}
IDS = [f'{j:02}' for j in range(1,14)]+['A']
SIZES = dict(ARC=(39,0), GEN=(32,33), ISO=(43,44), PFM=(35,27), DIA=(53,46), VX=(5,0))
RANGES = {'DIA':('L',45),'PFM':('L',26),'ISO':('R',43),'GEN':('P',32),'VX':('L',11)}
D = re.S
MATH = r'<math\b[^>]*>.*?</math>'
SVG = r'<svg\b.*?</svg>'

def require(test, message):
    if not test:
        raise ValueError(message)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def serial(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2)+'\n'

def table(rows):
    stream = io.StringIO()
    csv.writer(stream,delimiter='\t',lineterminator='\n').writerows(rows)
    return stream.getvalue()

def plain(s):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', '', s)).split())

def tex(m):
    return html.unescape(re.search(r'<annotation encoding="application/x-tex">(.*?)</annotation>',m,D)[1])

def first(pat, text):
    return re.search(pat, text, D)[1]

def load():
    src = {}
    require(set(META)==set(SIZES) and META['ARC']['sha256']==SHA_ARC, 'Source manifest changed')
    for k,path in SOURCES.items():
        b = (ROOT/path).read_bytes()
        require(len(b)==META[k]['bytes'] and sha(b)==META[k]['sha256'], f'{k} integrity')
        src[k]=b.decode('utf-8')
        require(not re.search(r'(?:src|href)="(?:https?:|//)',src[k]), f'External reference in {k}')
        anchors=set(re.findall(r'\bid="([^"]+)"',src[k]))
        require(not (set(re.findall(r'href="#([^"]+)"',src[k]))-anchors),f'Unresolved {k} link')
    inv=re.findall(r'<td><code>([^<]+)</code></td><td>([\d,]+)</td><td><code class="hash">([a-f0-9]{64})', src['ARC'].split('id="sA"')[-1])
    require(len(inv)==5, 'ARC §A five-compendium inventory')
    for n,size,digest in inv:
        key,=[k for k,m in META.items() if m['filename']==re.sub(r'\(\d+\)(?=\.html$)','',n)]
        require((int(size.replace(',','')),digest)==(META[key]['bytes'],META[key]['sha256']),f'§A vs {key}')
    def vx_text(s):
        x=s[s.index('<section id="definitions"'):]
        return plain(re.sub(SVG,'',x[:x.index('</footer>')],flags=D))
    require(vx_text(src['PFM'])==vx_text(src['VX']), 'VX text vs PFM Appendix B')
    return src

def make_svg(s):
    s=s.replace(" viewbox=", " viewBox=", 1)
    if 'xmlns=' not in s.split('>')[0]:
        s=s.replace('<svg ',f'<svg xmlns="{NS}" ',1)
    node=ET.fromstring(s)
    require(node.tag=='{'+NS+'}svg' and 'viewBox' in node.attrib,'SVG namespace or viewBox')
    require(not re.search(r'<script|<foreignObject|\bon\w+\s*=|(?:href|src)="(?!#)',s,re.I), 'active SVG content')
    return s+'\n'

def scope(s,k,pos):
    past=s[:pos]
    if k=='ARC':
        return 's'+re.findall('<article [^>]+id="s([^"]+)"',past)[-1]
    if k=='DIA':
        return re.findall('<h[23] id="([^"]+)"',past)[-1]
    found=re.findall(r'<section [^>]*\bid="([^"]+)"',past)
    return found[-1] if found else ''

def import_assets(src,out):
    assets=[['id','location','section','kind','path','sha256','source_start_byte','source_end_byte_exclusive','description']]
    for k,s in src.items():
        ns,nl=SIZES[k]
        pics=list(re.finditer(SVG,s,D))
        require(len(pics)==ns,k+' figures')
        for i,m in enumerate(pics,1):
            ident=f'{k}-{i:03}'
            path=f'Figures/Source/{ident}.svg'
            out[path]=make_svg(m[0])
            desc=re.search('<figcaption[^>]*>(.*?)</figcaption>',s[m.end():m.end()+3400],D)
            cap=plain(desc[1]) if desc and desc.start()<70 else ''
            if not cap:
                cap=html.unescape(ET.fromstring(out[path]).get('aria-label',''))
            if not cap:
                cap=plain(s[m.end():m.end()+560].split('</div>')[0])
            assets.append([ident,k,scope(s,k,m.start()),'svg',path,sha(out[path].encode()),
                           len(s[:m.start()].encode()),len(s[:m.end()].encode()),cap])
        if k=='DIA':
            bar=re.search(r'<div class="massbar">.*?</div><p class="masskey">.*?</p>',s,D)
            assets.append(['DIA-HTML-03',k,'l30','html-css',SOURCES[k],sha(bar[0].encode()),
                           len(s[:bar.start()].encode()),len(s[:bar.end()].encode()),plain(bar[0])])
        blocks=list(re.finditer(r'<pre\b[^>]*>(.*?)</pre>',s,D))
        other={'DIA':{47:'python'}, 'PFM':{28:'python',29:'json',30:'python'},
               'ISO':{45:'output',46:'python'}, 'GEN':{33:'python'}, 'VX':{1:'python'}, 'ARC':{1:'outline'}}[k]
        require(len(blocks)==nl+len(other), k+' pre blocks')
        for i,m in enumerate(blocks,1):
            kind=other.get(i,'lean')
            prefix={'lean':'Lean/Source','outline':'Archive'}.get(kind,'Certificates/Source')
            # Strip formatting before decoding e.g. &lt; and &amp; in executable source.
            code=html.unescape(re.sub(r'</?(?:code|span|a)\b[^>]*>','',m[1]))
            require('<code' not in code and '<span' not in code and code.strip(),k+' pre decoding')
            ident=f'{k}-B{i:03}'
            path=f'{prefix}/{ident}.{kind}.txt'
            out[path]=code
            tag=scope(s,k,m.start())
            note=code.strip().splitlines()[0][:130]
            assets.append([ident,k,tag,kind,path,sha(code.encode()),len(s[:m.start()].encode()),len(s[:m.end()].encode()),note])
    out['Sources/assets.tsv']=table(assets)
    return assets[1:]

def archive_view(region,offset,relative='../'):
    """Readable transcript with retained TeX annotations, tables and original SVG numbers."""
    held=[]
    def hold(t):
        held.append(t)
        return f'@@PT{len(held)-1}@@'
    def math(m):
        t=tex(m[0])
        return hold(('\n\n$$\n'+t+'\n$$\n\n') if 'display="block"' in m[0] else '$'+t+'$')
    def fig(m):
        nonlocal offset
        offset+=1
        caption=plain(first('<figcaption>(.*?)</figcaption>',m[0]))
        require(caption.startswith(f'Figure {offset:02}.'), f'Archive figure {offset}')
        return hold(f'\n\n![Archive figure {offset:02}]({relative}Figures/Source/ARC-{offset:03}.svg)\n\n{caption}\n\n')
    def tab(m):
        rows=[]
        for row in re.findall(r'<tr>(.*?)</tr>',m[0],D):
            cells=[plain(x).replace('|',r'\|') for x in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>',row,D)]
            rows.append('| '+' | '.join(cells)+' |')
            if len(rows)==1:
                rows.append('|'+'---|'*len(cells))
        return '\n\n'+'\n'.join(rows)+'\n\n'
    s=region.split('<div class="backtop">')[0]
    s=re.sub(r'<figure\b.*?</figure>',fig,s,flags=D)
    s=re.sub(r'<pre\b[^>]*>(.*?)</pre>',lambda m:hold('\n\n'+TICKS+'text\n'+html.unescape(re.sub('</?code>','',m[1]))+'\n'+TICKS+'\n\n'),s,flags=D)
    s=re.sub(MATH,math,s,flags=D)
    s=re.sub(r'<table>.*?</table>',tab,s,flags=D)
    s=re.sub(r'<div class="speaker [^"]+">(.*?)</div>',r'\n\n**\1**\n\n',s)
    s=re.sub(r'<h(\d)\b[^>]*>',lambda m:'\n\n'+'#'*(int(m[1])+1)+' ',s)
    s=re.sub(r'</h\d>|</p>|</div>|</ul>|</blockquote>','\n\n',s)
    s=s.replace('<li>','- ').replace('</li>','\n')
    s=re.sub(r'</?strong>','**',s)
    s=re.sub(r'</?em>','*',s)
    s=re.sub(r'</?code>',chr(96),s)
    s=html.unescape(re.sub('<[^>]+>','',s))
    s=re.sub(r'\n{3,}','\n\n',s.strip())
    s=re.sub(r'@@PT(\d+)@@',lambda m:held[int(m[1])],s)
    require('@@PT' not in s,'Unresolved transcript item')
    return re.sub(r'\n{3,}','\n\n',s).strip()+'\n'

def archive(src,out):
    arc=src['ARC']
    turns={}
    for m in re.finditer(r'<article [^>]*?id="s([^"]+)">.*?</article>',arc,D):
        turns[m[1]]=m[0]
    require(list(turns)==IDS, 'ARC section IDs')
    idx=['# The conversation record','','[Frozen original](../'+SOURCES['ARC']+') · [Approved working sequence](../ROADMAP.md)','',
         'These text views support search and citation. The original HTML governs wording, layout and equation rendering. Sections 01–02 reconstruct replies. Later mathematical exchanges have normalized typography. The figures were regenerated for the handoff. Sections 03 and 06 contain earlier plans. Only §12 governs the chapter sequence.','',
         '| Section | Topic | TeX | SVG |','|---|---|---:|---:|']
    count=0
    equations=[]
    for id_,s in turns.items():
        title=plain(first('<h2>(.*?)</h2>',s))
        view=archive_view(s,count)
        equations.extend({'section':id_,'tex':tex(x)} for x in re.findall(MATH,s,D))
        require(all(tex(x) in view for x in re.findall(MATH,s,D)), 'Missing math '+id_)
        out[f'Archive/S{id_}.md']='# ARC §'+id_+' · [Original](../'+SOURCES['ARC']+'#s'+id_+')\n\n'+view
        idx.append(f'| [§{id_}](S{id_}.md) | {title} | {s.count("<math ")} | {s.count("<svg ")} |')
        count+=s.count('<svg ')
    require(len(equations)==567 and count==39,'ARC equations and diagrams')
    out['Archive/README.md']='\n'.join(idx)+'\n'
    out['Archive/equations.json']=serial(equations)
    require('I agree with the whole roadmap' in turns['13'], 'Approval missing')
    return turns

def deps(spec,prefix):
    expanded=[]
    for a,b in re.findall(r'(\d+)(?:–L?(\d+))?',spec):
        expanded.extend(prefix+f'{j:02}' for j in range(int(a),int(b or a)+1))
    return expanded

def source_results(src,assets):
    items={}
    def add(id_,k,anchor,title,label,decl,m):
        body=m[0]
        if k=='DIA':
            markers=['<strong>Statement.', '<strong>Proof.', '<strong>Plain English.', '<pre class="lean"']
        elif k=='VX':
            markers=['<h3>']
        else:
            markers=['class="statement"','class="proof"','class="plain"','<pre']
        require(all(a in body for a in markers), f'Missing component in {id_}')
        objects=[x[0] for x in assets if x[1]==k and x[2]==anchor]
        require(id_ not in items, id_)
        items[id_]=dict(id=id_,title=title,source=k,anchor=anchor,designation=label,
            review='imported',declared=decl,
            start_byte=len(src[k][:m.start()].encode()),end_byte_exclusive=len(src[k][:m.end()].encode()),
            fragment_sha256=sha(body.encode()),section_assets=objects)
    for k, (tag,n) in RANGES.items():
        s=src[k]
        if k=='DIA':
            for m in re.finditer(r'<h3 id="(l\d+)">L\d+\. (.*?)</h3>.*?(?=<h[23]\b)',s,D):
                decl=first(r'Dependencies: (.*?)\s*</div>',m[0])
                add('DIA.'+m[1].upper(),k,m[1],plain(m[2]),m[1].upper(),deps(decl,'DIA.L'),m)
        elif k=='VX':
            t=0
            for m in re.finditer(r'<h3>(Lemma \d+|Theorem|Corollary) · (.*?)</h3>.*?(?=<h3>|</section>)',s,D):
                if m[1]=='Theorem': t+=1
                code='T%02d'%t if m[1]=='Theorem' else 'C01' if m[1]=='Corollary' else 'L%02d'%int(m[1].split()[1])
                add('VX.'+code,k,scope(s,k,m.start()),plain(m[2]),m[1],[],m)
        else:
            for m in re.finditer(r'<section (?=[^>]*class="lemma")[^>]*id="([^"]+)"[^>]*>.*?</section>',s,D):
                a=m[1]
                decl=[]
                if k=='ISO':
                    data=first(r'Dependencies: (.*?) · Source',m[0]).split('; previous harvest ')
                    decl=deps(data[0],'ISO.R')
                    if len(data)>1: decl+=deps(data[1],'PFM.L')
                add(k+'.'+a.upper(),k,a,plain(first(r'<h2>(.*?)</h2>',m[0])),
                    plain(first('<div class="eyebrow">(.*?)</div>',m[0])),decl,m)
        require(all(k+'.'+tag+f'{j:02}' in items for j in range(1,n+1)),k+' numbering')
    require(len(items)==160,'Wrong source result count')
    return items
