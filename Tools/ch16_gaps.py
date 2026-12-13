"""Recompute the visits for both Chapter 16 gap figures."""
from ch16_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, dot, pale, mint, blue, paper, violet, lilac, rule, gold, sand


def counts(starts, length, q):
    values = [(a+t) % q for a in starts for t in range(length)]
    return [values.count(i) for i in range(q)]


def seven():
    starts = [2*u+2*v for u in range(2) for v in range(2)]
    head(7, 'How many visits can a phase afford to lose?',
         'The four starts 0, 2, 2, 4 each send L visits in steps of one. Orange marks a single visit.',
         'Column dots show four starts on seven phases. At length three four phases have one visit. At length four two phases do. At length five no phase has fewer than two visits.')
    xs = [196+86*i for i in range(7)]
    text(40,181,'PHASE',14,teal,700,sp=1)
    text(40,220,'STARTS',14,teal,700,sp=1)
    for i,x in enumerate(xs):
        center(x,182,i,19,navy,700)
        m = starts.count(i)
        for j in range(m):
            dot(x+19*j-9*(m-1),215,7,teal)
    text(786,181,'SHORTFALL',14,teal,700,sp=1)
    text(786,220,'to two visits',17,grey)
    line(40,241,960,241)
    for idx,L in enumerate((3,4,5)):
        y = 287 + 75*idx
        values = counts(starts,L,7)
        text(40,y+7,f'L = {L}',22,navy,600)
        for x,n in zip(xs,values):
            fg,bg = [(gold,sand),(teal,mint),(blue,pale),(violet,lilac)][n-1]
            rect(x-36,y-25,72,50,bg,6)
            center(x,y+8,n,23,fg,700)
        missing = sum(max(0,2-v) for v in values)
        require(missing == (4,2,0)[idx])
        text(788,y+8,missing,24,gold if missing else teal,700)
        for j in range(missing):
            dot(834+j*23,y,7,gold)
    finish('The longest gap is 3. The longest distance across two gaps is 5, the first length safe after one deletion.')


def thirteen():
    head(8, 'One missing phase, full coverage, triple coverage',
         'Forty addresses in each row. Only the first step h changes in h i + t, with 0 ≤ i < 5 and 0 ≤ t < 8.',
         'Histograms count each residue modulo thirteen. With steps one, three and five the smallest counts are zero, two and three respectively.')
    text(40,167,'STEP',14,teal,700,sp=1)
    text(873,167,'MIN.',14,teal,700,sp=1)
    xs = [164+54*i for i in range(13)]
    for i,x in enumerate(xs):
        center(x,167,i,16,grey,600)
    for idx,d in enumerate((1,3,5)):
        y = 265+103*idx
        values = counts([d*i for i in range(5)],8,13)
        require(sum(values)==40 and min(values)==(0,2,3)[idx])
        text(40,y-24,f'h = {d}',21,navy,600)
        line(132,y+1,842,y+1)
        for x,v in zip(xs,values):
            fg = gold if v<3 else teal if v==3 else blue
            for j in range(v):
                rect(x-18,y-12*(j+1),36,10,fg,2)
            center(x,y-12*v-7,v,16,fg,700)
        center(895,y-23,min(values),26,gold if min(values)<3 else teal,700)
    finish('Steps 3 and 5 both fill the circle. Step 5 shares out the visits as evenly as 40 = 3 × 13 + 1 permits.')


if __name__ == '__main__':
    seven()
    thirteen()
    verify()
    print('CH16 gap figures OK | 16.7 and 16.8')
