"""Reproduce the Chapter 9 figures on bounded wheels and exact flight counts."""
import sys
from ch04_geometry import (ROOT, arrow, blue, center, dot, grey, line, mint, navy,
    pale, paper, rect, require, right, teal, text, gold, sand, violet, lilac)
from ch09_plate import finish, head, verify
sys.path.insert(0,str(ROOT/'Certificates'))
from ch09_flight import walk, wheel, census


def route(xs,y,values,letters,colors):
    for i,(x,n) in enumerate(zip(xs,values)):
        center(x,y+8,n,24,navy,700)
        if i:
            a=xs[i-1]
            arrow(a+32,y+2,x-32,colors[i-1])
            center((a+x)/2,y-9,letters[i-1],15,colors[i-1],700)


def threshold(data):
    head(31,'When the phase forces 31',
         'The four smallest positive odd representatives of −1 modulo 81 are spaced 162 apart.',
         'The first three representatives force a visit to 121. The fourth, 647, reaches 127 after four As.')
    for i,x in enumerate([161,323,485,647]):
        require(x==162*(i+1)-1)
        at=40+233*i
        c,bg=(teal,mint) if i<3 else (gold,sand)
        rect(at,155,216,98,bg,9)
        center(at+108,200,x,33,c,700)
        center(at+108,232,['C from 121','V then A from 121','V from 121','Four As give 127'][i],17,navy,600)
    line(729,147,729,295,gold,2,'4 4')
    center(382,282,'Any of these three forces 121',18,teal,700)
    center(849,282,'Reached at six Vs',17,gold,600)
    rect(40,309,915,82,pale,8)
    values=[121,161,107,71,47,31,41,27]
    require(all(walk(x,c)==y for x,y,c in zip(values,values[1:],'CAAAACA')))
    route([92+116*i for i in range(8)],352,values,'CAAAACA',[teal]+[blue]*4+[teal,blue])
    for i,v in enumerate([6,7,8]):
        x=40+310*i
        height=max(wheel(data,v,81).values())
        require(height==(647 if i<2 else 453))
        rect(x,413,294,60,navy if i<2 else teal,8)
        center(x+147,450,f'{v} Vs    ·    wheel fits at {height}',18,paper,600)
    finish('The ceiling is measured at arrival. The path to 31 reaches a peak of 3,077 along the way.')


def transfer(data):
    head(32,'One ternary address, two different arrivals',
         'At eight Vs the least odd representatives fill the entire wheel modulo 27.',
         'ACA sends 47 to 27 and 101 to 59. The gap of 54 has become 32.')
    for x,s in [(130,'Layer'),(309,'Launch'),(490,'After A'),(673,'After C'),(863,'After A')]:
        center(x,171,s,18,grey,600)
    for i in range(2):
        x=47+54*i
        values=[walk(x,'ACA'[:j]) for j in range(4)]
        require(values[-1]==27+32*i and data[x][0]==8-4*i)
        y=233+99*i
        rect(40,y-39,920,78,[mint,pale][i],8)
        center(130,y+8,i,24,[teal,blue][i],700)
        route([309,490,673,863],y,values,'ACA',[blue,teal,blue])
    rect(40,405,920,66,navy,8)
    center(130,446,'Gap',19,paper,600)
    for x,n in zip([309,490,673,863],[54,36,48,32]):center(x,447,n,22,paper,600)
    finish('The layer index is preserved. The least launch gives the least odd output in the binary class.')


def branching():
    head(33,'Every nine more Vs buy another doubling',
         'All selected paths pass through 31 and 27. Each column has exact depth 3v + 16.',
         'At 8, 17, 26, 35 and 44 Vs there are at least 1, 2, 4, 8 and 16 distinct births.')
    xs=[105,300,495,690,885]
    coords=[]
    for i,x in enumerate(xs):
        v=8+9*i
        center(x,171,f'{v} Vs',20,navy,700)
        center(x,202,f'{3*v+16} Xs',18,teal,600)
        require((v-4)//9==i)
        ys=[321+(j-(2**i-1)/2)*184/2**i for j in range(2**i)]
        if coords:
            for j,y in enumerate(ys):line(xs[i-1],coords[-1][j//2],x,y,'#86AEB7',2)
        coords.append(ys)
        center(x,460,'≥ '+str(2**i),25,teal if i%2==0 else blue,700)
    for i,(x,ys) in enumerate(zip(xs,coords)):
        for y in ys:dot(x,y,min(11,63/len(ys)),teal if i%2==0 else blue)
    finish('Counts are lower bounds at separate budgets. The tree illustrates multiplication within each proof.')


def wheels():
    head(34,'Fix the flight time and keep every phase',
         'Each selected prefix gets the same number of Vs and horizontal moves for the final search.',
         'Example with two free trits after one horizontal action. A and C each permute the nine outputs.')
    vals=[1+2*i for i in range(27)]
    for j in range(3):
        y=188+110*j
        name=['Input','After A','After C'][j]
        text(41,y+7,name,19,navy,700)
        row=[]
        for i in range(27):
            x=151+i*30
            a=next(val for val in vals if val%27==i)
            b=i if not j else walk(a,'AC'[j-1])
            if b is None:
                dot(x+13,y,2.4,'#B3C5CD')
                continue
            b%=27 if not j else 9
            row.append(b)
            c,bg=[(blue,pale),(teal,mint),(violet,lilac)][j]
            rect(x,y-22,27,44,bg,4)
            center(x+13.5,y+6,b,16,c,700)
        require(sorted(row)==list(range(27 if not j else 9)))
    finish('Here the inputs are residue labels. Each horizontal move consumes one trit of precision.')


def count():
    head(35,'How far does a V budget take you?',
         'The statements concern different populations. Horizontal distance counts every A and C.',
         'Counting gives a short tail. Construction gives many long flights and a lower bound for all starts.')
    require(2**4*43**5*10**4<29**4*32**5)
    for i,(c,bg,s,label,desc) in enumerate([
        (gold,sand,'≤ 5v / 4','Short arrivals','Their share at a fixed phase falls exponentially with v.'),
        (teal,mint,'3v + 16','Through 31 and 27','At this exact depth the family doubles every nine Vs.'),
        (blue,pale,'≥ 28 / 9','Guaranteed limiting ratio of Xs to Vs','This bound works uniformly over all odd starts above 1.')]):
        y=154+112*i
        rect(40,y,920,96,bg,8)
        center(176,y+59,s,28,c,700)
        text(314,y+38,label,20,navy,700)
        text(314,y+69,desc,17,navy,500)
    finish('A count at a chosen depth and a bound on the greatest attainable depth answer different questions.')


if __name__=='__main__':
    data=census()
    threshold(data)
    transfer(data)
    branching()
    wheels()
    count()
    verify()
    print('PASS | 9.31 to 9.35, wheel ceilings, layer shifts, exact depths and phase permutations')
