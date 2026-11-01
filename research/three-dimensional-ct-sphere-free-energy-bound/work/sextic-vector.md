# Sextic vector fixed point

## Result and qualification

For the ordinary conformal large-\(N\) expansion of the proposed Pisarski ultraviolet fixed point at fixed \(d=3\), the leading stress correction is **negative**:

\[
\boxed{\frac{C_{T,\mathrm{UV}}}{NC_{T,s}}
=1-\frac{1024}{5\pi^4N^2}+O(N^{-3}),\qquad
C_{T,\mathrm{UV}}=NC_{T,s}-\frac{96}{5\pi^6N}+O(N^{-2}).}
\]

The round-sphere correction at absolute order \(1/N\) vanishes in conformal renormalization. Consequently the same formal expansion gives

\[
F_{\mathrm{UV}}=NF_s+O(N^{-2}),
\qquad
\boxed{F_{\mathrm{UV}}-k_s C_{T,\mathrm{UV}}
=\frac{96k_s}{5\pi^6N}+O(N^{-2})
=\frac{0.13415262045\ldots}{N}+O(N^{-2}).}
\]

This excludes an asymptotic violation on that branch, conditional on the physical conformal vacuum and the stated large-\(N\) expansion. It does not establish nonperturbative existence of the fixed point, an error bound at any specified finite \(N\), or the universal CFT proposition. The derivation has not undergone separate independent review.

The ultraviolet branch is not identified with the tricritical infrared branch in \(3-\varepsilon\) dimensions. The calculation below transfers a leading perturbative **diagram coefficient**, then proves that higher powers of the sextic coupling cannot change the leading large-\(N\) stress term.

## Coupling and source input

Use

\[
S=\int d^3x\left[\frac12(\partial\phi_i)^2+
\frac{g_6}{6N^2}(\phi_i\phi_i)^3\right],
\qquad C_{T,s}=\frac3{32\pi^2}.
\]

[Goykhman–Rosenhaus–Smolkin, arXiv:2009.13137v2](https://arxiv.org/abs/2009.13137v2), equations (17), (18)–(22), supplies

\[
\beta(g_6)=\frac{3g_6^2}{2\pi^2N}
\left(1-\frac{g_6}{192}\right)+O(N^{-2}),
\qquad g_{6,*}=192+O(N^{-1}),
\]

\[
\gamma_\phi(g_6)=\frac{g_6^2}{384\pi^4N^2}+O(N^{-3}),
\qquad
\gamma_{\phi,*}=\frac{96}{\pi^4N^2}+O(N^{-3}).
\]

Here the physical scaling dimension is \(\Delta_\phi=1/2+\gamma_\phi\), as follows from the source's position-space two-point function. The general-coupling coefficient follows directly from its displayed quadratic effective-action diagram before setting \(g_6=192\).

In [Henriksson, arXiv:2008.12600v2](https://arxiv.org/abs/2008.12600v2), equation (6.46), the leading multicritical stress correction is

\[
\frac{C_T}{C_{T,\mathrm{free}}}
=1-\frac{2(\theta-1)(3\theta-1)}{\theta(2\theta-1)}
\gamma_\phi^{(2)}\varepsilon^2+O(\varepsilon^3).
\]

Section 6.3.1 explicitly extends this unchanged stress relation to \(O(N)\), with \(C_{T,\mathrm{free}}=NC_{T,s}(d)\). For sextic interactions, \(\theta=3\), its proportionality constant is \(-32/15\). The same coefficient is reproduced in [arXiv:2501.18711v3](https://arxiv.org/abs/2501.18711v3), Appendix D, for the single-scalar case.

## Extracting the coefficient without transferring a fixed point

At order sextic coupling squared, both the stress two-point function and the anomalous-dimension matrix contain two interaction tensors. With a fully symmetric sextic tensor \(\lambda_{a_1\cdots a_6}\), their flavor invariants are, respectively,

\[
\lambda_{a_1\cdots a_6}\lambda_{a_1\cdots a_6},
\qquad
\lambda_{i a_2\cdots a_6}\lambda_{j a_2\cdots a_6}.
\]

Tracing the second gives the first. Thus the ratio of the stress correction per free degree of freedom to \(\gamma_\phi\) is independent of the flavor multiplicity. The explicit \(O(N)\) extension in the source agrees with this diagrammatic observation.

The first-order stress correction vanishes: with only one sextic vertex and two bilinear stress insertions, a tadpole is unavoidable. There is therefore no linear-coupling term whose dimension expansion could masquerade as a quadratic-coupling contribution. After dividing out \(C_{T,\mathrm{free}}(d)\), the \(\varepsilon^2\) coefficient identifies the order-\(g_6^2\) coefficient at the upper critical dimension.

For an explicit normalization check, the source's terminating hypergeometric formula (6.48), at \(\theta=3\), reduces to

\[
\gamma_\phi^{(2)}
=\frac{(N+2)(N+4)}{24(3N+22)^2}.
\]

The two-loop beta coefficient in this coupling convention is \(b_1=(3N+22)/(2\pi^2N^2)\), as given in [Shrock, arXiv:2302.05422, equation (2.2)](https://arxiv.org/abs/2302.05422). Including the engineering term \(-2\varepsilon g_6\), the leading small-coupling infrared root in \(d=3-\varepsilon\) is

\[
g_{6,\mathrm{IR}}=
\frac{4\pi^2N^2}{3N+22}\varepsilon+O(\varepsilon^2).
\]

Eliminating \(\varepsilon\) **only to extract the quadratic diagram coefficient** gives

\[
\gamma_\phi\big|_{g_6^2}
=\frac{(N+2)(N+4)}{384\pi^4N^4}g_6^2,
\]

\[
\left.\left(\frac{C_T}{NC_{T,s}}-1\right)\right|_{g_6^2}
=-\frac{(N+2)(N+4)}{180\pi^4N^4}g_6^2.
\]

The large-\(N\) limit of the first expression matches the direct fixed-\(d=3\) effective-action calculation above. No limiting identification of the two roots of the beta function has been used.

## Completeness at leading large rank

Because \(g_{6,*}=192+O(1/N)\) is not small in this convention, the preceding coefficient alone is insufficient. A separate index-loop argument is needed. The full argument is recorded in [sextic-counting.md](sextic-counting.md); its essential steps are:

* Extract the nonlocal transverse-traceless stress correlator. Potential terms proportional to \(\delta_{\mu\nu}\) and scalar improvements vanish in this projection, leaving two flavor-diagonal bilinear stress vertices.
* With \(V\) sextic vertices, there are \(3V+2\) flavor-pair slots. Removing one-slot tadpoles gives at most \(L=\lfloor(3V+2)/2\rfloor\) index loops, hence an absolute scaling \(g_6^V N^{L-2V}\).
* At \(V=2\), the potential absolute \(N^0\) term consists entirely of two-slot loops. It vanishes because a stress–scalar two-point subgraph is zero, or because the stress loop is disconnected. The next term is the nonzero \(g_6^2/N\) contribution.
* At \(V=3\), the only possible \(g_6^3/N\) topology leaves a scaleless zero-momentum mass subgraph; critical mass tuning removes it. At \(V=4\), the only possible \(g_6^4/N\) topologies again contain zero stress–scalar subgraphs or disconnected stresses. For \(V\geq5\), the index bound already gives \(O(N^{-2})\).

Consequently the entire absolute \(N^{-1}\) stress correction is quadratic in \(g_6\). Counterterms and the \(O(1/N)\) shift of \(g_{6,*}\) first affect the absolute \(N^{-2}\) term. Substitution of \(g_{6,*}=192\) now yields the boxed stress result.

## Round-sphere leading term

Write the normalized free bilinear as \(\rho=\phi_i\phi_i/\sqrt N\), with its conformal one-point subtraction understood. At leading large \(N\), it is Gaussian with

\[
\langle\rho(x)\rho(y)\rangle_{S^3}
=\frac{C_\rho}{s(x,y)^2},
\qquad C_\rho=\frac1{8\pi^2},
\]

where \(s\) is the chordal distance. The interaction is \(g_6\rho^3/(6\sqrt N)\). Wick contraction of the two interaction insertions gives the only candidate absolute \(1/N\) contribution,

\[
\delta F\big|_{N^{-1}}
=-\frac{g_6^2C_\rho^3}{12N}\,I_2(3),
\qquad
I_2(\Delta)=\int_{S^3}\!d^3x\sqrt g\int_{S^3}\!d^3y\sqrt g\,s(x,y)^{-2\Delta}.
\]

The integral is initially convergent for \(\operatorname{Re}\Delta<3/2\). Fixing one point and using the polar angle \(\vartheta\),

\[
I_2(\Delta)
=\operatorname{Vol}(S^3)\operatorname{Vol}(S^2)
\int_0^\pi d\vartheta\,
\sin^2\vartheta\,[2\sin(\vartheta/2)]^{-2\Delta}
=2^{4-2\Delta}\pi^{7/2}
\frac{\Gamma(3/2-\Delta)}{\Gamma(3-\Delta)}.
\]

Its conformally renormalized finite part at \(\Delta=3\) is zero because the numerator is finite and \(1/\Gamma(0)=0\). Equivalently,

\[
I_2(3-\delta)=\frac{\pi^4}{3}\delta+O(\delta^2).
\]

In dimensional regularization with \(d=3-\varepsilon\) and free sextic dimension \(\Delta=3(d-2)\), the same integral vanishes linearly in \(\varepsilon\). Coupling-counterterm poles can multiply this zero only at the next large-\(N\) order. The polynomial local vacuum and Einstein divergences are removed in the conformal prescription; no finite real local sphere constant is available under the problem's contract.

The order-\(g_6\) sphere contribution is a conformal one-point function and vanishes. With no external stresses, a \(V\)-vertex vacuum graph has at most \(\lfloor3V/2\rfloor\) non-tadpole index loops. Thus \(V=3,4\) start at absolute \(N^{-2}\), and larger \(V\) are more suppressed. This establishes \(F=NF_s+O(N^{-2})\) in this renormalized conformal expansion. It assumes no competing sphere saddle replaces the conformal vacuum.

As an alternative that avoids computing the sphere term, an admissible UV-to-free RG trajectory would imply \(F_{\rm UV}\geq NF_s\) by the F-theorem. Combined with the negative stress correction, it gives the same asymptotic sign conclusion, without the explicit leading equality for \(F\).

## Source discrepancy and remaining question

[Kvedaraitė–Steudtner–Uetrecht, arXiv:2502.07880v2](https://arxiv.org/abs/2502.07880v2) provides recent effective-potential evidence supporting a stable Pisarski branch beyond the strict-infinite-rank BMB analysis. However, equation (7) prints \(\gamma_{\phi,*}=-96/(\pi^4N^2)\), while footnote 3 defines \(\phi_{\rm bare}=\sqrt{Z_\phi}\phi\) and \(\gamma_\phi=\tfrac12 d\log Z_\phi/d\log\mu\). This does not match the positive physical anomalous dimension explicitly extracted from the two-point function in arXiv:2009.13137v2. The calculation here uses the latter derivation. The discrepancy is recorded without inferring that the fixed point is nonunitary or that a nonperturbative existence theorem has been obtained.

The coefficients can be reproduced with [sextic-vector.py](sextic-vector.py). It prints asymptotic coefficients, not certified finite-\(N\) error bars. The immediate counterexample motivation for this large-rank branch is weakened: its first departure from scalar saturation has a positive slack. A finite-rank violation would require sufficiently large higher-order effects, and would still need an admissible fixed point and a controlled sphere/stress calculation.
