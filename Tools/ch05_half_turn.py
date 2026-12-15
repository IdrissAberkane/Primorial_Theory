"""Figure 5.13 and exact finite comparisons for ARC.S07.06, CH05.PROP003."""
from fractions import Fraction as F
import sys
import ch05_rows as rows
from ch04_geometry import ROOT, navy, teal, blue, gold, grey, mint, pale, label, center, text, line, rect, require


def excess(c, count):
    """Enclose the excess by direct preimage lengths and a telescoping tail."""
    require(c >= 1)
    s = F(0)
    for j in range(count):
        z = c+j
        first = c/z - c/(z+F(1,2))
        whole = c/z - c/(z+1)
        gain = first-whole/2
        drop = 1/z**2 - 1/(z+1)**2
        require(gain == c/8*(1-1/(2*z+1)**2)*drop)
        require(c/9*drop <= gain < c/8*drop)
        s += gain
    require(c/9*(1/c**2-1/(c+count)**2) <= s <= c/8*(1/c**2-1/(c+count)**2))
    return s+c/(9*(c+count)**2), s+c/(8*(c+count)**2)


def plate():
    cases=[F(1),F(3,2),F(2),F(4)]
    values=[]
    for c in cases:
        lo,hi=excess(c,512)
        pc=round(10000*(F(1,2)+lo))
        require(pc == round(10000*(F(1,2)+hi)))
        require(1/(9*c)<lo<=hi<1/(8*c))
        values.append(pc)
    rows.head(13, 'A semicircle that always has an excess',
              'Use primes through p as n/p tends to c. Begin the first half-turn at the fractional part of c.',
              'In the limiting law each first semicircle has more than half the mass. '
              'The orange segment measures the excess over one half. '+
              ' '.join(f'At c = {c} the share is {pc/100:.2f} percent.' for c,pc in zip(cases,values)))
    left,width=174,644
    mid=left+width//2
    label(45,170,'RATIO  c',navy)
    center(left+width/4,170,'FIRST HALF',15,teal,700)
    center(left+width*.79,170,'SECOND HALF',15,blue,700)
    label(842,170,'FIRST SHARE',navy)
    for i,(c,pc) in enumerate(zip(cases,values)):
        y=193+66*i
        stop=round(left+width*pc/10000,3)
        text(45,y+25,str(c),22,navy,600)
        rect(left,y,width/2,36,mint)
        rect(mid,y,round(stop-mid,3),36,gold)
        rect(stop,y,round(left+width-stop,3),36,pale)
        line(stop,y,stop,y+36,navy,1.5)
        text(852,y+25,f'{pc/100:.2f}%',21,navy,600)
    line(mid,182,mid,436,grey,1.25,'4 4')
    for r in range(5):
        x=left+r*width/4
        line(x,437,x,444,grey,1.4)
        center(x,467,str(25*r)+'%',16,grey)
    rows.finish('The orange excess lies strictly between 1/(9c) and 1/(8c). The starting angle changes with c.')
    return rows.files['CH05-13.svg'],values


if __name__ == '__main__':
    data,values=plate()
    path=ROOT/'Figures/Original/CH05-13.svg'
    if '--write' in sys.argv:
        path.write_text(data,encoding='utf-8')
    require(path.read_text(encoding='utf-8') == data)
    print('PASS | Figure 5.13 | 2048 exact preimage checks, certified shares in basis points',values)
