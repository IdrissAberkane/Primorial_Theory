"""Exact shared-expenditure correlations and mismatch chains at a single start."""
from ch12_plate import head, finish, verify
from ch04_geometry import ROOT, center, text, line, rect, teal, blue, navy, mint, pale, gold, grey, sand, require, dot
from fractions import Fraction as F
from itertools import product
from math import comb,isqrt
import sys
sys.path.insert(0,str(ROOT/'Certificates'))
from ch12_branch import X, branch, primes

def branches():
    head(15,'What two branches remember',
         'At x ≡ 1 modulo 3, both V and C spend two binary digits. Only C consumes a trit.',
         'The limiting spins of V and C are read on six equal arcs of a circle. Four arcs give equality and two give opposite signs. The correlation is one third.')
    text(40,166,'ONE UNIFORM ANGLE     /     SIX EQUAL INTERVALS',13,grey,700,sp=1)
    for i in range(6):
        x=192+124*i
        center(x+60,205,['0 to ⅙','⅙ to ⅓','⅓ to ½','½ to ⅔','⅔ to ⅚','⅚ to 1'][i],15,grey)
        signs=[i<3,i%2==0]
        for j,pos in enumerate(signs):
            rect(x,219+j*59,120,54,teal if pos else gold,5)
            center(x+60,254+j*59,'+' if pos else '−',26,'white',700)
        same=signs[0]==signs[1]
        rect(x,343,120,33,mint if same else sand,4)
        center(x+60,365,'Match' if same else 'Differ',15,teal if same else gold,600)
    text(40,252,'C     spin(t)',17,navy,700)
    text(40,311,'V     spin(3t)',17,navy,700)
    text(40,365,'Comparison',15,grey,600)
    for i,(name,frac) in enumerate([('Same sign','2 / 3'),('Different signs','1 / 3'),('Correlation','1 / 3')]):
        x=40+312*i
        rect(x,403,287,68,pale,6)
        text(x+16,443,name,16,navy,600)
        text(x+268,445,frac,21,blue,700,'end')
    finish('A second trit of difference reduces the correlation to 1/9. Unequal binary expenditures give zero.')
    _,table,hist=branch(primes(isqrt(X)))
    pred=[F(0)]*9
    for w in product((0,1), repeat=8):
        p=F(2-w[0],3)
        for i,j in zip(w,w[1:]):
            p*=F(((3,1),(2,2))[i][j],4)
        pred[sum(w)]+=p
    require(sum(pred)==1 and pred[8]==F(1,384))
    head(16,'Disagreements persist along two V rays',
         'Compare C and V from the same input, then advance both branches together through seven more Vs.',
         'A two-state Markov chain has conditional mismatch probability one quarter after a match and one half after a mismatch. Measured counts track its eight-observation distribution.')
    text(40,166,'NEXT COMPARISON',13,grey,700,sp=1)
    for i,lab in enumerate(('Match','Differ')):
        center(195+106*i,202,lab,15,navy,600)
        text(40,249+69*i,lab,16,navy,600)
    for i in range(2):
        for j in range(2):
            x,y=145+106*j,213+69*i
            rect(x,y,101,63,[[teal,sand],[mint,mint]][i][j],5)
            center(x+50,y+41,[['¾','¼'],['½','½']][i][j],25,'white' if not i+j else navy,700)
    text(40,382,'Rows give the current state.',16,grey,500)
    text(40,417,'After a disagreement the chance',16,navy,600)
    text(40,440,'of another doubles, from ¼ to ½.',16,navy,600)
    line(376,156,376,468)
    text(400,166,'MISMATCH COUNT IN EIGHT OBSERVATIONS',13,grey,700,sp=.7)
    for j,(color,lab) in enumerate([(teal,'Measured'),(gold,'Markov'),(blue,'Independent')]):
        x=422+174*j
        rect(x,184,13,13,color,2)
        text(x+20,196,lab,14,grey,600)
    for v in (0,10,20,30):
        y=418-6.4*v
        line(455,y,950,y)
        text(446,y+5,str(v)+'%',13,grey,500,'end')
    for k in range(9):
        x=483+54*k
        for j,(val,color) in enumerate([(hist[k]/sum(hist),teal),(float(pred[k]),gold),(comb(8,k)*2**(8-k)/3**8,blue)]):
            h=max(.7,round(640*val,2))
            rect(x-21+15*j,418-h,13,h,color,2)
        center(x,440,k,15,navy,600)
    center(704,469,'102,948 primes have no neutral observation.',14,grey,500)
    finish('Eight disagreements occur at 305 primes. The limiting probability is 1/384, versus 1/6,561 under independence.')

if __name__=='__main__':
    branches()
    verify()
    print('PASS | six comparison sectors, four transitions and all 256 mismatch words')
