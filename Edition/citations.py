"""Compare formula citations in the numbered book with the recorded proof inputs.

The owner is a position, not a judgment about logical dependence. A definition
between two numbered proofs can be filed under the preceding result. Citations
in the automatically generated lists and the atlas are excluded.
"""
import csv
from collections import Counter
from functools import lru_cache
from html import unescape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT.parent / 'Build'
SOURCE = re.compile(r'<!-- source (\S+) -->(.*?)<!-- endsource -->', re.S)
TOKEN = re.compile(
    r'id="(statement|proof|example|plain|scope)-CH\d\d\.[A-Z]+\d+"'
    r'|<nav [^>]*class="ed-position ed-section">'
    r'|id="(CH\d\d-eq-[^"]+)"'
    r'|<a href="#(CH\d\d-eq-[^"]+)">')
MATH = re.compile(r'<math\b.*?<annotation encoding="application/x-tex">(.*?)</annotation>.*?</math>', re.S)


# The same label belongs to a different formula in the citing chapter.
# Each replacement stays within one result, including its example.
ROUTES = [('CH23.THM044', '9', 'CH07.LEM002', 1),
          ('CH25.LEM002', '26', 'CH22.LEM004', 2)]


def route(text):
    for src, label, owner, count in ROUTES:
        start = text.index(f'<!-- source {src} -->')
        end = text.index('<!-- endsource -->', start)
        raw = text[start:end]
        before = f'<a href="#{src[:4]}-eq-{label}">({label})</a>'
        after = f'<a href="#{owner[:4]}-eq-{label}">({label})</a>'
        assert raw.count(before) == count, (src, before)
        text = text[:start] + raw.replace(before, after) + text[end:]
    return text


def snippet(text, pos):
    def plain(s):
        return ' '.join(unescape(re.sub(r'<[^>]*>', '', s)).split())
    return (plain(text[max(0, pos-480):pos])[-90:] + ' ▶ ' +
            plain(text[pos:pos+525])[:110]).replace('\t', ' ')


def main():
    with (ROOT/'Ledger/edition-claims.tsv').open() as fp:
        deps = {r['id']: r['uses'].split()
                for r in csv.DictReader(fp, delimiter='\t', quoting=csv.QUOTE_NONE)}

    @lru_cache(None)
    def upstream(k):
        return set(deps[k]).union(*(upstream(d) for d in deps[k]))

    base = (BUILD/'Primorial_Theory.html').read_text()
    owners, quotes, seen = {}, [], set()
    for block in SOURCE.finditer(base):
        name, raw = block.groups()
        assert name not in seen
        seen.add(name)
        part = 'intro' if name.startswith('intro-') else 'inputs'
        # Strip MathML before extracting context so the accessible source
        # and the presentation do not repeat every symbol.
        text = MATH.sub(lambda m: '$'+m[1]+'$', raw)
        text = re.sub(r'<img [^>]+>', '', text)
        assert re.findall(r'<a href="#CH\d\d-eq-[^"]+">', raw) == re.findall(
            r'<a href="#CH\d\d-eq-[^"]+">', text)
        for token in TOKEN.finditer(text):
            zone, target, ref = token.groups()
            if target:
                assert target not in owners, target
                owners[target] = name, part
            elif ref:
                quotes.append((name, part, ref, snippet(text, token.start())))
            else:
                part = zone or 'section'
    assert seen == set(deps) | {f'intro-CH{i:02}' for i in range(1,28)}
    assert owners.keys() == set(re.findall(r'id="(CH\d\d-eq-[^"]+)"', base))

    for src, label, owner, count in ROUTES:
        ref = f'{owner[:4]}-eq-{label}'
        assert owners[ref][0] == owner and owner in deps[src]
        assert sum(k == src and t == ref for k, _, t, _ in quotes) == count
        assert not any(k == src and t == f'{src[:4]}-eq-{label}' for k, _, t, _ in quotes)
    stats = Counter()
    table = []
    for src, where, ref, note in quotes:
        dst, zone = owners[ref]
        if src == dst:
            route = 'local'
        elif src not in deps or dst not in deps or zone == 'section' or where == 'section':
            route = 'context'
        elif dst in deps[src]:
            route = 'direct'
        elif dst in upstream(src):
            route = 'indirect'
        else:
            route = 'outside'
        stats[route] += 1
        table.append((route, src, where, ref, dst, zone, note))
    from chapter_review import verify
    verify(table)
    out = BUILD/'chapter-citations.tsv'
    with out.open('w', newline='') as fp:
        w = csv.writer(fp, delimiter='\t', lineterminator='\n')
        w.writerow(('route', 'reading', 'part', 'equation', 'location', 'target_part', 'excerpt'))
        w.writerows(table)
    print(len(owners), 'numbered equations,', len(quotes), 'citations inside source blocks.')
    print(dict(stats))
    print('Proof citations outside recorded ancestry:',
          sum(row[0] == 'outside' and row[2] == 'proof' for row in table))
    print(out)


if __name__ == '__main__':
    main()
