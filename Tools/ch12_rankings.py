"""Generate Figure 12.3a from the two exact eight-step rankings."""
from math import log
import sys
import ch12_plate as plate
from ch04_geometry import ROOT, navy, teal, gold, grey, paper, pale, mint, sand, label, center, text, line, rect, dot
sys.path.insert(0,str(ROOT/'Certificates'))
from ch12_records import bridge


def plot():
    counts,weights=bridge()
    costs=[log(v) for v in weights]
    plate.head('3a','Which reading wins at the second step?',
               'Each path has two plus signs in eight steps. All 28 paths end at −4.',
               'Zero plus signs before the cut gives 15 paths, the most. One gives 12 paths and the lowest action. '
               'Two gives just one path. The count and action select different intermediate readings.')
    label(44,176,'FIRST TWO STEPS',navy)
    label(309,176,'NUMBER OF PATHS',teal)
    label(644,176,'ACTION IN NATS',gold)
    text(309,202,'Higher is more frequent',16,grey)
    text(644,202,'Lower costs less',16,grey)
    for i,seq in enumerate(['− −','+ −   or   − +','+ +']):
        y=248+79*i
        center(112,y+5,seq,20,navy,600)
        text(192,y+5,['sum −2','sum 0','sum 2'][i],17,grey)
        for start,val,unit,shade,bg,highlight,number in [
            (309,counts[i],14,teal,mint,i==0,str(counts[i])),
            (644,costs[i],40,gold,sand,i==1,f'{costs[i]:.3f}')]:
            w=val*unit
            rect(start,y-17,round(w,3),34,shade if highlight else bg,3)
            line(round(start+w,3),y-17,round(start+w,3),y+17,shade,2)
            text(round(start+w+11,3),y+7,number,20,shade if highlight else navy,700 if highlight else 500)
        line(42,y+38,957,y+38)
    dot(315,472,5,teal)
    text(330,478,'15 of 28 paths',17,teal,600)
    dot(650,472,5,gold)
    text(665,478,'Minimum at a sum of zero',17,gold,600)
    plate.finish('The straight line has height −1 at step two. The two nearest attainable heights are −2 and 0.')
    plate.verify()


if __name__=='__main__':
    plot()
    print('PASS | Figure 12.3a, exact bridge rankings')
