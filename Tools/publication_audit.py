"""Read-only inventory of the current chapters. No claim is certified by this test.

Use --claims or --sources to stream the corresponding review table as TSV.
A span means the text from one numbered heading up to the next numbered
heading. Citations, figure positions and markers are only editorial signals.
"""
import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
HEADING = re.compile(r'^### (CH\d\d\.[A-Z]+\d{3})\b', re.M)
FENCE = re.compile(r'^```lean\n(.*?)^```\s*$', re.M | re.S)
PLATE = re.compile(r'!\[[^]\n]*\]\(([^)]+\.svg)\)')
MARKERS = {'proof': r'Proof\b', 'example': r'(?:[^\n*]* and )?worked examples?\b',
           'plain': r'(?:In )?plain English\b', 'evidence': r'Evidence and limit\b'}


def load(name):
    return json.loads((ROOT / 'Ledger' / (name + '.json')).read_text(encoding='utf-8'))


def write_table(header, rows):
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow(header)
    out.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--sources', action='store_true')
    mode.add_argument('--claims', action='store_true')
    args = parser.parse_args()
    claims = load('claims')
    records = {c['id']: c for c in claims}
    if len(claims) != len(records):
        raise SystemExit('Duplicate result IDs in ledger')
    sources, headings = load('source-results'), load('discussion')
    assigned, citations = defaultdict(list), defaultdict(list)
    for job in load('roadmap'):
        for sid in job['sources']:
            assigned[sid].append(job['id'])
    for c in claims:
        for sid in c['sources']:
            citations[sid].append(c['id'])
    if args.sources:
        rows = []
        for sid, source in {**sources, **headings}.items():
            directly = {c[:4] for c in citations[sid]}
            rows.append((sid, source.get('title', source.get('heading')),
                         ' '.join(assigned[sid]), ' '.join(citations[sid]),
                         ' '.join(sorted(set(assigned[sid]) - directly))))
        write_table(['source', 'label', 'assigned_chapters', 'direct_citations',
                     'assignments_without_same_chapter_citation'], rows)
        return
    spans, embedded = {}, []
    for path in sorted((ROOT / 'Chapters').glob('CH*.md')):
        text = path.read_text(encoding='utf-8')
        start = text.index('## Manuscript\n') + len('## Manuscript\n')
        matches = list(HEADING.finditer(text, start))
        embedded.extend(PLATE.findall(text[start:]))
        for i, match in enumerate(matches):
            key = match[1]
            if key in spans or not key.startswith(path.stem + '.'):
                raise SystemExit('Duplicate or misplaced heading ' + key)
            end = matches[i+1].start() if i+1 < len(matches) else len(text)
            spans[key] = (text.count('\n', 0, match.start())+1, text[match.start():end])
    if spans.keys() != records.keys():
        raise SystemExit('Heading mismatch ' + str(spans.keys() ^ records.keys()))
    order = {k: i for i, k in enumerate(spans)}
    rows, forward, missing, unmatched, cross, unprinted = [], [], [], [], [], []
    counts = Counter()
    data = {}
    for key, (line, body) in spans.items():
        c = records[key]
        markers = [int(bool(re.search(r'^\*\*' + pattern, body, re.I | re.M)))
                   for pattern in MARKERS.values()]
        fences = FENCE.findall(body)
        for file in c['lean']:
            if file not in data:
                data[file] = (ROOT / file).read_text(encoding='utf-8')
        for fence in fences:
            snippet = fence.strip()
            units = [data[f] for f in c['lean'] if snippet in data[f]]
            if not units:
                unmatched.append(key)
            for name in re.findall(r'^\s*theorem\s+([^\s:(]+)', snippet, re.M):
                if not any(re.search(r'#print axioms\s+(?:[\w.]+\.)?' + re.escape(name) + r'(?=\s|$)', u) for u in units):
                    unprinted.append((key, name))
        if not fences:
            missing.append(key)
        for dep in c['uses']:
            if order[dep] > order[key]:
                forward.append((key, dep))
            if c['status'] == 'proved' and records[dep]['status'] != 'proved':
                cross.append((key, dep))
        counts.update(dict(zip(MARKERS, markers)))
        counts['lean'] += len(fences)
        rows.append([key, line, c['status'], *markers, len(fences), c['lean_status'],
                     ' '.join(c['lean']), ' '.join(c['figures']), ' '.join(PLATE.findall(body)),
                     ' '.join(c['sources']), ' '.join(c['uses'])])
    if args.claims:
        write_table(['id', 'line', 'status', 'proof', 'example', 'plain', 'evidence',
                     'inline_lean', 'lean_status', 'units', 'assigned_figures', 'nearby_embeds',
                     'sources', 'depends_on'], rows)
        return
    print('Records', len(rows), dict(Counter(c['status'] for c in claims)))
    print('Markers', dict(counts))
    for field in ('figures', 'lean', 'certificates', 'uses'):
        ids = [f for c in claims for f in c[field]]
        print(field, len(ids), 'links to', len(set(ids)), 'distinct targets')
    print('Embedded SVG paths', len(set(embedded)), 'in', len(embedded), 'occurrences')
    for corpus in (sources, headings):
        gaps = [k for k in corpus if not citations[k]]
        print('No direct citations', len(gaps), 'of', len(corpus), *gaps)
    pairs = {(a, s) for s in sources for a in assigned[s]}
    cited = {(k[:4], s) for s in sources for k in citations[s]}
    print('Reading assignments', len(pairs), 'cited in same chapter', len(pairs & cited))
    print('No inline Lean', len(missing), *missing)
    print('Snippet not found verbatim in assigned units', unmatched)
    print('No matching direct axiom print in snippet units', unprinted)
    print('Forward uses', forward)
    print('Proved depending on other statuses', cross)


if __name__ == '__main__':
    main()
