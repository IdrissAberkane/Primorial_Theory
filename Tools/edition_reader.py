"""Assemble the registered nine-book reading text as one offline HTML file."""
import argparse
from collections import defaultdict
from html import escape
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from corpus import ROOT, require
from edition_back import Back, refs
from edition_prose import clean, equation_links
from edition_register import title_fields
from edition_routes import routed
from navigation_reader import findtext, searchable
from proof_reader import connect, routes
from proof_records import (Records, Render, anchor, chapter_math, clip_key, load_unit,
                           read_tsv, strip_prefix, unit_key)

TOOLS=ROOT/'Tools'
MARKER=re.compile('\ue010([^\ue011]+)\ue011')
LANDMARKS={'CH02.THM001':('Peano rigidity','peano-rigidity'),
           'CH23.LEM014':('The Kolmogorov layer','kolmogorov-layer'),
           'CH23.THM019':('Comparing bits with escaping moves','lift-price')}
SEARCH={'book','chapter','result','equation','section','figure','check','unit'}


def chapter_name(k):
    return 'Chapter '+str(int(k[2:4]))


def label(k,entry):
    term=findtext(entry['label'])
    cat=entry['kind']
    if cat=='chapter':
        return chapter_name(k)+' · '+term
    if cat=='book':
        return 'Book '+k[5:]+' · '+term
    if cat=='result':
        return k+' · '+term
    if cat=='figure':
        return 'Figure '+k[4:]+' · '+term
    if cat=='equation':
        return chapter_name(k)+' · Equation '+term
    if cat=='check':
        return 'Lean · '+entry['owner']+' · '+term
    if cat=='unit':
        return 'Unit · '+term
    return term


class Routes:
    def __init__(self,r):
        self.r=r
        self.links=defaultdict(list)
        self.marks=defaultdict(lambda:defaultdict(list))
        self.per_chapter=defaultdict(list)
        for link in read_tsv('Ledger/navigation-links.tsv'):
            a,b,rel=link['source'],link['target'],link['relation']
            self.links[a].append((rel,b))
            self.links[b].append(('used by' if rel=='uses' else rel,a))
        for k,d in r.nav.items():
            kind=d['kind']
            if kind in {'section','alias','intro','bridge'}:
                self.marks[d['chapter']][int(d['line'])].append(k)
            self.per_chapter[d['chapter'],kind].append(k)

    def searchable(self,text):
        def replace(m):
            k=m[1]
            d=self.r.nav.get(k)
            if d and d['kind'] in SEARCH:
                return m[0]+searchable(label(k,d))
            return m[0]
        return re.sub(r' id="([^"]+)"',replace,text)

    def name(self,k):
        d=self.r.nav[k]
        cat=d['kind']
        if cat=='book':
            return 'Book '+k[5:]
        if cat=='chapter':
            return chapter_name(k)
        if cat=='result':
            return k
        if cat=='symbol':
            return k[4:].replace('-',' ').upper() if k[4:] in ('crt','acv','sg') else k[4:].replace('-',' ')
        if cat=='equation':
            return '('+d['label']+')'
        if cat=='figure':
            return 'Fig. '+k[4:]
        if cat=='check':
            return d['owner']+' · '+k.split('-')[-1]
        if cat=='index':
            return 'Result index'
        if cat=='dependencies':
            return 'Dependencies'
        if cat=='alias':
            return k.replace('-',' ')
        if cat=='transition' or cat=='bridge':
            return 'To '+chapter_name(d['chapter'])
        return findtext(d['label'])

    def group(self,k,rel,title,full=False):
        items=[t for relation,t in self.links[k] if relation==rel]
        if not items:
            return ''
        links=' '.join(routed(k,t,label(t,self.r.nav[t]) if full else self.name(t)) for t in items)
        return '<div class="ed-group"><b>'+title+'</b> '+links+'</div>'

    def position(self,k):
        kind=self.r.nav[k]['kind']
        out=''
        for rel,t in self.links[k]:
            if rel=='transition':
                n='Next chapter →' if k=='bridge-CH24' else 'Previous chapter ↑'
            elif kind in ('alias','section','intro','bridge') and self.r.nav[t]['kind']=='chapter':
                n='↑ '+chapter_name(t)
            else:
                n=self.name(t)
            out+=routed(k,t,n)+' '
        return f'<nav id="{k}" class="ed-position ed-{kind}">'+out+'</nav>'

    def result(self,i,extra):
        rest=[('uses','Uses'),('used by','Used by'),('equation','Equations'),
              ('figure','Illustrations'),('check','Lean excerpts'),('context','Lean files'),
              ('definition','Definitions'),('symbol','Notation'),('alias','Sections')]
        first=' '.join(routed(i,t,self.name(t)) for rel,t in self.links[i] if rel in {'chapter','index','dependencies'})
        foot=''.join(self.group(i,rel,name) for rel,name in rest)
        foot+=refs('Sources',self.r.db[i]['sources'])
        return ('<footer><nav class="pt-tools">'+first+' '+' '.join(extra)+'</nav>'
                '<details><summary>Related results, equations and checks</summary>'+foot+'</details></footer>')

    def chapter(self,ch):
        book=self.r.nav[ch]['owner']
        out='<div class="pt-byline">'+routed(ch,book,self.name(book))+'<span>'+chapter_name(ch)+'</span>'
        out+=' <a href="#contents">Contents ↑</a></div>'
        out+='<h2>'+escape(findtext(self.r.nav[ch]['label']))+'</h2>'
        out+='<details class="ed-list"><summary>Inside '+chapter_name(ch)+' · '+str(len(self.r.chapters[ch]['results']))+' results</summary>'
        out+=self.group(ch,'intro','Opening')+self.group(ch,'bridge','Transition')+self.group(ch,'equation','Opening equations')
        ids=[t for rel,t in self.links[ch] if rel in ('chapter','section')]
        for t in sorted(ids,key=lambda x:int(self.r.nav[x]['line'])):
            d=self.r.nav[t]
            out+='<div class="ed-line ed-'+d['kind']+'">'+routed(ch,t,label(t,d))+'</div>'
        return out+'</details>'

    def book(self,k):
        return (f'<header class="ed-book" id="{k}"><div class="ed-eyebrow">Book {k[5:]}</div>'
                '<h2>'+escape(self.r.nav[k]['label'])+'</h2><nav>'+
                ''.join(routed(k,t,label(t,self.r.nav[t])) for rel,t in self.links[k])+'</nav></header>')


class Chapter(Render):
    def __init__(self,reg,ch,links):
        src=strip_prefix((ROOT/reg.chapters[ch]['path']).read_text())
        super().__init__(reg,ch,chapter_math(ch,src),reg.db,reg.nav,reg.nav,reg.units)
        self.links=links

    def inline(self,s):
        return super().inline(equation_links(s,self.reg.nav))

    def destination(self,path,label):
        base,_,target=path.partition('#')
        if target and target in self.reg.nav:
            return target
        if re.fullmatch(r'(?:Chapters/)?CH\d{2}\.md',base):
            ch=Path(base).stem
            eq=re.search(r'\((\d+[a-z]?)\)',label)
            if eq and ch+'-eq-'+eq[1] in self.reg.nav:
                return ch+'-eq-'+eq[1]
            return ch
        if base.startswith('Lean/') and base.endswith('.md'):
            name=unit_key(base)
            return name if name in self.reg.nav else 'formal'
        return {'Foundations/NOTATION.md':'symbols','THEOREM_LEDGER.md':'theorems',
                'Ledger/discussion.json':'provenance','PROOF_AUDIT.md':'dependencies'}.get(base)

    def mark_sections(self,source,key):
        # The result heading has already been consumed. Keep marks outside
        # paragraphs so the original emphasis, heading and list grammar survives.
        start=int(self.reg.index[key]['line'])+1 if key else self.reg.chapters[self.ch]['first_line']
        lines=source.splitlines()
        for n,ids in self.links.marks[self.ch].items():
            if start<=n<start+len(lines):
                line=lines[n-start]
                if any(self.reg.nav[k]['kind']=='alias' for k in ids):
                    require(line=='<a id="'+ids[0]+'"></a>',self.ch+' alias at '+str(n))
                    line=''
                lines[n-start]='\n\n'+'\n\n'.join('\ue010'+k+'\ue011' for k in ids)+'\n\n'+line
        return '\n'.join(lines)

    def section_marker(self,block):
        m=MARKER.fullmatch(block)
        return self.links.position(m[1]) if m else None

    def blocks(self,source,key=None):
        answer=super().blocks(clean(self.ch,source),key)
        if key in LANDMARKS:
            name,dest=LANDMARKS[key]
            mark='<p><strong>'+name+'.</strong>'
            require(answer.count(mark)==1,key+' landmark')
            answer=answer.replace(mark,'<p id="'+dest+'"><strong>'+name+'.</strong>')
        return '<!-- source '+(key or 'intro-'+self.ch)+' -->'+answer+'<!-- endsource -->'

    def display(self,token):
        n=len(self.eqids)
        answer=super().display(token)
        if n==len(self.eqids):
            return answer
        k=self.eqids[-1]
        owner=self.reg.nav[k]['owner']
        return answer.replace('href="#'+k+'"',f'data-origin="{k}" href="#{owner}" title="Return to {owner}"')

    def plate(self,path,caption):
        k='fig-'+self.reg.plates[path]['label']
        return super().plate(path,caption).replace('<a href=',f'<a data-origin="{k}" href=')

    def code(self,r,body):
        return super().code(r,body).replace('<a href=',f'<a data-origin="{clip_key(r)}" href=')

    def render(self,back,following):
        c=self.ch
        out=[f'<!-- chapter {c} -->',f'<section class="pt-reading ed-chapter" id="{c}">',
             self.links.chapter(c),self.blocks(self.reg.context[c])]
        results=self.reg.chapters[c]['results']
        for j,i in enumerate(results):
            more=list(back[i])
            if j+1<len(results):
                more.append(anchor(results[j+1],'Next · '+results[j+1]+' ↓'))
            article=self.article(i,self.reg.section(i),self.links.result(i,more))
            if i in LANDMARKS:
                name,dest=LANDMARKS[i]
                article=article.replace('</nav></header>',' '+anchor(dest,name)+'</nav></header>')
            out.append(article)
        out.append('<nav class="pt-turn"><a href="#contents">Contents ↑</a>'+
                   anchor(following,(chapter_name(following) if following.startswith('CH') else 'Open questions')+' →')+'</nav>')
        out.append(f'</section><!-- end {c} -->')
        return self.links.searchable('\n'.join(out))


def title_page(subtitle,author,version,stamp,iso):
    # One row of the wheel modulo 30. A tall tick marks a reduced residue.
    marks=''.join('<i'+(' class="ed-unit"' if n%2 and n%3 and n%5 else '')+'></i>' for n in range(30))
    return f'''<a href="#contents" class="ed-skip">Skip to contents</a>
<nav class="ed-bar" aria-label="Book navigation"><div>
<a class="ed-home" href="#top" aria-label="Title page">P<span>T</span></a>
<a href="#contents">Contents</a><a href="#theorems">Results</a>
<a class="ed-wide" href="#definitions">Glossary</a><a class="ed-wide" href="#indexes">Indexes</a>
<div id="search"><form hidden id="lookup" role="search">
<input type="search" id="query" placeholder="Title, ID or equation" autocomplete="off" aria-label="Find a result, figure, equation or term" aria-controls="search-results" aria-expanded="false">
<button type="submit">Find</button><div hidden id="search-results"><div aria-live="polite" id="matches-count"></div><ol id="matches"></ol></div>
</form><a class="ed-fallback" href="#indexes">Indexes</a></div>
</div></nav>
<main><header class="ed-title">
<div class="ed-eyebrow">Books I–IX &nbsp; · &nbsp; {version}</div>
<h1>Primorial <em>Theory</em></h1>
<p>{escape(subtitle)}</p>
<p class="ed-author">{escape(author)}</p>
<time class="ed-date" datetime="{iso}">{escape(stamp)}</time>
<div class="ed-ticks" role="img" aria-label="A period of thirty, starting at zero. The eight taller marks are the integers coprime to thirty.">{marks}</div>
<nav aria-label="Begin reading"><a href="#foreword">Foreword</a><a href="#wheel">First problem</a><a href="#contents">The nine books</a></nav>
</header>'''


def preliminary(r,text):
    sections=re.split(r'^## (.+)$',text,flags=re.M)
    require(len(sections)==7,'Front sections')
    render=Render(r,'Front',chapter_math('Front',text),r.db,r.nav,r.nav,r.units)
    for k,title,part in zip(('abstract','wheel','guide'),sections[1::2],sections[2::2]):
        yield f'<section class="pt-reading ed-front" id="{k}"><h2>{escape(title)}</h2>'+render.blocks(part)+'</section>'


def directories(r,links):
    for kind,key,title,intro in [
        ('figure','illustrations','Figures','The opening plates show the primorial tensor, its primorial matrix and the passage to the next prime.'),
        ('equation','equations','Numbered equations','Choose a chapter and a number to read the equation. Its number leads back to the result or chapter that contains it.')]:
        yield f'<section class="eb-index" id="{key}"><div class="eb-head"><h2>{title}</h2><a href="#contents">↑ Contents</a></div><p>{intro}</p>'
        if kind=='figure':
            yield '<div class="ed-group"><b>Foreword</b><a href="#fig-F.1">F.1 · The tensor and matrix</a><a href="#fig-F.2">F.2 · The folded block</a></div>'
        for c in r.chapters:
            ids=links.per_chapter[c,kind]
            if not ids:
                continue
            if kind=='equation':
                yield '<div class="ed-group ed-numbers"><b>'+anchor(c,chapter_name(c))+'</b>'+''.join(anchor(i,'('+r.nav[i]['label']+')') for i in ids)+'</div>'
            else:
                yield '<h3>'+anchor(c,chapter_name(c))+'</h3>'
                for i in ids:
                    yield '<div class="ed-line">'+anchor(i,i[4:]+' · '+r.nav[i]['label'])+'</div>'
        yield '</section>'
    yield ('<section class="eb-index" id="formal"><div class="eb-head"><h2>Lean sources</h2>'
           '<a href="#contents">↑ Contents</a></div>'
           f'<p>The checks use Lean {escape(r.toolchain)}. Each excerpt names its declaration and links to the complete file here. '
           'Read the assumptions and conclusion of that declaration to see what the check establishes. '
           'The argument in the chapter explains how it enters the proof.</p>')
    names=sorted(r.units,key=lambda p:unit_key(p).lower())
    initials=sorted({unit_key(p)[5].upper() for p in names})
    yield '<nav class="ed-group">'+''.join(anchor('units-'+a,a) for a in initials)+'</nav>'
    initial=''
    for p in names:
        key=unit_key(p)
        if key[5].upper()!=initial:
            initial=key[5].upper()
            yield f'<div class="eb-group" id="units-{initial}"><h3>{initial}</h3><a href="#formal">↑ Lean sources</a></div>'
        snippets=links.group(key,'unit','Excerpts') or '<p>This supporting file has no separate excerpt.</p>'
        yield (f'<section class="ed-source" id="{key}"'+searchable('Unit · '+key[5:])+'>'
               '<h4>'+escape(Path(p).name)+'</h4>'+links.group(key,'context','Results')+snippets+
               '<details><summary>Read the complete file</summary><pre tabindex="0"><code>'+
               escape(load_unit(p),quote=False)+'</code></pre></details></section>')
    yield '</section>'


def pages():
    r=Records()
    links=Routes(r)
    back=Back(r)
    fw,returns=connect(routes())
    front=(ROOT/'Foundations/FRONT_MATTER.md').read_text()
    _,subtitle,author,version,stamp,iso,_=title_fields(front)
    css='\n'.join((TOOLS/f).read_text() for f in ('foreword.css','math_reader.css','proof_reader.css',
                                                   'edition_back.css','edition_reader.css'))
    yield f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="author" content="{escape(author)}">
<meta name="version" content="{version}">
<meta name="date" content="{iso}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'">
<title>Primorial Theory · {version} · {escape(stamp)}</title><style>{css}</style></head>
<body id="top">'''
    yield title_page(subtitle,author,version,stamp,iso)
    yield fw
    yield from preliminary(r,front)
    yield back.contents()
    current=None
    chapters=list(r.chapters)
    for ch,following in zip(chapters,chapters[1:]+['questions']):
        book=r.nav[ch]['owner']
        if book!=current:
            current=book
            yield links.searchable(links.book(book))
        yield Chapter(r,ch,links).render(returns,following)
    yield back.end()
    yield from directories(r,links)
    yield ('</main><footer class="fw-mast"><a href="#top">Title page ↑</a>'
           '<a href="#contents">Contents ↑</a><a href="#indexes">Indexes ↑</a></footer>')
    for js in ('primorial_tensor.js','navigation.js'):
        yield '<script>'+(TOOLS/js).read_text()+'</script>'
    yield '</body></html>'


def build(dest,draft=False):
    require(dest.suffix=='.html' and ROOT not in dest.parents,'Specify an HTML path outside the source tree')
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        staged=Path(tmp)/dest.name
        with staged.open('w',encoding='utf-8') as out:
            for part in pages():
                out.write(part+'\n')
        if not draft:
            for script in ('test_edition.py','test_edition_content.py','test_foreword.py'):
                subprocess.run([sys.executable,'-B',str(TOOLS/script),str(staged)],check=True)
        os.replace(staged,dest)
    print(dest.name, dest.stat().st_size, 'bytes')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--draft',action='store_true',help='Render for inspection without running the independent checks')
    args=parser.parse_args()
    build(args.output.resolve(),args.draft)
