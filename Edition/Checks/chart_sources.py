"""Verify the locators in the two tariff source comparisons and the marked-count table."""
from pathlib import Path
import csv
import re
from moments import MILLIONTHS, NODES

EDITION = Path(__file__).resolve().parents[1]
OUT = EDITION.parent / 'NextVersion'


def rows(path):
    with path.open(encoding='utf-8', newline='') as fp:
        yield from csv.DictReader(fp, delimiter='\t', quoting=csv.QUOTE_NONE)


def check():
    claims = {r['claim'] for r in rows(OUT/'new-results.tsv')}
    claims.update(r['id'] for r in rows(OUT.parent/'Ledger/edition-claims.tsv'))
    chart_refs = {r['key']:set(r['references'].split()) for r in rows(OUT/'chart-index.tsv')}
    charts = set(chart_refs)
    lengths = {k: len((OUT/name).read_text().splitlines()) for k, name in [
        ('NEG', 'Negentropy_Tariffs.tex'), ('MIX', 'Primorial_Mixing_and_Discrepancy_Tariffs.tex')]}
    reports = ('TariffVolumes', 'TariffFamilies', 'TariffTransforms')
    reviewed = []
    for name in reports:
        text = (EDITION/'Review'/f'{name}.md').read_text()
        reviewed.extend(re.findall(r'^\| ([a-z0-9-]+) \|', text, re.M))
    assert reviewed == [r['key'] for r in rows(EDITION/'Review/crosswalk.tsv')]
    distinct = set()
    for r in rows(EDITION/'Review/crosswalk.tsv'):
        key = r['key']
        assert all(r.values()) and key not in distinct and len(r) == 14, key
        distinct.add(key)
        for k, size in lengths.items():
            for interval in r[k].split(','):
                ends = list(map(int, interval.split('-')))
                assert 1 <= len(ends) <= 2 and 1 <= ends[0] <= ends[-1] <= size, (key, k, interval)
        assert r['status'] in {'Conditional', 'Necessary', 'Open', 'Proved', 'Refuted'}
        for field, universe in [('claims', claims), ('charts', charts)]:
            refs = r[field].split()
            assert refs and set(refs) <= universe, (key, field, set(refs)-universe)
        # A nearby chart is insufficient. Every row must share evidence with
        # each cited chart, including the general elliptic divisor experiment.
        for chart in r['charts'].split():
            assert chart_refs[chart].intersection(r['claims'].split()), (key, chart)
    for name in ('mersenne', 'fibonacci', 'lucas', 'pell', 'sds', 'eds'):
        assert {'mask-'+name, 'error-'+name, 'hit-'+name} <= distinct, name

    table = re.findall(r'^\| (\d+) \| (\d+) \| ([\d.]+) \| (.*?) \|$',
                       (EDITION/'Chapters/Moments.md').read_text(), re.M)
    assert len(table) == len(NODES) == len(MILLIONTHS)
    for m, (idx, degree, threshold, roots) in enumerate(table):
        whole, frac = divmod(MILLIONTHS[m], 10**6)
        assert (idx, degree) == (str(m), str(2*m+1))
        assert threshold == (f'{whole}.{frac:06d}' if frac else str(whole))
        assert roots == (', '.join(map(str, NODES[m])) or '—')
    print('PASS |', len(distinct), 'paired tariff readings and', len(table), 'printed boundaries.')


if __name__ == '__main__':
    check()
