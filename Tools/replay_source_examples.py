"""Opt-in replay of the finite computations in the frozen sources. Needs mpmath.

Run with python3 -B Tools/replay_source_examples.py. No edition is built.
Copy only the reviewed, pinned examples to an empty temporary directory.
A decimal reproduction is not a proof of the quoted tail or rounding error.
"""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
from corpus import import_assets, load, require

DIA = """
from collections import Counter
for d in range(8):
    for r in range(1,4):
        rows=diagonal(d,r)
        assert Counter(y for _,_,y in rows)==Counter({a:2**d for a in range(3**r)})
        cols = {}
        for t,word,y in rows:
            cols.setdefault(word,[]).append(y)
        assert len(cols)==2**d
        for w,a in cols.items():
            assert sorted(a)==list(range(3**r))
            for v,b in cols.items():
                if (w.count('A')-v.count('A'))%2:
                    assert len({(i-j)%3**r for i,j in zip(a,b)})==3**r
        if d:
            ticks={t for t,_,_ in rows}
            assert {t for t in ticks if t+1 in ticks}=={(3**d-3)//2+j*3**d for j in range(3**r)}
def reduced_depth(y):
    d=0
    while y!=1:
        if y%8==5:
            y=(y-1)//4
        else:
            y=(3*y+1)//(4 if y%8==1 else 2)
            d+=1
            assert d<=42
    return d
assert max(map(reduced_depth,range(1,128,2)))==42
print("24 diagonal and precision pairs. Maximum X depth 42 below 128.")
"""

def replay(work):
    out={}
    import_assets(load(),out)
    def data(code,kind='python'):
        name='Certificates/Source/'+code+'.'+kind+'.txt'
        text=out[name]
        require((Path(__file__).resolve().parents[1]/name).read_text()==text, 'Source copy differs '+code)
        return text
    def run(code,more=''):
        p=work/(code+'.py')
        p.write_text(data(code)+'\n'+more)
        return subprocess.check_output([sys.executable,'-I','-B',p.name],cwd=work,text=True,timeout=240)
    print('DIA-B047 + register tests',run('DIA-B047',DIA).strip())
    a=run('GEN-B033')
    require(a.strip().endswith('All checks passed.'),'GEN checks')
    print('GEN-B033',a.strip())
    i=run('ISO-B046')
    require(i.strip()==data('ISO-B045','output').strip(),'ISO recorded output')
    print('ISO-B046 matches ISO-B045.')
    p=json.loads(run('PFM-B028'))
    require(p==json.loads(data('PFM-B029','json'))==json.loads((work/'results.json').read_text()),'PFM results')
    print('PFM-B028 matches PFM-B029.',p['phase']['forward_nodes'],p['hurwitz']['count'])
    require(data('VX-B001')==data('PFM-B030'),'VX program copy')
    v=run('VX-B001')
    print('VX-B001 = PFM-B030',v.strip())
    require(v.count('comb ')==5 and v.count('delta pp')==3,'VX numeric output')

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as work:
        replay(Path(work))
