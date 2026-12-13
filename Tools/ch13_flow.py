"""Chapter 13, signed composition and a complete sharp cut calculation."""
from collections import Counter
import sys
import ch04_geometry as g
from ch13_plate import head, finish, verify, ROOT
from ch04_geometry import (paper, teal, grey, navy, pale, mint, blue, gold,
                            sand, rule, rect, text, center, line, require,
                            right, dot, ink)
sys.path.insert(0,str(ROOT/'Certificates'))
from ch13_flow import examples, cuts

def charge():
    head(1,'When the order of two moves matters',
         'Start with one unit at each of 0, 1 and 2 modulo seven. Reflect about zero, then shift by two.',
         'The shifted reflection defect and the shift defect are opposite in every cell. Reversing the moves sends all three units to new sites.')
    text(40,166,'SIGNED CHANGE',14,teal,700,sp=1)
    for j in range(7):
        center(369+87*j,166,j,17,navy,700)
    for i,(name,vec) in enumerate(zip(['Reflection only','Move its defect by two','Shift only','Reflect, then shift','Shift, then reflect'],examples())):
        y=(197,256,303,361,447)[i]
        text(40,y+6,name,18,navy,700 if i>=3 else 500)
        for j,c in enumerate(vec):
            x=369+87*j
            rect(x-39,y-20,78,40,[mint if i==3 else '#EFF1EF',pale,sand][c],5)
            center(x,y+7,('0','+1','−1')[c],19,[teal if i==3 else grey,blue,gold][c],600)
    line(40,333,940,333,navy,1.25)
    line(40,401,940,401,rule,1.2,'3 4')
    center(310,309,'+',20,teal,700)
    center(310,367,'=',20,teal,700)
    finish('Transport the earlier charge first. Only the two middle rows add to the zero row.')

def cost():
    data=list(cuts(7,(1,2)))
    table=Counter((k,n) for k,n,c in data)
    require(sum(table.values())==126)
    head(2,'The sharp bound on a seven-point cycle',
         'Each set pays for outgoing steps by one and by two. Each number counts sets of a given size and cost.',
         'A three-point interval and its complement incur three outgoing edges. They realize the maximum ratio of four sevenths.')
    text(42,166,'OUTGOING EDGES',14,teal,700,sp=1)
    text(296,166,'SIZE OF THE SET',14,teal,700,sp=1)
    for i in range(1,7):
        center(90+70*i,200,i,16,navy,700)
    for c in range(2,7):
        y=234+43*(c-2)
        center(85,y+5,c,16,navy,700)
        for i in range(1,7):
            n=table[i,c]; x=90+70*i
            strong=(c==3 and i in (3,4))
            rect(x-32,y-17,64,35,teal if strong else pale if n else '#F0F1EE',4)
            center(x,y+6,n if n else '·',17,paper if strong else navy if n else grey,600)
    require(all(2<=n<=6 for k,n in table))
    center(315,464,'All 126 nonempty proper sets',16,grey,500)
    line(583,153,583,476)
    text(614,166,'EXTREMAL SET    {0, 1, 2}',14,teal,700,sp=1)
    for j in range(7):
        x=635+48*j
        dot(x,237,19,teal if j<3 else pale)
        center(x,243,j,16,paper if j<3 else navy,700)
    for row,(step,starts) in enumerate(((1,(2,)),(2,(1,2)))):
        y=305+row*49
        text(617,y,'+'+str(step),16,grey,700)
        for i,j in enumerate(starts):
            x=635+j*48
            yy=y-6+(i-0.5)*16*(len(starts)-1)
            dot(x,yy,4,teal)
            g.arrow(x,yy,x+48*step,gold)
    line(615,394,957,394)
    center(784,430,'3 × 4   /   (7 × 3)   =   4/7',22,navy,700)
    center(784,462,'Three exits from a set of size three',15,grey,500)
    finish('The best constant is 12/7 for step one alone. Testing both steps brings it down to 4/7.')

if __name__=='__main__':
    charge()
    cost()
    verify()
    print('PASS | signed composition and 126 cuts')
