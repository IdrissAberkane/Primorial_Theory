"""Record the direct mathematical inputs of each supplement and check the joint graph.

Review/dependencies.tsv contains editorial judgments. NextVersion/supplement-dependencies.tsv
is generated from these decisions and the original ledger. A changed passage needs a
fresh decision before its stored checksum can be updated with --accept ID [ID ...].
"""
import argparse
import csv
import hashlib
from functools import lru_cache
from graphlib import TopologicalSorter
from html import escape
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / 'NextVersion'
INDEX = OUT / 'supplement-dependencies.tsv'
PARTIAL = {('DETECT.PROP002', 'CH24.CONJ001'): '65',
           ('DETECT.COR002', 'CH24.CONJ002'): '67',
           ('LOGICFLOW.THM009', 'CH27.CONJ001'): '133a'}


def rows(path):
    with path.open(encoding='utf-8') as fp:
        return list(csv.DictReader(fp, delimiter='\t', quoting=csv.QUOTE_NONE))


def inputs():
    result = {}
    for row in rows(HERE / 'Review/dependencies.tsv'):
        key = row['claim']
        assert key not in result and row['uses'] and row['reason'].strip() and len(row) == 3, row
        deps = [] if row['uses'] == '-' else row['uses'].split()
        assert len(deps) == len(set(deps)), key
        result[key] = deps
    return result


def navigation():
    # Keep the editorial reasoning out of the reader. Links to the evidence
    # inside an open statement go directly to the proved equation.
    result = {}
    for key, deps in inputs().items():
        if not deps:
            continue
        def anchor(dep):
            eq = PARTIAL.get((key, dep))
            if eq:
                return f'<a href="#{dep[:4]}-eq-{eq}">{dep} · proved ({eq})</a>'
            return f'<a href="#{escape(dep)}">{escape(dep)}</a>'
        result[key] = (f'<nav class="ax-uses" aria-label="Inputs to {key}" data-proof="{key}">'
                       '<strong>Proof inputs</strong>' + ''.join(map(anchor, deps)) + '</nav>')
    return result


def hashes(supplements):
    found = {}
    for folder in ('Chapters', 'Inserts'):
        for path in sorted((HERE / folder).glob('*.md')):
            text = path.read_text()
            headers = list(re.finditer(r'^#{2,4} ([A-Z]+\.[A-Z]+\d{3}) · ', text, re.M))
            for i, header in enumerate(headers):
                key = header[1]
                end = headers[i+1].start() if i+1 < len(headers) else len(text)
                assert key not in found, key
                row = supplements[key]
                name = path.stem if folder == 'Chapters' else 'Inserts/' + path.stem
                assert name == row['chapter'] and text.count('\n', 0, header.start())+1 == int(row['line']), key
                # Also guard the introductory hypotheses preceding the first heading.
                part = text[:headers[0].start()] + text[header.start():end]
                found[key] = hashlib.sha256(part.strip().encode()).hexdigest()
    assert found.keys() == supplements.keys()
    return found


def check(accept, trace):
    old = rows(ROOT / 'Ledger/edition-claims.tsv')
    supplements = {r['claim']:r for r in rows(OUT / 'new-results.tsv')}
    extra = inputs()
    assert extra.keys() == supplements.keys(), (extra.keys() ^ supplements.keys())
    uses = {r['id']:r['uses'].split() for r in old}
    assert not uses.keys() & extra.keys()
    opened = {r['id'] for r in old if r['status'] == 'open'}
    assert {(k, dep) for k, deps in extra.items() for dep in deps if dep in opened} == PARTIAL.keys()
    uses.update(extra)
    down = {k: set() for k in uses}
    for key, deps in uses.items():
        for d in deps:
            assert d in down, (key, d)
            down[d].add(key)
    order = list(TopologicalSorter(uses).static_order())
    assert len(order) == len(uses)
    digests = hashes(supplements)
    saved = {r['claim']:r['sha256'] for r in rows(INDEX)} if INDEX.exists() else {}
    changed = {k for k in digests if saved.get(k) != digests[k]}
    if changed != set(accept):
        raise SystemExit('Review changed supplement text, then accept exactly these identifiers: ' +
                         ' '.join(sorted(changed)))

    @lru_cache(None)
    def reach(k):
        return set().union(down[k], *(reach(d) for d in down[k]))

    @lru_cache(None)
    def above(k):
        return set().union(uses[k], *(above(d) for d in uses[k]))

    records = [('claim', 'uses', 'used_by', 'all_prerequisites', 'downstream', 'sha256')]
    for k in supplements:
        records.append((k, ' '.join(uses[k]) or '-', ' '.join(sorted(down[k])) or '-',
                        len(above(k)), len(reach(k)), digests[k]))
    output = ''.join('\t'.join(map(str, r)) + '\n' for r in records)
    if accept or not INDEX.exists() or INDEX.read_text() != output:
        INDEX.write_text(output)
    print(len(extra), 'supplements,', sum(map(len, extra.values())), 'direct references,',
          sum(not d for d in extra.values()), 'without ledger inputs,', len(order), 'nodes in the acyclic graph.')
    for key in trace:
        if key not in uses:
            raise SystemExit('Unknown identifier ' + key)
        print(key, 'direct inputs', *uses[key])
        print('Direct uses', *sorted(down[key]))
        print('All downstream', len(reach(key)), *[k for k in order if k in reach(key)])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    opt = argparse.ArgumentParser(description=__doc__)
    opt.add_argument('--accept', nargs='+', default=[], metavar='ID')
    opt.add_argument('--trace', nargs='+', default=[], metavar='ID')
    args = opt.parse_args()
    check(args.accept, args.trace)
