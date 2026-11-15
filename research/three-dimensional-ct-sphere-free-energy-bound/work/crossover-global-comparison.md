# Global crossover comparison

Status, 2026-11-15: the local derivative bridge has a global form for a scalar long-range branch connected to its Gaussian endpoint. It expresses the target as a weighted two-point-normalization integral versus its endpoint slope. Positivity, monotonicity, Gaussian domination, the known Gaussian endpoint, the leading quartic perturbative correction there, and elementary spin-two dimension bounds do not imply the required comparison: an explicit analytic family satisfies all of them and violates the resulting numerical inequality. These are comparison functions, not constructed CFTs or counterexamples to the target. The result isolates an additional dynamical constraint needed by this route.

## Absolute normalization from a Gaussian endpoint

Consider an $O(N)$ scalar branch with long-range field dimension $x$, running from a local endpoint $x=\delta$ to the Gaussian quartic endpoint $h=3/4$, where $1/2<\delta<h$. Assume the branch exists, is unitary in the relevant long-range sense, and has the canonical auxiliary-field subtraction used in [the local crossover note](crossover-curvature.md). This is a stronger family-existence assumption than the local perturbative crossover alone.

Write $B(x)$ for the sphere determinant of one real generalized-free scalar and

\[
R(x)=\frac{C_\phi(x)}{C_{\phi,0}(x)}.
\]

The kinetic normalization is fixed along the branch. The exact long-range variation formula is

\[
\mathscr F'(x)=N B'(x)R(x),
\qquad \mathscr F(h)=NB(h).
\tag{1}
\]

This is the two-point identity in [Fraser-Taliente, arXiv:2604.15420v1](https://arxiv.org/html/2604.15420v1), equations (172)–(173) and the discussion following section 7.1. It must use the same long-range action and normalization at every $x$. Extra spectator sectors would add their actual endpoint free energies; they cannot be removed by choosing a different integration constant.

On this interval set

\[
b(x)=-B'(x)
=\frac\pi{12}(1-x)(2-x)(3-2x)\cot[\pi(1-x)]>0.
\tag{2}
\]

Since $B(1/2)=F_s$, integration of (1) gives the absolute expression

\[
\boxed{
F_{\rm local}=NB(h)+N\int_\delta^h b(x)R(x)\,dx.}
\tag{3}
\]

At a nonfree local endpoint $b(\delta)>0$, extremization requires $R(\delta)=0$ in this fixed kinetic normalization. Consequently

\[
-\mathscr F''(\delta)=Nb(\delta)R'(\delta).
\tag{4}
\]

Let $g=\gamma_T'(\delta)>0$ be the slope of the spin-two primary that becomes the local stress tensor. Applying the Ward-normalized derivative bridge then gives

\[
\boxed{
C_T=\frac{6\delta(3-\delta)}{5\pi^4}
\frac{Nb(\delta)R'(\delta)}g.}
\tag{5}
\]

The multiplicity in (4) includes all $N$ scalar perturbations. Equivalently, perturb by the $O(N)$-invariant sum of $N$ scalar-shadow pairs; its two-point norm and divergence norm both sum over the components. No independent stress tensor is assigned to the nonlocal fields.

Combining (3) and (5), the target for this family is exactly

\[
\boxed{
B(h)+\int_\delta^h b(x)R(x)\,dx
\geq\frac{6k_s\delta(3-\delta)}{5\pi^4}
\frac{b(\delta)R'(\delta)}g.}
\tag{6}
\]

Unlike local maximality alone, (6) has a fixed absolute integration constant. It identifies a possible proof target entirely in terms of the long-range two-point function and the continued spin-two dimension. The missing estimate controls a pointwise endpoint derivative by a weighted integral and the spin-two slope.

## Conditions that still do not suffice

Suppose, in addition to the endpoint normalization, that one could establish all of the following properties along the branch:

* $0\leq R(x)\leq1$, with $R$ increasing from zero to one.
* $\mathscr F(x)\leq NB(x)$, as suggested by an appropriate Gaussian-to-interacting free-energy comparison.
* A strict local maximum of $\mathscr F$ at $\delta$.
* The leading quartic perturbative two-point normalization near $h$.
* A continued spin-two dimension obeying $3\leq\Delta_2(x)\leq2x+2$, and reaching the Gaussian value $7/2$ at $h$.

The upper bound on $R$ and its monotonicity are additional assumptions here, not universal theorems being attributed to the cited source. Including them makes the following obstruction stronger. The spin-two upper inequality is also imposed as a favorable scalar-channel condition; this construction does not claim a complete spectrum satisfying crossing.

The source's equation (172), specialized to $d=3$ and $\eta=3-4x$, gives

\[
R(x)=1-a_N(h-x)^2+O((h-x)^3),
\qquad
a_N=\frac{128\pi}{15}\frac{N+2}{(N+8)^2}.
\tag{7}
\]

The elementary gamma recurrences reduce its original coefficient to (7). For $N\geq1$,

\[
0<a_N\leq\frac{16\pi}{45}.
\]

Put $L=h-\delta\in(0,1/4)$ and $t=x-\delta$. Thus $a_NL^2<\pi/45<1$. For every $K>0$, define

\[
I_K=\int_0^L(L-s)^2e^{-Ks}\,ds>0,
\]

\[
p_K(t)=2a_N(L-t)
+\frac{1-a_NL^2}{I_K}(L-t)^2e^{-Kt},
\qquad
R_K(\delta+t)=\int_0^t p_K(s)\,ds.
\tag{8}
\]

These functions are analytic. The density is nonnegative and integrates to one, so $R_K(\delta)=0$, $R_K(h)=1$, $R_K'>0$ in the open interval, and $0\leq R_K\leq1$. Near $t=L$,

\[
1-R_K(\delta+t)
=a_N(L-t)^2+O((L-t)^3),
\]

which matches (7) for every $K$. The exponentially localized term preserves that specified perturbative coefficient exactly.

Define the sphere curve from its actual fixed endpoint,

\[
\mathscr F_K(x)=NB(h)+N\int_x^h b(y)R_K(y)\,dy.
\tag{9}
\]

Then $\mathscr F_K(x)\leq NB(x)$ follows from $R_K\leq1$. The Gaussian-to-interacting difference is negative and starts at cubic order:

\[
\mathscr F_K(x)-NB(x)
=-\frac{Na_Nb(h)}3(h-x)^3+O((h-x)^4).
\tag{10}
\]

At the local endpoint, (4) gives a strict maximum. Its value remains uniformly bounded,

\[
NB(h)\leq\mathscr F_K(\delta)\leq NB(\delta)<NF_s.
\tag{11}
\]

For the spin-two dimension choose

\[
\Delta_{2,K}(\delta+t)
=2(\delta+t)+2-(2\delta-1)\left(1-\frac tL\right)^2,
\qquad g=2+\frac{2(2\delta-1)}L.
\tag{12}
\]

It has the correct Gaussian endpoint, derivative $\Delta_{2,K}'(h)=2$, and satisfies the two inequalities stated above, since

\[
2(\delta+t)+2-\Delta_{2,K}(\delta+t)
=(2\delta-1)\left(1-\frac tL\right)^2\geq0.
\]

But its endpoint normalization slope is

\[
R_K'(\delta)=2a_NL+
\frac{(1-a_NL^2)L^2}{I_K},
\qquad
I_K=\frac{L^2}{K}+O(K^{-2}).
\tag{13}
\]

Thus $R_K'(\delta)\sim(1-a_NL^2)K$ diverges, while $g$ is fixed. The right side of (6) is unbounded and the left side is bounded by $F_s$. For sufficiently large $K$, (6) fails despite every listed comparison property and endpoint coefficient being satisfied. The inferred local cubic beta coefficient remains positive: the local curvature formula only makes it small as $K$ increases.

This is not an arbitrary shift of the sphere amplitude. Its Gaussian endpoint, total sphere curve, and leading Gaussian perturbative correction are fixed consistently by (7)–(10). The freedom is a narrow variation of the two-point normalization near the local endpoint. It demonstrates that those scalar properties do not contain the missing slope-to-integral bound.

## Numerical illustration and physical gap

For $N=1$, $\delta=13/25$, $L=23/100$, direct one-dimensional quadrature gives the following comparison-function values. $C_K$ denotes the value assigned by the Ward relation (5), not an independently constructed physical stress tensor.

| $K$ | $\mathscr F_K(\delta)$ | $C_K/C_{T,s}$ | $\mathscr F_K(\delta)-k_sC_K$ |
| --- | --- | --- | --- |
| $2$ | $0.06032451$ | $0.23309603$ | $0.04545134$ |
| $20$ | $0.06189670$ | $0.47739165$ | $0.03143575$ |
| $100$ | $0.06302687$ | $1.69580554$ | $-0.04517749$ |
| $300$ | $0.06322296$ | $4.78775620$ | $-0.24226966$ |

These decimals illustrate the analytic divergence argument, which does not depend on quadrature. The integral in (8) has the elementary antiderivative

\[
-e^{-Kt}\left[\frac{(L-t)^2}{K}
-\frac{2(L-t)}{K^2}+\frac2{K^3}\right].
\]

Nothing establishes that any of these curves arises from a consistent family of crossing-symmetric, local-completion-compatible QFTs. That missing dynamical constraint is exactly where a successful proof via (6) must enter. Full stress OPE data, restrictions on the normalized two-point function across the entire crossover, or a nonlocal-to-local sum rule may exclude the rapidly varying family. The universal fixed-point proposition remains unresolved.
