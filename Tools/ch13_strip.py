"""Reproduce the two legal-transport plates in Chapter 13."""
import sys
from math import gcd
from ch13_plate import head, finish, verify, ROOT
from ch04_geometry import (paper, teal, grey, navy, pale, mint, blue, gold,
                            sand, rule, violet, lilac, rect, text, center, line,
                            require, right, arrow)
sys.path.insert(0,str(ROOT/'Certificates'))
from ch13_strip import example,power_example,energy


def conductors():
    res,both=example()
    head(9,'The same four layers on two legal strips',
         'The change of carrier sends 3 + 6t to 1 + 3t. Both sides track the same six values of t modulo 6.',
         'Each row groups character energies with the same residual conductor. '
         'Dividing the input totals by six and the output totals by three gives 1, 1/9, 2/3 and 2/9.')
    for x,label in ((42,'INPUT   ·   MOD 36'),(413,'RESIDUAL'),(601,'OUTPUT   ·   MOD 18')):
        text(x,164,label,15,teal,700,sp=1)
    for x in (45,604):
        text(x,190,'Conductors',15,grey,600)
        right(x+338,190,'Sum',15,grey,600)
    center(490,190,'Order  ·  Energy',15,grey,600)
    for i,((e,E),(color,shade)) in enumerate(zip(res.items(),[(navy,pale),(gold,sand),(teal,mint),(violet,lilac)])):
        y=207+i*61
        rect(410,y,160,50,shade,5)
        center(450,y+32,e,20,color,700)
        line(486,y+10,486,y+40,color,1)
        center(528,y+32,str(E),20,color,700)
        for x,P,data in ((45,6,both[0]),(604,3,both[1])):
            cells={d:z for d,z in data.items() if d//gcd(d,P)==e}
            require(sum(cells.values())==P*E)
            text(x,y+18,',  '.join(map(str,cells)),16,navy,600)
            right(x+338,y+18,str(P*E),17,color,700)
            rect(x,y+29,330,12,shade,2)
            offset=x
            for z in cells.values():
                width=float(z)*55
                rect(offset,y+29,width,12,color)
                if offset!=x:
                    line(offset,y+29,offset,y+41,paper,1.3)
                offset+=width
    for x,val in ((212,'12  ÷  6  =  2'),(490,'2'),(776,'6  ÷  3  =  2')):
        center(x,475,val,19,navy,700)
    finish('Bars use one energy scale. White seams separate the conductors contributing to each row.')


def power():
    f,rows,g,end=power_example()
    head(10,'An imbalance can grow before it disappears',
         'Three selected waits per X at modulus 27. The second update groups the inputs into three sets of four.',
         'The three groups contribute zero, four and eight launches per target. The input energy '
         '8/27 rises to 2/3 in round two. In round three all 27 cells have 12 launches and the energy is zero.')
    x0=166
    w=28.7
    text(41,163,'AFTER TWO UPDATES',15,teal,700,sp=1)
    right(944,163,'Each sum fills nine destinations',16,grey,500)
    for j,(row,(col,bg)) in enumerate(zip(rows,[(gold,sand),(blue,pale),(teal,mint)])):
        y=181+48*j
        for i,k in enumerate(sorted(row)):
            x=40+i*57
            rect(x,y,49,38,bg,4)
            center(x+24.5,y+26,k,19,col,700)
        arrow(273,y+19,315,col)
        text(335,y+26,f'4 × {f[row[0]]}  =  {g[j]}',19,navy,700)
        text(518,y+26,'to residues',17,grey,500)
        text(624,y+26,'  '.join(map(str,range(j,27,3))),17,col,600)
    line(40,327,960,327)
    for i in range(27):
        center(x0+w*(i+0.5),350,i,13,grey,600)
    text(40,350,'Residue',14,grey,600)
    colors={0:(gold,sand),1:(blue,pale),2:(teal,mint)}
    for j,(v,label) in enumerate(((f,'Initial'),(g,'Round 2'),(end,'Round 3'))):
        y=360+33*j
        text(40,y+20,label,16,navy,600)
        for i,x in enumerate(v):
            col,bg=colors[x//4 if j==1 else x] if j<2 else (navy,lilac)
            if j==0 and not any(i in row for row in rows):
                col,bg=grey,'#E7EBEB'
            rect(x0+i*w+1,y,w-2,27,bg,2)
            center(x0+w*(i+0.5),y+19,x,15,col,600)
    text(40,482,'Grey cells lie outside the legal two-letter classes. The three lower rows show counts.',15,grey,500)
    require(str(energy(f))=='8/27' and str(energy(g))=='2/3' and str(energy(end))=='0')
    finish('After normalization the energy grows by 9/4, from 8/27 to 2/3. The third update gives exact Haar.')


if __name__ == '__main__':
    conductors()
    power()
    verify()
    print('PASS | four residual conductors and three counts at 27 destinations before exact balance')
