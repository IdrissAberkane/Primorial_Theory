"""Compare saved chapter HTML with the manuscript, independently of the book builder.

Run from Primorial_Theory with python3 -B Tools/test_edition_content.py PATH.html.
The source comments delimit reading text. Navigation, image data and Lean evidence
have separate audits. Figure captions and the non-Lean algorithm are reading text.
"""
from collections import Counter, defaultdict
from datetime import date
import csv
from html import unescape
from html.parser import HTMLParser
from itertools import zip_longest
import json
from pathlib import Path
import re
import sys

from corpus import ROOT, require, sha
from edition_math import FENCE, MATH, TAG, check_math, prepare, spans
from edition_prose import REPLACEMENTS
from math_breaks import signature


ROLES = ('statement', 'proof', 'example', 'plain', 'scope')
KINDS = dict(THM='Theorem', LEM='Lemma', PROP='Proposition', COR='Corollary',
             EX='Example', CONJ='Conjecture')
INLINE, DISPLAY, ALGORITHM, ROLE = '\ue901', '\ue902', '\ue903', '\ue904'
NODE = re.compile(r'<math\b.*?</math>', re.S)
ARCHIVE = re.compile(r'\*\*Source passages\.\*\*(?:\s*(?:and\s+)?'
                     r'(?:\[VX §3\]\([^)]*\)|[A-Z]+\.[A-Z][\d.]+(?:–[A-Z]\d+)?)\s*[,.;]?)+')


def rows(path):
    with (ROOT / path).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def sections(html, pattern, expected, context):
    """Return each delimited region and its preceding header, in document order."""
    cuts = list(re.finditer(pattern, html))
    require([m[1] for m in cuts] == [part for key in expected for part in (key, None)],
            context+' missing, duplicate or reordered source markers')
    start = 0
    for left, right in zip(cuts[::2], cuts[1::2]):
        if right.re.groups == 2:
            require(right[2]==left[1], left[1]+' wrong chapter closing marker')
        yield left[1], html[start:left.start()], html[left.end():right.start()]
        start = right.end()


def compact(text):
    return ' '.join(text.split())


def prose(markdown):
    text = re.sub(r'\[([^\]\n]+)\]\([^\n)]+\)', r'\1', markdown)
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    text = re.sub(r'\*([^*]+)\*', r'\1', text)
    return compact(re.sub(r'\x60([^\x60]+)\x60', r'\1', text))


def source_events(src, row, ch, owners):
    """Read the editorial line index, paragraph boundaries and literal table grid."""
    lines = src.splitlines()
    if row:
        marks = {}
        for role in ROLES:
            if row[role]:
                n = int(row[role]) - int(row['line'])
                require(0 < n < len(lines) and lines[n].startswith('**'), row['id']+' '+role)
                marks.setdefault(n, []).append(role+'-'+row['id'])
        for n, names in marks.items():
            lines[n] = '\n\n'+'\n\n'.join(ROLE+name for name in names)+'\n\n'+lines[n]
        lines = lines[1:]
    text = '\n'.join(lines)
    algorithms = iter(f[8:-3] for f in FENCE.findall(text) if f.startswith(chr(96)*3+'text\n'))
    text = FENCE.sub(lambda m: '\n\n'+(ALGORITHM if m[0][3:7]=='text' else '')+'\n\n', text)
    text = re.sub(r'^<a id="[^"]+"></a>\s*$', '', text, flags=re.M)
    text = MATH.sub(lambda m: '\n\n'+DISPLAY+''.join(TAG.findall(m[0]))+'\n\n'
                    if m[1] is not None else INLINE, text)
    caption = False
    for part in re.split(r'\n\s*\n|\n(?=\d+\. )', text):
        block = part.strip()
        if not block:
            continue
        if block.startswith(ROLE):
            yield 'role', block[1:]
        elif block.startswith(DISPLAY):
            number = block[1:]
            eq = ch+'-eq-'+number if number else ''
            yield 'equation', eq
            yield 'display', DISPLAY
            if number:
                yield 'label', '#'+owners[eq], eq, '('+number+')'
        elif block == ALGORITHM:
            yield 'pre', next(algorithms)
        elif block.startswith('!['):
            caption = True
        elif caption:
            yield 'figcaption', prose(block)
            caption = False
        elif block.startswith('|'):
            yield 'table', ''
            for n, line in enumerate(block.splitlines()):
                if n == 1:  # column alignment
                    continue
                yield 'tr', ''
                for cell in line.strip().split('|')[1:-1]:
                    yield ('th' if n == 0 else 'td'), prose(cell)
        elif block.startswith('#'):
            yield 'h4', prose(block.lstrip('# '))
        elif re.match(r'\d+\. ', block):
            number, item = block.split('. ', 1)
            yield 'item', int(number), prose(item)
        elif block.startswith(('- ', '* ')):
            for item in re.split(r'\n[-*] ', block[2:]):
                yield 'li', prose(item)
        else:
            yield 'p', prose(ARCHIVE.sub(' ', block))
    require(not caption, ch+' missing figure caption')


class ReadingText(HTMLParser):
    """Keep block and cell boundaries while ignoring typographic wrappers."""
    def __init__(self, key, html):
        super().__init__()
        self.key = key
        self.events = []
        self.current = None
        self.ordinal = None
        self.feed(html)
        self.close()
        require(not self.current, key+' unclosed reading text')

    def handle_starttag(self, tag, attrs):
        info = dict(attrs)
        classes = info.get('class', '').split()
        if tag == 'ol':
            self.ordinal = int(info.get('start', 1))
        elif tag in ('table', 'tr'):
            self.events.append((tag, ''))
        elif 'pt-location' in classes:
            self.events.append(('role', info['id']))
        elif 'pt-eq' in classes:
            self.events.append(('equation', info.get('id', '')))
        elif tag in ('p', 'li', 'h4', 'th', 'td', 'figcaption', 'pre') or 'pt-number' in classes:
            require(not self.current, self.key+' nested text '+tag)
            self.current = tag
            self.label = info.get('href'), info.get('data-origin')
            self.parts = []

    def handle_data(self, data):
        if self.current:
            self.parts.append(data)
        elif data.strip() == DISPLAY:
            self.events.append(('display', DISPLAY))
        else:
            require(not data.strip(), self.key+' unaccounted text '+repr(data[:100]))

    def handle_endtag(self, tag):
        if tag == 'ol':
            self.ordinal = None
        if self.current == tag:
            text = ''.join(self.parts)
            if tag == 'a':
                self.events.append(('label', *self.label, compact(text)))
            elif tag == 'li' and self.ordinal is not None:
                self.events.append(('item', self.ordinal, compact(text)))
                self.ordinal += 1
            else:
                self.events.append((tag, text if tag=='pre' else compact(text)))
            self.current = None


def formulas(key, src, html, baseline):
    """Check exact TeX, mode and visible operator tree in occurrence order."""
    expected = iter(spans(src))
    def validate(node):
        m = next(expected, None)
        require(m is not None, key+' additional math')
        original = baseline[m[0]]
        # prepare() already checked every identical node. Only reflow may differ.
        if node[0] != original:
            check_math(key, m, node[0])
            require(signature(node[0]) == signature(original), key+' changed math '+m[0][:100])
        return DISPLAY if m[1] is not None else INLINE
    result = NODE.sub(validate, html)
    require(next(expected, None) is None, key+' omitted math')
    return result


def visible(s):
    return compact(unescape(re.sub(r'<[^>]+>', '', s)))


def header(key, src, html, row, premises, baseline):
    state = 'open' if row['status']=='open' else 'conditional' if key in premises else 'proved'
    status = dict(open='Open conjecture', conditional='Proved implication · premise open',
                  proved='Proved under the stated hypotheses')[state]
    article = html.rsplit('<article ', 1)[-1]
    opening = article.partition('>')[0]
    require('id="'+key+'"' in opening.split() and 'class="pt-result '+state+'"' in opening,
            key+' result state')
    byline = KINDS[key[5:-3]]+' · '+key
    require(byline in visible(article.split('<h3>', 1)[0]), key+' kind or identifier')
    require(re.findall(r'<div class="pt-status">(.*?)</div>', article, re.S)==[status], key+' status')
    caution = []
    if state=='open':
        caution = ['The conjecture is open. The proof and Lean excerpts below establish only '
                   'the stated special cases or auxiliary steps.']
    elif state=='conditional':
        caution = ['The implication is proved. The premise is a separate question. '+
                   ' '.join(premises[key])]
    notes = re.findall(r'<p class="pt-caution">(.*?)</p>', article, re.S)
    require([visible(note) for note in notes]==caution, key+' scope warning')
    line = src.splitlines()[0]
    titles = re.findall(r'<h3>(.*?)</h3>', article, re.S)
    require(len(titles)==1 and visible(formulas(key, line, titles[0], baseline)) ==
            compact(MATH.sub(INLINE, line.split(' · ', 1)[1])), key+' title')
    return state


def chapter(info, html, records, premises, owners, counts):
    ch = info['id']
    raw = (ROOT / info['path']).read_text().split('## Manuscript\n', 1)[1]
    require(sha(raw.encode()) == info['sha256'], ch+' chapter digest')
    ids = ['intro-'+ch]+info['results']
    parts = re.split(r'(?=^### CH\d\d\.[A-Z]+\d{3} · )', raw, flags=re.M)
    require(len(parts)==len(ids), ch+' section count')
    baseline = prepare(ch, raw)
    saved = sections(html, r'<!-- source (\S+) -->|<!-- endsource -->', ids, ch)
    for src, (key, prefix, body) in zip(parts, saved):
        row = records.get(key)
        if key == ids[0]:
            titles = re.findall(r'<h2>(.*?)</h2>', prefix, re.S)
            title = info['title'].replace('$(p,p^2]$', 'from p to its square')
            require([visible(h) for h in titles]==[title], ch+' chapter title')
        else:
            require(row and sha(src.encode()) == row['sha256'], key+' source span')
            counts[header(key, src, prefix, row, premises, baseline)] += 1
        for old, new in REPLACEMENTS.get(ch, ()):
            src = src.replace(old, new)
        text = src.partition('\n')[2] if row else src
        body = re.sub(r'<(aside|nav|label)\b[^>]*>.*?</\1>|<img\b[^>]*>', '', body, flags=re.S)
        html_events = ReadingText(key, formulas(key, text, body, baseline)).events
        for n, (wanted, found) in enumerate(zip_longest(source_events(src, row, ch, owners), html_events), 1):
            require(wanted==found, f'{key} block {n} expected {str(wanted)[:180]}, got {str(found)[:180]}')
            counts[wanted[1].split('-',1)[0] if wanted[0]=='role' else wanted[0]] += 1
        counts['inline'] += sum(m[2] is not None for m in spans(src))
    counts['chapters'] += 1


def apparatus(book, chapters):
    """Test the opening sequence, all round trips from the foreword and attribution."""
    sequence=['top','foreword','abstract','wheel','guide','contents',*chapters,'questions',
              'classical','definitions','symbols','theorems','dependencies','provenance',
              'illustrations','equations','formal']
    ids=set(sequence)
    require([k for k in re.findall(r' id="([^"]+)"',book) if k in ids]==sequence, 'Book order')
    source=(ROOT/'Foundations/FRONT_MATTER.md').read_text()
    front=book[:book.index(' id="contents"')]
    require('<h1>Primorial <em>Theory</em></h1>' in front and 'v0.2' in front and
            source.splitlines()[2].strip('*') in front, 'Title page')
    author='Idriss J. Aberkane, Ph.D'
    cover=front.split('<header class="ed-title">',1)[1].split('</header>',1)[0]
    require(source.split('\n\n',3)[2]=='**'+author+'**' and
            re.findall(r'<meta name="author" content="([^"]*)">',front.split('</head>',1)[0])==[author]
            and re.findall(r'<p class="ed-author">([^<]+)</p>',cover)==[author],
            'Author credit must match the title page and HTML metadata')
    version,stamp=source.split('\n\n',4)[3].split(' · ')
    head=front.split('</head>',1)[0]
    require(version in cover and
            re.findall(r'<meta name="version" content="([^"]+)">',head)==[version] and
            f'<title>Primorial Theory · {version} · {stamp}</title>' in head,
            'Edition version must match source, cover and HTML metadata')
    dates=re.findall(r'<meta name="date" content="([^"]+)">',front.split('</head>',1)[0])
    require(len(dates)==1 and date.fromisoformat(dates[0]).strftime('%d %B %Y').lstrip('0')==stamp
            and re.findall(r'<time class="ed-date" datetime="([^"]+)">([^<]+)</time>',cover)==[(dates[0],stamp)],
            'Edition date must match source, title page and HTML metadata')
    baseline=prepare('Front',source)
    parts=re.split(r'^## (.+)$',source,flags=re.M)
    for k,title,part in zip(('abstract','wheel','guide'),parts[1::2],parts[2::2]):
        section=front.split(' id="'+k+'">',1)[1].split('</section>',1)[0]
        text=visible(formulas(k,part,section,baseline).replace('</h2>','</h2> '))
        require(text==prose(title+MATH.sub(lambda m:DISPLAY if m[1] else INLINE,part)),k+' content')
    def targets(s):
        return set(re.findall(r'href="#([^"]+)"',s))
    articles={m[1]:targets(m[0]) for m in re.finditer(r'<article class="pt-result \w+" id="([^"]+)".*?</article>',book,re.S)}
    plan=(ROOT/'Foundations/ASSEMBLY.md').read_text()
    destinations=dict(re.findall(r'^\| (fw-[a-z]+) \| (CH[^|]+) \|',plan,re.M))
    require(len(destinations)==5 and sum(len(k.split(', ')) for k in destinations.values())==19,'Foreword plan')
    destinations.update({'fig-F.1':destinations['fw-tensor'],'fig-F.2':destinations['fw-principles']})
    for k,results in destinations.items():
        end='</figure>' if k.startswith('fig-') else '<h2'
        links=targets(front.split(' id="'+k+'"',1)[1].split(end,1)[0])
        for i in results.split(', '):
            require(i in links and k in articles[i],k+' round trip '+i)
    notes={m[1]:targets(m[0]) for m in re.finditer(
        r'<article id="([^"]+)" class="eb-question".*?</article>',book,re.S)}
    for table,prefix in [('questions',''),('classical','input-')]:
        for item in rows('Foundations/Edition/'+table+'.tsv'):
            k=prefix+item['key']
            require(set(item['uses'].split())<=notes.pop(k),k+' references')
    require(not notes,'Unregistered question or classical input')
    sources={m[1]:m[0] for m in re.finditer(
        r'<article class="eb-source" id="([^"]+)".*?</article>',book,re.S)}
    assignments=rows('Ledger/assignment-resolution.tsv')
    by_id=defaultdict(set)
    for a in assignments:
        by_id[a['id']].add(a['chapter'])
    catalogue=rows('Ledger/source-resolution.tsv')
    for item in catalogue:
        k=item['id']
        body=sources.pop(k)
        need=set(item['citations'].split()+item['reviewed_destination'].split())-{'NONE'}
        require(need|by_id[k]<=targets(body), k+' treatments and chapter assignments')
        require(all(item[x] in unescape(body) for x in ('locator','parallel')),k+' source locators')
        require(all(k in articles[t] for t in item['citations'].split() if t!='NONE'),k+' citation links')
    require(not sources,'Unregistered sources')
    print('PASS | 19 section and 4 plate round trips, front matter, questions, classical inputs,',
          len(catalogue),'sources and',len(assignments),'assignments')


def audit(path):
    book = Path(path).read_text(encoding='utf-8')
    manifest = json.loads((ROOT/'Ledger/edition-manifest.json').read_text())
    records = {r['id']:r for r in rows('Ledger/edition-claims.tsv')}
    owners = {r['id']:r['owner'] for r in rows('Ledger/navigation.tsv') if r['kind']=='equation'}
    premises = defaultdict(list)
    for q in rows('Foundations/Edition/questions.tsv'):
        if q['kind']=='premise':
            for i in q['uses'].split():
                premises[i].append(q['question'])
    chapters = {d['id']:d for d in manifest['chapters']}
    apparatus(book,chapters)
    counts = Counter()
    for ch, _, html in sections(book, r'<!-- chapter (CH\d\d) -->|<!-- end (CH\d\d) -->', chapters, 'book'):
        chapter(chapters[ch], html, records, premises, owners, counts)
    totals = manifest['totals']
    for role in ROLES:
        expected = totals['status']['open'] if role=='scope' else totals['results']
        require(counts[role] == expected, 'Wrong role total for '+role)
    for key, name in [('inline','inline'), ('display','display'), ('label','equations'),
                      ('figcaption','figures')]:
        require(counts[key]==totals[name], 'Wrong total for '+name)
    print('PASS | edition content', dict(counts))


if __name__ == '__main__':
    if len(sys.argv)!=2:
        raise SystemExit('Usage: python3 -B Tools/test_edition_content.py BOOK.html')
    audit(sys.argv[1])
