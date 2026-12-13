"""Parity barriers and the six all-later colour bounds in Chapter 15.

Only the small rational tables in ch15_shield are needed to draw the plates.
The separate depth induction belongs to the certificate run.
"""
from pathlib import Path
from fractions import Fraction as F
import sys
from ch15_plate import head, finish, verify, text, line, rect, require, navy, teal, grey
from ch04_geometry import center, blue, gold, sand, dot, rule
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Certificates'))
from ch15_shield import step, N, B, cap, guarantee


def barrier():
    x=235
    h=0
    data=[(F(1),0,0)]
    bits=[]
    for j in range(1,N+1):
        bit=x%2
        bits.append(bit)
        h+=bit
        x=step(x)
        data.append((F(1<<j,3**h),j,h))
    R,J,H=max(data)
    require((N,B)==(30,2**31) and (J,H,h)==(22,13,19))
    require(R==F(4194304,1594323) and data[-1][0]<1)
    head(15,'The strongest barrier occurs at step 22',
         'The parity record of 235 illustrates how each prefix constrains a possible omitted seed.',
         'The inverse slope after each of 30 steps is two to the step number divided by three to the number of odd steps. The largest value is 2 to the 22nd over 3 to the 13th. The final value is less than one.')
    text(40,170,'INVERSE SLOPE',14,teal,700,sp=1)
    for x0,col,word in [(286,blue,'Even step'),(438,teal,'Odd step')]:
        dot(x0,164,5,col)
        text(x0+13,170,word,16,col,600)
    text(960,170,'h counts odd steps through j',16,grey,500,'end')
    def X(j):return 80+28*j
    def Y(u):return round(float(409-65*u),3)
    for u in range(4):
        line(80,Y(u),920,Y(u),rule,1)
        text(63,Y(u)+5,u,15,grey,500,'end')
    prev=None
    for v,j,k in data:
        if j==0:
            dot(X(j),Y(v),4.7,navy)
        else:
            c=teal if bits[j-1] else blue
            line(*prev,X(j),Y(v),c,2.7)
            dot(X(j),Y(v),4.5,c)
        prev=(X(j),Y(v))
    for j in (0,5,10,15,20,22,25,30):
        center(X(j),435,j,15,gold if j==J else grey,700 if j==J else 500)
    line(X(J),Y(R),X(J),Y(0),gold,1.3,'4 4')
    dot(X(J),Y(R),7,gold)
    line(555,214,X(J),214,gold,1.8)
    line(X(J),214,X(J),Y(R),gold,1.8)
    rect(287,193,274,42,sand,6)
    center(424,221,'Peak   2²² / 3¹³  ≈  2.631',18,gold,700)
    text(719,206,'13 odd steps',16,gold,600)
    text(951,Y(data[-1][0])+29,'0.924',15,navy,600,'end')
    center(500,470,'Prefix length j',17,navy,600)
    finish('An omitted seed in this parity class must start at or above (2³¹ − 10) × 2²² / 3¹³.')


def six():
    m,bounds=guarantee()
    values=[-(-v*10**6//1) for v in bounds]
    limit=10**6*F('1.2516')*F('0.0086')
    require(m==cap() and m<F('0.01269'))
    require(values==[5792,8578,6821,8064,10645,6152] and max(values)<limit)
    head(16,'All six colour bounds clear the threshold',
         'Each bar is an upper bound rounded upwards after multiplying by one million.',
         'The A, B and C upper and lower deviation tests are all below 10763.76. The tightest is the positive C test at 10645. This proves a total variation bound below 0.0086 against the weighted odd reference from X ceiling 395 onward.')
    start=105
    def X(x):
        return round(float(start+x*F(3,40)),3)
    for v in (0,2500,5000,7500,10000):
        x=X(v)
        line(x,188,x,442)
        center(x,467,f'{v:,}',15,grey,500)
    for x,col,label in [(48,teal,'Positive test'),(235,blue,'Negative test')]:
        rect(x,155,15,15,col,3)
        text(x+24,169,label,16,col,600)
    text(X(limit),169,f'Threshold   {float(limit):,.2f}',18,gold,700,'end')
    line(X(limit),178,X(limit),445,gold,2.4,'6 4')
    for j,(label,v) in enumerate(zip(['A+','A−','B+','B−','C+','C−'],values)):
        color=teal if j%2==0 else blue
        y=193+(j//2)*88+(j%2)*37
        text(86,y+21,label,18,color,700,'end')
        rect(start,y,X(v)-start,29,color,4)
        text(X(v)-12,y+20,f'{v:,}',17,'#FFFFFF',700,'end')
    finish('At s = 9/8 and X ceiling ≥ 395, unlimited V gives ABC total variation < 0.0086 from the weighted odd law.')


if __name__=='__main__':
    barrier()
    six()
    verify()
