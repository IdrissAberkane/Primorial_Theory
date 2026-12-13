"""Chapter 17, Part D. Recover both figures from counts on the two small wheels."""
from fractions import Fraction as F
from ch17_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, gold, sand, pale, mint, blue, rule, paper, violet, lilac


def counts(q, base, steps):
    xs = list(base)
    for h in steps:
        xs += [(a+h) % q for a in xs]
    return [xs.count(i) for i in range(q)]


def energy(h):
    return F(len(h)*sum(x*x for x in h), sum(h)**2)-1


def seven():
    head(7, 'Four copies of the same two-point rail',
         'Each switch is used half the time. The steps u and 2u move the rail {0, 1} around seven cells.',
         'Counts and the fraction of input energy retained for three dilations. The second dilation fills every cell. The three fractions average to one eighth.')
    x = [203+47*i for i in range(7)]
    text(40,170,'STEPS',14,teal,700,sp=1)
    for i, t in enumerate(x):
        center(t,170,i,17,navy,600)
    text(580,170,'FRACTION OF ENERGY RETAINED',14,teal,700,sp=1)
    bx = 580
    mid = bx + 15*10
    for i in (0,5,10,15):
        center(bx+15*i,199,f'{i}/80' if i else '0',14,grey,500)
        line(bx+15*i,211,bx+15*i,440,rule)
    base = energy(counts(7,[0,1],[]))
    require(base == F(5,2))
    vals = []
    for u, col in enumerate((gold,teal,blue),1):
        nums = counts(7,[0,1],[u,2*u])
        r = energy(nums)/base
        vals.append(r)
        y = 247+78*(u-1)
        text(40,y+8,f'{u}  and  {2*u}',21,col,650)
        for t, num in zip(x,nums):
            fg,bg = [(gold,sand),(teal,mint),(blue,pale)][num]
            rect(t-20,y-25,40,50,bg,6)
            center(t,y+8,num,21,fg,650)
        width = int(r*80*15)
        rect(bx,y-12,width,24,col,4)
        text(bx+width+13,y+7,f'{int(r*80)}/80',19,navy,600)
    require(sum(vals) == F(3,8) and min(vals)==F(3,80))
    line(mid,213,mid,452,navy,1.8,'4 4')
    center(mid,475,'Mean  =  1/8',17,navy,650)
    finish('The steps 2 and 4 visit all seven cells. Only cell 0 is repeated, so the total variation is 3/28.')


def six():
    head(8, 'A packet that resists every pair of switches',
         'Modulo six the three columns show the retained energy at each order, multiplied by 16.',
         'Each row is one cube. The mixture with weights ten, five and two equalizes all columns. The input with order weights one, eight and eight equalizes all rows.')
    steps = [(1,2),(3,2),(2,2)]
    labels = ['ORDER 2','ORDER 3','ORDER 6']
    xs = [300,442,584]
    for x, name in zip(xs,labels):
        center(x,173,name,15,teal,700)
    text(40,173,'STEPS',14,teal,700,sp=1)
    center(814,173,'SHARE OF DESIGNS',15,teal,700)
    line(684,151,684,466)
    data = []
    for i, ((a,b), num) in enumerate(zip(steps,[10,5,2])):
        y = 217+69*i
        c2,c3,c6 = (energy(counts(n,[0],[a,b])) for n in [2,3,6])
        vals = [16*c2,8*c3,8*(c6-c2-c3)]
        data.append(vals)
        text(40,y+8,f'{a}  and  {b}',21,navy,650)
        for x, v in zip(xs, vals):
            fg,bg = {0:(grey,'#EFF0EE'),1:(teal,mint),3:(blue,pale),4:(violet,lilac),16:(gold,sand)}[v]
            rect(x-61,y-26,122,52,bg,6)
            center(x,y+8,v,23,fg,700)
        center(814,y+7,f'{num}/17',22,navy,650)
    require([sum(a*b for a,b in zip(row,[1,8,8])) for row in data] == [32]*3)
    require([sum(a*b for a,b in zip(col,[10,5,2])) for col in zip(*data)] == [32]*3)
    line(40,399,960,399)
    text(40,429,'INPUT ENERGY',14,teal,700,sp=1)
    text(40,453,'by order',17,grey)
    for x,n in zip(xs,[1,8,8]):
        center(x,448,f'{n}/17',22,navy,650)
    center(814,429,'Common ratio',17,grey,550)
    center(814,461,'2/17',27,teal,700)
    finish('Read across with the input shares or down with the design shares. In either direction divide by 16.')


if __name__ == '__main__':
    seven()
    six()
    verify()
    print('CH17 cube figures OK | 17.7 and 17.8')
