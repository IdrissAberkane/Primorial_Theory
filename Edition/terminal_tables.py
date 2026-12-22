"""Compare the long-window check log to the printed terminal, product and shift tables.

Use one fresh log from all five successful checks in the README. This checks
transcription. The independent physical reconstruction is in the drivers.
"""
import argparse
import csv
from fractions import Fraction as F
from pathlib import Path
import re
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'Checks'))
from static_scan import EXPECTED, SIZES, log_bounds
from static_products import inputs


def table(name, key):
    body=(HERE/'Chapters'/f'{name}.md').read_text()
    rows={}
    for line in body.splitlines():
        if f'](#chart-{key}-' in line:
            label,*cells=line.strip('| ').replace(',','').replace('$','').split(' | ')
            m=re.fullmatch(r'\[(\d+)\]\(#chart-'+key+r'-(\d+)\)',label)
            assert m and m[1]==m[2] and int(m[1]) not in rows, line
            rows[int(m[1])]=cells
    return rows


def terminal(text):
    grids=table('Terminal','term-grid')
    prices=table('Terminal','term-price')
    assert tuple(grids)==tuple(prices)==SIZES
    for z,(_,_,expanded,lo,hi,bad) in zip(SIZES,EXPECTED):
        (sites,demand,short),=re.findall(rf'^{z} terminal (\d+) primes .*? physical demand (\d+) on cut .*? bad fraction (\S+)$',text,re.M)
        assert F(short)==bad
        assert grids[z]==[sites,demand,str(expanded),str(lo) if lo==hi else f'{lo} to {hi}',short]
        (r,n,u,x,y,w),=re.findall(rf'^{z} \d+ (\d+) (\d+) (\d+) early .* bounds per million \((\d+), (\d+), (\d+)\)$',text,re.M)
        assert sites==u and prices[z]==[r,n,*[f'0.{int(v):06d}' for v in (x,y,w)]]
    assert 'PASS 23733 prime tests, 24688 maximizing rows including zero demand.' in text


def products(text):
    rows=table('Static','stop-grid')
    with (HERE/'Checks/Reference/photo_inputs.csv').open() as stream:
        bands=[tuple(map(int,r.values())) for r in csv.DictReader(stream)]
    assert len(bands)==61 and len(rows)==4 and set(rows)=={r[0] for r in bands}
    for z,cells in rows.items():
        (n,k,minimum),=re.findall(rf'^PASS {z} (\d+) parts (\d+) tests guaranteed pairs (\d+)$',text,re.M)
        parts=[r for r in bands if r[0]==z]
        tests,_,C=inputs(z,parts)
        assert int(k)==len(tests) and int(n)==len(parts) and cells[:2]==[n,minimum]
        R0=parts[0][-2]
        raw=two=F(1)
        for *_,r,a in parts:
            raw*=1-F(a,r)
            two*=(1-F(a,r))/(1-F(a,C-R0+r))**2
        scalar=raw*(C/(C-R0+R0*raw))**2
        assert len(cells)==5 and int(minimum)-1<R0*raw<=int(minimum)
        x,y=log_bounds(z)
        for price,label in zip((raw,scalar,two),cells[2:]):
            a,b=log_bounds(1/price)
            assert F(label)-F(1,10**6)<a/y<=b/x<=F(label)


def shifts(text):
    rows=(HERE/'Review/Shifts.md').read_text().replace('−','-')
    expected=re.findall(r'^\| (5000|8192) \| (Clipped|Signed) \| (1|6) \| (-?\d+) \| (\d+) \| (\d+) \|$',rows,re.M)
    actual=re.findall(r'^(5000|8192) ([01]) (-?\d+) (\d+) (\d+)$',text,re.M)
    assert len(actual)==len(expected)==8
    for i,((z,test,step,t,score,gap),reading) in enumerate(zip(expected,actual)):
        assert step==('1','6')[i%2] and int(gap)>0
        assert reading==(z,str(int(test=='Signed')),t,score,gap)
    kernels=re.findall(r'^kernel (\d+) ([01]) (\d+) (\d+) ',text,re.M)
    assert len(kernels)==16
    for z,sites in ((43,50),(250,814),(1000,8134),(5000,130386),(8192,309384)):
        for mode in ('0','1'):
            for width in ({z,z*z} if z<=1000 else {z}):
                assert (str(z),mode,str(width),str(sites)) in kernels


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('log',type=Path)
    text=parser.parse_args().log.read_text()
    terminal(text)
    products(text)
    shifts(text)
    print('PASS | 7 assignment tables, 21 prices, 4 products, 16 kernel rows, 8 shift optima with gaps')
