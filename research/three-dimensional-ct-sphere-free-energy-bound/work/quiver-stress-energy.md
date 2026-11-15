# Stress suppression by the good-quiver graph energy

## Result

For every nodewise-good, anchored \(\mathcal N=4\) unitary fundamental-bifundamental quiver, the positive graph energy in [the reference construction](good-quiver-comparison.md) also gives an exact suppression term in the stress insertion. This removes the positive-semidefinite Cartan condition from the stress comparison:

\[
\boxed{
F-k_sC_T\geq F_0-\alpha\left[\sum_iB(N_i)+a_0h\right]
+(1-\alpha A)\langle E\rangle+\alpha\langle\mathscr G\rangle,
\qquad \mathscr G\geq0.}
\tag{1}
\]

Here \(h=n_h-\sum_iN_i^2\geq0\), \(a_0=\pi^2/4\), \(\alpha=3k_s/\pi^4\), and \(A,B\) are the established ADHM kernel constants. The reference free energy \(F_0\) has its full Weyl and gauge normalization. The graph itself may have indefinite Cartan matrix and need not admit a balanced fractional edge allocation.

A broad all-rank consequence follows. Define the weighted pinned graph matrix \(P\) and \(\mathsf D=\operatorname{diag}(N_i)\) below. If

\[
\boxed{P\succeq\mathsf D,
\qquad \epsilon_i\geq1\ \text{at every node with }N_i\geq2,}
\tag{2}
\]

then the target holds strictly. Rank-one nodes may have zero excess and some nodes may have no fundamental matter. In particular, every quiver with at least one fundamental and positive excess at every node satisfies the target, at arbitrary ranks and for arbitrary graph shape.

The statement is within the usual physical \(\mathcal N=4\) localization/SCFT framework. Its derivation awaits independent review. It reuses the already proved one-node kernel constants and their certificates; no new numerical test is required. Balanced non-Abelian nodes remain outside (2), and their exact local softness gives a concrete obstruction to a simple product-reference extension, derived below.

## Definition and exact insertion

Use the full product group \(\prod_iU(N_i)\), zero masses and FI parameters, and no Chern–Simons or BF coupling. Let \(M_i\) be the fundamental count and \(e_{ij}=e_{ji}\) the bifundamental multiplicity, with \(e_{ii}=0\). Set

\[
R=\sum_iN_i,\qquad G=\sum_iN_i^2,\qquad
n_f=\sum_iM_iN_i,\qquad
n_h=n_f+\sum_{i<j}e_{ij}N_iN_j,
\]

\[
h=n_h-G,
\qquad
\epsilon_i=M_i+\sum_je_{ij}N_j-2N_i\geq0.
\]

The useful counting identity is

\[
\boxed{h=\frac12\left(n_f+\sum_iN_i\epsilon_i\right)\geq0.}
\tag{3}
\]

Write \(t_{ia}=2\pi\sigma_{ia}\). The reference strips the \(\tanh^2\) root factors and retains the rest of the full vector determinant. Its positive interaction is

\[
E=\sum_i\sum_{a<b}V(t_{ia}-t_{ib}),
\qquad V(t)=-2\log\tanh(|t|/2).
\]

Use

\[
a(t)=\frac{\pi^2+t^2}{4\cosh^2(t/2)},\qquad
b(t)=\frac{t^2}{4\sinh^2(t/2)},\qquad K=a+b.
\]

Let \(\mathscr H(t)\) denote the insertion after the global dilation Ward identity, so \(H=\pi^4C_T/3=\langle\mathscr H\rangle\). Since \(b(0)=1\), the rank term supplies the root sum's missing diagonal, giving exactly

\[
\mathscr H=
\sum_i\sum_{a,b}b(t_{ia}-t_{ib})
+\sum_iM_i\sum_a a(t_{ia})
+\sum_{i<j}e_{ij}\sum_{a,b}a(t_{ia}-t_{jb}).
\tag{4}
\]

All expectations use the original quiver measure. The anchored good-quiver reference has exponential decay by the previously proved graph-coercivity bound, so the dilation and pair-coupling derivatives have no missing boundary term.

## Positive graph subtraction

At frequency \(\omega\), define

\[
\mu_i=\sum_a e^{i\omega t_{ia}},\qquad m_i=\mu_i/N_i.
\]

The same nonnegative graph quantity entering the reference action is

\[
\begin{aligned}
\mathscr Q(\omega)
={}&h-\sum_iM_i\operatorname{Re}\mu_i
-\sum_{i<j}e_{ij}\operatorname{Re}(\mu_i\overline\mu_j)
+\sum_i|\mu_i|^2\\
={}&\frac12\left[
\sum_{i<j}e_{ij}N_iN_j|m_i-m_j|^2
+\sum_iM_iN_i|1-m_i|^2
+\sum_i\epsilon_iN_i(1-|m_i|^2)
\right]\geq0.
\end{aligned}
\tag{5}
\]

This uses only goodness and \(|m_i|\leq1\); no Cartan-matrix sign condition appears. The reference action obeys

\[
S_0-(R+h)\log2
=\int_0^\infty
\frac{\mathscr Q(\omega)}{\omega\sinh(\pi\omega)}\,d\omega.
\]

Now use the established \(\widehat a(\omega)\geq0\), in the Fourier convention \(\widehat a(\omega)=\int e^{i\omega t}a(t)dt\), and set

\[
\boxed{\mathscr G(t)=\frac1\pi\int_0^\infty
\widehat a(\omega)\mathscr Q(\omega)\,d\omega\geq0.}
\tag{6}
\]

Fourier inversion applied to every term of (5) gives

\[
\mathscr G=a_0h
-\sum_iM_i\sum_a a(t_{ia})
-\sum_{i<j}e_{ij}\sum_{a,b}a(t_{ia}-t_{jb})
+\sum_i\sum_{a,b}a(t_{ia}-t_{ib}).
\]

Combining this with (4) proves the exact all-good identity

\[
\boxed{
\mathscr H(t)=\sum_i\sum_{a,b}K(t_{ia}-t_{ib})
+a_0h-\mathscr G(t).}
\tag{7}
\]

In particular, the relevant constant is the excess representation dimension \(h\), rather than the full bifundamental weight count. The subtraction \(\mathscr G\) also retains information that the earlier graph transfer discarded.

## Universal interaction criterion

The ADHM configuration bounds give

\[
\sum_i\sum_{a,b}K(t_{ia}-t_{ib})
\leq AE+\sum_iB(N_i),
\]

\[
A=\frac{45\pi^2}{92},\qquad
B(N)=\begin{cases}
N(N+a_0),&1\leq N\leq7,\\
24\pi^2N/23,&N\geq8.
\end{cases}
\]

These are pointwise configuration statements and therefore remain valid in the coupled quiver measure. The previously established bound is \(\alpha A<1\). Combining (7) with \(F\geq F_0+\langle E\rangle\) proves (1).

Thus a sufficient remaining normalization condition for any good anchored quiver is

\[
F_0+\alpha\langle\mathscr G\rangle
\geq\alpha\left[\sum_iB(N_i)+a_0h\right].
\tag{8}
\]

The positive \((1-\alpha A)\langle E\rangle\) term can strengthen this condition further. Equation (8) isolates the actual remaining task: controlling the reference amplitude or the retained positive graph contribution. Indefiniteness of \(2I-e\) is no longer a separate obstruction to the stress estimate.

## Collective pinning theorem

Define

\[
P_{ii}=M_iN_i+\sum_j e_{ij}N_iN_j,
\qquad P_{ij}=-e_{ij}N_iN_j\quad(i\ne j),
\qquad \mathsf D=\operatorname{diag}(N_i).
\]

Put \(v_i=1-m_i\). Equation (5) implies

\[
\begin{aligned}
\mathscr Q-\sum_iN_i(1-\operatorname{Re}m_i)
={}&\frac12v^\dagger(P-\mathsf D)v\\
&+\frac12\sum_iN_i(\epsilon_i-1)(1-|m_i|^2).
\end{aligned}
\tag{9}
\]

At a rank-one node, \(m_i=e^{i\omega t_{i1}}\), so \(1-|m_i|^2=0\) identically. Consequently the hypotheses (2) make the right side of (9) nonnegative, even when a rank-one node is balanced. Integrating with the positive Lévy measure gives

\[
S_0\geq(R+h)\log2+\sum_{i,a}\log\cosh(\pi\sigma_{ia}).
\]

The one-variable integral \(\int\operatorname{sech}(\pi\sigma)d\sigma=1\) then proves the absolute bound

\[
\boxed{F_0\geq(R+h)\log2+\sum_i\log(N_i!).}
\tag{10}
\]

Every Weyl factor is retained. In particular \(P\succeq\mathsf D\) makes the reference confining collectively and does not require a fundamental at every node.

Let \(n_1\) be the number of rank-one nodes. Testing \(P\succeq\mathsf D\) on the constant vector gives \(n_f\geq R\). Goodness and the non-Abelian excess assumption give \(\sum_iN_i\epsilon_i\geq R-n_1\). Therefore (3) implies

\[
h\geq R-\frac{n_1}{2}.
\]

Define

\[
\delta=\log2-\alpha a_0>0,
\qquad
g(N)=\log(N!)+2N\log2-\alpha\bigl(B(N)+Na_0\bigr).
\]

These are exactly the \(M=1\) ADHM lower bounds: \(g(N)>0\) for every \(N\), with the existing finite certificate covering \(N\leq7\) and the analytic proof covering \(N\geq8\). Equations (1) and (10) give

\[
F-k_sC_T\geq\sum_i g(N_i)+(h-R)\delta.
\]

For rank one, \(g(1)=2\delta-\alpha\). Hence

\[
\boxed{
F-k_sC_T\geq
\sum_{i:N_i\geq2}g(N_i)
+n_1\left(\frac32\delta-\alpha\right)>0.}
\tag{11}
\]

The final sign follows from the already used rational bounds

\[
\delta>0.1823275,
\qquad \alpha<0.207,
\qquad \frac32\delta-\alpha>0.06649125.
\]

This proves the all-rank theorem (2). When \(M_i\geq1\) at every node, \(P-\mathsf D\) is the sum of a positive weighted graph Laplacian and the nonnegative diagonal \(N_i(M_i-1)\). Thus the theorem immediately covers every positively excessive quiver with fundamentals at every node, with no restriction on its adjacency matrix.

The matrix criterion also covers quivers with unframed nodes. For example, ranks \((n,2n+1)\), one bifundamental, and fundamental counts \((0,3n+3)\) have excess \((1,1)\) and

\[
P-\mathsf D=
\begin{pmatrix}
2n^2&-n(2n+1)\\
-n(2n+1)&2(2n+1)^2
\end{pmatrix}\succ0.
\]

For \(n\geq2\), neither possible node order meets the earlier good-elimination condition, and the unequal ranks prohibit a balanced fractional reference on the single edge. This illustrates why collective pinning adds scope beyond those constructions.

## More flexible reference

The same proof permits arbitrary positive comparison exponents \(q_i\). It is sufficient that

\[
P\succeq\operatorname{diag}(N_iq_i),
\qquad \epsilon_i\geq q_i\quad\text{when }N_i\geq2.
\]

No excess constraint on \(q_i\) is needed at rank-one nodes. Then

\[
F_0\geq(R+h)\log2+\sum_i\log(N_i!)
-\sum_iN_i\log J(q_i),
\qquad
J(q)=\frac{\Gamma(q/2)}{\sqrt\pi\,\Gamma((q+1)/2)}.
\]

Substitution in (1) gives a graph-dependent sufficient test. The exponents describe only an auxiliary integrable reference; they are not trial R charges or physical flavor multiplicities.

## Balanced-node obstruction

The missing zero-excess case has a precise local obstruction. Take any node with \(N_i\geq2\) and \(\epsilon_i=0\). Set all other eigenvalues to zero, and at this node put two logarithmic eigenvalues at \(u,-u\), with its other eigenvalues zero. The effective flavor count is exactly \(2N_i\), so direct substitution into the reference action gives the rank-independent identity

\[
\boxed{
S_0(u,-u,0,\ldots)-S_0(0)
=8L(u)-2L(2u)
=\frac{u^4}{8}+O(u^6).}
\tag{12}
\]

The reference therefore has no quadratic restoring term in this traceless direction. Any proposed pointwise lower bound, normalized to agree at the origin and containing a strictly positive full-rank quadratic confinement, fails on this direction. In particular, one cannot extend (10) to every balanced non-Abelian node by simply extracting a positive product of hyperbolic-secant one-body factors.

This is an obstruction to that normalized pointwise comparison, not to the sphere inequality or to an integrated bound on \(Z_0\). A shifted comparison, a genuinely quartic reference, transfer estimates through unframed nodes, or a lower bound on \(\langle\mathscr G\rangle\) may still succeed. The exact identity (7) preserves the positive information needed for those continuations.

The subsequent [balanced-reference calculation](balanced-reference-normalization.md) proves that the stronger baseline volume bound itself fails for a fully balanced long rank-two chain. The [stress-tilted transfer theorem](quiver-stress-tilt.md) nevertheless proves the physical target for all uniform-rank-two balanced chains and anchored cycles, at every length. It retains the root repulsion and uses a certified positive-operator contraction. Higher-rank balanced graphs remain outside that completion.

The physical interpretation retains the standard compact product-unitary group, its full Weyl measure, the physical \(\mathcal N=4\) R symmetry, and all free or topological factors. Neither a quotient normalization nor a changed sector sum is implicit. The universal CFT proposition remains unresolved.
