"""Two original Chapter 24 figures with counts checked in ch24_frontier.py."""
import sys
import ch24_plate as plate
from ch04_geometry import ROOT, paper, navy, grey, teal, mint, gold, sand, pale, blue, rule, rect, text, line, dot, center, require
sys.path.insert(0,str(ROOT/'Certificates'))
from ch24_frontier import FACTORS


def cube():
    plate.head(17,'Seven weights on a cube with one missing corner',
               'Read the first two bits. Each pair of vertices then supplies a single signed sum.',
               'Two squares for the third bit. Adjacent signed weights add to plus or minus one. The total on each side is six.')
    for j in (0,1):
        cx=153+282*j
        center(cx,179,'Third bit '+str(j),19,navy,650)
        line(cx-72,251,cx+72,251,grey,2)
        line(cx-72,408,cx+72,408,grey,2)
        for i in (-1,1):
            line(cx+i*72,251,cx+i*72,408,grey,2)
        for a,b in [(0,0),(1,0),(0,1),(1,1)]:
            k=a+b+j
            v=(-1)**k*k
            x,y=cx-72+144*a,251+157*b
            fg,bg=(teal,mint) if v>0 else (gold,sand) if v<0 else (grey,pale)
            dot(x,y,34,bg)
            center(x,y+9,str(v).replace('-','−') if v<=0 else '+'+str(v),26,fg,650)
            rect(x-23,y+42,46,22,paper,3)
            center(x,y+59,f'{a}{b}{j}',16,grey,500)
    line(585,166,585,462)
    for x,label in [(668,'Read'),(770,'Sum'),(893,'Gap')]:
        center(x,180,label,18,grey,600)
    for j,(a,b) in enumerate([(0,0),(0,1),(1,0),(1,1)]):
        k=a+b
        x,y=(-1)**k*k,(-1)**(k+1)*(k+1)
        require(abs(x+y)==1)
        pos=234+65*j
        center(668,pos,f'{a}{b}',20,navy,600)
        center(770,pos,(str(x)+(' + ' if y>0 else ' − ')+str(abs(y))).replace('-','−'),19,navy)
        c,bg=(gold,sand) if x+y<0 else (teal,mint)
        rect(850,pos-29,86,42,bg,6)
        center(893,pos,'−1' if x+y<0 else '+1',21,c,650)
    plate.finish('Divide by six to obtain probabilities. Every two-bit gap is 1/6 in magnitude. The full TV distance is one.')


def transfer():
    plate.head(18,'A lower bound for the weight of later arrivals',
               'Each test weights seeds by their first m trits. Every legal launch among the first twelve waits counts.',
               'The verified factor rises from 0.4912 at one trit to 0.8518 at eleven. The final test exceeds seventeen twentieths.')
    y=lambda v:round(417-230*(v-4500)/4500,2)
    for i in (5000,6000,7000,8000,9000):
        line(98,y(i),952,y(i),rule)
        text(85,y(i)+6,f'{i/10000:.1f}',16,grey,500,'end')
    for i,v in enumerate(FACTORS):
        x=133+78*i
        c,bg=(teal,mint) if i==10 else (blue,pale)
        rect(x-28,y(v),56,round(417-y(v),2),bg,3)
        rect(x-28,y(v),56,5,c,2)
        center(x,444,i+1,17,navy,650)
        center(x,387 if i>0 else 369,f'{v/10000:.4f}',16,c,650)
    line(98,y(8500),874,y(8500),gold,2,'6 4')
    rect(109,196,150,30,sand,4)
    center(184,217,'17/20 = 0.85',17,gold,650)
    center(524,477,'Trits used to weight each seed',18,navy,550)
    plate.finish('At eleven trits the comparison with ordinary mass costs a factor below 2,603 once over the entire run.')


if __name__=='__main__':
    cube()
    transfer()
    plate.verify()
    print('Chapter 24. Verified two additional figures.')
