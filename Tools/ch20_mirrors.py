"""Reproduce the two Legendre mirror plates from exact finite counts."""
import sys
from ch20_plate import ROOT, head, finish, verify, text, line, rect
from ch04_geometry import center, dot, ink, navy, teal, mint, blue, pale, gold, sand, grey, rule, violet, lilac
sys.path.insert(0,str(ROOT/'Certificates'))
from ch20_mirrors import parity, tv, F


def pairs():
    ds,K,_,_ = parity(13)
    cases = sorted(zip(ds,K))
    head(5,'How many partners survive?',
         'The 156 integers from 14 to 169, paired by partial midpoint reflection modulo 30,030.',
         'The odd side of each split labels a pair of complementary mirrors. Both keep the same number of visits. Seventeen pairs have a match, and fifteen lose them all.')
    text(40,166,'ODD SIDE',14,teal,700,sp=1)
    text(155,166,'COMMON VISITS',14,teal,700,sp=1)
    text(515,166,'NUMBER',14,teal,700,'end',1)
    for i,(d,k) in enumerate(cases[:8]):
        y=190+38*i
        color=gold if d==5 else teal
        center(78,y+7,f'{d}',19,ink,600)
        rect(155,y-9,295,18,mint,4)
        rect(155,y-9,round(295*k/156,2),18,color,4)
        text(515,y+7,k,19,color,700,'end')
    line(548,153,548,472)
    text(580,166,'THE OTHER 24 PAIRS',14,teal,700,sp=1)
    for i,(a,b,title) in enumerate([(8,11,'4 visits each'),(11,17,'2 visits each'),(17,32,'No visits')]):
        yy=[201,259,350][i]
        col,bg=[(blue,pale),(violet,lilac),(gold,sand)][i]
        text(580,yy,title,17,col,650)
        for t,(d,k) in enumerate(cases[a:b]):
            x=580+t%5*77
            y=yy+8+32*(t//5)
            rect(x,y,72,28,bg,4)
            center(x+36,y+20,f'{d:,}',15,col,600)
    text(580,485,'17 of 32 pairs retain a visit.',18,navy,700)
    finish('At the odd side 5, both choices keep 32 visits. The other 124 leave the occupied cells.')


def signs():
    ds,_,prob,model=parity(13)
    assert tv(prob,model)==F(7003,960960)
    head(6,'Which reflections change the sign?',
         'Each position represents one of 32 parity patterns on the five odd primes up to 13.',
         'The exact energy shares are compared with the independent sign law, in order of decreasing model probability. Each odd prime contributes three possible states in the joint conductor and parity model.')
    rect(40,153,18,14,mint,2)
    text(66,166,'Independent signs',16,teal,650)
    dot(263,160,4,navy)
    text(278,166,'Exact share',16,navy,650)
    order=sorted(range(len(ds)),key=lambda i:-model[i])
    for y in range(0,8,2):
        line(87,414-35*y,600,414-35*y)
        text(75,420-35*y,f'{y}%',14,grey,500,'end')
    for j,i in enumerate(order):
        cx=98+j*15.8
        h=3500*float(model[i])
        rect(round(cx-6,2),round(414-h,2),12,round(h,2),mint,1)
        line(round(cx-6,2),round(414-h,2),round(cx+6,2),round(414-h,2),teal,2)
        dot(round(cx,2),round(414-3500*float(prob[i]),2),3.7,navy)
    text(87,443,'Most probable',15,grey,500)
    text(600,443,'Least probable',15,grey,500,'end')
    text(87,478,'Patterns ordered by the independent law',16,navy,600)
    line(629,154,629,473)
    text(657,166,'ONE ODD PRIME',14,teal,700,sp=1.1)
    text(657,204,'The model at five',21,navy,700)
    colors=[(gold,sand),(blue,pale),(teal,mint)]
    for i,(label,num) in enumerate([('Absent','1/5'),('Present, even','2/5'),('Present, odd','2/5')]):
        col,bg=colors[i]
        y=224+i*50
        rect(657,y,300,42,bg,5)
        text(670,y+28,label,18,col,650)
        text(944,y+28,num,18,col,700,'end')
    text(657,408,'Odd sign at five',17,navy,600)
    text(657,439,'Model',16,grey,500)
    text(954,439,'40.000%',17,teal,650,'end')
    text(657,468,'Exact',16,grey,500)
    text(954,468,f'{100*62/156:.3f}%',17,navy,650,'end')
    finish('The total variation over all 32 patterns is 7,003 / 960,960, about 0.73 percent.')


if __name__ == '__main__':
    pairs()
    signs()
    verify()
    print('PASS | Legendre mirror figures 20.5 and 20.6')
