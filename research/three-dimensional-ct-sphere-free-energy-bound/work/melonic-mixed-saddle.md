# Mixed Yukawa conformal saddle

Status, 2026-11-15: the constrained sphere functional for one scalar species and two differently sized fermion species has a unique interior stationary point for every positive flavor ratio. It is the global maximum on the unitary dimension triangle. This supplies an explicit sphere lower envelope, with an additional positive term measuring the fermion flavor asymmetry. The argument concerns the leading melonic conformal ansatz, not stability of the full bilocal or replica saddle, nor finite-rank SCFT existence. The new derivation awaits independent review.

## Model and parameter

Consider $M$ real scalar flavors, $N_1$ Dirac flavors $\psi_i$, and $N_2$ Dirac flavors $\chi_j$, with a paired local Yukawa interaction

\[
g_{ai}{}^j\sigma^a\bar\psi_i\chi_j
+g_{ai}{}^{j*}\sigma^a\bar\chi_j\psi_i.
\]

Assume the independent flavor-disordered couplings have the usual melonic scaling, a symmetry-preserving replica-diagonal conformal saddle, and the common metric and source prescription. The leading sphere functional follows from the general constrained determinant formula in [Fraser-Taliente–Wheater, arXiv:2412.10499v1](https://arxiv.org/html/2412.10499v1), with the generalized-free scalar and Dirac functions $B,D$ defined in [the single-fermion-species calculation](melonic-candidate.md).

The interaction constraint and unitarity bounds are

\[
\eta+x+y=3,\qquad \eta>\frac12,\qquad x,y>1.
\]

Set

\[
x=1+u,\qquad y=1+v,\qquad
\eta=1-u-v,
\qquad u,v>0,\quad u+v<\frac12.
\tag{1}
\]

Unlike the equal-species Yukawa model, either fermion dimension can exceed $5/4$. The upper endpoint for either is $3/2$, reached only together with another unitarity boundary.

At leading order the sphere function is

\[
\mathcal F(u,v)
=M B(1-u-v)+N_1D(1+u)+N_2D(1+v).
\tag{2}
\]

Define the positive derivative functions

\[
b(w)=-B'(1-w)
=\frac\pi{12}w(1+w)(1+2w)\cot(\pi w),
\qquad 0<w<\frac12,
\]

\[
d(u)=-D'(1+u)
=\frac{2\pi}{3}\left(\frac14-u^2\right)
\left(\frac32-u\right)\tan(\pi u),
\qquad 0<u<\frac12.
\tag{3}
\]

The stationary equations are

\[
\boxed{M b(u+v)=N_1d(u)=N_2d(v).}
\tag{4}
\]

There is no factor two multiplying either individual Dirac multiplicity: each species occurs once in the mixed Yukawa melon. When $N_1=N_2$, one obtains $u=v$ and the preceding model with $N=N_1+N_2$.

Conversely, every interior point of (1) specifies positive flavor ratios:

\[
\boxed{\frac{N_1}{M}=\frac{b(u+v)}{d(u)},\qquad
\frac{N_2}{M}=\frac{b(u+v)}{d(v)}.}
\tag{5}
\]

For example, $(u,v)=(1/10,3/10)$ gives $\eta=3/5$, $N_1/M=3/8$, and $N_2/M=0.154919610234237\ldots$. Formula (5), rather than a root search at arbitrarily chosen trial dimensions, is a useful parameterization for the mixed stress kernel.

## Fermion derivative

The function $d$ is strictly increasing and strictly concave on $(0,1/2)$, with

\[
d(0)=0,\qquad d(1/2)=\frac23,
\qquad 0<d'(u)\leq\frac{\pi^2}{4}.
\tag{6}
\]

For a direct proof, put $z=1/2-u$. Then

\[
d(u)=\frac23(1-z^2)\pi z\cot(\pi z).
\]

Both positive factors decrease with $z\in(0,1/2)$, proving $d'>0$. The convergent cotangent expansion gives

\[
d=\frac23\left[
1-\left(1+\frac{\pi^2}{3}\right)z^2
+2\sum_{n\geq2}\bigl(\zeta(2n-2)-\zeta(2n)\bigr)z^{2n}
\right].
\]

Every coefficient in the sum is positive. Hence the second derivative with respect to $z$, equal to $d''(u)$, increases with $z$. Its largest value on $0\leq z\leq1/2$ occurs at $u=0$. Expanding (3) there gives

\[
d(u)=\frac{\pi^2}{4}u-\frac{\pi^2}{6}u^2+O(u^3),
\qquad d''(0)=-\frac{\pi^2}{3}<0.
\]

This proves the concavity and the upper bound on $d'$ in (6).

A second useful estimate is

\[
\boxed{\frac{d(u)}{d'(u)}<2u
\qquad(0<u\leq1/4).}
\tag{7}
\]

Indeed,

\[
u\frac{d'}d
=2\pi u\csc(2\pi u)
-\frac{2u^2}{1/4-u^2}-\frac{u}{3/2-u}.
\]

Use $z/\sin z\geq1+z^2/6$, $\pi^2>9$, $1/(1/4-u^2)\leq16/3$, and $1/(3/2-u)\leq4/5$. This yields

\[
u\frac{d'}d
\geq1-\frac{14}{3}u^2-\frac45u
\geq\frac{61}{120}>\frac12,
\]

which proves (7).

## Unique stationary point

Fix $w=u+v\in(0,1/2)$. Since $D''=-d'<0$, the fermion contribution

\[
H(w)=\max_{0\leq u\leq w}
\{N_1D(1+u)+N_2D(1+w-u)\}
\]

has a unique interior maximum. Its allocation satisfies

\[
N_1d(u)=N_2d(v)=t(w),\qquad u+v=w,
\qquad H'(w)=-t(w).
\tag{8}
\]

Both $u,v$ increase with $t$, and

\[
\frac{t'(w)}{t(w)}
=\frac1{d(u)/d'(u)+d(v)/d'(v)}.
\tag{9}
\]

It remains to prove that $t(w)/b(w)$ increases. The scalar derivative is strictly log-concave. The product expansions for sine and cosine imply

\[
\log[\pi w\cot(\pi w)]
=-\sum_{n\geq1}\frac{(4^n-2)\zeta(2n)}n w^{2n}.
\]

Together with the two factors $(1+w)(1+2w)$ in (3), this gives $(\log b)''<0$. In particular,

\[
\frac{b'}b<3,
\qquad
\left.\frac{b'}b\right|_{w=1/6}
=\frac{117}{14}-\frac{4\pi}{\sqrt3}<\frac32,
\]

\[
\left.\frac{b'}b\right|_{w=1/4}
=\frac{92}{15}-2\pi<0.
\tag{10}
\]

The first numerical comparison uses only $\pi>3$ and $\sqrt3<7/4$; the second follows already from $\pi>31/10$.

Equations (7), (9), and (10) prove

\[
\frac{b'}b\left(\frac{d(u)}{d'(u)}+\frac{d(v)}{d'(v)}\right)<1:
\]

* For $0<w\leq1/6$, the left side is strictly below $6w\leq1$.
* For $1/6\leq w\leq1/4$, it is strictly below $3w\leq3/4$.
* For $1/4\leq w<1/2$, it is negative.

Thus $t/b$ increases continuously from zero to infinity. The maximized sphere function $G(w)=M B(1-w)+H(w)$ has derivative

\[
G'(w)=M b(w)-t(w)
=b(w)\left[M-\frac{t(w)}{b(w)}\right].
\]

For every $M,N_1,N_2>0$, it changes sign exactly once, from positive to negative. This proves both uniqueness of the interior stationary point and its status as the global maximum of (2) on the closed dimension triangle. It does not assert positivity of every bilocal or replica fluctuation of the underlying QFT.

## Sphere lower envelope

The global maximum is at least its limiting boundary value at $u=v=1/4$, where $\eta=1/2$. Consequently,

\[
\boxed{\mathcal F_{\rm saddle}
\geq M F_s+(N_1+N_2)D(5/4).}
\tag{11}
\]

The boundary point is a trial point of a continuous determinant functional, not an additional interacting CFT whose existence has been assumed.

Flavor asymmetry improves the bound. Set $N_f=N_1+N_2$ and $\delta=(N_1-N_2)/N_f$. On the boundary $w=1/2$, use the trial allocation

\[
u=\frac14-\frac{5\delta}{8\pi},\qquad
v=\frac14+\frac{5\delta}{8\pi}.
\]

It is always in the allowed interval because $5/(8\pi)<1/4$. Equation (6) bounds the second derivative of the fermion objective from below by $-N_f\pi^2/4$. Its first derivative at the balanced allocation is $(N_2-N_1)d(1/4)$, with $d(1/4)=5\pi/32$. The quadratic Taylor lower bound therefore gives

\[
\boxed{
\mathcal F_{\rm saddle}
\geq M F_s+N_fD(5/4)
+\frac{25}{512}\frac{(N_1-N_2)^2}{N_f}.}
\tag{12}
\]

This is an analytic bound, not a scan of the flavor ratios. It supplies useful slack precisely when the two fermion dimensions are far apart.

## Stress comparison threshold

Suppose the corresponding matched leading stress calculation is written as

\[
\frac{C_T}{C_{T,s}}=M+N_f\chi(u,v).
\]

Then (12) implies

\[
\frac{F-k_sC_T}{N_f}
\geq D(5/4)+\frac{25}{512}\delta^2-F_s\chi(u,v).
\tag{13}
\]

A violating leading saddle would therefore require

\[
\chi(u,v)>
\frac{D(5/4)}{F_s}+\frac{25}{512F_s}\delta^2
=2.38090549709855\ldots
+0.765246494627648\ldots\,\delta^2.
\tag{14}
\]

The constants in the first term and the stronger rational lower sphere envelope are already recorded in [the single-species calculation](melonic-candidate.md). In particular, a proved mixed-species stress bound $\chi\leq9/4$ would imply the same positive $0.0059N_f$ leading target gap, with additional asymmetry slack. No such mixed stress bound is established by this sphere argument itself; the five-component ladder and its stress projector remain necessary.

The reduced sphere maximum also does not turn an ensemble into an admissible standalone theory. An application to finite-rank samples still requires their conformal branch, stable scalar completion, quenched rather than annealed normalization, and a controlled remainder. These conditions remain separate from the exact dimension-domain and sphere inequalities above.
