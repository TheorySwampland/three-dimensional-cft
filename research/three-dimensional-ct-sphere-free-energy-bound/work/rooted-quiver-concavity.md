# Joint charge concavity for rooted gauge trees

Status, 2026-11-15: collective translations prove joint concavity of the positive sphere integral in all independent matter-pair charges of a rooted gauge tree with fundamentals only at the root. Combining this with the new SQCD determinant comparison gives a uniform sphere-to-stress bound for the stated physical branch. The derivation awaits independent review; it does not classify all infrared quiver phases or settle the universal proposition.

## Theory and result

Consider a connected tree of gauge groups $\prod_{i=1}^{L}U(N_i)_0$, with no Chern–Simons/BF coupling, zero FI parameter, and no superpotential. There are $M$ conjugate fundamental pairs only at the root. Each tree edge $e=(i,j)$ has $m_e\geq1$ conjugate bifundamental pairs. All masses vanish and all Weyl and gauge-global-form factors are retained. The flavor symmetry gives a common pair charge within each edge group and within the root fundamental group; different groups may have different charges.

Write $s_e$ for that physical chiral R charge, $a_e=1-s_e$, and similarly $a_0$ for the fundamentals. Require a unitary SCFT whose physical R assignment is a stationary point of this raw localization integral, with no unaccounted accidental sectors or topological-R mixing. This is the scope of the ordinary F-extremization input, [Jafferis, arXiv:1012.3210v2](https://arxiv.org/abs/1012.3210v2), rather than an existence proof for arbitrary ranks.

Assume the corresponding charge-$1/2$ quiver admits the elimination order of [the positive quiver theorem](quiver-finite-bound.md). A sufficient explicit condition is

\[
M\geq2N_{\rm root},\qquad
m_eN_{\operatorname{parent}(i)}\geq2N_i
\quad\text{for every nonroot }i.
\tag{1}
\]

Define

\[
H=MN_{\rm root}+\sum_{e=(i,j)}m_eN_iN_j,
\qquad G=\sum_iN_i^2.
\]

The ordering implies $H\geq2G$. Put

\[
\ell_0=\log2-\frac{\pi^2}{750(1-\pi^2/800)},\qquad
c_{\rm SQCD}=\frac{\pi^4[\ell_0+\tfrac12\log(11/10)]}
{3[\tfrac12+3\pi^2/10]}.
\]

Then this physical branch obeys

\[
\boxed{F\geq c_{\rm SQCD}C_T+L\log(\pi/2),
\qquad c_{\rm SQCD}=6.82514126983\ldots>k_s.}
\tag{2}
\]

More explicitly,

\[
\boxed{F-k_sC_T\geq\delta_{\rm SQCD}G+L\log(\pi/2),
\qquad \delta_{\rm SQCD}=0.0229811892874\ldots>0.}
\tag{3}
\]

The constants and their exact rational certificates are shared with [the ordinary SQCD calculation](ordinary-sqcd-bound.md). The new step here is joint charge concavity for a genuinely coupled quiver with unequal physical charges.

## Collective translation

Use

\[
V_a(x)=-\ell(a+ix)-\ell(a-ix),\qquad
S(\sigma,a)=\sum_{j\in\{0\}\cup E}S_j,
\qquad S_j=\sum_{w\in j}V_{a_j}(w\cdot\sigma),
\]

where all weight multiplicities are included. The Vandermonde measure is invariant under a common translation of all eigenvalues at any one gauge node. Holomorphicity gives the exact identity

\[
\partial_a^2V_a(x)=-\partial_x^2V_a(x).
\tag{4}
\]

For each nonroot edge $e$, remove it and translate every gauge eigenvalue in the component not containing the root by a common amount $t$. Every internal bifundamental argument stays fixed, and the fundamentals stay fixed because they are at the root. Only the weights in group $e$ change, each by the same sign of $t$. Denote this translation generator by $D_e$ and let $J_e=D_eS$.

For the fundamental group, translate all nodes together. Then every bifundamental difference stays fixed and only the fundamentals change; call its generator $D_0$ and force $J_0=D_0S$.

Integration by parts in the positive measure therefore gives, separately for every group,

\[
\left\langle\sum_{w\in j}V_{a_j,xx}(w\cdot\sigma)\right\rangle
=\langle D_j^2S\rangle
=\langle J_j^2\rangle\geq0.
\tag{5}
\]

Convergence with a strict exponential margin justifies these translations and the charge derivatives. For the box $a_j\in[1/2,3/4]$ this follows directly from (1) and the positive determinant bounds below. On a more general domain the statement applies wherever the integral and these derivatives converge. It does not require the potential to be convex pointwise.

Indeed that tempting shortcut is false. At $a=3/4$,

\[
V_a'(x)=2\pi\left[\frac34\tanh(2\pi x)+x\operatorname{sech}(2\pi x)\right],
\]

whose second derivative is negative in the large positive-$x$ tail. Equation (5) controls the expectation by a collective Ward identity instead.

## Charge Hessian

Let $A_j=\partial_{a_j}S_j$ and $F(a)=-\log Z(a)$. Differentiation of the positive integral and use of (4)–(5) gives

\[
\boxed{
\partial_{a_i}\partial_{a_j}F
=-\delta_{ij}\langle J_i^2\rangle
-\operatorname{Cov}(A_i,A_j).}
\tag{6}
\]

The covariance matrix is positive semidefinite. Each force $J_i$ is a nonzero function on an open set of Coulomb variables, so its squared expectation is strictly positive. Thus $F$ is jointly strictly concave in the independent group charges on any convex convergence region.

For a fixed group charge at $a_j=1/2$,

\[
\left.\partial_aV_a(x)\right|_{a=1/2}=2\pi x\tanh(\pi x)\geq0.
\tag{7}
\]

The derivative of $F$ with respect to that charge is strictly positive. Raising a smaller $a_j$ to $1/2$ only improves the asymptotic decay of that group's determinant, so this segment remains convergent if its lower endpoint is. Strict concavity then excludes a stationary point at $a_j\leq1/2$.

With no superpotential, each group has a gauge-invariant meson of R charge $2s_j$. Chiral unitarity gives $s_j\geq1/4$, or $a_j\leq3/4$, provided that operator remains in the uncorrected chiral sector. At equality a decoupled meson and its accidental symmetry must be treated; the raw-branch assumption in the statement avoids silently dropping such a sector. Consequently the assumed physical stationary point lies in the controlled box, and joint concavity supplies the justified global comparison

\[
\boxed{F(a_*)\geq F(a_j=11/20\text{ for every }j).}
\tag{8}
\]

Stationarity alone would not imply this comparison without (6). No common physical R charge has been assumed.

## Uniform trial sphere bound

The [new SQCD comparison](ordinary-sqcd-bound.md) proves for $1/2\leq a<1$ that

\[
V_a(x)-V_a(0)\geq\log\cosh(2a\pi x).
\tag{9}
\]

At the uniform trial value, rescale all gauge eigenvalues by $y=2a\sigma$. The Cartan measures give $(2a)^{-\sum N_i}$, while

\[
\sinh(u/(2a))\leq\frac1{2a}\sinh u\qquad(u\geq0)
\]

gives one further factor $(2a)^{-2}$ for every positive root. The total power is $G$, including all gauge groups. Equation (9) replaces every matter pair by its charge-$1/2$ determinant and a constant, giving

\[
F(a,\ldots,a)\geq
F(1/2,\ldots,1/2)+G\log(2a)+H[V_a(0)-\log2].
\tag{10}
\]

The charge-$1/2$ integral is exactly the positive hypermultiplet integral already bounded by elimination, including its full normalization:

\[
F(1/2,\ldots,1/2)\geq H\log2+L\log(\pi/2).
\]

The elementary determinant enclosure $V_{11/20}(0)\geq\ell_0$ then turns (8)–(10) into

\[
\boxed{F_{\rm physical}\geq H\ell_0+G\log(11/10)+L\log(\pi/2).}
\tag{11}
\]

No physical identification of the trial theory is needed. It is only a value of the same trial-R functional on a permitted flavor-mixing direction.

## Stress and gap

The extended positive Fourier residual supplies, at the physical charges,

\[
C_T\leq\frac3{\pi^4}\left[G+\pi^2\sum_jd_jt_0(a_j)\right]
\leq\frac3{\pi^4}\left[G+\frac{3\pi^2}{10}H\right],
\tag{12}
\]

where $t_0(a)\leq3/10$ for $1/2\leq a\leq3/4$ and $\sum_jd_j=H$. This is the same dilation identity as [the vectorlike-quiver bound](vectorlike-quiver-bound.md), now using the enlarged Fourier interval. The physical charges stay fixed under squashing.

For $x=G/H\leq1/2$, the ratio

\[
\frac{\pi^4}{3}\frac{\ell_0+x\log(11/10)}{x+3\pi^2/10}
\]

decreases with $x$, since $(3\pi^2/10)\log(11/10)<\ell_0$. Its endpoint at $x=1/2$ is exactly $c_{\rm SQCD}$, proving (2).

Alternatively, $\ell_0-9k_s/(10\pi^2)>0$ and $H\geq2G$ give (3), with

\[
\delta_{\rm SQCD}
=2\ell_0+\log(11/10)-\frac{3k_s}{\pi^4}-\frac{9k_s}{5\pi^2}.
\]

The positive constant is certified in the ordinary-SQCD companion calculation. The quiver extension adds no new numerical premise.

## Scope and obstruction

The collective translations isolate a single charge group because cutting a tree edge separates a component with no fundamentals. If fundamentals are placed on both sides, or a cycle supplies another crossing edge, the same translation changes several groups. Equation (5) then controls a combination of their curvatures, not every diagonal entry in (6). No joint-concavity theorem for those more general quivers is asserted.

The proof also requires the uniform trial assignment in (8) to be an allowed flavor-R direction. A superpotential can forbid it, and an accidental-field correction changes the trial functional. Nonzero Chern–Simons/FI terms destroy the positive translation identity used here. Those extensions require their own argument; no sector or normalization may be discarded to enforce the present hypotheses.
