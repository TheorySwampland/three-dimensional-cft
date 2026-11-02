# Hyperbolic ratio integral

## Result

For real parameters \(0\leq a<b\) and \(p>0\),

\[
\boxed{\int_0^\infty
\left(\frac{\cosh(av)}{\cosh(bv)}\right)^{2p}dv
\leq \frac1{2p(b-a)}
+\frac{3\sqrt2}{2\sqrt{p(b^2-a^2)}}.}
\]

In particular, with \(\tau>0\), \(a=|\tau-1|/2\), and \(b=(\tau+1)/2\), this becomes

\[
\boxed{\int_0^\infty
\left[\frac{\cosh(|\tau-1|v/2)}{\cosh((\tau+1)v/2)}\right]^{2p}dv
\leq\frac1{2p\min(\tau,1)}
+\frac{3\sqrt2}{2\sqrt{p\tau}}.}
\]

The first term retains its exact coefficient. This matters when the bound is used in the [Pólya density estimate](polya-density-bound.md). The proof below is elementary and has not undergone separate independent review.

## Convexity reduction

The function \(x\mapsto\log\cosh x\) is convex and vanishes at zero. Hence

\[
\log\cosh(av)\leq\frac ab\log\cosh(bv),
\]

and, putting \(t=p(b-a)/b>0\),

\[
\int_0^\infty\left(\frac{\cosh(av)}{\cosh(bv)}\right)^{2p}dv
\leq \frac1b J(t),
\qquad
J(t)=\int_0^\infty\operatorname{sech}^{2t}x\,dx.
\]

It remains to prove

\[
J(t)\leq\frac1{2t}+\frac3{2\sqrt t}.
\]

## Small exponent

For \(0<t\leq1\), \(\cosh x\geq e^x/2\) gives

\[
J(t)\leq\frac{4^t}{2t}.
\]

Convexity of \(4^t\) on \([0,1]\) gives \(4^t\leq1+3t\). Therefore

\[
J(t)\leq\frac1{2t}+\frac32
\leq\frac1{2t}+\frac3{2\sqrt t}.
\]

## Large exponent

The function \(\log\cosh x/x^2\) is decreasing for \(x>0\). Indeed, its derivative has the sign of

\[
x\tanh x-2\log\cosh x,
\]

whose derivative is \(x\operatorname{sech}^2x-\tanh x\leq0\). The last inequality follows from \(\sinh x\cosh x\geq x\), and the expression vanishes at zero.

For each fixed \(y>0\), this proves that \(t\log\cosh(y/\sqrt t)\) increases with \(t\). Consequently

\[
\sqrt t\,J(t)
=\int_0^\infty
\exp\!\left[-2t\log\cosh\left(\frac y{\sqrt t}\right)\right]dy
\]

decreases with \(t\). Since \(J(1)=1\), for \(t\geq1\) one has \(J(t)\leq t^{-1/2}\). This is stronger than the required bound.

## Conversion of scale

Combining the two ranges,

\[
\frac1b J\!\left(\frac{p(b-a)}b\right)
\leq\frac1{2p(b-a)}
+\frac3{2\sqrt{pb(b-a)}}.
\]

Finally, \(b+a\leq2b\) implies

\[
\frac1{\sqrt{pb(b-a)}}
\leq\frac{\sqrt2}{\sqrt{p(b^2-a^2)}},
\]

which proves the first displayed result. The specialization uses \(b-a=\min(\tau,1)\) and \(b^2-a^2=\tau\).
