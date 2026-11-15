# Stress tilt and quiver transfer

## Result

The stress tilt gives a controlled gluing theorem that proves the target for two boundary classes at every length:

* An equal-rank \(U(2)\) cycle with at least one fundamental hypermultiplet somewhere on the cycle, allowing arbitrarily many unframed nodes.
* An equal-rank \(U(2)\) linear chain with two fundamentals at each endpoint and none in its interior. Every node of this chain is balanced.

Additional conventional hypermultiplets preserve both conclusions. Use the standard massless, zero-FI \(\mathcal N=4\) localization/SCFT interpretation, the full product-unitary global form, no Chern–Simons/BF phase, and every free or topological factor. The derivation awaits independent review.

The proof combines exact variational and transfer identities with a finite outward-interval certificate for a two-particle kernel majorant. It evaluates no quiver matrix integral. The [smooth-reference volume counterexample](balanced-reference-normalization.md), including its fully balanced 300-node chain, does not obstruct this construction: the physical transfer kernel retains the root repulsion.

The same gluing theorem applies conditionally at general rank if the corresponding positive transfer operator is a contraction. That operator estimate remains unproved for \(N\geq3\); the universal CFT proposition is unresolved.

## Normalized stress tilt

Let \(d\mathfrak m\) include the full fixed Weyl measure, and write the physical positive integral as

\[
Z=\int e^{-S}\,d\mathfrak m,
\qquad S=S_0+E,
\qquad H=\frac{\pi^4}{3}C_T=\langle\mathscr H\rangle.
\]

Here \(\mathscr H\) is the insertion after the dilation Ward identity. Its mean is the physical stress response, but exponentiating it below is only an auxiliary operation; it is not identified with the physical partition function at finite squashing.

Set \(\alpha=3k_s/\pi^4\), and define

\[
\mathfrak Z_\alpha=
\int e^{-S+\alpha\mathscr H}\,d\mathfrak m,
\qquad \mathfrak F_\alpha=-\log\mathfrak Z_\alpha.
\]

For each fixed finite quiver, \(\mathscr H\) is bounded by its finite matter and root counts, so this integral converges whenever \(Z\) does. Jensen's inequality gives

\[
\boxed{F-k_sC_T\geq\mathfrak F_\alpha.}
\tag{1}
\]

More precisely, if \(p\) and \(p_\alpha\) are the normalized measures before and after tilting, then

\[
F-k_sC_T=\mathfrak F_\alpha+D_{\rm KL}(p\Vert p_\alpha).
\]

Thus \(\mathfrak Z_\alpha\leq1\) is a sufficient absolute normalization condition. All constants in \(d\mathfrak m\) are retained; an independent rescaling of the sphere amplitude would change this condition.

## Joint root and graph energy

The established configuration inequality is

\[
\mathscr H\leq AE+C-\mathscr G,
\qquad C=\sum_iB(N_i)+a_0h,
\qquad \mathscr G\geq0,
\qquad \alpha A<1.
\]

Consequently, with \(c=1-\alpha A>0\),

\[
\mathfrak Z_\alpha
\leq e^{\alpha C}
\int e^{-S_0-cE-\alpha\mathscr G}\,d\mathfrak m.
\]

Define the free energy of the remaining integral by \(F_{c,\alpha}\). Then

\[
\boxed{F-k_sC_T\geq F_{c,\alpha}-\alpha C.}
\tag{2}
\]

This retains both positive terms in the stress-energy criterion inside the integral. It is also the Gibbs variational bound obtained from the relative entropy with respect to the smooth reference measure. The reference is convergent, and \(E,\mathscr G\geq0\), so every displayed integral is finite.

The joint reference action has the positive spectral representation

\[
S_0+\alpha\mathscr G-s_0
=\int_0^\infty
\left[\frac1{\omega\sinh(\pi\omega)}
+\frac\alpha\pi\widehat a(\omega)\right]
\mathscr Q(\omega)\,d\omega.
\]

At a balanced non-Abelian node, the traceless split \((u,-u,0,\ldots)\) gives

\[
\mathscr G=6a_0-8a(u)+2a(2u)
=\frac{\pi^2-6}{4}u^4+O(u^6).
\]

Thus the extra graph term strengthens the quartic confinement while preserving the absence of a quadratic term. The retained \(cE\) separately preserves a positive logarithmic repulsion at collisions. These are the terms an integrated comparison can use after a normalized product-secant reference has failed.

## Physical transfer kernel

Work on the ordered chamber

\[
\Omega_N=\{x_1<\cdots<x_N\},
\qquad d^Nx.
\]

This measure includes the standard Weyl normalization: integrating a symmetric function on \(\Omega_N\) equals integrating it on \(\mathbb R^N\) with \(1/N!\). Define

\[
k(x)=\frac1{2\cosh\pi x},
\qquad
D_N(x,y)=\det[k(x_a-y_b)]_{a,b=1}^{N}.
\]

The hyperbolic Cauchy identity gives

\[
D_N(x,y)=\Delta_s(x)\Delta_s(y)
\prod_{a,b}k(x_a-y_b),
\quad
\Delta_s(x)=\prod_{a<b}2\sinh\pi(x_b-x_a)>0.
\]

Consequently \(D_N\geq0\) on the ordered chambers, and one link carries half of the vector factor at each endpoint. Let \(a,b\) denote the same logarithmic-coordinate stress kernels as before, and set

\[
\boxed{
T_{\alpha,N}(x,y)=D_N(x,y)
\exp\left\{\alpha\left[
N+\sum_{a<b}\bigl(b(2\pi x_{ab})+b(2\pi y_{ab})\bigr)
+\sum_{a,b}a(2\pi(x_a-y_b))
\right]\right\}.}
\tag{3}
\]

The even kernels make the sign convention for \(x_{ab}\) immaterial. Define a framing multiplication operator by

\[
W_{\alpha,M}(x)=
\prod_a k(x_a)^M
\exp\left[\alpha M\sum_a a(2\pi x_a)\right].
\tag{4}
\]

For a cycle with equal gauge rank and framing multiplicities \(M_i\), its exact stress-tilted partition function is the cyclic integral of the kernels \(T_{\alpha,N}\) and weights \(W_{\alpha,M_i}\). Each node's two adjacent links together supply \(N+2\sum_{a<b}b\), each edge supplies its full bifundamental insertion, and (4) supplies the fundamental insertion. In particular, for a single framed node,

\[
\boxed{\mathfrak Z_{\alpha,\mathrm{cycle}}
=\operatorname{Tr}\!\left(W_{\alpha,M}T_{\alpha,N}^{L}\right).}
\tag{5}
\]

For \(L=2\), the cycle has two bifundamentals between its nodes. For \(L=1\), it is the ADHM adjoint-hyper theory, including the adjoint zero weights.

## Operator positivity

The one-particle kernel \(k(x-y)\) is positive semidefinite, since its Fourier transform is \(k(p)>0\). Exterior powers therefore make \(D_N(x,y)\) a Gram kernel. The function

\[
Q_a(x,y)=\sum_{a,b}a(2\pi(x_a-y_b))
\]

is also a Gram kernel because \(\widehat a\geq0\). Its exponential \(e^{\alpha Q_a(x,y)}\) is positive semidefinite for \(\alpha\geq0\): expand it in nonnegative Schur powers. Multiplication by the positive separate endpoint factors in (3) preserves positivity. Hence

\[
\boxed{T_{\alpha,N}\succeq0.}
\tag{6}
\]

It defines a bounded self-adjoint operator. Indeed, its insertion is bounded by \(N^2(1+a_0)\), while \(0\leq D_N\leq\operatorname{per}[k(x_a-y_b)]\). Integrating the permanent over the ordered chamber gives \(2^{-N}\), so Schur's test supplies a finite, though generally crude, operator bound.

## Contraction and gluing

Suppose one can strengthen (6) to

\[
\boxed{0\leq T_{\alpha,N}\leq\rho_N I,
\qquad \rho_N\leq1.}
\tag{7}
\]

Then \(T_{\alpha,N}^{L}\leq\rho_N^{L-1}T_{\alpha,N}\). Equation (5) is bounded by the one-node ADHM stress tilt, multiplied by \(\rho_N^{L-1}\). The existing ADHM proof actually bounds that tilt directly: its pointwise inequality \(\mathscr H\leq AE+C\) and positive reference imply \(\mathfrak Z_\alpha\leq e^{\alpha C}Z_0<1\), using precisely the previously certified positive gaps. Thus (7) would prove the target for every equal-rank cycle with at least one fundamental anchor, including arbitrarily many unframed nodes.

Additional framing cannot worsen this conclusion. Each added weight multiplies the tilted density by

\[
k(x)e^{\alpha a(2\pi x)}
\leq\frac12e^{\alpha a_0}<1.
\]

The same observation applies to any additional conventional hypermultiplet weights.

There is an analogous statement for an equal-rank linear chain with \(N\) fundamentals at each endpoint and no interior fundamentals. Define

\[
\psi_N(x)=\Delta_s(x)\prod_a k(x_a)^N,
\]

\[
\psi_{\alpha,N}(x)=\psi_N(x)
\exp\left\{\alpha\left[
\frac N2+\sum_{a<b}b(2\pi x_{ab})
+N\sum_a a(2\pi x_a)\right]\right\}.
\]

The exact tilted partition function of a chain of \(L\geq1\) gauge nodes is

\[
\boxed{\mathfrak Z_{\alpha,\mathrm{chain}}
=\langle\psi_{\alpha,N},T_{\alpha,N}^{L-1}\psi_{\alpha,N}\rangle.}
\tag{8}
\]

The squared endpoint norm is exactly the stress tilt of balanced \(U(N)\) SQCD with \(2N\) fundamentals. The existing SQCD sphere estimate and pointwise stress bound give

\[
\|\psi_{\alpha,N}\|^2
\leq\exp\left[-2\delta_U N^2-\log\frac\pi2\right]<1,
\quad
\delta_U=\log2-\frac{3k_s(\pi^2+2)}{4\pi^4}>0.
\]

Under (7), equation (8) is at most this norm times \(\rho_N^{L-1}\). Hence the same transfer contraction would close every balanced equal-rank linear chain, including the reference-volume counterexample class. No physical mirror duality or rescaling of the endpoint state is used.

## One-particle anchor

At \(N=1\), the kernel is translation invariant:

\[
q_\alpha(x)=k(x)e^{\alpha[1+a(2\pi x)]}.
\]

Its operator norm equals its integral, since the kernel is nonnegative and its Fourier transform is nonnegative. The exact first moment is

\[
\int k(x)a(2\pi x)dx=\frac{a_0-1}{2}.
\]

One derivation uses the established Fourier-self-dual hypermultiplet stress insertion \(h(x)k(x)\), with \(h=a(2\pi x)+\pi x\tanh\pi x\), and integrates the latter term by parts. Since \(0\leq a\leq a_0\), the chord bound for the exponential gives

\[
\boxed{
\|T_{\alpha,1}\|
\leq\overline q_\alpha:=
\frac{e^\alpha}{2}
\left[1+(e^{\alpha a_0}-1)\frac{a_0-1}{a_0}\right]<1.}
\tag{9}
\]

The physical constant gives \(\overline q_\alpha=0.858493\ldots\). Even the elementary bounds \(a_0<5/2\), \(e^\alpha<5/4\), and \(e^{\alpha a_0}<17/10\) give \(\overline q_\alpha<71/80<1\). This fixes the normalization and supplies a controlled one-particle contraction. It does not by itself prove the many-particle inequality (7).

## Certified rank-two contraction

The [rank-two majorant proof](tilted-link-majorant.md) establishes, over the entire configuration space,

\[
\boxed{T_{\alpha,2}(x,y)
\leq\frac43\operatorname{per}[q_\alpha(x_a-y_b)]_{a,b=1}^{2}.}
\tag{10}
\]

Integrating the permanent over the ordered chamber gives exactly \((\int q_\alpha)^2\): each of its two terms has the same full-space integral, and the chamber supplies \(1/2!\). Therefore (9), (10), and Schur's test imply

\[
\boxed{0\leq T_{\alpha,2}\leq\rho_2 I,
\qquad \rho_2=\frac{983373}{10^6}<1.}
\tag{11}
\]

The [saved outward certificate](tilted-link-majorant.json) actually gives the slightly tighter upper bound \(0.983372642904\). It uses \(\alpha<207/1000\), \(\pi^2<987/100\), and a majorant on three compact cubes representing all possible orders of four points. Every cube has exact certified volume one. Floating-point calculations choose bisection directions only; every accepted box is checked by interval arithmetic, and an unresolved box causes failure. The proof includes the monotonicity and removable endpoint values used to bound each box.

Combining (11) with the exact gluing formulas proves the classes stated at the beginning. More explicitly, for a cycle with \(L\) nodes and one retained fundamental anchor,

\[
F-k_sC_T\geq g(2)-(L-1)\log\rho_2>0,
\]

where the existing ADHM certificate has \(g(2)>0.594727791774\). Additional framing can improve the bound. For the balanced chain,

\[
\boxed{
F-k_sC_T\geq8\delta_U+\log\frac\pi2
-(L-1)\log\rho_2>0.}
\tag{12}
\]

Thus the proof covers every positive integer length, not a finite list of chain integrals.

The [companion program](tilted-link-majorant.py) reproduces the finite majorant certificate:

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/tilted-link-majorant.py
```

The earlier [three-row quadrature](tilted-link-row.md) remains exploratory evidence only; the complete covering certificate supplies the uniform statement. General rank still requires a many-particle operator estimate.

## Rank-three obstruction to scalar extrapolation

The natural extrapolation \(T_{\alpha,N}\leq(4/3)^{N/2}\operatorname{per}[q_\alpha]\) is false already at \(N=3\). This is an obstruction to that auxiliary majorant, not to the CFT inequality or to operator contraction.

Take

\[
x=y=(-d,0,d),\qquad d=\frac{\log4}{\pi},\qquad t=2\pi d=\log16.
\]

Define

\[
r_1=\frac8{17}e^{\alpha[a(t)-a_0]},\qquad
r_2=\frac{32}{257}e^{\alpha[a(2t)-a_0]},
\]

\[
f_1=\frac{225}{289}e^{2\alpha K(t)},\qquad
f_2=\frac{65025}{66049}e^{2\alpha K(2t)}.
\]

The diagonal Cauchy determinant and the six terms of the permanent give exactly

\[
\boxed{
\frac{T_{\alpha,3}(x,x)}{\operatorname{per}[q_\alpha(x_a-x_b)]}
=\frac{f_1^2f_2}{1+2r_1^2+r_2^2+2r_1^2r_2}
>1.863057
>\left(\frac43\right)^{3/2}.}
\tag{13}
\]

The [single-configuration interval calculation](tilted-link-rank-three.py) certifies the first lower bound and a margin greater than \(0.3234\) over the proposed constant. It uses no optimizer or configuration scan; \(\zeta(3)\) is enclosed by its 32-term positive sum and the elementary integral-test tail.

There is a stronger limitation on this particular strategy. Jensen's inequality gives

\[
\int q_\alpha\geq\frac12e^{\alpha a_0}>0.833023.
\]

Any uniform scalar constant \(C_3\) in \(T_{\alpha,3}\leq C_3\operatorname{per}[q_\alpha]\) must satisfy \(C_3>1.863057\). Consequently its integrated Schur estimate obeys

\[
C_3\left(\int q_\alpha\right)^3>1.0769>1.
\]

Thus integrating a scalar multiple of this same permanent cannot prove the rank-three contraction, even with its best possible scalar constant. A direct operator inequality, a different kernel comparison, or a bound retaining the fermionic structure remains possible. The established rank-two contraction and its quiver gluing theorem are unaffected.
