"""Index authored evidence. Frozen imports have their own Ledger/source-evidence.tsv.

Run directly for a dry check, or with --observe to replay SVG runners and
compare the files they actually open against Foundations/Edition/figure-runners.tsv.
Reading a file establishes the association. The runner itself checks the picture.
"""
import ast
from collections import defaultdict
import csv
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

from corpus import ROOT, NS, sha, table, require

RUNNER_MAP = 'Foundations/Edition/figure-runners.tsv'
PLATE = 'Figures/Original/CRT-progression.svg'
FORK = 'Tools/Graft/fork.svg'
PAIR = 'Figures/Original/CH08-17.svg'
BLOCK = 'Figures/Original/CH08-18.svg'
SPECIAL = {FORK, PAIR, BLOCK}
PREFLIGHT = {'Certificates/volume_preflight.py': '026',
             'Certificates/egyptian_preflight.py': '026.1',
             'Certificates/primorial_logic.py': '028',
             'Certificates/primorial_filtration.py': '028.1'}
CENSUS = 'Certificates/ch09_census19.c'
IMAGE = re.compile(r'^!\[([^\n]+)\]\(\.\./([^)]+\.svg)\)[ \t]*\n\n?([^\n]+)', re.M)
HEADING = re.compile(r'^### (CH\d+\.[A-Z]+\d+) · ', re.M)
FENCE = re.compile(r'^\x60{3}lean\n(.*?)^\x60{3}$', re.M | re.S)
DECL = re.compile(r'^(?:(?:private|protected|noncomputable|partial) )?(theorem|lemma|def) +([^\s(:{]+)', re.M)


def read(path):
    return (ROOT/path).read_text(encoding='utf-8')


def runners():
    # project.py owns the full check list. Avoid importing its main entry point.
    tree = ast.parse(read('Tools/project.py'))
    lists = [n for n in ast.walk(tree) if isinstance(n, ast.Assign)
             and isinstance(n.targets[0], ast.Name) and n.targets[0].id == 'runners']
    require(len(lists) == 1, 'Expected one project runner list')
    checks = set(ast.literal_eval(lists[0].value))
    with (ROOT/RUNNER_MAP).open(encoding='utf-8', newline='') as fp:
        rows = list(csv.DictReader(fp, delimiter='\t'))
    figures = {r['path']: r['runner'] for r in rows}
    require(len(figures) == len(rows), 'Duplicate figure runner entry')
    require(set(figures.values()) <= checks, 'Unscheduled figure runner in '+RUNNER_MAP)
    return checks, figures


def owned(directory):
    # Source/ is a transcription, never a proof or a program to run.
    return {p.relative_to(ROOT).as_posix() for p in (ROOT/directory).rglob('*')
            if p.is_file() and p.name != '.DS_Store'
            and not {'Source', '__pycache__'}.intersection(p.relative_to(ROOT/directory).parts)}


def same(label, actual, expected):
    delta = set(actual) ^ set(expected)
    require(not delta, label+' mismatch '+str(sorted(delta)))


def scan(claims, units):
    """Use one-based physical lines in the complete chapter and checked source."""
    images = {}
    excerpts = [['claim', 'ordinal', 'chapter', 'line', 'sha256', 'unit', 'start',
                 'end', 'declarations', 'status']]
    for path in sorted(owned('Chapters')):
        if not re.fullmatch(r'Chapters/CH\d+\.md', path):
            continue
        text = read(path)
        key = Path(path).stem
        start = text.index('## Manuscript\n')
        sections = list(HEADING.finditer(text, start))
        clips = 0
        for i, section in enumerate(sections):
            ident = section[1]
            record = claims[ident]
            end = sections[i+1].start() if i+1 < len(sections) else len(text)
            blocks = list(FENCE.finditer(text, section.end(), end))
            require(blocks or record['lean_status'] == 'none', ident+' missing inline Lean excerpt')
            clips += len(blocks)
            for j, block in enumerate(blocks, 1):
                code = block[1]
                # Whole lines, including the final LF. Do not normalize whitespace.
                hits = []
                for p in record['lean']:
                    source = '\n'+units[p]
                    pos = source.find('\n'+code)
                    while pos >= 0:
                        hits.append((p, pos))
                        pos = source.find('\n'+code, pos+1)
                require(len(hits) == 1, f'{ident} excerpt differs from assigned Lean source or is ambiguous at position {j}')
                unit, offset = hits[0]
                first = 1+units[unit].count('\n', 0, offset)
                axioms = re.findall(r'^#print axioms (\S+)$', units[unit], re.M)
                decls = DECL.findall(code)
                names = []
                for kind, name in decls:
                    if kind == 'def':
                        names.append('def '+name)
                    else:
                        full = [n for n in axioms if n.rsplit('.', 1)[-1] == name]
                        require(len(full) == 1, f'{unit} axiom report for {name}')
                        names.append(full[0])
                require(any(t != 'def' for t, _ in decls), ident+' excerpt without theorem')
                excerpts.append([ident, j, path, text.count('\n', 0, block.start(1))+1,
                                 sha(code.encode()), unit, first, first+code.count('\n')-1,
                                 ' '.join(names), record['lean_status']])
        require(clips == len(re.findall(r'^\x60{3}lean\b', text[start:], re.M)), key+' unassigned Lean')
        embeds = list(IMAGE.finditer(text, start))
        require(len(embeds) == text[start:].count('!['), key+' missing image or caption')
        for image in embeds:
            alt, svg, caption = image.groups()
            require(svg not in images, 'Duplicate chapter picture '+svg)
            if svg == FORK:
                label = '7.2b'
            else:
                number = re.fullmatch('Figures/Original/'+key+r'-(\d+)([a-z]?)\.svg', svg)
                require(number, 'Unexpected chapter asset '+svg)
                label = f'{int(key[2:])}.{int(number[1])}{number[2]}'
            cap = re.match(r'^\*{1,2}Figure (\d+\.\d+[a-z]?)\.', caption)
            require(cap and cap[1] == label and len(caption[cap.end():].strip('* ')) > 12,
                    'Figure number or caption '+svg)
            require(len(alt.strip()) >= 12, 'Missing alternative text '+svg)
            host = next((s[1] for s in reversed(sections) if s.start() < image.start()), '')
            if svg == FORK:
                require(host == 'CH07.COR001', 'Graft placement')
            elif host:
                require(svg in claims[host]['figures'], host+' unassigned embedded figure '+svg)
            images[svg] = (label, path, text.count('\n', 0, image.start())+1, alt, caption)
    return images, excerpts


def check_diagram(path, labels):
    """Reconstruct the numerical labels on the three hand-drawn diagrams."""
    def vertical(x, t=1):
        for _ in range(t):
            x = 4*x+1
        return x

    def a(x):
        require(x % 3 == 2, 'Illegal A input')
        return (2*x-1)//3

    if path == FORK:
        expected = []
        for x in (0, 3):
            y = vertical(x, 2)
            expected.extend([x, vertical(x), y, vertical(y), a(y)])
        fork = expected[-1]
        expected.extend([fork, vertical(fork), a(fork)])
        require([int(s) for s in labels if s.isdigit()] == expected, 'Graft vertices')
    elif path == PAIR:
        expected = ['First A', 'First value', 'Setting 1', 'Setting 2', 'Setting 3']
        pairs = set()
        for row, t in enumerate((4, 7, 10)):
            x = a(vertical(1, t))
            expected.extend([f'{"BCA"[x%3]} · {x%3}', f'{x:,}'])
            for wait in range(row, row+7, 3):
                y = vertical(a(vertical(x, wait)), 18-t-wait)
                require(y.bit_length()-1 == 35, 'Figure 8.17 height')
                expected.extend(['BCA'[y%3], f'wait {wait}'])
                pairs.add((x%3, y%3))
        expected.extend(f'{name} · phase {j}' for j, name in enumerate('BCA'))
        require(len(pairs) == 9 and labels == expected, 'Figure 8.17 phase pairs')
    elif path == BLOCK:
        expected = []
        height, population = 35, 9
        for j in range(4):
            if j < 3:
                expected.extend(['× 135', '+26 bits'])
            expected.extend([f'H = {height}', '27 phases × 5' if j else '9 phase pairs',
                             f'{population:,}', 'births' if j else 'endpoints'])
            population *= 27*5
            height += 26
        require(labels == expected, 'Figure 8.18 height increments and populations')


def derive(out):
    checks, makers = runners()
    claims = {r['id']: r for r in json.loads(read('Ledger/claims.json'))}
    refs = {k: defaultdict(list) for k in ('figures', 'lean', 'certificates')}
    for ident, claim in claims.items():
        for key, index in refs.items():
            for path in claim[key]:
                require(ident not in index[path], ident+' duplicate asset '+path)
                index[path].append(ident)
    same('Original figures', owned('Figures/Original'), set(refs['figures']) | {PLATE})
    same('Scheduled illustrations', makers, set(refs['figures'])-SPECIAL)
    same('Lean units', owned('Lean/Checked'), refs['lean'])
    programs = set(refs['certificates'])
    same('Certificates', owned('Certificates'), {p for p in programs if p.startswith('Certificates/')} | set(PREFLIGHT))
    require('Lean/check.py' in checks and programs-{CENSUS} <= checks,
            'Unscheduled evidence '+str(sorted((programs | {'Lean/check.py'})-checks-{CENSUS})))
    units = {p: read(p) for p in refs['lean']}
    images, excerpts = scan(claims, units)
    same('Chapter pictures', images, set(refs['figures']) | {FORK})
    rows = [['kind', 'path', 'sha256', 'claims', 'runner', 'label', 'title',
             'description', 'chapter', 'line', 'alt', 'caption', 'scope']]

    def add(kind, path, ids, runner, scope, label='', title='', desc='', chapter='', line='', alt='', cap=''):
        digest = sha(out[path].encode() if path in out else (ROOT/path).read_bytes())
        rows.append([kind, path, digest, ' '.join(ids), runner, label, title,
                     desc, chapter, line, alt, cap, scope])

    titles, descriptions, labels = set(), set(), set()
    for path in sorted(set(images) | {PLATE}):
        root = ET.fromstring(out[path] if path in out else read(path))
        require(root.tag == '{'+NS+'}svg', path+' SVG namespace')
        title, desc = [' '.join((root.findtext('{'+NS+'}'+t) or '').split()) for t in ('title', 'desc')]
        require(len(title) >= 6 and len(desc) >= 25 and title not in titles and desc not in descriptions,
                path+' missing or repeated title/description')
        titles.add(title)
        descriptions.add(desc)
        if path == PLATE:
            add('orientation', path, [], 'Tools/plate.py', 'Editorial example outside chapters', '', title, desc)
            continue
        if path in SPECIAL:
            check_diagram(path, [' '.join(''.join(n.itertext()).split()) for n in root.iter('{'+NS+'}text')])
        label, chapter, line, alt, cap = images[path]
        require(label not in labels, 'Repeated figure number '+label)
        labels.add(label)
        ids = refs['figures'].get(path, [])
        require(all(c[:4] == Path(chapter).stem for c in ids), 'Cross-chapter attribution '+path)
        kind, scope = 'figure', 'Claim illustration'
        if path == FORK:
            ids = ['CH07.COR001']
            kind, scope = 'supplement', 'Graft example in Sessions/020.1.md'
        add(kind, path, ids, makers.get(path, 'Tools/edition_evidence.py'), scope, label,
            title, desc, chapter, line, alt, cap)
    for path, unit in sorted(units.items()):
        report = 'Lean/'+('README' if Path(path).stem == 'Boundary' else Path(path).stem)+'.md'
        require(sha((ROOT/path).read_bytes()) in read(report), path+' missing report digest in '+report)
        require(re.findall(r'^import (.+)$', unit, re.M) == ['Std'], path+' unexpected imports')
        n = len(re.findall(r'^#print axioms ', unit, re.M))
        require(n, path+' no axiom checks')
        add('lean', path, refs['lean'][path], 'Lean/check.py', f'{n} axiom checks · {report}')
    for path in sorted(programs):
        runner = 'cc -O3 -std=c11 '+path+' -o /tmp/census19 && /tmp/census19' if path == CENSUS else path
        scope = 'Separate C11 census' if path == CENSUS else 'Project runner'
        add('certificate', path, refs['certificates'][path], runner, scope)
    for path, session in sorted(PREFLIGHT.items()):
        add('preflight', path, [], path, f'Separate planning check · Sessions/{session}.md')
    out['Ledger/edition-evidence.tsv'] = table(rows)
    out['Ledger/edition-excerpts.tsv'] = table(excerpts)


def observe():
    """Replay the registered image checks in separate processes, without --write."""
    import subprocess
    from concurrent.futures import ThreadPoolExecutor

    checks, makers = runners()

    def run(script):
        cmd = [sys.executable, '-B', str(Path(__file__).resolve()), '--trace', script]
        result = subprocess.run(cmd, cwd=ROOT, text=True, stdout=subprocess.PIPE, check=True)
        return {(line[6:], script) for line in result.stdout.splitlines() if line.startswith('TRACE ')}

    candidates = sorted(p for p in checks if p.startswith('Tools/') or '.svg' in read(p))
    with ThreadPoolExecutor(max_workers=4) as pool:
        observed = set().union(*pool.map(run, candidates))
    same('Observed SVG runner paths', observed, makers.items())
    print('Observed', len(observed), 'registered illustration checks')


def trace(script):
    import runpy
    require(script in runners()[0], 'Unknown project runner '+script)

    def opened(event, args):
        if event == 'open' and isinstance(args[0], str) and args[0].endswith('.svg'):
            path = Path(args[0]).resolve()
            if path.is_relative_to(ROOT/'Figures/Original'):
                print('TRACE', path.relative_to(ROOT).as_posix(), flush=True)

    sys.addaudithook(opened)
    sys.path.insert(0, str((ROOT/script).parent))
    sys.argv = [script]
    runpy.run_path(script, run_name='__main__')


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--trace':
        trace(sys.argv[2])
    else:
        require(sys.argv[1:] in ([], ['--observe']), 'Usage: edition_evidence.py [--observe]')
        out = {}
        derive(out)
        for key, value in out.items():
            print(key, len(value.splitlines())-1, 'rows')
        if sys.argv[1:]:
            observe()
