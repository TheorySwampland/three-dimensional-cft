# Vectorlike charge-interval bound

Status, 2026-11-01: final synthesis of the partial-flip batch. A pointwise determinant comparison completes the sphere estimate missing from the magnetic stress bound. This excludes the stated positive, effectively good magnetic branch as a counterexample source. It does not classify all flipped theories, and the derivation awaits independent review.

## Statement

Consider the standard compact \(U(N)_0\) localization integral with \(n\) vectorlike pairs of common chiral R charge \(s\). Set \(a=1-s\), and assume

\[
\frac14\leq a\leq\frac12,\qquad an\geq N.
\]

No Chern–Simons or FI phase is present. Use the full Weyl measure and retain every singlet or free sector. Then, at the specified charge,

\[
\boxed{
F_{\rm gauge}\geq c_{\rm V}C_{T,{\rm gauge}}+\log\frac\pi2,
\qquad
c_{\rm V}=
\frac{2\pi^4\log2}
{3(1+5\pi^2/4-13\pi/6)}
=6.89296043561\ldots>k_s.
}
\]

The inequality is an integral statement. Applying it to a CFT still requires the usual physical R-symmetry and infrared interpretation. Adding ordinary chiral singlets with charges in \([1/2,1]\) preserves \(F\geq c_{\rm V}C_T\), by the stronger Wess–Zumino inequality already proved in this unit.

## Determinant comparison

Write

\[
V_a(x)=-\ell(a+ix)-\ell(a-ix),\qquad
\Delta_a(x)=V_a(x)-2a\log(2\cosh\pi x).
\]

The derivative \(\ell'(z)=-\pi z\cot\pi z\) gives

\[
V'_a(x)=
2\pi\frac{a\sinh(2\pi x)-x\sin(2\pi a)}
{\cosh(2\pi x)-\cos(2\pi a)}.
\]

Consequently, for \(x>0\),

\[
\Delta'_a(x)=
2\pi\frac{a[1+\cos(2\pi a)]\tanh(\pi x)
-x\sin(2\pi a)}
{\cosh(2\pi x)-\cos(2\pi a)}
\leq0 .
\]

Indeed, the numerator equals
\(2\cos(\pi a)[a\cos(\pi a)\tanh(\pi x)-x\sin(\pi a)]\).
Use \(\tanh(\pi x)\leq\pi x\) and \(\tan(\pi a)\geq\pi a\).
At \(a=1/2\) the difference is identically zero.

The same elementary derivative, integrated from \(a=0\) where \(\ell(ix)+\ell(-ix)=0\), gives
\(V_a(x)=2\pi a|x|+O((1+|x|)e^{-2\pi|x|})\).
Thus \(\Delta_a(x)\to0\) as \(x\to\infty\). Monotonicity and evenness prove

\[
\boxed{
V_a(x)\geq2a\log(2\cosh\pi x),
\qquad
e^{-V_a(x)}\leq(2\cosh\pi x)^{-2a}.
}
\]

Compare the entire positive gauge integral with the hyperbolic-secant SQCD integral of real exponent \(M=2an\):

\[
Z_{\rm gauge}(s)\leq Z^{\rm sech}_{N,M},
\qquad M\geq2N.
\]

The sphere proof in [nonabelian-localization.md](nonabelian-localization.md) applies unchanged to every real \(M\geq2N\): its balanced Selberg integral is exact, and each extra exponent is bounded pointwise using \((2\cosh\pi x)^{-1}\leq1/2\). It does not require interpreting noninteger \(M\) as a physical flavor count. Therefore

\[
\boxed{F_{\rm gauge}\geq2anN\log2+\log(\pi/2).}
\]

## Stress estimate

The positive Fourier residual in [partial-flip-stress-bound.md](partial-flip-stress-bound.md) proves

\[
C_{T,{\rm gauge}}\leq
\frac3{\pi^4}\left[N^2+\pi^2nN\,t_0(a)\right],
\]

where \(t_0(a)\) is the one-chiral \(\tau_{RR}\) insertion at zero mass.
The convergent series in [wess-zumino.md](wess-zumino.md) has strictly negative nonlinear coefficients. Thus \(t_0(a)/a\) decreases on \(0<a\leq1/2\), and

\[
\frac{t_0(a)}a\leq4t_0(1/4)
=\frac54-\frac{13}{6\pi},
\qquad a\geq1/4.
\]

Using \(N^2\leq anN\) gives

\[
C_{T,{\rm gauge}}\leq
\frac{3anN}{\pi^4}
\left(1+\frac{5\pi^2}{4}-\frac{13\pi}{6}\right).
\]

Combining with the sphere estimate proves the stated coefficient.
Its separation from the target does not rely on a numerical scan. For example, the elementary bounds
\(\pi>3.14\), \(9.85<\pi^2<9.88\), \(0.693<\log2<0.7\), and \(\zeta(3)>1.2\) imply

\[
c_{\rm V}>
\frac{26894637}{3928000}>6.846,
\qquad
k_s<\frac{5116}{750}<6.822.
\]

## Partial-flip consequence and remaining edge

For the half-block family in [partial-flip-duality.md](partial-flip-duality.md), the magnetic quark charge is \(s\in[1/2,3/4]\), while the unpaired mesons have charge \(2-2s=2a\in[1/2,1]\).
On its strict interior magnetic branch \(s<1-N/n\), the condition \(an>N\) holds. The two electric monopole singlets are retained as free chirals when their coupling is irrelevant. Every added singlet then belongs to the covered Wess–Zumino interval.

Hence the whole such branch obeys \(F\geq c_{\rm V}C_T>k_sC_T\) for \(C_T>0\). No eigenvalue saddle evaluation is needed to determine its gap sign. In particular, the middle of the controlled Veneziano branch described in the current batch is excluded, not merely its two endpoints.

The distinction between convergence \(an>N-1\) and the stronger condition \(an\geq N\) must be retained. The thin finite-rank strip \(N-1<an<N\), a different accidental-symmetry prescription, chiral matter, Chern–Simons phases, and charges outside this interval are not covered by this proof. Nor does it prove that every trial-charge integral describes an admissible SCFT.
