"""Reproduce the two product and accessibility plates from integer counts."""
import sys
import ch04_geometry as g
from ch09_plate import head, finish, verify, ROOT
from ch04_geometry import text, center, right, teal, grey, navy, rect, line, require, gold, blue, pale, mint, sand
sys.path.insert(0,str(ROOT/'Certificates'))
from ch09_cuts import tables, counts
from ch09_access import MODES, TARGET, mask

def joint():
    head(13, 'Two trits on each of two branches',
         'Start at 1. After the compulsory V, stop at the next V. Read a trit at each of two later births.',
         'Two matrices of odd integers. Selecting one entry uniformly gives independent row, column and branch labels.')
    values=tables()
    require(len({x for a in values for row in a for x in row})==18)
    line(500,153,500,473)
    for k,mat in enumerate(values):
        x=40+k*475
        label=['V then V','V then AV'][k]
        y0=[11,7][k]
        text(x,169, label,22,navy,700)
        right(x+440,169,'Cut at u = '+str(y0),16,grey,500)
        text(x,208,'FIRST',12,grey,700)
        center(x+248,200,'SECOND READING  ·  u mod 3',13,teal,700)
        for j,c in enumerate([blue,teal,gold]):
            center(x+117+131*j,226,str(j),17,c,700)
        for i,row in enumerate(mat):
            y=237+62*i
            center(x+17,y+34,str(i),18,[blue,teal,gold][i],700)
            for j,z in enumerate(row):
                require(((z+1)//2)%3==j)
                rect(x+54+131*j,y,126,56,[pale,mint,sand][j],5)
                center(x+117+131*j,y+34,f'{z:,}',18,navy,600)
        center(x+246,451,'9 distinct odd endpoints',16,grey,500)
    finish('Each pair occurs once per branch. Each of the 18 paths uses at most 16 Vs, including the first V.')

def widths():
    head(14, 'Eight horizontal moves open the 27-phase wheel',
         'Each cell gives the least V budget that reaches every target from every start. The last move is X.',
         'The four rows specify whether X and V counts are capped or exact. For 27 phases, the thresholds are seven, nine, nine and ten.')
    text(40,167,'X ACTIONS',14,grey,700)
    text(187,167,'V ACTIONS',14,grey,700)
    for j,q in enumerate([3,9,27]):
        center(423+215*j,167,f'{q} phases',17,[teal,blue,gold][j],700)
    for i,(cx,cv) in enumerate(MODES):
        y=184+64*i
        text(40,y+32,'At most 8' if cx else 'Exactly 8',18,navy,600)
        text(187,y+32,'Ceiling' if cv else 'Exact total',18,navy,500)
        for j,q in enumerate([3,9,27]):
            t=TARGET[q][i]
            rows=mask(q,8,t,cx,cv)
            require(min(rows[t])==(1<<q)-1 and min(rows[t-1])<(1<<q)-1)
            x=329+215*j
            col=[teal,blue,gold][j]
            rect(x,y,188,47,[mint,pale,sand][j],4)
            for h in range(t):
                rect(x+11+12*h,y+14,8,19,col,1)
            right(x+175,y+32,str(t),25,col,700)
    line(40,435,960,435)
    text(40,468,'Full input classes checked',17,grey,500)
    for j,q in enumerate([3,9,27]):
        center(423+215*j,468,f'{q*3**8:,}',18,navy,700)
    require(counts(21)[3]//2==743794287)
    finish('At 27 phases, one X alone needs 79 waits in the worst case. Allowing up to eight cuts that cost to seven.')

if __name__=='__main__':
    joint()
    widths()
    verify()
    print('PASS | 18 endpoints, 12 complete phase thresholds and their preceding obstructions')
