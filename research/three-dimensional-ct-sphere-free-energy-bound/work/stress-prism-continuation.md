# Prism stress continuation

Status, 2026-11-01: the formerly unevaluated \(R'_hD^{\otimes3}R'_h\) sewing has been reduced to an explicit, finite, positive momentum integral, and a numerical implementation has no unevaluated loop subvertices. Its contribution to the stress coefficient is negative. This is a finite term in the prism decomposition, not yet the full regulated prism coefficient. The scalar tadpole/evanescent matching remains conditional. A second exact result is the finite prism auxiliary self-energy in [stress-selfenergy.md](stress-selfenergy.md).

## Finite vertex

Use the normalization of [stress-next-order.md](stress-next-order.md):

\[
G(k)=\frac1{k^2},\qquad
H(k)=\frac1{16|k|},\qquad D(k)=16|k|,
\qquad \int_k=\int\frac{d^3k}{(2\pi)^3}.
\]

Take the off-diagonal metric source \(g_{12}=g_{21}=h\), with source momentum \(q=(0,0,Q)\), \(Q>0\). Its scalar propagator insertion is

\[
G'_h(\ell+q,\ell)
=\frac{2\ell_1\ell_2}{\ell^2(\ell+q)^2}.
\tag{1}
\]

The curvature improvement has zero first TT variation for this momentum. Trace density variations likewise vanish. Thus all first variations below are obtained from (1), with no stress rescaling.

The first variation of the bubble \(H=G^2/2\) evaluates to

\[
\boxed{
H'_h(q;k,-q-k)=
\frac{k_1k_2(2Q+|k|+|q+k|)}
{8|k||q+k|(Q+|k|+|q+k|)^2}.}
\tag{2}
\]

One derivation starts with

\[
H'_h=2\int_\ell
\frac{\ell_1\ell_2}
{\ell^2(\ell+q)^2(\ell-k)^2}.
\]

In Feynman parameters, the numerator transverse to \(q\) is \(x_k^2k_1k_2\). Its integral gives (2). Equivalently, the conserved scalar–scalar–stress form factor is proportional to \((2Q+a+b)/(ab(Q+a+b)^2)\); the constant-metric limit fixes its coefficient:

\[
H'_h(0;k,-k)=\frac{k_1k_2}{16|k|^3}.
\]

For \(k_1+k_2+k_3=-q\), define the finite tensor box

\[
\mathcal B_{12}(Q_0,Q_1,Q_2,Q_3)
=\int_\ell\frac{\ell_1\ell_2}
{\prod_{a=0}^3(\ell+Q_a)^2}.
\]

The cubic vertex variation is

\[
V'_h(q;k_1,k_2,k_3)
=2\sum_{i=1}^3
\mathcal B_{12}(0,q,q+k_i,-k_{i+2}),
\tag{3}
\]

where indices are cyclic. The star–triangle defect is therefore

\[
\boxed{
R'_h(q;k_1,k_2,k_3)
=V'_h
-2\sum_{i=1}^3
\frac{H'_h(q;k_i,-q-k_i)}
{|k_{i+1}||k_{i+2}|}.}
\tag{4}
\]

The factor two in the subtraction is \(512/(16^2)\), so no auxiliary normalization has been suppressed.

## Exact box reduction

There is no numerical inner loop in (3). Let

\[
S_{ab}=|Q_a-Q_b|^2,\qquad b=S^{-1}\mathbf 1.
\]

In three dimensions the scalar box reduces exactly to triangles:

\[
I_4(Q_0,Q_1,Q_2,Q_3)
=\sum_{a=0}^3 b_a I_3(Q_0,\ldots,\widehat Q_a,\ldots,Q_3),
\tag{5}
\]

\[
I_3(A,B,C)=\frac1{8|A-B||B-C||C-A|},
\qquad I_2(A,B)=\frac1{8|A-B|}.
\tag{6}
\]

For completeness, (5) follows directly by integration by parts on the Feynman simplex. With \(F=x^TSx/2\) and tangent vector \(v_a=b_a-(\sum b)x_a\), one has \(v\cdot\nabla F=1-2(\sum b)F\). The bulk term proportional to \(F^{-3/2}\) cancels because \(d+1-n=0\) for \(d=3,n=4\); the boundary terms are the four triangles.

Set \(Q_0=0\) and form the matrix \(M\) whose rows are \(Q_1,Q_2,Q_3\). Cartesian loop components are algebraically

\[
\ell_i=\frac12\sum_{a=1}^3(M^{-1})_{ia}
\left[D_a-D_0-|Q_a|^2\right],
\qquad D_a=(\ell+Q_a)^2.
\tag{7}
\]

Substitution into \(\ell_1\ell_2\) reduces the tensor box to (5), triangles, bubbles, and triangles with one quadratic numerator. The latter are reduced by

\[
2\ell\cdot(Q_b-Q_a)
=D_b-D_a-(|Q_b|^2-|Q_a|^2).
\]

This finite reduction is implemented in [stress-prism-momentum.py](stress-prism-momentum.py), using 60-digit arithmetic, and vectorized in [stress-prism-integral.py](stress-prism-integral.py). Gram-degenerate configurations are smooth limits of the integral but ill-conditioned in (7); the numerical code uses high precision in the identified extreme momentum-ratio sectors.

An independent Feynman-parameter integration of one generic box gave \(0.0044974,\ 0.0045053,\ 0.0045294,\ 0.0045029\) across four importance-sampled runs, compared with the algebraic value \(0.004503039297218662\). The parameter estimates have ordinary sampling errors of roughly \(3\text{–}4\times10^{-5}\). This check tests the finite box value directly rather than only comparing two implementations of its reduction.

## Sewing integral

Strip the overall momentum delta function, fix \(Q=1\), and put \(c=-q-a-b\). The \(R\)-quadratic part of \(P/12\) contributes

\[
\boxed{
c_{2,R}
=-\frac{16384}{3\pi^6}
\int_{\mathbb R^3}d^3a
\int_{\mathbb R^3}d^3b\,
|a||b||c|\,R'_{12}(q;a,b,c)^2.}
\tag{8}
\]

The coefficient includes the factor two from the second variation of \(RDR\), the prism symmetry factor \(1/12\), the three factors \(D=16|k|\), the Fourier measures, and the stress extraction factor \(-512\). Thus (8) is in the same \(c_2\) normalization as the sphere-gap comparison.

The integrand is nonnegative. The coefficient in (8) is negative unless \(R'\) vanishes, which it does not. For example, at

\[
q=(0,0,1),\quad
a=(0.7,1.1,0.3),\quad
b=(-0.6,0.2,0.8),
\]

the exact finite reduction gives

\[
R'_{12}
=0.000341803807249740892719927\ldots.
\]

No counterterm or subtraction is needed for the integral in (8). Its ultraviolet and infrared sector estimates are given in [stress-prism-saddle.md](stress-prism-saddle.md). In particular:

* In a pair-hard region the \(1/|x_1-x_2|\) collision terms cancel between \(V'\) and the differentiated star–triangle expression. The next nonanalytic term gives \(R'=O(K^{-4})\).
* In the all-hard region coordinate covariance removes the constant and linear metric jet, giving at worst \(R'=O(Q^2K^{-5})\), enough for integrability. Generic 60-digit evaluations find the stronger \(K^{-6}\) behavior.
* A single soft auxiliary momentum gives at worst \(R'=O(|k|^{-1})\), compensated by \(D(k)\) and the integration measure. Two simultaneously soft momenta are likewise integrable because the TT scalar-loop numerator contributes two soft powers.

These statements establish convergence of the displayed first-variation sewing in the analyzed Euclidean sectors. They do not justify dropping regulator remnants elsewhere in the original second variation.

## Numerical evaluation

The numerical integration removes the common azimuth analytically. With \(e=(1,i,0)\), the polarization response \(R'_{ee}\) obeys

\[
\left\langle (R'_{12})^2\right\rangle_{\text{common azimuth}}
=\frac12|R'_{ee}|^2.
\]

This leaves a five-dimensional integral in two radial variables, two polar cosines, and one relative azimuth. The radials use \(r=x/(1-x)\). A symmetric partition into the three regions where one auxiliary momentum is smallest avoids a rarely sampled soft third leg.

Initial double-precision estimates clustered near \(c_{2,R}=-0.0049\). A few samples with one extremely small momentum and a nearly degenerate Gram matrix were inaccurate; direct 60-digit evaluation identified and corrected that numerical issue. For example, one such sample returned \(R'_{ee}\simeq51.146+0.0262i\) in double precision but \(0.00262286+0.00000973566i\) at 60 digits. Those raw runs must not be used as error-controlled estimates.

The corrected script provides the option --mp-fallback for the problematic momentum-ratio sectors. The finite radial cutoff and angular conditioning exclusion are numerical controls, not a field-theory regulator. A numerical estimate for (8) is therefore distinct from a rigorous enclosure and from the unresolved \(1/N\) remainder of the physical CFT.

Two completed corrected runs used \(2^{19}\) Sobol samples, symmetric radial cutoff \(40\), angular exclusion \(0.001\), and the smallest-momentum partition:

| Scramble seed | Integral in (8) before its prefactor | \(c_{2,R}\) | High-precision samples |
| --- | --- | --- | --- |
| 3 | \(0.0008627001360662716\) | \(-0.004900713510465403\) | 5741 |
| 5 | \(0.0008645356126143674\) | \(-0.0049111402443226745\) | 5737 |

The raw records are [seed 3](stress-prism-integral-3.json) and [seed 5](stress-prism-integral-5.json). Their difference measures sampling variation only. No rigorous tail or angular-exclusion enclosure has been established, so the justified numerical description is \(c_{2,R}\approx-0.0049\), without certified error bars. The negative sign itself follows from the convergent positive integral, independently of this numerical estimate.

For example, the first corrected run is reproducible with:

    uv run --with numpy --with scipy --with mpmath research/three-dimensional-ct-sphere-free-energy-bound/work/stress-prism-integral.py --power 19 --cutoff 40 --angle-cut .001 --partition --mp-fallback --seed 3

## Regulator status

The exact finite prism self-energy is

\[
S_{{\rm pr},\delta}(p)=
\frac{\mu^{4\delta}|p|^{-1-4\delta}}{2\pi^{3/2}}
\frac{\Gamma(1-\delta)^2\Gamma(-\frac12+2\delta)}
{\Gamma(\frac12+\delta)^2\Gamma(2-2\delta)}
=-\frac1{\pi^2|p|}
\left[1+\delta\left(6+4\log\frac{\mu}{|p|}\right)+O(\delta^2)\right],
\tag{9}
\]

when \(D_\delta(k)=16\mu^{2\delta}|k|^{1-2\delta}\). It has no pole. Its symmetry factor gives \(\Sigma_{\rm pr}/H=-8/\pi^2\), or a propagator normalization correction \(+8/(\pi^2N)\). The fact that the prism anomalous-dimension residue vanishes at \(d=3\) does not mean this finite nonlocal subintegral vanishes.

The first derivative in (9) changes if the position-space rather than momentum-space regulator amplitude is held fixed. [stress-selfenergy.md](stress-selfenergy.md) records this dependence explicitly. Such \(O(\delta)\) terms can matter when combined with a pole in another subintegral.

The formal strict-dimensional decomposition would give

\[
c_{2,\rm prism}
\stackrel{\text{formal}}=
-\frac{1024}{45\pi^4}+c_{2,R}.
\tag{10}
\]

The first term was evaluated in the preceding batch. Equation (10) is still conditional: the original regulated action must produce this decomposition after the scalar tadpole, metric seagull, and evanescent terms have been combined.

A specific dangerous pair-hard term has been isolated:

\[
R''\supset\frac{16}{\pi^2}w''(X)G_0(X,y)^2\log|x_1-x_2|,
\qquad w_g=G_g(X,X)_{\rm ren}.
\]

Its proposed cancellation is tied to critical mass tuning. In the TT \(p,-p\) channel, the candidate residue factorizes into \(w''(p,-p)\int_Q H(Q)\), a quadratic scalar tadpole. That factorization is useful evidence for the subtraction mechanism. It is not a substitute for displaying one common covariant regulator and matching the overlapping regions and off-round response. The full-prism upper bound \(-1024/(45\pi^4)\), although suggested by (8)–(10), is therefore retained as conditional.

## Remaining calculation

The finite sewing term and the finite self-energy are genuine progress beyond the previous unknown-master checkpoint. The physical coefficient \(c_2\) still requires the pillow, tetrahedron, and regulator-counterterm response. [stress-selfenergy.md](stress-selfenergy.md) now provides an explicit tetrahedron pole and logarithm and a further finite negative quadratic term, but its remaining linear-defect and metric-response terms have not been evaluated.
