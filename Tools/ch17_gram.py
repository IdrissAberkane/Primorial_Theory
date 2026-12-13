"""Recompute the two rail intersections and both endpoint profiles for Part C."""
from fractions import Fraction as F
from itertools import accumulate
from ch17_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, gold, sand, blue, pale, mint, violet, lilac, rule


def histogram(q, start, step, length):
    labels=[(start+step*t)%q for t in range(length)]
    return [labels.count(i) for i in range(q)]


def errors(h):
    n=sum(h)
    q=len(h)
    return F(sum(abs(q*x-n) for x in h),2*n*q), F(q*sum(x*x for x in h),n*n)-1


def intersections():
    head(5,'What a common cell costs',
         'Each rail makes a full turn modulo seven. The coloured cells show the extra visits after that turn.',
         'The first rail starts at zero and takes steps of two. When the start of the second rail moves from one to three, the tails overlap once instead of twice. The cross entry falls from two to minus five.')
    cols=[211+60*i for i in range(7)]
    text(40,169,'RESIDUE',14,teal,700,sp=1)
    for i,x in enumerate(cols):
        center(x,169,i,17,navy,600)
    center(805,169,'GRAM MATRIX',14,teal,700)
    line(646,150,646,475)
    for k,start in enumerate([1,3]):
        y=206+157*k
        a=histogram(7,0,2,10)
        b=histogram(7,start,3,11)
        h=[x+z for x,z in zip(a,b)]
        shared=sum(x==z==2 for x,z in zip(a,b))
        g=[[7*sum(x*z for x,z in zip(u,v))-sum(u)*sum(v) for u in (a,b)] for v in (a,b)]
        require(g[0][0]==g[1][1]==12 and g[0][1]==g[1][0]==7*shared-12)
        e,c=errors(h)
        require(21*e==shared and 441*c==sum(map(sum,g))==14*shared)
        for row,(counts,st,step,col,bg) in enumerate([(a,0,2,teal,mint),(b,start,3,blue,pale)]):
            yy=y+row*44
            text(40,yy+6,f'Start {st}, step {step}',17,col,650)
            for x,v,t in zip(cols,counts,h):
                fg,fill=(violet,lilac) if t==4 else (col,bg)
                rect(x-26,yy-19,52,38,fill if v>1 else '#E9EEEC',5)
                if v>1:
                    center(x,yy+7,'1',20,fg,650)
            for j,v in enumerate(g[row]):
                x=754+102*j
                fg,fill=(navy,'#E9EEEC') if j==row else ((gold,sand) if v>0 else (teal,mint))
                rect(x-46,yy-19,92,38,fill,5)
                center(x,yy+7,str(v).replace('-','−'),19,fg,650)
        text(40,y+102,'Common cells' if not k else 'Common cell',16,violet,600)
        for x,t in zip(cols,h):
            if t==4:
                line(x-19,y+73,x+19,y+73,violet,2.2)
                center(x,y+103,'↑',21,violet,700)
        center(805,y+102,f'TV = {e}',18,navy,650)
    line(40,327,958,327,rule)
    finish('The diagonal entries stay at 12. The two cross entries change from +2 to −5, halving the energy.')


def jumps():
    head(6,'A start cancels an exit at the same tick',
         'Two rails of length three. Each start adds one and the first tick after each rail subtracts one.',
         'The first pair of rails starts at zero and two. Its net jumps add to zero with one repeated cell and one empty cell. The pair starting at zero and three fills every cell once and has no net jumps.')
    line(500,151,500,473)
    for i,start in enumerate((2,3)):
        ox=40+480*i
        c=[ox+118+55*j for j in range(6)]
        text(ox,173,f'STARTS AT 0 AND {start}',15,teal,700,sp=1)
        plus=histogram(6,0,start,2)
        minus=histogram(6,3,start,2)
        h=[x+y for x,y in zip(histogram(6,0,1,3),histogram(6,start,1,3))]
        jumps=[x-y for x,y in zip(plus,minus)]
        prefix=list(accumulate(jumps))
        require([v+h[-1] for v in prefix]==h)
        e,en=errors(h)
        require(e==(F(1,6),0)[i] and en==(F(1,3),0)[i])
        for r,(label,values) in enumerate([('Tick',range(6)),('Start',plus),('Exit',minus),('Net',jumps),('Visits',h)]):
            y=208+49*r
            text(ox,y+6,label,17,navy if r>2 else grey,600)
            for j,(x,v) in enumerate(zip(c,values)):
                if not r:
                    center(x,y+6,v,17,navy,600)
                    continue
                if r==4:
                    fg,bg=[(gold,sand),(teal,mint),(violet,lilac)][v]
                    out=v
                else:
                    z=-v if r==2 else v
                    fg,bg=(teal,mint) if z>0 else (gold,sand) if z<0 else (grey,'#E9EEEC')
                    out='+1' if z>0 else '−1' if z<0 else ('0' if r==3 else '')
                rect(x-24,y-19,48,38,bg,6)
                center(x,y+7,out,19,fg,650)
        line(ox,435,ox+433,435)
        text(ox,468,f'TV = {e}',18,navy,650)
        text(ox+221,468,f'Energy = {en}',18,navy,650)
    finish('On the right all net jumps vanish. Six visits shared equally among six cells give a height of one.')


if __name__ == '__main__':
    intersections()
    jumps()
    verify()
    print('CH17 Gram figures OK | 17.5 and 17.6')
