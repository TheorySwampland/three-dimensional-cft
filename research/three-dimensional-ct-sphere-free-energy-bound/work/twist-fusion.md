# Canonical twist fusion

Status: fourth exploration batch. The universal sphere bound is unresolved. This batch obtains a finite sewing inequality that retains the sphere normalization, and an exact obstruction to extending general replica Gram positivity toward $n=1$. The obstruction uses an admissible topological theory with canonical sewing, and extends to theories with $C_T>0$ by tensoring. It is not a counterexample to $F\geq k_sC_T$. The new derivations await independent review.

## Cutoff and state normalization

At a factorizing ultraviolet regulator, let $U_A$ cyclically permute $n$ copies on a spatial region $A$. For integer $n$, $U_A$ is unitary and

\[
\langle\Omega^{\otimes n}|U_A|\Omega^{\otimes n}\rangle
=\operatorname{Tr}\rho_A^n=:z_A.
\]

For nested $A\subset B$, $U_A^\dagger U_B=U_{B\setminus A}$. The three states $\Omega^{\otimes n},U_A\Omega^{\otimes n},U_B\Omega^{\otimes n}$ therefore have Gram matrix

\[
G_\epsilon=\begin{pmatrix}1&a&b\\a&1&c\\b&c&1\end{pmatrix},
\quad
a=z_A,\quad b=z_B,\quad c=z_{B\setminus A},
\]

and the exact inequality

\[
1-a^2-b^2-c^2+2abc\geq0.
\]

For fixed smooth separated boundaries in a local CFT,

\[
z_A=\exp\left[-(n-1)\alpha_n\frac{L_A}{\epsilon}
+(n-1)F_n(A)+o(1)\right].
\]

All three nontrivial overlaps vanish as the cutoff is removed; this Gram matrix tends to the identity. Rescaling the states to retain their finite vacuum overlaps is a positive diagonal congruence, but makes their diagonal norms divergent. Assigning the renormalized twist unit norm would change the original sewing data.

This problem is already visible in a modular TQFT. A canonical unknot twist has amplitude $\mathcal D^{n-1}>1$ when $\mathcal D>1$, because its cyclic branched cover is $S^3$ and

\[
\langle\tau_n(\text{unknot})\rangle
=\frac{Z(S^3)}{Z(S^3)^n}=\mathcal D^{n-1}.
\]

It cannot retain this amplitude and simultaneously be a unit-norm continuum swap operator. The microscopic unit-norm statement includes the perimeter and collision normalization removed in passing to the continuum defect.

## A Gram matrix that does retain the constant

There is a useful exception to the preceding normalization problem. Fix an even number of alternating twist and inverse-twist punctures on a reflection plane. A collection of nonintersecting arcs in one half-space prepares a state in the same branched boundary Hilbert space for every allowed pairing of those punctures. Choose equal local endpoint behavior so that reflected gluing introduces no cusp or mismatched endpoint counterterm.

For half-tangles $P_i$, reflection positivity gives

\[
G_{ij}^{(n)}=\frac{Z_n(P_i\cup\overline{P_j})}{Z_1^n}\succeq0,
\qquad n=2,3,\ldots.
\]

If $\ell_i$ is the total arc length in $P_i$, the glued length is $\ell_i+\ell_j$. Thus the perimeter divergence factors as

\[
G_{ij,\epsilon}^{(n)}
=e^{-\mu_n\ell_i/\epsilon}\,
\widehat G_{ij}^{(n)}\,
e^{-\mu_n\ell_j/\epsilon}(1+o(1)).
\]

Endpoint factors likewise factor when their regulator and local geometry are matched. Positive diagonal congruence removes these local terms and preserves positivity at integer $n$. Unlike a normalized connected correlator, $\widehat G$ can retain the finite circular amplitude: different pairings can produce different numbers of closed loops, a dependence that is not generally a product of a row factor and a column factor.

For four punctures ordered along a line, take

\[
P=(12)(34),\qquad Q=(14)(23).
\]

Equal pairings glue to two unlinked loops; distinct pairings glue to one unknot. In a TQFT, writing $d_n=\mathcal D^{n-1}$, the finite matrix is

\[
\widehat G^{(n)}=\begin{pmatrix}d_n^2&d_n\\d_n&d_n^2\end{pmatrix}.
\]

Its determinant is $d_n^2(d_n^2-1)$, so positivity retains the meaningful constraint $d_n\geq1$. This reproduces the permitted topological sign rather than losing it through normalization.

## The four-puncture CFT inequality

In a CFT the diagonal two-loop amplitudes do not factor into independent circle amplitudes. Let $A=A_1\cup A_2$ be the disjoint disk configuration obtained from $P\overline P$, and let $B$ be the annulus bounded by $Q\overline Q$. The crossed gluing $P\overline Q$ bounds a single connected region $C$. Using purity for the annulus complement,

\[
F_n(A)=2F_n+I_n(A_1:A_2),
\qquad
F_n(B)=2F_n+I_n(B_{\rm in}:B_{\rm out}),
\]

where $B_{\rm out}$ is the exterior of the outer disk. Here $I_n(X:Y)=S_n(X)+S_n(Y)-S_n(XY)$ is simply the Rényi mutual-information combination; positivity of this quantity is not assumed for general $n$.

The $2\times2$ determinant yields the exact finite-amplitude inequality

\[
\boxed{
F_n(C)\leq2F_n+
\frac12\left[I_n(A_1:A_2)+I_n(B_{\rm in}:B_{\rm out})\right],
\qquad n\in\mathbb Z,\ n\geq2.
}
\]

This is an inequality that retains $F_n$, with its canonical normalization. It does not require a guess for a fusion coefficient.

### A von Neumann derivation without replica continuation

For the symmetric semicircle geometry, choose an annulus with radii $r<R$. The two disks $A_1,A_2$ have radius $(R-r)/2$, are centered at $x=\pm(R+r)/2$, and lie inside the annulus $B$. Define $C$ by taking the upper half of $A$ and the lower half of $B$, and let $\overline C$ be its reflection. Then

\[
C\cap\overline C=A,\qquad C\cup\overline C=B.
\]

Strong subadditivity gives $2S(C)\geq S(A)+S(B)$. The boundaries meet tangentially; their leading perimeter terms obey $2L_C=L_A+L_B$ and cancel exactly. Matched smoothing can be used if desired before taking the limit. Therefore the same finite inequality holds at $n=1$:

\[
\boxed{
F(C)\leq2F+\frac12(I_{\rm disjoint}+I_{\rm nested}).
}
\]

This particular minor survives even though the continuation of arbitrary larger Gram matrices fails below. Written as a possible route to the target,

\[
F\geq[F(C)-F]-\frac12(I_{\rm disjoint}+I_{\rm nested}).
\]

The first bracket is a shape excess; the remaining terms are genuine finite correlations, not adjustable normalization constants.

### Why both interaction terms cannot be discarded

For collinear endpoints $x_1<x_2<x_3<x_4$, define

\[
\eta=\frac{(x_2-x_1)(x_4-x_3)}{(x_3-x_1)(x_4-x_2)}\in(0,1).
\]

The inversive distances of the two disk configurations are

\[
\cosh\tau_P=\frac2\eta-1,
\qquad
\cosh\tau_Q=\frac2{1-\eta}-1.
\]

These follow directly from the centers and radii of the four semicircles. The first channel factorizes in the limit $\eta\to0$; the second factorizes in the opposite limit $\eta\to1$. They cannot both be made widely separated in this construction. In either degeneration the other channel becomes a close-boundary fusion problem.

There is also no nonsingular four-intersection version of a small deformation of a round circle: a round circle meets a fixed reflection plane in at most two transverse points. Approaching a round circle from this construction forces colliding punctures or a circle lying in the reflection plane. Thus the quadratic shape formula proportional to $C_T$ cannot be inserted while ignoring the simultaneous degeneration of the interaction terms.

The inequality is viable but not closed. An upper bound on the two finite interaction terms, or a controlled subtraction in their degenerating combination with $F(C)$, would be needed to turn it into a bound on $F/C_T$.

## An exact failure of one-sided Gram continuation

Integer-replica positivity is not enough to assert $\widehat G^{(n)}\succeq0$ for all real $n>1$ near one. There is an exact counterexample to this auxiliary assertion inside the allowed full-theory class.

Take the untwisted $\mathbb Z_2$ gauge TQFT, equivalently the toric-code topological theory. Its standard sewing normalization gives

\[
Z(S^3)=\frac12,\qquad
Z\left(\#^{g}(S^2\times S^1)\right)=2^{g-1}.
\]

The second formula follows by counting flat $\mathbb Z_2$ bundles on a connected manifold with free fundamental group of rank $g$, including the division by its order-two gauge automorphism group.

The $n$-fold cyclic cover of $S^3$ branched over a $c$-component unlink is

\[
\#^{(n-1)(c-1)}(S^2\times S^1),\qquad c\geq1.
\]

One way to see the handle count is to glue $n$ cut copies along disjoint spanning disks: the first disk connects the sheets into a sphere; each additional disk adds $n-1$ one-handles. Consequently the normalized sewn amplitude is

\[
\frac{Z(\text{branched cover})}{Z(S^3)^n}
=2^{(n-1)c}=d^{c},\qquad d=2^{n-1}.
\]

For six punctures use the five noncrossing pairings

\[
\begin{aligned}
P_1&=(12)(34)(56),& P_2&=(12)(36)(45),\\
P_3&=(14)(23)(56),& P_4&=(16)(23)(45),\\
P_5&=(16)(25)(34).
\end{aligned}
\]

Gluing any two gives a planar unlink. Counting its loops gives the exact canonical matrix

\[
G(d)=\begin{pmatrix}
d^3&d^2&d^2&d&d^2\\
d^2&d^3&d&d^2&d\\
d^2&d&d^3&d^2&d\\
d&d^2&d^2&d^3&d^2\\
d^2&d&d&d^2&d^3
\end{pmatrix},
\]

\[
\boxed{\det G(d)=d^5(d^2-1)^4(d^2-2).}
\]

At every physical integer $n\geq2$, this is a positive Gram matrix supplied by the unitary TQFT sewing. But its natural Rényi continuation has

\[
\det G(2^{n-1})<0,\qquad 1<n<\frac32.
\]

The continuation is not an arbitrarily chosen interpolation. The toric-code reduced state has flat nonzero spectrum, so its topological Rényi term is independent of the real Rényi index. This is discussed explicitly in [Flammia–Hamma–Hughes–Wen, 0909.3305](https://arxiv.org/abs/0909.3305). Removing the local perimeter factors yields precisely the displayed real power.

A fixed vector displays the failure already at first order. For

\[
v=(3,-2,-2,3,-2)^T,\qquad \sum_i v_i=0,
\]

one obtains

\[
v^TG(d)v=6d(d-1)(5d-7),\qquad
v^TG'(1)v=-12.
\]

Thus the entropy kernel itself fails the conditional positivity that a differentiable one-sided Gram continuation would require. The [companion program](twist-gram.py) generates the pairings and loop counts and verifies these exact polynomial identities with symbolic arithmetic.

### The obstruction also applies when $C_T>0$

Tensor any fixed CFT with $M$ toric-code factors. Canonical replica amplitudes multiply entrywise. If the finite matter matrix is $G_{\rm matter}(n)=J+(n-1)A+o(n-1)$, where $J_{ij}=1$, then

\[
\left.\frac{d}{dn}G_{\rm product}(n)\right|_1
=A+M\log2\,L,
\]

where $L_{ij}$ is the sewn loop count. Since $v^TLv=-12$,

\[
v^TG'_{\rm product}(1)v=v^TAv-12M\log2<0
\]

for sufficiently large finite $M$. The product remains admissible and keeps the matter $C_T>0$. Local perimeter factors add terms proportional to $\ell_i+\ell_j$ at first order; these vanish in the displayed quadratic form because $\sum_i v_i=0$. The obstruction cannot be repaired by changing the local cutoff factors.

This is compatible with the desired sphere inequality: the topological factors increase $F$ and hence improve its gap. What fails is the additional proposed replica-positivity axiom, even in theories favored by the target bound.

## Consequence for the proof route

The distinction between integer-replica reflection positivity and conditional positivity of entropy was already emphasized by [Casini, 1004.4599](https://arxiv.org/abs/1004.4599) and [Casini–Huerta, 1203.4007](https://arxiv.org/abs/1203.4007). The explicit toric-code sewing above makes the obstruction unavoidable for the full theory class specified here.

The general proposal to obtain $F/C_T$ by differentiating arbitrary unnormalized twist Gram inequalities at $n=1$ is therefore invalid. A restricted minor can still have an independent von Neumann proof, as the four-puncture SSA construction demonstrates. The remaining concrete route is to strengthen that finite SSA inequality by controlling its two correlated fusion channels, while retaining all topological contributions. No bound on those channels sufficient for $k_s$ has been derived here.

## Reproduction

The exact pairing, determinant, and negative-vector calculation was executed successfully with:

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/twist-gram.py
```
