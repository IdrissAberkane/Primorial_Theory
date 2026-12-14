"""Working TikZ diagrams preserved from the Logic preparation. Each charts entry pairs the original insertion cue with a diagram."""
charts = {}
def diagram(h,title,s):
 return r'''\par\smallskip\noindent\makebox[\linewidth]{\begin{tikzpicture}[x=1pt,y=1pt,font=\sffamily\fontsize{11.7}{13.5}\selectfont,text=navy]
\fill[paper,rounded corners=5] (0,0) rectangle (516,'''+str(h)+r''');
\node[anchor=west,font=\sffamily\bfseries,teal] at (13,'''+str(h-19)+'){'+title+'};\n'+s+r'''\end{tikzpicture}}\par'''
charts[2]=(r'For shift two',diagram(191,'Which of the fifteen starts also passes the shifted test?',r'''
\foreach \x/\n in {0/11,1/17,2/29,3/41,4/59,5/71,6/101,7/107,8/137,9/149,10/167,11/179,12/191,13/197,14/209}{
  \node[font=\sffamily\fontsize{10.7}{12}\selectfont] at (85+26.6*\x,145) {\n};
  \fill[teal] (85+26.6*\x,120) circle(5.4pt);
  \foreach \y in {90,60}{\draw[line,line width=1.3pt] (85+26.6*\x,\y) circle(4.5pt);}}
\foreach \x in {0,6,12}{\fill[rust] (85+26.6*\x,90) circle(5.4pt);}
\foreach \y/\h/\b in {120/0/15,90/6/3,60/2/0}{
  \node[anchor=west] at (12,\y) {$h=\h$};
  \node at (490,\y) {$\b$};}
\node at (40,145) {$x$};
\node at (490,145) {Hits};
\draw[line] (16,39)--(499,39);
\node[anchor=west] at (12,19) {The three joint starts for $h=6$ are $11,101,191$. Each passes both sieves.};
'''))
charts[3]=(r'\lbl{Why the two',diagram(184,'All 105 addresses modulo $3\\cdot5\\cdot7$',r'''
\foreach \x/\c/\l in {34/navy/3,130/teal/5,226/rust/7,331/line/0}{
  \fill[\c] (\x,131) rectangle +(10,10);
  \ifnum\l=0 \node[anchor=west] at (\x+14,136){Still reading};
  \else \node[anchor=west] at (\x+14,136){Stop at $\l$};\fi}
\node[anchor=west] at (10,101){First zero};
\node[anchor=west] at (10,61){First nonzero};
\foreach \a/\b/\n/\c in {0/35/35/navy,35/49/14/teal,49/57/8/rust,57/105/48/line}{
 \fill[\c] (105+3.7*\a,88) rectangle (105+3.7*\b,114);
 \ifnum\n=48\node at (105+1.85*\a+1.85*\b,101){$\n$};
 \else\node[white] at (105+1.85*\a+1.85*\b,101){$\n$};\fi}
\foreach \a/\b/\n/\c in {0/70/70/navy,70/98/28/teal,98/104/6/rust}{
 \fill[\c] (105+3.7*\a,48) rectangle (105+3.7*\b,74);
 \node[white] at (105+1.85*\a+1.85*\b,61){$\n$};}
\fill[line] (489.8,48) rectangle (493.5,74);
\draw[navy] (491.6,45)--(491.6,31)--(480,31);
\node[anchor=east] at (479,31){1};
\node[anchor=west] at (10,16){One reading leaves 48 possibilities unresolved. The other leaves just one.};
'''))
charts[4]=(r'\lbl{An exact code',diagram(127,r'Bounds from the first answer alone',r'''
\foreach \y/\d/\a/\b in {61/6/260/378,17/2/378/260}{
  \fill[teal] (142,\y+12) rectangle (\b,\y+19);
  \fill[rust] (\a,\y) rectangle (496,\y+7);}
\node[anchor=west] at (10,77){First zero $t$};
\node[anchor=west] at (10,30){First nonzero $s$};
\foreach \x/\l in {142/0,260/{1/3},378/{2/3},496/1}{
 \node at (\x,91){$\l$}; \draw[line,dashed] (\x,82)--(\x,80);}
\node[teal] at (179,51){$1\notin A$};\node[rust] at (473,51){$1\in A$};
\node at (319,51){Overlap};
\node at (319,25){Gap};
'''))
charts[5]=(r'\lbl{Continuity has',diagram(128,r'How much variation is left after identical answers?',r'''
\node[anchor=west] at (13,78){Prefix};
\node[anchor=west] at (94,78){Input radius};
\node[anchor=west] at (233,78){Largest output change};
\foreach \y/\k/\m/\v/\r in {57/2/15/8/0.5333333,37/3/105/48/0.4571429,17/4/1155/480/0.4155844}{
\node at (34,\y){$k=\k$};
\node at (134,\y){$1/\m$};
\fill[teal] (237,\y-5) rectangle (237+305*\r,\y+5);
\node at (459,\y){$\v/\m$};}
'''))
charts[6]=(r'\lbl{The direction',diagram(138,r'Robin thresholds for four integers with largest prime factor $7$',r'''
\foreach \n/\y/\a/\c/\b in {5040/87/454.82/rust/0.45968,10080/66/319.90/teal/0.45066,15120/45/253.46/teal/0.44623,25200/24/153.07/teal/0.43954}{
 \node[anchor=west] at (14,\y){$\n$};
 \draw[line,thick] (133,\y)--(491,\y);
 \fill[\c] (\a,\y) circle(3.9pt);
 \node[\c] at (91,\y){$\b$};}
\draw[navy,line width=1pt] (417.14,12)--(417.14,98);
\node[navy] at (417.14,106){$\omega_F=16/35$};
\node[anchor=west,rust] at (13,105){5040 is outside the test};
'''))
charts[7]=(r'\lbl{A representation',diagram(137,'Three chances to observe a witness',r'''
\draw[line] (22,20)--(193,20)--(193,94);
\draw[line] (22,20)--(22,94)--(193,94);
\draw[navy,dashed] (22,20)--(193,94);
\draw[teal,line width=1.4pt] plot[smooth,domain=0:1,samples=60] ({22+171*\x},{20+74*(1-(1-\x)^3)});
\draw[rust,line width=1.4pt] plot[smooth,domain=0:1,samples=60] ({22+171*\x},{20+74*\x^3});
\node at (22,10){$0$};\node at (106,10){$u$};\node at (193,10){$1$};
\node[anchor=west,teal] at (222,84){At least one passes \quad $1-(1-u)^3$};
\node[anchor=west,navy] at (222,58){One test \qquad\qquad\quad $u$};
\node[anchor=west,rust] at (222,32){All three pass \qquad $u^3$};
'''))
from fractions import Fraction as Q
from math import prod
def grid(a,b):
    # first-nonzero law, using a lower bound with a certified error
    primes=[3,5,7,11,13,17,19,23,29,31,37,41]
    z=Q(0)
    h=Q(0)
    for i in range(len(primes)):
        H=1-Q(1,prod(primes[:i+1]))
        z+=h**a*(H**b-h**b)
        h=H
    assert round(z*1000)==round((z+1-h**b)*1000)
    return float(z)
ns=[1,4,16,64]
s=r'''\node[anchor=west] at (14,118){Size $a$};
\node[anchor=west] at (300,106){The first-nonzero law};
\node[anchor=west] at (300,82){Right \quad more $y$ trials};
\node[anchor=west] at (300,58){Down \quad more $x$ trials};
\node[anchor=west] at (300,27){Values rounded to $0.001$};
'''
for i,a in enumerate(ns):
    y=94-i*23
    s+=r'\node at (32,'+str(y)+'){$'+str(a)+'$};\n'
    s+=r'\node at ('+str(92+i*55)+',118){$b='+str(a)+'$};\n'
    for j,b in enumerate(ns):
        x=92+j*55
        val=grid(a,b)
        s+=r'\fill[teal!'+str(round(11+89*val))+'!white] ('+str(x-26)+','+str(y-10)+') rectangle +(52,20);\n'
        s+=r'\node['+('white' if val>0.53 else 'navy')+'] at ('+str(x)+','+str(y)+'){$'+f'{val:.3f}'+'$};\n'
charts[8]=(r'\lbl{A test for the last',diagram(157,'Chance that the largest $y$ exceeds the largest $x$',s))
charts[10]=(r'The integer stayed',diagram(155,'The compatible residues for the integer five',r'''
\foreach \x in {0,...,14}{
    \pgfmathtruncatemacro{\yes}{(mod(\x,3)==0 || mod(\x,5)==0)}
    \pgfmathtruncatemacro{\yesb}{(mod(\x,3)==2)}
    \ifnum\yes=1 \def\bg{teal}\def\fg{white}\else \def\bg{line}\def\fg{navy}\fi
    \foreach \y in {101,70,39}{
      \pgfmathtruncatemacro{\live}{\y==101 || (\y==70 && \yesb==1) || (\y==39 && \x==5)}
      \ifnum\live=1
        \fill[\bg,rounded corners=2pt] (109+23*\x,\y-10.5) rectangle +(21,21);
        \node[\fg] at (119.5+23*\x,\y) {$\x$};
      \else
        \draw[line] (109+23*\x,\y) -- +(21,0);
      \fi}}
\foreach \y/\t/\m in {101/No readings/{7/15},70/Modulo 3/{1/5},39/Modulo 15/1}{
  \node[anchor=west] at (12,\y){\t};
  \node at (482,\y){$\m$};}
\node[teal,anchor=west] at (13,13) {Green cells pass the test. Each row keeps only the residues still possible.};
'''))
charts[11]=(r'\lbl{When is truth',diagram(136,r'One step of symmetry breaking in the example of Section X',r'''
\draw[line,line width=1.5pt] (78,64)--(136,64)--(170,94) (136,64)--(170,64) (136,64)--(170,34);
\fill[navy,rounded corners=4] (21,49) rectangle (83,79);
\node[white] at (52,64){$7/15$};
\foreach \y/\a/\r in {94/{1}/0,64/{1/5}/1,34/{1/5}/2}{
  \fill[teal,rounded corners=2pt] (170,\y-11) rectangle +(51,22);
  \node[white] at (195,\y) {$\a$};\node[anchor=west] at (227,\y) {$x\equiv \r\pmod{3}$};}
\draw[line] (328,18)--(328,105);
\node[anchor=west] at (340,90){Mean score};
\node[anchor=west] at (340,70){$7/15\longrightarrow 7/15$};
\node[anchor=west,rust] at (340,46){Disagreement};
\node[anchor=west,rust] at (340,26){$112/225\longrightarrow 48/225$};
'''))
charts[12]=(r'The strict bound',diagram(108,r'Unresolved addresses after reading $3,5,7$',r'''
\foreach \y/\m/\c/\l in {60/48/rust/{First zero},30/1/teal/{First nonzero}}{
  \node[anchor=west] at (12,\y){\l};
  \fill[line] (120,\y-8) rectangle +(315,16);
  \fill[\c] (120,\y-8) rectangle +(3*\m,16);
  \node[\c] at (474,\y){$\m/105$};}
'''))
