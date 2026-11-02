# Pólya density remainder

## Result

Let \(\rho_{r,p}\) be the one-point intensity of the logistic Pólya ensemble in [the tail representation](tail-polya.md), with positive integers \(r,p\), and put \(q=r+p\). The argument below gives a universal constant \(C\) such that

\[
\boxed{
\|\rho_{r,p}\|_{L^2(\mathbb R)}
\leq \frac{q}{\pi\sqrt{2p}}
+\frac{C\sqrt q}{\pi}
\left(1+\frac{\log(e q)}{\sqrt p}\right).
}
\]

The constant is independent of both rank and convolution power. The elementary estimates below allow, conservatively, \(C=1000\); optimizing it is not needed here. Consequently, along a full \(T[SU(q)]\) tail,

\[
\boxed{
\sum_{p=1}^{q-1}\|\rho_{q-p,p}\|_2^2
\leq\frac{q^2}{2\pi^2}\log q+O(q^2).
}
\]

Combining this estimate with [the positive-Fourier variance bound](polya-fourier-variance.md) and [the stress representation](tail-stress-kernel.md) gives

\[
\boxed{
H_q:=\frac{\pi^4}{3}C_T(T[SU(q)])
\leq q^2\log q+O(q^2).
}
\]

In the cross-multiplied form of the target, this proves

\[
\boxed{\liminf_{q\to\infty}
\frac{F_q-k_sC_{T,q}}{q^2\log q}
\geq\frac12-\frac{3k_s}{\pi^4}>0.}
\]

Thus the target inequality holds for all sufficiently large \(q\), within the stated localization framework. This argument does not certify every finite rank, and the constants here are too coarse to make a useful small-rank cutoff. The derivation has not undergone separate independent review; no novelty claim is made. The shorter [Hardy coefficient estimate](polya-density-bound.md) gives an independent sufficient bound with leading stress coefficient \(e/2\).

## Exact rank generating function

Use the dimensionless frequency \(v=\pi\omega\), and write

\[
\mathcal A_{r,p}(v)
=\int_{\mathbb R}e^{ivt/\pi}\rho_{r,p}(t)\,dt.
\]

The Appell coefficient formula in the tail representation implies

\[
\sum_{r\geq1}\mathcal A_{r,p}(v)z^{r-1}
=\frac{C_{p,v}(z)}{(1-z)^2},
\]

\[
C_{p,v}(z)
=z^{-p}
\left[
\frac{\sinh\bigl(vz/(1-z)\bigr)}
{\sinh\bigl(v/(1-z)\bigr)}
\right]^p.
\]

The singularity at \(z=0\) is removable. To verify the identity directly, sum the finite Appell expression using

\[
\sum_{r\geq1}\binom r{j+1}z^{r-1}
=\frac{z^j}{(1-z)^{j+2}}.
\]

The remaining coefficient sum evaluates the ratio of moment-generating functions at arguments \(iv/[\pi(1-z)]\) and \(ivz/[\pi(1-z)]\). This proves the identity first near zero and then throughout \(|z|<1\) by analyticity. The left side converges there because \(|\mathcal A_{r,p}|\leq r\). On the right, \(\operatorname{Re}(1/(1-z))>1/2\), so the hyperbolic-sine denominator has no zero for \(v>0\).

Set

\[
D_{p,v}(z)=C_{p,v}(z)-z^{-p}e^{-pv}.
\]

The main term is a Laurent function, which causes no problem for contour coefficient extraction. Its relevant coefficient is exact:

\[
[z^{r-1}]\frac{z^{-p}e^{-pv}}{(1-z)^2}
=(r+p)e^{-pv}=q e^{-pv}.
\]

Therefore

\[
\mathcal R_{r,p}(v):=\mathcal A_{r,p}(v)-q e^{-pv}
=[z^{r-1}]\frac{D_{p,v}(z)}{(1-z)^2}.
\]

We will bound this remainder in \(L^2(0,\infty;dv)\).

## Modulus estimate

Choose

\[
\eta=e^{-1/q},\qquad z=\eta e^{i\theta},\qquad
d=1-\eta^2,\qquad w=|1-z|,\qquad
\tau=\frac{d}{w^2}>0.
\]

Then \(\eta^{-p}\leq e\) and \(\eta^{-(r-1)}\leq e\). Also

\[
\frac1q\leq d\leq\frac2q.
\]

Writing \(v/(1-z)=u+iy\), one has \(2u=(1+\tau)v\). The numerator argument of the hyperbolic-sine ratio is \(u-v+iy\). Since

\[
|\sinh(x+iy)|^2=\frac{\cosh(2x)-\cos(2y)}2,
\]

and \((A-c)/(B-c)\) decreases in \(c\) when \(B\geq A\),

\[
|C_{p,v}(z)|
\leq\eta^{-p}
\left[
\frac{\cosh\bigl(|\tau-1|v/2\bigr)}
{\cosh\bigl((\tau+1)v/2\bigr)}
\right]^p.
\]

Put \(m=\min(\tau,1)\), \(M=\max(\tau,1)\). The negative logarithm of the ratio in square brackets is

\[
\int_{(M-m)v/2}^{(M+m)v/2}\tanh s\,ds.
\]

On the upper half of this interval, use \(\tanh s\geq\min(s/2,1/2)\). This gives

\[
-\log\frac{\cosh(|\tau-1|v/2)}{\cosh((\tau+1)v/2)}
\geq\frac18\min(\tau v^2,mv).
\]

Since \(e^{-\min(a,b)}\leq e^{-a}+e^{-b}\), Gaussian and exponential integration yield

\[
\boxed{
\|C_{p,\cdot}(z)\|_{L^2(dv)}
\leq e\left[
\frac{\pi^{1/4}}{(p\tau)^{1/4}}
+\frac2{\sqrt{pm}}
\right].
}
\]

By the triangle inequality,

\[
\|D_{p,\cdot}(z)\|_2
\leq e\left[
\frac{\pi^{1/4}}{(p\tau)^{1/4}}
+\frac2{\sqrt{p\min(\tau,1)}}
+\frac1{\sqrt{2p}}
\right].
\tag{1}
\]

No factor exponential in \(p\) has been introduced.

## Improved estimate near the main pole

For \(\tau\geq4p\), retain cancellation against the Cauchy main term. Exactly,

\[
C_{p,v}(z)=z^{-p}e^{-pv}(1-h)^p,
\qquad
h=\frac{e^{2v}-1}{e^{2v/(1-z)}-1}.
\]

The real part of the exponent in the denominator is \((\tau+1)v\), so

\[
|h|
\leq\frac{e^{2v}-1}{e^{(\tau+1)v}-1}
=e^{-(\tau-1)v/2}
\frac{\sinh v}{\sinh((\tau+1)v/2)}
\leq\frac2{\tau+1}e^{-(\tau-1)v/2}.
\]

The last step uses \(\sinh(cv)\geq c\sinh v\) for \(c\geq1\). Thus \(p|h|\leq1/2\), and

\[
|(1-h)^p-1|
\leq p|h|e^{p|h|}.
\]

It follows that

\[
\|D_{p,\cdot}(z)\|_2^2
\leq
\frac{4e^3p^2}{(\tau+1)^2(2p+\tau-1)}
\leq\frac{16e^3}{3}\frac{p^2}{\tau^3}.
\tag{2}
\]

Here \(\tau\geq4\), so \(2p+\tau-1\geq3\tau/4\).

## Angular integral

Minkowski's inequality applied to the contour coefficient gives

\[
\|\mathcal R_{r,p}\|_2
\leq\eta^{-(r-1)}
\frac1{2\pi}\int_{-\pi}^{\pi}
\frac{\|D_{p,\cdot}(\eta e^{i\theta})\|_2}{w^2}
\,d\theta.
\tag{3}
\]

For clarity, all angular estimates used here are elementary. Put \(\delta=1-\eta\). Because \(q\geq2\),

\[
w^2=\delta^2+4\eta\sin^2(\theta/2)
\geq\delta^2+c_0\theta^2,
\qquad c_0=\frac{4e^{-1/2}}{\pi^2}.
\]

Consequently, with universal constants and any \(L>0\),

\[
\int_{w\leq L}w\,d\theta\leq C_1L^2,
\]

\[
\int_{w>L}w^{-3/2}\,d\theta\leq C_2L^{-1/2},
\qquad
\int_{w>L}w^{-2}\,d\theta\leq C_3L^{-1},
\]

\[
\int_{w>\sqrt d}w^{-1}\,d\theta
\leq C_4\log(e/d).
\]

For the middle two inequalities, split \(|\theta|\leq L\) and \(|\theta|>L\); on the first piece use \(w>L\), and on the second use \(w\geq\sqrt{c_0}|\theta|\). These bounds also hold when one of the indicated regions is empty.

Now set \(L=\sqrt{d/(4p)}\). On \(\tau\geq4p\), equivalently \(w\leq L\), (2) contributes at most

\[
C\frac{p}{d^{3/2}}\int_{w\leq L}w\,d\theta
\leq\frac{C}{\sqrt d}.
\]

On \(\tau<4p\), use (1). Its first term contributes

\[
\frac{C}{p^{1/4}d^{1/4}}
\int_{w>L}w^{-3/2}\,d\theta
\leq\frac{C}{\sqrt d}.
\]

The terms proportional to \(p^{-1/2}\), including the \(\tau\geq1\) part of the middle term in (1), contribute at most

\[
\frac{C}{\sqrt p}\int_{w>L}w^{-2}\,d\theta
\leq\frac{C}{\sqrt d}.
\]

The remaining \(\tau<1\) term contributes

\[
\frac{C}{\sqrt{pd}}\int_{w>\sqrt d}w^{-1}\,d\theta
\leq\frac{C\log(e/d)}{\sqrt{pd}}.
\]

Substitution in (3), followed by \(d\geq1/q\), proves the uniform remainder estimate

\[
\boxed{
\|\mathcal A_{r,p}(v)-q e^{-pv}\|_{L^2(0,\infty;dv)}
\leq C\sqrt q\left(1+\frac{\log(e q)}{\sqrt p}\right).
}
\]

For an explicit constant ledger, \(\sqrt{c_0}>0.49\) permits \(C_1=5\), \(C_2=14\), \(C_3=11\), and \(C_4=7\) in the four angular bounds. Before the final contour factor \(e/(2\pi)\), the coefficient of \(d^{-1/2}\) is at most

\[
\frac{5e^{3/2}}{\sqrt3}
+14\sqrt2\,e\pi^{1/4}
+44e+11\sqrt2\,e<250,
\]

while the coefficient of \(\log(e/d)/\sqrt{pd}\) is at most \(14e<39\). Since \(e/(2\pi)<1/2\), even \(C=150\) covers both terms; the stated \(C=1000\) is therefore conservative. This numerical choice is an analytic bound, not the output of a fit or scan.

## Density sum

The intensity is real and even. Plancherel in the stated Fourier convention therefore gives

\[
\|\rho_{r,p}\|_2^2
=\frac1{\pi^2}\int_0^\infty|\mathcal A_{r,p}(v)|^2\,dv.
\]

Since \(\|q e^{-pv}\|_2=q/\sqrt{2p}\), the individual bound in the result follows. Put \(L_q=\log(e q)\). Expanding its square and summing over \(p\) gives the leading term

\[
\frac{q^2}{2\pi^2}\sum_{p=1}^{q-1}\frac1p.
\]

The remaining terms are bounded by a universal constant times

\[
q^{3/2}\sum_{p<q}\left(p^{-1/2}+L_qp^{-1}\right)
+q\sum_{p<q}\left(1+2L_qp^{-1/2}+L_q^2p^{-1}\right).
\]

Using \(\sum_{p<q}p^{-1/2}\leq2\sqrt q\) and \(\sum_{p<q}p^{-1}\leq1+\log q\), this is

\[
O\left(q^2+q^{3/2}\log^2(e q)+q\log^3(e q)\right)=O(q^2).
\]

The last equality has an absolute constant: the logarithmic factors divided by their respective positive powers of \(q\) are bounded on \(q\geq2\). This proves the summed density estimate.

## Stress implication and scope

Use the stress kernels

\[
a(t)=\frac{\pi^2+t^2}{4\cosh^2(t/2)},\qquad
b(t)=\frac{t^2}{4\sinh^2(t/2)},
\]

with \(\|a\|_1=4\pi^2/3\), \(\|b\|_1=2\pi^2/3\), and nonnegative Fourier transforms. The same-level variance estimate bounds the ordered-pair root contribution by

\[
\frac{2\pi^2}{3}\sum_{p=1}^{q-1}\|\rho_{q-p,p}\|_2^2.
\]

For adjacent levels, Young's inequality and Cauchy–Schwarz bound the product-of-means term by \((4\pi^2/3)\|\rho_r\|_2\|\rho_{r+1}\|_2\). Summing and using \(2xy\leq x^2+y^2\) bounds these terms by

\[
\frac{4\pi^2}{3}\sum_{p=1}^{q-1}\|\rho_{q-p,p}\|_2^2.
\]

The adjacent covariance error is \(O(q^2)\) by the Fourier variance bound. The top fundamental contribution obeys

\[
q\int a(t)\rho_{q-1,1}(t)dt
\leq q\|a\|_2\|\rho_{q-1,1}\|_2
=O(q^2),
\]

because the individual density estimate is \(O(q)\) at \(p=1\). The explicit rank term is also \(O(q^2)\). Thus

\[
H_q\leq2\pi^2\sum_{p=1}^{q-1}\|\rho_{q-p,p}\|_2^2+O(q^2)
\leq q^2\log q+O(q^2).
\]

The exact full sphere free energy satisfies \(F_q=\tfrac12q^2\log q+O(q^2)\). Since \(\pi^4/6>k_s\), the positive leading difference proves \(F_q-k_s C_T>0\) for all sufficiently large \(q\). No unspecified cancellation is used in this implication. What remains for a statement at every finite rank is an effective cutoff together with control below that cutoff, or a sharper nonasymptotic inequality.

## Explicit finite envelope

The asymptotic statement above follows from a finite inequality, so its error term does not stand for an assumed expansion of the CFT. Set \(C=1000\), \(L_q=\log(e q)\), and

\[
U_{q,p}=\frac1{\pi^2}
\left[\frac{q}{\sqrt{2p}}
+C\sqrt q\left(1+\frac{L_q}{\sqrt p}\right)\right]^2,
\qquad 1\leq p<q.
\]

The proved density estimate is \(\|\rho_{q-p,p}\|_2^2\leq U_{q,p}\). Since \(a(t)\leq a(0)=\pi^2/4\), the top fundamental term is at most \(q(q-1)\pi^2/4\). The adjacent covariance bound contributes at most \(a(0)\sqrt{r(r+1)}\) per edge. Thus the fully explicit envelope is

\[
\boxed{H_q\leq B_q:=
q(q-1)\left(\frac12+\frac{\pi^2}{4}\right)
+\frac{\pi^2}{4}\sum_{r=1}^{q-2}\sqrt{r(r+1)}
+2\pi^2\sum_{p=1}^{q-1}U_{q,p}.}
\]

Using the exact sphere value gives, at every finite \(q\geq2\),

\[
F_q-k_sC_{T,q}\geq
\frac{q(q-1)}2\log(2\pi)
+\sum_{j=1}^{q-1}\log(j!)
-\frac{3k_s}{\pi^4}B_q.
\]

The preceding sum estimates show directly that \(B_q=q^2\log q+O(q^2)\). Combining them with the exact sphere formula proves the cross-multiplied lower limit stated at the beginning. The ratio form, valid here because the interacting tail has \(C_T>0\), is \(\liminf F_q/C_{T,q}\geq\pi^4/6\). The explicit envelope is intentionally conservative and is not used for a large finite-rank scan.
