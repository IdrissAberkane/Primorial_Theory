"""CH14.3 and CH14.4. Compute both spin totals and complete CDF traces."""
from collections import Counter
from fractions import Fraction as F
from ch14_plate import head, finish, verify
from ch04_geometry import (paper, teal, grey, navy, pale, mint, blue, gold,
                            sand, rule, rect, text, center, line, require, dot)


def signed(v):
    return '0' if not v else ('+' if v>0 else '−')+str(abs(v))


def lattice():
    head(3,'Two sums through a prime square',
         'Each coloured cell gives the spin at one integer n and one odd prime q with q² ≤ n.',
         'Ten integers from 45 through 54. The 7-clock starts at 49. The prime totals are 0, 0 and 1.')
    signs = {1:(mint,teal), 0:(pale,blue), -1:(sand,gold)}
    by_n = Counter()
    abs_spin = 0
    count = 0
    center(62,171,'q',17,grey,600)
    center(850,171,'spin',17,grey,600)
    center(929,171,'cap',17,grey,600)
    for k,n in enumerate(range(45,55)):
        center(129+68*k,171,n,16,navy,600)
    for i, q in enumerate((7,5,3)):
        y = 206+53*i
        center(62,y+7,q,20,navy,700)
        vals = []
        for k,n in enumerate(range(45,55)):
            x = 129+68*k
            if n < q*q:
                continue
            t = (1 if n%q else 0)-2*(2*(n%q)>q)
            by_n[n] += t
            vals.append(t)
            c,fg = signs[t]
            rect(x-31,y-23,62,46,c,6)
            center(x,y+7,signed(t),20,fg,650)
        count += len(vals)
        r = len(vals)%q
        cost = min(r,q-r)
        abs_spin += cost
        center(850,y+7,signed(sum(vals)),19,navy,700)
        center(929,y+7,cost,19,grey,500)
    require(sum(by_n.values())==1 and count == 26 and abs_spin == 2)
    center(227,212,'7² first enters at n = 49',16,grey,500)
    line(367,183,367,229,blue,3)
    line(799,151,799,394)
    line(40,350,958,350)
    center(62,381,'spin',16,grey,600)
    for k,n in enumerate(range(45,55)):
        center(129+68*k,381,signed(by_n[n]),19,navy,700)
    rect(815,359,72,33,navy,5)
    center(850,382,signed(sum(by_n.values())),19,paper,700)
    center(929,381,abs_spin,19,grey,600)
    rect(40,413,920,66,'#EEF3F4',6)
    text(58,440,'Integer runs on the 3-, 5- and 7-clocks have lengths 10, 10 and 6.',17,navy,600)
    text(58,464,'The caps use the shorter distance from each length to a multiple of its prime.',16,grey)
    finish('The two sums give Γ = 1. Changing to q² < n removes a blue zero and lowers the mass from 26 to 25.')


def traces():
    head(4,'Where can both clocks attain their bounds?',
         'The vertical range of the centred count  10 F(t) − 10 t  is the unnormalised sector discrepancy.',
         'The extra ticks on clocks 3 and 5 coincide at zero on the left. Moving one extra tick to 1/5 cuts the range from 4 to 3.')
    for k,colour in enumerate((teal,gold)):
        left = 78+474*k
        center(left+193,169,['Both extra ticks at 0','Extra ticks at 0 and 1/5'][k],19,navy,650)
        freq = Counter(F(n%q,q) for q,start in ((3,30),(5,30+k)) for n in range(start,start+q+1))
        def X(t):
            return round(float(left+392*t),3)
        def Y(v):
            return round(float(396-47*v),3)
        for i in range(5):
            line(X(0),Y(i),X(1),Y(i),rule)
            center(left-21,Y(i)+5,i,14,grey)
        for t in (F(i,5) for i in range(6)):
            center(X(t),419,str(t),14,grey)
            line(X(t),397,X(t),402,grey)
        last = mass = 0
        high = low = 0
        for t in sorted(freq):
            v = mass-10*t
            low = min(low,v)
            line(X(last),Y(mass-10*last),X(t),Y(v),colour,2.7)
            mass += freq[t]
            high = max(high,mass-10*t)
            line(X(t),Y(v),X(t),Y(mass-10*t),colour,1.8,'3 3')
            dot(X(t),Y(v),3.7,colour)
            dot(X(t),Y(mass-10*t),4.3,colour)
            dot(X(t),Y(mass-10*t),2.4,paper)
            last = t
        require(mass==10 and high-low==4-k)
        line(X(last),Y(mass-10*last),X(1),Y(0),colour,2.7)
        dot(X(1),Y(0),3.7,colour)
        rect(left-11,440,417,39,[mint,sand][k],6)
        center(left+197,466,['Range 4     ·     bound 4','Range 3     ·     bound 4'][k],18,colour,650)
    line(511,150,511,482)
    finish('Filled dots give the count below t. Open dots include the jump. Dashed lines connect the two limits.')


if __name__ == '__main__':
    lattice()
    traces()
    verify()
