"""Reproduce the exact support comparisons for Chapter 21."""
from math import sin, log, pi
import sys
from ch21_plate import ROOT, head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, dot, gold, sand, blue, mint, rule, violet, pale

sys.path.insert(0,str(ROOT/'Certificates'))
from ch21_spectrum import arithmetic, energy, winners


def resonance():
    qs,P,phi=arithmetic(13)
    L=875
    u=energy(qs,phi,L)
    w,ds=winners(phi,u,P)
    require(ds=={2310} and u[2310]==942156)
    head(3,'Two frequencies carry most of the winning energy',
         'Length 875 at cutoff 13. Each dot gives the mean square of a family, multiplied by the window length.',
         'All sixty-three nonempty supports are shown by period on a logarithmic scale. The best period is 2310. Each vertical segment measures the contribution of the primitive frequencies beyond the first pair.')
    for x,c,t in [(45,blue,'All primitive frequencies'),(321,gold,'First pair alone')]:
        dot(x+5,158,5,c)
        text(x+21,164,t,16,navy,570)
    xx=lambda d:round(85+608*log(d/2)/log(P/2),2)
    yy=lambda v:round(427-95*v,2)
    for i in range(6):
        y=yy(i/2)
        line(85,y,698,y,rule,1)
        text(74,y+5,f'{i/2:g}',14,grey,520,'end')
    for d in (2,10,50,300,2310,30030):
        center(xx(d),450,f'{d:,}',14,teal if d==2310 else grey,580)
    center(388,477,'Conductor D',16,navy,600)
    for d in sorted(phi):
        if d<2:
            continue
        x=xx(d)
        pair=(1 if d==2 else 2)*(sin(pi*(L%d)/d)/sin(pi/d))**2
        total=u[d]
        require(pair<=total+.000001)
        y=yy(total/(L*phi[d]))
        yp=yy(pair/(L*phi[d]))
        line(x,y,x,yp,'#8EA7BD',1.8)
        dot(x,y,4.1,blue)
        dot(x,yp,2.4,gold)
        if d==2310:
            share=pair/total
            line(x,y-7,x,172,teal,1.3,'4 3')
            center(x,165,'D = 2,310',16,teal,660)
    rect(727,185,233,260,mint,10)
    center(843,220,'Winning family',18,teal,640)
    center(843,256,'2 × 3 × 5 × 7 × 11',20,navy,650)
    center(843,286,'480 characters',16,navy,520)
    line(751,310,935,310,'#A7CBC3')
    center(843,354,f'{share:.2%}',34,teal,720)
    center(843,387,'of its energy lies at',16,navy,500)
    center(843,414,'± 1 / 2,310',20,navy,620)
    finish('The lower dot uses the same denominator. At D = 2 the positive and negative frequencies coincide.')


def crossing():
    qs,P,phi=arithmetic(7)
    head(4,'Three families agree at one sixth of a cycle',
         'Cutoff 7 gives a period of 210. Each curve shows the mean squared character sum before division by L².',
         'The families with periods 210, 105 and 70 meet at length 35 and value 48. The full conductor wins at each length from 36 to 105.')
    series=[(210,teal),(105,blue),(70,gold)]
    xx=lambda t:round(81+623*(t-1)/104,2)
    yy=lambda a:round(428-1.22*a,2)
    for i in range(5):
        y=yy(48*i)
        line(81,y,704,y)
        text(70,y+5,48*i,14,grey,520,'end')
    for t in (1,18,35,52,70,87,105):
        center(xx(t),450,t,14,violet if t==35 else grey,650 if t==35 else 520)
    center(395,478,'Window length L',16,navy,570)
    line(xx(35),172,xx(35),428,violet,1.4,'4 4')
    center(xx(35),161,'P / 6',16,violet,670)
    old={}
    for L in range(1,106):
        u=energy(qs,phi,L)
        if L>=35:
            require(winners(phi,u,P)[1]==({210,105,70} if L==35 else {210}))
        for d,c in series:
            v=u[d]/phi[d]
            if L>1:
                line(xx(L-1),yy(old[d]),xx(L),yy(v),c,2.6)
            old[d]=v
        if L==35:
            require(set(old.values())=={48})
    dot(xx(35),yy(48),6,violet)
    dot(xx(35),yy(48),2.6,'#FFFFFF')
    for i,(d,c) in enumerate(series):
        y=166+35*i
        line(740,y,778,y,c,3)
        text(795,y+5,f'Period {d}',17,navy,580)
    rect(733,278,227,150,pale,10)
    center(846,314,'At L = 35',18,blue,630)
    center(846,357,'48',33,navy,720)
    center(846,391,'per character in',16,navy,500)
    center(846,412,'each family',16,navy,500)
    finish('The mean square for the full conductor is strictly largest at every length from 36 through 105.')


if __name__=='__main__':
    resonance()
    crossing()
    verify()
    print('PASS CH21 spectrum figures | 21.3 and 21.4')
