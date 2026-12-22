"""Rank reviewed mathematical passages in the six original HTML sources separately."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from pathlib import Path
import html
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from Tools import rank_finoga_sources as scores

base = scores.base
OUT = ROOT / 'NextVersion'
GROUPS = {
    'GEN': 'General Primorial Theory',
    'ISO': 'Primorial Isotropic Haar',
    'DIA': 'Diagonal hypercubes and Hurwitz mass',
    'PFM': 'Pascal, Fibonacci and Muhammad',
    'VX': 'The Hurwitz histogram',
    'ARC': 'Conversation and roadmap'
}
MODES = {'checked':'carried', 'translated':'carried', 'qualified':'revised'}


def digest(row):
    fields = ('id','title','type','locator','sha256','parallel','parallel_sha256',
              'disposition','reviewed_destination','finding')
    return sha256('\n'.join(row[k] for k in fields).encode()).hexdigest()


def passage(blobs, locator, expected):
    m = re.fullmatch(r'(\w+)#([^ ]+) \[(\d+),(\d+)\)', locator)
    base.require(m and m[1] in blobs, f'Invalid locator {locator}')
    data = blobs[m[1]]
    piece = data[int(m[3]):int(m[4])]
    base.require(piece and sha256(piece).hexdigest()==expected, f'Changed passage {locator}')
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', '', piece.decode())).split())


def definitions():
    register = base.keyed(base.LEDGER/'source-resolution.tsv', 'id')
    book = base.keyed(base.OUT/'ranking.tsv', 'claim', True)
    source = base.keyed(base.OUT/'ranking-sources.tsv', 'source_id', True)
    marks = base.keyed(OUT/'primary-ranks-judgments.tsv', 'passage', True)
    base.require({k for k,r in register.items() if r['disposition']!='historical'} == marks.keys(),
                 'Read and assess the changed list of primary passages.')
    base.require({k for k,r in source.items() if r['source'].startswith('Sources/')} == register.keys(),
                 'The primary concordance is stale. Run Tools/rank_finoga.py first.')
    numbered = json.loads((base.LEDGER/'source-results.json').read_text())
    base.require(set(numbered) == {k for k,r in register.items() if r['type']=='numbered'}
                 and set(numbered) <= marks.keys(), 'Check numbered results in the original papers.')
    manifest = json.loads((base.ROOT/'Sources/manifest.json').read_text())
    base.require(manifest.keys()==GROUPS.keys(), 'Review the original document list.')
    blobs = {}
    for key, about in manifest.items():
        data = (base.ROOT/'Sources'/about['filename']).read_bytes()
        base.require(sha256(data).hexdigest()==about['sha256'], f'Changed original {key}')
        blobs[key] = data
    reviews = {}
    for path in sorted({r['review'] for r in register.values()}):
        for i, decision in enumerate(base.table(base.ROOT/path),2):
            k = decision['id']
            if re.fullmatch(r'CH\d\d [A-Z]+\.[\w.]+', k):
                continue  # An additional chapter assignment for the same passage.
            base.require(k not in reviews, f'Multiple historical decisions for {k}')
            reviews[k] = (decision, f'{path}#L{i}')
    base.require(register.keys()==reviews.keys(), 'Primary reviews differ from the resolution table.')
    result, background = {}, {}
    for k,row in register.items():
        original = passage(blobs,row['locator'],row['sha256'])
        if row['parallel']:
            copy = passage(blobs,row['parallel'],row['parallel_sha256'])
            base.require(original==copy, f'Review text of the parallel passage for {k}')
        review, file = reviews[k]
        other = source[k]
        destinations = row['reviewed_destination'].split()
        if destinations==['NONE']:
            destinations=[]
        status = row['disposition']
        base.require(row['review']==other['review_file']==file.split('#')[0]
                     and row['title']==other['title'] and row['locator']==other['locator']
                     and row['finding']==other['note']==review['finding']
                     and row['reviewed_destination']==review['destination']
                     and destinations==other['reviewed_targets'].split()
                     and status==other['decision']==review['disposition'],
                     f'Read the current decision and concordance for {k}.')
        if status=='historical':
            background[k] = (row['title'], file)
            continue
        a = marks[k]
        base.require(status in MODES and a['decision']==status and digest(row)==a['review_digest'],
                     f'The source or its review changed. Reassess {k}.')
        role, breadth, contribution = a['role'], a['breadth'], a['contribution']
        base.require(role in scores.ROLE and role!='quotation'
                     and breadth in base.SCOPE and contribution in base.EFFECT,
                     f'Unrecognized primary assessment for {k}.')
        base.require(destinations and set(destinations)<=book.keys(), f'Invalid targets of {k}.')
        # Several reviewed targets can supply context, but they never add votes.
        context = max(int(int(book[d]['direct'])>0) + int(int(book[d]['outside'])>0)
                      for d in destinations)
        mode = MODES[status]
        use = scores.ROLE[role] + int(mode=='carried') + context
        power = min(scores.CAP[mode],base.SCOPE[breadth]+base.EFFECT[contribution])
        result[k] = dict(occurrence=k, kind=row['type'], use_rank=0, power_rank=0, front=0,
                         use_score=use, power_score=power, role=role, breadth=breadth,
                         contribution=contribution, review=status, ceiling=scores.CAP[mode],
                         destination_context=context, title=row['title'], source=other['source'],
                         locator=row['locator'], parallel=row['parallel'], evidence=row['finding'],
                         review_file=file, destination=' '.join(destinations),
                         destination_files=' '.join(book[d]['location'] for d in destinations))
    return result, background


def guide(records, background):
    kinds = Counter(r['kind'] for r in records.values())
    parts = [f"""# The original papers and discussion · A separate guide to the proofs

[Current book](Ranking.md) · [Five TeX manuscripts](SourceRanking.md) · [Scores and evidence](primary-ranks.tsv) · [Individual assessments](primary-ranks-judgments.tsv) · [All source decisions](../Ledger/source-resolution.tsv)

There are **{len(records)} ranked passages** in the original HTML material. These include all {kinds['numbered']} registered results in the five papers, {kinds['discussion']} mathematical passages in the conversation and {kinds['supplement']} supplementary passages. The original papers use several forms of heading, including theorems, lemmas, finite counts and a corollary. Some mathematical arguments recur. This table measures how useful a passage is to a reader and how much the reviewed conclusion can establish. Each register has its own comparison group.

## Three places to start

* **Where does a progression look uniform?** [GEN.P01](#gen) gives the exact cost of a last incomplete turn. In the same paper GEN.P10 explains how a test using every prime together can still detect a deficit.
* **What does a fresh prime change?** [ARC.S04.03](#arc) follows the spectral mass through the split. Compare ARC.S04.04 for the incomplete turn. Keeping the parent matters in both calculations.
* **How much can a change of observation hide?** [DIA.L07](#dia) compares differences of columns. Its two book destinations are propositions. A reader searching only the book’s ranked headings would miss both. [VX.T02](#vx) shows why the time of the last birth matters in a physical histogram.

## How to read the ranks

Lower rank numbers come first. A tied pair at rank one leaves the next rank at three. The scores use the [manuscript scales](SourceRanking.md#reading-the-numbers) and the [book’s breadth and conclusion categories](Ranking.md#mathematical-power-within-the-hypotheses). The book’s numerical ranks do not enter.

* **Use** gives three points to a foundation or transfer, two to a supporting tool or caution, one to a special case. A checked or translated passage adds one. A destination with direct users adds one more and another if a direct user belongs to a different chapter. For several destinations take the highest of these context scores, at most two points altogether.
* **Power** adds the breadth score to the score for the principal conclusion. Checked and translated passages use the full scale up to seven. A qualified passage receives at most four, for the valid part identified by the review. Read the linked decision before using a claim. A translation may require different coordinates, a domain convention or a change of observation.
* **Counting** follows the registered passages. The copy of the VX paper in PFM has no second entry. The score table preserves both byte ranges. Parallel passages agree after markup and spacing are removed. A new review must inspect any change to the original bytes. No result here adds a vote to another register.

Each passage link opens the original section. The detailed table identifies the precise byte range, the reviewer’s finding, the supporting locations and the successive layers of undominated score pairs. A source may be useful for the limitation it exposes.

| Source | Numbered | Discussion | Supplement | Ranked | Historical |
|---|---:|---:|---:|---:|---:|"""]
    for key in GROUPS:
        c = Counter(r['kind'] for k,r in records.items() if k.startswith(key+'.'))
        historical = sum(k.startswith(key+'.') for k in background)
        parts[0] += (f"\n| [{key}](#{key.lower()}) | {c['numbered']} | {c['discussion']} | "
                     f"{c['supplement']} | {sum(c.values())} | {historical} |")
    for key,title in GROUPS.items():
        block = [f'## {key}', '', title, '',
                 '| Passage | Subject | Use rank | Power rank | Review | Book destinations |',
                 '|---|---|---:|---:|---|---|']
        for k,r in records.items():
            if not k.startswith(key+'.'):
                continue
            targets = ', '.join(f'[{d}](../{path})' for d,path in
                                zip(r['destination'].split(),r['destination_files'].split(),strict=True))
            block.append(f"| [{k}](../{r['source']}) | {r['title']} | {r['use_rank']} | "
                         f"{r['power_rank']} | [{r['review']}](../{r['review_file']}) | {targets} |")
        parts.append('\n'.join(block))
    parts.append(f"""## Historical entries

The {len(background)} passages below document plans, provenance, earlier computations or previously counted material. Their review records explain why they carry no separate proof rank.

""" + '\n'.join(f'* [{k}](../{file}) · {title}' for k,(title,file) in background.items()))
    parts.append("""## Reproduction

Run after updating the book rankings and the primary source concordance.

~~~sh
python3 -B Tools/rank_finoga_primary.py
python3 -B Tools/rank_finoga_primary.py --check
~~~

Each assessment is attached to a digest of its source ranges, source hashes and review. The program checks the original files, parallel passages, destinations and review decisions. The editorial judgments and the proofs still require mathematical reading.""")
    return '\n\n'.join(parts)+'\n'


def run():
    opt = ArgumentParser(description=__doc__)
    opt.add_argument('--check', action='store_true', help='Verify both files without rewriting.')
    args = opt.parse_args()
    records, background = definitions()
    ranked = scores.ranks(records)
    text = guide(records, background)
    base.require(len(re.findall(r'^\| \[\w+\.[\w.]+\]\(', text, re.M))==len(records),
                 'Check primary guide coverage.')
    for path,body in [(OUT/'primary-ranks.tsv',base.dumps(ranked)), (OUT/'PrimaryRanking.md',text)]:
        if path.exists() and path.read_text()==body:
            continue
        base.require(not args.check, f'Stale {path.name}. Run Tools/rank_finoga_primary.py first.')
        path.write_text(body, encoding='utf-8')
    counts = dict(Counter(r['review'] for r in ranked))
    print(f'PASS | {len(records)} ranked original passages, {len(background)} historical, {counts}.')


if __name__ == '__main__':
    run()
