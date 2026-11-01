# Balanced quiver kernel

## Obstruction to a matter-count bound

The SQCD lower bound \(F\geq n_{\rm hyp}\log2\), with \(n_{\rm hyp}\) the total complex dimension of the hypermultiplet representation, does **not** extend to general good or balanced unitary quivers.

Consider the balanced tail \(T[SU(N)]\), with gauge ranks \(1,2,\ldots,N-1\) and \(N\) fundamentals at the final node. Its matter count is

\[
n_{\rm hyp}=\sum_{j=1}^{N-2}j(j+1)+N(N-1)
=\frac{N(N^2-1)}3.
\]

The exact mass/FI determinant in [Benvenuti–Pasquetti, arXiv:1105.2551v2](https://arxiv.org/abs/1105.2551v2), Section 4.1, equations (34)–(36), gives at the conformal point

\[
Z_{T[SU(N)]}(0,0)=\frac1{(2\pi)^{N(N-1)/2}\prod_{j=1}^{N-1}j!},
\qquad
F_N=\frac{N(N-1)}2\log(2\pi)+\sum_{j=1}^{N-1}\log(j!).
\]

Already for \(N=4\),

\[
F_4=6\log(2\pi)+\log12
=13.512169048244\ldots
<20\log2=13.862943611199\ldots.
\]

The inequality is exact: it is equivalent to \(3\pi^6<4096\), which follows, for example, from \(\pi^2<10\). At large \(N\), \(F_N\sim\frac12N^2\log N\) while \(n_{\rm hyp}\sim N^3/3\). Thus no fixed positive coefficient multiplying this ultraviolet matter count can be a universal lower bound for all these quivers.

This is an obstruction to the proposed auxiliary estimate, **not a counterexample to \(F\geq k_sC_T\)**. It shows why a quiver proof must retain cancellations associated with gauge nodes and mass-dependent kernels.

## Exact balanced U(1) elimination

A concrete extension of the positive-localization method is available for any balanced \(U(1)\) leaf coupled to two hypermultiplet masses \(x_1,x_2\), including a leaf attached to a neighboring \(U(2)\) node. Work at zero FI and hold the physical Coulomb variables fixed under squashing.

Set

\[
k(x)=\frac1{2\cosh(\pi x)},\qquad
G(x)=\frac{2x}{\pi}\tanh(\pi x)
+\left(\frac12+2x^2\right)\operatorname{sech}^2(\pi x).
\]

Here \(G\) is the \(\tau_{RR}\) insertion for one \(\mathcal N=4\) hypermultiplet, obtained from the two chiral insertions in [the squashing derivation](n2-squashing.md). With \(\delta=x_1-x_2\), integrating the leaf's round measure gives

\[
K(\delta)=\int_{\mathbb R}ds\,k(s-x_1)k(s-x_2)
=\frac{\delta}{2\sinh(\pi\delta)}.
\]

The leaf's stress numerator is

\[
J(\delta)=\int_{\mathbb R}ds\,k(s-x_1)k(s-x_2)
\bigl[G(s-x_1)+G(s-x_2)\bigr].
\]

Its exact conditional insertion is

\[
\boxed{
\frac{J(\delta)}{K(\delta)}=L(\delta)
=\frac{2}{3\pi}\left(3\delta+\frac2\delta\right)\coth(\pi\delta)
-\frac43(1+\delta^2)\operatorname{csch}^2(\pi\delta).
}
\]

All apparent singularities at \(\delta=0\) cancel:

\[
K(0)=\frac1{2\pi},\qquad
L(0)=\frac89+\frac{2}{3\pi^2}=0.956436344650447\ldots.
\]

Consequently an exact elimination step replaces the leaf by the positive factor \(K(\delta)\) and adds \(L(\delta)\) to the remaining stress insertion. It preserves both the full sphere normalization and the stress response. There is no covariance term from first squashing derivatives because every determinant is invariant under \(b\leftrightarrow b^{-1}\), so those first derivatives vanish pointwise at \(b=1\).

## Fourier derivation

Use \(\mathcal Ff(p)=\int e^{2\pi ipx}f(x)\,dx\). Both \(k\) and \(j=kG\) are Fourier invariant. For the latter, one may write

\[
j=\left(x^2+\frac14\right)k-\frac1{4\pi^2}k''
-\frac1{\pi^2}\frac{d}{dx}\left(x^2k'\right).
\]

The displayed differential operator commutes with Fourier transformation; this follows directly from the exchanges \(x\leftrightarrow(2\pi i)^{-1}\partial_p\) and \(\partial_x\leftrightarrow-2\pi ip\). Since \(\mathcal Fk=k\), it follows that \(\mathcal Fj=j\).

The leaf numerator therefore satisfies \(J=2(k*j)=2\mathcal F[k^2G]\). The elementary transforms needed to evaluate it are

\[
\mathcal F[\operatorname{sech}^2(\pi x)](p)=4K(p),
\qquad
\mathcal F[\operatorname{sech}^4(\pi x)](p)
=\frac83(1+p^2)K(p).
\]

Integrating the \(x\tanh(\pi x)\) term by parts gives

\[
J(p)=\frac{2}{3\pi^2}
\left[K-pK'-(1+p^2)K''+\pi^2(1+p^2)K\right].
\]

Substitution of \(K=p/[2\sinh(\pi p)]\) yields the boxed expression. Direct quadrature at \(\delta=0\) and \(\delta=0.7\) agrees with it to the working 35-digit precision; the identity itself follows analytically from the transforms.

## Higher-rank continuation

For a full \(T[SU(q)]\) tail, the same exact round formula at zero FI gives the mass-dependent kernel

\[
K_q(m)=\frac{\Delta_{\rm polynomial}(m)}
{\Delta_{2\sinh}(m)\prod_{j=1}^{q-1}j!}.
\]

When a tail is glued to a \(U(q)\) node, this cancels one hyperbolic Vandermonde from the vector measure. In particular, the final-node marginal in \(T[SU(N)]\) is a positive biorthogonal ensemble proportional to

\[
\Delta_{2\sinh}(x)\Delta_{\rm polynomial}(x)
\prod_i k(x_i)^N.
\]

After \(u_i=e^{2\pi x_i}\), its moment integrals involve \((1+u_i)^{-N}\), \(\Delta(u)\), and \(\Delta(\log u)\); the moments are beta-function derivatives. This preserves the cancellations lost by replacing every hypermultiplet contribution with a uniform matter-count bound.

The missing object for a general stress proof is the corresponding **mass-dependent squashing Hessian** of the higher-rank tail. The round determinant determines \(K_q\), but does not determine that Hessian. The balanced \(U(1)\) calculation above supplies it for the first elimination step; it does not prove that the family of resulting insertions closes under subsequent \(U(q)\) integrations. In particular, simply differentiating the known round kernel under a common mass dilation would omit part of the physical squashing response.

This leaves a concrete next calculation: derive the higher-rank conditional stress kernel, or a bound on it compatible with the positive biorthogonal measure. It is preferable to discarding mass dependence, which already fails on the balanced \(T[SU(4)]\) tail.
