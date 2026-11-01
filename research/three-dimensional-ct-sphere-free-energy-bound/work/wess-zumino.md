# Wess–Zumino localization inequality

## Result

**Status:** an analytic subfamily result, with the derivation below; the universal three-dimensional proposition remains open. The result has not undergone separate independent review.

For an ungauged three-dimensional \(\mathcal N=2\) Wess–Zumino SCFT whose localized sphere determinant consists of chiral multiplets with physical superconformal charges \(r_i\in[1/2,1]\),

\[
F\geq \frac{4\pi^2\log2}{3}C_T
=\bigl(k_s+2\zeta(3)\bigr)C_T.
\]

This is stronger than the target scalar bound. Free chiral multiplets saturate this stronger inequality. If at least one charge lies strictly between \(1/2\) and \(1\), the stronger inequality is strict.

The statement includes the usual polynomial Wess–Zumino fixed points after massive fields have been integrated out. Each elementary gauge-invariant chiral primary obeys \(r_i\geq1/2\). A field in a nonzero superpotential monomial of degree \(d\geq3\) has \(r_i\leq2-(d-1)/2\leq1\). A decoupled chiral field has \(r_i=1/2\). This argument assumes the ordinary Wess–Zumino description, with its physical superconformal R symmetry and any decoupled multiplets correctly included; it is not a classification of all supersymmetric CFTs.

## Source and scope

The input is the exact chiral localization formula of Nishioka–Yonekura, [arXiv:1303.1522v1](https://arxiv.org/abs/1303.1522v1), equation (1.4), equation (2.6), and the integral directly below equation (2.6) in Section 2.2. The relevant normalization is

\[
C_T=\frac{3}{2\pi^2}\tau_{RR},\qquad
\tau_{RR}^{\mathrm{free\ chiral}}=\frac14.
\]

Both \(F\) and the localized \(\tau_{RR}\) are sums of individual chiral contributions in an ungauged Wess–Zumino model. Superpotential interactions enter through the allowed physical R charges. No gauge matrix integral or complex measure is present.

The supplied [2307.05164v2 source](../input/arxiv-2307.05164v2/source/ConformalBoundsThreeDimensions-h.tex) already contains specific Wess–Zumino checks and commented-out numerical checks of the one-chiral charge interval. The contribution here is an analytic inequality over that interval. No claim of literature novelty is made.

## One-chiral reduction

Set \(y=1-r\), so \(0\leq y\leq1/2\), and define

\[
f(y)=-\ell(y)=\int_0^y\pi t\cot(\pi t)\,dt,
\]

\[
t(y)=\frac{2}{\pi^2}\int_0^\infty dx\left[
y\left(\frac1{x^2}-\frac{\cosh(2yx)}{\sinh^2x}\right)
+\frac{(\sinh 2x-2x)\sinh(2yx)}{2\sinh^4x}
\right].
\]

Here \(t(y)\) denotes the one-chiral contribution to \(\tau_{RR}\), not a new stress-tensor convention. The desired stronger inequality is

\[
f(y)\geq(\log4)t(y).
\]

At the interval endpoints,

\[
f(0)=t(0)=0,\qquad
f(1/2)=\frac{\log2}{2},\qquad t(1/2)=\frac14.
\]

For example, the last equality follows directly from the integral: at \(y=1/2\), the integrand without \(2/\pi^2\) becomes

\[
\frac1{2x^2}+\frac{\cosh x}{2\sinh^2x}-\frac{x}{\sinh^3x}
=\frac1{2x^2}+\frac12\frac{d}{dx}\left(\frac{x\cosh x}{\sinh^2x}\right)+\frac{x}{2\sinh x}.
\]

The first two terms cancel after integration with a common lower cutoff. The remaining integral is \(\frac12\int_0^\infty x/\sinh x\,dx=\pi^2/8\).

## Series derivation

The cotangent expansion gives, uniformly on the interval,

\[
f(y)=y-\sum_{n\geq1}a_n y^{2n+1},
\qquad a_n=\frac{2\zeta(2n)}{2n+1}>0.
\]

For the second function, integration by parts after subtracting its linear term gives

\[
t(y)=cy-\frac{2}{\pi^2}\int_0^\infty
\frac{x\,[\sinh(2yx)-2yx]}{\sinh^4x}\,dx,
\qquad c=t'(0).
\]

The subtraction makes the integration by parts boundary term vanish at both endpoints. The linear coefficient is

\[
c=\frac{2}{\pi^2}\lim_{\epsilon\to0}
\left[\frac2\epsilon-2\int_\epsilon^\infty\frac{x^2}{\sinh^4x}\,dx\right]
=\frac49+\frac{4}{3\pi^2}.
\]

To evaluate this finite part without zeta regularization, use

\[
\operatorname{csch}^4x=\frac16(\operatorname{csch}^2x)''-\frac23\operatorname{csch}^2x.
\]

Twice integrating the first term by parts and using \(\int_0^\infty x^2\operatorname{csch}^2x\,dx=\pi^2/6\) yields

\[
\int_\epsilon^\infty\frac{x^2}{\sinh^4x}\,dx
=\frac1\epsilon-\frac13-\frac{\pi^2}{9}+O(\epsilon).
\]

Expanding the positive subtracted hyperbolic sine, and using

\[
\operatorname{csch}^4x=\frac83\sum_{m\geq1}(m^3-m)e^{-2mx},
\]

gives

\[
t(y)=cy-\sum_{n\geq1}b_ny^{2n+1},
\qquad
b_n=\frac{8(n+1)}{3\pi^2}\bigl[\zeta(2n)-\zeta(2n+2)\bigr]>0.
\]

All integral interchanges in the subtracted expression involve nonnegative terms. Both displayed series and their first two derivatives converge uniformly on \([0,1/2]\).

## Concavity proof

Define \(D(y)=f(y)-(\log4)t(y)\). For every \(n\geq1\),

\[
\frac{b_n}{a_n}
=\frac{4(n+1)(2n+1)}{3\pi^2}
\frac{\zeta(2n)-\zeta(2n+2)}{\zeta(2n)}.
\]

Since the difference of zeta functions has no \(m=1\) term,

\[
\zeta(2n)-\zeta(2n+2)
\leq4^{-(n-1)}\bigl[\zeta(2)-\zeta(4)\bigr].
\]

Also \(\zeta(2n)\geq1\), and \((n+1)(2n+1)/4^{n-1}\leq6\); the latter sequence decreases for integer \(n\geq1\). Therefore

\[
\frac{b_n}{a_n}\leq
\frac8{\pi^2}\bigl[\zeta(2)-\zeta(4)\bigr]
=\frac43-\frac{4\pi^2}{45}.
\]

The product of the last constant with \(\log4\) is strictly less than one. Even the elementary estimates \(\pi^2>9\) and \(\log4<3/2\) give an upper bound \(4/5<1\). Thus every coefficient \(a_n-(\log4)b_n\) is positive, and

\[
D''(y)=-\sum_{n\geq1}(2n)(2n+1)
\bigl[a_n-(\log4)b_n\bigr]y^{2n-1}<0
\quad (0<y\leq1/2).
\]

The endpoint values are \(D(0)=D(1/2)=0\). Concavity now proves \(D(y)\geq0\), with strict positivity in the interior. Summing this inequality over chiral multiplets and substituting \(C_T=3\tau_{RR}/(2\pi^2)\) proves the stated subfamily bound.

## Consequence and remaining gap

This closes the ungauged Wess–Zumino route to a counterexample within the stated charge range, with a finite margin relative to the scalar bound whenever \(C_T>0\). No large-rank approximation or numerical optimization is needed.

The proof does not extend directly to gauge theories: their localized observables involve a matrix integral, gauge determinants, and sometimes an oscillatory Chern–Simons measure. Nor does it constrain nonsupersymmetric scalar fixed points, which can approach the sharper scalar endpoint. Those remain appropriate directions for the universal problem.

The companion [calculation](wess-zumino.py) evaluates the series and representative charges. It is a reproducibility aid; the sign claim above follows from the analytic coefficient estimate.
