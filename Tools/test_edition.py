"""Audit one saved edition against the ledgers and the editable evidence.

    python3 -B Tools/test_edition.py /tmp/pt067/Primorial_Theory.html

No publisher or script is run. The separate manuscript check covers the
chapter transcription and visible formulae.
"""
import argparse
from pathlib import Path
import re

from test_navigation import Inventory, Page, REFS, ROOT, check, digest, exact, table


POLICY = {"default-src 'none'", "script-src 'unsafe-inline'", "style-src 'unsafe-inline'",
          "img-src data:", "base-uri 'none'", "form-action 'none'"}
SEARCH = {'book','chapter','result','definition','symbol','equation','section','figure','check','unit'}
EXTRA_REFS = {'aria-details', 'aria-errormessage', 'aria-flowto', 'form', 'itemref',
              'popovertarget', 'commandfor'}
UNSAFE = {'archive', 'codebase', 'classid', 'longdesc', 'manifest', 'profile', 'imagesrcset',
          'lowsrc', 'dynsrc', 'attributionsrc', 'download'}
MARKUP = re.compile(r'\]\(|!?\[[^]\n]*\]\s*\([^)]*\)|\*|\x60|(?:^|\n)\s*#{1,6}\s|'
                    r'[\ue000-\uf8ff]|(?:\.\./|file:/+|/(?:Users|home|tmp)/)\S+')
FOLD = re.compile(r'\[([^]]+)\]\([^)]+\)')


def caption(text):
    """Strip source emphasis and link destinations, preserving TeX literally."""
    parts = text.split('$')
    check(len(parts)%2==1, 'Mismatched caption delimiters')
    for i in range(0, len(parts), 2):
        parts[i] = FOLD.sub(r'\1', parts[i]).replace('*','').replace(chr(96),'')
    return ' '.join('$'.join(parts).split())


class Edition(Page):
    """Reuse the independent atlas checks for targets, SVG content and nesting."""

    def __init__(self, inv):
        super().__init__(inv)
        self.contexts = {}
        for r in table('Ledger/edition-evidence.tsv'):
            if r['kind']=='lean':
                path = ROOT/r['path']
                source = path.read_text(encoding='utf-8')
                check(digest(source)==r['sha256'], r['path']+' stale Lean context')
                self.contexts['unit-'+path.stem] = source
        exact(self.contexts, inv.units, 'Lean context ledger')
        self.sources = {**inv.clips, **self.contexts}
        self.directed = set()
        self.searchable = set()
        self.captions = set()
        self.in_caption = self.in_code = None
        self.in_math = self.policy = False
        self.allowed = {k:(ROOT/'Tools'/k).read_text(encoding='utf-8').strip()
                        for k in ('primorial_tensor.js','navigation.js')}

    def handle_starttag(self, name, attrs):
        if self.in_code:
            raise ValueError('Unescaped markup in '+self.in_code)
        super().handle_starttag(name, attrs)
        if name=='math':
            self.in_math = True
        if not attrs and self.in_math:
            return
        a = dict(attrs)
        key = self.owners[-1] if self.owners else None
        if 'id' in a:
            check(a['id'], 'Empty identifier')
        if 'data-find' in a:
            check(a.get('id') and (a['data-find'] or '').strip(), 'Search record without ID or label')
            self.searchable.add(a['id'])
        if name=='meta' and 'http-equiv' in a:
            check(a['http-equiv'].lower()=='content-security-policy' and not self.policy
                  and self.stack[-1][0]=='head', 'Unexpected or misplaced HTTP directive')
            rules = [' '.join(s.split()) for s in a.get('content','').split(';') if s.strip()]
            check(len(rules)==len(POLICY) and set(rules)==POLICY, 'Content security policy differs')
            self.policy = True
        if name in {'style','script','body'}:
            check(self.policy, 'Content before security policy')
        if name=='script':
            check(not attrs, 'Unexpected script attributes')
            self.script.clear()
        if name=='a':
            if not a.get('href') or any(t=='a' for t,_,_ in self.stack[:-1]):
                raise ValueError('Missing href or nested link at '+str(self.getpos()))
        if 'data-origin' in a:
            origin = a['data-origin']
            check(name=='a' and origin and key==origin, f'Invalid route origin {origin} in {key}')
            self.fragments[origin] += 1
            self.directed.add((origin,a['href'][1:]))
        for field,value in attrs:
            check(field not in UNSAFE, 'Unexpected attribute '+field)
            # MathML operator placement is unrelated to HTML form ownership.
            if field=='form' and name=='mo' and self.in_math:
                check(value in {'prefix','infix','postfix'}, 'Invalid operator position')
                continue
            if field in EXTRA_REFS or field in REFS:
                check(value and value.split(), 'Empty reference '+field)
                if field in EXTRA_REFS:
                    self.fragments.update(value.split())
            elif field in ('usemap','cite'):
                self.fragment(value or '')
        if a.get('id') in self.inv.figures:
            check(name=='figure', 'Plate outside figure '+key)
        if name=='figcaption' and key in self.inv.figures:
            check(self.stack[-2][:2]==['figure',key] and key not in self.captions,
                  'Repeated or misplaced caption '+key)
            self.in_caption = key
            self.parts = []
        if name=='code' and self.stack[-2][0]=='pre' and key in self.sources:
            check(key not in self.code, 'Repeated code block '+key)
            self.in_code = key
            self.code[key] = []

    def handle_data(self, s):
        if self.in_code:
            self.code[self.in_code].append(s)
            return
        super().handle_data(s)
        tag = self.stack[-1][0] if self.stack else None
        if self.in_caption:
            if tag=='annotation':
                self.parts.append('$'+s+'$')
            elif not self.in_math:
                self.parts.append(s)
        if not self.in_math and tag not in {'pre','code','style','script'} and s.strip():
            if MARKUP.search(s):
                raise ValueError(f'Raw Markdown or path at {self.getpos()} {s[:100]!r}')

    def handle_endtag(self, name):
        super().handle_endtag(name)
        if name=='math':
            self.in_math = False
        if name=='code' and self.in_code:
            key = self.in_code
            check(''.join(self.code[key])==self.sources[key], 'Changed Lean code '+key)
            self.in_code = None
        if name=='figcaption' and self.in_caption:
            key = self.in_caption
            actual = ' '.join(''.join(self.parts).split())
            expected = caption(self.inv.figures[key]['caption'])
            check(actual==expected, f'{key} caption differs: {actual[:120]!r} vs {expected[:120]!r}')
            self.captions.add(key)
            self.in_caption = None
        if name=='script':
            text = ''.join(self.script).strip()
            matches = [k for k,v in self.allowed.items() if v==text]
            check(len(matches)==1, 'Unrecognized, changed or repeated script')
            self.allowed.pop(matches[0])
            check(not re.search(r'\b(?:fetch|XMLHttpRequest|sendBeacon|WebSocket|EventSource|eval|import)\b',
                                text), 'Runtime dependency')

    def verify(self):
        inv = self.inv
        check(not self.stack, 'Unclosed document')
        check(all(self.tags[k]==1 for k in ('html','head','body','main')), 'Document landmarks')
        check(self.policy and not self.allowed, 'Missing content policy or reader scripts')
        self.styles(''.join(self.css))
        missing = self.fragments.keys()-self.ids.keys()
        check(not missing, 'Unresolved targets '+str(sorted(missing)[:5]))
        expected = inv.objects | {'foreword','fig-F.1','fig-F.2','fw-parking',
                                  'query','lookup','matches','matches-count','search-results'}
        absent = expected-self.ids.keys()
        check(not absent, 'Missing destinations '+str(sorted(absent)[:5]))
        index = {r['id'] for r in table('Ledger/navigation.tsv') if r['kind'] in SEARCH}
        exact(self.searchable, index, 'Search inventory')
        for sequence in (inv.books, inv.chapters, inv.results):
            keys = set(sequence)
            check([i for i in self.ids if i in keys]==sequence, 'Order differs at '+sequence[0])
        for graph in (inv.required, inv.registered):
            for kind,pairs in graph.items():
                missing = pairs-self.directed
                check(not missing, f'{kind} routes missing ({len(missing)}) {sorted(missing)[:4]}')
        exact(self.images, inv.figures, 'Illustrations')
        exact(self.captions, inv.figures, 'Captions')
        exact(self.code, self.sources, 'Lean blocks')
        pairs = set.union(*inv.registered.values())
        print(f'{len(self.ids):,} unique IDs, {self.anchor_count:,} links, '
              f'{sum(self.fragments.values()):,} resolved references')
        print(f'{len(inv.objects):,} registered IDs, {len(index):,} search entries, '
              f'{len(pairs)//2:,} routes in both directions')
        print(f'{len(self.images)} source drawings and captions, {len(inv.clips):,} exact Lean excerpts, '
              f'{len(self.contexts)} complete Lean contexts')
        print('Static offline, policy and script checks passed. Browser behavior requires a separate test.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('html', type=Path)
    args = parser.parse_args()
    page = Edition(Inventory())
    page.feed(args.html.read_text(encoding='utf-8'))
    page.close()
    page.verify()


if __name__=='__main__':
    main()
