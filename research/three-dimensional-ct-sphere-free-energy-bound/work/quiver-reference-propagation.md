# Propagation of the Cauchy reference kernel

## Result

The positive configuration kernel \(R_N\) of [the equal-rank reference construction](quiver-reference.md) defines a bounded operator even without a fundamental weight on either endpoint. With the full configuration measure

\[
d\mu_N(x)=\frac{d^Nx}{N!},
\]

its uniform row bound is

\[
\boxed{\sup_y\int R_N(x,y)d\mu_N(x)\leq B^N,}
\tag{1}
\]

where the explicit universal constant

\[
\boxed{
B=\frac3{2\pi}
\exp\!\left[\frac23(3-\sqrt3)\sqrt{\frac\pi3}\right]
=1.13400173756\ldots<\frac65.}
\tag{2}
\]

This permits propagation through arbitrarily long strings of unframed equal-rank nodes. For a cycle with \(A\geq1\) framed nodes, \(U\) unframed nodes, and positive framing multiplicities \(M_i\) at the framed nodes, it gives

\[
\boxed{
F_0\geq A\log(N!)+N\left[(A+\sum_iM_i)\log2-U\log B\right].}
\tag{3}
\]

The standard reference-to-original concavity inequality therefore supplies \(F\geq F_0+\langle E_{\rm root}\rangle\), with an explicit absolute normalization even when most nodes have zero framing. The cost of each unframed node is linear in \(N\). Bound (3) alone does not prove the target sphere-to-stress inequality for every such cycle. The derivation awaits independent review.

## Configuration distance

Recall

\[
R_N(x,y)=
\prod_{a<b}2\cosh\pi(x_a-x_b)
\prod_{a<b}2\cosh\pi(y_a-y_b)
\prod_{a,b}\frac1{2\cosh\pi(x_a-y_b)}.
\]

Let \(U(t)=\log\cosh\pi t\). For the signed point measure and its cumulative function,

\[
\nu=\sum_a\delta_{x_a}-\sum_a\delta_{y_a},
\qquad
f(t)=\nu(({-\infty},t]),
\]

the function \(f\) is integer valued, compactly supported, and of bounded variation, with \(\operatorname{TV}(f)\leq2N\). The reference energy is exactly

\[
\mathcal E(x,y):=-\log(2^N R_N(x,y))
=-\frac12\iint U(s-t)d\nu(s)d\nu(t).
\]

Integrating by parts twice, and using

\[
U''(t)=\pi^2\operatorname{sech}^2\pi t,
\qquad
g(t)=\frac\pi2\operatorname{sech}^2\pi t,
\qquad \int g=1,
\]

gives

\[
\boxed{\mathcal E(x,y)=\pi\int f(t)(g*f)(t)dt.}
\tag{4}
\]

The neutral total charge makes the boundary terms vanish. Equivalently the identity can first be proved for smoothed point measures and then passed to the limit; \(U\) is smooth and the cumulative functions converge in \(L^2\).

If both configurations are ordered increasingly, the one-dimensional transport identity gives

\[
\boxed{\|f\|_1=\sum_{a=1}^N|x_a-y_a|.}
\tag{5}
\]

It follows by integrating the number of unmatched ordered points across each cut of the line. The equal unit weights, and hence the integer values of \(f\), will be essential below.

## Positive square-root smoothing

With Fourier phase \(e^{2\pi ipt}\),

\[
\widehat g(p)=\frac{\pi p}{\sinh\pi p}
=\prod_{n=1}^\infty\left(1+\frac{p^2}{n^2}\right)^{-1}.
\]

There exists a symmetric probability density \(h\) with

\[
\widehat h(p)=\widehat g(p)^{1/2},\qquad h*h=g.
\]

For a direct existence argument, each factor \((1+p^2/n^2)^{-1/2}\) is a characteristic function: represent it as a gamma mixture of centered Gaussian characteristic functions. The independent random variables so obtained have summable variances, \(1/(4\pi^2n^2)\), so their sum converges in mean square and has the displayed product characteristic function. Its exponential frequency decay makes the resulting law a continuous density.

The first absolute moment satisfies

\[
\boxed{m:=\int|t|h(t)dt\leq\frac1{\sqrt{12\pi}}.}
\tag{6}
\]

Indeed, \(\log(1+u)\leq u\) in the product formula gives

\[
\widehat h(p)\geq e^{-\pi^2p^2/12}.
\]

The absolute-moment formula for a symmetric probability law is

\[
\mathbb E|X|=\frac1{\pi^2}\int_0^\infty
\frac{1-\widehat h(p)}{p^2}dp.
\]

Replacing \(\widehat h\) by its Gaussian lower bound gives (6), or equivalently the mean absolute value of a centered Gaussian of variance \(1/24\). Tonelli justifies this representation because \(1-\cos(2\pi pX)\) is nonnegative; finiteness also follows from the already established finite variance.

## Integer smoothing inequality

For \(c\geq1\), define

\[
\kappa(c)=2c\left(1-\sqrt{1-1/c}\right).
\]

Then, for every integer \(a\) and every real \(b\),

\[
\boxed{|a|\leq c b^2+\kappa(c)|a-b|.}
\tag{7}
\]

To prove it, reduce by absolute values to \(a=n\geq1\), \(b\geq0\). When \(b\leq n\), the quadratic has minimum \(\kappa n-\kappa^2/(4c)\). The identity \(\kappa-\kappa^2/(4c)=1\), together with \(\kappa\geq1\), makes this at least \(n\). When \(b\geq n\), the expression is at least \(cn^2\geq n\). The case \(a=0\) is immediate.

Apply (7) pointwise with \(a=f(t)\), \(b=(h*f)(t)\). The standard translation estimate for a bounded-variation function gives

\[
\|f-h*f\|_1
\leq\int h(s)\|f-f(\cdot-s)\|_1ds
\leq m\operatorname{TV}(f)\leq2Nm.
\]

Moreover, because \(h\) is symmetric and \(h*h=g\), equation (4) gives \(\|h*f\|_2^2=\mathcal E/\pi\). Consequently

\[
\|f\|_1\leq\frac c\pi\mathcal E+2\kappa(c)Nm,
\]

or

\[
\boxed{
R_N(x,y)\leq2^{-N}
\exp\!\left[\frac{2\pi\kappa(c)m}{c}N\right]
\exp\!\left[-\frac\pi c\sum_a|x_a-y_a|\right]}
\tag{8}
\]

for ordered configurations. This exponential transport estimate controls the integration volume that the diagonal bound \(R_N\leq2^{-N}\) alone cannot control.

## Row and operator bound

The kernel is symmetric in the coordinates of \(x\), so integration with \(d\mu_N=d^Nx/N!\) equals integration over the ordered chamber. Extend that chamber to all of \(\mathbb R^N\) only after using (8). The resulting integrand factorizes, and

\[
\begin{aligned}
\int R_N(x,y)d\mu_N(x)
&\leq2^{-N}e^{2\pi\kappa(c)mN/c}
\prod_{a=1}^N\int_{\mathbb R}
e^{-\pi|x_a-y_a|/c}dx_a\\
&=\left[\frac c\pi e^{2\pi\kappa(c)m/c}\right]^N.
\end{aligned}
\]

Choose \(c=3/2\), so \(\kappa(c)=3-\sqrt3\), and use (6). This proves (1)–(2). The inequality \(B<6/5\) follows from elementary bounds: the exponent in (2) is less than \(0.87\), \(e^{0.87}<2.4\), and \(3/(2\pi)<1/2\). Its decimal value is only an illustration.

Because \(R_N\) is symmetric, the same row bound is a column bound. Schur's test therefore gives the unweighted operator estimate

\[
\boxed{\|T_N\|_{L^2(d\mu_N)\to L^2(d\mu_N)}\leq B^N,
\qquad (T_N\psi)(x)=\int R_N(x,y)\psi(y)d\mu_N(y).}
\]

This is an actual operator bound, rather than an inference from the constant diagonal of the Gram kernel.

## Unframed string

For a string of \(d\) consecutive links, integrate its \(d-1\) interior unframed nodes. The diagonal bound on one link and the row estimate on each remaining link give the pointwise composed-kernel inequality

\[
\boxed{0\leq T_N^d(x,y)\leq2^{-N}B^{N(d-1)}.}
\tag{9}
\]

One can derive this directly with Tonelli by bounding the last link by \(2^{-N}\), then integrating the earlier links sequentially. It also covers \(d=1\).

Break an equal-rank cycle at each framed node. If there are \(A\) framed nodes and \(U\) unframed nodes, the intervening strings have a total of \(A+U\) links and \(U\) interior nodes. Applying (9) to every string and integrating the remaining framed nodes gives

\[
\boxed{
Z_0\leq2^{-NA}B^{NU}
\prod_{i\text{ framed}}\frac{I_{M_i}^{\,N}}{N!},
\qquad
I_M=\int k(x)^Mdx\leq2^{-M}.}
\tag{10}
\]

Taking minus logarithms proves (3). In the one-anchor case, with \(L\) total nodes and \(M\geq1\) fundamentals at the anchor, this reads

\[
\boxed{F_0\geq\log(N!)+N[(M+1)\log2-(L-1)\log B].}
\]

Every unframed Weyl factor is already included in the measure used by the row estimate. The framed factors \(1/N!\) remain explicitly in (10); no normalization is removed.

The pointwise estimate (8), applied before integrating the links, also gives exponential decay in the sum of ordered-coordinate differences along a spanning chain. A fundamental anchor supplies exponential decay in its absolute coordinates. Together these control a norm on the whole configuration space. The reference density is smooth at intra-node collisions, where the added root energy has only logarithmic singularities. Thus its first two root-energy moments are finite, and the pair-coupling differentiation yielding \(F\geq F_0+\langle E_{\rm root}\rangle\) is justified for the anchored cycles covered here.

## Failed sharper induction

The sharper conjectural row bound \(\int R_Nd\mu_N\leq2^{-N}\) would improve the propagation cost substantially, but it is not established here. A tempting one-variable induction for it is false. Its rational version would require

\[
\int_0^\infty\frac{t^{-1/2}p(t)}{\prod_{j=1}^N(t+Y_j)}dt
\leq\pi\sum_{j=1}^N
\frac{p(Y_j)}{\sqrt{Y_j}\prod_{k\ne j}(Y_j+Y_k)}
\]

for positive \(Y_j\) and \(p(t)=\prod_{i=1}^{N-1}(t+X_i)\) with positive \(X_i\). At \(N=6\), all \(Y_j=1\), and all \(X_i=20\), the left side minus the right side equals

\[
\frac{11\,415\,915}{256}\,\pi>0.
\]

This follows by expanding \((t+20)^5\) and integrating its six beta integrals. It refutes that induction step, not the full row conjecture or a permanent comparison. The proof of (1) uses neither of those unproved statements.

## Failed sharper transport estimate

The tempting strengthening \(R_N(x,y)\leq e^{-\pi\sum_a|x_a-y_a|}\) is false. At \(N=2\), take

\[
x=(0,0),\qquad
y=\left(-\frac{\log3}\pi,\frac{\log3}\pi\right).
\]

Then the proposed right side is \(1/9\), while the exact kernel is

\[
R_2(x,y)=\frac{\cosh(2\log3)}{4\cosh^4(\log3)}
=\frac{369}{2500}>\frac19.
\]

The difference is \(821/22500\). The coincident configuration is admissible for the continuous reference kernel, and the strict violation persists under a small separation of the two coordinates of \(x\). More generally, for \(x=(0,0)\) and \(y=(-b,b)\), the ratio \(R_2(x,y)e^{2\pi b}\) tends to two as \(b\to\infty\). Thus the proposed energy lower bound \(\mathcal E\geq\pi\|f\|_1-N\log2\) also fails; its deficit in this example approaches \(3\log2\) at \(N=2\). The weaker estimate (8) and the proved propagation bound remain unaffected.
