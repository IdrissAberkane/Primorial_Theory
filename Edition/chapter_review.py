"""Verify reviewed destinations in the assembled chapter-citation table.

Run after Edition/citations.py. Inside citations.main(), verify(table) may be
called directly, avoiding a second read of the generated table.
"""
from collections import Counter
import csv
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
CITATIONS = HERE.parent.parent / 'Build/chapter-citations.tsv'
REVIEW = HERE / 'Review/chapter-citations.tsv'
SOURCE = ('route', 'reading', 'part', 'equation', 'location', 'target_part', 'excerpt')
FIELDS = ('reading', 'part', 'equation', 'occurrence', 'route', 'location',
          'target_part', 'verdict', 'reason')

# Keep checking the exact links that became direct after a route or input repair.
DIRECT = {
    ('CH12.PROP007', 'proof', 'CH12-eq-49'): 2,
    ('CH23.THM044', 'example', 'CH07-eq-9'): 1,
    ('CH25.LEM002', 'proof', 'CH22-eq-26'): 2,
}


def read_tsv(path, fields):
    with path.open(encoding='utf-8', newline='') as stream:
        reader = csv.reader(stream, delimiter='\t')
        if tuple(next(reader, ())) != fields:
            raise ValueError(f'{path}: wrong header, expected {fields}')
        for line, row in enumerate(reader, 2):
            if len(row) != len(fields):
                raise ValueError(f'{path}:{line}: expected {len(fields)} fields')
            yield tuple(row)


def verify(table, review=REVIEW):
    """Match a decision to the nth reading of this target in this part.

    The first two references to one equation can have distinct purposes. A
    global line number, set of targets or count by route cannot identify them.
    """
    required = {}
    seen = Counter()
    direct = Counter()
    for route, reading, part, equation, location, target_part, _ in table:
        triple = (reading, part, equation)
        seen[triple] += 1
        if route == 'local':
            continue
        if route == 'direct':
            if triple not in DIRECT:
                continue
            direct[triple] += 1
        elif route not in {'context', 'indirect', 'outside'}:
            raise ValueError(f'Unknown route {route}: {triple}')
        key = (*triple, str(seen[triple]))
        required[key] = (route, location, target_part)
    if dict(direct) != DIRECT:
        raise ValueError(f'Check repaired direct citations: {dict(direct)}, expected {DIRECT}')
    reviewed = {}
    for line, row in enumerate(read_tsv(review, FIELDS), 2):
        key = row[:4]
        if key in reviewed:
            raise ValueError(f'{review}:{line}: duplicate review {key}')
        if not re.fullmatch('[a-z][a-z-]*', row[7]) or not row[8].strip():
            raise ValueError(f'{review}:{line}: missing verdict or reason for {key}')
        reviewed[key] = row[4:7]
    if required != reviewed:
        discrepancies = [(key, required.get(key), reviewed.get(key))
                         for key in sorted(required.keys() | reviewed.keys())
                         if required.get(key) != reviewed.get(key)]
        raise ValueError(f'{len(discrepancies)} chapter citations need review '
                         f'(occurrence, assembled, reviewed): {discrepancies[:8]}')
    counts = Counter(route for route, _, _ in required.values())
    print(len(required), 'chapter citation decisions verified:', dict(counts))
    return counts


if __name__ == '__main__':
    verify(read_tsv(CITATIONS, SOURCE))
