"""Independent editorial ranking of the five manuscripts' lemma and theorem occurrences.

Run after rank_finoga.py. All input registers are read-only, including the canonical ranking.
The same destination may occur many times without changing its own rank.
"""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from Tools import rank_finoga as base

OUT = ROOT / 'NextVersion'
ROLE = {'foundation': 3, 'transfer': 3, 'quotation': 3, 'tool': 2, 'caution': 2, 'case': 1}
BREADTH = {**base.SCOPE, 'none': 0}
CONTRIBUTION = {**base.EFFECT, 'none': 0}
GROUPS = {
    'carried': {'retain', 'merge', 'strengthen'},
    'revised': {'correct', 'restrict', 'split', 'replace-part'},
    'conditional': {'conditional'},
    'quoted': {'input'},
    'withheld': {'replace', 'reject', 'reframe', 'defer', 'diagnose'}
}
CAP = {'carried': 7, 'revised': 4, 'conditional': 3, 'quoted': 0, 'withheld': 0}
MANUSCRIPTS = {
    'CRT': 'Primorial Theory and CRT Haarness',
    'NPT': 'Nested Primorial Tensors',
    'NEG': 'Negentropy Tariffs',
    'MIX': 'Primorial Mixing and Discrepancy Tariffs',
    'ROB': 'Robin and the Superabundant Sequence',
}


def definitions():
    """Verify coverage, physical source intervals and the decisions underlying each assessment."""
    papers = base.keyed(OUT / 'sections.tsv', 'key')
    inventory = base.keyed(OUT / 'manuscripts.tsv', 'key')
    declarations = {k:r for k,r in inventory.items() if r['kind'] in {'lemma','theorem'}}
    judgments = base.keyed(OUT / 'source-ranks-judgments.tsv', 'occurrence', True)
    reviews = base.reviews()
    register = base.keyed(OUT / 'ranking.tsv', 'claim', True)
    concordance = base.keyed(OUT / 'ranking-sources.tsv', 'source_id', True)
    base.require(declarations.keys() == judgments.keys(),
                 f'Check source assessments {sorted(declarations.keys() ^ judgments.keys())}')
    base.require(set(k.partition('.')[0] for k in declarations) == MANUSCRIPTS.keys(),
                 'Source manuscript list changed.')
    lines = {name:(OUT / name).read_text().splitlines() for name in {r['file'] for r in papers.values()}}
    actual = Counter((name, i, m[1]) for name, body in lines.items() for i, line in enumerate(body, 1)
                     for m in re.finditer(r'\\begin\{(lemma|theorem)\}', line))
    found = Counter()
    result = {}
    for k,item in declarations.items():
        name = papers[item['section']]['file']
        a, b = int(item['first']), int(item['last'])
        kind, note, mark = item['kind'], reviews[k], judgments[k]
        part = lines[name][a-1:b]
        found[name,a,kind] += 1
        base.require(part and r'\begin{' + kind + '}' in part[0] and r'\end{' + kind + '}' in part[-1],
                     f'Check lines {a}–{b} for {k}')
        digest = sha256(('\n'.join(part) + '\n' + note['evidence']).encode()).hexdigest()
        base.require(digest == mark['review_digest'] and note['destination'] == mark['destination']
                     and note['decision'] == mark['decision'], f'Changed text or review for {k}. Read and reassess.')
        old = concordance[k]
        base.require(old['kind'] == kind and old['decision'] == note['decision'] and old['note'] == note['evidence']
                     and old['reviewed_targets'] == note['destination'] and old['source'] == base.loc(OUT / name,a),
                     f'Stale source concordance for {k}. Run Tools/rank_finoga.py first.')
        target = register[note['destination']]
        role, scope, outcome = mark['role'], mark['breadth'], mark['contribution']
        categories = [group for group, decisions in GROUPS.items() if note['decision'] in decisions]
        base.require(len(categories) == 1, f'Check review category for {k}')
        mode = categories[0]
        base.require(role in ROLE and scope in BREADTH and outcome in CONTRIBUTION, f'Unknown judgment for {k}')
        base.require((scope == 'none') == (outcome == 'none') == (CAP[mode] == 0)
                     and (role == 'quotation') == (mode == 'quoted')
                     and (mode != 'withheld' or role == 'caution'), f'Inconsistent status for {k}')
        # A destination provides at most two points of context. Its own rank is never consulted.
        reuse = 0 if mode in {'withheld', 'quoted'} else int(int(target['direct'])>0) + int(int(target['outside'])>0)
        use = ROLE[role] + int(mode in {'carried','quoted'}) + reuse
        power = min(CAP[mode], BREADTH[scope] + CONTRIBUTION[outcome])
        result[k] = dict(occurrence=k, kind=kind, use_rank=0, power_rank=0, front=0, use_score=use,
                         power_score=power, role=role, breadth=scope, contribution=outcome, review=note['decision'],
                         treatment=mode, ceiling=CAP[mode], destination_context=reuse, title=item['title_or_incipit'],
                         source=old['source'] + f'-L{b}', source_label=item['source_label'], evidence=note['evidence'],
                         review_file=note['link'], destination=note['destination'], destination_kind=target['kind'],
                         destination_file=target['location'], charts=target['charts'])
    base.require(actual == found, f'Unmapped source occurrence {actual-found}, {found-actual}')
    return result


def ranks(rows):
    by_use = base.ranked({k:r['use_score'] for k,r in rows.items()})
    by_power = base.ranked({k:r['power_score'] for k,r in rows.items()})
    fronts = base.pareto({k:(r['use_score'],r['power_score']) for k,r in rows.items()})
    for k,r in rows.items():
        r.update(use_rank=by_use[k],power_rank=by_power[k],front=fronts[k])
        # Evaluate competition ranks independently, including all zero-credit rows.
        for axis in ('use','power'):
            base.require(r[axis+'_rank'] == 1 + sum(x[axis+'_score'] > r[axis+'_score'] for x in rows.values()),
                         f'{axis} rank mismatch for {k}')
    return sorted(rows.values(),key=lambda x:(x['front'],x['use_rank'],x['power_rank'],x['occurrence']))


def clean_title(k, title):
    # The manuscript register sometimes uses the first formula in place of a title.
    titles = {
        'NEG.THEOREM004': 'Summary of discrepancy and negentropy blowouts',
        'NEG.THEOREM005': 'Summary of residue and negentropy lower bounds',
        'NEG.THEOREM017': 'Pairwise identity in the Chinese Central Theorem',
        'MIX.LEMMA008': 'Prime count on the square interval',
        'MIX.LEMMA009': 'Product baseline for the same interval',
        'MIX.THEOREM009': 'The one-taboo Legendre witness',
    }
    text = titles.get(k, title)
    text = re.split(r'; proofs? in ',text)[0]
    text = text.replace('; bounded coefficients', ' with bounded coefficients')
    text = text.replace(r'\Z', r'\mathbb Z').replace(r'\Ny', 'N_y').replace(r'\deff',r'd^{\mathrm{eff}}')
    text = text.replace(r'\Rightarrow', '⇒').replace(r"\’",'’').replace(r"\'n","ń")
    text = text.replace(r'\(', '$').replace(r'\)', '$').replace('--','–')
    return text.replace('|',r'\|')


def markdown(rows):
    occurrences = list(rows.values())
    dests = {r['destination'] for r in occurrences}
    other = sum(r['destination_kind'] not in {'lemma','theorem'} for r in occurrences)
    count = Counter(r['kind'] for r in occurrences)
    def source(k):
        return f"[{k}](../{rows[k]['source']})"

    def review(k):
        return f"[{k}](../{rows[k]['review_file']})"

    parts = [f"""# Source guide · One ranking across five manuscripts

The five submitted manuscripts contain **{count['lemma']} lemma and {count['theorem']} theorem occurrences**. Each has a use rank and a power rank among these {len(rows)} occurrences, including the {other} whose reviewed destinations are propositions or corollaries. The {len(dests)} distinct destinations do not receive additional votes in the [book rankings](Ranking.md).

[Detailed scores and review evidence](source-ranks.tsv) · [Individual assessments](source-ranks-judgments.tsv) · [Full source concordance](ranking-sources.tsv)

## Where to start

1. **Which exchanges preserve the count?** {source('CRT.THEOREM001')} gives each complete CRT address one representative. {source('CRT.THEOREM008')} counts the visits to a cell when the last turn ends early. For a progression with a nonunit step, {source('CRT.THEOREM106')} confines those visits to the accessible coset.
2. **Can the demon empty a fixed window?** {source('NPT.THEOREM081')} lets the labels move freely. A large enough complement can hold them all. {source('NPT.THEOREM082')} imposes the successor rule. Only the starting phase remains free, so a claim about a fixed phase still needs its own argument.
3. **Which prices survive review?** Compare the reviews of {review('NEG.THEOREM001')} and {review('MIX.THEOREM001')}. One counterexample defeats both universal estimates. The elementary boundary account in {source('MIX.LEMMA025')} survives. For the superabundant sequence, the review of {review('ROB.THEOREM001')} separates the valid limit from an incorrect second term.

## Reading the numbers

The unit is a labelled occurrence in an earlier manuscript. Two restatements can have identical ranks and lead to the same argument. Neither creates a second proof. Lower rank numbers come first. Two equal scores at rank 1 leave the next rank at 3. Ties are retained even for zero scores.

**Use** measures editorial usefulness. Give three points to a foundation, a transfer between observations or a named external input. Give two to a supporting tool or a caution that prevents a bad inference, one to a special case. Add one when the argument is carried or quoted. For a carried, revised or conditional contribution, add one if its reviewed destination has any direct users and one more if a user is in another chapter. This last term measures context only. A shared destination contributes at most two points to any occurrence, regardless of how often the manuscript repeats it. Raw TeX citations are unevenly available across manuscripts and play no role.

**Power** rates the usable conclusion supported by the review. The breadth score is 3 for a general method, 2 for a family, 1 for a restricted regime and 0 for a fixed finite case. Add 4 for a criterion or obstruction, 3 for an identity, estimate or quantitative transfer, 2 for a reduction and 1 for an ingredient. Apply the review ceiling below. A stronger destination never adds power to its precursor.

| Treatment | Review decisions | Ceiling | What receives credit |
|---|---|---:|---|"""]
    for mode, decisions in GROUPS.items():
        reason = {
            'carried':'The source contribution, without later improvements.',
            'revised':'Only the surviving part under the corrected hypotheses.',
            'conditional':'The implication with its extra premise still required.',
            'quoted':'No local proof credit. The external result may be essential.',
            'withheld':'No proof credit for the proposed inference. Its failure or uncertainty can guide editing.'
        }[mode]
        parts[0] += f"\n| {mode} | {', '.join(sorted(decisions))} | {CAP[mode]} | {reason} |"
    parts.append("""A zero power score is a decision about proof credit in these pages. It does not declare an external theorem false or a deferred claim impossible. The evidence column in the detailed scores gives the reviewed reading in each case. The **front** column there peels off the undominated use–power pairs one layer at a time, independently of the book comparison.

## What changes in review

* The complete CRT block and the arithmetic window are separate experiments. The first gives exact address counts. The second keeps the incomplete turn and the permitted step.
* The nested tensor supplies the old coordinates after a lift. A tower of coarse readings alone does not determine every omitted digit.
* The tariff manuscripts repeat a proposed universal mixing bound. The common counterexample is counted once in the book. Each earlier statement has a caution entry below. Its review link gives the relevant obstruction.
* The record inequalities require the review of the omitted prime layers. An earlier recursion or threshold earns no credit merely because a later calculation supplies a replacement.

## Counts by source

| Manuscript | Lemmas | Theorems | Carried | Revised | Conditional | Quoted | Withheld |
|---|---:|---:|---:|---:|---:|---:|---:|""")
    for name in MANUSCRIPTS:
        sub = [v for k,v in rows.items() if k.startswith(name+'.')]
        freq = Counter(v['treatment'] for v in sub)
        n = sum(v['kind']=='lemma' for v in sub)
        parts[-1] += f"\n| [{name}](#{name.lower()}) | {n} | {len(sub)-n} | " + ' | '.join(str(freq[m]) for m in GROUPS) + ' |'
    parts.append("""Each table follows the declaration order of its manuscript. Select the occurrence to read the original statement, the review decision for its qualification and the destination for the edited argument. Long formula incipits have short descriptive captions. The original labels and line ranges remain in the detailed scores.""")
    for name, title in MANUSCRIPTS.items():
        lines = [f'## {name}', '', title, '',
                 '| Occurrence | Subject | Use rank | Power rank | Use score | Power score | Review | Destination |',
                 '|---|---|---:|---:|---:|---:|---|---|']
        for k,r in rows.items():
            if k.startswith(name+'.'):
                lines.append(f"| {source(k)} | {clean_title(k, r['title'])} | {r['use_rank']} | "
                             f"{r['power_rank']} | {r['use_score']} | {r['power_score']} | [{r['review']}](../{r['review_file']}) | "
                             f"[{r['destination']}](../{r['destination_file']}) |")
        parts.append('\n'.join(lines))
    parts.append("""## Reproduction

Run after refreshing the [book rankings](Ranking.md). These commands read the book’s registers and write or verify this source guide and its score table only.

~~~sh
python3 -B Tools/rank_finoga_sources.py
python3 -B Tools/rank_finoga_sources.py --check
~~~

A source edit or a changed review requires a fresh assessment. The review digest is SHA-256 of the UTF-8 declaration lines from the opening through the closing environment, joined by line feeds, followed by one line feed and the review evidence. The checks verify locations, the classification of every occurrence, score ceilings and ties. They do not prove the underlying mathematics.""")
    return '\n\n'.join(parts) + '\n'


def run():
    opt = ArgumentParser(description=__doc__)
    opt.add_argument('--check',action='store_true',help='Verify files without rewriting.')
    args = opt.parse_args()
    records = definitions()
    sorted_rows = ranks(records)
    text = markdown(records)
    base.require(len(re.findall(r'^\| \[\w+\.(?:LEMMA|THEOREM)\d{3}\]',text,re.M)) == len(records),
                 'Check the Markdown occurrence count.')
    for path,body in [(OUT/'source-ranks.tsv',base.dumps(sorted_rows)),(OUT/'SourceRanking.md',text)]:
        if path.exists() and path.read_text()==body:
            continue
        base.require(not args.check,f'Stale {path.name}. Run Tools/rank_finoga_sources.py first.')
        path.write_text(body,encoding='utf-8')
    counts = Counter(r['treatment'] for r in sorted_rows)
    print(f'PASS | {len(sorted_rows)} source occurrences, {len(set(r["destination"] for r in sorted_rows))} '
          f'destinations, {dict(counts)}.')


if __name__ == '__main__':
    run()
