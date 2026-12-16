"""Generate Figure 17.6a from the three masks and their integer charges."""
import sys
from math import isqrt
import ch17_plate as plate
from ch04_geometry import ROOT, navy, teal, grey, gold, blue, mint, sand, pale, center, text, line, rect
sys.path.insert(0,str(ROOT/'Certificates'))
from ch17_corners import plate as cuts


def plot():
    plate.head('6a','What a cut leaves behind',
               'Each square has one vote. Its digit gives the sum of its coordinates modulo three.',
               'Removing the top row leaves equal counts. A missing corner leaves 3, 2, 3. '
               'Removing all twos leaves 3, 3, 0. Crosses mark the removed squares.')
    for i,(g,n,f) in enumerate(cuts()):
        x=188+312*i
        center(x,172,('Remove one row','Remove one corner','Remove one colour')[i],20,navy,650)
        for (u,v),keep in g.items():
            xx=x+(u-1)*60
            yy=282+(1-v)*60
            r=(u+v)%3
            colour,tint=((teal,mint),(blue,pale),(gold,sand))[r]
            rect(xx-28,yy-28,56,56,tint if keep else '#E9ECEC',5)
            if keep:
                center(xx,yy+8,r,24,colour,650)
            else:
                for a in (1,-1):
                    line(xx-9,yy-9*a,xx+9,yy+9*a,'#8E999D',2)
        center(x,408,'Counts     '+'  ·  '.join(map(str,n)),18,navy,550)
        fg,bg=((teal,mint),(blue,pale),(gold,sand))[i]
        rect(x-122,428,244,44,bg,5)
        center(x,456,'Charge magnitude    '+str(isqrt(f)),17,fg,650)
    plate.finish('Both outer cuts keep six squares. One keeps every colour equally often. The other removes all twos.')
    plate.files['CH17-06a.svg']=plate.files.pop('CH17-6a.svg')
    plate.verify()


if __name__ == '__main__':
    plot()
    print('PASS | Figure 17.6a. Three masked ternary boxes.')
