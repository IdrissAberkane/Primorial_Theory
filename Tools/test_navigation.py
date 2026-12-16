"""Independent static check of one HTML navigation preview. Run from Primorial_Theory.

    python3 -B Tools/test_navigation.py /tmp/Primorial_Theory_Navigation.html

The expected graph comes from the editable sources and edition ledgers. No
publisher code is imported, no JavaScript is run, and no document is written.
"""
import argparse
from base64 import b64decode
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
import csv
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
if not (ROOT/'Ledger/edition-manifest.json').is_file():
    ROOT = Path.cwd()


def check(ok, message):
    if not ok:
        raise ValueError(message)


def table(name):
    with (ROOT/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(s):
    return sha256(s.encode('utf-8')).hexdigest()


def exact(actual, expected, what):
    extra, lost = set(actual)-set(expected), set(expected)-set(actual)
    check(not (extra or lost),
          f'{what}: {len(lost)} missing {sorted(lost)[:4]}, {len(extra)} unexpected {sorted(extra)[:4]}')


class Inventory:
    """Derive two-way routes, preserving published chapter order."""

    def __init__(self):
        doc = json.loads((ROOT/'Ledger/edition-manifest.json').read_text(encoding='utf-8'))
        db = json.loads((ROOT/'Ledger/claims.json').read_text(encoding='utf-8'))
        self.totals = doc['totals']
        self.claims = {r['id']: r for r in db}
        self.books, self.chapters, self.results = [], [], []
        self.equations = {}
        self.clips = {}
        self.required = defaultdict(set)
        self.units, self.figures, self.excerpts = set(), {}, set()
        self.indexes = {'toc', 'definitions', 'theorems', 'dependencies'}
        for row in doc['chapters']:
            ch = row['id']
            book = 'book-'+row['book']
            if book not in self.books:
                self.books.append(book)
            self.chapters.append(ch)
            self.route('book/chapter', book, ch)
            source = (ROOT/row['path']).read_text(encoding='utf-8')
            _, mark, body = source.partition('## Manuscript\n')
            check(mark and digest(body)==row['sha256'], ch+' chapter digest')
            owner, claims, tags = ch, [], []
            # A numbered display before the first result belongs to the opening.
            for m in re.finditer(r'^### (CH\d\d\.\w+) · |\$\$(.*?)\$\$', body, re.M | re.S):
                if m[1]:
                    owner = m[1]
                    claims.append(owner)
                    self.route('chapter/result', ch, owner)
                    self.route('result/index', owner, 'item-'+owner)
                    continue
                tag = re.search(r'\\tag\{(\d+[a-z]?)\}', m[2])
                if tag:
                    tags.append(tag[1])
                    dest = ch+'-eq-'+tag[1]
                    self.equations[dest] = m[2].strip()
                    self.route('equation', owner, dest)
            check(claims==row['results'] and tags==row['tags'], ch+' claim or display order')
            self.results.extend(claims)
        exact(self.claims, self.results, 'Claim register')
        self.uses = {(r['id'], j) for r in db for j in r['uses']}
        for i,j in self.uses:
            self.route('dependency', i, j)
        index = table('Ledger/edition-claims.tsv')
        check([r['id'] for r in index]==self.results, 'Register order')
        exact({(j,r['id']) for r in index for j in r['used_by'].split()}, self.uses, 'Reverse uses')
        for r in table('Ledger/edition-evidence.tsv'):
            if r['kind'] in {'figure', 'supplement'}:
                fig = 'fig-'+r['label']
                self.figures[fig] = r
                for i in r['claims'].split():
                    self.route('figure', i, fig)
            if r['kind']=='lean':
                unit = 'unit-'+Path(r['path']).stem
                self.units.add(unit)
                for i in r['claims'].split():
                    check(r['path'] in self.claims[i]['lean'], i+' assigned unit')
                    self.route('context', i, unit)
        for r in table('Ledger/edition-excerpts.tsv'):
            i = r['claim']
            clip = 'lean-'+i+'-'+r['ordinal']
            unit = 'unit-'+Path(r['unit']).stem
            check(unit in self.units and r['unit'] in self.claims[i]['lean'], clip+' assigned unit')
            self.excerpts.add(clip)
            text=(ROOT/r['unit']).read_text().splitlines(keepends=True)
            excerpt=''.join(text[int(r['start'])-1:int(r['end'])])
            check(digest(excerpt)==r['sha256'],clip+' source lines')
            self.clips[clip]=excerpt
            self.route('excerpt', i, clip)
            self.route('unit', clip, unit)
        self.objects = (set(self.books+self.chapters+self.results) |
                        {'item-'+i for i in self.results} | self.equations.keys() |
                        self.figures.keys() | self.units | self.excerpts)
        # Separately audit the registered navigation, including definitions and
        # any editorial cross-references beyond the independent ledger checks.
        registry = table('Ledger/navigation.tsv')
        anchors = {r['id'] for r in registry}
        check(anchors and len(anchors)==len(registry), 'Empty or duplicate navigation IDs')
        self.objects.update(anchors)
        self.registered = defaultdict(set)
        for row in table('Ledger/navigation-links.tsv'):
            a,b,relation = row['source'],row['target'],row['relation']
            check(a in anchors and b in anchors and a!=b and relation.strip(),
                  f'Invalid registered route {a} to {b}')
            self.registered[relation].update(((a,b), (b,a)))
        check(self.registered, 'Empty navigation link register')
        for name in ('uses','equations','results','figures','excerpts'):
            check(len(getattr(self,name)) == self.totals[name], name+' total')

    def route(self, kind, a, b):
        self.required[kind].update(((a,b), (b,a)))


VOID = set('area base br col embed hr img input link meta param source track wbr'.split())
BLOCK = set('base link object applet iframe embed frame frameset merror foreignobject'.split())
REFS = set('aria-labelledby aria-describedby aria-controls aria-owns aria-activedescendant for headers list'.split())
ARITY = {'mfrac':2, 'msub':2, 'msup':2, 'msubsup':3, 'mroot':2, 'munder':2,
         'mover':2, 'munderover':3}
RESERVED = re.compile(r'^(?:CH\d\d(?:\.|-eq-|$)|(?:item|lean)-CH\d|book-[IVX]+$|fig-\d|unit-)')
LEAK = re.compile(r'END OF BRIEF|The links are reading assignments|Approved scope|'
                  r'(?i:\bsession[- ]0\d\d\b)|\b(?:PROOF_AUDIT|AGENTS|STATE|GRAND_ROADMAP)\.md|'
                  r'\b(?:Chapters|Ledger|Foundations|Sources|Sessions|Certificates|Tools)/[\w.-]+|'
                  r'(?:^|\n)(?:#!/|from \w+ import |import (?:csv|sys|json)\b|def \w+\(.*\):|#include <)')
RAW = re.compile(r'\$\$|\\(?:[A-Za-z]+|[()[\]])|\$[^$\n]+\$')


class Page(HTMLParser):
    """Check HTML fragments on the closest numbered component, never the whole file."""

    def __init__(self, inv):
        super().__init__()
        self.inv = inv
        self.ids = {}
        self.fragments = Counter()
        self.routes = set()
        self.tags = Counter()
        self.stack = []
        self.owners = []
        self.formulas = defaultdict(list)
        self.code = defaultdict(list)
        self.annotations = []
        self.css = []
        self.script = []
        self.anchor_count = 0
        self.images = set()

    def fragment(self, s):
        check(s.startswith('#') and len(s)>1, 'Nonlocal or empty URL '+s[:70])
        target = unquote(s[1:])
        self.fragments[target] += 1
        return target

    def styles(self, text):
        check(not re.search(r'@import\b|image-set\s*\(', text, re.I), 'CSS import')
        for hit in re.finditer(r'''url\(\s*(['"]?)(.*?)\1\s*\)''', text, re.S|re.I):
            self.fragment(hit[2])

    def image(self, attrs):
        current = self.owners[-1] if self.owners else ''
        row = self.inv.figures.get(current)
        check(row and current not in self.images, 'Unexpected or repeated figure '+current)
        self.images.add(current)
        head, sep, body = attrs.get('src','').partition(',')
        check(head=='data:image/svg+xml;base64' and sep, current+' image URL')
        check(attrs.get('alt')==row['alt'] and attrs.get('loading')=='lazy', current+' alternative text or loading')
        svg = b64decode(body, validate=True)
        check(b'<!' not in svg and b'<?' not in svg, current+' active SVG')
        root = ET.fromstring(svg)
        check(root.get('viewBox','').split()[2:]==[attrs['width'],attrs['height']], current+' image dimensions')
        original = (ROOT/row['path']).read_bytes()
        check(sha256(original).hexdigest()==row['sha256'], current+' stale image digest')
        src = ET.fromstring(original)
        prefix = 'plate-'+row['label'].replace('.','-')+'-'
        names = [e.get('id') for e in root.iter() if 'id' in e.attrib]
        check(len(names)==len(set(names))==2 and all(k.startswith(prefix) for k in names)
              and names==root.get('aria-labelledby','').split(), current+' SVG namespacing')
        for tree in (root,src):
            for part in tree.iter():
                for field in ('id','aria-label','aria-labelledby'):
                    part.attrib.pop(field,None)
        check(ET.tostring(root)==ET.tostring(src), current+' drawing changed')

    def handle_starttag(self, name, attrs):
        self.tags[name] += 1
        a = dict(attrs)
        check(len(a)==len(attrs), 'Duplicate attribute in '+name)
        check(name not in BLOCK, 'Unexpected '+name)
        check(name!='meta' or a.get('http-equiv','').lower()!='refresh', 'Page refresh')
        key = a.get('id')
        if key is not None:
            check(key and not re.search(r'\s',key) and key not in self.ids, 'Invalid or duplicate ID '+key)
            self.ids[key] = name
            if RESERVED.match(key):
                check(key in self.inv.objects, 'Unregistered anchor '+key)
        if key in self.inv.objects:
            self.owners.append(key)
        if name=='img':
            self.image(a)
        for k,v in attrs:
            if k=='src' and name=='img':
                continue
            check(not k.startswith('on') and k not in ('src','srcset','srcdoc','action','background',
                  'formaction','ping','poster','data','xml:base'), 'Active attribute '+k)
            if k in ('href','xlink:href'):
                target = self.fragment(v or '')
                if name=='a':
                    self.anchor_count += 1
                    if self.owners:
                        self.routes.add((self.owners[-1],target))
            elif k in REFS:
                self.fragments.update(v.split())
            elif k=='style' or (v and 'url(' in v.lower()):
                self.styles(v)
        if name=='annotation':
            check(a.get('encoding')=='application/x-tex','Unexpected annotation encoding')
            self.annotations = []
        if name in VOID:
            check(key not in self.inv.objects, 'Empty anchor '+str(key))
            return
        if self.stack and self.stack[-1][0] in ARITY:
            self.stack[-1][2] += 1
        self.stack.append([name,key,0])

    def handle_startendtag(self, name, attrs):
        self.handle_starttag(name, attrs)
        if name not in VOID:
            self.handle_endtag(name)

    def handle_endtag(self, name):
        check(self.stack and self.stack[-1][0]==name, f'Unbalanced </{name}> at {self.getpos()}')
        _,key,count = self.stack.pop()
        if name in ARITY:
            check(count==ARITY[name], f'{name} has {count} children')
        if name=='annotation' and self.owners and self.owners[-1] in self.inv.equations:
            self.formulas[self.owners[-1]].append(''.join(self.annotations))
        if key in self.inv.objects:
            self.owners.pop()

    def handle_comment(self, data):
        check(not LEAK.search(data), 'Private comment')

    def handle_data(self, s):
        tag = self.stack[-1][0] if self.stack else None
        if tag=='style':
            self.css.append(s)
        elif tag=='script':
            self.script.append(s)
        elif tag=='annotation':
            self.annotations.append(s)
        elif tag=='code' and self.owners and self.owners[-1] in self.inv.clips and self.stack[-2][0]=='pre':
            self.code[self.owners[-1]].append(s)
        elif s.strip():
            check(not LEAK.search(s), 'Editorial text or raw script at '+str(self.getpos()))
            if tag not in ('pre','code'):
                check(not RAW.search(s), 'Raw TeX at '+str(self.getpos())+' '+s[:60])

    def verify(self):
        inv = self.inv
        check(not self.stack, 'Unclosed elements')
        check(self.tags['html']==self.tags['body']==self.tags['main']==1, 'Document landmarks')
        check(self.tags['script']<=1, 'Unexpected extra script')
        if self.tags['script']:
            source = (ROOT/'Tools/navigation.js').read_text(encoding='utf-8').strip()
            check(source==''.join(self.script).strip(), 'Search script differs')
            check(not re.search(r'\b(?:fetch|XMLHttpRequest|sendBeacon|WebSocket|EventSource|eval|import)\b',
                                source), 'Runtime dependency')
        self.styles(''.join(self.css))
        exact(self.images, inv.figures, 'Illustrations')
        exact(self.code,inv.clips,'Lean excerpts')
        for k,src in inv.clips.items():
            check(''.join(self.code[k])==src,k+' changed excerpt')
        check(self.tags['pre']==len(inv.clips),'Unexpected code block')
        missing = self.fragments.keys()-self.ids.keys()
        check(not missing, 'Unresolved targets '+str(sorted(missing)[:5]))
        required = inv.objects | inv.indexes
        check(required <= self.ids.keys(), 'Missing anchors '+str(sorted(required-self.ids.keys())[:5]))
        for seq in (inv.books, inv.chapters, inv.results):
            keys = set(seq)
            check([i for i in self.ids if i in keys]==seq, 'Wrong order beginning with '+seq[0])
        for graph in (inv.required, inv.registered):
            for kind, pairs in graph.items():
                missing = pairs-self.routes
                check(not missing, f'{kind} routes missing ({len(missing)}) {sorted(missing)[:4]}')
        for i,equation in inv.equations.items():
            check(self.formulas[i]==[equation], i+' changed or missing source annotation')
        print(f'{len(self.ids)} IDs, {self.anchor_count} links, {sum(self.fragments.values())} references')
        print(f'{len(inv.books)} books, {len(inv.chapters)} chapters, {len(inv.results)} results, '
              f'{len(inv.uses)} direct dependencies, {len(inv.equations)} numbered equations')
        print(f'{len(inv.figures)} figures, {len(inv.excerpts)} Lean excerpts, {len(inv.units)} units')
        print('Independent two-way checks', {k:len(v)//2 for k,v in inv.required.items()})
        print('Registered two-way checks', {k:len(v)//2 for k,v in inv.registered.items()})
        print('Static HTML checks only. Browser layout and script execution were not tested.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('html', type=Path)
    args = parser.parse_args()
    page = Page(Inventory())
    page.feed(args.html.read_text(encoding='utf-8'))
    page.close()
    page.verify()


if __name__=='__main__':
    main()
