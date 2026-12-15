"""Reproduce Figure 8.12a. Compare low-digit costs with full stopping trees."""
from collections import Counter
from math import comb
import sys
import ch04_geometry as g
from ch04_geometry import ROOT, navy, teal, grey, gold, mint, sand, require, center, text, line, dot, rect


def cost(r, m):
    n = 0
    while m > 0:
        if r % 2 == 0:
            n, r, m = n+1, 3*r//2, m-1
        elif m == 1:
            return n
        elif r % 4 == 1:
            n, r, m = n+1, (3*r+1)//4, m-2
        else:
            r, m = (r+1)//4, m-2
    return n


def costs(m):
    # Generate every suffix with the carrier resolution first reached
    # at the outermost inverse step. Apply it in chronological order.
    minima = [m+1]*(1 << m)
    def visit(w, bits):
        if bits < m:
            for c in 'ACV':
                visit(c+w, bits+(1 if c == 'A' else 2))
            return
        a, b = 0, 1
        for c in w:
            if c == 'A':
                a, b = 2*a, 3*b
            elif c == 'C':
                a, b = 4*a-b, 3*b
            else:
                a = 4*a-b
        r = a * pow(b,-1,1 << m) % (1 << m)
        minima[r] = min(minima[r], len(w)-w.count('V'))
    visit('',0)
    require(minima == [cost(r,m) for r in range(1 << m)])
    require(Counter(minima) == {j:comb(m,j) for j in range(m+1)})
    require(minima[0] == m)
    return minima


def witness():
    # The common initial A of PFM.L18 has already been removed.
    words = ('CVCVCCCCVA CVVACCCCCV CVCVCVAVCAA CVCVVAVCAAC '
             'CVVACCVAVCA VACAVCCCVAV CVVACVAVVAAA VACAVCCVAVC CVVAVAVCAAVA '
             'VAVAACCCCVV VACAVCVAVVAA').split()
    def row(x):
        out = []
        for w in words:
            require(len(w)-w.count('V') == 7 and 2*len(w)-w.count('A') == 19)
            y = x
            for c in w:
                if c == 'V':
                    y = 4*y+1
                else:
                    y, rem = divmod((2 if c == 'A' else 4)*y-1,3)
                    require(rem == 0)
                require(y > 1 and y % 2 == 1)
            out.append(y)
        return out
    require(row(2563) == list(range(614403,614424,2)))
    x = 1
    times = []
    for t in range(1,3*2187+1):
        x = 4*x+1
        a, rem = divmod(x-2563,4374)
        if rem == 0:
            times.append(t)
            values = row(x)
            require(values == [v+(a << 20) for v in row(2563)])
    require(times == [510,2697,4884])
    delta = [v-values[0] for v in values]
    # Lift one ternary digit at a time, then execute the whole prefix
    # and all eleven suffixes on the actual (possibly very large) odd input.
    for ell,first in enumerate([510,4255,19039,52798,70996,386977,713326]):
        t = 0
        for h in range(1,8+ell):
            p = 3**h
            t, = [a for a in range(t,p,p//3)
                  if ((2**ell)*((pow(4,a+1,6*p)+2)//6)-1282*3**ell) % p == 0]
        require(t == first)
        y = (4**(t+1)-1)//3
        for _ in range(ell):
            y, rem = divmod(2*y-1,3)
            require(rem == 0 and y > 1)
        a, rem = divmod(y-2563,4374)
        require(rem == 0 and row(y) == [v+(a << 20) for v in row(2563)])
    return delta


def plate():
    for m in range(13):
        costs(m)
    digits = costs(4)
    delta = witness()
    g.s = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="560" viewBox="0 0 1000 560" role="img" aria-labelledby="p8d-title p8d-desc">',
           '<title id="p8d-title">Which gaps can persist?</title>',
           '<desc id="p8d-desc">At depth two, eleven of sixteen residue classes recur. At depth seven, a separate construction gives eleven actual consecutive odds at each launch time 510 plus a multiple of 2187.</desc>',
           '<g font-family="Helvetica Neue, Arial, sans-serif">']
    rect(0,0,1000,560,g.paper)
    text(40,34,'PRIMORIAL THEORY     /     BOOK III',13,teal,700,sp=1.6)
    text(960,34,'CHAPTER 08      ·      FIG. 8.12a',13,grey,600,'end',1)
    text(40,80,'Which gaps can persist?',34,navy,700)
    text(40,112,'Four low bits give a test for recurrence. An explicit family of words gives actual neighbours.',18,grey)
    line(40,133,960,133)
    g.label(40,172,'DEPTH 2     /     RESIDUES OF  u  MODULO 16')
    g.right(953,172,'11 recur',17,teal,600)
    text(40,217,'Residue',17,grey)
    text(40,262,'Least cost',17,navy,600)
    for r,d in enumerate(digits):
        x = 173+50*r
        center(x,217,r,17,grey)
        rect(x-22,231,44,45,mint if d <= 2 else sand,4)
        center(x,261,d,21,teal if d <= 2 else gold,700)
    text(40,308,'Orange cells need at least three horizontal letters once the initial range has passed.',17,gold)
    line(40,332,960,332)
    g.label(40,368,'DEPTH 7     /     ODD ENDPOINTS RELATIVE TO THE FIRST')
    g.right(953,368,'10 gaps of two',17,teal,600)
    line(70,419,930,419,teal,3)
    for v in delta:
        x = 70+43*v
        dot(x,419,9,teal)
        center(x,459,v,19,navy,600)
    line(40,498,960,498)
    text(40,534,'Every 2,187 extra initial V steps translate the entire row together.',18,navy,600)
    return '\n'.join(g.s+['</g>','</svg>'])+'\n'


if __name__ == '__main__':
    data = plate()
    path = ROOT/'Figures/Original/CH08-12a.svg'
    if '--write' in sys.argv:
        path.write_text(data,encoding='utf-8')
    require(path.read_text(encoding='utf-8') == data)
    print('PASS | Figure 8.12a | all 8191 low digit classes through m=12, eleven odd endpoints at waits 510, 2697 and 4884 and first waits at depths 7 to 13')
