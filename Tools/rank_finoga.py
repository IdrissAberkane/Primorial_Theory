"""Reproduce the two editorial rankings without changing a proof or a dependency.

Run after the reader inventory and dependency audit.  Python 3.11+, no packages.
Assessments are explicit per claim.  An unreviewed lemma or theorem blocks publication.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import lru_cache
from graphlib import TopologicalSorter
from hashlib import sha256
from html import escape
from pathlib import Path
import csv
import json
import re
import sys
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from Edition.dependencies import PARTIAL  # same proved subformulas as the integrated book
from Edition.build import edition_stamp
OUT = ROOT / 'NextVersion'
REVIEW = ROOT / 'Edition' / 'Review'
LEDGER = ROOT / 'Ledger'
KINDS = {'THM': 'theorem', 'LEM': 'lemma', 'COR': 'corollary', 'PROP': 'proposition',
         'EX': 'example', 'OBS': 'observation', 'CONJ': 'conjecture'}
SCOPE = {'general': 3, 'family': 2, 'restricted': 1, 'finite': 0}
EFFECT = {'criterion': 4, 'obstruction': 4, 'identity': 3, 'estimate': 3, 'transfer': 3,
          'reduction': 2, 'ingredient': 1}
ID = re.compile(r'((?:CH\d\d|[A-Z]+)\.([A-Z]+)\d{3})\b')


def require(test, message):
    if not test:
        raise SystemExit(message)


def table(path, raw=False):
    with path.open(encoding='utf-8', newline='') as fp:
        rd = csv.DictReader(fp, delimiter='\t', quoting=csv.QUOTE_NONE if raw else csv.QUOTE_MINIMAL)
        for row in rd:
            require(None not in row and None not in row.values(), f'Bad row at {path}:{rd.line_num}')
            yield row


def keyed(path, key, raw=False):
    result = {}
    for row in table(path, raw):
        k = row[key]
        require(k not in result, f'Duplicate {k} in {path}')
        result[k] = row
    return result


def dumps(rows):
    fields = list(rows[0])
    def clean(s):
        return str(s).replace('\t', ' ').replace('\n', ' ').replace('\r', ' ')
    lines = ['\t'.join(fields)]
    for row in rows:
        require(list(row) == fields, 'Inconsistent export columns')
        lines.append('\t'.join(map(clean, row.values())))
    return '\n'.join(lines) + '\n'


def loc(path, line):
    return f'{path.relative_to(ROOT).as_posix()}#L{line}'


def reviews():
    reviewed = {}
    for path in sorted(REVIEW.glob('*.tsv')):
        with path.open(encoding='utf-8') as fp:
            rd = csv.DictReader(fp, delimiter='\t')
            if rd.fieldnames != ['key', 'decision', 'destination', 'evidence']:
                continue
            for row in rd:
                k = row['key']
                require(k not in reviewed and all(row.values()), f'Check review of {k} in {path}')
                reviewed[k] = dict(row, link=loc(path, rd.line_num))
    return reviewed


def source_map(checked, records, base):
    """Check all primary byte ranges and the TeX declaration locations independently."""
    entries = []
    manifest = json.loads((ROOT / 'Sources' / 'manifest.json').read_text())
    originals = {}
    for key, info in manifest.items():
        path = ROOT / 'Sources' / info['filename']
        blob = path.read_bytes()
        require(sha256(blob).hexdigest() == info['sha256'], f'Changed primary source {key}')
        originals[key] = (path, blob)
    raw = keyed(LEDGER / 'source-resolution.tsv', 'id')
    numbered = json.loads((LEDGER / 'source-results.json').read_text())
    require(set(numbered) == {k for k, v in raw.items() if v['type'] == 'numbered'},
            'The primary result register differs from the resolution table.')
    for key, row in raw.items():
        hit = re.fullmatch(r'(\w+)#([^ ]+) \[(\d+),(\d+)\)', row['locator'])
        require(hit and hit[1] == key.partition('.')[0], f'Unknown source location {key}')
        path, blob = originals[hit[1]]
        part = blob[int(hit[3]):int(hit[4])]
        require(sha256(part).hexdigest() == row['sha256'], f'Changed passage {key}')
        dest = row['reviewed_destination'].split()
        if dest == ['NONE']:
            require(row['disposition'] == 'historical', f'Unmapped primary input {key}')
            dest = []
        require(set(dest) <= base, f'Unknown primary destination for {key}')
        entries.append((key, row['type'], row['title'], str(path.relative_to(ROOT)) + '#' + hit[2],
                        row['locator'], row['disposition'], dest, row['finding'], row['review']))

    # Check every declaration including those rejected in the five manuscript reviews.
    sections = keyed(OUT / 'sections.tsv', 'key')
    ms = keyed(OUT / 'manuscripts.tsv', 'key')
    require(checked.keys() == base | ms.keys(), 'Review coverage differs from the source and chapter IDs.')
    files = {r['file'] for r in sections.values()}
    require(len(files) == 5, 'Check the number of submitted TeX sources.')
    lines = {name:(OUT / name).read_text().splitlines() for name in files}
    actual = Counter()
    for name, body in lines.items():
        for i, line in enumerate(body, 1):
            for m in re.finditer(r'\\begin\{(lemma|theorem)\}', line):
                actual[name, i, m[1]] += 1
    found = Counter()
    for key, row in ms.items():
        name = sections[row['section']]['file']
        a, b = int(row['first']), int(row['last'])
        kind = row['kind']
        require(r'\begin{' + kind + '}' in lines[name][a-1] and r'\end{' + kind + '}' in lines[name][b-1],
                f'Stale declaration {key} in {name}')
        if kind in ('lemma','theorem'):
            found[name,a,kind] += 1
        decision = checked[key]
        require(decision['destination'] in records, f'Unknown review destination for {key}')
        entries.append((key, kind, row['title_or_incipit'], loc(OUT / name, a), f'lines {a}-{b}',
                        decision['decision'], [decision['destination']], decision['evidence'], decision['link']))
    require(actual == found, f'Check TeX declarations {actual-found}, {found-actual}')
    return entries


def registrations():
    """Verify physical headings as well as register coverage and exact title matches."""
    core_rows = json.loads((LEDGER / 'claims.json').read_text())
    core = {r['id']:r for r in core_rows}
    original = keyed(LEDGER / 'edition-claims.tsv', 'id', True)
    supplements = keyed(OUT / 'new-results.tsv', 'claim')
    graph = keyed(OUT / 'supplement-dependencies.tsv', 'claim', True)
    evidence = keyed(REVIEW / 'dependencies.tsv', 'claim', True)
    checked = reviews()
    require(len(core) == len(core_rows) and core.keys() == original.keys(), 'Core register mismatch')
    require(not core.keys() & supplements.keys() and supplements.keys() == graph.keys() == evidence.keys(),
            'Companion registers disagree. Run the inventory and dependency checks.')
    roots = [ROOT / 'Chapters', ROOT / 'Edition' / 'Chapters', ROOT / 'Edition' / 'Inserts']
    headings = {}
    head = re.compile(r'^#{2,4} ' + ID.pattern + r' · ')
    for folder in roots:
        for path in sorted(folder.glob('*.md')):
            for line, text in enumerate(path.read_text().splitlines(), 1):
                m = head.match(text)
                if m:
                    require(m[1] not in headings, f'Two headings for {m[1]}')
                    headings[m[1]] = loc(path, line)
    require(set(headings) == core.keys() | supplements.keys(),
            f'Unregistered or missing headings {sorted(set(headings) ^ (core.keys() | supplements.keys()))}')

    records, uses = {}, {}
    for k in sorted(headings):
        kind = KINDS[ID.fullmatch(k)[2]]
        if k in core:
            c, book, review = core[k], original[k], checked[k]
            home = k.partition('.')[0]
            title, status = c['title'], c['status']
            where = loc(ROOT / book['chapter'], book['line'])
            deps = set(c['uses'])
            require(deps == set(book['uses'].split()) and status == book['status'], f'Stale ledger entry {k}')
            note, evidence_at = review['evidence'], review['link']
            decision, dest = review['decision'], review['destination']
        else:
            c = supplements[k]
            title, status = c['title'], 'companion'
            home = c['chapter']
            if '/' in home:
                where = loc(ROOT / 'Edition' / (home + '.md'), c['line'])
                home = home.split('/')[1].split('.')[0]  # treat inserts as part of the parent
            else:
                where = loc(ROOT / 'Edition' / 'Chapters' / (home + '.md'), c['line'])
            require(graph[k]['uses'] == evidence[k]['uses'], f'Stale inputs for {k}')
            deps = set(graph[k]['uses'].split()) - {'-'}
            note, evidence_at = evidence[k]['reason'], 'Edition/Review/dependencies.tsv'
            decision, dest = 'companion', k
        require(headings[k] == where and note and deps <= headings.keys() and dest in headings,
                f'Check location or references of {k}')
        records[k] = dict(claim=k, kind=kind, title=title, home=home, location=where,
                          register=status, review=decision, review_target=dest, evidence=note,
                          evidence_location=evidence_at)
        uses[k] = deps
    return records, uses, source_map(checked, records, set(core))


def ranked(values):
    """Competition ranks. A tie for first leaves the next rank equal to three."""
    counts = Counter(values.values())
    pos, ranks = 1, {}
    for score in sorted(counts, reverse=True):
        ranks[score] = pos
        pos += counts[score]
    return {k:ranks[v] for k,v in values.items()}


def pareto(values):
    # Iterate distinct (use, power) pairs. A componentwise dominator always precedes a dominated pair.
    strata = {}
    for u, p in sorted(set(values.values()), reverse=True):
        strata[u,p] = 1 + max((z for (x,y),z in strata.items() if x >= u and y >= p), default=0)
    return {k:strata[pair] for k, pair in values.items()}


def score(records, uses):
    marks = keyed(OUT / 'ranking-judgments.tsv', 'claim', True)
    names = {k for k,v in records.items() if v['kind'] in {'lemma','theorem'}}
    if names != marks.keys():
        for k in sorted(names - marks.keys()):
            print(f"{k}\t<scope>\t<conclusion>\t{records[k]['title']}")
        raise SystemExit('Review unscored IDs above. Retired IDs ' + str(sorted(marks.keys()-names)))
    atlas = keyed(OUT / 'chart-index.tsv', 'key')
    charts, questions = defaultdict(list), defaultdict(list)
    for key, row in atlas.items():
        for k in row['references'].split():
            if k in records:
                charts[k].append(key)
    for key, row in keyed(OUT / 'formal-questions.tsv', 'key').items():
        for k in row['arguments'].split():
            require(k in records, f'Unknown formal argument {k}')
            questions[k].append(key)
    require(charts.keys() == records.keys(), 'A registered result has no direct chart.')
    # Never award a proof use to an open assertion. Some links to a conjecture only
    # cite a proved subformula. Preserve those references but omit all open nodes.
    order = list(TopologicalSorter(uses).static_order())
    opened = {k for k,v in records.items() if v['register'] == 'open'}
    require({(k,d) for k,deps in uses.items() for d in deps & opened} == set(PARTIAL),
            'Review any edge using a named open assertion.')
    direct, indirect = defaultdict(set), defaultdict(set)
    for k in reversed(order):
        if k in opened:
            continue
        for parent in uses[k] - opened:
            direct[parent].add(k)
            indirect[parent].add(k)
            indirect[parent].update(indirect[k])
    for k, row in records.items():
        visited = direct[k]
        other = {records[x]['home'] for x in visited} - {row['home']}
        areas = {atlas[x]['group'] for x in charts[k]}
        labels = {atlas[x]['status'] for x in charts[k]}
        breadth = len(indirect[k] - visited)
        utility = (len(visited).bit_length() + breadth.bit_length()//2 + min(3,len(other)) +
                   min(2,len(areas)) + 2 * bool(questions[k]))
        if k in marks:
            a = marks[k]
            require(a['scope'] in SCOPE and a['conclusion'] in EFFECT and a['title'] == row['title'],
                    f'Review the assessment for {k}. Current title {row["title"]}')
            power = SCOPE[a['scope']] + EFFECT[a['conclusion']]
        else:
            power = ''
            a = {'scope':'', 'conclusion':''}
        row.update(utility=utility if k in marks else '', power=power, scope=a['scope'],
                   conclusion=a['conclusion'], direct=len(visited), further=breadth, outside=len(other),
                   subjects=' '.join(sorted(areas)), formal=' '.join(sorted(questions[k])),
                   chart_labels=' / '.join(sorted(labels)), charts=' '.join(charts[k]),
                   inputs=' '.join(sorted(uses[k])), users=' '.join(sorted(visited)))
    u = ranked({k:records[k]['utility'] for k in names})
    p = ranked({k:records[k]['power'] for k in names})
    levels = pareto({k:(records[k]['utility'], records[k]['power']) for k in names})
    for k,r in records.items():
        r.update(use_rank=u.get(k,''), power_rank=p.get(k,''), front=levels.get(k,''))
    return sorted(names, key=lambda k:(levels[k],u[k],p[k],k))


def crosswalk(items, records):
    result = []
    for key, kind, title, source, address, verdict, targets, note, record in items:
        ranks = [f"{k} U{records[k]['use_rank']} P{records[k]['power_rank']}" for k in targets if records[k]['front']]
        result.append(dict(source_id=key, kind=kind, title=title, source=source, locator=address, decision=verdict,
                           reviewed_targets=' '.join(targets), destination_ranks_only=' / '.join(ranks),
                           note=note, review_file=record))
    return result


def render_table(records, names):
    lines = ['| Result | Title | Use | Power | Front | Scope | Conclusion |',
             '|---|---|---:|---:|---:|---|---|']
    for k in names:
        r = records[k]
        title = r['title'].replace('|', r'\|')
        lines.append(f"| [{k}](../{r['location']}) | {title} | {r['use_rank']} | {r['power_rank']} | "
                     f"{r['front']} | {r['scope']} | {r['conclusion']} |")
    return '\n'.join(lines)


# The reading order here is a recommendation, deliberately outside the two scores.
ROUTES = [
 ('Which symmetries actually force Haar?', [
  ('CH01.LEM001', 'Fix the CRT coordinates and the available lifts before changing resolution.'),
  ('FINOGA.LEM001', 'Classify the unit orbits. A multiplier preserving the twin predicate has extra restrictions.'),
  ('CH13.THM001', 'Identify the mass conserved by moves on a component. Direction can block delivery.'),
  ('FINOGA.THM001', 'On an odd prime clock two distinct mirrors generate a full translation. Their defects bound event bias.'),
  ('PIVOT.LEM001', 'Split cell pairs at the uniform weight. The within-part differences measure how much the mean defect exceeds total variation.'),
  ('PIVOT.THM001', 'Locate the perfect pivot on the accessible clock, even after an incomplete turn.'),
  ('LOGICFLOW.THM009', 'Check when recurring permutations determine the weights. Only the proved formula (133a) from the conjecture heading is used.')]),
 ('Which window have we observed?', [
  ('FINOGA.THM003', 'Read all pass probabilities through a chosen order. The first broken exchange has an exact cost even with adaptive questions.'),
  ('FINOGA.THM004', 'The two boundary words classify every nearby shift that preserves the observed counts.'),
  ('CH06.LEM001', 'Identify the independent choices before taking a product of local cancellations.'),
  ('CH08.THM011', 'Separate the pooled ternary residue from its conditional law at a fixed bit length.'),
  ('LAUNCH.THM001', 'A swap with a fresh uniform answer is almost perfectly distinguishable once the height travels with the record.')]),
 ('What can an exchangeable observation predict?', [
  ('CH23.LEM009', 'Specify a hidden row and independently relabel the draws. Passing to infinitely many exchangeable bits needs consistency at every length.'),
  ('FTR.LEM001', 'Separate the probabilities of actual words from the signed weights used to represent them.'),
  ('FTR.THM001', 'Reading an entire shuffled row has an exact minimum cost depending on both its length and its count.'),
  ('FTR.THM002', 'Distinguish the square-root scale for a signed representation from the longer range for word frequencies.'),
  ('FTR.THM003', 'Pooling may cancel signs. Uniformly central count support still leaves an exponential cost.'),
  ('WIDE.LEM001', 'Build one polynomial ticket for every occupied count. Its price survives cancellation between neighbouring counts.'),
  ('WIDE.THM002', 'An exponential cost survives every weighting of the complete Legendre interval on the fixed set of prime clocks.'),
  ('PREC.THM001', 'Exact multiplicities prevent cancellation on the uniform volume and recover the full exponent.'),
  ('FTR.THM004', 'Adding a bit at one fixed integer preserves the old named answers. The anonymous law changes.'),
  ('CH05.THM002', 'Use the actual angular discrepancy estimate for the specified moving prime list.'),
  ('CH23.THM010', 'Pass from a bound on a row of angles to predictions for repeated readings under the stated partition limits.')]),
 ('What can be recovered from a count?', [
  ('ANSWER.THM001', 'Keep the binary answer and exchange the actual digit with a fresh one. Test the decrease of disagreement.'),
  ('ANSWER.THM002', 'Follow the marked path. The other children must share an integer number of votes.'),
  ('ANSWER.THM003', 'After orienting the line counts by the given total, look for a rectangle whose diagonals can be exchanged.'),
  ('PROBE.LEM001', 'Pooling the two directions of a boundary crossing can hide every exchange defect. Retaining a label separates the signs.'),
  ('PROBE.THM001', 'Choose the label and the far endpoint so the exchange defect is the physical twin fraction. This recovers the conserved numerator in every filtered history.'),
  ('PROBE.LEM002', 'Recover a mask from a labelled count at every launch when one prime supplies a zero on each orbit.'),
  ('NOISE.LEM001', 'Write the variance at a given length as a positive sum indexed by divisors.'),
  ('PROBE.THM002', 'Prescribe a square-scale length before choosing masks. A small budget and polynomial period still permit large count errors of both signs.'),
  ('PROBE.LEM003', 'Balance all cyclic lengths simultaneously by rounding a linear prefix count.'),
  ('PROBE.THM003', 'Identify the only products on several active clocks whose greatest error is exactly one site.')]),
 ('How much can simultaneous voids share?', [
  ('SCAN.LEM001', 'Extend a pair of exchangeable bits to any prescribed length. The next arithmetic probe can still break the symmetry.'),
  ('SCAN.THM001', 'Bound the surviving mass from the rises of a folded weight and the longest spacing on the wheel.'),
  ('SCAN.LEM002', 'Charge a loss to a portion of the list using a conditional estimate valid after every earlier history.'),
  ('SCAN.THM002', 'Combine these estimates on one address. The best bound from the interval constraints subtracts each repeated prime capacity.'),
  ('SCAN.THM003', 'A void and a count of one thousandth require different margins. Sieve each new class on its own progression.')]),
 ('What can the next prime distinguish?', [
  ('CELL.LEM001', 'Fit all earlier tests inside one progression, including the endpoint of the allowed prime range.'),
  ('CELL.THM001', 'Read residues of one survivor. Bound the error on every branch and the cost of exchanging leaves.'),
  ('CHOICE.THM001', 'Move to a uniform address. At free answers maximize, at charged answers average. A tilt gives the exact partial price.'),
  ('CHOICE.LEM001', 'Spend part of the permitted margin on a longer prefix.'),
  ('CHOICE.THM002', 'Permit late changes even after the whole address has been disclosed. The uniform tail price survives.'),
  ('CHOICE.THM003', 'Couple each reply to a fresh uniform answer. A forced void requires many broken exchanges along the observed path.')]),
 ('Which labels can still be exchanged after a prime strike?', [
  ('SIGN.THM001', 'Reflect the two coefficient rows. At a broken endpoint compute the exact price of exchanging the fully labelled records.'),
  ('SIGN.THM002', 'Condition on the endpoint passing. The divisor controlling the variance changes its inclusion probabilities.'),
  ('SIGN.THM005', 'Hide any set of sufficiently late prime labels. The peak of a Poisson law gives the visible share and its complement gives even the first lost mass.'),
  ('THIN.LEM001', 'Recover the full group on surviving labels by inverting the inclusion probabilities.'),
  ('THIN.THM001', 'Replace the clocks in reverse order. A variance difference plus a calculable correction controls the law of the entire subset.'),
  ('THIN.THM002', 'Use the pair bound on the actual survivors of any prescribed prefix for the shifted exponential rows.'),
  ('THIN.THM003', 'A growing prefix is necessary and sufficient on an active row. A bounded prefix can hide its defect from any one swap.'),
  ('LABEL.LEM001', 'Recover a signed change of mass from each pair of strike probabilities. The cost of the remainder starts with triples.'),
  ('LABEL.THM001', 'A fixed subset event has a uniform estimate. Retaining the centred expression keeps enough precision for one name.'),
  ('LABEL.THM002', 'For a prescribed permutation add the changes of the pair entries and their row sums.'),
  ('LABEL.THM003', 'Choose the labels to move. A random cycle reaches the leading bound on any fixed positive share.')]),
 ('What can a boundary tell us?', [
  ('TARIFF.LEM001', 'Reduce a progression to its accessible clock before pricing a void.'),
  ('CH14.THM001', 'Turn a weighted interior count into an oriented boundary sum and track the signs.'),
  ('FOLD.THM001', 'Choose the two mirrors before inspecting the histogram. For twins the same two pivots work at every odd prime.'),
  ('FOLD.THM002', 'Assign two labels before choosing the cheaper mirror allowance. Common rounding makes the best split integral.'),
  ('GAIN.THM001', 'Price a fresh-digit exchange by the entropy increment, with the entire old label retained.'),
  ('CH23.THM031', 'On one observation tree, measure exactly what additional discrepancy a split exposes.'),
  ('CH23.THM032', 'Convert failures of permutation invariance into predictive error with sharp constants at each uniform split.'),
  ('CH23.THM033', 'Transport the bound to a physical lattice or diagonal. The reference lives on the reachable coset.'),
  ('CH23.THM045', 'Charge what two observations share before adding their information costs.'),
  ('TARIFF.THM003', 'Test a proposed uniform estimate against an explicit empty half-period with few taboos.')]),
 ('Can every twin be lost at the physical origin?', [
  ('FINOGA.THM002', 'Use the actual surviving mass at each strike. Sum each loss with its remaining reference factors.'),
  ('PIVOT.THM002', 'Group the old survivors into arcs. Count how much cancellation the low labels can force at the next prime.'),
  ('CH25.LEM002', 'Bound the number of early survivors that any one later prime can delete.'),
  ('EXCH.THM002', 'Find one common population with simultaneous biases, keeping the allowed prime list visible.'),
  ('ALIGN.THM002', 'Follow the extra primes required on opposite sides under a void.'),
  ('REUSE.THM005', 'On a filter retaining every twin, count single hits and pair intersections after the same deletions.'),
  ('ZERO.THM001', 'Every history preserves one sum. Its vanishing is the twin-free condition itself.'),
  ('ZERO.THM004', 'Measure information in an actual large family of factors. Exchanging these factors differs from querying prime names.'),
  ('FACT.THM001', 'Extend a shuffle of three factors. A balanced list attains both positive distances.'),
  ('FACT.THM002', 'Permit negative coefficients. The exact cost at each length survives mixing with constant words.'),
  ('FACT.THM003', 'Draw an incidence. The marked cost recovers the conserved sum when the full population size is known.'),
  ('READ.LEM002', 'Treat the two nested lists in their own departure orders. This variance concerns random readings of the physical lists.'),
  ('READ.THM001', 'Quantify how rare a costly address is even though the arithmetic address must be costly at a crossing.'),
  ('PART.THM001', 'With a large surviving population, a price near the bound specifies the distribution of prime names.'),
  ('PART.THM002', 'Keep only the scales of two readings. A switch of their partners becomes detectable under the two stated lower bounds.'),
  ('HEIGHT.THM001', 'Measure how cheaply one polynomial can describe the chosen residues. The same list must satisfy both square budgets.'),
  ('ZERO.THM005', 'A chain of witnesses certifies a finite parameter range. Its last endpoint leaves the unbounded question open.')]),
 ('Which part survives in a different problem?', [
  ('ROLE.THM001', 'Swap the retained and ambient draws. Seeing the pair of residues gives three sharp rates of recovery.'),
  ('COORD.THM001', 'Compare a common integer shift with one redraw through the entire Goldbach block. Follow the total as its bias changes sign.'),
  ('CH03.THM002', 'Move to the ACV tree. First hits require a unique legal address and a specified root.'),
  ('CH07.THM010', 'On the prescribed ray read the aperiodic stopping sequence through its compatible clocks.'),
  ('INDEX.LEM001', 'Add one prime. Identical columns preserve the full law of success. Identical column masses suffice once the other digits are erased.'),
  ('MATCH.LEM002', 'Mark changes of assignment around a cycle. Two orientations explain one observation.'),
  ('MATCH.THM001', 'Retain the repeat and cycle correction to get a relative matching probability even on unfiltered Fibonacci rows.'),
  ('COMPAT.THM001', 'Use the two possible Frobenius permutations to bound the primes asking for exactly the same digit.'),
  ('ORIENT.THM001', 'Separate choices between private witnesses from simultaneous cycle reversals on a successful address.'),
  ('ORIENT.THM002', 'Check uniqueness and mean multiplicity separately. Both need relative estimates.'),
  ('ORIENT.THM003', 'Refresh each digit. The sum of exchange defects measures which primes cannot be released by any change of witnesses.'),
  ('CH25.THM024', 'Carry one address through growing heights in the Mersenne and Fibonacci tests. Keep the physical origin separate.'),
  ('MF.LEM002', 'At one receiver fix the other exponents. Count exact valuations, including the overflow bin.'),
  ('MF.THM006', 'Keep the same short digits and test for a compatible lift. Each short tuple can pay only once.'),
  ('MF.LEM009', 'Keep the outcomes of every nested test together. Two thresholds at 117 detect much more under exchange when kept as a pair.'),
  ('MF.THM020', 'Hide the prime names. The draws are exchangeable in time while unequal sampling weights can still reveal the prime swap.'),
  ('MF.THM021', 'Add a prime to the divisor. A collision of residues can attenuate the exchange of two earlier labels.'),
  ('MF.THM014', 'Test whether fixed CRT projections can conceal increasing discrepancy in a growing forest.'),
  ('MF.THM022', 'Count exceptions to the common length. Every large cyclotomic factor must find a receiver.'),
  ('MF.THM024', 'For mixed lengths retain the row frequencies. The entropy cost comes from optimizing a common exponent.'),
  ('MF.THM018', 'Return to one board. Optimizing the sampling weights cannot remove the atom where every test passes.')]),
 ('Can a shuffle preserve a strict inequality?', [
  ('ROB.THM002', 'Pay for truncation and log size on the same record. The prime product determines which side wins.'),
  ('EXCHG.THM004', 'Ask one hidden prime repeatedly. The directing law separates changed heights from the arrival of the new prime.'),
  ('BLOCK.LEM001', 'Remove the first primorial and shift the entire gain table before searching for records.'),
  ('OPT.THM002', 'Measure how much gain a rival of adjacent width can buy. At every other width concavity strengthens that comparison.'),
  ('OPT.THM003', 'At support optima, sum the change on old columns. The word length sets the scale of the observable loss.'),
  ('HARM.THM007', 'At one integer exchange two reports. A single flag retains the whole defect of the chosen set of primes.'),
  ('HARM.LEM002', 'With two zeros excluded, measure the exact cost of a signed mixture from the probability of two ones.'),
  ('HARM.THM008', 'Shuffling the reports keeps the strict comparison. The signed price difference loses one logarithm on records.'),
  ('HARM.THM009', 'Four positions suffice at every integer above 5040. At three, the example at 8192 already compares two equal prices.'),
  ('BAND.THM004', 'Allow random shifts of the starting point. Control their second moment to keep both limiting edges of the mean.'),
  ('CH26.THM019', 'The proof of RH selects the positive branch. The scaled Robin margin has lower limit approximately 0.7822357068.'),
  ('CH27.THM010', 'A common finite table can yield opposite answers under different orders of limits.')]),
]


def guide(records, names, sources):
    count = Counter(records[k]['kind'] for k in names)
    ms = [r for r in sources if r['source_id'].partition('.')[0] in {'CRT','NPT','NEG','MIX','ROB'}]
    nms = sum(r['kind'] in {'lemma','theorem'} for r in ms)
    top = [k for k in names if records[k]['front'] <= 3]
    powers = Counter(records[k]['power'] for k in names)
    nfront = max(records[k]['front'] for k in names)
    highest = max(records[k]['utility'] for k in names)
    output = [f"""# A guide to the proofs · FINOGA

**Which results should a reader meet first, and which deserve the most care during a revision?** A widely used lemma can support much of the book. A theorem at the end of a proof may have no later users and still decide the question on a whole family of windows. This editorial guide keeps the two judgments separate.

[All {len(names):,} ranked results](RankingIndex.md) · [Data and proof links](ranking.tsv) · [Individual judgments](ranking-judgments.tsv) · [Source comparisons](ranking-sources.tsv) · [Rebuild instructions](#reproduction)

[Manual review of the leading proofs](RankingReview.md) · [Five manuscript rankings](SourceRanking.md)

## The reader’s route

**An example to read before sorting.** On [six centres](../{records['FTR.PROP002']['location']}), the separate mirror and signed bounds cost $5/3$ and $13/9$. Taking the tighter bound on each common charge gives $5/6$ and proves survival. This calculation is a proposition, so filtering for the highest ranked theorems alone would miss it.

Start with the three FINOGA questions. Which observations can we exchange under the stated law? Which quantities must those exchanges conserve? Which permutations are actually available on the arithmetic volume? The selections below follow these questions. Their order has no effect on a score.

**Use** and **power** in the tables are ranks among all {count['lemma']} lemmas and {count['theorem']} theorems. First place is 1. Equal scores share a rank, so two entries tied for first leave the next rank at 3. Follow a result ID to the statement and check its hypotheses. The problem behind a proved bound may remain open."""]

    for title, route in ROUTES:
        output.append(f'### {title}\n\n| Result | Use | Power | What the next argument can take from it |\n|---|---:|---:|---|')
        for k, why in route:
            r = records[k]
            output[-1] += f"\n| [{k}](../{r['location']}) | {r['use_rank']} | {r['power_rank']} | {why} |"
    output.extend([f"""## Editorial priorities

These are the first three Pareto layers out of {nfront}. Within a layer the table puts recorded use first. For example, the CRT address lemma CH01.LEM001 supplies a common language for {records['CH01.LEM001']['direct']} direct users and settles the inverse construction at every finite resolution. A result can have much higher power than its use rank suggests. New chapters have had few opportunities to accumulate downstream references.

{render_table(records, top)}

## How to read the ranks

### Use in the current manuscript

Read the graph from each result to the arguments that use it. Collapse multiple paths to the same downstream result. Keep original chapters, companion chapters and inserts in one graph. Assign an insert to the numbered chapter containing it. A named companion chapter has its own home. Ignore edges touching an open assertion for this calculation, including links that rely only on a proved intermediate equation under an open heading. The input column preserves the complete list.

| Contribution | Rule | Reason |
|---|---|---|
| Direct users | Binary digit count of the number of distinct direct users | Reward a proof that supplies inputs repeatedly. |
| Further users | Half the binary digit count, rounded down, of the additional reachable records | Indirect uses deserve less weight. A direct user stays direct even if there is another path. |
| Other homes | One point per different outside home among direct users, up to three | Measure cross-chapter reuse. |
| Subjects | One point per distinct subject among the result’s own atlas entries, up to two | Several charts on one subject count once. |
| Registered questions | Two points for being an explicit argument in at least one [formal question](formal-questions.tsv) | Give an endpoint credit even if no later proof cites it. |

Add the contributions. Zero has digit count zero. For example, four direct users, seven further users, one outside home, one subject and one registered question give $3+1+1+1+2=8$. In this inventory the highest use score is {highest}. A score can change when proofs move or references are added. It measures the documented structure of this book.

### Mathematical power within the hypotheses

Each [individual assessment](ranking-judgments.tsv) records an editorial choice of breadth and principal conclusion. The [full table](ranking.tsv) supplies the evidence passage, review location, chart labels and source location for checking the choice. Add the two point values. Scores measure what the stated conclusion can do under its assumptions. They do not measure originality, proof difficulty, numerical size or confidence in an open claim.

| Breadth | Points | Intended scope |
|---|---:|---|
| general | 3 | The method transfers across different volumes, laws or actions. |
| family | 2 | The principal payoff controls a specific arithmetic family across parameters. |
| restricted | 1 | The payoff is tied to a special regime or configuration within a family. |
| finite | 0 | A fixed example, search or explicit finite range. Its size alone cannot raise the breadth score. |

| Principal conclusion | Points | Editorial reading |
|---|---:|---|
| criterion | 4 | An exact test, classification, extremum or sharp scale. |
| obstruction | 4 | A decisive counterexample or exclusion of a proposed inference. |
| identity | 3 | A representation, conservation law or exact computation. |
| estimate | 3 | A quantitative bound, asymptotic or verified guarantee. |
| transfer | 3 | An explicit passage from one measurement to another. |
| reduction | 2 | A further input or unresolved alternative determines the payoff. |
| ingredient | 1 | A local construction or enabling step. |

A single label records the main use. A result may have more than one. For example, the complete-row extremum in FTR.THM001 applies to binary rows independently of the arithmetic producing them. The finite witness chain in ZERO.THM005 proves a very strong numerical statement on a fixed range. The second rating leaves its certified endpoint intact.

| Power score | Number of results |
|---:|---:|
""" + '\n'.join(f'| {score} | {powers[score]} |' for score in sorted(powers, reverse=True)),
f"""### Reading the two scores together

A result belongs to the first Pareto layer if none has at least as many points on both scales and strictly more on one. Remove that layer and repeat. The two axes have no imposed exchange rate. Within one layer a choice between proofs depends on the question being asked. The score columns and ranks make that choice reversible.

## Coverage and proof status

The [full table](ranking.tsv) contains {len(records):,} unique registered headings. The {len(records)-len(names):,} propositions, corollaries, examples, observations and conjectures are included with blank ranks. They retain their links and their roles in the graph. The original ledger supplies the register status of numbered results. **Companion** identifies a source register. Chart statuses describe questions, often several for one result. A refuted chart can record a proved counterexample. An open chart may accompany a necessary condition.

The [source map](ranking-sources.tsv) checks {len(sources)-len(ms)} primary passages and {len(ms)} declarations from five submitted manuscripts, including {nms} explicit lemma and theorem occurrences there. It shows the review decision, destination and evidence for each. U and P in this file belong only to ranked destinations. A rejected or restricted source statement does not inherit the destination’s status or scores. Historical material can have no mathematical destination. Repetitions and replacements receive no extra votes in the rankings.

## Reproduction

Run the following from the repository root after the inventory and proof inputs are current.

~~~sh
python3 -B Tools/rank_finoga.py
python3 -B Tools/rank_finoga.py --check
~~~

For an offline search page beside an existing integrated reader, add the option below. The target book must already contain all the result and chart anchors. The page links to that file by name.

~~~sh
python3 -B Tools/rank_finoga.py --reader ../Build/Primorial_Theory.html
~~~

When adding or renaming a lemma or theorem, review its statement and record its ID, breadth, principal conclusion and exact title in [the judgments](ranking-judgments.tsv). Run the script again. It checks every heading, destination and assessment, the dependency order, all primary source hashes and the TeX declaration locations. The checks concern coverage and arithmetic of the rankings. The mathematical arguments still need individual review."""])
    return '\n\n'.join(output) + '\n'


def index(records, names):
    groups = defaultdict(list)
    for k in names:
        groups[records[k]['front']].append(k)
    output = ['# Lemmas and theorems by use and power',
              '[How the ranks work](Ranking.md) · [Sortable data](ranking.tsv) · [Proof and source decisions](ranking-sources.tsv)',
              f'All {len(names):,} results share two scales. Smaller ranks come first. The first layer contains the results that no other entry improves on one axis while matching or bettering the other. Remove these and repeat. Ties on both axes are printed in identifier order. Each link points to the statement.',
              ' · '.join(f'[{i}](#layer-{i})' for i in groups)]
    for i, ks in groups.items():
        output.extend([f'## Layer {i}',render_table(records, ks)])
    return '\n\n'.join(output) + '\n'


def offline(path, records, names):
    path = path.resolve()
    target = path.with_name('Ranking.html')
    require(path != target and path.suffix.lower() == '.html', 'Choose the existing integrated book as --reader.')
    html = path.read_text()
    anchors = set(re.findall(r'\bid="([^"]+)"', html))
    needed = set(records) | {'finoga'}
    proved = {key + '/' + dep:[dep[:4]+'-eq-'+eq,dep+' · proved ('+eq+')']
              for (key,dep),eq in PARTIAL.items()}
    needed.update(pair[0] for pair in proved.values())
    bykey = keyed(OUT / 'chart-index.tsv', 'key')
    packed, labels = [], {}
    for k in names:
        row = records[k]
        blob = {key:row[key] for key in ('title','home','kind','subjects','formal','inputs','users',
                                         'front','scope','evidence','utility','power','direct','further','outside')}
        blob.update(id=k, u=row['use_rank'], p=row['power_rank'], labels=row['chart_labels'],
                    effect=row['conclusion'], charts=row['charts'].split())
        for key in blob['charts']:
            labels[key] = [bykey[key]['question'], bykey[key]['status']]
            needed.add('chart-' + key)
        packed.append(blob)
    require(needed <= anchors, f'Rebuild the book. Missing anchors {sorted(needed-anchors)[:10]}')
    data = dict(rows=packed, charts=labels, proved=proved, book=quote(path.name), maxUse=max(r['utility'] for r in packed),
                routes=[[title,[k for k,_ in choices]] for title,choices in ROUTES])
    safe = json.dumps(data, ensure_ascii=False, separators=(',',':')).replace('<',r'\u003c')
    template = (OUT / 'Ranking.html.in').read_text()
    label,metadata = edition_stamp(html)
    template = template.replace('</title>',f' · {label}</title>\n{metadata}',1)
    template = template.replace('Primorial Theory · FINOGA</span>',f'Primorial Theory · FINOGA · {label}</span>',1)
    page = template.replace('@@COUNT@@',str(len(names))).replace('@@BOOK@@',escape(data['book']))
    return target, page.replace('@@DATA@@',safe)


def export(rows):
    lead = 'claim kind use_rank power_rank front utility power title scope conclusion'.split()
    tail = [k for k in rows[0] if k not in lead and k != "location"] + ["location"]
    return dumps([{k:r[k] for k in lead + tail} for r in rows])


def run():
    opt = ArgumentParser(description=__doc__)
    opt.add_argument('--check', action='store_true', help='Verify generated files without writing.')
    opt.add_argument('--reader', type=Path, help='Write Ranking.html next to this integrated offline reader.')
    args = opt.parse_args()
    require(ranked({'a':6,'b':6,'c':5}) == {'a':1,'b':1,'c':3}, 'Rank self-test')
    require(pareto({'a':(1,2),'b':(1,2),'c':(2,1),'d':(1,1)}) == {'a':1,'b':1,'c':1,'d':2},
            'Pareto self-test')
    records, uses, items = registrations()
    names = score(records,uses)
    sources = crosswalk(items,records)
    ranked_set = set(names)
    data = [records[k] for k in names] + [records[k] for k in sorted(records.keys()-ranked_set)]
    require(len(data) == len(records) and len({r['source_id'] for r in sources}) == len(items),
            'Duplicate result or source row')
    files = {OUT / 'ranking.tsv': export(data), OUT / 'ranking-sources.tsv': dumps(sources),
             OUT / 'Ranking.md': guide(records,names,sources), OUT / 'RankingIndex.md': index(records,names)}
    if args.reader:
        location, page = offline(args.reader,records,names)
        files[location] = page
    for path, body in files.items():
        require(body.endswith('\n') and not body.endswith('\n\n'), f'Trailing blank line in {path.name}')
        if path.exists() and path.read_text() == body:
            continue
        require(not args.check, f'Outdated file {path}. Run Tools/rank_finoga.py without --check.')
        path.write_text(body,encoding='utf-8')
    counts = Counter(records[k]['kind'] for k in names)
    print(f"PASS | {counts['lemma']} lemmas, {counts['theorem']} theorems, {len(records)-len(names)} supporting records, "
          f"{len(items)} source entries, {len(set(records[k]['front'] for k in names))} Pareto layers.")
    if args.reader:
        print(location)


if __name__ == '__main__':
    run()
