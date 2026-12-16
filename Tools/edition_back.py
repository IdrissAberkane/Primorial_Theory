"""Reader-facing contents and reference sections of the single-file edition."""
from collections import defaultdict
from html import escape
from itertools import groupby
import re

from corpus import ROOT, require
from edition_math import MATH
from edition_register import read
from edition_routes import routed
from math_breaks import join_suffix
from navigation import terms
from navigation_reader import searchable
from proof_records import KINDS, anchor, chapter_math, read_tsv


FRONT = [('top', 'Title'), ('foreword', 'Foreword · Before Euclid added one'), ('abstract', 'Abstract'),
         ('wheel', 'One wheel, two questions'), ('guide', 'Reading guide')]
REFERENCE = [('questions', 'Open questions'), ('classical', 'Classical inputs'),
             ('definitions', 'Glossary'), ('symbols', 'Notation'), ('theorems', 'Results'),
             ('dependencies', 'Dependencies'), ('provenance', 'Sources'),
             ('illustrations', 'Figures'), ('equations', 'Equations'), ('formal', 'Lean sources')]
GROUPS = {'DIA': 'Diagonal hypercubes and Hurwitz compounding', 'GEN': 'General Primorial Theory',
          'ISO': 'Isotropic Haar estimates', 'PFM': 'Pascal and Fibonacci–Muhammad',
          'VX': 'The VX Hurwitz histogram', 'ARC': 'The founding discussion'}
HISTORICAL_TOPICS = {
    'ARC.S03.16': 'The first outline of the research programme',
    'ARC.S06.00': 'Fourteen investigations and the hereditary embedding theorem',
    'ARC.S06.01': 'The revised research programme',
    'ARC.S06.07': 'The first construction',
    'ARC.U02': 'What the formal checks establish',
    'ARC.U03': 'Original texts and reconstructed illustrations'}
DOCUMENTS = {'questions': ('OPEN_QUESTIONS', 'question'), 'classical': ('CLASSICAL_INPUTS', 'name')}
# These proofs are included in the input notes. Link the applications in Book VII
# in place of references to the separate, unpublished review of that book.
BOOK_VII = {
    'fourier': ('For the normalization see CH01.LEM003. The irreducibility argument above is '
                'Eisenstein’s criterion after translation. See CH22.LEM002 and CH22.THM002.'),
    'transforms': ('Book VII uses trigonometric approximation in CH20.LEM008 and uniqueness of '
                   'Laplace transforms in CH22.THM003. See also CH23.LEM009.')}
REFERENCE_ID = re.compile(r'\bCH\d\d\.[A-Z]+\d{3}\b|\b(?:DIA|GEN|ISO|PFM|VX|ARC)\.[A-Z]\d+(?:\.\d+)?\b'
                          r'|\b(\d+)\.\((\d+[a-z]?)\)')
# A reader can follow chapter numbers directly, without access to review files.
PASS_CHAPTER = {18: 'Book II', 19: 'Book III', 20: 'Chapter 9', 21: 'Book IV', 23: 'Book V',
                24: 'Chapter 15', 25: 'Chapter 16', 26: 'Chapter 17', 27: 'Book VI',
                28: 'Book VII', 29: 'Chapter 22', 30: 'Chapter 23', 31: 'Chapter 23', 32: 'Chapter 24'}


def public_note(row):
    """Keep mathematical qualifications and identify the reader's version of the argument."""
    key = row['id']
    text = row['finding']
    if key == 'ARC.U01':
        return 'The first outline covers Chapters 1–24 in Books I–VIII. Chapters 25–27 were conceived separately and form Book IX.'
    if key == 'ARC.U02':
        return ('Statements, worked examples and explanations accompany the arguments. The Lean excerpts '
                'check the steps indicated at each result. The three conjectures remain open.')
    if key == 'ARC.U03':
        return ('The founding discussion draws on DIA, GEN, PFM, ISO and VX. Its opening sections are '
                'reconstructions. Its 39 redrawn diagrams are illustrations of the argument.')
    if key == 'ARC.S01.00':
        text = (r'The reconstructed opening asks how the hypercube, Pascal and Fibonacci–Muhammad routes compare. '
                r'See ARC.S01.01. In CH06.COR002 each schedule has $2^{d+m}$ distinct endpoints. For '
                r'$m=\lceil(\log_2 d)/3\rceil$ and $s=9/8$ the distinct-launch estimate gives exponent '
                r'$1/8-1/3=-5/24$. CH08.LEM002 sums the exact-cost phase means for ending-X words to '
                r'$2\cdot 3^v$. CH09.THM001 guarantees at least $4F_B+2(-1)^B$ per phase at cost at most '
                r'$v$ for $B=v-3^{r+1}\ge 0$. The legal clock in CH07.LEM002 prevents treating these as '
                r'counts for one population.')
    text = text.replace('The first proposed prompt', 'The first construction')
    text = text.replace('The approved chapter order places it in Chapter 9.', 'Chapter 9 takes up that question.')
    text = text.replace(' The later approved briefs govern chapter numbering.', '')
    text = text.replace(' The approved sequence is in ARC sections 12 and 13.', '')
    text = text.replace('Passes 19, 28, 29 and 30', 'Book III and Chapters 20–21, 22 and 23')
    text = text.replace('Passes 23, 26 and 27', 'Books V and VI')
    text = re.sub(r'\b[Pp]asses (\d+) and (\d+)', lambda m: PASS_CHAPTER[int(m[1])] +
                  ' and ' + PASS_CHAPTER[int(m[2])], text)
    return re.sub(r'\b[Pp]ass (\d+)', lambda m: PASS_CHAPTER[int(m[1])], text)


def jump(pairs):
    return '<div class="eb-jump">' + ''.join(anchor(key, title) for key, title in pairs) + '</div>'


def refs(label, targets, origin=None):
    nodes = ''.join(routed(origin, k) if origin else anchor(k, k) for k in targets if k != 'NONE')
    return f'<div class="eb-refs"><span>{label}</span>{nodes}</div>' if nodes else ''


def section(key, title, lead=''):
    return (f'<section class="eb-index" id="{key}"><div class="eb-head"><h2>{escape(title)}</h2>'
            '<a href="#contents">↑ Contents</a></div>' + (f'<p>{lead}</p>' if lead else ''))


def group(key, title, parent, label):
    return (f'<div class="eb-group" id="{key}"><h3>{title}</h3>'
            + anchor(parent, '↑ ' + label) + '</div>')


class Back:
    def __init__(self, reg):
        self.reg = reg
        self.vocab = list(terms())
        self.entries = {key: read(key) for key in DOCUMENTS}
        self.related = defaultdict(list)
        for key, (_, field) in DOCUMENTS.items():
            for entry in self.entries[key]:
                tag = ('input-' if key == 'classical' else '') + entry['key']
                for claim in entry['uses'].split():
                    self.related[claim].append((tag, entry[field]))
        self.documents = {key: (ROOT/'Foundations'/(name+'.md')).read_text().strip()
                          for key, (name, _) in DOCUMENTS.items()}
        self.forward = [r for r in read('forward')
                        if r['uses'] in reg.index[r['user']]['uses'].split()]
        self.sources = {r['id']: r for r in read_tsv('Ledger/source-resolution.tsv')}
        self.treatments = defaultdict(list)
        for key, source in self.sources.items():
            for claim in source['reviewed_destination'].split():
                if claim != 'NONE' and key not in reg.db[claim]['sources']:
                    self.treatments[claim].append(key)
        self.assignments = defaultdict(list)
        for row in read_tsv('Ledger/assignment-resolution.tsv'):
            require(row['id'] in self.sources, 'Missing source ' + row['id'])
            self.assignments[row['id']].append(row)
        strings = list(self.documents.values())
        strings += [x for _, label, meaning, _ in self.vocab for x in (label, meaning)]
        strings += [r['title'] for r in reg.db.values()]
        strings += [x for r in reg.chapters.values() for x in (r['title'], r['book_name'])]
        strings += [r['resolution'] for r in self.forward]
        for key, row in self.sources.items():
            strings.append(row['title'])
            for note in [row, *self.assignments[key]]:
                if note['finding']:
                    note['reader'] = public_note(note)
                    strings.append(note['reader'])
        self.math = chapter_math('Back', '\n'.join(strings))

    def plain(self, s):
        def link(m):
            key = f'CH{int(m[1]):02d}-eq-{m[2]}' if m[1] else m[0]
            if key in self.reg.nav or key in self.sources:
                return anchor(key, m[0])
            return m[0]
        return REFERENCE_ID.sub(link, escape(s, quote=False))

    def inline(self, text, links=True):
        prose = self.plain if links else escape
        out, start = [], 0
        for match in MATH.finditer(text):
            node = self.math[match[0]]
            if len(match[0]) > 25 and match[2]:
                node = '<span class="eb-formula">' + node + '</span>'
            out.extend([prose(text[start:match.start()]), node])
            start = match.end()
        out.append(prose(text[start:]))
        return join_suffix(''.join(out))

    def paragraph(self, text, css=''):
        out = []
        for piece in re.split(r'(\$\$.*?\$\$)', text, flags=re.S):
            piece = piece.strip()
            if piece.startswith('$$'):
                out.append('<div class="eb-display" tabindex="0" role="region" aria-label="Equation">'
                           + self.math[piece] + '</div>')
            elif piece:
                attr = f' class="{css}"' if css else ''
                out.append(f'<p{attr}>' + self.inline(piece) + '</p>')
        return ''.join(out)

    def contents(self):
        out = ['<section id="contents" class="eb-index"><div class="eb-head" id="toc">'
               '<h2>Contents</h2><a href="#indexes">Open questions and indexes ↓</a></div>', jump(FRONT),
               '<div class="eb-books">']
        for number, chapter_group in groupby(self.reg.chapters.values(), lambda c: c['book']):
            chapters = list(chapter_group)
            out.append(f'<div class="eb-book" id="toc-{number}"><h3><a href="#book-{number}">'
                       f'<span>Book {number}</span>{self.inline(chapters[0]["book_name"], False)}</a></h3><ol>')
            for chapter in chapters:
                key = chapter['id']
                out.append(f'<li><a href="#{key}"><span>{key[2:]}</span>'
                           f'<span>{self.inline(chapter["title"], False)}</span></a></li>')
            out.append('</ol></div>')
        out.extend(['</div><h3 id="indexes">Open questions and indexes</h3>', jump(REFERENCE), '</section>'])
        return '\n'.join(out)

    def document(self, key):
        blocks = self.documents[key].split('\n\n')
        field = DOCUMENTS[key][1]
        classical = key == 'classical'
        title = blocks[0].removeprefix('# ')
        headings = [s[3:] for s in blocks if s.startswith('## ')]
        out = [section(key, title), jump((f'{key}-s{j}', h) for j, h in enumerate(headings, 1))]
        entries = iter(enumerate(self.entries[key], 1))
        row, part, citation = None, 0, False

        def finish():
            if row:
                if classical:
                    require(citation, 'Missing citation ' + row['key'])
                    out.append(refs('Related results', row['uses'].split()))
                out.append('</article>')

        for s in blocks[1:]:
            if s.startswith('## '):
                finish()
                row = None
                part += 1
                out.append(group(f'{key}-s{part}', escape(s[3:]), key, 'Classical inputs' if classical else title))
            elif s.startswith('### '):
                finish()
                n, row = next(entries)
                citation = False
                require(s[4:] == row[field], 'Reader entry ' + s)
                ident = 'input-' + row['key'] if classical else row['key']
                label = f'Input {n:02d}' if classical else f'{ident} · {row["kind"]}'
                out.append(f'<article id="{ident}" class="eb-question"><div class="eb-label">{label}</div>'
                           f'<h4>{self.inline(row[field])}</h4>')
            else:
                cite = bool(row and classical and row['citation'] in s)
                citation |= cite
                if cite and row['key'] in BOOK_VII:
                    s = s.replace(row['citation'], BOOK_VII[row['key']])
                s = s.replace('Three conjectures carry open status in the claim ledger.',
                              'Three conjectures of this volume remain open.')
                out.append(self.paragraph(s, 'eb-citation' if cite else ''))
        finish()
        require(next(entries, None) is None, 'Unfinished ' + key)
        return '\n'.join(out) + '</section>'

    def vocabulary(self, definitions):
        key, title = ('definitions', 'Glossary') if definitions else ('symbols', 'Notation')
        records = [t for t in self.vocab if t[0].startswith('def-') == definitions]
        out = [section(key, title)]
        if definitions:
            records.sort(key=lambda t: t[1].casefold())
            letters = dict.fromkeys(t[1][0].upper() for t in records)
            out.append(jump(('glossary-' + letter, letter) for letter in letters))
        else:
            out.append('<p>Read the symbol with the population and reference law in its entry. '
                       'The links show how each convention is used.</p>')
        last = ''
        for ident, label, meaning, uses in records:
            first = label[0].upper()
            if definitions and first != last:
                if last:
                    out.append('</dl>')
                out.append(group('glossary-' + first, first, key, title))
            if not last or (definitions and first != last):
                out.append('<dl class="eb-terms">')
            last = first
            term = label if definitions else 'Symbols · ' + ident[4:].replace('-', ' ')
            out.append(f'<div id="{ident}"{searchable(term)}><dt>{self.inline(label)}</dt><dd>{self.paragraph(meaning)}'
                       + refs('See', uses, ident) + '</dd></div>')
        return '\n'.join(out) + '</dl></section>'

    def results(self):
        out = [section('theorems', 'Index of results',
                       'Each title leads to the statement in its chapter. The dependency links show which '
                       'results enter its proof and which later arguments use it.')]
        by_kind = defaultdict(list)
        for k in self.reg.db:
            by_kind[k[5:-3]].append(k)
        require(by_kind.keys() == KINDS.keys(), 'Unknown result group')
        names = {code: ('Corollaries' if code == 'COR' else label + 's') for code, label in KINDS.items()}
        out.append(jump(('list-' + code, label) for code, label in names.items()))
        for code, label in names.items():
            keys = sorted(by_kind[code], key=lambda k: self.reg.db[k]['title'].casefold())
            out.append(group('list-' + code, f'{label} · {len(keys)}', 'theorems', 'Results'))
            out.append('<ul class="eb-results">')
            for k in keys:
                name = self.inline(self.reg.db[k]['title'], False)
                link = routed('item-' + k, k, f'<span>{k}</span><span>{name}</span>', html=True)
                out.append(f'<li id="item-{k}">{link}' + anchor('dep-' + k, 'Dependencies') + '</li>')
            out.append('</ul>')
        return '\n'.join(out) + '</section>'

    def dependencies(self):
        out = [section('dependencies', 'Dependencies',
                       'Follow “Uses” to a premise and “Used by” to an application. '
                       'A premise can appear in a later chapter.')]
        out.append(jump(('deps-' + k, k[2:]) for k in self.reg.chapters))
        if self.forward:
            out.append('<h3>When an argument looks ahead</h3>')
        for row in self.forward:
            k, premise, number = row['user'], row['uses'], row['equation']
            equation = premise[:4] + '-eq-' + number
            require(equation in self.reg.nav, equation)
            out.append('<p>' + anchor(k, k) + ' uses ' + anchor(premise, premise)
                       + ', ' + anchor(equation, f'formula {int(premise[2:4])}.({number})') + '. '
                       + self.inline(row['resolution']) + '</p>')
        for ch, info in self.reg.chapters.items():
            out.append(group('deps-' + ch, f'<a href="#{ch}">{ch[2:]} · '
                             f'{self.inline(info["title"], False)}</a>', 'dependencies', 'Dependencies'))
            for k in info['results']:
                row = self.reg.index[k]
                label = self.inline(self.reg.db[k]['title'], False)
                link = routed('dep-' + k, k, f'<span>{k}</span> {label}', html=True)
                out.append(f'<div id="dep-{k}" class="eb-dep"><h4>{link}</h4>')
                out.append(refs('Uses', row['uses'].split()) + refs('Used by', row['used_by'].split()))
                out.append(refs('Sources', self.reg.db[k]['sources']) + refs('Also treats', self.treatments[k]))
                for tag, text in self.related[k]:
                    kind = 'Classical input' if tag.startswith('input-') else 'Question'
                    out.append(f'<div class="eb-refs"><span>{kind}</span>{anchor(tag, text)}</div>')
                out.append('</div>')
        return '\n'.join(out) + '</section>'

    def provenance(self):
        out = [section('provenance', 'Sources and parallel passages',
                       'A checked passage holds under the stated assumptions. A translation gives the '
                       'argument in another form. A qualification records a restriction or a correction. '
                       'Historical entries trace the development of the questions.'),
               jump(('src-' + abbr, abbr) for abbr in GROUPS),
               '<p>Each locator identifies a passage in the source text. The first byte belongs to the '
               'passage and the last bound is excluded. Where the VX paper also appears in Appendix B '
               'of Pascal and Fibonacci–Muhammad, both locators are given.</p>']
        total = 0
        for abbr, title in GROUPS.items():
            out.append(group('src-' + abbr, abbr + ' · ' + title, 'provenance', 'Sources'))
            for ident, row in self.sources.items():
                if not ident.startswith(abbr + '.'):
                    continue
                total += 1
                topic = HISTORICAL_TOPICS.get(ident, row['title'])
                out.append(f'<article class="eb-source" id="{ident}"><div class="eb-label">{ident} · '
                           f'{row["disposition"]}</div><h4>{self.inline(topic)}</h4>')
                locators = [escape(row[x]) for x in ('locator', 'parallel') if row[x]]
                out.append('<div class="eb-locator">' + ' · '.join(locators) + '</div>')
                out.append(self.paragraph(row['reader']))
                dest = row['reviewed_destination'].split()
                out.append(refs('Treatment', dest))
                out.append(refs('Other citations', (k for k in row['citations'].split() if k not in dest)))
                assigned = self.assignments[ident]
                for label, kind in [('Cited in', 'direct'), ('Cross-reference', 'cross-reference')]:
                    out.append(refs(label, (r['chapter'] for r in assigned if r['current'] == kind)))
                for a in assigned:
                    if a.get('reader'):
                        ch = a['chapter']
                        out.append('<div class="eb-note"><div class="eb-label">'
                                   + anchor(ch, 'Chapter ' + str(int(ch[2:]))) + ' · '
                                   + escape(a['assignment_disposition']) + '</div>'
                                   + self.paragraph(a['reader'])
                                   + refs('See', a['assignment_destination'].split()) + '</div>')
                out.append('</article>')
        require(total == len(self.sources), 'Source group missing')
        return '\n'.join(out) + '</section>'

    def end(self):
        return '\n'.join((self.document('questions'), self.document('classical'), self.vocabulary(True),
                          self.vocabulary(False), self.results(), self.dependencies(), self.provenance()))
