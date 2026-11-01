# Sextic large-N counting for the stress coefficient

## Scope

This note gives a diagrammatic completeness argument for the leading correction to \(C_T\) in the massless three-dimensional \(O(N)\) theory

\[
S=\int d^3x\left[\frac12(\partial\phi_i)^2+
\frac{g_6}{6N^2}(\phi_i\phi_i)^3\right],\qquad g_6=O(1).
\]

The argument concerns the ordinary perturbative large-\(N\) expansion about the conformal massless vacuum, with relevant couplings tuned and scaleless tadpoles removed by dimensional regularization. It does not establish the nonperturbative existence or stability of the proposed UV fixed point.

The coupling convention and auxiliary-field large-\(N\) organization are those of Goykhman–Rosenhaus–Smolkin, [arXiv:2009.13137v2](https://arxiv.org/abs/2009.13137v2), equations (1)–(7). The distinct finite-\(N\) stability question is discussed by Kvedaraitė–Steudtner–Uetrecht, [arXiv:2502.07880v2](https://arxiv.org/abs/2502.07880v2). The counting below is a direct derivation rather than an inference that stability has been settled.

## Stress projection

Extract \(C_T\) using the nonlocal transverse-traceless part of the momentum-space stress two-point function. Explicit potential terms proportional to \(\delta_{\mu\nu}(\phi^2)^3\), and improvements proportional to \((\partial_\mu\partial_\nu-\delta_{\mu\nu}\partial^2)\phi^2\), vanish in this projection. Each stress insertion can therefore be treated as a two-legged, flavor-diagonal bilinear vertex for the purpose of flavor counting.

A subgraph consisting of one stress insertion joined by two propagators to one scalar bilinear has zero transverse-traceless projection. Equivalently, the free conformal two-point function \(\langle T_{\mu\nu}(x)\phi^2(z)\rangle\) vanishes at separated points. Local contact terms cannot supply the nonlocal coefficient \(C_T\).

## Index-loop bound

Expand each \((\phi^2)^3\) vertex into its three Kronecker pairings. With \(V\) sextic vertices and two stress vertices, there are \(3V+2\) flavor-pair slots. Combining vertex pairings with propagator Kronecker deltas produces disjoint index loops. Every loop contributes one factor of \(N\).

A one-slot loop is a propagator tadpole and vanishes. Thus, for every surviving bare Wick graph,

\[
L\leq\left\lfloor\frac{3V+2}{2}\right\rfloor,
\qquad
\mathcal A_V\sim g_6^V N^{L-2V}.
\]

The two external stresses have not been normalized by \(\sqrt N\); this is the scaling of the absolute correction to \(C_T\), whose free value is \(NC_{T,s}\).

For \(V\geq5\), the bound already gives \(L-2V\leq-2\). Consequently only \(V\leq4\) can contribute to an absolute \(N^{-1}\) correction, or equivalently a relative \(N^{-2}\) correction.

## Low-vertex case

* \(V=1\): every contraction necessarily contains an interaction-vertex tadpole. There is no correction.
* \(V=2\): the maximum \(L=4\) would make all four index loops two-slot loops. Either each stress occurs in a zero \(\langle T\phi^2\rangle\) subgraph, or the stresses contract with each other in a component disconnected from the interactions. The latter cancels against vacuum normalization. The next value, \(L=3\), does admit nonzero connected graphs, giving \(g_6^2/N\).
* \(V=3\): an absolute \(N^{-1}\) term requires \(L=5\). The eleven slots must form four two-slot loops and one three-slot loop. Each stress must avoid a two-slot loop unless the two stresses form a disconnected component. Thus both stresses must lie in the single three-slot loop, whose third slot belongs to one sextic vertex \(A\). The remaining four loops connect the two unused slots of \(A\) and the three slots at each of the other vertices \(B,C\). With no tadpoles, the multiplicities are one \(AB\) loop, one \(AC\) loop and two \(BC\) loops. This entire subgraph is attached to the stress-containing loop only at \(A\). It is a zero-momentum local mass insertion: integration over \(B,C\) is scaleless. It vanishes in the tuned massless theory.
* \(V=4\): an absolute \(N^{-1}\) term requires \(L=7\), so all fourteen slots must form two-slot loops. Again, each stress is in a zero \(\langle T\phi^2\rangle\) subgraph, or the two stresses form a disconnected component. No nonlocal correction survives.

Therefore

\[
C_T=NC_{T,s}+\frac{A\,g_6^2}{N}+O(N^{-2})
\]

at fixed \(g_6=O(1)\), where \(A\) is determined entirely by the order-\(g_6^2\) diagrams. The error notation assumes the usual large-\(N\) expansion. It is not a rigorous uniform bound on a nonperturbative remainder.

The raw index bound does allow \(g_6^3/N\) and \(g_6^4/N\), so their absence should not be asserted solely by assigning one additional factor of \(1/N\) per interaction. The vanishing stress-scalar subgraphs and the mass-tadpole argument are essential.

## Flavor-factor transfer

The leading order can be compared to a single-scalar sextic calculation without a new loop integration. Write a general sextic interaction using a completely symmetric tensor \(\lambda_{a_1\cdots a_6}\).

At order \(\lambda^2\), erase the two bilinear stress vertices from a surviving Wick graph, joining the incident propagator segments. Any resulting self-contraction at an interaction vertex gives a tadpole or a local mass subgraph. The remaining graphs have six propagators connecting the two interaction vertices. Their common flavor dependence is therefore

\[
\|\lambda\|^2=\lambda_{a_1\cdots a_6}\lambda_{a_1\cdots a_6}.
\]

At this same order, the field anomalous-dimension matrix has flavor dependence

\[
(\gamma_\phi)_{ij}\ \propto\
\lambda_{i a_2\cdots a_6}\lambda_{j a_2\cdots a_6}.
\]

Its trace supplies exactly the same invariant \(\|\lambda\|^2\). Accordingly the ratio between \(\delta C_T/(NC_{T,s})\) and \(\operatorname{tr}\gamma_\phi/N\) is independent of the flavor tensor. In the \(O(N)\)-invariant theory, \((\gamma_\phi)_{ij}=\gamma_\phi\delta_{ij}\), so the single-scalar numerical proportionality coefficient transfers directly.

Section 6.3.1 of [arXiv:2008.12600](https://arxiv.org/abs/2008.12600) explicitly gives the same \(O(N)\) stress/anomalous-dimension relation. The flavor argument above is therefore a supporting explanation, rather than the sole bridge from one scalar to \(O(N)\). Taking the sourced coefficient as an input,

\[
\frac{\delta C_T}{NC_{T,s}}=-\frac{32}{15}\gamma_\phi
\quad\text{at order sextic coupling squared},
\]

one obtains

\[
\frac{C_T}{NC_{T,s}}-1=-\frac{32}{15}\gamma_\phi+O(N^{-3}).
\]

Using the fixed-point value \(\gamma_\phi=96/(\pi^4N^2)+O(N^{-3})\) then gives

\[
\frac{C_T}{NC_{T,s}}-1=-\frac{1024}{5\pi^4N^2}+O(N^{-3}),
\qquad
\delta C_T=-\frac{96}{5\pi^6N}+O(N^{-2}).
\]

This note supplies the counting and flavor-factor argument; the quoted coefficient and fixed-point anomalous dimension are source inputs documented in the [companion derivation](sextic-vector.md).

## Renormalization qualification

Wavefunction and composite stress renormalization belong to the same order-\(g_6^2\) calculation and preserve its flavor invariant. The coupling counterterm starts one order lower in \(1/N\) than \(g_6\) itself: substituting it into \(g_6^2/N\), or shifting \(g_6^*=192+O(1/N)\), first changes the absolute \(N^{-2}\) term. A one-vertex coupling-counterterm graph still vanishes as above. These effects do not generate a new leading \(g_6^3/N\) contribution.
