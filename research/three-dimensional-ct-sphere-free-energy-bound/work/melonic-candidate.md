# Cubic melonic Yukawa sphere and stress bound

Status, 2026-11-15: the flavor-disordered cubic Gross–Neveu–Yukawa saddle supplies a new nonsupersymmetric test at exactly three dimensions. Its leading sphere functional and the correctly normalized spin-two ladder residue give a positive target gap for every positive scalar-to-fermion flavor ratio. The derivation below and its interval certificate await independent review. The statement concerns the specified replica-diagonal melonic saddle; finite-rank conformal existence, replica stability, and remainder control are not established here.

## Result and physical scope

The model of [Prakash, arXiv:2207.13983v2](https://arxiv.org/html/2207.13983v2), has $M$ real scalars $\sigma^a$ and $N$ two-component Dirac fermions $\psi_i$, coupled by spacetime-independent quenched random Yukawa coefficients. Its [version-locked author source](../input/arxiv-2207.13983v2/source/main.tex) is retained in the unit. The interaction is

\[
S_{\rm int}=\int d^3x\,g_{ai}{}^j\sigma^a\bar\psi^i\psi_j,
\qquad
\overline{g_{ai}{}^j g_{bk}{}^l}
=\frac{J}{N^2}\delta_{ab}\delta_i^l\delta_k^j.
\]

Set $\lambda=M/N>0$. In the symmetry-preserving replica-diagonal large-rank saddle, define $\mathcal F(\lambda)$ and $\mathcal C(\lambda)$ by

\[
\overline F=N\mathcal F(\lambda)+o(N),
\qquad
\overline C_T=NC_{T,s}\mathcal C(\lambda)+o(N),
\qquad C_{T,s}=\frac3{32\pi^2}.
\]

Then the new leading comparison is

\[
\boxed{\mathcal F(\lambda)-F_s\mathcal C(\lambda)
>\frac{59}{10000}\qquad(0<\lambda<\infty).}
\tag{1}
\]

The overline is the quenched average of the normalized observable, with $\overline F=\overline{-\log|Z|}$, not $-\log|\overline Z|$. Equating it with the displayed leading saddle requires replica-diagonal dominance and the common metric/source prescription. A fixed real/Hermitian coupling sample defines a local Lagrangian, but an ensemble average is not itself the standalone CFT in the target. The existence of the conformal saddle and a real bilinear spectrum do not prove that almost every finite sample flows to an admissible CFT. Additional scalar-potential couplings, mass tuning, and any accidental sector must be included when establishing that stronger claim.

Equation (1) gives a positive extensive leading gap, so this saddle does not provide an asymptotic violating mechanism at any fixed flavor ratio. It does not prove the target at a specified finite $M,N$. The $o(N)$ remainder is not certified uniformly when $\lambda$ is also scaled with rank.

## Exact conformal parameter

Write

\[
x=\Delta_\psi=1+u,\qquad
\eta=\Delta_\sigma=3-2x=1-2u,
\qquad 0<u<\frac14.
\]

The source's Schwinger–Dyson equation, equation (9), simplifies by Gamma reflection to

\[
\boxed{\lambda(u)=
\frac{(\frac12-u)(\frac32-u)}{u(1+4u)}
\tan(\pi u)\tan(2\pi u).}
\tag{2}
\]

This branch is strictly increasing. Indeed,

\[
\frac{d\log\lambda}{du}
=2\pi\csc(2\pi u)+4\pi\csc(4\pi u)
-\frac1u-\frac1{1/2-u}-\frac1{3/2-u}-\frac4{1+4u}
\geq4\pi-\frac{44}{5}>0.
\]

Here $\sin(2\pi u)\leq2\pi u$, $\sin(4\pi u)\leq1$, and the last three positive denominators give upper bounds $4,4/5,4$. Together with the endpoint limits, this proves that (2) parametrizes every $\lambda>0$ exactly once.

## Sphere functional

Let $B(\Delta)$ and $D(\Delta)$ be the generalized-free sphere functions for one real scalar and one Dirac fermion. The conformal determinant formula of [Fraser-Taliente–Wheater, arXiv:2412.10499v1](https://arxiv.org/html/2412.10499v1), equations (20) and (59), specializes to the following derivatives in three dimensions. Its [author source](../input/arxiv-2412.10499v1/source/00-MelonicFExtremisation.tex) is also retained.

\[
B'(z)=\frac\pi6
\frac{\Gamma(z)\Gamma(3-z)}
{\Gamma(3/2-z)\Gamma(z-3/2)},
\]

\[
D'(z)=-\frac{2\pi}{3}
\frac{\Gamma(z+1/2)\Gamma(7/2-z)}
{\Gamma(2-z)\Gamma(z-1)},
\qquad B(3/2)=D(3/2)=0.
\]

The normalization gives $B(1/2)=F_s$ and $D(1)=2F_M$. The leading melonic sphere value is

\[
\boxed{\mathcal F(\lambda)=\lambda B(\eta)+D(x).}
\tag{3}
\]

The stationarity condition $D'(x)=2\lambda B'(\eta)$ is exactly (2). The complete sphere melon vanishes in the conformal prescription; the coupling remains as the marginality constraint $\eta+2x=3$. This sphere statement does not imply that the off-round metric functional is a sum of independent generalized-free determinants. Its stress response must be computed from the interacting ladder, as below.

## Spin two ladder

The source gives the parity-even three-component ladder in its appendix B. Its components comprise two fermionic three-point structures and the scalar structure. We give an explicit Fourier reduction, retaining the matrix projector required to extract the stress residue.

For a null polarization $z$, use

\[
\int d^3y\,e^{ipy}\frac{(z\cdot y)^s}{(y^2)^a}
=i^s C_s(a)\frac{(z\cdot p)^s}{(p^2)^{3/2-a+s}},
\qquad
C_s(a)=2^{3-2a+s}\pi^{3/2}
\frac{\Gamma(3/2-a+s)}{\Gamma(a)}.
\tag{4}
\]

At spin two let $h$ be the exchanged dimension, $\tau=h-2$, and

\[
a=x+\frac{3-h}{2},\qquad b=\frac72-a,
\qquad
c_\psi=2^{3-2x}\pi^{3/2}
\frac{\Gamma(2-x)}{\Gamma(x+1/2)}.
\]

The fermionic position-space structures are $\not y(z\cdot y)^2/(y^2)^a$ and $\not z(z\cdot y)/(y^2)^{a-1}$. Their Fourier coefficient matrix, after stripping its common phase and momentum powers, is

\[
T(a)=C_2(a)
\begin{pmatrix}2b&0\\-2&-2(a-1)\end{pmatrix}.
\]

Sandwiching the transformed rung between the two fermion propagators acts by $\bigl(\begin{smallmatrix}1&2\\0&-1\end{smallmatrix}\bigr)$. Consequently the fermion block is $A=LQ$, where

\[
L=\frac{\lambda c_\psi^2}{2C_0(\eta)C_0(2x)}
\frac{C_2(a+\eta)}{C_2(a)},
\]

\[
Q=\begin{pmatrix}
\dfrac{3/2-a-\eta}{b}&-\dfrac{2(a+\eta-1)}b\\[5pt]
-\dfrac{2b-\eta-2}{b(a-1)}&
\dfrac{(a+\eta-1)(a-3/2)}{b(a-1)}
\end{pmatrix}.
\]

After a harmless rescaling of the scalar basis component, the complete kernel is

\[
\boxed{K(h)=
\begin{pmatrix}
A_{11}&A_{12}&A_{11}\\
A_{21}&A_{22}&A_{21}\\
B_0&B_0&0
\end{pmatrix},
\quad
B_0=-\frac{2C_0(\eta)}{C_0(2x)}
\frac{C_2(2x-\tau/2)}{C_2(\eta-\tau/2)}.}
\tag{5}
\]

The factor two in $B_0$ comes from varying both fermion propagators in the scalar self-energy $-J\operatorname{tr}(GG)$. In the even-spin channel the two orientations are equal. Retaining only one of the individual trace integrals displayed in the source's equations (51), (53) would omit this partner. The factor is fixed by the Schwinger–Dyson variation, not fitted to a desired stress coefficient.

Define the scalar Schur complement

\[
\kappa(h)=B_0(1,1)(1-A)^{-1}
\begin{pmatrix}A_{11}\\A_{21}\end{pmatrix}.
\tag{6}
\]

The scalar resolvent is $[(1-K)^{-1}]_{cc}=1/(1-\kappa)$. At the physical stress point $h=3$, Gamma recurrence and (2) give

\[
L=-\frac{x-1}{2-x},\qquad B_0=\frac\eta x,
\qquad
(1,1)(1-A)^{-1}A\binom10=\frac{x}{\eta},
\qquad \kappa(3)=1.
\tag{7}
\]

Thus the stress Ward root is exact throughout the interval. The individual fermion eigenvalues alone would not give its OPE normalization.

## Normalized stress coefficient

[The scalar-residue derivation](melonic-stress-residue.md), using the conformal partial-wave normalization in [arXiv:2112.09157v2](https://arxiv.org/html/2112.09157v2), gives

\[
\frac{C_T}{MC_{T,s}}=
\frac{3\eta^2}{2\rho_\eta}\,\kappa'(3),
\qquad
\rho_\eta=
\frac{45\pi}{64}
\frac{\Gamma(3/2-\eta)^2\Gamma(\eta-1/2)\Gamma(\eta+1)}
{\Gamma(\eta)^2\Gamma(5/2-\eta)\Gamma(4-\eta)}.
\tag{8}
\]

Differentiating the explicit matrix in (5) can first be organized as

\[
\kappa'(3)=q(x)+P(x)p(x)+R_0(x),
\]

\[
p=\frac12\left[\psi(x+1/2)+\psi(3-x)-\psi(7/2-x)-\psi(x)\right],
\]

\[
q=\frac12\left[\psi(4-2x)+\psi(2x-1/2)-\psi(1+2x)-\psi(5/2-2x)\right],
\]

\[
P(x)=\frac{4x^2-12x+3}{4x(2x-3)},
\qquad
R_0(x)=\frac{4x^2-12x+3}{8x(x-2)(x-1)}.
\]

Here $\psi$ is the digamma function. Reflection reduces this to an elementary master:

\[
\boxed{\kappa'(3)=\pi\csc(4\pi x)+P(x)\pi\csc(2\pi x)+R(x),}
\tag{9}
\]

\[
R(x)=-\frac{3(24x^4-116x^3+186x^2-119x+24)}
{4x(x-1)(2x-5)(2x-3)^2(4x-3)}.
\]

Combining (2), (8), and (9) yields the total stress coefficient in scalar units per Dirac flavor:

\[
\boxed{\mathcal C(\lambda(x))=
-\frac{16x(2x-5)(2x-3)^2(2x-1)\tan(\pi x)}{15\pi}
\left[\pi\csc(4\pi x)+P(x)\pi\csc(2\pi x)+R(x)\right].}
\tag{10}
\]

The free-fermion endpoint gives $\mathcal C\to2$, not one: $N$ counts Dirac fermions. Its first correction is $\mathcal C=2+8\lambda/(9\pi^2)+O(\lambda^2)$, consistent with the single-scalar Gross–Neveu correction in the shared conventions. These endpoint identities also follow directly from (10).

## Scalar dominated endpoint

Let $\epsilon=\eta-1/2$. Equation (2) gives $\lambda\epsilon\to5/(8\pi)$. The exact finite part of (9) is

\[
\kappa'(3)=\frac1{2\epsilon}
+\frac{23\pi}{10}-\frac{201}{50}+O(\epsilon).
\]

Using $\rho_\eta=3/(16\epsilon)+91/80+O(\epsilon)$ in (8) proves

\[
\boxed{\mathcal C(\lambda)=\lambda+\chi_\infty+O(\lambda^{-1}),
\qquad
\chi_\infty=\frac{345\pi-758}{120\pi}
=0.864342552272389\ldots .}
\tag{11}
\]

The sphere expansion is

\[
\mathcal F(\lambda)=\lambda F_s+D(5/4)
+\frac{25}{1024\lambda}+O(\lambda^{-2}),
\qquad D(5/4)=0.151918567470318\ldots .
\]

For example, $B''(1/2)=-\pi^2/8$, $D'(5/4)=-5\pi/32$, and $5/4-x=5/(16\pi\lambda)+O(\lambda^{-2})$ give the displayed term. A violation at this endpoint would require $\chi_\infty>D(5/4)/F_s=2.38090549709855\ldots$, whereas (11) lies well below it. This resolves the initially promising scalar-dominated test by a matched stress calculation rather than by a sphere-only comparison.

## Uniform sphere envelope

By stationarity of (3),

\[
\frac{d}{d\lambda}[\mathcal F(\lambda)-\lambda F_s]
=B(\eta)-F_s\leq0.
\]

The inequality holds because $B$ decreases from its free maximum on $\eta\in[1/2,1]$. Its limiting value gives

\[
\boxed{\mathcal F(\lambda)\geq\lambda F_s+D(5/4).}
\tag{12}
\]

The constant can be bounded without numerical integration. Set $u=x-1$ and $w(u)=(1/4-u^2)(3/2-u)>0$. Then $D'(1+u)=-(2\pi/3)w(u)\tan(\pi u)$. Convexity bounds the tangent by its chords on $[0,1/8]$ and $[1/8,1/4]$:

\[
\tan(\pi u)\leq
\begin{cases}
8(\sqrt2-1)u,&0\leq u\leq1/8,\\
8(2-\sqrt2)u+2\sqrt2-3,&1/8\leq u\leq1/4.
\end{cases}
\]

Integrating these positive polynomial-weighted bounds gives

\[
D(5/4)\geq2F_M-\frac{2\pi}{3}
\left(-\frac{5723}{245760}+\frac{327\sqrt2}{8192}\right)
=0.149500531978555\ldots .
\tag{13}
\]

## Uniform stress certificate

Put $\chi(u)=\mathcal C(\lambda(u))-\lambda(u)$. Direct use of (10) has cancellation at both endpoints. The following equivalent expression is regular on the entire closed interval. Define $t=\tan(\pi u)$, $z=t/u$ with $z(0)=\pi$, and

\[
r=\frac{1-4u}{1-t^2},\qquad r(1/4)=1/\pi.
\]

Then

\[
\chi=d_0(1-t^2)+d_1(1+t^2)+uz^2hr+d_2z/\pi,
\tag{14}
\]

\[
\begin{aligned}
d_0&=-\frac4{15}(u+1)(2u-3)(2u-1)^2(2u+1),\\
d_1&=-\frac2{15}(2u-3)(2u-1)(2u+1)(4u^2-4u-5),\\
d_2&=\frac{4(2u+1)(24u^4-20u^3-18u^2+u-1)}{5(4u+1)},\\
h&=\frac{(2u-3)(2u-1)(128u^4+192u^3+48u^2-28u-15)}{30(4u+1)}.
\end{aligned}
\]

The function $z$ increases from $\pi$ to four, while $r$ decreases from one to $1/\pi$. For the latter, put $v=1-4u$ and write $r=v/2+v/[2\sin(\pi v/2)]$; both summands increase with $v$. Therefore their interval bounds can be evaluated at endpoints, including the removable singularities.

The [certificate program](melonic-gny.py) divides $[0,1/4]$ into 512 exact rational cells, encloses (14) using outward 50-digit interval arithmetic, and checks every cell against $9/4$. The [saved output](melonic-gny.json) records

\[
\boxed{\chi(u)<\frac94\qquad(0\leq u\leq1/4),}
\tag{15}
\]

with largest computed upper enclosure $2.005861424787$. It separately bounds the constants in (13), using interval $\pi,\log2,\sqrt2$ and positive zeta sums with integral-test tails. The resulting lower bound is

\[
D(5/4)-\frac94F_s>0.005934658432>\frac{59}{10000}.
\]

Equations (12) and (15) prove (1). No parameter scan of the physical stress integral, floating-point optimizer, or assumption about monotonicity of $\chi$ is used. Reproduce the finite elementary certificate by

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/melonic-gny.py
```

## Other melonic route

The classically marginal sextic and quartic-Yukawa tensor interactions cannot supply a distinct strongly interacting unitary leading saddle at exactly $d=3$: their melonic dimension constraints, combined with $\Delta_\phi\geq1/2$ and $\Delta_\psi\geq1$, force every participating fundamental to its free bound. This observation concerns the leading dimension constraints, not a finite-rank no-go theorem for all interactions; the earlier Pisarski calculation retains nonzero subleading effects.

The real $\mathcal N=1$ random cubic superpotential avoids that endpoint restriction. A separate [superpotential calculation](melonic-cubic-superpotential.md) finds a positive leading gap under a common pure-metric 2PI comparison with the $\mathcal N=2$ cubic model. Its distinct stress-superprimary and finite-sample conditions are recorded there. Neither route supplies a violating admissible theory or proves the universal quantifier.
