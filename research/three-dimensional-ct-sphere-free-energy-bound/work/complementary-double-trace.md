# Complementary boson fermion double trace

Status, 2026-11-15: a conditional leading large-rank calculation gives a positive free-reference gap throughout the Gaussian double-trace interpolation between free boson/fermion vectors and their two critical endpoints. The interpolation parameter is kept finite as the ranks grow. This is not a construction of a finite-rank conformal manifold or a finite-rank counterexample exclusion. The calculation assumes the conformal branch and the common metric/source completion stated below and awaits independent review.

## Model and scope

Start with $N_b$ real free conformal scalars and $N_f$ free Majorana fermions. Both ranks grow, with a fixed positive ratio. Their normalized singlet scalar operators are denoted $O_b$ and $O_f$, with leading dimensions one and two. Consider the local double-trace interaction

\[
\lambda\int d^3x\,O_bO_f.
\tag{1}
\]

This interaction is generally parity breaking. [Hikida–Wada, arXiv:1701.03563v2](https://arxiv.org/abs/1701.03563v2), sections 3.2–3.3, gives the corresponding large-rank resummation for complex scalar and fermion vectors, together with its two-auxiliary-field representation. At infinite coupling it reaches the critical scalar and Gross–Neveu endpoints. The [downloaded source](../input/arxiv-1701.03563v2/source/SUSYHS_dravt_ver2.tex) also discusses a distinct fermionic-bilinear deformation, which is not included here.

The assumptions for the calculation are:

* The massless conformal saddle exists, relevant sources are critically tuned, and the large-rank expansion is controlled at fixed normalized coupling. Any additional couplings needed for a local finite-rank fixed point must leave the leading quadratic singlet kernels unchanged.
* The sphere observable is the full parent normalization continuously deformed by (1), with no discarded topological factor.
* Both sectors couple to the same metric. Scalar source contacts and critical mass subtractions are chosen together, so one-point functions and scalar–stress two-point functions vanish in the flat conformal vacuum. Metric derivatives are taken before removal of the common regulator.
* The Gaussian singlet determinant is the complete order-one change of the generating functional through the required metric derivatives. Higher singlet vertices first enter at inverse rank. Classical saddle shifts do not contribute at quadratic order after the preceding critical subtraction.

The last two points matter. A bare off-shell sphere tadpole cannot be discarded by fiat; [the mixed-scalar note](mixed-vector.md) contains an explicit nonzero example. The flat critical prescription and its vanishing residual saddle term are developed in [the stress continuation](stress-response-continuation.md). Without a matched source prescription the determinant algebra below is a formal reduction, not a physical $C_T$ calculation.

## Gaussian determinant

Let $K_b[g]$ and $K_f[g]$ be the source two-point kernels of the undeformed singlets, acting with the metric measure included. In flat momentum space write

\[
K_b(p)=\frac{A}{|p|},\qquad K_f(p)=-B|p|,
\qquad A,B>0,\qquad c=AB.
\tag{2}
\]

The minus sign in the second Fourier transform is compatible with a positive separated-point coefficient for the dimension-two scalar. It is the usual conformal continuation of $|x|^{-4}$, not a negative-norm local state. The auxiliary Gross–Neveu kernel is proportional to $-K_f$.

The Gaussian block determinant gives, relative to the free parent,

\[
\Delta W_1[g]
=\frac12\operatorname{Tr}\log\bigl(1-\lambda^2K_b[g]K_f[g]\bigr).
\tag{3}
\]

Define

\[
t^2=\lambda^2c,\qquad
\alpha=\frac{t^2}{1+t^2},\qquad
P[g]=-\frac1cK_b[g]K_f[g].
\tag{4}
\]

These definitions remove any normalization choice for $O_b,O_f$. In the complex-vector convention of Hikida–Wada, $t=N\lambda_{\rm HW}/8$.

On the round unit sphere the complementary conformal kernels have harmonic eigenvalues proportional to $n^{-1}$ and $-n$, with degeneracy $n^2$, so $P=1$. Hence

\[
\Delta F_1=\frac12\log(1+t^2)\sum_{n=1}^{\infty}n^2\bigg|_{\rm conf}=0,
\tag{5}
\]

using $\zeta(-2)=0$. Equivalently, there is no real dimension-three local metric counterterm that could retain a finite scalar constant from this identity trace in the stipulated conformal prescription. Equation (5) does not allow an arbitrary independent rescaling of the deformed sphere amplitude.

## First metric variation

The complementary kernels are inverse shadow kernels on the conformally flat background. Their first metric response obeys

\[
\delta K_f=-K_f(\delta K_b)K_b^{-1},
\qquad \boxed{\delta P=0.}
\tag{6}
\]

This identity uses the normalized, Ward-completed $\langle TOO\rangle$ distribution. Shadow-transforming both scalar legs gives the unique scalar–scalar–stress structure for the complementary dimension; its coefficient is fixed by the stress Ward identity. Differentiating $K_bK_b^{-1}=1$ supplies the sign. Purely separated-point shadow formulas would not suffice to fix source contacts; the common conformal prescription in the assumptions is required.

There is a direct check in the new [Guo–Li sphere source](../input/arxiv-2611.07394v1/source/squashed-sphere.tex), in its harmonic-projection section. Before the common volume factor, the first relative scalar and fermion bubble eigenvalue variations are

\[
r_b(n,m)=\frac{(n+1)^2}{2n(n+2)}
+\frac{2(n+3)m^2}{n(n+1)(n+2)},
\qquad r_f(n,m)=1-r_b(n,m).
\tag{7}
\]

For Hopf squashing $\varepsilon$, each physical kernel also contains $(1+\varepsilon)^{-1/2}$. Thus the first variation of their product is $r_b+r_f-1=0$ mode by mode. Omitting the volume factors would incorrectly leave a nonzero variation. Both auxiliary saddles have zero first pure metric shift, so (7) tests the same first response as (6).

## Stress interpolation

At the conformally flat background, $P=1$ and $P'=0$. The regulated second derivative of (3) is therefore

\[
\Delta W_1''=\frac\alpha2\operatorname{Tr}P''.
\tag{8}
\]

At $t\to\infty$, the same derivative of $\tfrac12\operatorname{Tr}\log P$ is $\tfrac12\operatorname{Tr}P''$. Consequently

\[
\boxed{\Delta C_T(t)=\alpha\,\Delta C_T(\infty).}
\tag{9}
\]

The endpoint is the sum of the known critical scalar and Gross–Neveu changes. With $C_{T,s}=3/(32\pi^2)$,

\[
\boxed{
\frac{C_T}{C_{T,s}}
=N_b+N_f-\frac{32\alpha}{9\pi^2}
+O(N_{\min}^{-1}),
\qquad
F=N_bF_s+N_fF_M+O(N_{\min}^{-1}).}
\tag{10}
\]

In particular, the order-one stress correction is negative throughout the interpolation. The original scalar-normalized gap is

\[
F-k_sC_T
=N_f(F_M-F_s)+\frac{32\alpha F_s}{9\pi^2}
+O(N_{\min}^{-1}).
\tag{11}
\]

For both ranks growing, its leading fermion margin is already positive and extensive. The new content of (10) is the coupling dependence of the order-one response, rather than that simple extensive sign.

## Parity even three point response

With the same completed metric functional, a third metric derivative also satisfies

\[
\Delta W_1'''=\frac\alpha2\operatorname{Tr}P'''
=\alpha\,\Delta W_1'''(\infty),
\tag{12}
\]

since every nonlinear term in the logarithmic derivative contains at least one $P'$. For an on-shell auxiliary formulation, through cubic order the additional terms contain either a tuned one-point function, a first saddle shift, or a scalar–stress two-point function. All vanish in the flat conformal prescription specified above. This is a source-matching argument; the paired-momentum saddle calculation alone is not a proof of the cubic identity.

The [new endpoint data](collider-source-continuation.md) give equal changes $-16/(9\pi^2)$ in the scalar and Majorana parity-even stress weights. Thus (12) implies

\[
n_s=N_b-\frac{16\alpha}{9\pi^2}+O(N_{\min}^{-1}),
\qquad
n_M=N_f-\frac{16\alpha}{9\pi^2}+O(N_{\min}^{-1}).
\tag{13}
\]

Combining (5) and (13) gives a simple stronger-gap test:

\[
\boxed{
F-(n_sF_s+n_MF_M)
=\frac{4\log2}{9\pi^2}\frac{t^2}{1+t^2}
+O(N_{\min}^{-1}).}
\tag{14}
\]

Its leading coefficient is strictly positive for fixed $t\ne0$, approaches $0.0312135523434146\ldots$ at the critical endpoint, and vanishes at the free endpoint. No parity-odd structure is needed to define the comparison. Equation (14) is not uniform in a coupling tending to zero with rank, where the displayed positive term can become comparable to the omitted remainder.

## Several singlet channels

For finitely many mutually orthogonal bosonic and fermionic singlets with identical respective leading kernels, let $T$ be the dimensionless matrix of double-trace couplings. Singular-value decomposition reduces the Gaussian determinant to (3) for its singular values $t_j$. The same leading response calculation replaces $\alpha$ by

\[
\mathcal A=\operatorname{tr}\left[T^\dagger T(1+T^\dagger T)^{-1}\right]
=\sum_j\frac{t_j^2}{1+t_j^2},
\qquad 0\leq\mathcal A\leq\operatorname{rank}T.
\tag{15}
\]

The stronger leading gap is $4\mathcal A\log2/(9\pi^2)$. This extends the fixed-rank-channel counting in the pure-scalar calculation to complementary scalar and fermion mass channels, with the same finite-rank existence and remainder qualifications.

## Remaining physical condition

The determinant calculation does not establish that every finite value of $t$ occurs in an admissible finite-rank CFT. Beta functions can lift the limiting interpolation; a stable scalar potential may require additional sextic data; and a fermionic-bilinear deformation changes the Gaussian problem. The large-rank statements in the source are not a substitute for those conditions. A prospective counterexample along this route would have to identify a physical conformal branch whose extra interactions or subleading terms evade (10)–(14). Within the stated leading Gaussian framework, the route moves the stress response in the direction favored by both sphere comparisons.
