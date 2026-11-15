# Positive reference kernel for an equal-rank cycle

## Result

Consider a massless, zero-FI \(\mathcal N=4\) cycle of \(L\) gauge nodes \(U(N)\), with one ordinary bifundamental on each cyclic edge and \(M_i\geq1\) fundamentals at every node. The usual interpretation for \(L=2\) has two bifundamentals between the two nodes; for \(L=1\) the cyclic edge is an adjoint hypermultiplet, including its neutral weights. Use the standard full gauge-group and Weyl normalization, with no Chern–Simons or BF coupling.

Strip the \(\tanh^2\) factor from every positive root, leaving the smooth positive reference integral \(Z_0\) defined below. Then

\[
\boxed{
F_0:=-\log Z_0
\geq LN\log2+L\log(N!)-N\sum_{i=1}^L\log I_{M_i},
\qquad
I_M=\int_{\mathbb R}\frac{dx}{(2\cosh\pi x)^M}.}
\tag{1}
\]

In particular,

\[
\boxed{F_0\geq N\left(L+\sum_iM_i\right)\log2+L\log(N!).}
\tag{2}
\]

The argument preserves the cycle geometry: its bound grows with the gauge rank and number of nodes, rather than counting the \(LN^2\) bifundamental weights independently. It follows from a positive Gram kernel with an exactly constant diagonal. The derivation awaits independent review. A stress comparison is a separate input; this note establishes the absolute reference normalization needed for it.

## One-link kernel

Let

\[
k(x)=\frac1{2\cosh\pi x},
\qquad
\Delta_c(x)=\prod_{a<b}2\cosh\!\bigl(\pi(x_a-x_b)\bigr),
\]

and define the symmetric positive link function on two \(N\)-tuples by

\[
\boxed{
R_N(x,y)=\Delta_c(x)\Delta_c(y)
\prod_{a,b=1}^N k(x_a-y_b).}
\tag{3}
\]

It is continuous even when coordinates within either tuple coincide. Its diagonal is immediate from the product formula:

\[
R_N(x,x)=2^{-N}.
\tag{4}
\]

Indeed the off-diagonal hyperbolic-cosine factors cancel \(\Delta_c(x)^2\), while each of the \(N\) diagonal factors contributes \(k(0)=1/2\).

The stronger fact is that \(R_N\) is positive semidefinite as a kernel on configurations. To prove it, begin with strictly ordered coordinates and put

\[
A_N(x)=\prod_{a<b}\tanh\!\bigl(\pi(x_b-x_a)\bigr)>0.
\]

The hyperbolic Cauchy determinant identity gives, including all factors of two,

\[
\det[k(x_a-y_b)]_{a,b=1}^N
=A_N(x)A_N(y)R_N(x,y).
\tag{5}
\]

For example, this follows from the rational Cauchy identity after setting \(X_a=e^{2\pi x_a}\), \(Y_b=e^{2\pi y_b}\) and writing \(k(x_a-y_b)=\sqrt{X_aY_b}/(X_a+Y_b)\).

The one-particle kernel is itself positive semidefinite. With Fourier phase \(e^{2\pi ipx}\), the elementary identity \(\widehat k=k>0\) realizes it as the Gram kernel of

\[
u_x(p)=\sqrt{k(p)}e^{2\pi ipx}\in L^2(\mathbb R,dp).
\]

The exterior products \(u_{x_1}\wedge\cdots\wedge u_{x_N}\) therefore have Gram kernel \(\det[k(x_a-y_b)]\). Dividing each such vector by the positive real number \(A_N(x)\) proves the Gram representation (5) for \(R_N\). Equivalently, every finite matrix \([R_N(x^{(r)},x^{(s)})]_{r,s}\) is positive semidefinite.

Cauchy–Schwarz and (4) now imply the uniform pointwise estimate

\[
\boxed{0<R_N(x,y)\leq2^{-N}.}
\tag{6}
\]

Ordering is harmless because (3) is separately symmetric in both tuples. General coincident configurations follow by approximating them by strictly ordered tuples: (3) is continuous and its denominator never vanishes. The same limiting argument extends the positive-semidefinite Gram matrices, so no division by a vanishing \(A_N\) is made at a coincident configuration.

## Reference integral

Write \(x^{(L+1)}=x^{(1)}\), and set

\[
Z_0=\frac1{(N!)^L}\int_{\mathbb R^{LN}}
\prod_{i=1}^L R_N\!\left(x^{(i)},x^{(i+1)}\right)
\prod_{i=1}^L\prod_{a=1}^N k(x_a^{(i)})^{M_i}
\prod_i d^Nx^{(i)}.
\tag{7}
\]

Each node belongs to two cyclic link endpoints, so the numerator in (7) contains precisely \(\Delta_c(x^{(i)})^2\) at that node. Thus (7) is exactly the original quiver localization integral with every vector factor \(4\sinh^2\pi(x_a-x_b)\) replaced by \(4\cosh^2\pi(x_a-x_b)\). For a one-node cycle, (4) reduces (7) to the independent-particle reference of [the adjoint-hyper calculation](fermi-gas-density.md), with the required neutral-adjoint factor \(2^{-N}\).

Apply (6) to all \(L\) links. Since every \(M_i\geq1\), all remaining one-body integrals are finite, and

\[
\boxed{
Z_0\leq\frac{2^{-LN}}{(N!)^L}
\prod_{i=1}^L I_{M_i}^{\,N}.}
\tag{8}
\]

This proves (1) and, at the same time, convergence of the reference measure. The beta integral is

\[
I_M=\frac{\Gamma(M/2)}{2^M\sqrt\pi\,\Gamma((M+1)/2)}.
\]

Alternatively, \(k\leq1/2\) and \(\int k=1/2\) imply \(I_M\leq2^{-M}\); substituting this into (1) proves (2).

## Pair-coupling inequality

The original theory is recovered by multiplying the reference density by \(e^{-E}\), where

\[
E=\sum_{i=1}^L\sum_{a<b}
V\!\left(2\pi(x_a^{(i)}-x_b^{(i)})\right),
\qquad
V(t)=-2\log\tanh(|t|/2)\geq0.
\]

Indeed \(e^{-V(2\pi x)}=\tanh^2(\pi x)\), which changes every reference \(4\cosh^2\) root factor back to \(4\sinh^2\).

Introduce the same coupling \(\lambda\in[0,1]\) in every root factor and denote the resulting free energy by \(F_\lambda\). The reference bound (8), exponential one-body decay and locally integrable logarithmic collision singularities justify differentiation. As in the adjoint-hyper case,

\[
F_\lambda'=\langle E\rangle_\lambda,
\qquad F_\lambda''=-\operatorname{Var}_\lambda(E)\leq0.
\]

The tangent inequality at the original theory, \(\lambda=1\), gives the useful combined statement

\[
\boxed{
F\geq F_0+\langle E\rangle
\geq N\left(L+\sum_iM_i\right)\log2
+L\log(N!)+\langle E\rangle.}
\tag{9}
\]

Thus the root-pair energy is controlled by a sphere free energy with the correct absolute normalization. A separate comparison of the original stress insertion with \(E\) can use (9) directly.

## Scope

Equal gauge ranks are used in the exterior-power kernel (5). At least one fundamental at every node is used after the links are bounded in (8). The estimate does not establish the same reference bound for unequal ranks, for an affine cycle with unflavored nodes, or for a graph whose degree is not two. In particular, a cycle anchored at only one node still requires a transfer or propagation estimate that retains some link dependence. Positivity of the Gram kernel alone is not asserted to give a bounded operator on the unweighted configuration-space \(L^2\) space.

All factors \(2^{-LN}\), \((N!)^{-L}\), and the one-body integrals in (8) belong to the supplied full localization measure. No central \(U(1)\), neutral matter, or topological factor is divided away.
