"""Working TikZ diagrams preserved from the Robin preparation. Each charts entry pairs the original insertion cue with a diagram."""
charts = {}
def diagram(s):
 return r'''\par\smallskip\noindent\makebox[\linewidth]{\begin{tikzpicture}[x=1pt,y=1pt,font=\sffamily\fontsize{11.7}{13.5}\selectfont,text=navy]
''' + s + r'''\end{tikzpicture}}\par'''
charts[1]=(r'\lbl{The question',diagram(r'''
\fill[paper,rounded corners=5] (0,0) rectangle (516,144);
\node[anchor=west,font=\sffamily\bfseries,teal] at (13,123) {One test, three ways to measure it};
\foreach \x/\t/\m/\b in {82/Divisor ratio/{R(n)}/{<e^\gamma\log\log n},258/Logarithmic score/{F(n)}/{<\gamma},434/Half-window mass/{\Pr(Y_n\le 1/2)}/{>e^{-\gamma}/2}}{
\node at (\x,97){\t};
\node at (\x,70){$\displaystyle\m$};
\node[teal] at (\x,45){$\displaystyle\b$};}
\foreach \x in {169,347} {\node[rust] at (\x,62){$\Longleftrightarrow$};}
\node[anchor=west] at (13,16) {All three tests agree on each superabundant integer above 5040. See Section IV.};
'''))
charts[2]=(r'\lbl{Example.}',diagram(r'''
\fill[paper,rounded corners=5] (0,0) rectangle (516,165);
\node[anchor=west,font=\sffamily\bfseries,teal] at (13,144) {Four nested primorials};
\foreach \x/\q in {49/2,88/3,127/5,166/7,205/11}{\node at (\x,119) {$\q$};}
\foreach \y/\w/\c/\p in {20/5/navy/11,45/2/teal/3,70/1/rust/2,95/1/rust/2}{
 \foreach \i in {1,...,\w}{
 \fill[\c,rounded corners=2] (39*\i-8,\y-10) rectangle (39*\i+28,\y+10);
 \node[white] at (39*\i+10,\y){$1$};}
 \node at (253,\y){$\p\#$};}
\draw[line] (287,14) -- (287,127);
\node[anchor=west] at (302,105) {$55\,440=2^4\cdot3^2\cdot5\cdot7\cdot11$};
\node[anchor=west] at (302,77) {$\phantom{55\,440}=11\#\cdot3\#\cdot (2\#)^2$};
\node[anchor=west] at (302,49) {$\phantom{55\,440}=11\#\cdot4!$};
\node[anchor=west,teal] at (302,21) {One digit per coloured cell};
'''))
charts[3]=(r'The density of',diagram(r'''
\fill[paper,rounded corners=5] (0,0) rectangle (516,184);
\node[anchor=west,font=\sffamily\bfseries,teal] at (13,163) {A complete volume for $n=12=2^2\cdot3$};
\foreach \i in {0,...,6}{
 \foreach \j in {0,...,3}{
  \fill[white] (16+27*\i,32+25*\j) rectangle +(25,23);
  \pgfmathtruncatemacro{\isopen}{(\i<4 && \j<3)}
  \ifnum\isopen=1 \fill[teal] (28+27*\i,43+25*\j) circle (5.3pt);
  \else \draw[rust,thick] (28+27*\i,43+25*\j) circle (4.8pt);\fi}}
\draw[teal,line width=1.1pt] (15,31) rectangle (123,106);
\node at (110,15) {7 points of $\mathbb P^2(\mathbf F_2)$};
\node[rotate=90] at (220,81) {4 of $\mathbb P^1(\mathbf F_3)$};
\node[anchor=west] at (249,125) {Ambient space \quad $7\cdot 4=28$};
\fill[teal] (256,98) circle (5.3pt);
\node[anchor=west] at (268,98) {Chart \quad $4\cdot3=12$};
\draw[rust,thick] (256,73) circle (4.8pt);
\node[anchor=west] at (268,73) {Boundary \quad $28-12=16$};
\draw[line] (251,55)--(498,55);
\node[anchor=west,teal] at (249,33) {$\mathsf H_{12}(C_{12})=12/28=3/7$};
'''))
charts[4]=(r'\lbl{No missing',diagram(r'''
\fill[paper,rounded corners=5] (0,0) rectangle (516,102);
\node[anchor=west,font=\sffamily\bfseries,teal] at (13,84) {The first five cells for $n=10\,080$};
\foreach \a/\b/\n in {0/1/1,1/1.5/2,1.5/1.83333/3,1.83333/2.08333/4,2.08333/2.28333/5}{
 \fill[line] (20+\a*206,37) rectangle (20+\b*206,54);
 \node at (20+103*\a+103*\b,65){$d=\n$};}
\fill[teal] (20,37) rectangle (248.78,54);
\foreach \a in {1,1.5,1.83333,2.08333}{\draw[white,thick] (20+206*\a,37) -- +(0,17);}
\draw[rust,line width=1.4pt] (248.78,29) -- +(0,28);
\node[anchor=west] at (16,18) {$Y_n=0$};
\node[rust] at (248.78,17) {$1/2$};
\node[anchor=east] at (494,18) {$H_5/\log\log n$};
'''))
charts[5]=(r'The scores go',diagram(r'''
\fill[paper,rounded corners=5] (0,0) rectangle (516,185);
\node[anchor=west,font=\sffamily\bfseries,teal] at (13,164) {The score on six consecutive records};
\draw[line] (41,42) -- (498,42);
\draw[rust,dashed,thick] (41,126.43) -- (498,126.43);
\node[rust,anchor=east] at (499,139){$\gamma\simeq0.577216$};
\node at (22,48){$.54$};
\node at (22,88){$.56$};
\node at (22,128){$.58$};
\draw[line width=1.2pt,teal] (144,93.86)--(225,74.11)--(306,43.89)--(387,78.68)--(468,88.66);
\foreach \x/\y/\n/\c in {63/133.52/5040/rust,144/93.86/10080/teal,225/74.11/15120/teal,306/43.89/25200/teal,387/78.68/27720/teal,468/88.66/55440/teal}{
 \fill[\c] (\x,\y) circle (4pt);
 \node[\c] at (\x,29){$\n$};}
\node[anchor=west] at (13,11) {The point at 5040 lies outside Robin's test. The horizontal axis gives record order.};
''').replace('(22,48)','(22,48)').replace('(22,88)','(22,88)').replace('(22,128)','(22,128)').replace('(41,42) -- (498,42)','(41,40) -- (498,40)').replace('126.43','122.43'))
charts[7]=(r'\lbl{Matching lower',diagram(r'''
\fill[paper,rounded corners=5] (0,0) rectangle (516,160);
\node[anchor=west,font=\sffamily\bfseries,teal] at (13,141) {Balancing the two leading costs};
\draw[line] (19,26) -- (282,26);
\draw[teal,line width=1.6pt] plot[smooth,domain=0.48:3.3,samples=90] ({80*\x-7},{26+21*(\x+2/\x)});
\draw[navy,line width=1pt] plot[domain=0.48:3.3] ({80*\x-7},{26+21*\x});
\draw[rust,line width=1pt] plot[smooth,domain=0.48:3.3,samples=90] ({80*\x-7},{26+42/\x});
\draw[teal,densely dashed] (106.14,26)--(106.14,85.4);
\fill[teal] (106.14,85.4) circle(3.2pt);
\node[teal] at (106,13) {$\sqrt2$};
\node at (153,13){$2$}; \node at (233,13){$3$};\node at (275,13){$t$};
\node[anchor=west] at (302,115) {$t=x/\sqrt p$};
\node[anchor=west,navy] at (302,90) {Size cost \qquad $t$};
\node[anchor=west,rust] at (302,68) {Truncation \quad $2/t$};
\node[anchor=west,teal] at (302,46) {Sum \qquad $t+2/t$};
\node[anchor=west,teal] at (302,22) {Minimum \quad $2\sqrt2$};
'''))
