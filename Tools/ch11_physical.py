"""Reproduce the two-run physical energy and covariance plates."""
import sys
from ch11_plate import head, finish, verify
from ch04_geometry import (paper, navy, grey, rule, teal, mint, blue, pale, gold,
                            sand, dot, line, rect, text, center, right, label, ROOT, require)
sys.path.insert(0,str(ROOT/'Certificates'))
from ch11_physical import cell, rows, constant


def correction():
    head(9,'The affine offset links the two waits',
         'From 1, wait before A and again before C. Each entry divides the physical weight by its multiplier estimate.',
         'The four corrections at the first two levels of each lift are shown at s = 9/8. '
         'The product on the main diagonal is 1.02844 times the product on the other diagonal.')
    label(40,165,'PHYSICAL CORRECTION AT s = 9/8')
    data = {}
    center(280,204,'Second wait',17,grey,600)
    center(179,231,'1 V',18,navy,600)
    center(383,231,'4 Vs',18,navy,600)
    for i in range(2):
        y = 247+104*i
        center(60,y+49,('1 V','10 Vs')[i],16,navy,600)
        for j in range(2):
            x = 89+204*j
            col,bg = (teal,mint) if i==j else (blue,pale)
            rect(x,y,180,90,bg,6)
            a = cell(i,j)
            data[i,j] = float(a)**(-9/8)
            require(abs(float(a)**9*data[i,j]**8-1)<1e-12)
            center(x+90,y+27,'Lifts  ('+str(i)+', '+str(j)+')',15,col,600)
            center(x+90,y+62,f'{data[i,j]:.7f}',23,col,700)
    text(40,477,'Rows give the first wait. Columns give the second.',16,grey)
    line(504,150,504,481)
    label(532,165,'PRODUCT OF OPPOSITE CORNERS')
    a = data[0,0]*data[1,1]
    b = data[1,0]*data[0,1]
    for i,(v,col,name) in enumerate(((a,teal,'Short–short and long–long'),(b,blue,'One short and one long'))):
        y = 207+83*i
        text(532,y,name,17,col,600)
        right(960,y,f'{v:.6f}',18,col,700)
        rect(532,y+14,428,18,rule,2)
        rect(532,y+14,round(428*(v-1)/.12,3),18,col,2)
    for i in range(4):
        x = round(532+428*i/3,3)
        line(x,327,x,334,grey,1)
        center(x,353,f'{1+i*.04:.2f}',15,grey,500)
    require(a>b and 1.02843<a/b<1.02845)
    text(532,398,'Ratio of the two products',18,navy,600)
    right(960,398,f'{a/b:.5f}',24,gold,700)
    text(532,440,'Separate prices on the waits cancel from this ratio.',16,grey)
    text(532,466,'With multiplier weights alone it would equal one.',16,grey)
    finish('The two waits reinforce one another. A higher price on either one shortens both on average.')


def response():
    head(10,'The first correction survives a long wait',
         'Set both geometric ratios to 1 − 1/N. The shortfall is N − 1 minus the physical mean lift count at s = 9/8.',
         'At seven increasing values of N the first shortfall approaches 0.075307. '
         'The second shortfall times N and the covariance both approach 0.031548.')
    label(40,165,'MEAN SHORTFALL AND COVARIANCE')
    label(544,165,'TWO ROUTES TO THE SAME LIMIT')
    for x,col,head1,head2 in ((87,navy,'Ratio','index N'),(211,teal,'First','shortfall'),(347,blue,'Second','times N'),(490,gold,'Covariance','of lifts')):
        right(x,204,head1,15,col,600)
        right(x,225,head2,15,col,600)
    line(40,236,493,236)
    line(516,150,516,481)
    L1,L2 = [float(constant(i)[0]) for i in (1,2)]
    X = lambda i: 600+58*i
    Y = lambda t: round(427-6000*t,3)
    for j in range(4):
        y = Y(j/100)
        line(600,y,948,y,rule)
        right(586,y+5,f'{j/100:.2f}',14,grey)
    series = []
    for i,(n,stats) in enumerate(rows()):
        y=260+25*i
        data=[float(stats[0][0]),n*float(stats[1][0]),float(stats[2][0])]
        series.append(data)
        for k,mult in enumerate((1,n,1)):
            lo,hi=stats[k]
            require(round(mult*lo*10**6)==round(mult*hi*10**6))
        right(87,y,n,16,navy,600)
        for x,col,v in zip((211,347,490),(teal,blue,gold),data):
            right(x,y,f'{v:.6f}',16,col,600)
        center(X(i),450,n,14,grey,500)
    line(40,425,493,425)
    rect(37,433,460,37,sand,4)
    right(83,458,'Limit',16,navy,600)
    for x,col,v in zip((211,347,490),(teal,blue,gold),(L1,L2,L2)):
        right(x,458,f'{v:.6f}',16,col,700)
    for j,col,name,x in ((1,blue,'Second times N',545),(2,gold,'Covariance',779)):
        dot(x+5,200,4,col)
        text(x+18,205,name,16,col,600)
        for i,row in enumerate(series):
            v = row[j]
            if i:
                line(X(i-1),Y(series[i-1][j]),X(i),Y(v),col,2)
            dot(X(i),Y(v),4,col)
    line(600,Y(L2),948,Y(L2),navy,1.4,'4 4')
    center(774,478,'Ratio index N',15,grey)
    finish('The covariance has a positive limit. The correlation tends to zero because both variances diverge.')


if __name__ == '__main__':
    correction()
    response()
    verify()
    print('PASS | AC cell, four physical ratios and seven rows of certified response estimates')
