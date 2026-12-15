"""Generate Figure 15.16a from the signed paired bounds, rounded outwards."""
import sys
import ch15_plate as plate
from ch04_geometry import ROOT, navy, teal, grey, paper, pale, mint, sand, gold, label, center, text, line, rect, dot
sys.path.insert(0,str(ROOT/'Certificates'))
from ch15_paired import comparisons, ceiling, H0, CAP, EPS


def plot():
    costs = [(ceiling(a*CAP*10**6/H0),ceiling(b*CAP*10**6/H0)) for a,b in comparisons()[:6]]
    assert costs == [(2769,2769),(5053,3356),(1536,1536),(2587,2587),(4920,3858),(1475,1475)]
    plate.head('16a','Two tests need the nesting inequality',
               'Signed costs per million units of full mass. Combine each pair of rails before taking the positive part.',
               'All six sufficient tests are below 3,900 per million. The A deficit falls from 5,053 to 3,356 '
               'and the C excess from 4,920 to 3,858 when nesting is included.')
    left=196
    def pos(v):
        return round(left+v*0.112,2)
    cut=pos(int(EPS*10**6))
    label(44,173,'TEST',navy)
    label(left,173,'COST PER MILLION',navy)
    center(cut,173,'3,900',17,teal,700)
    center(829,173,'Paired',16,grey,600)
    center(925,173,'Nested',16,teal,600)
    for i,((a,b),name) in enumerate(zip(costs,['A excess','A deficit','B excess','B deficit','C excess','C deficit'])):
        y=207+i*43
        line(43,y+21,959,y+21)
        text(45,y+6,name,18,navy,600)
        rect(left,y-8,pos(b)-left,16,teal,2)
        if a!=b:
            line(pos(b),y,pos(a),y,gold,2)
            dot(pos(a),y,5,gold)
            dot(pos(b),y,4,teal)
        center(829,y+6,f'{a:,}',18,gold if a!=b else grey,500)
        center(925,y+6,f'{b:,}',18,teal,700)
    line(cut,182,cut,446,navy,1.5,'4 4')
    dot(209,470,5,teal)
    text(223,476,'With nesting',16,teal,600)
    dot(410,470,5,gold)
    text(424,476,'Before the correction',16,gold,600)
    plate.finish('C excess comes closest to the target. Its upper cost is 3,858 per million, leaving 42 units of margin.')
    plate.verify()


if __name__ == '__main__':
    plot()
    print('PASS | Figure 15.16a. Paired and nested signed costs.')
