"""Draw the extrema in Figure 16.9a directly from the finite certificate."""
import sys
import ch16_plate as plate
from ch04_geometry import ROOT, navy, teal, grey, gold, blue, mint, sand, pale, center, text, line, rect
sys.path.insert(0,str(ROOT/'Certificates'))
from ch16_conditioning import example


def plot():
    c, best, worst = example()
    plate.head('9a','Where should the ninth unit go?',
               'Row 2 modulo 12. The dashed line marks the uniform target of three units per output.',
               'Eight units survive. Adding one to output 10 gives a variation of one ninth. '
               'Adding it to output 2 instead gives two ninths.')
    for i,(title,p,ink,tint,caption) in enumerate([
            ('Surviving addresses',c,blue,pale,'8 units kept out of 12'),
            ('Add to output 10',best[1],teal,mint,'Minimum error   1 / 9'),
            ('Add to output 2',worst[1],gold,sand,'Maximum error   2 / 9')]):
        x = 188 + 312*i
        center(x,175,title,20,navy,650)
        for j,count in enumerate(p):
            xx = x+80*(j-1)
            for k in range(count):
                y = 382-33*(k+1)
                rect(xx-29,y,58,29,blue if k<c[j] else ink,3)
                if k>=c[j]:
                    center(xx,y+21,'+1',16,'#FFFFFF',700)
            center(xx,368-count*33,count,19,ink,700)
            center(xx,409,(2,6,10)[j],17,grey,600)
        line(x-132,281,x+132,281,navy,1.8,'5 4')
        line(x-132,382,x+132,382)
        rect(x-137,431,274,42,tint,6)
        center(x,458,caption,18,ink,650)
    plate.finish('Of the four units available, three are needed outside the row. The last unit determines the error.')
    plate.files['CH16-09a.svg'] = plate.files.pop('CH16-9a.svg')
    plate.verify()


if __name__ == '__main__':
    plot()
    print('PASS | Figure 16.9a. Accessible row and extremal distributions.')
