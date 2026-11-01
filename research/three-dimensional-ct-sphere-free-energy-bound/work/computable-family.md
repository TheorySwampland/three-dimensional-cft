# Computable interacting family

## Status

Two analytic subfamily results exclude concrete counterexample routes. Neither establishes the universal proposition. The derivations below and in the linked Wess–Zumino record have not undergone separate independent review, in accordance with the exploration-first instruction.

* **Ungauged Wess–Zumino models:** [complete proof](wess-zumino.md) of the stronger inequality \(F\geq(4\pi^2\log2/3)C_T\) for physical elementary R charges in \([1/2,1]\). This includes ordinary polynomial \(\mathcal N=2\) Wess–Zumino fixed points with decoupled fields correctly retained.
* **A rank-zero Chern–Simons matter family:** the argument below proves the target bound throughout the unitary \(\mathcal N=5\) family denoted \(SU(2)_k^{\frac12\oplus\frac12}\), \(|k|\geq2\), using its exact localization integral. This also covers two low-level quotient theories through the cited dualities.
* **Sextic scalar UV fixed point:** recent evidence prevents dismissing the Pisarski fixed point on the basis of the infinite-rank Bardeen–Moshe–Bander instability. Its stress-tensor correction remains a concrete further calculation.

No literature-novelty claim is made for the analytic subfamily inequalities.

## Rank-zero source and normalization

The input is the family and localization formula in Gang–Kim–Lee–Shim–Yamazaki, [arXiv:2103.09283](https://arxiv.org/abs/2103.09283), Section 3.3, with equations (85)–(87) in the arXiv HTML rendering. The matter representation and the full \(SU(2)\) global form are those in that source. Negative levels are parity conjugates, so below \(k=|k|\geq2\).

At \(b=1\), zero real mass, and axial R mixing \(\nu\), the integral is, up to a constant phase,

\[
Z_k(\nu)=\frac{e^{i\pi/12}}{2\pi}
\int_{\mathbb R}dZ\,
\frac{\sinh^2Z}{\cosh Z+\cos(\pi\nu)}
e^{-ikZ^2/(2\pi)}.
\]

The oscillatory Gaussian is defined by the usual analytic continuation of the localization integral. In the manipulations below it becomes an absolutely convergent integral on \(Z=e^{-i\pi/4}t\), \(t\in\mathbb R\). No poles are crossed in this deformation near \(\nu=0\).

The exact round-sphere value is

\[
F_k=-\log\left[\sqrt{\frac2k}\sin\frac{\pi}{4k}\right].
\]

For \(\mathcal N\geq4\), write the two R-symmetry Cartans as \(R,R'\), with \(R_0=R+R'\) and axial generator \(A=R-R'\). The cross correlator of currents from the two simple R-symmetry factors vanishes. Consequently \(\tau_{AA}=\tau_{R_0R_0}\). The F-maximization Hessian relation [Closset et al., arXiv:1205.4142, equation (1.7)](https://arxiv.org/abs/1205.4142) and the target stress normalization give

\[
F_k''(0)=-\frac{\pi^2}{2}\tau_{AA},
\qquad
C_{T,k}=\frac{3}{2\pi^2}\tau_{R_0R_0}
=-\frac3{\pi^4}F_k''(0).
\]

This normalization gives \(C_T=3/(4\pi^2)\) for a free hypermultiplet. A mixing-dependent contact term is a phase and does not affect the real Hessian.

## Gaussian contour bound

Differentiating at \(\nu=0\), using the vanishing first derivative and \(\sinh^2Z/(1+\cosh Z)=\cosh Z-1\), gives

\[
C_{T,k}=\frac3{\pi^2}\operatorname{Re}\frac{J_k}{I_k},
\]

\[
I_k=\int dZ\,e^{-ikZ^2/(2\pi)}(\cosh Z-1),
\qquad
J_k=\int dZ\,e^{-ikZ^2/(2\pi)}\tanh^2(Z/2).
\]

Set \(w=e^{-i\pi/4}\) and \(a=k/(2\pi)\). The denominator evaluates to

\[
I_k=w\sqrt{\frac\pi a}\left(e^{-i\pi/(2k)}-1\right),
\qquad
|I_k|=2\sqrt{\frac\pi a}\sin\frac\pi{4k}.
\]

For real \(u\),

\[
|\tanh(u+iu)|^2
=\frac{\cosh(2u)-\cos(2u)}{\cosh(2u)+\cos(2u)}
\leq2u^2.
\]

To prove the last inequality, expand the numerator and denominator. The coefficient of \(u^{4n+2}\) in \(2u^2[\cosh(2u)+\cos(2u)]-[\cosh(2u)-\cos(2u)]\) is

\[
\frac{4\,2^{4n}}{(4n)!}
\left[1-\frac2{(4n+2)(4n+1)}\right]\geq0.
\]

The denominator is positive on the real axis. With \(u=t/(2\sqrt2)\), this proves \(|\tanh(wt/2)|^2\leq t^2/4\). Therefore

\[
|J_k|\leq\frac14\int_{\mathbb R}t^2e^{-at^2}dt
=\sqrt{\frac\pi a}\frac1{8a},
\]

and hence the explicit central-charge bound

\[
\boxed{C_{T,k}\leq\frac3{8\pi k\sin(\pi/(4k))}.}
\]

For \(k\geq3\), \(F_k\) increases with \(k\), while \(k\sin(\pi/(4k))\) increases, so the upper bound on \(C_T\) decreases. It suffices to compare them at \(k=3\). A coarse comparison already proves the sign without a numerical premise:

\[
\sqrt{2/3}\sin(\pi/12)=\frac{\sqrt3-1}{2\sqrt3}<\frac14,
\quad F_3>\log4>\frac43,
\]

\[
\sin(\pi/12)>\frac14,\quad \pi>3,
\quad C_{T,3}<\frac16,
\quad k_s<7.
\]

Here \(k_s<7\) follows, for example, from \(\pi^2<10\), \(\log2<7/10\), and \(\zeta(3)>6/5\). Thus \(F_k-k_sC_{T,k}>4/3-7/6=1/6\) throughout \(k\geq3\). The actual margin is considerably larger.

## Exact low-level value

The preceding absolute-value estimate is too coarse at \(k=2\). Section 3.6 of [arXiv:2103.09283](https://arxiv.org/abs/2103.09283) identifies this theory with \(U(1)_1+H\). Its round-sphere integral is \(Z(\nu)=e^{i\delta}h(\nu)/2\), where

\[
h(\nu)=\int_{\mathbb R}\frac{e^{-i\pi x^2-2\pi\nu x}}{\cosh\pi x}\,dx.
\]

The Fresnel-contour continuation satisfies

\[
h(\nu)-e^{-2\pi i\nu}h(\nu-1)=2e^{i\pi/4-i\pi\nu},
\]

\[
h(\nu)+h(\nu-1)
=2e^{-i\pi/4-i\pi(\nu-1/2)^2}.
\]

The first identity follows by shifting the contour upward by \(i\) and taking the pole at \(x=i/2\); the second follows by canceling the hyperbolic cosine and evaluating a Gaussian. They can be established with Fresnel regulation and analytically continued to a neighborhood of \(\nu=0\). Solving gives

\[
h(\nu)=\frac{e^{i\pi/4}-i e^{-i\pi\nu^2}}{\cos\pi\nu}.
\]

It follows that

\[
F_2=-\log\sin\frac\pi8,
\qquad
C_{T,2}=\frac3{\pi^2}-\frac{3(1+\sqrt2)}{\pi^3}.
\]

These are exact finite-level quantities. Even coarse bounds prove the target: \(F_2>\log2>2/3\), and \(\pi<22/7\), \(\pi>3\), \(\sqrt2>7/5\) imply

\[
C_{T,2}=\frac{3(\pi-1-\sqrt2)}{\pi^3}
<\frac{26}{315},
\qquad
k_sC_{T,2}<\frac{26}{45}<\frac23<F_2.
\]

Together with the previous section, this proves the target throughout the specified \(SU(2)\) family.

## Global-form application and numerical value

The same source gives the dualities

\[
\frac{T[SU(2)]}{\text{``PSU(2)''}^{\rm diag}_3}
\simeq\mathcal T_{\min}^{\otimes2},
\qquad
\frac{T[SU(2)]}{\text{``PSU(2)''}^{\rm diag}_4}
\simeq SU(2)_3^{\frac12\oplus\frac12}.
\]

The quotation-mark convention includes the anomaly-canceling topological operation specified in that paper. It must not be replaced by subtracting a topological free energy arbitrarily. The \(k=4\) quotient is covered by the proof above; the \(k=3\) quotient has twice the positive margin of the minimal theory.

For the minimal theory,

\[
F_{\min}=-\log\sqrt{\frac{5-\sqrt5}{10}},
\qquad
C_{T,\min}=\frac3{8\pi^2}\frac8{25}
\left(8-\frac{5\sqrt{5+2\sqrt5}}\pi\right).
\]

The denominator \(25\) agrees with the original [Gang–Yamazaki, arXiv:1806.07714, equation (5)](https://arxiv.org/abs/1806.07714); the later rank-zero paper prints \(26\) but quotes the decimal value belonging to \(25\). This localized discrepancy is recorded because it affects a numerical input.

The [companion calculation](rank-zero.py), run with `uv run`, gives:

| Theory | \(F\) | \(C_T\) | \(F-k_sC_T\) |
| --- | ---: | ---: | ---: |
| \(\mathcal T_{\min}\) | 0.6429653906 | 0.03771232635 | 0.3896389674 |
| \(SU(2)_2^{\frac12\oplus\frac12}\) | 0.9605471789 | 0.07037727542 | 0.4877992691 |
| \(SU(2)_3^{\frac12\oplus\frac12}\) | 1.5543586831 | 0.1021886309 | 0.8679231627 |
| \(SU(2)_4^{\frac12\oplus\frac12}\) | 1.9808662281 | 0.1189173060 | 1.1820585515 |
| \(SU(2)_{10}^{\frac12\oplus\frac12}\) | 3.3498968197 | 0.1450486314 | 2.3755562120 |

The numerical integrals provide values, while the sign for the infinite \(SU(2)\) family follows from the analytic proof. These results do not control all class R SCFTs or all higher-form gaugings.

## Sextic continuation

[Kvedaraitė–Steudtner–Uetrecht, arXiv:2502.07880v2](https://arxiv.org/abs/2502.07880v2) reexamines the three-dimensional sextic \(O(N)\) theory at next-to-leading order in \(1/N\). Their effective-potential calculation removes the Bardeen–Moshe–Bander phenomenon and supports persistence of the Pisarski UV fixed point. Accordingly, the older comparison of its sextic coupling with the infinite-rank BMB stability threshold does not by itself exclude a finite-rank CFT.

If a unitary Pisarski UV fixed point has an RG trajectory to \(N\) free scalars, the F-theorem gives \(F_{\rm UV}\geq NF_s\). A violation of the target would then require \(C_{T,\rm UV}>NC_{T,s}\), with the increase large enough to exceed the free-energy increase. Determining the sign and magnitude of this stress-tensor correction is a concrete next step. No claim about that sign or full nonperturbative admissibility has been established here.

The team identified [arXiv:2009.13137](https://arxiv.org/abs/2009.13137) and [arXiv:2501.18711](https://arxiv.org/abs/2501.18711) as next source leads for sextic large-rank CFT data and multicritical stress-tensor corrections. An epsilon-expansion result on the tricritical infrared branch must not be applied to the three-dimensional Pisarski ultraviolet branch without an argument matching the branches and expansion regimes.

Other global forms of rank-zero theories, especially those not reduced by known dualities to the families above, remain viable test targets. Their sphere values alone do not suffice: a matched axial or squashing Hessian is still required.
