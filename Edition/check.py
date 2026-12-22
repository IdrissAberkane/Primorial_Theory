"""Verify the additional material and build the reader. Run from the repository root."""
import argparse
import csv
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CHECKS = HERE / 'Checks'

def run(*args, cwd=ROOT):
    print('>', *args, flush=True)
    subprocess.run(args,cwd=cwd,check=True)

def chart_backlinks(text):
    """Check that the result or question itself carries every advertised return link."""
    declared={}
    with (ROOT/'NextVersion/chart-index.tsv').open() as fp:
        for row in csv.DictReader(fp,delimiter='\t',quoting=csv.QUOTE_NONE):
            for ref in row['references'].split():
                if re.fullmatch(r'Q\d\d|[A-Z0-9]+\.[A-Z]+\d{3}',ref):
                    declared.setdefault(ref,[]).append(row['key'])
    actual={}
    for m in re.finditer(r'<(?:article|h[3-6]) [^>]*\bid="(Q\d\d|[A-Z0-9]+\.[A-Z]+\d{3})"[^>]*>'
                         r'(?:[^<]*</h[3-6]>)?(?:<div class="ax-kicker">.*?</div>)?'
                         r'<nav class="ax-links"[^>]*>(.*?)</nav>',text):
        ref=m[1]
        assert ref not in actual,ref
        actual[ref]=re.findall(r'href="#chart-([^"]+)"',m[2])
    wrong={k for k in actual.keys()|declared.keys() if actual.get(k)!=declared.get(k)}
    assert not wrong,('Review chart backlinks',sorted(wrong)[:20])
    print(sum(map(len,actual.values())),'verified chart backlinks at',len(actual),'result and question anchors.')

def main():
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    opt=argparse.ArgumentParser()
    opt.add_argument('--reuse-base',action='store_true',help='Only after validating the current chapter sources.')
    opt.add_argument('--oeis',type=Path,help='Optional local b004394.txt to reproduce the Robin figure.')
    args=opt.parse_args()
    py=[sys.executable,'-B']
    run(*py,HERE/'inventory.py')
    run(*py,HERE/'dependencies.py')
    run(*py,HERE/'questions.py')
    run(*py,HERE/'readings.py')
    for f in sorted(CHECKS.glob('*.py')):
        if f.stem=='shift_replay':
            continue  # optional archive reproduction with NumPy
        opts=['--oeis',str(args.oeis.resolve())] if args.oeis and f.stem in ('robin','recursion') else []
        run(*py,f,*opts)
    for f in sorted(CHECKS.glob('*.lean')):
        assert not re.search(r'\b(sorry|axiom|admit|unsafe)\b',f.read_text()),f
        run('lean','-DwarningAsError=true',f,cwd=ROOT/'Lean')
    for f in sorted((HERE/'Figures').glob('*.svg')):
        svg=ET.parse(f).getroot()
        assert svg.tag=='{http://www.w3.org/2000/svg}svg' and 'viewBox' in svg.attrib, f
        assert not re.search(r'<script|(?:href|src)="(?!#|data:)',f.read_text()),f
    run(*py,HERE/'build.py',*(['--reuse-base'] if args.reuse_base else []))
    run(*py,HERE/'citations.py')
    text=(ROOT.parent/'Build'/'Primorial_Theory.html').read_text()
    ids=set(re.findall(r'\bid="([^"]+)"',text))
    for file,prefix,column in [('new-results','', 'claim'),('chart-index','chart-', 'key'),('review-queue','', 'claim')]:
        with (ROOT/'NextVersion'/(file+'.tsv')).open() as fp:
            for row in csv.DictReader(fp,delimiter='\t'):
                assert prefix+row[column] in ids,row
    assert 'class="math inline"' not in text and 'class="math display"' not in text
    chart_backlinks(text)
    from dependencies import navigation
    proof_links=navigation()
    actual=re.findall(r'<nav class="ax-uses"[^>]*>.*?</nav>',text)
    assert sorted(actual)==sorted(proof_links.values()),'Review rendered proof inputs'
    print(len(actual),'proof input lists with',sum(block.count('<a ') for block in actual),'links.')
    assert 'href="#CH26-eq-94">(94)</a>' in text and 'href="#CH25-eq-94">(94)</a>' in text
    assert not re.search(r'^\$$', '\n'.join(path.read_text() for path in (HERE/'Inserts').glob('*.md')), re.M)
    assert '<p>$</p>' not in text
    # Each problem in these chapters has a direct route from the local table to the
    # searchable chart. Check the rendered first cell, including math labels.
    for book in ('Digits','Stride','Law','Encoding','Tariffs','Progressions','Fluctuations','Witness','Weights','Powers','Moments','Budget','Static','Terminal','Orders','Shifts','Exponents','Recursion','Optima','Harmonics','Bands','Profiles','Scans','Signs','Thinning','Labels','Cells','Choices','Factors','Readings','Partners','Heights','Indices','Matching','Orientations','Compatibility'):
        start='<article class="ax-text" id="'+book.lower()+'"'
        part=text.split(start,1)[1].split('</article>',1)[0]
        rows=re.findall(r'<tr\b[^>]*>\s*<td\b[^>]*>(.*?)</td>',part,re.S)
        declared=re.findall(r'^\| \[.*?\]\(#chart-([a-z0-9-]+)\)',(HERE/'Chapters'/(book+'.md')).read_text(),re.M)
        # The Lucas congruence key and the table of interpolation nodes
        # describe one problem apiece and are not blowout charts.
        if book=='Profiles':
            assert [cell for cell in rows if 'href="#chart-' not in cell]==['Through three','Through five','Through seven']
            rows=[cell for cell in rows if 'href="#chart-' in cell]
        if book=='Witness':
            labels=[cell for cell in rows if 'href="#chart-' not in cell]
            assert len(labels)==2 and all('<math' in c or 'ax-' in c for c in labels),labels
            rows=[cell for cell in rows if 'href="#chart-' in cell]
        if book=='Shifts':
            labels=[cell for cell in rows if 'href="#chart-' not in cell]
            assert labels==['43','250','1000','5000','8192']*2,labels
            rows=[cell for cell in rows if 'href="#chart-' in cell]
        if book in ('Tariffs','Moments'):
            other=[cell for cell in rows if 'href="#chart-' not in cell]
            assert other==(['Split','Nonsplit'] if book=='Tariffs' else list(map(str,range(11)))), other
            rows=[cell for cell in rows if 'href="#chart-' in cell]
        assert rows and len(rows)==len(declared)
        for cell,key in zip(rows,declared):
            assert 'href="#chart-'+key+'"' in cell and 'chart-'+key in ids,(key,cell)
        print(len(rows),book,'table rows with verified atlas routes.')
    assert 'Euclidian layer' in text and 'A cell contains the entire base-prime numeral' in text
    print('PASS reader locators, local figures and finite checks.')
    if args.oeis is None:
        print('The optional full OEIS reproduction was omitted. The independent enumeration ran.')

if __name__=='__main__':
    main()
