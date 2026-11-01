# Stress bootstrap at the next order

Status, 2026-11-01: the bootstrap route does not yet determine the relative \(N^{-2}\) stress coefficient. The result below fixes its flavor and Ward normalization and exhibits a nonzero crossed-channel contribution omitted by a calculation retaining only leading-twist currents. No bound on the missing coefficient follows from this note.

## Ward normalization

Use the tensor decomposition of [Alday–Henriksson–van Loon, arXiv:1907.02445v2, equations (8)–(9)](https://arxiv.org/html/1907.02445v2):

\[
\mathcal G_{ijkl}=\delta_{ij}\delta_{kl}\mathcal G_S
+\left(\frac{\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk}}2-\frac{\delta_{ij}\delta_{kl}}N\right)\mathcal G_T
+\frac{\delta_{ik}\delta_{jl}-\delta_{il}\delta_{jk}}2\mathcal G_A.
\]

Thus the singlet tensor has no factor \(1/N\). The exact singlet crossing equation is

\[
\mathcal G_S(u,v)=\left(\frac uv\right)^{\Delta_\phi}
\left[\frac{\mathcal G_S}N+\frac{\mathcal G_T-\mathcal G_A}2
+\frac{\mathcal G_T+\mathcal G_A}{2N}-\frac{\mathcal G_T}{N^2}\right](v,u).
\]

Their stress coefficient includes the area factor: \(\widehat C_T=S_d^2C_T\), with \(S_3=4\pi\) and the input convention \(C_{T,s}=3/(32\pi^2)\). Consequently \(\widehat C_{T,s}=3/2\). The Ward identity in their Section 1.1 becomes

\[
a_{S,2}=\frac{d^2\Delta_\phi^2}{4(d-1)^2\widehat C_T}
=\frac{9\Delta_\phi^2}{256\pi^2C_T}\qquad(d=3).
\]

This is the coefficient for the total translation-generating stress tensor. For \(N\) free scalars it gives \(a_{S,2}=3/(32N)\).

The independently available fundamental dimension is

\[
\Delta_\phi=\frac12+\frac{4}{3\pi^2N}-\frac{256}{27\pi^4N^2}+O(N^{-3}),
\]

as recorded in [Henriksson, arXiv:2201.09520v4, equation (55)](https://arxiv.org/html/2201.09520v4). It also follows by specializing equations (95)–(96) of arXiv:1907.02445v2: at \(\mu=3/2\), these give \(a_\sigma^{(1)}=3\gamma_\phi^{(2)}+70(\gamma_\phi^{(1)})^2=54(\gamma_\phi^{(1)})^2\).

Define

\[
\frac{C_T}{NC_{T,s}}=1-\frac{40}{9\pi^2N}+\frac{c_2}{N^2}+O(N^{-3}),
\qquad
a_{S,2}=\frac{3}{32N}\left[1+\frac{88}{9\pi^2N}+\frac{b_2}{N^2}+O(N^{-3})\right].
\]

Direct expansion of the Ward identity gives

\[
\boxed{c_2=\frac{1024}{81\pi^4}-b_2},\qquad
\frac{1024}{81\pi^4}=0.1297822941826760399\ldots.
\]

The required coefficient inequality \(c_2\le4/(9\pi^2F_s)\) is therefore equivalent to

\[
\boxed{b_2\ge-0.5759647009155898687\ldots}.
\]

These are algebraic identities, not a determination of either coefficient. The decimals were evaluated with `uv run --with mpmath python` at 30 decimal digits.

## Missing higher-twist contribution

Write \(\epsilon=1/N\). In a non-singlet higher-twist family, let

\[
a_{R,n,\ell,\alpha}=\epsilon A_{R,n,\ell,\alpha}+O(\epsilon^2),\qquad
\tau_{R,n,\ell,\alpha}=2\Delta_\phi+2n+\epsilon\gamma^{(1)}_{R,n,\ell,\alpha}+O(\epsilon^2),\quad n\ge1.
\]

The index \(\alpha\) resolves degeneracy. The crossed block double discontinuity multiplies the block by

\[
2\sin^2\!\left[\pi\left(\frac\tau2-\Delta_\phi\right)\right]
=\frac{\pi^2}{2}\epsilon^2(\gamma^{(1)})^2+O(\epsilon^3).
\]

Combining this with the unsuppressed \((\mathcal G_T-\mathcal G_A)/2\) term in singlet crossing produces an order-\(\epsilon^3\) contribution. Its required input is the second moment

\[
\rho_{R,n,\ell}=\sum_\alpha A_{R,n,\ell,\alpha}(\gamma^{(1)}_{R,n,\ell,\alpha})^2.
\]

Knowing a weighted mean anomalous dimension does not determine this second moment. Squaring that mean would discard mixing information. The non-singlet leading-twist data calculated in arXiv:1907.02445v2 do not supply the complete set of these moments.

The lowest scalar provides an explicit check that this omitted sector is present. Let \(O_{T'}=\sigma\phi_T^2\), labeled `Op[T,0,2]` in Henriksson's data. Equation (301), specialized to \(k=1,m=2,\mu=3/2\), gives

\[
\Delta_{T'}=3+\frac{64}{3\pi^2N}+O(N^{-2}),\qquad
\gamma^{(1)}_{T',\mathrm{relative}}=\frac{56}{3\pi^2}.
\]

The author-maintained [ONdata.m at commit 57cc41dd59525b9f75e5f9587316c56043d777bb](https://github.com/johhen1/ON-model/blob/57cc41dd59525b9f75e5f9587316c56043d777bb/ONdata.m) supplies

\[
\texttt{OpeN[Op[T,0,2]]}
=\frac{\sqrt{(N+2)(N-1)/2}}N
\left[\frac{2(\mu-1)}{\mu}\frac{\gamma_\phi^{(1)}}N+O(N^{-2})\right].
\]

Here `OpeN` denotes a squared OPE coefficient. Dividing by the prefactor \(\sqrt{\dim T}/N\), as required to pass from the report's projectors to the projectors displayed above, gives

\[
a_{T'}=\frac8{9\pi^2N}+O(N^{-2}).
\]

The projector conversion is specified in equations (330), (336) and (338) of arXiv:2201.09520v4. Therefore the contribution of this scalar alone to the singlet crossed double discontinuity is

\[
\boxed{
\left.\operatorname{dDisc}\mathcal G_S\right|_{T'}
=\frac{6272}{81\pi^4N^3}
\left(\frac uv\right)^{1/2}G_{3,0}^{(3)}(v,u)+O(N^{-4}).}
\]

This formula is an actual nonzero input to the next-order inversion problem. It is not its full answer. In particular, other higher-twist operators and their mixing moments remain necessary.

## Inversion limitation

The complete finite-\(N\) unitary four-point correlator admits Lorentzian inversion for spin \(J>1\), so spin two does not itself create a low-spin arc ambiguity; see [Caron-Huot, arXiv:1703.00278v2, Section 3.4](https://arxiv.org/html/1703.00278v2). Perturbative inversion still requires a complete order-\(N^{-3}\) double discontinuity and control over the interchange of the large-\(N\) expansion, infinite operator sum and Regge limit. The data assembled here are insufficient for that complete operation.

The missing second moments enter with positive spectral weights in the singlet crossed double discontinuity after accounting for the antisymmetric sign convention. This alone does not establish a one-sided bound on \(b_2\): extracting the stress OPE coefficient involves the constant and logarithmic lightcone terms and derivatives with respect to conformal spin, not just integration against a positive kernel. No positivity bound is asserted.

The bootstrap route presently gives a precise normalization, a concrete omitted cut and a mixing obstruction. It does not yet provide a closed numerical master expression or a controlled sign of the order-\(N^{-1}\) free-energy gap correction.
