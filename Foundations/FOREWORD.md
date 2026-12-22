# Before Euclid added one

Euclid wanted to prove that there are infinitely many primes. Why did he begin by multiplying primes together?

Give him any finite list of distinct primes. Their product is the smallest positive integer divisible by **every prime on the list**. Now add one. Division by any prime on the list leaves the same remainder, one. The new number is greater than one, so it has a prime divisor. The remainder tells us that this divisor is missing from the list. However long a list we give him, Euclid can show it is incomplete.

This is the argument of Book IX, Proposition 20 of the *Elements*. Give Euclid all the primes through $p$ and the product he uses is what we now call the **primorial** $P=p\#=\prod_{q\le p,\ q\ \mathrm{prime}}q$. His proof needs only one new prime divisor. The number $P+1$ itself can be composite. For example, $30\,031=59\cdot509$.

Euclid could stop as soon as he had found a prime missing from the list. I want to go back to the moment before he added one. What else had he built?

Take $2\cdot3\cdot5=30$. Write thirty and its two neighbours in each of the three bases. Look first at the coloured digit at the end of each numeral.

<!-- fig-F.1 -->

The three zeros in the middle are the reason Euclid chose the product. One step to the right turns all three zeros into ones. One step to the left gives the largest possible final digit in each base. The same argument works with $P-1$ whenever $P>2$.

Now look one digit further to the left in the middle column. We find $1,1,1$. Will the next primorial give four ones? At $210$ the answer is $1,1,2,2$ in bases $2,3,5,7$. We have barely moved our eyes and already there is a question that Euclid’s proof had no need to ask.

**The subject of this book is the whole anatomy of that construction.** Keep every digit. Write out every integer in the block, each in every prime base used to form it. The resulting array is the **primorial tensor**. Its last digits give the **primorial matrix**. Euclid needed just two neighbouring columns of that matrix. What can we discover in the rest of the tensor?

All thirty possible combinations of final digits occur exactly once in the thirty columns from zero to twenty-nine. Their order is rigid. Their higher digits record the carries. Adjoin seven and each old combination returns seven times, once with each possible new final digit. Out of this one construction come questions about symmetry, information, prime pairs and even the difference between being almost certain and having a proof.

## A name for the inquiry

I call an object of thought a *noema*. Its plural is *noemata*. I call the systematic exploration of such objects **noematics**. Primorial Theory is one fruit of that undertaking. The distance between these two projects is worth keeping in mind. All nine books grew from a neighbourhood of a single object.

Imagine a reader who has just understood Euclid. Give that reader a blank sheet with thirty columns. The proof has ended. What instruction would lead the reader to fill in that sheet, turn it over to look for mirrors, or stack a second sheet beneath it with seven times as many columns? Each operation is elementary once somebody has thought to ask for it.

Here is what troubles me about the two millennia separating us from Euclid. A construction may be taught to generations, worked on by gifted people and used in a great many proofs, while the habit of exploring its whole neighbourhood remains optional. I wish we had made that habit systematic from the outset. How many other objects do we carry past the same turning every day?

I use the expression *mental vicariance* for the separation that lets a technique flourish in one region of thought while it is scarcely imaginable in another. Think of a metallurgist in the pre-Columbian Andes. A technique can be familiar in one workshop and unknown across a mountain range. In the life of ideas the two workshops can belong to the same person. The point of noematics is to find the passes and to make it a habit to cross them.

> Where we lack speech, let us invent a language. Where words still fail, let us draw, turn, superpose and imagine. Where even a mental object eludes us, let us study the shape of the difficulty.

That is my answer to the closing injunction of Wittgenstein’s *Tractatus Logico-Philosophicus*. The last case interests me most. We can sometimes describe a whole family of operations before we can picture the object on which they act. Performing those operations may be how we first acquire the object.

## The object, in full

Read down a column of the opening plate. Every cell contains the same integer, written in a different prime base. Read across a row and you watch a counter advance, with a different rhythm of carries in each row. Now consider the digits inside a cell. We have three directions in which to travel. Choose the integer $n$, the prime $q$, and the digit place $j$ counted from zero at the right.

$$
T(n,q,j)=\left\lfloor\frac{n}{q^j}\right\rfloor\bmod q,
\qquad n=\sum_{j\ge0}T(n,q,j)\,q^j .
$$

This is the **primorial tensor**. For a nonnegative integer its cell at $(n,q)$ is the entire base-$q$ numeral, with zeros understood beyond the leading digit. A cut through the units place gives the **primorial matrix**. One column of that matrix is the **residue spectrum** $\Sigma_p(n)=(n\bmod q)_{q\le p}$, with $q$ running over primes. Retaining the last $k_q$ digits gives the finite precision tensor of Chapter 1, with entries $n\bmod q^{k_q}$.

Try the cut on zero and thirty. Their spectra through five agree. Their full numerals differ in every base. The question *what did we keep?* will recur whenever this book speaks of symmetry, nestedness or mixing.

A particularly revealing cut is the one marked in colour below. Call a column **coprime to the primorial** when none of its units digits is zero. Fold a strip of $30\,030$ consecutive integers into rows of $210$. The row length is itself a primorial. Look across the folds, then down them.

<!-- fig-F.2 -->

Halfway from zero to thirty thousand and thirty, $15\,015=3\cdot5\cdot7\cdot11\cdot13$. Its binary numeral ends in one. Each of the other five numerals ends in zero. Its two nearest neighbours are even. Two steps out, both columns are coprime to the primorial. The little matrix beneath the block lets us read this symmetry digit by digit.

Each row has $(2-1)(3-1)(5-1)(7-1)=48$ possible positions after the tests through seven. Fix one of them, say $a=1$. The integers beneath it are $a+210j$ with $0\le j<143$. Since $210$ is invertible modulo both $11$ and $13$, these integers visit each pair of residues at the two new primes exactly once. Of those $143$ positions, $130$ survive eleven and $120$ survive both primes. This holds in every one of the $48$ eligible columns.

Reading the same array horizontally gives between $36$ and $44$ survivors per row through thirteen. Vertically the count is always $120$ on an eligible column. Here is a question about **mixing** that a picture can put to us with considerable precision. When we change the direction, size or position of the region we sample, how much balance do we retain?

## Two principles of arithmodynamics

**Conservation.** Count every integer once in a complete block of length $P$. The Chinese remainder theorem assigns exactly one integer to each possible residue spectrum. The resulting uniform law is Haar measure on the finite product of residue groups. Slide the whole block one step. The departing and entering columns have identical spectra. Every count is conserved.

**Entropy growth.** Adjoin the next prime $r$. Each old address $a$ lifts to $a,a+P,\ldots,a+(r-1)P$. The new coordinate visits all $r$ values, since multiplication by $P$ permutes residues modulo $r$. Forget that coordinate and we recover exactly the old law. Read it and the entropy of the complete block increases by $\log r$.

$$
\mathcal S_{rP}=\log(rP)=\mathcal S_P+\log r .
$$

In the second plate, thirteen copies of the old spectrum become one complete spectrum at the next resolution. The extra information was there in the higher digits all along. Indeed, any one *full* numeral determines all the others. The independence asserted by the Chinese remainder theorem belongs to the residue coordinates. For longer digit windows the corresponding full period is $\prod_q q^{k_q}$.

These are the two principles behind the thermodynamic metaphor I call *arithmodynamics*. Their hypotheses give the metaphor its usefulness. Keep a sample fixed and the gain is the conditional entropy of the new digit given the old spectrum. It can be zero. In the first thirty integers, for instance, the old spectrum through five already identifies the integer. Reading seven adds no information about which integer we chose.

## What can Maxwell’s demon move?

Imagine asking Maxwell’s demon to bring a scattered family of spectra together in one corner of a primorial block. I want to know what freedom the demon has, where the displaced spectra go and how much information the operation requires.

**The Euclidian layer.** How many turns have we made, and where have we stopped? Divide 17 by 3. Five turns are complete and two steps remain. The same two is a matrix entry, the last digit of $122_3$ and the numerator of the angle $2/3$. Divide the quotient again and the next digit appears. Division gives us a way to count a missing population too. Eight consecutive integers visit every class modulo three twice. Only the two remaining visits can upset the balance.

**The Peano layer.** Place a mirror at zero and another halfway between zero and one. Their actions on a residue circle are $R_0(x)=-x$ and $R_1(x)=1-x$. Apply either mirror twice and you return. Apply them in succession and you obtain the Peano step.

$$
R_1R_0(x)=x+1,\qquad R_0R_1(x)=x-1 .
$$

The mirrors are involutions. Their composition in the first order gives the successor. A forward step carries into the next place when the units digit is already maximal. A backward step borrows when the units digit is zero.

On the circle of thirty residue spectra, let the demon put the spectrum of zero at position seven. Where can it put the spectrum of one? If it respects the successor, the answer is eight. Two must go to nine, and so on around the circle. Once the demon has chosen the first position, **every other position is forced**. This is Peano rigidity. At any finite resolution the only rearrangements preserving every directed step are rotations. A rotation carries all the gaps along with it. Six equally spaced marks stay equally spaced.

**The parking bill.** The demon cannot delete a spectrum from a complete block. It must park it somewhere. Mark six spectra among thirty. At that density we expect two marks in ten places. If ten places contain none, the other twenty contain six where we expected four. The two missing marks can be accounted for exactly. That is what I mean by *parking*.

Consider the extreme case in which the six marks are already consecutive. Arrange the thirty places in rows of six. Each vertical column now consists of the five integers with the same remainder on division by six. Rotate the marks and watch what happens in each column.

<!-- parking-table -->

Exactly one mark survives in every column. For example, the five places in the column headed two are $2,8,14,20,26$. Start at the marked one and choose uniformly among the five moves $0,6,12,18,24$ around the wheel. Four moves take you outside the family. The **symmetry tariff** is $4/5$. If you know the run and are told the remainder of a hidden marked integer, you can pick it out of five candidates with certainty. The **information tariff** for that reading is $\log_2 5$ bits. Chapter 23 computes both prices for general families.

**The Kolmogorov layer.** How large a book would it take to store the primorial tensor? Give me an integer, a prime base and a digit position. I can print the digit by division. Give me a starting point, a direction and a length, and I can print the entire line. Printing a billion consecutive digits can take fewer instructions than describing a route through a hundred hand-picked ones. This is the sense in which the tensor is compressible anywhere, in any direction. For a more intricate path I need its rule. If the path was chosen point by point, the list of choices may be the largest part of the description.

Now give the demon a power that Peano rigidity forbids. Let it gather **any** six marks into one run. Ask it to undo the operation tomorrow. What must it remember?

There are $593\,775$ ways to mark six of thirty places. Once the demon has gathered the marks, the visible run has only thirty possible starts. Even if it chooses the start to help it remember, a record of fourteen bits would distinguish only $30\cdot2^{14}=491\,520$ inputs. **Fifteen extra bits suffice.** Number the original patterns from zero, divide the number by thirty, use the remainder as the start of the run and keep the quotient. Multiply the quotient by thirty and add the start to recover the original number.

Here is the second parking problem. The demon can draw six consecutive marks with a very short instruction. To reverse the sorting, it must also retain which of the original patterns it received. It can put that information in a lookup table, in labels travelling with the marks or in its own memory. If it always parks the run at zero, the record alone must distinguish all $593\,775$ inputs and needs twenty bits at fixed width. We can now ask the question for a single arrangement. Once I have seen the run, how hard is it to describe the marks as they were? Whatever I still need to learn must be recoverable from the demon’s record. A simple original pattern may need only a few words.

**The Noetherian question.** What does this motion conserve? Shift the thirty columns from $0,\ldots,29$ to $1,\ldots,30$. Everything in the interior cancels when we subtract the counts. Only the arrival of thirty and the departure of zero survive. The matrix through five sees no change. Seven sees a loss at zero and a gain at two. A broken symmetry has left a record at the boundary, and we know exactly where to read it.

**The de Finetti question.** Hide either $1$ or $29$ with equal chances. Each time, draw a prime uniformly from $2,3,5$ with replacement. Is the last digit divided by its base strictly below one half? For $1$ the answer is yes in two bases. For $29$ it is yes in none. The chance of yes is $1/3$, yet the chance of two yeses is $2/9$. The answers are exchangeable. What binds them together is the unseen integer. Before assigning a probability to a pattern of digits, tell me what you have chosen to hide and what you have chosen to draw.

**The Gödel question.** Suppose a rule picks out a family of columns. Encode its instructions as an integer, using prime exponents. The description now has a column of its own. Does the rule accept that column? In Chapter 23 a selection of rows becomes a word of arithmetic instructions, and we can ask whether its own code can carry them out.

**The Galois layer.** Which changes of viewpoint preserve an equation? For example, take a quadratic with coefficients in a finite prime field. Raising both roots to the power of that prime either fixes them or exchanges them. The ratio of two nonzero roots then goes to itself or to its inverse. We shall use this choice to narrow the search for a divisor of a Lucas or Pell number.

**The Ramsey layer.** Which regularities survive an arbitrary colouring? Join six columns in pairs and colour each joining line red or blue according to any test. At one column at least three lines have the same colour, say red. If any two of their other ends are joined in red we have a red triangle. If none are, the three ends make a blue triangle. A pattern is forced. Its colour and its location are still free. An arithmetic problem may prescribe both.

Put these questions together. Euclidean division supplies the digits and angles. Peano fixes the order of the columns. The Noetherian calculation tells us where to look for a change. De Finetti asks what we can infer about a hidden column. Kolmogorov asks how briefly we can describe our choice of columns. Gödel lets us put the description back into the tensor as a new integer. We can now ask all the questions again about that integer.

## What would a counterexample cost?

Take an interval, the possible summands of an even number, or the histories that can reach a given height in an arithmetic tree. Each is an **arithmetic volume** once we say which objects count and how we weight them. Follow it through successively finer observations. This is a filtration. Much of the art of Primorial Theory lies in finding the filtration in which a familiar question about integers becomes a precise question about Haarness.

For a distribution $\mu$ on $Q$ addresses, the entropy missing from the uniform law $U_Q$ is its **negentropy**. With natural logarithms,

$$
\mathcal N_Q(\mu)=\log Q-\mathcal S_Q(\mu)
=\sum_{\mu(a)>0}\mu(a)\log\frac{\mu(a)}{1/Q}.
$$

If we retain only an event of uniform frequency $u>0$ and give its members equal weight, every retained address has gained the same factor $1/u$. The cost is $\log(1/u)$. A reader can compute it before opening the first chapter.

Consider **twin primes**. On the circle of length $210$, cross out $n$ whenever $n$ or $n+2$ is divisible by $2,3,5$ or $7$. Only two starting places give twenty-nine consecutive crosses. They are $72$ and $108$. Conditioning on such a start costs $\log 105$ in natural units, or $\log_2 105$ bits. Extend the run by one and no start qualifies. The opening problem after this foreword explains why. The small wheel teaches us how to price a gap in a sieve. Deciding what happens at a particular large integer also requires us to locate that integer.

For **Polignac**, the two endpoints of a prescribed even gap must be prime and every interior integer must be covered by a reason for compositeness. For **Goldbach**, hold the barycentre fixed and move the two summands symmetrically. A counterexample would require every admissible pair to fail. Chapter 25 asks how large a departure from the reference law each failure would require.

The **Riemann hypothesis** enters by a different door. Write $\sigma(n)$ for the sum of the divisors of $n$. Chapter 26 builds a volume of $\sigma(n)$ equally weighted places and singles out $n$ of them. Conditioning on these places costs exactly $\log(\sigma(n)/n)$. By Robin’s criterion the Riemann hypothesis is equivalent to the following strict bound, with Euler’s constant $\gamma$.

$$
\log\frac{\sigma(n)}{n}-\log\log\log n<\gamma
\qquad(n>5040).
$$

Levent Alpöge and Claude proved the Riemann hypothesis and formalized their proof in Lean. This settles the sign. We can now ask how the same strict inequality appears in a divisor count, a harmonic interval and a waiting time.

For **Collatz**, the volume consists first of legal histories. A path in the inverse arithmetic uses letters $A,C,V$. Count the horizontal letters $A,C$ together and one gets the Pascal filtration. Count the vertical letters $V$ and one gets the Muhammad filtration. The two cuts partition the same histories in different ways. Asking how many distinct integers they reach gives the Pascal–Muhammad method its purpose. If two histories arrive at the same integer, the integer occupies only one place. This is why the book keeps track of paths and endpoints separately.

These examples explain the ambition of this volume. It offers tools for finding a cost, a symmetry or an exact equivalent of a question. A finite obstruction, a conditional estimate and a proof for every integer have different force. The reader should be able to tell at every stage which one has been obtained.

## When can we know?

Follow the filtration far enough and the question changes again. If a statement is true on almost the entire volume we can still see, when may we stop reading?

Woodin’s work on invariance under forcing inspired a comparison with *essential truth*, discussed in Chapter 27. I want to take the inquiry beyond the stability of an answer under extension. How much information does the answer require? How long can its discovery take? Can a finite observation ever compel it? This is the passage to **Primorial Logic**.

Imagine an address with one residue for every odd prime. Ask whether it lies outside the addresses of ordinary integers. There are only countably many integers, and each individual address has Haar measure zero. The answer is therefore yes with probability one. Give me the residues at any finite list of those primes. By the Chinese remainder theorem an ordinary integer fits every one of them. The answer still has probability one, and that particular integer still answers no.

So a score can be perfect after every finite reading while certainty never arrives. The very theorem that guaranteed perfect balance at the beginning now tells us why we cannot stop. I find this return of the Chinese remainder theorem, in a question about knowledge itself, one of the most beautiful consequences of the journey.

## An integral over the thinkable

What would it mean to bring the same discipline to the study of noemata? Integration suggests an answer. One learns to account for a volume by cutting it into pieces, checking for overlaps and confining the error between two bounds. In noematics the volume to be explored is a region of the thinkable. Even the choice of its coordinates may be a discovery.

Here is a small test of that ambition. Suppose I tell you that I examined every eligible column of the second plate and found exactly $120$ survivors in each. I can show you the count, reproduce it, and give you a proof. Have I exhausted the picture? A child can turn the page a quarter turn and ask a question my proof has left untouched. The numbers $36$ and $44$ are waiting in that direction.

Popper taught us to ask what could refute an assertion. I would go further than falsifiability as a criterion of science. My proposal is that an inquiry is scientific insofar as it is **absolutely systematic**. I want an inquiry to be *integrally tight*. Show the region you set out to explore, the operations by which you traversed it, the parts counted twice, and the size of what escaped you. Where you can bound the omission, make the bounds meet to any prescribed tolerance. Where you cannot yet measure it, make the missing direction visible. A refutable assertion can occupy a single square of the chart. What method led us to examine the neighbouring squares? The demand applies even to the way we chose the region.

I offer this as a philosophical programme. I do not have a measure of the universe of thought. I do have an instance in which changing one’s way of looking at an object creates whole new regions to explore. That is why this book bears the version number **v0.2**. It can and must be enriched. Each edition will keep a history of its changes in Git. A correction should leave the earlier reading recoverable. A new proof should tell us which earlier arguments it strengthens. A new angle should be able to change the map of the book.

I think of the distance from Euclid’s proof to the sustained study of this tensor as an ocean we might have crossed long ago. Its peculiar beauty is that our own habits of thought determined so much of its width. Each time we let a familiar use harden into the only imaginable use, the opposite shore receded. On the page, the distance from Euclid’s construction to the object of this book is the space it takes to write out a single row.

Let us write it out.
