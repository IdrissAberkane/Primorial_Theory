"""Draw the exact capacity and complete-availability examples for Chapter 16 G."""
from ch16_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, pale, mint, blue, paper, violet, gold, sand, dot


def quotas():
    head(13, 'Six parents are forced by six exposed cells',
         'Each parent supplies two consecutive residues. Three missing starts split the circle into triples.',
         'Available pairs begin at 0, 1, 3, 4, 6 and 7. The two outer cells of each triple need their own parent. The nine loads are 1, 2, 1 repeated three times.')
    starts = sorted((25+64*t)%9 for t in (0,2,3,5,6,8))
    require(starts==[0,1,3,4,6,7])
    text(40,172,'OUTPUT PHASE',13,teal,700,sp=1)
    text(40,248,'CVC',18,blue,700)
    text(40,302,'VAVA',18,teal,700)
    text(40,381,'Total load',18,navy,600)
    text(40,458,'Parent start s',16,grey,500)
    for x in range(9):
        cx = 221+82*x+23*(x//3)
        if x%3==0:
            rect(cx-36,192,238,140,'#F0F3F4',10)
        center(cx,173,x,21,navy,700)
        count = 0
        for row, (front, fill) in enumerate(((blue,pale),(teal,mint))):
            cy = 241+54*row
            s = (x-row)%9
            if s in starts:
                count += 1
                rect(cx-30,cy-21,60,42,fill,7)
                center(cx,cy+6,'s = '+str(s),16,front,700)
            else:
                center(cx,cy+6,'–',20,grey)
        require(count==1+(x%3==1))
        if count==1:
            dot(cx,374,21,gold)
        center(cx,381,count,20,paper if count==1 else navy,700)
        rect(cx-32,431,64,40,mint if x in starts else sand,6)
        center(cx,457,str(x) if x in starts else 'absent',15,teal if x in starts else gold,700)
    line(40,412,960,412)
    finish('The count alone allows five pairs. Each orange cell has a unique source, forcing all six pairs.')


def orbit():
    head(14, 'One ordering balances every ternary quotient',
         'At q = 9, choose the five reached parents whose first outputs start at residues 0, 2, 4, 6 and 8.',
         'The selected exchange indices 32, 23, 14, 5 and 77 give adjacent pairs of output phases. Modulo nine the loads are two followed by eight ones. Modulo three they are four, three and three.')
    T = 240
    entries = {}
    for j in range(81):
        x = (2*(16*4**T-4**(T-3*j))-3)//9
        if x%9==7:
            entries[((64*x-7)//9+1)//2%9] = j
    require([entries[2*i] for i in range(5)]==[32,23,14,5,77])
    text(40,174,'EXCHANGE INDEX',13,teal,700,sp=1)
    text(40,234,'Outputs mod 9',18,navy,600)
    text(40,289,'Outputs mod 3',18,navy,600)
    for i in range(5):
        cx=278+150*i
        center(cx,175,'j = '+str(entries[2*i]),18,navy,600)
        for k in range(2):
            for d,cy in ((9,227),(3,282)):
                x=(2*i+k)%d
                front,fill=(blue,pale) if not k else (teal,mint)
                rect(cx-62+65*k,cy-21,59,42,fill,6)
                center(cx-33+65*k,cy+7,x,21,front,700)
    line(40,326,960,326)
    for q,left in ((9,40),(3,676)):
        text(left,357,'LOADS MOD '+str(q),13,teal,700,sp=1)
        for x in range(q):
            n=sum(i%q==x for i in range(10))
            cx=left+22+(63 if q==9 else 100)*x
            rect(cx-21,454-16*n,42,16*n,violet if x==0 else navy,3)
            center(cx,447-16*n,n,16,navy,700)
            center(cx,476,x,15,grey,600)
    finish('Blue marks CVC and green marks VAVA. The extra output falls in phase zero at both resolutions.')


if __name__ == '__main__':
    quotas()
    orbit()
    verify()
