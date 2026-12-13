"""Recompute every shift in Figure 17.15 and both thirty-cell placements in 17.16."""
from fractions import Fraction as F
from math import isqrt
from ch17_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, gold, sand, blue, mint, rule


def energy(h,q):
    return F(q*sum(sum(h[i::q])**2 for i in range(q)),sum(h)**2)-1


def competition():
    h=[14,6,2,0,2,6]
    head(15, 'Two nested choices, one conflict',
         'We shift one of two equal packets. Every entry is 50 times the energy. Orange exceeds the budget.',
         'For each relative shift, at least one of the three quotient energies exceeds half the initial energy. Shift three works on two and six. Shift two works on three and six.')
    for x,v in [(40,'MODULUS'),(198,'BUDGET'),(363,'RELATIVE SHIFT')]:
        text(x,171,v,14,teal,700,sp=1)
    xs=[406+98*r for r in range(6)]
    for s,x in enumerate(xs):
        center(x,206,s,18,navy,600)
    line(327,150,327,471)
    eligible=[]
    for i,q in enumerate([2,3,6]):
        y=255+i*86
        limit=25*energy(h,q)
        center(80,y+8,q,23,navy,650)
        center(230,y+8,limit,23,navy,650)
        ok=set()
        for s,x in enumerate(xs):
            out=[n+h[(j-s)%6] for j,n in enumerate(h)]
            scaled=50*energy(out,q)
            if scaled<=limit:
                ok.add(s)
            fg,bg=(teal,mint) if scaled<=limit else (gold,sand)
            rect(x-43,y-31,86,62,bg,7)
            center(x,y+8,scaled,23,fg,700)
        eligible.append(ok)
    a,b,c=eligible
    require(not a&b&c and a&c=={3} and b&c=={2,4})
    finish('Shift 3 protects both 2 and 6. Shifts 2 and 4 protect both 3 and 6. Every shift fails at least one test.')


def halfturn():
    q,m,length=30,16,15
    n=m*length
    head(16, 'Sixteen rails can fill both halves evenly',
         'Each rail visits 15 consecutive cells. Dashed lines mark 8 votes per cell.',
         'Sixteen aligned half-turn rails leave one side empty. Starting eight at zero and eight at fifteen fills every cell eight times. The chain guarantee is one eighth, below the linear estimate of one half.')
    line(681,148,681,473)
    for i,starts in enumerate(([0]*16,[0]*8+[15]*8)):
        h=[sum((j-s)%q<length for s in starts) for j in range(q)]
        err=F(sum(abs(q*x-n) for x in h),2*q*n)
        require(err == (F(1,2),0)[i])
        y=281+163*i
        text(40,y-111,('ALL STARTS AT 0','EIGHT STARTS AT 0, EIGHT AT 15')[i],14,teal,700,sp=1)
        for j,v in enumerate(h):
            x=84+19*j
            if v:
                rect(x,round(y-5.8*v,3),16,round(5.8*v,3),gold if not i else (teal if j<15 else blue),2)
            if j in (0,5,10,15,20,25,29):
                center(x+8,y+22,j,14,grey,500)
        line(80,y,655,y,rule)
        line(80,y-46.4,655,y-46.4,navy,1.5,'4 4')
        for v in (0,8,16):
            text(67,y-5.8*v+5,v,15,grey,550,'end')
    text(715,172,'TV AT 30 CELLS',14,teal,700,sp=1)
    bounds=[F(q*m,4*n),F(q*isqrt(m),4*n),err]
    require(bounds==[F(1,2),F(1,8),0])
    for i,(label,v,col) in enumerate(zip(('Aligned rails','Chain guarantee','Split starts'),bounds,(gold,blue,teal))):
        y=219+98*i
        text(715,y,label,18,navy,600)
        text(953,y,v,20,col,700,'end')
        rect(715,y+16,238,17,'#E8ECEB',4)
        if v:
            rect(715,y+16,float(476*v),17,col,4)
        else:
            line(715,y+14,715,y+35,col,3)
    finish('One placement guarantees TV at most 1/8 at 2, 6 and 30. Splitting the starts gives zero at every divisor.')


if __name__ == '__main__':
    competition()
    halfturn()
    verify()
    print('CH17 placement figures OK | 17.15 and 17.16')
