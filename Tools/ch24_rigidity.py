"""Reproduce the Diophantine comparison on plates 24.7 and 24.8."""
from fractions import Fraction as F
from ch04_geometry import center, right, mint, pale, ink, blue, gold, sand, rule, dot
from ch24_plate import head, finish, verify, text, line, teal, grey, navy, rect, require, paper


def bits(x, y, b):
    for i, d in enumerate(b):
        rect(x+29*i, y-15, 26, 30, teal if d=='1' else pale, 4)
        center(x+29*i+13, y+6, d, 17, paper if d=='1' else blue, 600)


def changes(b):
    return sum(i!=j for i,j in zip(b,b[1:]))


def periods():
    head(7, 'Where the vertical letters enter the binary word',
         'Read 1 as S and 0 as G. The top rows show one full turn before each indicated suffix.',
         'The three blocks have lengths two, six and eighteen. Four legal positions of one A give eighteen, fourteen, ten and seven SG runs.')
    text(43, 163, 'SUFFIX', 14, teal, 700, sp=1)
    text(214, 163, 'PERIODIC BLOCK', 14, teal, 700, sp=1)
    center(866, 163, 'CYCLIC CHANGES', 14, teal, 700)
    for r in range(3):
        p = 3**r
        y = 189+35*r
        b = format((4**p-1)*(3*p-1)//(3*p),f'0{2*p}b')
        text(43, y+6, ('Empty','A','AA')[r], 18, navy, 600)
        bits(214,y,b)
        total = changes(b+b[:1])
        require(total==p+(-1)**r)
        center(866, y+6, f'{total} of {len(b)}', 18, navy, 600)
    line(40,286,960,286)
    text(43, 311, 'ACV ADDRESS', 14, teal, 700, sp=1)
    text(214,311,'TEN V LETTERS AND ONE A',14,teal,700,sp=1)
    center(866,311,'SG RUNS',14,teal,700)
    for j in range(4):
        y = 338+j*38
        t = 1+3*j
        x = (4**(t+1)-1)//3
        x = (2*x-1)//3
        for _ in range(10-t):
            x = 4*x+1
        b = bin(x//2)[2:]
        require(b=='111000'*j+'1'+'10'*(9-3*j))
        text(43,y+6,('V A V⁹','V⁴ A V⁶','V⁷ A V³','V¹⁰ A')[j],18,ink,600)
        bits(214,y,b)
        center(866,y+6,str(1+changes(b)),19,gold,700)
    finish('All four binary words have 19 digits. Moving a block of three V letters past A changes how the runs join.')


def rates():
    head(8,'The cost of a long wait in SG runs',
         'Count the horizontal actions still to come. One period contributes exactly the fraction shown on the left.',
         'Run densities alternate around one half. The signed differences are one half, minus one sixth, one eighteenth and so on.')
    text(44,162,'A OR C LEFT',14,teal,700,sp=1)
    center(378,162,'RUN FRACTION',14,teal,700)
    center(697,162,'EXACT',14,teal,700)
    center(867,162,'LESS ½',14,teal,700)
    for i in range(5):
        x = 166+114*i
        line(x,192,x,464,teal if i==2 else rule,1.3,'4 4')
        center(x,186,('0','¼','½','¾','1')[i],14,grey,600)
    for r in range(7):
        a = (1+F(-1,3)**r)/2
        diff = a-F(1,2)
        x = 166+456*float(a)
        y = 214+39*r
        color = teal if diff>0 else gold
        center(92,y+6,r,18,ink,600)
        line(166,y,622,y,rule,1)
        line(394,y,x,y,color,5)
        dot(x,y,6,color)
        center(697,y+6,str(a),18,navy,600)
        rect(792,y-16,150,32,mint if diff>0 else sand,5)
        center(867,y+6,('+' if diff>0 else '−')+str(abs(diff)),18,color,650)
        require(2*a*3**r==3**r+(-1)**r)
    finish('Each earlier wait has one third of the preceding influence on the run fraction, with the opposite sign.')


if __name__ == '__main__':
    periods()
    rates()
    verify()
