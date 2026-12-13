"""Reproduce the two Legendre support comparisons from integer counts."""
import sys
from math import log
from fractions import Fraction as F
from ch20_plate import ROOT, head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, dot, gold, sand, blue, mint, rule, pale, violet, lilac

sys.path.insert(0,str(ROOT/'Certificates'))
from ch20_conductors import law, distance


def sectors():
    head(3,'One support wins per character, another in total',
         'At p = 13 there are 63 nonempty supports. Each point gives one exact conductor D on a logarithmic axis.',
         'The maximum scaled mean square is 1.914 at conductor 390. The largest total energy belongs to 30,030 and accounts for 20.16 percent of the energy including the constant.')
    qs,P,L,phi,a=law(13)
    sectors=sorted(d for d in phi if d>1)
    per={d:F(a[d],L*phi[d]) for d in sectors}
    mass={d:F(a[d],L*P) for d in sectors}
    require(max(per,key=per.get)==390 and max(mass,key=mass.get)==P)
    x=lambda d:round(110+609*log(d/2)/log(P/2),1)
    for base,mx,label,ticks,obs,accent,sel in [
        (279,2,'SCALED MEAN SQUARE',('0','1','2'),per,blue,390),
        (440,.21,'FRACTION OF ALL ENERGY',('0','10.5%','21%'),mass,teal,P)]:
        text(40,base-122,label,14,accent,700,sp=1)
        for k,t in enumerate(ticks):
            yy=base-50*k
            line(101,yy,725,yy,rule,1)
            text(89,yy+5,t,14,grey,520,'end')
        y=lambda d:round(base-100*float(obs[d])/mx,1)
        for d in sectors:
            if d!=sel:
                dot(x(d),y(d),3.7,accent)
        dot(x(sel),y(sel),6,gold)
        line(x(sel),y(sel)+7,x(sel),base,gold,1,'4 3')
    for d in (2,10,50,390,3000,30030):
        center(x(d),466,f'{d:,}',14,gold if d in (390,P) else grey,660)
    line(751,157,751,466,rule,1)
    for top,d,c,bg in [(160,390,blue,pale),(321,P,teal,mint)]:
        rect(769,top,190,126,bg,9)
        center(864,top+29,f'D = {d:,}',18,c,650)
        center(864,top+66,f'{float(per[d]):.3f}' if d==390 else f'{100*float(mass[d]):.2f}%',28,navy,750)
        center(864,top+96,f'{phi[d]:,} characters',15,c,550)
    finish('Mean square is multiplied by L = 156. The lower panel divides the same energy by the full sum P/L.')


def counts():
    head(4,'How many prime coordinates are absent?',
         'The two bars compare the same supports under different sampling rules. Both include the constant character.',
         'The columns are grouped by how many prime factors are missing from the conductor. At cutoff thirteen the full support laws differ in TV by 7.66 percent. At twenty-three the distance is below 0.074 percent.')
    for x,label,c in [(40,'Draw by squared Fourier modulus',teal),(476,'Draw a character uniformly',blue)]:
        rect(x,149,23,11,c,2)
        text(x+32,161,label,16,navy,600)
    line(500,186,500,469)
    for start,p in [(40,13),(524,23)]:
        qs,P,L,phi,a=law(p)
        n=len(qs)
        text(start,205,f'p = {p}     ·     {n} primes',19,navy,680)
        tv=distance(a,L*P,phi,P)
        text(start+427,205,f'TV   {float(tv):.5f}',16,gold,620,'end')
        for k in range(5):
            y=433-47*k
            line(start+43,y,start+426,y,rule,1)
            text(start+36,y+5,f'{10*k}%',13,grey,560,'end')
        order={d:min(5,sum(d%q!=0 for q in qs)) for d in a}
        for sign,weights,den,color in [(-1,a,L*P,teal),(1,phi,P,blue)]:
            shares=[F(sum(weights[d] for d in weights if order[d]==i),den) for i in range(6)]
            require(sum(shares)==1)
            for i,h in enumerate(shares):
                x=start+76+i*63
                top=round(433-470*float(h),3)
                rect(x+sign*11-10,top,20,round(433-top,3),color,1)
                if sign==1:
                    center(x,459,i if i<5 else '5+',15,grey,600)
        center(start+232,482,'Number of missing primes',14,grey,540)
    finish('TV uses all individual supports before grouping. In the right panel the two bars nearly coincide at every order.')


if __name__=='__main__':
    sectors()
    counts()
    verify()
    print('PASS CH20 conductor figures | 20.3 and 20.4')
