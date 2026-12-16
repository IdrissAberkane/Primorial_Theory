"""Bind each manuscript result to its local evidence. No combined book build."""
from collections import Counter, defaultdict
from functools import lru_cache
import csv
from html import escape
import json
from pathlib import Path
import re

from corpus import ROOT, sha, require
from edition_math import FENCE, MATH, TAG, prepare, spans
from math_breaks import join_suffix, reflow
from navigation_plates import image
from publication_audit import MARKERS

KINDS = dict(THM='Theorem', LEM='Lemma', PROP='Proposition', COR='Corollary',
             EX='Example', CONJ='Conjecture')
REF = re.compile(r'\b(?:CH\d\d\.)?(?:THM|LEM|PROP|COR|EX|CONJ)\d{3}\b|'
                 r'\bFigure \d+\.\d+[a-z]?\b|(?<![\w(])\(\d+[a-z]?\)')
TOKEN = re.compile('\ue000(\\d+)\ue001')
MARK = re.compile('\ue002([a-z ]+)\ue003')
FOLD = re.compile(r'\[([^\]\n]+)\]\(([^)\n]+)\)')
ROLES = ('statement','proof','example','plain','scope')


def read_tsv(name):
    with (ROOT/name).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE))


def anchor(key,name):
    return '<a href="#'+escape(key)+'">'+escape(name)+'</a>'


def strip_prefix(source):
    return source.split('## Manuscript\n',1)[1]


def clip_key(r):
    return 'lean-'+r['claim']+'-'+r['ordinal']


def unit_key(path):
    return 'unit-'+Path(path).stem


def raw_section(lines,a,b):
    return '\n'.join(lines[a-1:b])


@lru_cache(maxsize=32)
def load_unit(path):
    return (ROOT/path).read_text()


class Records:
    def __init__(self):
        self.manifest=json.loads((ROOT/'Ledger/edition-manifest.json').read_text())
        self.db={r['id']:r for r in json.loads((ROOT/'Ledger/claims.json').read_text())}
        self.index={r['id']:r for r in read_tsv('Ledger/edition-claims.tsv')}
        self.nav={r['id']:r for r in read_tsv('Ledger/navigation.tsv')}
        self.files={r['path']:r for r in read_tsv('Ledger/edition-evidence.tsv')}
        self.units={p:r for p,r in self.files.items() if r['kind']=='lean'}
        self.plates={p:r for p,r in self.files.items() if r['kind'] in {'figure','supplement'}}
        self.clips=defaultdict(list)
        self.sources={}
        self.lines={}
        self.context={}
        self.questions=defaultdict(list)
        self.toolchain=(ROOT/'Lean/lean-toolchain').read_text().strip().split(':v')[1]
        self.scope={(r['claim'],r['ordinal']):r['scope'] for r in read_tsv('Foundations/Edition/pilot-scope.tsv')}
        for r in read_tsv('Foundations/Edition/questions.tsv'):
            if r['kind']=='premise':
                for i in r['uses'].split():
                    self.questions[i].append(r['question'])
        self.chapters={c['id']:c for c in self.manifest['chapters']}
        for ch,d in self.chapters.items():
            src=(ROOT/d['path']).read_text()
            body=strip_prefix(src)
            require(sha(body.encode())==d['sha256'],ch+' stale chapter')
            self.lines[ch]=src.splitlines()
            marks=list(re.finditer(r'^### (CH\d\d\.[A-Z]+\d{3}) · ',body,re.M))
            require([m[1] for m in marks]==d['results'],ch+' order')
            self.context[ch]=body[:marks[0].start()]
            for j,m in enumerate(marks):
                end=marks[j+1].start() if j+1<len(marks) else len(body)
                piece=body[m.start():end]
                self.sources[m[1]]=piece
                self.verify(m[1],piece)
        require(self.sources.keys()==self.db.keys()==self.index.keys(),'Result sets differ')
        for r in read_tsv('Ledger/edition-excerpts.tsv'):
            i=r['claim']
            require(r['status']==self.db[i]['lean_status']=='partial' and r['unit'] in self.db[i]['lean'],
                    i+' incorrect Lean attribution')
            require(clip_key(r) in self.nav and int(r['ordinal'])==len(self.clips[i])+1,i+' excerpt order')
            self.clips[i].append(r)
        require(self.clips.keys()==self.db.keys(),'Result without Lean evidence')
        for path,r in self.units.items():
            require(sha(load_unit(path).encode())==r['sha256'],path+' unit digest')
        for path,r in self.plates.items():
            require(set(r['claims'].split())=={i for i in self.db if path in self.figures(i)},path+' plate uses')
        for i,n in self.scope:
            require(int(n)<=len(self.clips[i]),i+' scope index')

    def verify(self,i,source):
        d,r=self.db[i],self.index[i]
        require(sha(source.encode())==r['sha256'],i+' span digest')
        require(d['hypotheses'].strip() and d['status']==r['status'] in {'open','proved'},i+' status')
        require((r['status']=='open')==bool(r['scope'])==(i[5:-3]=='CONJ'),i+' scope')
        require(d['figures'] and d['certificates'] and all(p in self.plates for p in d['figures']),i+' evidence')
        require(all(self.files[p]['kind']=='certificate' for p in d['certificates']),i+' certificate')
        require(set(r['uses'].split())==set(d['uses']) and
                all(self.db[u]['status']=='proved' and i in self.index[u]['used_by'].split()
                    for u in d['uses']),i+' dependency')
        lines=source.splitlines()
        for role,pat in dict(MARKERS,statement=r'(?:Statement|Status)\b',
                            scope=r'(?:Evidence and limit|Proved scope)\b').items():
            if role not in ROLES or (role=='scope' and not r['scope']):
                continue
            j=int(r[role])-int(r['line'])
            require(0<j<len(lines) and re.match(r'\*\*'+pat,lines[j],re.I),i+' '+role)

    def figures(self,i):
        return list(self.db[i]['figures'])+(['Tools/Graft/fork.svg'] if i=='CH07.COR001' else [])

    def clip(self,r,code):
        path=r['unit']
        checked=load_unit(path).splitlines(keepends=True)
        a,b=int(r['start']),int(r['end'])
        require(''.join(checked[a-1:b])==code and sha(code.encode())==r['sha256'],clip_key(r)+' source')
        n=int(r['line'])
        require(raw_section(self.lines[r['claim'][:4]],n,n+b-a)+'\n'==code,clip_key(r)+' transcript')
        return code

    def state(self,i):
        if self.db[i]['status']=='open':
            return 'Open conjecture'
        if i in self.questions:
            return 'Proved implication · premise open'
        return 'Proved under the stated hypotheses'

    def section(self,i,cut=None):
        """The census keeps the whole span. Reading selections may omit a separate bridge."""
        src=self.sources[i]
        if cut:
            n=cut-int(self.index[i]['line'])+1
            rest='\n'.join(src.splitlines()[n:]).strip()
            require(rest.startswith('#'),i+' only a following section may be omitted')
            src='\n'.join(src.splitlines()[:n])
        return src

    def proof_scope(self,r):
        return self.scope.get((r['claim'],r['ordinal']),
               'The declaration below gives the hypotheses and conclusion of this partial check.')


class Render:
    """One result at a time. Bindings are explicit so a pilot can omit unrelated chapters."""
    def __init__(self,reg,chapter,formulae,active,eqs,pictures,units):
        self.reg,self.ch,self.math=reg,chapter,formulae
        self.active,self.eqs,self.pictures,self.units=active,eqs,pictures,units
        self.external=set()
        self.slots=[]
        self.lean=[]
        self.pics=[]
        self.eqids=[]

    def destination(self,path,label):
        """A selection may lack the chapter, source or context of a full-edition link."""
        return None

    def mark_sections(self,source,key):
        return source

    def section_marker(self,block):
        return None

    def reference(self,m):
        text=m[0]
        if text.startswith('Figure '):
            key='fig-'+text[7:]
            return anchor(key,text) if key in self.pictures else text
        if text.startswith('('):
            key=self.ch+'-eq-'+text[1:-1]
            return anchor(key,text) if key in self.eqs else text
        key=text if text.startswith('CH') else self.ch+'.'+text
        if key in self.active:
            return anchor(key,text)
        if key in self.reg.db:
            self.external.add(key)
            return anchor('note-'+key,text)
        return text

    def inline(self,s):
        def prose(text):
            value=escape(text,quote=False)
            value=REF.sub(self.reference,value)
            value=re.sub(r'\*\*(.*?)\*\*',r'<strong>\1</strong>',value)
            value=re.sub(r'\*([^*]+?)\*',r'<em>\1</em>',value)
            return re.sub(r'\x60([^\x60]+)\x60',r'<code>\1</code>',value)
        parts=[]
        a=0
        for match in FOLD.finditer(s):
            label,path=match.groups()
            parts.append(prose(s[a:match.start()]))
            path=path.removeprefix('../')
            dest=self.destination(path,label)
            if dest:
                parts.append(anchor(dest,label))
            elif path in self.reg.plates and 'fig-'+self.reg.plates[path]['label'] in self.pictures:
                parts.append(anchor('fig-'+self.reg.plates[path]['label'],label))
            elif path in self.units:
                parts.append(anchor(unit_key(path),label))
            else:
                parts.append(prose(label))
            a=match.end()
        parts.append(prose(s[a:]))
        def unmask(m):
            token=self.slots[int(m[1])]
            require(token.startswith('$') and not token.startswith('$$'),self.ch+' non-inline span')
            node=self.math[token]
            if token.startswith('$ (g+c+1)'):
                node='<span class="pt-ratio">'+node+'</span>'
            return node
        return join_suffix(TOKEN.sub(unmask,''.join(parts)))

    def display(self,token):
        name=TAG.findall(token)
        attr,label='',''
        aria='Displayed formula'
        if name:
            key=self.ch+'-eq-'+name[0]
            self.eqids.append(key)
            attr=' id="'+key+'"'
            aria='Chapter '+str(int(self.ch[2:]))+', equation '+name[0]
            label='<a class="pt-number" href="#'+key+'" aria-label="'+aria+'">('+name[0]+')</a>'
        return (f'<div class="pt-eq"{attr}><div class="pt-scroll" tabindex="0" role="group" '
                f'aria-label="{aria}">{self.math[token]}</div>{label}</div>')

    def code(self,r,body):
        self.reg.clip(r,body)
        self.lean.append(clip_key(r))
        unit=unit_key(r['unit'])
        name=escape(r['declarations'])
        scope=escape(self.reg.proof_scope(r))
        target=anchor(unit,unit[5:]+' · lines '+r['start']+'–'+r['end'])
        return (f'<aside class="pt-check" id="{clip_key(r)}">'
                f'<div class="pt-face">Lean {self.reg.toolchain} · Partial check</div>'
                f'<p>{scope}</p><details><summary><code>{name}</code></summary>'
                f'<pre tabindex="0"><code>{escape(body,quote=False)}</code></pre></details>'
                f'<div class="pt-tools">{target} {anchor(r["claim"],"Back to result")}</div></aside>')

    def plate(self,path,caption):
        r=self.reg.plates[path]
        f=r['label']
        links=' '.join(anchor(i,i) for i in r['claims'].split() if i in self.active)
        return (f'<figure id="fig-{f}"><input type="checkbox" class="pt-zoom" id="zoom-{f}">'
                f'<label for="zoom-{f}">Enlarge figure</label>'
                f'<div class="pt-drawing" tabindex="0" role="group" aria-label="Figure {f}">{image(r)}</div>'
                f'<figcaption>{caption}</figcaption><nav class="pt-tools" aria-label="Results for figure {f}">'
                f'<span>Used in</span> {links}</nav></figure>')

    def blocks(self,source,key=None):
        """Mark exact source lines before protecting tables, formulae and code."""
        if key:
            row=self.reg.index[key]
            lines=source.splitlines()
            marks=defaultdict(list)
            for role in ROLES:
                if row[role]:
                    marks[int(row[role])-int(row['line'])].append(role)
            for pos,roles in marks.items():
                lines[pos]='\ue002'+' '.join(roles)+'\ue003'+lines[pos]
            source='\n'.join(lines[1:])
        source=self.mark_sections(source,key)
        self.slots=[]
        def stash(m):
            self.slots.append(m[0])
            marker='\ue000'+str(len(self.slots)-1)+'\ue001'
            return '\n\n'+marker+'\n\n' if m[0].startswith(('$$',chr(96))) else marker
        safe=MATH.sub(stash,FENCE.sub(stash,source))
        # A numbered item can resume immediately after the preceding explanation.
        safe=re.sub(r'(?<=[.!?])\n(?=\d\. )','\n\n',safe)
        require('$' not in safe,self.ch+' unprotected dollar')
        blocks=re.split(r'\n[ \t]*\n',safe.strip())
        out=[]
        pending=None
        ix=0
        for b in blocks:
            b=b.strip()
            if not b:
                continue
            mark=self.section_marker(b)
            if mark is not None:
                out.append(mark)
                continue
            if pending:
                require(b.startswith(('*Figure','**Figure')),pending+' unexpected caption '+b[:80])
                out.append(self.plate(pending,self.inline(b)))
                pending=None
                continue
            found=MARK.match(b)
            if found:
                for role in found[1].split():
                    out.append(f'<span class="pt-location" id="{role}-{key}"></span>')
                b=b[found.end():]
            token=TOKEN.fullmatch(b)
            if token:
                value=self.slots[int(token[1])]
                if value.startswith('$$'):
                    out.append(self.display(value))
                elif value.startswith(chr(96)*3):
                    lang,code=value[3:-3].split('\n',1)
                    if lang=='lean':
                        out.append(self.code(self.reg.clips[key][ix],code))
                        ix+=1
                    else:
                        require(lang=='text','Unexpected code language '+lang)
                        out.append('<pre tabindex="0"><code>'+escape(code)+'</code></pre>')
                else:
                    out.append('<p>'+self.inline(b)+'</p>')
                continue
            if b.startswith('!['):
                row=FOLD.fullmatch(b[1:])
                require(row is not None,self.ch+' unexpected image syntax '+b[:70])
                path=row[2].removeprefix('../')
                self.pics.append(path)
                pending=path
                continue
            if b.startswith('**Inputs.**'):
                # Preserve the mathematical inputs. Omit only the archival source identifiers.
                a,sep,z=b.partition('**Source passages.**')
                if sep:
                    keep=re.sub(r'^(?:\s*(?:and\s+)?(?:\[VX §3\]\([^)]*\)|[A-Z]+\.[A-Z][\d.]+(?:–[A-Z]\d+)?)\s*[,.;]?)+','',z).strip()
                    b=a.strip()+(' '+keep if keep else '')
                out.append('<p class="pt-inputs">'+self.inline(b)+'</p>')
                continue
            if b.startswith('|'):
                rows=[line.strip()[1:-1].split('|') for line in b.splitlines()]
                require(len(rows)>=3 and all(len(r)==len(rows[0]) for r in rows) and
                        all(re.fullmatch(r':?-+:?',c.strip()) for c in rows[1]),self.ch+' table '+b[:54])
                def cells(row,tag):
                    scope=' scope="col"' if tag=='th' else ''
                    return '<tr>'+''.join(f'<{tag}{scope}>'+self.inline(c.strip())+f'</{tag}>' for c in row)+'</tr>'
                out.append('<div class="pt-table" tabindex="0"><table><thead>'+cells(rows[0],'th')+
                           '</thead><tbody>'+''.join(cells(r,'td') for r in rows[2:])+'</tbody></table></div>')
            elif b.startswith('#'):
                out.append('<h4>'+self.inline(b.lstrip('# '))+'</h4>')
            elif b.startswith(('- ','* ')):
                out.append('<ul>'+''.join('<li>'+self.inline(item)+'</li>' for item in re.split(r'\n[-*] ',b[2:]))+'</ul>')
            elif re.match(r'^[1-9]\. ',b):
                out.append('<ol start="'+b[0]+'">'+''.join('<li>'+self.inline(item)+'</li>'
                           for item in re.split(r'\n\d+\. ',b[3:]))+'</ol>')
            else:
                style=' class="pt-plain"' if b.startswith('**In plain English.') else ''
                out.append('<p'+style+'>'+self.inline(b)+'</p>')
        require(not pending,'Missing caption '+str(pending))
        result='\n'.join(out)
        require('\ue000' not in result and '\ue002' not in result,(key or self.ch)+' unresolved markers')
        if key:
            require(ix==len(self.reg.clips[key]),key+' missing excerpt')
            for role in ROLES:
                if self.reg.index[key][role]:
                    require('id="'+role+'-'+key+'"' in result,key+' missing '+role)
        return result

    def article(self,i,source,returns='',setting=None):
        d=self.reg.db[i]
        kind=KINDS[i[5:-3]]
        if d['status']=='open':
            note=('The conjecture is open. The proof and Lean excerpts below establish only the stated '
                  'special cases or auxiliary steps.')
            state='open'
        elif i in self.reg.questions:
            note='The implication is proved. The premise is a separate question. '+' '.join(self.reg.questions[i])
            state='conditional'
        else:
            note=''
            state='proved'
        title=source.splitlines()[0].split(' · ',1)[1]
        if '$' in title:
            title=MATH.sub(lambda m:self.math[m[0]],escape(title,quote=False))
        else:
            title=escape(title)
        jump=[anchor(t+'-'+i,n) for t,n in [('statement','Statement'),('proof','Restricted proof' if state=='open' else 'Proof'),
                                              ('example','Example'),('plain','Plain English')]]
        if setting:
            jump.insert(0,anchor(setting,'Setting'))
        if state=='open':
            jump.insert(1+bool(setting),anchor('scope-'+i,'Proved scope'))
        for p in self.reg.figures(i):
            f=self.reg.plates[p]['label']
            jump.append(anchor('fig-'+f,'Figure '+f))
        jump.append(anchor(clip_key(self.reg.clips[i][0]),'Lean'))
        prefix=(f'<article class="pt-result {state}" id="{i}"><header>'
                f'<div class="pt-byline"><span>{kind} · {i}</span>{anchor("contents","Contents ↑")}</div>'
                f'<h3>{title}</h3><div class="pt-status">{escape(self.reg.state(i))}</div>'
                +('<p class="pt-caution">'+escape(note)+'</p>' if note else '')+
                '<nav class="pt-path" aria-label="Sections of '+i+'">'+' '.join(jump)+'</nav></header>')
        piece=self.blocks(source,i)
        require(piece.count('<math ')+prefix.count('<math ')==len(spans(source)),i+' missing mathematical occurrence')
        return prefix+piece+returns+'</article>'


def chapter_math(ch,source):
    out=prepare(ch,source)
    reflow(ch,out)
    return out


def census():
    """Exercise all spans and bridge material in memory, one chapter at a time."""
    reg=Records()
    cnt=Counter()
    for ch,info in reg.chapters.items():
        src=strip_prefix((ROOT/info['path']).read_text())
        obj=Render(reg,ch,chapter_math(ch,src),reg.db,reg.nav,reg.nav,reg.units)
        opening=obj.blocks(reg.context[ch])
        require(opening.count('<math ')==len(spans(reg.context[ch])),ch+' opening math')
        counts=Counter()
        for i in info['results']:
            html=obj.article(i,reg.sources[i])
            counts[reg.db[i]['status']]+=1
            counts['figlinks']+=len(reg.figures(i))
            counts['formulae']+=html.count('<math ')
        require(len(obj.lean)==info['excerpts'],ch+' excerpt total')
        require(len(obj.pics)==info['figures'],ch+' source figures')
        require(obj.eqids==[ch+'-eq-'+t for t in info['tags']],ch+' tags')
        require(counts['formulae']+opening.count('<math ')==info['inline']+info['display'],ch+' math count')
        counts.update(excerpts=len(obj.lean),figures=len(obj.pics),labels=len(obj.eqids))
        counts['formulae']+=opening.count('<math ')
        cnt.update(counts)
        print(ch,dict(counts),flush=True)
    for r in reg.plates.values():
        image(r)
    print('PASS |',dict(cnt),'Lean units',len(reg.units),'premise-linked results',len(reg.questions))


if __name__=='__main__':
    census()
