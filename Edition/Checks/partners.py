"""Independent arithmetic and the partner exchange on a stopped physical grid."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, permutations
from math import isqrt
from pathlib import Path
import sys


def scale(z,q):
    # Bound e by two rationals and check both give the same band.
    lo,hi=F(27182818,10**7),F(27182819,10**7)
    i=0
    while q*hi**(i+1)<=z:
        i+=1
    assert q*lo**(i+1)>z
    return (1+i).bit_length()-1


def grid(z):
    sites=set(range(6*((z+1)//6+1),z*z,6))
    live={v+h for v in sites for h in (-1,1)}
    H=len(sites)
    primorial=1
    for q in range(5,z+1):
        if any(q%k==0 for k in range(2,isqrt(q)+1)):
            continue
        primorial*=q
        if primorial>z and q**427>z**200:
            R,N=len(sites),len(live)
            assert R>0 and N>=2*R
            pairs=defaultdict(list)
            for v in sites:
                for h in (-1,1):
                    pairs[(v+h)%q].append(v)
            individual=Counter(t%q for t in live)
            score=[N*len(pairs[a])-2*R*individual[a] for a in range(q)]
            assert sum(score)==0
            yield q,R,N,pairs,individual,score
        sites={v for v in sites if (v*v-1)%q}
        live={t for t in live if t%q}
        assert 10*len(sites)*q>=7*H*q.bit_length()


def sample(z,history,mode):
    weights=defaultdict(Counter)
    labels=[]
    signed=clipped=paired=F(0)
    for q,R,N,groups,individual,score in history:
        if mode in ('low','high'):
            peak=max(score)
            equal=[a for a,s in enumerate(score) if s==peak]
            a=equal[0 if mode=='low' else -1]
        else:
            a=mode%q
        labels.append(a)
        s=F(score[a],R*N)
        selected=groups[a]
        marginal=F(len(selected),2*R)
        indiv=F(individual[a],N)
        assert s==2*(marginal*(1-indiv)-indiv*(1-marginal))
        signed+=s
        paired+=2*marginal
        clipped+=max(s,0)
        if s>0:
            b=scale(z,q)
            for v in selected:
                weights[v][b]+=s/len(selected)
    assert signed<=clipped<=paired
    pair=Counter()
    for row in weights.values():
        for i,j in product(row,repeat=2):
            pair[i,j]+=row[i]*row[j]/sum(row.values())
    assert sum(pair.values())==clipped>0
    prob={k:v/clipped for k,v in pair.items()}
    keys=sorted({b for a,b in pair})
    p={(a,b):prob.get((a,b),F(0)) for a,b in product(keys,repeat=2)}
    assert all(v==p[b,a] for (a,b),v in p.items())
    mu={a:sum(p[a,b] for b in keys) for a in keys}
    same=sum(p[i,i] for i in keys)
    independent=sum(v*v for v in mu.values())
    swap=sum(abs(p[a,b]*p[c,d]-p[a,d]*p[c,b])
             for a,b,c,d in product(keys,repeat=4))/2
    assert 0<=same-independent<=swap<=1-independent
    return labels,signed,clipped,len(weights),p,same,independent,swap

def group(p):
    # Three independently labelled pairs. Cache the exact law by pairing.
    words=list(product(range(2),repeat=6))
    def distribution(edges):
        return [p[w[a],w[b]]*p[w[c],w[d]]*p[w[e],w[f]]
                for w in words for ((a,b),(c,d),(e,f)) in [edges]]
    base=((0,1),(2,3),(4,5))
    P=distribution(base)
    assert sum(P)==1
    overlaps={}
    fixed=0
    for order in permutations(range(6)):
        matching=tuple(sorted(tuple(sorted(edge)) for edge in zip(order[::2],order[1::2])))
        if matching not in overlaps:
            new=distribution(matching)
            overlaps[matching]=sum(map(min,P,new))
        same=overlaps[matching]==1
        assert same==(base==matching)
        fixed+=same
    assert fixed==48 and len(overlaps)==15
    for m,overlap in overlaps.items():
        broken=len(set(base)-set(m))
        assert broken==0 or F(1,2**(broken-1))<=overlap<1
    return fixed


def percent(q):
    n=round(q*100000)
    return f'{n//1000}.{n%1000:03d}%'


def figure(low,high):
    ink,muted,teal,orange='#12394a','#405f6c','#08675b','#a34320'
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="510" viewBox="0 0 940 510" role="img" aria-labelledby="tit des">',
         '<title id="tit">A tie at thirteen changes the pair law</title>',
         '<desc id="des">Two readings taken at one site are compared with two from independent sites. The paired agreement changes at a tied residue. The independent agreement stays fixed.</desc>',
         '<rect width="940" height="510" rx="18" fill="#f3f6f1"/>',
         '<g font-family="Helvetica Neue,Arial,sans-serif">']
    def label(x,y,s,size=21,fill=ink,weight=550,align='start'):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" font-weight="{weight}" fill="{fill}">{s}</text>')
    def box(x,y,w,h,fill):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}"/>')
    label(32,46,'Do the two prime readings fall in the same group?',31,ink,700)
    label(32,83,'At cutoff 43, separate 11 and 13 from the primes 17 through 43.',23,muted)
    for i,swapped in enumerate([False,True]):
        left=26+450*i
        box(left,113,438,340,'#fff')
        colour=orange if swapped else teal
        label(left+219,151,'Switch the second draws' if swapped else 'Keep the original pairs',24,colour,700,'middle')
        for k in (0,1):
            start,end=195+58*k,195+58*(1-k if swapped else k)
            curve=f'M{left+120} {start} C {left+205} {start}, {left+233} {end}, {left+318} {end}'
            out.append(f'<path d="{curve}" stroke="{colour}" stroke-width="5" fill="none"/>')
            for x,ch in [(left+95,'ac'[k]),(left+343,'bd'[k])]:
                out.append(f'<circle cx="{x}" cy="{start}" r="22" fill="{teal if k==0 else orange}"/>')
                label(x,start+8,ch,25,'#fff',700,'middle')
        label(left+219,305,'One centre per pair' if not swapped else 'Independent centres in each pair',20,muted,550,'middle')
        for j,data in enumerate((low,high)):
            y=351+54*j
            label(left+23,y,'Residue '+('8' if j==0 else '10')+' at 13',21)
            label(left+408,y,percent(data[6 if swapped else 5]),27,colour,700,'end')
    label(470,488,'Changing the tied residue leaves the probability of each single prime unchanged.',20,ink,500,'middle')
    return '\n'.join(out+['</g>','</svg>',''])


def main():
    # The Taylor remainder after 1/11! is between zero and 2/12!.
    from math import factorial
    e0=sum(F(1,factorial(i)) for i in range(12))
    assert F(27182818,10**7)<e0<e0+F(2,factorial(12))<F(27182819,10**7)
    cases={}
    for z in [43,97,250]:
        history=list(grid(z))
        for mode in ['low','high',0,2,-2,1451]:
            data=sample(z,history,mode)
            cases[z,mode]=data
            labels,s,t,n,p,a,b,d=data
            assert set(p)==set(product(range(2),repeat=2))
            assert a-b==d==2*(p[0,0]*p[1,1]-p[0,1]**2)>0
            assert (mode!=0 or a==1)
            if '--report' in sys.argv:
                print(z,mode,n,*[round(10**6*x) for x in (s,t,p[1,1],p[0,1],p[0,0],a,b,d)])
    low,high=cases[43,'low'],cases[43,'high']
    assert low[0]==[10,8,6,1,9,20,8,8,27,10]
    assert high[0]==[10,10,*low[0][2:]]
    assert low[1]==high[1] and low[6]==high[6]
    for row,n,values in ((low,61,[53148,37489,871874,925022,835155]),
                         (high,63,[53353,37284,872078,925431,835155])):
        assert row[3]==n
        p=row[4]
        assert [round(t*10**6) for t in (p[1,1],p[0,1],p[0,0],row[5],row[6])]==values
        assert group(p)==48
    svg=Path(__file__).resolve().parents[1]/'Figures'/'partners.svg'
    if '--write' in sys.argv:
        svg.write_text(figure(low,high))
    assert svg.read_text()==figure(low,high)
    print('PASS | 18 price laws, both ties at thirteen, 2 x 720 permutations, 48 symmetries each')


if __name__=='__main__':
    main()
