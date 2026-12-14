"""Read-only conversion probe of isolated formulas. Run inside Primorial_Theory, with Pandoc on PATH.
Default output is a chapter census. --adapt tests display adaptations in memory.
Use --tsv to stream every formula's location and status, without source or generated math.
For diagnosis only. No manuscript file or draft HTML is generated.
"""
import bisect
import csv
import json
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

FENCE = re.compile('^' + chr(96)*3 + r'.*?^' + chr(96)*3 + r'$', re.M | re.S)
MATH = re.compile(r'\$\$([^$]*)\$\$|\$([^$\n]*)\$')
TAG = re.compile(r'\\tag\{([^}]+)\}')
CLAIM = re.compile(r'^### (CH\d\d\.[A-Z]+\d{3})\b', re.M)
PANDOC = ['pandoc','-f','json','-t','html5','--mathml','--wrap=none']


def normalize(tex):
    tex=re.sub(r'\{\\rm\s+([^{}]+)\}',lambda m:r'{\mathrm{'+m[1]+r'}}',tex)
    tex=tex.replace(r'{\bf1}',r'{\mathbf{1}}')
    tex=re.sub(r'\{(1|M-S|u\(Q-u\)|M-s|q_\{j-1\})\\over\s+(2MS|M|S|j!|2M|MQ|m|q_j)\}',lambda m:r'\frac{'+m[1]+'}{'+m[2]+'}',tex)
    tex=tex.replace(r'\Bigl(',r'\left(').replace(r'\Bigr)',r'\right)')
    tex=tex.replace(r'\hspace{12mm}',r'\qquad ')
    # CH08 (25). Without the separator the bracketed sum is read as line spacing.
    return tex.replace(r'\\[\sum_i t_i]_P=r', r'\\{}[\sum_i t_i]_P=r')


def formulas(path):
    s = path.read_text(encoding="utf-8")
    mark = '## Manuscript\n'
    b = s.index(mark)+len(mark)
    lines = [i.start() for i in re.finditer('\n', s)]
    body = FENCE.sub(lambda m: ' '*len(m[0]), s[b:])
    anchors = {m.start():m[1] for m in CLAIM.finditer(body)}
    starts = list(anchors)
    count = 0
    for m in MATH.finditer(body):
        count += m[0].count('$')
        t = 'DisplayMath' if m[1] is not None else 'InlineMath'
        k = bisect.bisect(starts,m.start())
        section = anchors[starts[k-1]] if k else ''
        tex = m[1] if m[1] is not None else m[2]
        n = bisect.bisect(lines,b+m.start())+1
        yield path.stem, section, n, t, normalize(tex) if '--adapt' in sys.argv else tex
    if count != body.count('$'):
        raise ValueError(f'{path} does not have balanced dollar delimited formulas.')


def diagnose(rows, api):
    blocks = [{'t':'Para','c':[{'t':'Math','c':[{'t':r[3]}, r[4]]}]} for r in rows]
    request = {'pandoc-api-version':api, 'meta':{}, 'blocks':blocks}
    p = subprocess.run(PANDOC,input=json.dumps(request),text=True,capture_output=True,check=True)
    elements = re.findall(r'<p>(.*?)</p>', p.stdout, re.S)
    if len(elements) != len(rows):
        raise ValueError(f'Unsupported response, {len(elements)} of {len(rows)}')
    for row,text in zip(rows,elements):
        tex = row[4]
        tags = TAG.findall(tex)
        status = 'ok'
        if not text.startswith('<math '):
            status = 'tex_fallback'
        else:
            try:
                xml = ET.fromstring(text)
                ns = '{http://www.w3.org/1998/Math/MathML}'
                ann = xml.find('.//'+ns+'annotation')
                if xml.find('.//'+ns+'merror') is not None:
                    status = 'merror'
                elif ann is None or ann.attrib.get('encoding') != 'application/x-tex':
                    status = 'no_annotation'
                elif (ann.text or '').strip() != tex.strip():
                    status = 'source_changed'
                else:
                    # Annotation equality alone cannot detect missing visible operators.
                    visible = text.partition('<annotation')[0]
                    for cmd, glyph in [('sum', '∑'), ('prod', '∏'), ('int', '∫')]:
                        if len(re.findall(r'\\' + cmd + r'(?![a-zA-Z])', tex)) > visible.count(glyph):
                            status = 'inspect_' + cmd
                            break
            except ET.ParseError:
                status = 'invalid_mathml'
        yield list(row[:4])+[','.join(tags), status], tex


def main():
    stream = '--tsv' in sys.argv[1:]
    api = json.loads(subprocess.check_output(['pandoc','-f','markdown','-t','json'],input=b''))['pandoc-api-version']
    counts = defaultdict(Counter)
    samples = {}
    out = csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
    if stream:
        out.writerow(['chapter','preceding_heading','start_line','kind','equation_tag','probe_status'])
    files = sorted(Path('Chapters').glob('CH*.md'))
    if not files:
        raise SystemExit('Run from Primorial_Theory.')
    for path in files:
        data = list(formulas(path))
        cnt = counts[path.stem]
        for k in range(0,len(data),1000):
            for row,tex in diagnose(data[k:k+1000],api):
                chapter,section,n,kind,tags,status=row
                cnt[kind]+=1
                cnt[status]+=1
                if tags: cnt['tagged']+=1
                if status != 'ok' and status not in samples:
                    samples[status]=(row,tex.strip()[:160])
                if stream:
                    out.writerow(row)
        if not stream: print(path.stem,dict(cnt),flush=True)
    if not stream:
        print('Total',dict(sum(counts.values(),Counter())))
        print('Examples',samples)

if __name__ == '__main__':
    main()
