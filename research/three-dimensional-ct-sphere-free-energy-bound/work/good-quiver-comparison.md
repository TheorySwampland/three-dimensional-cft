# Graph comparison for good unitary quivers

## Result

A graph-dependent positive reference extends the interaction method beyond adjoint-matter theories. Let a loop-free quiver have gauge group \(\prod_{i=1}^{L}U(N_i)\), \(M_i\) fundamental hypermultiplets at node \(i\), and \(e_{ij}=e_{ji}\) bifundamental hypermultiplets between distinct nodes. Set all masses and FI parameters to zero, with no Chern–Simons or BF coupling. Write

\[
C=2I-e,\qquad \boldsymbol N=(N_1,\ldots,N_L)^T.
\]

Within the standard \(\mathcal N=4\) localization/SCFT framework, the target holds at all ranks and flavor numbers satisfying

\[
\boxed{C\succeq0,\qquad C\boldsymbol N=0,
\qquad N_i\geq1,\quad M_i\geq1.}
\tag{1}
\]

This includes loop-free affine ADE quivers with the gauge-rank vector proportional to the positive integer null vector of their affine Cartan matrix. The affine \(A_1\) double edge is allowed. For a cycle of length at least three, (1) is the equal-rank condition. The ranks need not be equal for the other graphs. Arbitrary additional conventional hypermultiplets preserve the theorem, as shown below.

More generally, the theorem holds whenever the actual edges contain a real balanced allocation \(0\leq f_{ij}\leq e_{ij}\) with \(\sum_jf_{ij}N_j=2N_i\), still with \(M_i\geq1\). The allocation specifies an auxiliary reference integral, so its entries need not be integers. In particular, every regular graph of degree at least two, with a common arbitrary gauge rank and at least one fundamental at every node, satisfies the target. The actual Cartan matrix may be indefinite in this extension.

The proof uses the already established ADHM kernel inequalities and their finite one-variable certificate; no new numerical check or matrix-integral scan is required. A focused independent review checked the graph identities, reference normalization, and the fractional-reference extension (17)–(18), including the imported ADHM constants, without finding a gap. It does not prove the target for every good quiver.

There is also a general result underlying (1): for every nodewise-good fundamental-bifundamental quiver with a fundamental anchor in each connected component, stripping the root \(\tanh^2\) factors produces an absolutely convergent positive reference integral. Its action has an explicit nonnegative graph decomposition. This yields quantitative reference bounds even when \(C\) is not positive semidefinite, although the stress comparison below does not yet close that general case.

## Root reference and normalization

Use \(k(x)=(2\cosh\pi x)^{-1}\), logarithmic eigenvalues \(t_{ia}=2\pi\sigma_{ia}\), and

\[
U(t)=\log(2\cosh(t/2)),\qquad
L(t)=\log\cosh(t/2),\qquad
V(t)=-2\log\tanh(|t|/2).
\]

Define

\[
R=\sum_iN_i,\qquad G=\sum_iN_i^2,\qquad
n_f=\sum_iM_iN_i,\qquad
n_h=n_f+\sum_{i<j}e_{ij}N_iN_j,
\]

\[
\epsilon_i=M_i+\sum_j e_{ij}N_j-2N_i.
\]

Nodewise goodness is \(\epsilon_i\geq0\). Since

\[
4\sinh^2(t/2)=(2\cosh(t/2))^2e^{-V(t)},
\]

the exact round integral is

\[
Z=\frac1{\prod_iN_i!}\int_{\mathbb R^R}d^R\sigma\,
e^{-S_0(t)-E(t)},
\qquad
E=\sum_i\sum_{a<b}V(t_{ia}-t_{ib}),
\tag{2}
\]

\[
S_0=
\sum_iM_i\sum_aU(t_{ia})
+\sum_{i<j}e_{ij}\sum_{a,b}U(t_{ia}-t_{jb})
-2\sum_i\sum_{a<b}U(t_{ia}-t_{ib}).
\tag{3}
\]

The negative last term is essential: it retains the vector Vandermonde's growing hyperbolic part. No adjoint determinant is inserted or removed as a physical sector. At the coincident configuration,

\[
S_0(0)=s_0:=(n_h-G+R)\log2.
\tag{4}
\]

Let \(Z_\lambda\) replace \(E\) by \(\lambda E\), keeping \(S_0\) and every normalization factor fixed. When the reference is convergent, the same interaction-concavity argument as in [the ADHM theorem](fermi-gas-bound.md) gives

\[
\boxed{F\geq F_0+\langle E\rangle.}
\tag{5}
\]

The reference and interpolation are auxiliary positive integrals, not assumed physical CFTs.

## Graph identity

The positive Lévy representation

\[
L(t)=\int_0^\infty\frac{1-\cos(\omega t)}{\omega\sinh(\pi\omega)}\,d\omega
\tag{6}
\]

follows, for example, by differentiation and the elementary sine transform of \(1/\sinh(\pi\omega)\); both sides vanish at zero. Define

\[
z_i(\omega)=N_i-\sum_a e^{i\omega t_{ia}}.
\]

Substitution in (3), with all constants and linear terms retained, gives

\[
\boxed{
S_0-s_0=\int_0^\infty\frac{d\omega}{\omega\sinh(\pi\omega)}
\left[\frac12z^\dagger C z+\sum_i\epsilon_i\operatorname{Re}z_i\right].}
\tag{7}
\]

Since \(\operatorname{Re}z_i=\sum_a(1-\cos\omega t_{ia})\geq0\), when \(C\succeq0\) this implies the pointwise bound

\[
\boxed{S_0\geq s_0+\sum_i\epsilon_i\sum_aL(t_{ia}).}
\tag{8}
\]

For positive excess at every node, integration gives an explicit reference estimate:

\[
\boxed{
F_0\geq s_0+\sum_i\log(N_i!)
-\sum_iN_i\log J(\epsilon_i),
\qquad
J(q)=\frac{\Gamma(q/2)}{\sqrt\pi\,\Gamma((q+1)/2)},\quad q>0.}
\tag{9}
\]

Here \(J(q)=\int_{\mathbb R}\operatorname{sech}^q(\pi\sigma)d\sigma\). In particular \(J(1)=1\), and \(J(q)\leq1\) for \(q\geq1\). This controls the absolute reference amplitude, not only its normalized correlations.

## Compact reference

The change of variables \(u_{ia}=\tanh(\pi\sigma_{ia})\) gives a second exact form:

\[
Z_0=\frac{2^{G-n_h}}{(2\pi)^R\prod_iN_i!}
\int_{[-1,1]^R}d^Ru\,
\frac{
\displaystyle\prod_{i,a}(1-u_{ia}^2)^{\epsilon_i/2}
\prod_i\prod_{a<b}(1-u_{ia}u_{ib})^2}
{\displaystyle\prod_{i<j}\prod_{a,b}(1-u_{ia}u_{jb})^{e_{ij}}}.
\]

This follows directly from

\[
2\cosh\pi(\sigma-\tau)
=\frac{2(1-uv)}{\sqrt{(1-u^2)(1-v^2)}},
\qquad d\sigma=\frac{du}{\pi(1-u^2)}.
\]

If \(s_{i,k}=\sum_a u_{ia}^k\), the logarithm of the compact integrand is

\[
-\frac12\sum_{k\geq1}\frac1k
\left[s_k^TCs_k+\sum_i(\epsilon_i-2)s_{i,2k}\right].
\]

For \(C\succeq0\), \(\epsilon_i\geq2\), this integrand is at most one. Its immediate sphere estimate \(F_0\geq(n_h-G)\log2+R\log\pi+\sum_i\log(N_i!)\) agrees with the \(\epsilon_i=2\) case of (9). At zero excess, the diagonal moment term has the opposite sign, explaining why simply dropping the graph quadratic form gives a divergent boundary estimate. The compact form preserves that remaining boundary problem explicitly.

## Positivity beyond the Cartan condition

The reference action is nonnegative relative to (4) for every good graph, even if \(C\) is indefinite. Put

\[
m_i(\omega)=\frac1{N_i}\sum_a e^{i\omega t_{ia}},\qquad |m_i|\leq1.
\]

The integrand in (7) equals

\[
\boxed{
\frac12\left[
\sum_{i<j}e_{ij}N_iN_j|m_i-m_j|^2
+\sum_iM_iN_i|1-m_i|^2
+\sum_i\epsilon_iN_i(1-|m_i|^2)
\right].}
\tag{10}
\]

Expansion verifies the identity using \(\epsilon_i=M_i+\sum_je_{ij}N_j-2N_i\). Every term in (10) is nonnegative when \(\epsilon_i\geq0\). Thus ordinary goodness has a direct interpretation as positivity of this auxiliary graph action. Replacing the vector determinant by a constant would lose this structure.

For completeness, the same formula yields a quantitative convergence bound with only a fundamental anchor in each connected component. Let \(D=\operatorname{diag}(N_i)\), and let \(P\) be the weighted pinned graph matrix

\[
P_{ii}=M_iN_i+\sum_j e_{ij}N_iN_j,
\qquad P_{ij}=-e_{ij}N_iN_j\quad(i\ne j).
\]

Anchoring makes \(P\) positive definite. The explicit positive number

\[
\gamma=\frac1{\operatorname{Tr}(DP^{-1})}
\]

satisfies \(v^\dagger Pv\geq\gamma\sum_iN_i|v_i|^2\). One proof diagonalizes \(D^{-1/2}PD^{-1/2}\): the reciprocal sum of inverse eigenvalues is no larger than the smallest eigenvalue.

Apply this to \(v_i=1-m_i\) in (10). Since each \(1-\cos(\omega t_{ia})\) is nonnegative,

\[
|1-m_i|^2\geq\frac1{N_i^2}\sum_a(1-\cos\omega t_{ia})^2.
\]

The frequency integral of the squared bracket is

\[
2L(t)-\frac12L(2t)\geq L(t)-\frac12\log2,
\]

using \(\cosh t\leq2\cosh^2(t/2)\). Therefore

\[
S_0\geq s_0-\frac{\gamma L}{4}\log2
+\sum_i\frac{\gamma}{2N_i}\sum_aL(t_{ia}),
\]

and consequently

\[
\boxed{
F_0\geq s_0-\frac{\gamma L}{4}\log2+\sum_i\log(N_i!)
-\sum_iN_i\log J\!\left(\frac{\gamma}{2N_i}\right).}
\tag{11}
\]

In (11), \(L\) is the number of gauge nodes. This bound is generally conservative, but finite and explicit for every good anchored graph. It also proves exponential reference decay and the validity of (5), including the logarithmic collision moments. The quiver's normalization has been preserved throughout.

## Graph stress comparison

Return to \(C\succeq0\). Let \(a,b,K=a+b\) be the functions in [the ADHM kernel proof](fermi-gas-bound.md), with \(a_0=\pi^2/4\), \(b(0)=1\), and nonnegative Fourier transform \(\widehat a\). Write

\[
\mu_i(\omega)=\sum_a e^{i\omega t_{ia}}.
\]

At each frequency, \(\mu^\dagger C\mu\geq0\) gives

\[
\sum_{i<j}e_{ij}\operatorname{Re}(\mu_i\overline\mu_j)
\leq\sum_i|\mu_i|^2.
\]

Integrating against \(\widehat a\geq0\) proves a configuration inequality:

\[
\sum_{i<j}e_{ij}\sum_{a,b}a(t_{ia}-t_{jb})
\leq\sum_i\sum_{a,b}a(t_{ia}-t_{ib}).
\tag{12}
\]

The generic dilation expression for \(H=\pi^4C_T/3\) has a rank term \(R\), a fundamental term, the left side of (12), and the ordered within-node root insertion \(b\). Because \(b(0)=1\), the rank term supplies exactly the missing diagonal of the root sum. Hence

\[
\boxed{H\leq a_0n_f+
\left\langle\sum_i\sum_{a,b}K(t_{ia}-t_{ib})\right\rangle.}
\tag{13}
\]

Thus the graph comparison turns all bifundamental stress insertions into precisely the same within-node kernel already controlled for ADHM. It does not replace them by their ultraviolet matter count.

Use the established configuration inequalities with

\[
A=\frac{45\pi^2}{92},\qquad
B(N)=\begin{cases}
N(N+a_0),&1\leq N\leq7,\\
24\pi^2N/23,&N\geq8.
\end{cases}
\]

They give

\[
\boxed{H\leq A\langle E\rangle+\sum_iB(N_i)+a_0n_f.}
\tag{14}
\]

Since \(\alpha A<1\) for \(\alpha=3k_s/\pi^4\), any proved lower bound \(\mathcal L_Q\leq F_0\), including (9) or (11), yields the general sufficient criterion

\[
\boxed{
F-k_sC_T\geq
\mathcal L_Q-\alpha\left[\sum_iB(N_i)+a_0n_f\right].}
\tag{15}
\]

A negative value of this explicit lower estimate is inconclusive; it is not a violating CFT.

## Affine completion

Under (1), \(\epsilon_i=M_i\) and \(\boldsymbol N^TC\boldsymbol N=0\) imply \(n_h-G=n_f\). Equation (9), together with \(J(M_i)\leq1\), becomes

\[
F_0\geq\sum_i\left[N_i(M_i+1)\log2+\log(N_i!)\right].
\]

Substitution in (15) gives

\[
\boxed{
F-k_sC_T\geq
\sum_i\left[\log(N_i!)+N_i(M_i+1)\log2
-\alpha\bigl(B(N_i)+M_iN_ia_0\bigr)\right]>0.}
\tag{16}
\]

Every summand is exactly the previously proved ADHM lower bound at rank \(N_i\) and flavor \(M_i\). Its flavor slope is positive, its ranks one through seven have outward interval certificates, and every rank at least eight has the analytic positive bound. Thus (16) proves the full all-rank statement without any new numerical input.

For equal-rank cycles, [the independent positive-kernel reference argument](quiver-reference.md) gives the same sphere estimate directly from a normalized Cauchy link. Formula (7) additionally handles the nonuniform positive null vectors of the affine D and E graphs. No equivalence to an adjoint-matter CFT or mirror-duality normalization is assumed.

The theorem is stable under adding any finite number of conventional hypermultiplets, including new bifundamentals or adjoints of the existing gauge group. Write each added weight determinant as \(k(w\cdot\sigma)=2^{-1}\exp[-\log\cosh(\pi w\cdot\sigma)]\). Include these nonnegative new potentials in the auxiliary interaction while retaining the original affine reference. If their total representation dimension is \(d\), the reference free energy gains \(d\log2\), while the stress bound gains at most \(da_0\). Therefore (16) gains at least

\[
d(\log2-\alpha\pi^2/4)>0.
\]

This argument bounds the actual coupled stress insertion. It does not assume additivity of physical observables after coupling the gauge nodes.

## Balanced fractional reference

Suppose the actual quiver admits symmetric real numbers \(f_{ij}\), with \(f_{ii}=0\), such that

\[
\boxed{0\leq f_{ij}\leq e_{ij},\qquad
\sum_jf_{ij}N_j=2N_i.}
\tag{17}
\]

Their reference Cartan matrix \(C_f=2I-f\) is automatically positive semidefinite:

\[
z^\dagger C_fz
=\sum_{i<j}f_{ij}N_iN_j
\left|\frac{z_i}{N_i}-\frac{z_j}{N_j}\right|^2\geq0.
\]

It also annihilates \(\boldsymbol N\). The derivations of the reference sphere bound and graph stress inequality use only real coefficients, positivity, and these two matrix properties. Thus they apply unchanged to hypermultiplet determinants raised to the auxiliary powers \(f_{ij}\). No physical SCFT is assigned to these fractional powers.

Retain the \(f_{ij}\) part of every bifundamental in the reference, and write its remaining factor as

\[
k(\sigma_{ia}-\sigma_{jb})^{e_{ij}-f_{ij}}
=2^{-(e_{ij}-f_{ij})}
\exp\left[-(e_{ij}-f_{ij})L(t_{ia}-t_{jb})\right].
\]

Include all these nonnegative potentials together with the root pair energy in the auxiliary interpolation. Define

\[
d_{\rm rem}=\sum_{i<j}(e_{ij}-f_{ij})N_iN_j
=\sum_{i<j}e_{ij}N_iN_j-G\geq0.
\]

The reference sphere bound gains \(d_{\rm rem}\log2\), and the actual stress insertion gains at most \(d_{\rm rem}a_0\). The same comparison therefore proves

\[
\boxed{
F-k_sC_T\geq
\sum_i\left[\log(N_i!)+N_i(M_i+1)\log2
-\alpha\bigl(B(N_i)+M_iN_ia_0\bigr)\right]
+d_{\rm rem}(\log2-\alpha\pi^2/4)>0.}
\tag{18}
\]

This is an inequality for the original integer-matter quiver. Its proof splits the exact stress insertion linearly and uses concavity only for the auxiliary positive integrals.

Finding such a reference is a finite linear feasibility problem. Set \(w_{ij}=f_{ij}N_iN_j\); then each edge has capacity \(0\leq w_{ij}\leq e_{ij}N_iN_j\), and each vertex has the required sum \(\sum_jw_{ij}=2N_i^2\). A regular graph with common rank \(N\) and degree \(k\geq2\) has the explicit solution \(f_{ij}=2e_{ij}/k\). This proves the all-rank claim for arbitrary regular graphs, including graphs outside finite or affine Dynkin type. Additional conventional hypermultiplets again preserve the bound by the positive-potential argument above.

## Remaining obstruction

The reference formulas preserve the graph, the growing vector factor, the full Weyl normalization, and the absolute sphere amplitude. The subsequent [graph-energy continuation](quiver-stress-energy.md) improves this stage: it supplies an exact stress identity for every good anchored graph and a broader all-rank collective-pinning theorem. The remaining normalization problem is therefore narrower than the limits of the original transfer argument below.

* For finite-type graphs with \(C\succ0\), or affine graphs with a non-null rank vector, the same stress comparison holds, but the reference lower bound need not make (15) positive. The boundary quantity \(\boldsymbol N^TC\boldsymbol N\) and zero-excess nodes retain information absent from the simple affine comparison. The coarse pinned-graph bound (11) ensures convergence but can lose too much finite normalization to certify the target.
* When the actual \(C\) is indefinite and no balanced fractional reference satisfying (17) is available, (12) fails as a graph-matrix inequality. The continuation retains the positive graph energy from (10) and removes this restriction from the stress bound itself. For quivers outside its collective-pinning theorem, the remaining task is an absolute reference estimate, potentially supplemented by that retained positive term.

These limitations do not affect (16) or (18). The physical interpretation continues to require the usual local unitary infrared SCFT, its physical \(\mathcal N=4\) R symmetry, all decoupled factors, and the specified full product-unitary global form. The universal CFT proposition remains unresolved.
