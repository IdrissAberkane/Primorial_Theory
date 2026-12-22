"""Rank contributor proposals from public locators and audit the original packet when present."""
import argparse
from collections import Counter
import csv
from hashlib import sha256
from pathlib import Path
import re
from zipfile import ZipFile

from rank_finoga import EFFECT, SCOPE, require

OUT = Path(__file__).resolve().parents[1] / 'NextVersion'
PACKET = OUT / 'StaticReview.zip'
EXPECTED = '0f4a1799991876bd6c1cf9201f4c079a15701535c22a2855a478b4fb8d7cfc2f'
LOCATOR_SHA256 = 'e40b4898d5813bc7c31a1c7641b23c249e6e21c21f3998731c25bba590709252'
ROLE = {'foundation': 3, 'transfer': 3, 'tool': 2, 'caution': 2, 'case': 1}
OBSERVATION = {'physical': 2, 'related': 1, 'model': 0}


def packet_inventory():
    require(sha256(PACKET.read_bytes()).hexdigest() == EXPECTED,
            'Contributor packet changed. Reassess the statements and their line numbers.')
    found = {}
    with ZipFile(PACKET) as archive:
        for path in archive.namelist():
            if not path.endswith('.md'):
                continue
            name = Path(path).name
            for line, text in enumerate(archive.read(path).decode('utf-8').splitlines(), 1):
                m = re.match(r'^\*\*(Lemma|Theorem)\b', text)
                if m:
                    kind = m[1].lower()
                elif name == 'Sections.md' and text == '## 2. Uniform section theorem':
                    kind = 'theorem'
                else:
                    continue
                require((name, line) not in found, 'Ambiguous locator in ' + path)
                found[name, line] = (kind, path.split('/')[0])
    return found


def inventory():
    # Normalize line endings so the published digest also works on CRLF checkouts.
    text = (OUT / 'static-locators.tsv').read_text(encoding='utf-8')
    require(sha256(text.encode('utf-8')).hexdigest() == LOCATOR_SHA256,
            'The public declaration locators differ from the audited inventory.')
    found = {}
    rows = csv.reader(text.splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE)
    require(next(rows) == ['file', 'line', 'kind', 'folder'], 'Unexpected locator columns')
    for name, line, kind, folder in rows:
        key = name, int(line)
        require(key not in found, f'Duplicate locator {key}')
        found[key] = kind, folder
    if PACKET.exists():
        require(packet_inventory() == found, 'The packet and public declaration locators disagree.')
    return found


def read_scores():
    left = inventory()
    rows = []
    with (OUT / 'static-rank-judgments.tsv').open(encoding='utf-8', newline='') as stream:
        for row in csv.DictReader(stream, delimiter='\t', quoting=csv.QUOTE_NONE):
            key = row['file'], int(row['line'])
            require(key in left, f'Duplicate or missing declaration {key}')
            kind, folder = left.pop(key)
            require(kind == row['kind'] and row['reason'].strip() and '|' not in row['reason'],
                    f'Check judgment for {key}')
            row['use'] = ROLE[row['role']] + OBSERVATION[row['observation']]
            row['power'] = SCOPE[row['scope']] + EFFECT[row['conclusion']]
            row['folder'] = folder
            rows.append(row)
    require(not left, f'Unread declarations {sorted(left)}')
    for axis in ('use', 'power'):
        for row in rows:
            row[axis + '_rank'] = 1 + sum(other[axis] > row[axis] for other in rows)
    return rows


def render(rows):
    counts = Counter(r['kind'] for r in rows)
    files = len({r['file'] for r in rows})
    lines = [f"""# The frozen twin-window notes · Editorial priorities

The [contributor packet](StaticReview.md) contains {counts['lemma']} lemma and {counts['theorem']} theorem statements in {files} Markdown files. The tables rank those {len(rows)} statements together. The two axes answer different questions. Which argument would be useful to check first for the stopped twin window? How much could the stated result establish under its own hypotheses?

This is a reading order for proposals. **These scores give no proof credit.** For the adopted mathematics use the [current book](Ranking.md) and its proof reviews. Restatements across lists do not add discoveries.

## Where the arithmetic enters

* In [the terminal allocation](../Edition/Review/Terminal.md), one maximizing cut prices every restriction. The cut gives a way to ask how much of a competing demand the same centres could pay. A terminal survivor at a crossing need not be a twin.
* [The product and integral review](../Edition/Review/Static.md) keeps the crossing prime and the scale after each test. The sign of the individual correction matters when returning to the physical maximum.
* [A common direction](../Edition/Review/Shifts.md) must use compatible residues. [The order review](../Edition/Review/Orders.md) explains why an estimate for a chosen cyclic order or almost every order leaves the increasing order open. A strict upper estimate below one quarter for the original normalized cost remains open.

## How to read a rank

**Use** adds the role and the observation. A foundation or transfer earns 3 points, a supporting tool or caution earns 2 and a specific case earns 1. Add 2 for the physical stopped history, its actual populations or its cost, 1 for a related measurement such as a changed order or a different window statistic, and 0 for an abstract or artificial model. A model can have high power even when the route back to the physical window is missing.

**Power** rates the proposed conclusion. Add its breadth to its effect using the [book rubric](Ranking.md#how-to-read-the-ranks). General, family, restricted and finite statements receive 3, 2, 1 and 0 points. A criterion or obstruction adds 4, an identity, estimate or quantitative transfer adds 3, a reduction adds 2 and an ingredient adds 1. This measures scope on the page. A criterion still needs its premise.

Rank 1 is highest. Ties share the same position. The [individual assessments](static-rank-judgments.tsv) give every score component. The [public inventory](static-locators.tsv) records the filename, line, kind and folder of each declaration. See [provenance](StaticReview.md#provenance) for the scope of the source audit. **L** denotes a lemma and **T** a theorem. The inventory includes the separately headed uniform section theorem. The binary reconstruction section introduces its labelled Theorem 1 and counts once. The reading copy repeats the prose. The guide excludes code blocks and the 118 theorem declarations in 16 Lean files in the packet. Its ranks apply only to the mathematical prose."""]
    for folder in sorted({r['folder'] for r in rows}):
        section = [r for r in rows if r['folder'] == folder]
        lines.extend(('', f'## {folder}', '', '| File and line | Kind | Use | Power | What to examine |',
                      '| --- | --- | ---: | ---: | --- |'))
        for r in sorted(section, key=lambda x: (x['use_rank'], x['power_rank'], x['file'], int(x['line']))):
            lines.append(f"| {r['file']} L{r['line']} | {r['kind'][0].upper()} | {r['use_rank']} | "
                         f"{r['power_rank']} | {r['reason']} |")
    lines.extend(('', 'Run `python3 -B Tools/rank_finoga_static.py --check` from the repository root. '
                  'The check verifies the public inventory digest, matches each declaration to one assessment '
                  'and recomputes both rankings. When the original packet is present, the check also verifies '
                  'its digest and compares its declarations with the inventory.', ''))
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    rows = read_scores()
    path = OUT / 'StaticRanking.md'
    guide = render(rows)
    if parser.parse_args().check:
        require(path.read_text(encoding='utf-8') == guide, 'Stale contributor guide')
    else:
        path.write_text(guide, encoding='utf-8')
    print(f'PASS | {len(rows)} contributor statements in {len(set(r["file"] for r in rows))} files, '
          'including the separately headed section theorem.')
    print('Public inventory verified. ' + ('Original packet verified.' if PACKET.exists()
                                           else 'Original packet absent.'))


if __name__ == '__main__':
    main()
