# Primorial Theory

*Coprime arithmetics, hereditary symmetries and the quantitative Haarness of arithmetic volumes*

**Idriss J. Aberkane, Ph.D**

16 December 2026

## Abstract

An integer leaves a residue at every prime. How much of this address can we read before a short interval becomes distinguishable from a complete period? Over a primorial period the Chinese remainder theorem gives every possible address once. A shorter interval can still give each prime almost equal counts while missing most of the joint addresses. This book studies how the answer changes as we vary the population, the observation and the scale.

What could Maxwell’s demon do to concentrate a family of spectra? Keeping the directed successor forces a rotation of the wheel. Every deficit on an interval is an equal surplus outside it. We measure the broken symmetries of a concentrated family and the information gained by locating a member. A separate question asks how much of the original arrangement a reversible sorter must remember. Chapters 2 and 23 connect these questions through Peano rigidity, parking tariffs and the Kolmogorov description of the tensor.

Fix a positive integer $n$ and consider the angles $\{n/q\}$ as $q$ runs through the primes up to $\sqrt n$. The Chinese Central Theorem bounds the counting error in every prime band and angular interval by $O(\pi(\sqrt n)n^{-1/24})$. The denominator here is the size of the full row. In particular its mean angle tends to one half. CH05.THM002 proves a sharper estimate. Further integration and a terminal normalization give the Mersenne half-law in CH23.THM041. Selecting only candidates that survive a factor search changes the population.

In inverse arithmetic trees, we distinguish how many integers arrive, how much weight they carry and when they first appear. At exponent $9/8$, CH24.COR007 proves that full reach from $1$ is equivalent to the limiting share of colour A being at least its share among all positive odds. A small absolute discrepancy leaves the sign undecided. Exponential decay of the weight of late arrivals would still allow permanent omissions.

The last book asks how many translations of an arithmetic volume could exhibit a given failure. It also examines Robin’s strict inequality, and the order in which finite tests recover a logical assertion. A rare set of starts can contain the particular integer under investigation. Every application must account for that possibility.

## One wheel, two questions

Try to find thirty consecutive integers $n$ such that at least one of $n,n+2$ is divisible by $2,3,5$ or $7$. Starting at $72$ works for twenty-nine steps. At $101$ the pair $101,103$ slips through. Starting at $108$ gives a second run of twenty-nine. Can any start do better?

Before testing seven, the only possible first members are $11,17,29$ modulo $30$. A window of length thirty has one of each. Their successive circular gaps are $6,12,12$, so their distances within the window belong to $\{6,12,18,24\}$. None is divisible by seven. The three candidates occupy three distinct places modulo seven. Seven can strike only two, the classes $0$ and $5$. One must pass.

The count gives more. To lose two candidates their difference must be $\pm2$ modulo seven. Among the four distances, only $12$ qualifies. The earlier point then has residue zero modulo seven and starts a gap of length twelve modulo thirty. The two possible earlier points are $77$ and $119$ modulo $210$. Each pair fits in eighteen windows, giving $36$ starts with a single survivor. Write $N_j$ for the number of starts with $j$ survivors. Each of the fifteen passing positions appears in thirty windows, hence
$$
36+N_2+N_3=210,\qquad 36+2N_2+3N_3=450.
$$
It follows that $N_2=108$ and $N_3=66$. A passing position may itself be composite. For instance $209=11\cdot19$ passes all four tests.

The full circle has just two gaps of length thirty, from $71$ to $101$ and from $107$ to $137$. Consequently a uniform start misses for twenty-nine steps with probability $2/210$. In the language of CH25.LEM001 the price of this event is $\log_2 105$ bits. A thirtieth miss costs infinitely much. To answer the same question for a specified start, locate that start on the circle.

## How to read an estimate

**Name the observation.** Put $P=\prod_{q\le p}q$ over primes. On $L$ consecutive integers, $1\le L\le P$, each class modulo a single $q$ occurs either $\lfloor L/q\rfloor$ or $\lceil L/q\rceil$ times. The complete address identifies the integer modulo $P$, so the observed joint law has mass $1/L$ at exactly $L$ sites. Summing its excess over the uniform law gives
$$
\operatorname{TV}=L\left(\frac1L-\frac1P\right)=1-\frac LP .
$$
For the thirty positions above, the joint distance is $6/7$. Both the single-prime counts and the joint distance follow from the same interval. See CH01.PROP001.

**Specify the law.** A translated test moves all sites together. A uniform choice of path can put several units of mass on a single endpoint. In the ACV tree the Hurwitz weight of an odd integer $x$ is $(3x+1)^{-9/8}$ unless the exponent is varied explicitly. Each of these choices answers a different counting question.

**Keep the hypothesis with the conclusion.** A proved implication can have an open premise. For a conjecture the proved portion concerns its reductions, examples or restrictions. An exact computation settles its stated finite experiment. A Lean excerpt checks the displayed declaration under its own assumptions. The prose proof explains how the steps fit together.
