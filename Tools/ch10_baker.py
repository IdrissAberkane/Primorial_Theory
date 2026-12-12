"""Generate and compare Figures 10.11 and 10.12 from rational ACV packets."""
from fractions import Fraction as F

from ch04_geometry import (paper, teal, grey, navy, rect, text, line, require,
                           blue, pale, gold, sand, mint, rule, center, violet, lilac)
from ch10_plate import head, finish, verify


def right(x,y,val,size=16,c=navy,bold=500):
    text(x,y,val,size,c,bold,'end')


def heading(x,y,val,c=teal):
    text(x,y,val,14,c,700,sp=1)


def rows():
    weights = [(6 if u==0 else 0,1+3*(u==1)) for u in range(3)]
    totals = [sum(w) for w in weights]
    cells = [sum(w[i] for w in weights) for i in range(2)]
    p = [F(n,6) for n in (3,2,1)]
    Z = sum(a*t for a,t in zip(p,totals))/4
    tilted = [a*t/(4*Z) for a,t in zip(p,totals)]
    outputs = [sum(a*w[i] for a,w in zip(p,weights))/(4*Z) for i in range(2)]
    require(cells==[6,6] and Z==F(5,4) and tilted==[F(7,10),F(4,15),F(1,30)])
    require(outputs==[F(3,5),F(2,5)])
    head(11,'Which starting trits supply the output?',
         'ACV, one carrier bit. Each table entry counts quarters of a unit of transported mass.',
         'The two columns total six each. The row weights are seven, four and one quarters. '
         'They tilt the input law from three, two and one sixths to twenty-one, eight and one thirtieths.')
    heading(40,168,'JACOBIAN MASS')
    xcols = [85,192,291,403]
    for x,label in zip(xcols,('u mod 3','Even','Odd','Row sum')):
        center(x,208,label,16,grey,600)
    colours=[teal,blue,gold]
    for i,((a,b),c) in enumerate(zip(weights,colours)):
        y=220+i*58
        rect(40,y,90,50,c,5)
        center(85,y+32,i,20,paper,700)
        for x,v in zip(xcols[1:],[a,b,a+b]):
            rect(x-45,y,90,50,(lilac if x==403 else (mint if v else '#EEF2F3')),5)
            center(x,y+24,v,18,(violet if x==403 else navy),700)
            for j in range(v):
                rect(x-5*v+10*j+1,y+32,8,7,(violet if x==403 else c),1)
    line(40,404,452,404)
    center(85,434,'Total',16,grey,600)
    for x,v in zip(xcols[1:],cells+[sum(cells)]):
        center(x,435,v,19,navy,700)
    line(483,156,483,468,rule)
    heading(519,168,'DISTRIBUTION OF STARTING TRITS')
    for j,(label,vals,nums) in enumerate([('Before transport',p,[3,2,1]),
                                           ('Among transported addresses',tilted,[21,8,1])]):
        y=207+100*j
        text(520,y,label,17,navy,600)
        right(960,y,'out of '+str(sum(nums)),15,grey,500)
        x=520
        for i,(v,num) in enumerate(zip(vals,nums)):
            w=float(438*v)
            rect(round(x,3),y+13,round(w-1.5,3),41,colours[i],0)
            center(round(x+w/2-1,3),y+40,num,16 if i!=2 or j==0 else 13,paper,700)
            x+=w
    heading(519,405,'OUTPUT AFTER NORMALIZATION')
    for i,(v,label,c,bg) in enumerate(zip(outputs,['EVEN','ODD'],[teal,violet],[mint,lilac])):
        x=520+224*i
        rect(x,417,214,44,bg,5)
        text(x+15,445,label,15,c,700)
        right(x+196,446,v,20,c,700)
    finish('Column totals agree. Each input with trit 0 supplies seven times the mass of one with trit 2.')


def transfer():
    # Chronological stopping words for two bits, all calculations in u.
    def branches(u):
        yield (4*u-1)%12,F(1,4),'V'
        if u%3==1:
            yield ((4*u-1)//3)%12,F(3,4),'C'
        for a,w,label in ((2*u,F(3,2),'A'),(4*u-1,F(3,4),'C'),(12*u-3,F(1,4),'V')):
            if a%9==0:
                yield (2*a//9)%12,w*F(3,2),label+'A'
    f=[F(1)]*27
    f[0],f[9]=F(3,2),F(1,2)
    output=[[F(0)]*3 for _ in range(4)]
    labels=[set() for _ in range(4)]
    for u,v in enumerate(f):
        for y,j,w in branches(u):
            output[y%4][y%3] += v*j*F(12,27)
            labels[y%4].add(w)
    require(output==[[F(3,2),F(1,2),1]]+[[1]*3]*3)
    require(labels==[{'AA'},{'C'},{'CA','VA'},{'V'}])
    require(F(len(f),len(output)*3)==F(9,4))
    head(12,'The same discrepancy in fewer cells',
         'Two bits and one residual trit. Each square shows its probability divided by the Haar share.',
         'A density of three halves at input zero and one half at nine survives through AA. '
         'The changes affect two of twelve output cells instead of two of twenty-seven inputs.')
    heading(40,168,'INPUT   /   27 CELLS')
    heading(600,168,'OUTPUT   /   12 CELLS')
    line(566,152,566,470)
    def cell(x,y,d):
        c,bg={F(1):(grey,'#EAF0F0'),F(3,2):(paper,teal),F(1,2):(paper,gold)}[d]
        rect(x,y,45,38,bg,4)
        center(x+22.5,y+25,d,16,c,700 if d!=1 else 500)
    for j in range(9):
        center(112+50*j,213,j,15,grey,600)
    for i in range(3):
        right(77,249+43*i,('0+','9+','18+')[i],14,grey,600)
        for j in range(9):
            cell(90+50*j,224+43*i,f[9*i+j])
    text(40,383,'Read u by adding the row and column labels.',15,grey)
    text(40,411,'Each column still has mean density one.',16,navy,600)
    for j in range(3):
        center(687+50*j,213,j,15,grey,600)
    center(621,213,'Bit pair',15,grey,600)
    center(890,213,'Leaves',15,grey,600)
    for i,row in enumerate(output):
        center(621,249+43*i,format(i,'02b'),16,navy,600)
        for j,d in enumerate(row):
            cell(665+50*j,224+43*i,d)
        center(890,249+43*i,' + '.join(sorted(labels[i])),16,teal if i==0 else grey,700)
    for x,w,label,val in [(40,495,'Input deficit','h(1/2) / 27'),(599,360,'Output deficit','h(1/2) / 12')]:
        rect(x,430,w,43,pale,6)
        text(x+16,457,label,16,blue,600)
        right(x+w-16,458,val,18,blue,700)
    finish('Contrast stays at 3. The two changed cells raise the relative entropy by a factor of 27 / 12 = 9 / 4.')


if __name__ == '__main__':
    rows()
    transfer()
    verify()
    print('PASS | ACV input tilt and two-bit deficit, 27 densities and 12 output cells')
