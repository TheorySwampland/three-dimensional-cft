# Sphere bound from successive gauge integration

## Result

Consider a standard three-dimensional \(\mathcal N=4\) quiver with gauge group \(\prod_{i=1}^{L}U(N_i)\), \(M_i\) fundamental hypermultiplets at node \(i\), and \(e_{ij}=e_{ji}\) ordinary bifundamental hypermultiplets between distinct nodes \(i,j\). Here \(N_i\geq1\), \(M_i,e_{ij}\geq0\) are integers and \(e_{ii}=0\). Set all real masses, FI parameters and Chern–Simons/BF couplings to zero. Use the standard full product of \(U(N_i)\) groups and its localization measure, including every Weyl factor.

Suppose the nodes admit an ordering for which

\[
\boxed{m_i:=M_i+\sum_{j>i}e_{ij}N_j\geq2N_i
\qquad(1\leq i\leq L).}
\tag{1}
\]

This condition means that each node still has at least twice its rank in hypermultiplet flavors when it is integrated out; an edge is used only when its earlier endpoint is removed. Define the total hypermultiplet weight count

\[
n_{\rm hyp}=\sum_iN_iM_i+\sum_{i<j}e_{ij}N_iN_j
=\sum_iN_im_i.
\]

Within the standard good-quiver localization/SCFT framework,

\[
\boxed{
F\geq n_{\rm hyp}\log2+L\log\frac\pi2,
\qquad
C_T\leq\frac{3(\pi^2+2)}{4\pi^4}\,n_{\rm hyp}.}
\tag{2}
\]

Consequently this entire class obeys

\[
\boxed{
F\geq c_U C_T+L\log\frac\pi2,
\qquad
c_U=\frac{4\pi^4\log2}{3(\pi^2+2)}
=7.58450852329\ldots>k_s.}
\tag{3}
\]

This extends the [fundamental SQCD theorem](nonabelian-localization.md) to arbitrary ranks, arbitrary finite numbers of gauge nodes, and quivers with cycles or repeated edges when (1) holds. It does not require a large-rank expansion or numerical integration. The new ingredient is a mass-uniform conditional sphere bound proved below by Hölder's inequality. The result awaits independent review; no claim of literature novelty is made.

## Conditional sphere inequality

For \(U(N)\) SQCD with \(m\geq2N\), allow arbitrary real fundamental masses \(\mu_1,\ldots,\mu_m\). Write

\[
k(x)=\frac1{2\cosh\pi x},\qquad
f_\mu(\sigma)=\prod_{a=1}^{N}k(\sigma_a-\mu),
\]

\[
d\nu_N(\sigma)=\frac1{N!}\prod_{a=1}^{N}d\sigma_a
\prod_{a<b}4\sinh^2\!\bigl(\pi(\sigma_a-\sigma_b)\bigr).
\]

The positive measure \(d\nu_N\) is invariant under a common translation of every eigenvalue. Generalized Hölder with all exponents equal to \(m\) gives

\[
\begin{aligned}
Z_{N,m}(\mu_1,\ldots,\mu_m)
&=\int d\nu_N\prod_{\alpha=1}^{m}f_{\mu_\alpha}(\sigma)\\
&\leq\prod_{\alpha=1}^{m}
\left[\int d\nu_N\,f_{\mu_\alpha}(\sigma)^m\right]^{1/m}\\
&=Z_{N,m}(0,\ldots,0).
\end{aligned}
\tag{4}
\]

Each integral in the middle line is finite, and the last equality follows by the common translation \(\sigma_a\mapsto\sigma_a+\mu_\alpha\). This proof does not need a mirror dual, Hermitian determinant kernel, an assumption that the eigenvalues lie near zero, or a statement about the mass-dependent squashing Hessian.

The inequality also applies when several masses coincide or are eigenvalues of a different gauge node. Those values are simply held fixed while performing the conditional integral. In particular, it supplies a uniform bound over every remaining Coulomb variable.

For reference the exact zero-mass value is

\[
Z_{N,m}(0)=\frac1{(2\pi)^N}
\prod_{j=0}^{N-1}
\frac{\Gamma(j+1)\Gamma(m/2-N+1+j)^2}
{\Gamma(m-N+1+j)}.
\tag{5}
\]

The substitutions \(\lambda_a=e^{2\pi\sigma_a}\) and \(x_a=\lambda_a/(1+\lambda_a)\) turn the integral into the Selberg integral with endpoint exponents \(m/2-N\). Its full Weyl factor gives precisely (5). At \(m=2N\), this agrees with the Hilbert determinant in the SQCD note. The established Wallis bound and the pointwise bound on every additional fundamental give

\[
\boxed{Z_{N,m}(0)\leq\frac2\pi\,2^{-Nm}
\qquad(m\geq2N).}
\tag{6}
\]

## Successive integration

The quiver's round partition function is

\[
Z_Q=\int\prod_i d\nu_{N_i}(\sigma^{(i)})
\prod_{i,a}k(\sigma_a^{(i)})^{M_i}
\prod_{i<j}\prod_{a=1}^{N_i}\prod_{b=1}^{N_j}
k(\sigma_a^{(i)}-\sigma_b^{(j)})^{e_{ij}}.
\tag{7}
\]

All factors are nonnegative. Integrating node 1 while fixing the remaining eigenvalues gives \(U(N_1)\) SQCD with \(m_1\) masses: \(M_1\) zeros and each adjacent eigenvalue repeated \(e_{1j}\) times. By (4), this entire conditional factor is at most \(Z_{N_1,m_1}(0)\), independently of the remaining eigenvalues. Removing it leaves precisely the same integral on nodes \(2,\ldots,L\), with all incident edges of node 1 removed. Repetition proves

\[
\boxed{Z_Q\leq\prod_{i=1}^{L}Z_{N_i,m_i}(0).}
\tag{8}
\]

Tonelli applies before convergence has been proved because the integrand is nonnegative. The finite right side of (8) then proves convergence as well. Taking minus logarithms and applying (6) gives the first inequality in (2). Equation (8), together with (5), is a stronger explicit sphere bound when retaining the exact rank dependence is useful.

No bifundamental is counted twice: it is included in the conditional flavor list of its earlier endpoint and disappears before the later endpoint is integrated. Thus the exponent in the product of (6) is exactly \(\sum_iN_im_i=n_{\rm hyp}\), rather than a sum over the full flavor count of every original node.

## Stress response

Use the target convention for \(C_T\), in which a free hypermultiplet has \(C_T=3/(4\pi^2)\). The [general positive-measure dilation identity](nonabelian-localization.md#root-cancellation-in-the-stress-bound) applies to (7). With \(R=\sum_iN_i\), \(g(x)=\frac{\pi^2}{4}(1+4x^2)\operatorname{sech}^2\pi x\), and \(u_{iab}=\pi(\sigma_a^{(i)}-\sigma_b^{(i)})\), it gives

\[
H_Q:=\frac{\pi^4}{3}C_T
=R+\left\langle\sum_{\text{hyper weight }w}g(w\cdot\sigma)
+2\sum_i\sum_{a<b}u_{iab}^2\operatorname{csch}^2u_{iab}\right\rangle.
\tag{9}
\]

The expectation uses the normalized measure of the original quiver, not a product measure obtained from (8). Every first squashing derivative vanishes pointwise at the round sphere, and the dilation Ward identity cancels the unbounded root and hypermultiplet terms. Using \(g\leq\pi^2/4\) and \(u^2\operatorname{csch}^2u\leq1\) gives

\[
H_Q\leq\sum_iN_i^2+\frac{\pi^2}{4}n_{\rm hyp}.
\tag{10}
\]

Multiplying (1) by \(N_i\) and summing yields

\[
2\sum_iN_i^2\leq\sum_iN_im_i=n_{\rm hyp}.
\tag{11}
\]

Equations (10)–(11) prove the stress bound in (2). This argument bounds the stress insertion in the original theory directly; it does not differentiate the sphere inequality (8).

The integration by parts used in (9) has no surface term. One way to make its decay assumption explicit is to replace every hypermultiplet factor in (7) by \(k^{1-\epsilon}\), with \(\epsilon>0\) chosen so that \((1-\epsilon)m_i>2N_i-2\) for every elimination step. The proof of (4) still applies, and all conditional zero-mass integrals converge. Thus the original measure has an exponential moment of the sum of absolute hypermultiplet weight arguments. Every connected component has a fundamental anchor, because its last eliminated node satisfies \(M_i\geq2N_i\). The bifundamental edges and those anchors make this sum control a norm on all Coulomb variables. This justifies the dilation derivative and its boundary limit.

## Explicit gap

Combining (2) gives the target gap

\[
\boxed{
F-k_sC_T\geq\delta_U n_{\rm hyp}+L\log\frac\pi2,
\qquad
\delta_U=\log2-\frac{3k_s(\pi^2+2)}{4\pi^4}
=0.0792506413158\ldots>0.}
\tag{12}
\]

Positivity does not depend on the decimal approximation. Equivalently,

\[
c_U-k_s
=2\zeta(3)-\frac{8\pi^2\log2}{3(\pi^2+2)}>0,
\]

using \(\zeta(3)>1\), \(\log2<3/4\), and \(\pi^2/(\pi^2+2)<1\). The additive term in (12) is also positive for every nonempty gauge quiver.

## Order criterion

Existence of an order satisfying (1) can be decided by a monotone construction, without trying every permutation. Start with no chosen nodes. Add any node \(i\) for which

\[
M_i+\sum_{j\text{ already chosen}}e_{ij}N_j\geq2N_i.
\]

Continue until every node is chosen or no new node can be added. Adding a node can only help the remaining inequalities. If all nodes are chosen, reverse their addition order to obtain (1). Conversely, reversing any order that satisfies (1) is an allowed sequence of additions, so a stalled construction proves that no such order exists. The final set is independent of the choices among simultaneously eligible nodes. This criterion makes the scope of the theorem explicit for a given finite quiver; it is not an assertion that a quiver outside the class violates the CFT bound.

## Example

A rooted tree gives a transparent infinite family. Choose arbitrary positive ranks. Require

\[
M_{\rm root}\geq2N_{\rm root},
\qquad
M_v+N_{\operatorname{parent}(v)}\geq2N_v
\quad(v\neq\mathrm{root}).
\tag{13}
\]

Removing children before their parents verifies (1). For a common rank \(N\), one may put \(N\) fundamentals at each nonroot node and \(2N\) at the root. If there are \(L\) nodes, then \(n_{\rm hyp}=2LN^2\), and (12) supplies an explicit positive gap for every tree shape, every \(L\), and every \(N\).

Fundamentals are not required at every node. The chain with ranks \(1,2,4\), with eight fundamentals only at the rank-four endpoint, has conditional flavor counts \(2,4,8\). It obeys (1), with \(n_{\rm hyp}=42\) and \(\sum_iN_i^2=21\). The same construction works for ranks \(1,2,4,\ldots,2^d\) and \(2^{d+1}\) fundamentals at the final node.

Cycles are allowed. A triangle of rank-\(N\) nodes with fundamental counts \((0,N,2N)\), removed in that order, has \(m_i=2N\) at every step. Here \(n_{\rm hyp}=6N^2\). A repeated edge simply contributes its multiplicity \(e_{ij}\) in all formulas.

## Extra hypermultiplet

An additional conventional \(\mathcal N=4\) hypermultiplet in a finite-dimensional unitary representation contributes one factor \(k(w\cdot\sigma)\leq1/2\) per complex weight, including multiplicity and zero weights. These factors may be bounded before applying (8). If the original quiver obeys (1), adding any such collection with total complex dimension \(d\) therefore gives

\[
F\geq(n_{\rm hyp}+d)\log2+L\log\frac\pi2.
\]

The stress identity (9) adds exactly \(d\) bounded hypermultiplet insertions, so (3) and (12) remain valid with \(n_{\rm hyp}\) replaced by \(n_{\rm hyp}+d\). This corollary includes additional adjoint hypers. It retains the assumption that the resulting theory is described by the standard superconformal localization data. It does not establish the bound for fixed-flavor ADHM models at arbitrary rank when the underlying fundamental quiver fails (1).

## Scope

The proof preserves all standard Weyl and charge-lattice factors in (7). It makes no claim for a quotient of \(\prod_iU(N_i)\), a removed central \(U(1)\), modified sector sums, a nonzero Chern–Simons/BF coupling, or a different global normalization. Every connected component has a fundamental anchor, so the construction does not retain a decoupled overall gauge \(U(1)\). The infrared theory is assumed to be the usual local unitary good-quiver SCFT with its unique conformal vacuum and physical \(\mathcal N=4\) R symmetry; any decoupled free factor supplied by that theory must be retained.

Condition (1) is sufficient and stronger than ordinary nodewise goodness. It does not cover the full balanced \(T[SU(q)]\) tail for \(q\geq3\). For example, at \(q=3\), eliminating the rank-one node leaves only three fundamentals at the rank-two node, while eliminating the rank-two node first leaves the rank-one integral unanchored. More generally the balanced chain cannot satisfy (1): after an earlier neighboring node is removed, a surviving balanced node has fewer than twice its rank in effective flavors. This is consistent with the previously demonstrated failure of \(F\geq n_{\rm hyp}\log2\) for \(T[SU(4)]\).

The new theorem excludes violations in the stated elimination class; the finite-rank balanced-tail problem and the universal CFT proposition remain open.
