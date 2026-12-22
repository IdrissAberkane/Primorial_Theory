"""Reconstruct the physical inputs and integer product certificates of STOP.THM002.

Default scans z=1000. Use --large to add 10000, 30000 and 131040.
The alternative --reuse DIR checks saved parts{z}.csv files instead of scanning.
"""
import argparse
from csv import DictReader
from fractions import Fraction as F
from math import ceil, floor, isqrt, prod
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from static_scan import log_bounds

HERE=Path(__file__).resolve().parent
SIZES=(1000,10000,30000,131040)


def inputs(z, parts):
    # Reconstruct every prime in the partition before running the driver.
    primes=[q for q in range(5,z+1,2) if all(q%p for p in range(3,isqrt(q)+1,2))]
    wheel=1
    skip=0
    while wheel*primes[skip]<=z:
        wheel*=primes[skip]
        skip+=1
    late=primes[skip:]
    checked=[]
    for i,(_,number,lo,hi,size,_,_) in enumerate(parts,1):
        block=[q for q in late if lo<q<=hi]
        assert number==i and len(block)==size and size>0
        checked.extend((q,block[0]) for q in block)
    assert [q for q,_ in checked]==late and parts[-1][3]==z
    H=(z*z-1)//6-(z+1)//6
    C=floor(2*H*prod(F(p-1,p) for p in primes[:skip]))+2*(2**skip-1)
    return checked,H,C


def verify(z,parts,reference,folder,jobs):
    expected,H,C=inputs(z,parts)
    table=folder/f'parts{z}.csv'
    if jobs:
        with table.open('xb') as f:
            subprocess.run([folder/'counts', str(z), str(jobs), *(str(r[3]) for r in parts)],
                           stdout=f,check=True)
    with table.open() as f:
        rows=[tuple(map(int,row.values())) for row in DictReader(f)]
    assert [(sz,q,a) for sz,q,a,R,M in rows]==[(z,q,a) for q,a in expected]
    R0=rows[0][3]
    P0=P2=F(1)
    for sz,band,lo,hi,size,R,A in parts:
        block=[r for r in rows if lo<r[1]<=hi]
        assert sz==z and len(block)==size and {r[3] for r in block}=={R}
        assert sum(r[4] for r in block)==A<R and C-R0>=R
        P0*=1-F(A,R)
        P2*=(1-F(A,R))/(1-F(A,C-R0+R))**2
    assert 0<P0<=P2<=1
    lower=ceil(P0*R0)
    a,b=P2.numerator,P2.denominator
    margin=z*a**4-b**4
    assert margin>0
    scalar=P0*(C/(C-R0+R0*P0))**2
    limits=[(337661,252846,249568),(295485,235648,233031),
            (287149,232766,230308),(263763,219203,217496)]
    for price,bound in zip((P0,scalar,P2),limits[SIZES.index(z)]):
        lo,hi=log_bounds(1/price)
        a0,a1=log_bounds(z)
        assert bound-1 < lo*10**6/a1 <= hi*10**6/a0 <= bound
    record=tuple(int(reference[k]) for k in
                 ('z','bands','H','C','R','remaining','numerator','denominator','margin'))
    assert record==(z,len(parts),H,C,R0,lower,a,b,margin)
    print('PASS',z,len(parts),'parts',len(rows),'tests','guaranteed pairs',lower,flush=True)


def run(folder,args):
    if not args.reuse:
        subprocess.run(['c++','-std=c++17','-pthread','-O3','-Wall','-Wextra','-Werror',
                        HERE/'static_counts.cpp','-o',folder/'counts'],check=True)
    with (HERE/'Reference/photo_inputs.csv').open() as f:
        bands=[tuple(map(int,r.values())) for r in DictReader(f)]
    with (HERE/'Reference/product_cells.csv').open() as f:
        results=list(DictReader(f))
    assert [int(r['z']) for r in results]==list(SIZES)
    assert len(bands)==61
    for z,ref in zip(SIZES,results):
        if z!=1000 and not args.large:
            continue
        verify(z,[r for r in bands if r[0]==z],ref,folder,None if args.reuse else args.threads)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--large',action='store_true')
    parser.add_argument('--reuse',type=Path)
    parser.add_argument('--threads',type=int,choices=range(1,11),default=4)
    args=parser.parse_args()
    if args.reuse:
        run(args.reuse.resolve(),args)
    else:
        with TemporaryDirectory() as path:
            run(Path(path),args)
