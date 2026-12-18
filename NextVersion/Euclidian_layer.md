# The Euclidian layer

Choose an integer $n\ge 0$ and a prime $p$. One Euclidean division gives

$$
n=pq_1+r_0,\qquad 0\le r_0<p.
$$

The remainder $r_0$ is the entry of the **primorial matrix** at $(n,p)$. Dividing it by $p$ locates the same entry on a circle measured in turns. The angle is

$$
\theta_p(n)=\frac{r_0}{p}=\frac{n}{p}-\left\lfloor\frac{n}{p}\right\rfloor.
$$

The quotient $q_1$ tells us how many complete turns preceded that position. Keep dividing the successive quotients by the same prime. With $q_0=n$, write $q_j=pq_{j+1}+r_j$ and $0\le r_j<p$. Each division supplies one more digit. After $k$ divisions,

$$
n=p^kq_k+\sum_{j=0}^{k-1}r_jp^j.
$$

The sum is the least nonnegative residue of $n$ modulo $p^k$. Continuing until the quotient vanishes gives the entire base-$p$ representation of $n$. This is the entry of the **primorial tensor** at $(n,p)$. The units digit of every tensor cell recovers the matrix.

## One integer in three prime bases

| Integer | Prime | First division | Matrix entry | Angle in turns | Tensor entry |
| ---: | ---: | --- | ---: | ---: | ---: |
| 17 | 2 | $17=2\cdot8+1$ | 1 | $1/2$ | $10001_2$ |
| 17 | 3 | $17=3\cdot5+2$ | 2 | $2/3$ | $122_3$ |
| 17 | 5 | $17=5\cdot3+2$ | 2 | $2/5$ | $32_5$ |

The entries at 3 and 5 have the same remainder and different angles. In base 3, the next two divisions are $5=3\cdot1+2$ and $1=3\cdot0+1$. Read the remainders from last to first to obtain $122_3$.

The Peano successor takes 17 to 18. The angle at 3 advances by one third of a turn and returns to zero. The same step takes $122_3$ to $200_3$. The matrix shows the wrap at the units digit. The tensor shows the carry through both trailing digits.

## From division to window counts

Apply the same division to the length of a window of consecutive integers. Write $L=ap+b$ with $0\le b<p$. The $a$ complete turns visit each residue $a$ times. The final $b$ steps visit $b$ successive residues once more, starting at the initial residue of the window.

For example, the eight integers from 17 through 24 have residues $2,0,1,2,0,1,2,0$ modulo 3. Two full turns give two visits to every residue. The last two steps add one visit each to 2 and 0. This count locates the discrepancy from the uniform benchmark $8/3$ in the incomplete turn.
