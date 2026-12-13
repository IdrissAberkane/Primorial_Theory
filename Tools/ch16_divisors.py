"""Gcd layers modulo fifteen and exact distances on primorials."""
from fractions import Fraction
from itertools import product
from math import gcd, prod
from collections import Counter
from ch16_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, pale, mint, blue, paper, violet, lilac, gold, sand


def layers():
    head(11, 'Three binary choices cover all eight units',
         'Each column fixes a divisor of 2 × 19 × 29. Each row multiplies it by a divisor of 15, then reduces modulo 15.',
         'The four rows contain eight, four, two and one distinct residues. Each unit occurs once, each nonzero multiple of three twice, each nonzero multiple of five four times and zero eight times.')
    U = [prod([a,b,c]) for c,b,a in product((1,29),(1,19),(1,2))]
    require([u%15 for u in U] == [1,2,4,8,14,13,11,7])
    text(44, 168, 'Factor', 16, grey, 600)
    for i, u in enumerate(U):
        center(166+84*i, 168, u, 16, grey, 600)
    center(886, 168, 'Cells × visits', 16, grey, 600)
    for j, (d, fg, bg) in enumerate([(1,teal,mint),(3,blue,pale),(5,violet,lilac),(15,gold,sand)]):
        y = 206+69*j
        center(71, y+7, '× '+str(d), 21, fg, 700)
        H = Counter()
        for i,u in enumerate(U):
            x = 166+84*i
            r = (u*d)%15
            require(gcd(r,15)==d)
            H[r]+=1
            rect(x-37,y-24,74,50,bg,6)
            center(x,y+8,r,23,fg,700)
        require(len(H)==8//(2**j) and set(H.values())=={2**j})
        center(886, y+8, f'{len(H)} × {2**j}',22,fg,700)
    finish('All 15 residues occur. The 32 divisors attain the least possible size of a covering divisor interval.')


def floors():
    head(12, 'Every cell is hit, yet the best TV tends to one',
         'Minimum distance to uniform residues among complete divisor intervals covering the primorial through p.',
         'Sixteen bars show the sharp lower bound. It rises from zero for p equal to two, to 30 percent at five and above 97 percent at 53.')
    A, Q = [1], 1
    for v in range(0,101,25):
        y = 431-2.55*v
        line(95,y,960,y)
        text(82,y+5,f'{v}%',14,grey,500,'end')
    for i,p in enumerate((2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53)):
        Q *= p
        A += [t*(p-1) for t in A]
        require(sum(A)==Q)
        f = Fraction(sum(max(0,Q-len(A)*t) for t in A),Q*len(A))
        if p==5:
            require(f==Fraction(3,10))
        x = 122+54*i
        h = float(round(255*f,3))
        color = teal if p in (5,53) else blue
        rect(x-18,431-h,36,h,color,3)
        center(x,421-h, f'{100*float(f):.1f}',14,color,700)
        center(x,460,p,16,navy,600)
    center(70,460,'p',17,navy,700)
    finish('At the optimum each new prime divides half the divisors. Among all residues it divides a fraction 1/p.')


if __name__ == '__main__':
    layers()
    floors()
    verify()
