"""CH14.5–6. Local cut, five-cell cross and relative prime example."""
from ch14_plate import head, finish, verify, text, rect, line, require, g, navy, teal, grey
from ch04_geometry import center, blue, pale, violet, lilac, mint, gold, sand, dot, rule
from math import hypot

def arrow(x,y,a,b,color):
    z=hypot(a-x,b-y)
    c,d=(a-x)/z,(b-y)/z
    line(x,y,a,y+(b-y),color,2.7)
    for k in (-1,1):
        line(a,b,a-9*c-k*5*d,b-9*d+k*5*c,color,2.7)

def cross():
    head(5,'Two directions, one correction',
         'Each cell transfers a signed amount between two lines. A cut decides which lines to count.',
         'The left diagram shows the two nodes of one cell. On the right each line through a cross has sum one. Subtracting the negative central spin gives a total of three.')
    line(490,155,490,470)
    text(40,170,'01    FLOW AT A CELL',14,teal,700,sp=1)
    text(532,170,'02    A SHARP CUT',14,teal,700,sp=1)
    rect(53,273,263,60,pale,14)
    rect(346,194,61,225,mint,14)
    arrow(62,303,143,303,blue)
    arrow(207,303,296,303,blue)
    arrow(376,410,376,336,teal)
    arrow(376,270,376,204,teal)
    for x,label,col in [(175,'N',blue),(376,'J',teal)]:
        dot(x,303,26,col)
        center(x,310,label,21,'#FFFFFF',700)
    for x,y,label,col in [(97,264,'q−',blue),(269,264,'q+',blue),(420,388,'p−',teal),(420,222,'p+',teal)]:
        center(x,y,label,18,col,700)
    arrow(192,280,351,281,violet)
    arrow(352,325,193,326,violet)
    center(267,227,'net transfer  f',17,violet,600)
    center(260,461,'q− − q+  =  f  =  p+ − p−',21,navy,600)
    for i,j in [(0,1),(1,0),(0,0),(-1,0),(0,-1)]:
        x,y=734+i*73,298-j*73
        col,bg=(violet,lilac) if not (i or j) else ((teal,mint) if j else (blue,pale))
        rect(x-34,y-34,68,68,bg,9)
        center(x,y+8,'+1' if i or j else '−1',24,col,700)
    center(735,459,'1 + 1 − (−1) = 3',21,navy,700)
    line(776,225,829,225,teal,1.8)
    text(838,230,'Prime band',16,teal,600)
    line(849,298,865,298,blue,1.8)
    text(870,304,'Run',16,blue,600)
    line(572,354,695,324,violet,1.8)
    text(533,379,'Subtract',16,violet,600)
    text(533,399,'the centre',16,violet,600)
    finish('With all capacities equal to one, both the cut price and the sum of the five spins are three.')

def example():
    head(6,'Counting around a corner',
         'Read the three primes at 126. Then follow the prime 3 through the next four integers.',
         'The primes 3, 5 and 7 give zero, one, zero at 126. For prime 3 the next four integers give one, minus one, zero, one. Each part costs one and both attain their price.')
    def spin(n,q):
        return int(0<n%q<=q//2)-int(n%q>q//2)
    a=[spin(126,q) for q in (3,5,7)]
    b=[spin(n,3) for n in range(127,131)]
    require(a==[0,1,0] and b==[1,-1,0,1])
    text(40,171,'THE SEVEN CELLS',14,teal,700,sp=1)
    text(643,171,'UPPER BOUNDS',14,teal,700,sp=1)
    rect(105,191,85,244,mint,11)
    rect(195,355,354,80,pale,11)
    for i,j in [(0,j) for j in range(3)]+[(i,0) for i in range(1,5)]:
        x,y=147+90*i,395-82*j
        s=spin(126+i,3+2*j)
        col=teal if i==0 else blue
        center(x,y+8,['0','+1','−1'][s],27,col,700)
        if i==0:
            center(70,y+6,'q = '+str(3+2*j),16,grey,500)
        if j==0:
            center(x,465,126+i,17,navy,600)
    for i in (0,1):
        line(115,272+i*82,180,272+i*82,'#FFFFFF',2)
    for i in (1,2,3):
        line(192+90*i,361,192+90*i,429,'#FFFFFF',2)
    text(228,230,'Prime band',19,teal,700)
    text(228,258,'0 + 1 + 0 = 1',19,teal,500)
    text(228,307,'Integer run',19,blue,700)
    text(228,334,'1 − 1 + 0 + 1 = 1',19,blue,500)
    line(598,156,598,477)
    for i,(name,count,color) in enumerate([('Prime bands alone',5,teal),('Integer runs alone',3,blue),('Mixed cut',2,violet)]):
        y=215+i*89
        text(643,y,name,18,navy,600)
        rect(643,y+12,count*48,19,color,4)
        text(660+count*48,y+29,count,20,color,700)
    text(643,468,'Actual sum  =  2',20,violet,700)
    finish('The two long pieces each carry +1. The mixed cut is sharp for the actual arithmetic spins.')

if __name__=='__main__':
    cross()
    example()
    verify()
