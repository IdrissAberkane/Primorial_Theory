"""Two inverse ACV plates. Recompute the columns of the integer matrix 4P."""

from ch04_geometry import (paper, navy, ink, grey, rule, teal, mint, gold, sand,
                           blue, pale, violet, lilac, line, rect, text, center,
                           right, label, ring, dot, ROOT, require)

from ch07_plate import head, finish, files, verify


def step(row):
    """Integer image of an arbitrary signed column under scaled inverse ACV."""
    q = len(row)
    result = [0]*q
    for u, weight in enumerate(row):
        result[3*u*pow(2,-1,q) % q] += 2*weight
        result[(3*u+1)*pow(4,-1,q) % q] += weight
        result[(u+1)*pow(4,-1,q) % q] += weight
    require(sum(result)==4*sum(row))
    return result


red, blush = '#B53336', '#FCE1E0'


def first():
    cols = []
    mu = [11,8,2]
    require(step(mu)==[4*v for v in mu] and sum(mu)==21)
    for j in range(3):
        mass = [int(j==k) for k in range(3)]
        col = step(step(step(mass)))
        require(col==[3*a+b for a,b in zip(mu,mass)])
        cols.append(col)
    head(10, 'What survives three inverse steps?',
         'Read each column from one starting residue. Of 64 equal units, 63 have the same distribution in every column.',
         'The inverse ACV branches put mass one half at 0, one quarter at 1 and one quarter at the next residue. '
         'After three steps every column has 33, 24 and 6 common units plus one at the starting residue. '
         'The stationary fractions are 11, 8 and 2 over 21, respectively.')
    label(40,166,'ONE INVERSE STEP')
    rows=[('A','1/2','0',blue,pale),('C','1/4','1',teal,mint),('V','1/4','u + 1',violet,lilac)]
    text(40,196,'Label',15,grey,600)
    center(162,196,'Chance',15,grey,600)
    center(276,196,'Image mod 3',15,grey,600)
    for i,(tag,wt,im,col,bg) in enumerate(rows):
        y=211+55*i
        rect(40,y,53,45,col,6)
        center(66,y+30,tag,22,paper,700)
        rect(100,y,235,45,bg,6)
        center(162,y+30,wt,21,col,700)
        center(276,y+30,im,21,col,700)
    line(359,154,359,474)
    label(386,166,'THREE STEPS   /   UNITS OUT OF 64')
    text(386,196,'Final u',15,grey,600)
    for j in range(3):
        center(530+105*j,196,f'Start {j}',15,grey,600)
    center(886,196,'Equilibrium',15,grey,600)
    for i,(clr,bg,tag) in enumerate([(blue,pale,'A'),(teal,mint,'C'),(red,blush,'B')]):
        y=211+55*i
        text(388,y+29,f'{i}    {tag}',20,clr,700)
        for j in range(3):
            x=530+105*j
            rect(x-48,y,96,45,bg,6)
            if i==j:
                center(x-18,y+29,cols[j][i]-1,20,clr,700)
                center(x+20,y+29,'+1',20,violet,700)
            else:
                center(x,y+29,cols[j][i],20,clr,700)
        center(886,y+29,f'{mu[i]} / 21',20,clr,700)
    line(807,181,807,367)
    text(40,405,'u = (x + 1) / 2',19,navy,600)
    text(40,438,'Haar on the binary coordinate',16,grey)
    text(40,462,'selects the branch at each step.',16,grey)
    rect(386,388,573,87,lilac,7)
    text(405,422,'Each column gives 63/64 to equilibrium.',20,navy,650)
    text(405,454,'The last 1/64 stays at the starting residue.',19,violet,650)
    finish('In residue order 0, 1, 2 the shared proportions are 33 : 24 : 6, which reduce to 11 : 8 : 2.')


def second():
    v=[1,-1]+[0]*7
    diff=[]
    for n in range(19):
        require(sum(v)==0)
        diff.append(sum(abs(a) for a in v)//2)
        v=step(v)
    require(diff==[1,4,6,9,7,8,9,6,4]*2+[1])
    bound=[1+3*n for n in range(19)]
    require(all(b>=a for a,b in zip(diff,bound)))
    head(11, 'Exact decay modulo nine',
         'Start at u = 0 and u = 1 modulo 9. Multiply both errors by 4ⁿ to see the repeating part of the decay.',
         'The total variation between the two laws, multiplied by four to the power n, repeats the values '
         '1, 4, 6, 9, 7, 8, 9, 6, 4. The rescaled chance of disagreement on a shared itinerary is 1 plus 3n.')
    label(40,168,'SCALED TOTAL VARIATION')
    text(402,168,'Both laws use the inverse ACV probabilities.',17,grey)
    x=lambda n: 74+47*n
    for n in (0,9,18):
        line(x(n),182,x(n),263,violet,1.3,'4 4')
        line(x(n),306,x(n),320,violet,1.3,'4 4')
        if n<18:
            line(x(n),361,x(n),417-1.42*bound[n],violet,1.3,'4 4')
    for n,value in enumerate(diff):
        h=10*value
        col=violet if n%9==0 else teal
        rect(x(n)-12,304-h,24,h,col,3)
        center(x(n),296-h,value,17,col,650)
    line(49,304,946,304,grey,1)
    label(40,346,'SCALED DISAGREEMENT WITH SHARED LETTERS',gold)
    text(672,346,'One or no A/C letters',16,grey)
    y=lambda v: 438-1.42*v
    for n,v in enumerate(bound):
        if n>0:
            line(x(n-1),y(bound[n-1]),x(n),y(v),gold,2.4)
        dot(x(n),y(v),4,gold)
        if n in (0,9,18):
            center(x(n),y(v)-10,v,17,gold,650)
    line(49,446,946,446,grey,1)
    for n in range(19):
        center(x(n),470,n,15,violet if n%9==0 else grey,700 if n%9==0 else 500)
    text(40,470,'n',16,grey,650)
    finish('At step 9 the total variation is 1/262,144. The two states with shared letters differ with probability 28/262,144.')


if __name__ == '__main__':
    first()
    second()
    require(len(files)==2)
    verify()
    print('PASS | 2 Chapter 7 plates, stationary trit and periodic total variation modulo nine')
