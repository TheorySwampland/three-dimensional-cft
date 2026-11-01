# Less supersymmetric gauge search

## Result

This batch tested finite-rank \(\mathcal N=2\) gauge theories outside the earlier positive-measure Abelian and extended-supersymmetry families. No violating candidate was found.

The most promising non-Abelian test was \(SU(2)_2\) with one adjoint chiral, followed by center gauging. Its elementary R charge is below \(1/2\), and gauging removes \(\log2\) from the sphere free energy. The full calculation nevertheless gives a positive gap. More decisively, the quotient is the standard orthogonal-duality image of the Wess–Zumino model \(W=Mq^2\), so the earlier analytic Wess–Zumino bound applies.

Higher-level one-adjoint examples and low-level multiple-adjoint examples have positive numerical gaps as well. These are finite numerical checks within the localization/SCFT framework, not an all-level theorem or rigorous error enclosures. The companion [chiral-Abelian search](chiral-abelian.md) independently studies primitive \(U(1)\) theories with same-sign charges, including proper topological R mixing and a monopole-superpotential example.

The reusable technical result is an [elementary squashing insertion](n2-squashing.md), which eliminates the nested integral previously needed to evaluate \(C_T\). Its [implementation](n2-squashing.py) supports complex Coulomb contours. These new derivations and numerical results await separate review.

## Non-Abelian candidate

Consider \(\mathcal N=2\), \(SU(2)_k\) Chern–Simons theory with \(n\) adjoint chiral multiplets and initially no superpotential. The \(U(n)\) flavor symmetry gives a common trial R charge \(r\). For one adjoint, the sole polynomial Casimir is \(U=\operatorname{Tr}\Phi^2\), so the elementary charge may lie below the gauge-invariant chiral bound \(1/2\); its Casimir instead requires \(r\geq1/4\).

This makes the family a useful test of two gaps in the earlier arguments: the one-chiral inequality was established only for gauge-invariant fields with \(r\geq1/2\), and the Chern–Simons localization measure is complex. The matter is center-neutral, so the faithful center one-form symmetry also supplies a way to lower \(F\) without changing the separated-point stress coefficient.

The one-adjoint construction and its smallest-level duality were studied by [Jafferis–Yin, arXiv:1103.5700](https://arxiv.org/abs/1103.5700). The determinant and stress conventions are those of [Nishioka–Yonekura, arXiv:1303.1522](https://arxiv.org/abs/1303.1522). The full sphere measure is retained below; the local free-chiral duality alone would not fix a topological normalization.

## Matched sphere and stress calculation

Choose fundamental Cartan eigenvalues \((x,-x)\), so the positive root is \(2x\) and the adjoint weights are \(0,2x,-2x\). With the plus sign convention for the Chern–Simons phase,

\[
Z_{k,n}(r)=\frac12\int_{\mathbb R}dx\,
4\sinh^2(2\pi x)e^{2\pi i kx^2}
\exp\!\left[n\bigl(\ell(1-r)+\ell(1-r+2ix)+\ell(1-r-2ix)\bigr)\right].
\]

Changing the sign of \(k\) parity-conjugates the integral and leaves \(F\) and \(C_T\) unchanged. The factor \(1/2\) is the Weyl factor. The normalization gives \(|Z^{\mathcal N=2}_{SU(2)_k,\mathrm{pure}}|=\sqrt{2/k}\,|\sin(\pi/k)|\), consistent with the standard bosonic level shift and sphere normalization.

For computation, put \(t=2x\) and rotate \(t=e^{i\pi/4}s\), \(s\in\mathbb R\). The Chern–Simons factor becomes \(e^{-\pi ks^2/2}\). For the charges used here, determinant poles lie on the imaginary \(t\) axis, outside the swept wedges; no residues are crossed. The remaining determinant/vector growth is linear in \(|s|\), so the Gaussian makes the rotated integral absolutely convergent.

Let \(y=1-r\), \(z=y+i\sigma\), and use the chiral insertion

\[
t(r,\sigma)=\frac{2}{3\pi}(3yz-1)\cot(\pi z)
+\frac23z(1-z^2)\csc^2(\pi z).
\]

For a positive root with \(u=\pi\alpha(x)\),

\[
t_{\rm vec}(u)=-\frac4{\pi^2}
\left[u\coth u-u^2\operatorname{csch}^2u\right].
\]

The full insertion is

\[
\mathcal I_{n,r}(x)=n\,[t(r,0)+t(r,2x)+t(r,-2x)]
+t_{\rm vec}(2\pi x),
\]

\[
\tau_{RR}=\operatorname{Re}
\frac{\int dx\,W_{k,n,r}(x)\mathcal I_{n,r}(x)}
{\int dx\,W_{k,n,r}(x)},
\qquad C_T=\frac3{2\pi^2}\tau_{RR}.
\]

The physical Coulomb variable is held fixed under squashing. In this convention the measure and classical Chern–Simons phase have no squashing derivative. The physical R charge is determined at the round sphere and then held fixed in the Hessian. The real part is taken after dividing the complex numerator by the partition function.

For models without a superpotential, the stationary condition was evaluated directly as

\[
0=\operatorname{Re}\left\langle
n\pi\sum_{z\in\{1-r,1-r+2ix,1-r-2ix\}}z\cot(\pi z)
\right\rangle.
\]

This is \(\operatorname{Re}\partial_r\log Z=0\). The roots below lie at maxima of \(-\log|Z|\) in the local scans. No independent topological R mixing is present for the simple \(SU(2)\) group. The chiral-Abelian examples require that extra mixing and are treated separately.

## Global quotient

In the conventions of [the global-structure note](global-structure.md), the center quotient changes the sphere value by

\[
F_{\rm quot}=
\begin{cases}
F_{SU(2)}-\log2,&k\text{ even},\\
F_{SU(2)}-\tfrac12\log2,&k\text{ odd},
\end{cases}
\qquad C_{T,\rm quot}=C_{T,SU(2)}.
\]

At even levels this includes the spin gauging when the center line is fermionic. At odd levels, the specified construction first tensors an anomaly-canceling semion theory and then gauges the diagonal center; the net shift is only half a logarithm. An arbitrary \(\log2\) subtraction at odd levels would compare a different, unjustified normalization.

The quotient must still have a unique conformal vacuum to belong to the target class. The low-level dualities below supply that interpretation. No index-based vacuum classification of every higher-level or multiple-adjoint quotient was performed here; their positive localization gaps therefore serve as search diagnostics, without asserting a new admissibility theorem.

## Numerical search

The following values use the same optimized R charge and full localization integral for both observables. The displayed quotient shifts are the ones just specified.

| Adjoint count \(n\) | \(k\) | \(r_*\) | \(F_{SU(2)}\) | \(F_{\rm quot}\) | \(C_T\) | \(F_{\rm quot}-k_sC_T\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 0.25000000 | 0.69314718 | 0.34657359 | 0.03799544 | 0.09134537 |
| 1 | 2 | 0.29176476 | 1.28780491 | 0.59465773 | 0.05777299 | 0.20657704 |
| 1 | 3 | 0.32646332 | 1.67217374 | 1.32560015 | 0.07077861 | 0.85015632 |
| 1 | 4 | 0.35593015 | 1.97062438 | 1.27747720 | 0.07992802 | 0.74057370 |
| 2 | 1 | 0.30358665 | 2.77432872 | 2.42775513 | 0.18644625 | 1.17533272 |
| 2 | 2 | 0.33324326 | 3.02271937 | 2.32957218 | 0.18805079 | 1.06637159 |

The [companion program](less-supersymmetric-gauge.py) evaluates these integrals, optionally solves the R-charge extremization again, and imports the elementary insertion implementation. Its default reproduces the \(n=1,k=2\) row. The original evaluations used 25-digit arithmetic and a rotated integration cutoff of 12. These settings and agreement with the exact low-level anchors support the exploratory calculation; they do not constitute interval error bars or prove an all-level bound.

## Low-level explanation

At \(k=1\), the full integral has the free-chiral sphere value plus a semion contribution. Removing that contribution by the specified anomaly-canceling quotient gives

\[
F_{\rm quot}=\frac12\log2,
\qquad \tau_{RR}=\frac14,
\]

exactly the free chiral result. Both the partition function and the stress insertion therefore retain the required normalization.

At \(k=2\), use the orthogonal level convention \(SO(3)_1\), corresponding to the center quotient of \(SU(2)_2\). The duality in [Aharony–Razamat–Seiberg–Willett, arXiv:1307.0511v2](https://arxiv.org/abs/1307.0511v2), Section 5.3 in the PDF (4.3 in the HTML conversion), maps

\[
SO(N_c)_\kappa+N_f\text{ vectors}
\longleftrightarrow
SO(N_f+|\kappa|-N_c+2)_{-\kappa}
+M,q,\qquad W=\tfrac12Mqq.
\]

For \((N_c,N_f,\kappa)=(3,1,1)\), the magnetic group is \(SO(1)\), hence trivial, and the infrared theory is the two-chiral model \(W=Mq^2\). The electric charge \(r\) maps to

\[
r_M=2r,\qquad r_q=1-r.
\]

The full quotient partition function, up to a phase, is therefore

\[
|Z_{\rm quot}(r)|=
\left|e^{\ell(1-2r)+\ell(r)}\right|,
\qquad
\tau_{RR}=t(2r,0)+t(1-r,0).
\]

This explains the numerical result, including the otherwise misleading elementary electric charge below \(1/2\). Both magnetic charges are inside the interval covered by [the analytic Wess–Zumino proof](wess-zumino.md). The most favorable low-level quotient therefore cannot violate the bound within this duality framework.

## Superpotential check and exclusion

For one traceless \(2\times2\) adjoint matrix, odd traces vanish and \(\operatorname{Tr}\Phi^{2m}\) is proportional to \(U^m\). Only genuine relevant deformations, with accidental free fields accounted for, were interpreted as candidate fixed points.

* At \(k=1\), \(W=U^3\) gives the cubic one-chiral Wess–Zumino theory. The integral gives \(F_{\rm quot}=0.2907906972\), \(C_T=0.02761450054\), and gap \(0.1052947777\). The deformation \(W=U^2\) instead gives the trivial matter sector, with \(F_{\rm quot}=C_T=0\).
* At \(k=2\), \(W=U^3\) maps to \(Mq^2+M^3\); the forced charge is \(r=1/3\), giving \(F_{\rm quot}=0.5815813944\), \(C_T=0.05522900108\), and gap \(0.2105895555\). The quartic electric deformation \(W=U^2\) gives \(r=1/2\); the magnetic massive field can be eliminated, leaving an infrared-free chiral after its quartic superpotential becomes marginally irrelevant. The resulting values again equal one free chiral.
* For \(k=3\), the sextic electric deformation is relevant since \(6r_*<2\). The forced-charge localization value at \(r=1/3\) has gap \(0.8512675248\). This is a conditional SCFT diagnostic, not an independent construction of its infrared fixed point.

At \(k=4\), \(6r_*>2\), so a formal determinant evaluation at \(r=1/3\) was not counted as the infrared endpoint of that irrelevant deformation. Likewise, forcing \(W=U^4\) would put \(U\) at the chiral unitarity threshold, where accidental free-field effects must be resolved before interpreting a trial charge assignment as a CFT.

## Remaining direction

The one-form quotient mechanism remains valid, but these explicit minimally supersymmetric rank-one tests produce positive gaps. The low-level case with the smallest gap is explained by a known dual Wess–Zumino description. Additional unconstrained scans of the same weakly coupled or large-level limits would add little.

The new insertion makes a more targeted extension possible: a theory with several independent physical R-mixing parameters, competing saddle contributions, and an admissible nontrivial one-form quotient could be evaluated without nested squashing integration. Its accidental fields and full global completion would need to be determined before a negative trial value could count as a counterexample. The universal proposition is unchanged and remains unresolved.
