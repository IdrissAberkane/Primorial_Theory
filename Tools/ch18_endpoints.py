"""Generate Chapter 18.3–4 directly from the column primitives and signed cuts."""
from ch18_plate import head, finish, verify, text, line, require, navy, teal, grey
from ch04_geometry import center, blue, mint, pale, rect, dot, right, gold, sand, rule, paper

PRIMES = (3, 5, 7, 11, 13, 17, 19)


def signed(v):
    return str(v) if not v else f'{v:+d}'.replace('-', '−')


def spin(n, q):
    return 0 if n % q == 0 else (1 if 2*(n % q) < q else -1)


def primitive(n, q):
    return sum(spin(t, q) for t in range(n % q))


def endpoints():
    data = [(q, primitive(400,q), primitive(465,q)) for q in PRIMES]
    diff = [b-a for q,a,b in data]
    require(diff == [sum(spin(i,q) for i in range(400,465)) for q in PRIMES])
    require(diff == [0,0,2,-1,0,-3,8])
    require(sum(a for q,a,b in data)==14 and sum(b for q,a,b in data)==20)
    head(3, 'Seven prime columns, two cuts',
         'Each column contains 400 through 464. Read its spin primitive at the entrance and just beyond the last cell.',
         'The entrance values sum to 14 and the exit values to 20. The signed changes sum to six, while their absolute values sum to fourteen.')
    for x,label in [(68,'Prime'),(625,'Entrance'),(760,'Exit'),(901,'Change')]:
        center(x,166,label,17,navy,650)
    for h in range(9):
        x=151+h*48
        center(x,166,h,15,grey,550)
        line(x,179,x,431,rule,1,'4 4')
    for j,(q,a,b) in enumerate(data):
        y=195+j*37
        center(68,y+6,q,19,navy,650)
        x1,x2=151+48*a,151+48*b
        if a==b:
            fg,bg=grey,'#EBEFF0'
            dot(x1,y,8,navy)
            dot(x1,y,4,paper)
            dot(x1,y,2,navy)
        else:
            fg,bg=(teal,mint) if b>a else (gold,sand)
            line(x1,y,x2,y,fg,3)
            dot(x1,y,7,fg)
            dot(x1,y,4,paper)
            dot(x2,y,7,fg)
        center(625,y+6,a,19,navy,550)
        center(760,y+6,b,19,navy,550)
        rect(855,y-15,92,30,bg,5)
        center(901,y+6,signed(b-a),19,fg,650)
    line(40,438,960,438)
    text(43,473,'Total',19,navy,650)
    dot(151,467,7,blue)
    dot(151,467,4,paper)
    text(167,473,'At 400',17,grey,550)
    dot(292,467,7,blue)
    text(308,473,'At 465',17,grey,550)
    for x,v in [(625,14),(760,20),(901,'+6')]:
        center(x,474,v,22,navy,700)
    finish('Adding signed changes gives 20 − 14 = 6. Adding their magnitudes would give 14.')


def variation(row):
    x=[0]+[v*q for q,v in zip(PRIMES,row)]+[0]
    return sum(abs(a-b) for a,b in zip(x,x[1:]))//2


def ragged():
    knots=(400,415,430,445)
    bands=((3,13),(7,19),(5,17))
    slabs=[[int(lo<=q<=hi) for q in PRIMES] for lo,hi in bands]
    padded=[[0]*len(PRIMES)]+slabs+[[0]*len(PRIMES)]
    cuts=[[l-r for l,r in zip(a,b)] for a,b in zip(padded,padded[1:])]
    require(sum(map(sum,slabs))==15)
    require([sum(map(abs,row)) for row in cuts]==[5,4,2,5])
    require(all(sum(col)==0 for col in zip(*cuts)))
    require([variation(row) for row in cuts]==[13,24,24,17])
    require(2*sum(map(variation,slabs))==98)
    head(4, 'Three slabs meet at two interior cuts',
         'Each slab holds 15 integers. At a cut, subtract the mask on the right from the mask on the left.',
         'Bands 3 through 13, 7 through 19 and 5 through 17 share three and four primes at the two interior cuts. This leaves 16 nonzero weights across all four cuts.')
    center(233,166,'Selected primes',20,navy,700)
    center(726,166,'Boundary weights',20,navy,700)
    line(477,150,477,478)
    for x in (63,525):
        center(x,201,'q',17,grey,600)
    for j,(lo,hi) in enumerate(zip(knots,knots[1:])):
        center(152+112*j,201,f'{lo}–{hi-1}',16,grey,600)
    for j,n in enumerate(knots):
        center(610+95*j,201,n,17,grey,600)
    for i,q in enumerate(PRIMES):
        y=226+33*i
        for x in (63,525):
            center(x,y+6,q,18,navy,650)
        for j,row in enumerate(slabs):
            x=152+112*j
            rect(x-54,y-14,108,28,pale if row[i] else '#F0F2F1',4)
            if row[i]:
                line(x-40,y,x+40,y,blue,4)
        for j,row in enumerate(cuts):
            x=610+95*j
            v=row[i]
            fg,bg=(teal,mint) if v>0 else ((gold,sand) if v<0 else (grey,'#F0F2F1'))
            rect(x-45,y-14,90,28,bg,4)
            center(x,y+6,signed(v),18 if v else 15,fg,650 if v else 400)
    line(40,447,445,447)
    line(508,447,960,447)
    text(42,476,'J',17,navy,700)
    for j,row in enumerate(slabs):
        center(152+112*j,476,variation(row),18,navy,650)
    text(508,476,'J',17,navy,700)
    for j,row in enumerate(cuts):
        center(610+95*j,476,variation(row),18,navy,650)
    finish('Each slab alone pays twice. Combining the cuts lowers the sum of J from 98 to 13 + 24 + 24 + 17 = 78.')


endpoints()
ragged()
verify()
print('PASS | Chapter 18.3–4 · signed endpoint changes and shared slab boundaries')
