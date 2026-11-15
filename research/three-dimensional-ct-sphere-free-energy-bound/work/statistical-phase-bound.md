# Statistical phase and the sphere normalization budget

Status: exploration, 2026-11-15. A relevant deformation to a specified topological phase gives an absolute lower bound on the ultraviolet sphere free energy in terms of the denominators of surviving statistical phases. The bound survives anomaly-free one-form quotients that leave those phases unchanged. It excludes a proposed near-free counterexample mechanism in which compact Chern–Simons statistics become weak while the full sphere normalization stays bounded. It is a conditional physical comparison using a known RG endpoint, not a universal theorem about every CFT. The deductions below await independent review.

## Physical hypothesis

Let an admissible CFT \(\mathcal T\) have a specified unitary relevant deformation whose infrared theory is a full unitary modular TQFT \(\mathcal Q\), with no omitted Goldstone, free or topological factor. Use the standard sphere normalization \(|Z_{\mathcal Q}(S^3)|=\mathcal D^{-1}\), and match the full-theory convention throughout the flow. The ordinary endpoint F theorem then supplies

\[
F(\mathcal T)\geq F(\mathcal Q)=\log\mathcal D.
\tag{1}
\]

The endpoint monotonicity used here is the standard result associated with [Casini–Huerta, arXiv:1202.5650v2](https://arxiv.org/abs/1202.5650v2). A gauge-invariant-subalgebra entropy with a different finite sector normalization is not substituted for the full sphere quantity in (1).

An immediate setting is compact Abelian Chern–Simons scalar matter, when a positive scalar mass deformation is relevant and its unbroken phase is the specified pure Chern–Simons theory. The argument uses its actual infrared level matrix. For fermionic matter, the parity-anomaly level shift must be included. The Wilson lines used below may be screened by dynamical matter at criticality; they need not be a decoupled topological symmetry of \(\mathcal T\). This differs from [the pointed-factorization construction](line-factorization.md), which assumes an actual modular line action at the fixed point.

## Modular dimension inequality

Let \(H\) be a finite subgroup of the invertible lines of \(\mathcal Q\), and let \(b:H\times H\to U(1)\) be their mutual braiding. Define its radical and nondegenerate quotient by

\[
R=\{h\in H:b(h,h')=1\ \text{for every }h'\in H\},
\qquad B=H/R.
\tag{2}
\]

The following inequality does not assume that all lines of \(\mathcal Q\) are Abelian:

\[
\boxed{\mathcal D^2\geq |H|\,|R|=|B|\,|R|^2.}
\tag{3}
\]

To see this directly, denote the simple lines by \(j\), with quantum dimensions \(d_j\). For \(h\in H\), invertibility gives

\[
S_{hj}=\frac{d_j}{\mathcal D}\chi_j(h),\qquad
S_{0j}=\frac{d_j}{\mathcal D},
\]

where \(\chi_j\) is the monodromy character of \(H\). Orthogonality of the modular \(S\) rows gives

\[
\sum_jd_j^2\chi_j(h)=\mathcal D^2\delta_{h,0}.
\]

Average over \(h\in H\). The total squared dimension of the \(H\)-neutral lines is exactly \(\mathcal D^2/|H|\). Every line in \(R\) is neutral and has dimension one, so this total is at least \(|R|\), proving (3).

Combining (1) and (3),

\[
\boxed{
F(\mathcal T)\geq\frac12\log|B|+\log|R|
\geq\frac12\log|B|.
}
\tag{4}
\]

For nondegenerate \(H\), the first term is the pointed modular budget \(\tfrac12\log|H|\). For symmetric \(H\), the stronger bound is \(\log|H|\), as realized by the electric-line subgroup of an ordinary finite Abelian gauge theory. These are consequences of the specified gapped endpoint; (4) does not assume a topological tensor factor at criticality.

## Statistical matrix

Choose generating line charges \(q_1,\ldots,q_m\) for \(H\), and write

\[
b(q_i,q_j)=e^{2\pi i\Theta_{ij}},\qquad
\Theta_{ij}\in\mathbb Q/\mathbb Z.
\tag{5}
\]

The image of the map

\[
\Theta:\mathbb Z^m\longrightarrow(\mathbb Q/\mathbb Z)^m
\tag{6}
\]

has order \(|B|\): it records the monodromy character of each element of \(H\), and its kernel on \(H\) is exactly \(R\). Thus (4) gives a lower bound using the statistical matrix alone, even if the orders of fully transparent charges are not separately supplied.

The order is computable by integer linear algebra. Choose a common denominator \(d\) and an integer lift \(P=d\Theta\). If \(s_1,\ldots,s_m\) are the Smith diagonal entries of \(P\), including zeros, then

\[
\boxed{|B|=\prod_{i=1}^m\frac{d}{\gcd(d,s_i)}.}
\tag{7}
\]

Indeed, the map factors through multiplication by \(P\) on \((\mathbb Z/d)^m\); Smith transformations are invertible over that group, and multiplication by \(s_i\) has image size \(d/\gcd(d,s_i)\). The answer does not depend on the chosen lift or common denominator.

For example, independent phases \(\Theta=\operatorname{diag}(1/n_1,\ldots,1/n_m)\) require

\[
F(\mathcal T)\geq\frac12\sum_i\log n_i.
\]

A mutual BF pairing \(\Theta=\left(\begin{smallmatrix}0&1/n\\1/n&0\end{smallmatrix}\right)\) instead gives \(|B|=n^2\) and \(F\geq\log n\), even though the two self-monodromies vanish.

## Compact Chern Simons realization

For a nonsingular symmetric integral level matrix \(K\), compact Abelian Chern–Simons theory has discriminant group and pairing

\[
\mathcal A=\mathbb Z^r/K\mathbb Z^r,
\qquad |\mathcal A|=|\det K|,
\qquad b(q,q')=\exp(2\pi i q^TK^{-1}q').
\tag{8}
\]

Its standard sphere value is \(F_{\rm CS}=\tfrac12\log|\det K|\). Even \(K\) gives the bosonic theory; the usual spin refinement for odd \(K\) leaves this modulus and the finite bilinear pairing unchanged. The lattice and discriminant description is developed in [Belov–Moore, arXiv:hep-th/0505235v1](https://arxiv.org/html/hep-th/0505235v1).

For an integer charge matrix \(Q\), the statistical matrix is

\[
\Theta=Q^TK^{-1}Q\pmod{\mathbb Z}.
\tag{9}
\]

The reduced denominator \(n\) of any nonzero entry divides \(|\det K|\). More invariantly, the image order (7) divides \(|\mathcal A|\). Hence a specified positive-mass flow to this compact theory implies

\[
F(\mathcal T)\geq\frac12\log|\det K|
\geq\frac12\log|B|.
\tag{10}
\]

Large entries of \(K\) alone do not provide weak nontrivial statistics at zero topological cost. For instance,

\[
K_k=\begin{pmatrix}k&1\\1&0\end{pmatrix},
\qquad
K_k^{-1}=\begin{pmatrix}0&1\\1&-k\end{pmatrix},
\qquad |\det K_k|=1.
\tag{11}
\]

For every integer charge vector, all mutual monodromies are integral. The large integer \(k\) does not produce a small nonzero fractional statistical phase. This statement concerns the topological monodromy; it does not identify every integer-statistics matter theory with a free scalar or exclude nontrivial local contact interactions.

## Quotient stability

In an Abelian topological phase, let \(L\subset\mathcal A\) be an anomaly-free isotropic one-form subgroup to be condensed, and suppose it is neutral on the tracked charges:

\[
H\subset L^\perp.
\tag{12}
\]

The quotient anyon group is \(\mathcal A'=L^\perp/L\). The image of the tracked subgroup is

\[
H'=H/(H\cap L),\qquad
R'=R/(H\cap L),
\qquad
H'/R'\cong H/R=B.
\tag{13}
\]

Here \(H\cap L\subset R\) follows from (12). Thus the entire tracked statistical matrix and the nondegenerate image \(B\) survive. Although condensation lowers the full topological free energy by \(\log|L|\), the quotient still obeys

\[
F(\mathcal Q')\geq\frac12\log|B|.
\tag{14}
\]

If this gauging is performed in the critical theory, one must separately ensure that it is anomaly-free there, that the quotient is admissible, and that the massive flow gives \(\mathcal Q'\). Under those physical conditions, the endpoint F theorem transfers (14) to the quotient CFT. Removing a topological normalization by such a global-form operation cannot simultaneously keep arbitrarily weak nontrivial tracked statistics and erase their denominator budget.

## Weak statistics consequence

Suppose a tracked monodromy is \(e^{2\pi i p/n}\), with \(p/n\) reduced and nonintegral. Let \(\delta\in(0,1/2]\) be its distance from an integer. Its order \(n\) divides \(|B|\), and \(\delta\geq1/n\). Therefore

\[
\boxed{F(\mathcal T)\geq\frac12\log n
\geq\frac12\log\frac1\delta.}
\tag{15}
\]

For a sequence with \(\delta\to0\) and bounded \(C_T\), this forces

\[
F-k_sC_T\longrightarrow+\infty.
\tag{16}
\]

Thus a fixed-field weak-statistics limit with a bounded local stress response cannot approach a negative scalar-bound gap while its compact topological endpoint is retained. No perturbative estimate of \(F\), or sign assumption for a finite-order remainder, was used. A sequence in which the number of local degrees of freedom or \(C_T\) also diverges is not excluded by (16).

A candidate violation with the specified phase must satisfy the explicit necessary condition

\[
n<e^{2k_sC_T},
\qquad \delta>e^{-2k_sC_T}.
\tag{17}
\]

In particular, if even one tracked phase has order at least two, the target already holds whenever

\[
\boxed{
C_T\leq\frac{\log2}{2k_s}
=0.0515938928738572\ldots
=5.43158732988964\ldots\,C_{T,s}.
}
\tag{18}
\]

Equation (18) is a practical exclusion criterion, not a claimed universal upper bound on the stress coefficient of a Chern–Simons matter fixed point. Its application needs the physical mass deformation and the actual \(C_T\) of the candidate. The full universal CFT quantifier remains open.
