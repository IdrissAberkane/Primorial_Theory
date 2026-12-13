"""Recompute the two legal ACV budget examples in Chapter 17, part G."""
from itertools import product
from ch17_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, pale, mint, blue, paper, violet, gold, sand, lilac


def counts(x, w, v, q):
    out = [0]*q
    if not w:
        out[((4**v*(3*x+1)-1)//3)%q] = 1
        return out
    for i in range(v+1):
        if (w[0]*x-1)%3==0:
            row = counts((w[0]*x-1)//3, w[1:], v-i, q)
            out = [a+b for a,b in zip(out,row)]
        x = 4*x+1
    return out


def layers():
    head(13, 'Three launches cancel one trit',
         'Start at 5 with pattern AC and 20 free Vs. Each entry gives three times the centred counts modulo 3.',
         'The seven first waits are 3h for h from 0 to 6. Read down the columns, adding three to h. '
         'The first column cancels. The second has only zeros. The third leaves the vector 2, minus 1, minus 1.')
    text(40,166,'WAIT INDEX',13,teal,700,sp=1.1)
    cols = (315,574,833)
    colors = ((teal,mint),(blue,pale),(gold,sand))
    sums = [[0,0,0] for _ in cols]
    for j,cx in enumerate(cols):
        center(cx,166,'h = '+str(j)+'   mod 3',16,navy,600)
    for i in range(3):
        cy = 213+78*i
        text(40,cy+6,('First copy','Second copy','Third copy')[i],17,grey,600)
        for j,cx in enumerate(cols):
            h = 3*i+j
            if h>6:
                center(cx,cy+5,'outside the budget',16,grey,500)
                continue
            x = (16*4**(3*h)-1)//3
            row = counts((2*x-1)//3,(4,),20-3*h,3)
            z = [3*a-sum(row) for a in row]
            sums[j] = [a+b for a,b in zip(sums[j],z)]
            fg,bg = colors[j]
            rect(cx-117,cy-30,234,60,bg,8)
            text(cx-104,cy+5,'h = '+str(h),15,fg,600)
            line(cx-45,cy-16,cx-45,cy+16,paper,2)
            for k,t in enumerate(z):
                center(cx-17+52*k,cy+7,str(t).replace('-','−'),21,fg,700)
    line(40,421,960,421)
    text(40,460,'Column sum',17,navy,700)
    for j,cx in enumerate(cols):
        center(cx,460,'    '.join(str(t).replace('-','−') for t in sums[j]),22,colors[j][0],700)
    require(sums == [[0]*3,[0]*3,[2,-1,-1]])
    require(counts(5,(2,4),20,3)==[10,9,9])
    finish('The 28 legal words give counts (10, 9, 9). Only the orange column contributes to the imbalance.')


def slab():
    head(14, 'Four exact layers share a uniform histogram',
         'All four patterns of depth two from 5. Each row uses exactly v additional Vs, including the terminal wait.',
         'At v from 78 to 81 the counts are constant across all nine residues. The adjacent rows each have '
         'one extra endpoint, in residue 3 at v = 77 and residue 8 at v = 82.')
    text(40,166,'FREE Vs',13,teal,700,sp=1)
    for i in range(9):
        center(178+77*i,166,i,17,navy,700)
    center(892,166,'TOTAL',13,teal,700)
    for j,v in enumerate(range(77,83)):
        cy = 203+51*j
        row = [sum(col) for col in zip(*(counts(5,w,v,9) for w in product((2,4),repeat=2)))]
        require(row==[152+4*j+int((v,i) in {(77,3),(82,8)}) for i in range(9)])
        center(71,cy+6,v,18,navy,700)
        for i,n in enumerate(row):
            cx = 178+77*i
            fg,bg = (teal,mint) if 78<=v<=81 else ((gold,sand) if n>min(row) else (grey,'#EDF0F1'))
            rect(cx-35,cy-20,70,40,bg,5)
            center(cx,cy+6,n,18,fg,650)
        center(892,cy+6,sum(row),18,navy,600)
    finish('The green rows remain balanced at every shift by 81 free Vs. The two orange excesses repeat as well.')


if __name__ == '__main__':
    layers()
    slab()
    verify()
