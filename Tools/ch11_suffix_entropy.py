"""CH11.THM010. Reconstruct Figure 11.20 and test the finite information law."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import ch11_plate as plate
from ch04_geometry import text, right, center, label, line, rect, teal, blue, gold, violet, navy, grey, paper, require


def read_block(x):
    v = 0
    while x % 8 == 5:
        v += 1
        x = (x-1)//4
    if x % 4 == 3:
        return 2*v, (3*x+1)//2
    require(x % 8 == 1)
    return 2*v+1, (3*x+1)//4


def check():
    # Complete odd intervals, independent of the existence of a reached tree.
    # Record the output trits before stripping the last k horizontal blocks.
    for sign, k, m, q, M in product((-1,1), (1,2,3), (2,3,4), (1,3,9), (1,2)):
        size = q*2**(k*m)
        counts = Counter()
        for i in range(size*M):
            x = sign*(2*(size*M+i)+1)
            b = x % q
            ds = []
            for _ in range(k):
                h, x = read_block(x)
                ds.append(h)
            counts[tuple(reversed(ds)),b,i//size] += 1
        for ds,b,j in product(product(range(m),repeat=k),range(q),range(M)):
            require(counts[ds,b,j] == 2**(k*m-k-sum(ds)))
        if k == 1:
            for b,j in product(range(q), range(M)):
                require(sum(c for ((d,),r,t),c in counts.items() if d >= m and r == b and t == j) == 1)
    for m in range(65):
        s = sum((h+1)*F(1,2**(h+1)) for h in range(m))
        require(s+F(m,2**m) == 2*(1-F(1,2**m)))


def diagram():
    plate.head(20,'Two bits in the last horizontal block',
               'Under the band Haar hypothesis, each new observation splits the unresolved share in half.',
               'Nested strips for A, C and AV. The unresolved tail falls from one half to one eighth. '
               'Entropy rises from one bit to seven quarters of a bit, approaching two.')
    label(40,175,'CUTOFF')
    label(138,175,'SHARE OF ENDPOINTS')
    right(956,175,'BITS',14,teal,700)
    for m in range(1,4):
        y = 197+69*(m-1)
        text(40,y+31,'m = '+str(m),18,navy,600)
        x = 138
        for h in range(m+1):
            tail = h == m
            den = 2**(m if tail else h+1)
            width = 704//den
            rect(x,y,width-2,49,(teal,blue,gold)[h] if not tail else violet,4)
            cell = ('≥ '+str(m) if tail else ['A','C','AV'][h])+'   1/'+str(den)
            center(x+(width-2)/2,y+31,cell,16,paper,600)
            x += width
        require(x == 842)
        right(955,y+32,str(2*(1-F(1,2**m))),23,navy,600)
    line(40,407,960,407)
    text(40,441,'A',18,teal,700)
    text(65,441,'no wait',18,grey)
    text(196,441,'C',18,blue,700)
    text(222,441,'no wait',18,grey)
    text(357,441,'AV',18,gold,700)
    text(395,441,'one V after A',18,grey)
    text(608,441,'≥ m',18,violet,700)
    text(659,441,'all digits at least m',18,grey)
    text(40,476,'The height slice and output residue stay fixed. Width gives probability in that cell.',17,navy)
    plate.finish('At cutoff 3, the last eighth of the population holds the final quarter bit of information.')
    plate.verify()


if __name__ == '__main__':
    check()
    diagram()
    print('Signed suffix counts, trit and size cells, 65 cutoff sums and Figure 11.20 verified.')
