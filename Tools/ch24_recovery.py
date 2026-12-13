"""Parity cube and least polynomial at three CRT clocks."""
from collections import Counter
from ch24_plate import head, finish, verify
from ch04_geometry import (paper, navy, grey, rule, teal, mint, gold, sand, blue,
                           pale, rect, text, line, dot, center, require)


def cube():
    head(1,'Eight sites hidden from all two-clock readings',
         'Use the clocks 5, 7 and 11. The two populations each put a quarter of their mass at four sites.',
         'The eight subset sums of 77, 55 and 35 have alternating signs. The two rows differ by 35,'
         ' and vertically paired entries have equal residue modulo 35 and opposite sign.')
    signed = Counter()
    codes = [(0,0),(1,0),(1,1),(0,1)]
    for i,(a,b) in enumerate(codes):
        x = 151+232*i
        v = 77*a+55*b
        center(x,169,('0','77','77 + 55','55')[i],19,navy,650)
        line(x,239,x,353,blue,2)
        for t in (0,1):
            val=v+35*t
            positive=(a+b+t)%2==0
            c,bg=(teal,mint) if positive else (gold,sand)
            signed[val]=1 if positive else -1
            y=188+158*t
            rect(x-89,y,178,70,bg,8)
            center(x,y+44,val,30,c,700)
            dot(x-63,y+35,5,c)
        rect(x-72,283,144,36,pale,6)
        center(x,307,f'{v%35} mod 35',18,blue,640)
    require(sorted(x for x in signed if signed[x]>0)==[0,90,112,132])
    require(sorted(x for x in signed if signed[x]<0)==[35,55,77,167])
    for q in (35,55,77):
        require(all(sum(s for x,s in signed.items() if x%q==r)==0 for r in range(q)))
    for x,c,t in [(91,teal,'Even number of increments'),(530,gold,'Odd number of increments')]:
        dot(x,459,7,c)
        text(x+17,466,t,19,c,660)
    finish('Adding 35 changes only the clock modulo 11. The other two clocks report the same pair on each vertical line.')


def polynomial():
    # The numerator divided by the denominator gives the lcm up to sign.
    coeff=[1]+[0]*145
    for d in (1,35,55,77):
        for i in range(145,d-1,-1):
            coeff[i]-=coeff[i-d]
    for d in (5,7,11):
        for i in range(d,146):
            coeff[i]+=coeff[i-d]
    coeff=[-x for x in coeff]
    require(coeff[-1]==1 and Counter(coeff)==Counter({0:92,1:27,-1:27}))
    return {i:x for i,x in enumerate(coeff) if x}


def spans():
    head(2,'Saving 22 positions by using more sites',
         'Both signed populations vanish when read modulo 35, 55 or 77. All positions share the same scale.',
         'Upper histogram shows 27 positive and 27 negative monic polynomial coefficients, spanning 145 units.'
         ' Lower histogram shows four of each parity, spanning 167 units. Bars show signed unit coefficients.')
    series=[polynomial(),{0:1,35:-1,55:-1,77:-1,90:1,112:1,132:1,167:-1}]
    scale=lambda n:61+5.25*n
    for j,seq in enumerate(series):
        y=237+160*j
        for q in (35,55,77):
            require(all(sum(s for x,s in seq.items() if x%q==r)==0 for r in range(q)))
        top=max(seq)
        label=['LEAST COMMON MULTIPLE','EIGHT-SITE CUBE'][j]
        text(45,y-69,label,14,navy,700,sp=1)
        text(959,y-69,f'{len(seq)} sites     ·     span {top}',18,navy,650,'end')
        line(scale(0),y,scale(167),y,rule,2)
        for i,c in seq.items():
            x=scale(i)
            rect(x-2,y-36 if c>0 else y+1,4,35,teal if c>0 else gold,1)
        for a in ((0,35,55,77,110,145) if j==0 else sorted(seq)):
            center(scale(a),y+59,a,15,grey,600)
        text(40,y-13,'+',18,teal,700)
        text(40,y+26,'−',18,gold,700)
        line(scale(top),y-47,scale(top),y+39,blue,1,'3 4')
    line(scale(145),475,scale(167),475,blue,2)
    for k in (145,167):
        line(scale(k),467,scale(k),483,blue,2)
    rect(scale(156)-16,464,32,21,paper)
    center(scale(156),480,'22',15,blue,650)
    finish('Every coloured bar has absolute coefficient one. Divide by 27 in the upper row and by 4 in the lower row.')


if __name__ == '__main__':
    cube()
    spans()
    verify()
    print('PASS CH24 recovery figures | 24.1 and 24.2')
