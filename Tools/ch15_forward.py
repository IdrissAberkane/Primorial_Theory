"""Two deterministic Chapter 15 plates from exact placement and prefix counts."""
from ch15_plate import head,finish,verify,require,navy,teal,grey,text,line,rect,g,ROOT
from ch04_geometry import blue,pale,gold,sand,violet,lilac,mint,dot,center
from math import sqrt,log
import sys
sys.path.insert(0,str(ROOT/'Certificates'))
from ch15_forward import curve

def cells():
    head(5,'Nine timings supply both coordinates',
         'Each seed starts at 1, spends 25 Vs and places its single A at a different legal wait.',
         'The nine half-coordinate residues modulo nine supply one A, one C and three V outputs per trit. The Jacobian-weighted masses of the odd and even columns are equal.')
    text(40,167,'PREWAIT AND SEED',14,teal,700,sp=1)
    text(533,167,'CONTINUATIONS AT EACH TRIT',14,teal,700,sp=1)
    line(493,150,493,474)
    rows=[]
    for j in range(9):
        t=1+3*j
        x=(4**(t+1)-1)//3
        y=(2*x-1)//3
        u=(4**(25-t)*(3*y+1)+2)//6
        rows.append(u%9)
        x=40+j%3*144
        y=189+j//3*91
        color,bg={0:(teal,mint),1:(blue,pale),2:(grey,'#E8EDED')}[u%3]
        rect(x,y,132,79,bg,8)
        text(x+12,y+23,'wait '+str(t),14,grey,500)
        text(x+12,y+59,str(u%9),28,color,700)
        text(x+52,y+58,'mod 9',15,color,500)
    require(rows==[5,3,1,8,6,4,2,0,7])
    text(40,477,'The nine residues occur once each.',17,navy,600)
    center(707,211,'Even',17,teal,700)
    center(877,211,'Odd',17,blue,700)
    for i in range(3):
        y=231+i*58
        text(535,y+31,'Trit '+str(i),17,grey,500)
        for x,w,label,col,bg in [(625,163,'1 A',teal,mint),(798,77,'1 C',blue,pale),(878,77,'3 V',violet,lilac)]:
            rect(x,y,w,49,bg,5)
            center(x+w/2,y+31,label,18,col,700)
    text(535,445,'Mass',17,grey,600)
    center(707,445,'3/2',20,teal,700)
    center(877,445,'3/4 + 3/4',20,blue,700)
    center(798,445,'=',19,navy,700)
    finish('After weighting, each of the six joint cells receives exactly one sixth of the total mass.')
def graph():
    head(6,'How accurately must the word price fit?',
         'Joint distance from Haar for the binary model in (19), with one residual trit and s = 9/8.',
         'For an uncorrected exponent the distance approaches one. On the critical scale the distance approaches 0.383. Under compensation the ideal model is exactly Haar.')
    cases=[(gold,'Raw  ·  t = 9/8',lambda m:9/8),(blue,'Critical  ·  t = 1 + 2/(√m log 3)',lambda m:1+2/(sqrt(m)*log(3))),(teal,'Corrected  ·  t = 1',lambda m:1)]
    for i,(c,label,f) in enumerate(cases):
        x=[85,340,723][i]
        dot(x,166,5,c)
        text(x+14,171,label,17,c,600)
    for j in range(5):
        y=420-52*j
        line(95,y,896,y)
        text(79,y+5,f'{j/4:g}',15,grey,500,'end')
    for j in range(9):
        center(95+100*j,449,2**(j+4),15,grey,500)
    center(494,480,'Carrier precision m in bits',16,navy,600)
    for col,name,f in cases:
        prev=None
        for j in range(9):
            m=2**(j+4)
            tv,err=curve(m,f(m))
            require(err<.002)
            x,y=95+100*j,round(420-208*tv,4)
            if prev:
                line(*prev,x,y,col,2.7)
            dot(x,y,4.6,col)
            prev=(x,y)
        text(908,y+5,f'{tv:.3f}',15,col,600)
    finish('At each plotted precision the actual physical packet differs from the model by less than 0.002 in TV.')
if __name__=='__main__':
    cells()
    graph()
    verify()
