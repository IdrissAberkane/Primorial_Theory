"""Observations along VAVA from one fixed odd input. Integer coordinates."""
from ch12_plate import head, finish, verify
from ch04_geometry import ROOT, center, text, line, dot, rect, teal, navy, blue, gold, grey, pale, mint, sand, require
from math import comb, isqrt
import sys
sys.path.insert(0,str(ROOT/'Certificates'))
from ch12_time import X, primes, temporal

def profiles():
    qs = primes(isqrt(X))
    w, p = temporal(qs)
    n = len(qs)
    head(13, 'One fixed start, all 32 sign paths',
         'Read down a column. Each prime supplies the five spins before and after the steps V, A, V, A.',
         'The 102,972 odd primes through 1,341,640 are grouped by their sign histories along VAVA. Ten histories touch zero. Every binary column occurs.')
    text(40,162,'ACV     /     x = 1,800,000,000,007',15,navy,700)
    for x,label,col in [(580,'Positive',teal),(700,'Negative',gold)]:
        rect(x,149,15,15,col,3)
        text(x+23,162,label,15,grey,600)
    text(960,162,'10 with zero',15,grey,600,'end')
    for j,key in enumerate(['Input','V','VA','VAV','VAVA']):
        text(40,201+32*j,key,15,navy,600)
        for i in range(32):
            x=120+26*i+4*(i//8)
            y=181+32*j
            pos=i & (1<<(4-j))
            rect(x,y,24,28,teal if pos else gold,3)
            center(x+12,y+20,'+' if pos else '−',17,'#FFFFFF',700)
    y0=404
    line(116,y0,963,y0,grey,1)
    for i,v in enumerate(w):
        x=120+26*i+4*(i//8)
        d=round((v-n/32)*.262,2)
        rect(x+2,min(y0,y0-d),20,max(.6,abs(d)),blue if d>0 else '#AAAFBE',2)
    text(40,398,'Count',14,navy,700)
    text(40,416,'error',14,navy,700)
    for i,color in [(4,blue),(9,navy)]:
        x=132+26*i+4*(i//8)
        center(x,354 if i==4 else 459,f'{w[i]:,}',14,color,700)
    center(540,480,'Bars show signed differences from the fair count of 3,217.875 per path.',15,grey)
    finish('All 32 counts lie between 3,077 and 3,378. Total variation from five fair signs is 0.00674.')
    require(round(sum(max(0,n-32*y) for y in w)/(32*n),5)==0.00674)
    head(14,'A Pascal row inside one arithmetic path',
         'Count the positive spins among five observations, grouping the columns of Figure 12.13.',
         'Six counts are measured at primes through the square root of the input. Their proportions approach the binomial profile of five fair trials.')
    text(40,166,'NUMBER OF PRIMES',13,grey,700,sp=1)
    rect(544,150,18,16,teal,3)
    text(570,164,'Observed',15,navy,600)
    line(700,157,728,157,gold,3)
    text(737,164,'Pascal prediction',15,navy,600)
    for value in (0,10000,20000,30000):
        h=409-value*.0062
        line(107,h,953,h)
        text(94,h+4,f'{value:,}',14,grey,500,'end')
    for j,value in enumerate(p):
        x=185+137*j
        y=round(409-value*.0062,2)
        hy=round(409-n*comb(5,j)/32*.0062,2)
        rect(x-39,y,78,409-y,teal,4)
        line(x-53,hy,x+53,hy,gold,3)
        center(x,y-13,f'{value:,}',17,navy,700)
        center(x,435,j,17,navy,700)
        center(x,465,comb(5,j),17,gold,700)
    text(39,435,'Plus signs',14,navy,600)
    text(39,465,'Pascal',14,gold,600)
    finish('The two centre classes contain 64,088 primes. Ten other primes have a neutral spin and are set aside.')
    require(p[2]+p[3]==64088)

if __name__=='__main__':
    profiles()
    verify()
    print('PASS | 32 observed time histories and 6 temporal Pascal classes')
