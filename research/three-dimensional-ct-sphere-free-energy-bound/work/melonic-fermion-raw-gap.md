# Raw melonic fermion gap

Status, 2026-11-15: an elementary analytic comparison proves the target gap for the *raw* Dirac constituent used in [the mixed scalar and Yukawa response](melonic-scalar-network.md#mixed-scalar-and-yukawa-network). The estimate is independent of the sign of a network's interaction weights. It uses the supplied total-stress response decomposition; it does not assign a local stress tensor to an isolated generalized-free fermion. The new derivation awaits independent review.

## Result

Let $D(x)$ be the generalized-free Dirac sphere function with

\[
D(3/2)=0,\qquad
D(1)=\frac{\log2}{4}+\frac{3\zeta(3)}{8\pi^2}=2F_M,
\]

\[
d(x)=-D'(x)=\frac{2\pi}{3}
\frac{\Gamma(x+1/2)\Gamma(7/2-x)}
{\Gamma(2-x)\Gamma(x-1)}.
\tag{1}
\]

The source and determinant convention are those of [the constituent note](melonic-constituent-bound.md). Define

\[
p(x)=\frac12[\psi(x+1/2)+\psi(3-x)
-\psi(7/2-x)-\psi(x)],
\qquad f(x)=4x^2-12x+3,
\]

\[
S_f(x)=\frac{64d(x)}{5\pi^2}
\left[-\frac{f(x)}4p(x)
-\frac{(2x-3)f(x)}{8(x-2)(x-1)}\right].
\tag{2}
\]

This is $S_f$, not the marginality-rearranged $T_f$. The latter subtracts $64d(x)(3/2-x)/(5\pi^2)$ from (2), so its bound alone would be insufficient for the claim below.

For every $1\leq x\leq3/2$, with endpoint products interpreted continuously,

\[
\boxed{
0\leq S_f(x)\leq\frac{832}{15\pi^2}\left(\frac32-x\right),
\qquad D(x)\geq2D(1)\left(\frac32-x\right).}
\tag{3}
\]

Consequently,

\[
\boxed{
H(x):=D(x)-F_sS_f(x)
\geq c_f\left(\frac32-x\right),
\qquad
c_f=2D(1)-\frac{832F_s}{15\pi^2}
>\frac1{25}.}
\tag{4}
\]

Numerically $c_f=0.0793266112022394\ldots$. Thus $H(x)>0$ for $1\leq x<3/2$, while $H(3/2)=0$. No interval scan or numerical quadrature supplies the sign proof.

## Sphere lower bound

Set $t=3/2-x\in[0,1/2]$. Gamma reflection reduces (1) to

\[
w(t):=d(3/2-t)
=\frac{2\pi}{3}t(1-t^2)\cot(\pi t).
\tag{5}
\]

The function $t\cot(\pi t)$ is positive and strictly decreasing in the open interval: its derivative has numerator $\sin(\pi t)\cos(\pi t)-\pi t<0$. The other positive factor $1-t^2$ also decreases. Therefore $w$ decreases, continuously from $w(0)=2/3$ to $w(1/2)=0$.

Since $D(3/2-t)=\int_0^t w(v)\,dv$, its average $D(3/2-t)/t$ is decreasing. Its minimum occurs at $t=1/2$, where the average is $2D(1)$. This proves the sphere inequality in (3).

## Digamma chord

The digamma integral representation gives

\[
p(3/2-t)
=\int_0^\infty ds\,
\frac{e^{-3s/2}-e^{-2s}}{1-e^{-s}}\sinh(ts).
\tag{6}
\]

Its weight is positive and the integral converges throughout $0\leq t\leq1/2$. It follows that this function of $t$ is nonnegative and convex. Its endpoint values are zero and $p(1)=1/6$, the latter following directly from the digamma recurrence. The chord between them therefore bounds it above:

\[
\boxed{0\leq p(3/2-t)\leq t/3.}
\tag{7}
\]

This linear vanishing at the midpoint is needed; the uniform estimate $p\leq1/6$ loses too much near $x=3/2$.

## Tangent bound with the first pole retained

Set $u=x-1\in[0,1/2]$. The positive tangent expansion is

\[
\tan(\pi u)=\frac{8u}{\pi}
\sum_{\substack{m\geq1\\m\text{ odd}}}
\frac1{m^2-4u^2}.
\]

Retain the $m=1$ term exactly. For the others, use $4u^2\leq1$ and

\[
\sum_{\substack{m\geq3\\m\text{ odd}}}\frac1{m^2-1}
=\frac14\sum_{n\geq1}\frac1{n(n+1)}=\frac14.
\]

Thus

\[
\tan(\pi u)
\leq\frac{8u}{\pi}
\left[\frac1{1-4u^2}+\frac14\right].
\]

Combining with

\[
d(1+u)=\frac{2\pi}{3}(1/4-u^2)(3/2-u)\tan(\pi u)
\]

and canceling the pole before taking the endpoint limit gives

\[
\boxed{d(1+u)\leq\frac{u(3/2-u)(5-4u^2)}3.}
\tag{8}
\]

At $u=1/2$ this retains the exact value $d(3/2)=2/3$.

## Polynomial response bound

Let $P(u)=5+4u-4u^2=-f(1+u)>0$. Equation (2) becomes

\[
S_f(1+u)
=\frac{16d(1+u)P(u)}{5\pi^2}
\left[p(1+u)+\frac{1-2u}{2u(1-u)}\right].
\tag{9}
\]

All displayed factors are nonnegative in the open interval. Apply (7), in the form $p(1+u)\leq(1-2u)/6$, and (8). Since $t=(1-2u)/2$, this gives

\[
\frac{S_f(1+u)}t
\leq\frac{32}{15\pi^2}Q(u),
\qquad
Q(u)=\frac{P(u)(3/2-u)(5-4u^2)(3+u-u^2)}{6(1-u)}.
\tag{10}
\]

The remaining inequality $Q(u)\leq26$ follows from the exact factorization

\[
\begin{aligned}
&156(1-u)-P(u)(3/2-u)(5-4u^2)(3+u-u^2)\\
&\quad=\frac{(1-2u)^2}{2}
\left[87-69u-79u^2+34u^3+20u^4-8u^5\right].
\end{aligned}
\tag{11}
\]

The bracket is at least $87-69/2-79/4-8/32=65/2$ on $[0,1/2]$, after dropping its positive cubic and quartic terms. Equations (10)–(11) prove the stress estimate in (3). Direct endpoint limits give $S_f(1)=2$ and $S_f(3/2)=0$.

## Rational sign margin

Only very loose constant bounds are needed:

\[
\frac23<\log2<\frac7{10},\qquad
\frac{49}{5}<\pi^2<10,\qquad
\zeta(3)>\frac65.
\]

For example, the zeta bound follows already from its first sixteen positive terms. The logarithm bounds follow from the $\operatorname{artanh}(1/3)$ expansion, and the stated bounds on $\pi$ are weaker than elementary Archimedean enclosures. They imply

\[
D(1)>\frac{49}{240},\qquad
F_s<\frac{13}{200}.
\]

Hence

\[
\boxed{
c_f>\frac{49}{120}
-\frac{13}{200}\frac{832}{147}
=\frac{1189}{29400}
>\frac1{25}.}
\tag{12}
\]

This proves (4) without treating the decimal value of $c_f$ as a premise.

## Network implication

Whenever a completed melonic stress calculation supplies the raw additive identity

\[
\frac{C_T^{(0)}}{C_{T,s}}
=\sum_a M_aS_b(z_a)+\sum_iN_iS_f(x_i),
\]

with positive field multiplicities, the present result gives

\[
\sum_iN_i[D(x_i)-F_sS_f(x_i)]
>\frac1{25}\sum_iN_i(3/2-x_i)
\]

if at least one active fermion has $x_i<3/2$. No vertex-weight allocation, positivity of the individual interaction weights, or Yukawa-specific rearrangement is used in this step. Combining it with the raw scalar inequality for $1/2\leq z_a\leq3/2$ is therefore legitimate even when a signed network does not admit the earlier positive-vertex proof. Establishing the total-stress projector, source normalization and physical branch for such a signed network remains necessary. The inequality does not cover scalar constituents above $3/2$, where their raw gap has the opposite sign.
