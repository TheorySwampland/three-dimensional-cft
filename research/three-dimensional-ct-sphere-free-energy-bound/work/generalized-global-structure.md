# Generalized gauging and the Euler shift

Status: 2026-11-01, third exploration batch. The universal proposition remains unresolved. This note establishes an exact restriction on a broad class of noninvertible condensations, identifies an intrinsic candidate that lies outside it, and derives conditional thermal obstructions to a proposed holographic Euler-term counterexample. The new arguments await independent review; no literature-novelty claim is made.

## Quantum representation symmetry

**Statement.** Let a full admissible CFT \(\mathcal T\) have an anomaly-free finite ordinary symmetry \(G\), gauged with the usual bundle-groupoid measure. Every connected commutative separable algebra \(A\) contained in the quantum \(\operatorname{Rep}(G)\) Wilson-line category of \(\mathcal T/G\) is of the form

\[
A\cong\operatorname{Fun}(G/H)
\]

for a subgroup \(H\leq G\). With its standard sewing normalization, condensing \(A\) gives the full theory \(\mathcal T/H\). Consequently,

\[
F\big((\mathcal T/G)/A\big)=F(\mathcal T)+\log|H|,
\qquad
C_T\big((\mathcal T/G)/A\big)=C_T(\mathcal T).
\]

Thus this whole class of genuinely noninvertible condensations cannot produce a violation from a theory already satisfying the target. The conclusion identifies the resulting full theory, rather than merely expressing its gap as an unknown gap minus \(\log\dim A\).

**Algebra argument.** A commutative separable finite-dimensional algebra over \(\mathbb C\) is \(\mathbb C^X\) for a finite set \(X\). An algebra in \(\operatorname{Rep}(G)\) includes an action of \(G\) by algebra automorphisms, hence an action permuting the primitive idempotents indexed by \(X\). Connectedness means

\[
\dim\operatorname{Hom}_{\operatorname{Rep}(G)}(\mathbf1,A)
=\dim A^G=1.
\]

The number of \(G\)-orbits in \(X\) is therefore one. Choosing a point with stabilizer \(H\) identifies \(X=G/H\), and \(\dim A=[G:H]\). Unitary positive Frobenius data supply the usual normalized condensation; no independent sphere factor is introduced.

**Full bundle argument.** A principal \(G\)-bundle \(P\), together with a section of its associated finite bundle \(P\times_G(G/H)\), is exactly a reduction of structure group to \(H\). This is an equivalence of groupoids, including automorphisms and restriction to boundaries. Summing such pairs with their automorphism weights is therefore the same path integral as summing \(H\)-bundles. It proves the equivalence with \(\mathcal T/H\) on all manifolds and under cutting and gluing. A chosen Dijkgraaf–Witten weight restricts to the corresponding weight on \(H\).

On \(S^3\), the same statement is elementary: the trivial \(G\)-bundle has \([G:H]\) constant sections, so the weight is \([G:H]/|G|=1/|H|\). This yields the displayed free-energy formula. The multiplier is metric-independent, so normalized separated-point stress correlators agree. On the radial \(S^2\), only the trivial flat \(H\)-bundle exists, and the Hilbert space is the \(H\)-invariant part of the original radial Hilbert space. Its unique dimension-zero vacuum remains unique.

The quantum Wilson-line \(\operatorname{Rep}(G)\) symmetry after finite gauging in three dimensions is described in [Bartsch–Bullimore–Ferrari–Pearson, *Non-invertible Symmetries and Higher Representation Theory I*, §4](https://arxiv.org/abs/2208.05993). The subgroup and sphere consequences above follow from the explicit algebra and groupoid arguments.

**Example.** For \(G=S_3\) and \(H=S_2\),

\[
\operatorname{Fun}(S_3/S_2)=\mathbf1\oplus\mathbf2,
\qquad \dim A=3.
\]

The two-dimensional summand is a noninvertible simple Wilson line. Its condensation lowers \(F(\mathcal T/S_3)\) by \(\log3\), but the result is \(\mathcal T/S_2\), with gap \(D(\mathcal T)+\log2\). Connectedness avoids a direct-sum vacuum loophole. The argument does not cover algebras involving intrinsic braided lines outside the quantum \(\operatorname{Rep}(G)\) subcategory.

## Intrinsic condensation candidate

[Córdova–García-Sepúlveda–Ohmori, arXiv:2504.03614, §III.1](https://arxiv.org/html/2504.03614) propose that the critical Chern–Simons matter theory

\[
\mathcal X_k=SU(k)_2+\text{a symmetric-tensor scalar}
\]

has topological lines forming the even-label subcategory \(PSU(2)_{-k}\subset SU(2)_{-k}\). For even \(k\) this category is nonmodular, so it need not describe a decoupled standalone TQFT. The fixed-point and symmetry identification are physical proposals based on their transition construction, not established exact CFT data.

A specific new candidate is \(k=10\). The even-label category contains the bosonic exceptional algebra

\[
A_{E_6}=0\oplus6.
\]

The algebra structure is the standard \(E_6\) condensation associated with \(SU(2)_{10}\); a primary discussion appears in [*Internal Levin–Wen models*, arXiv:2309.05755](https://arxiv.org/abs/2309.05755). Its quantum dimension is obtained directly from the \(SU(2)\) formula:

\[
d_j=\frac{\sin[(j+1)\pi/12]}{\sin(\pi/12)},
\qquad h_6=\frac{6(6+2)}{4(10+2)}=1,
\]

\[
\dim A_{E_6}=1+d_6=3+\sqrt3,
\qquad \log\dim A_{E_6}=1.5543586830764\ldots .
\]

If this algebra acts as actual topological symmetry data of \(\mathcal X_{10}\), its standard three-dimensional condensation network predicts

\[
F(\mathcal X_{10}/A_{E_6})
=F(\mathcal X_{10})-\log(3+\sqrt3),
\qquad C_T(\mathcal X_{10}/A_{E_6})=C_T(\mathcal X_{10}).
\]

Here the multiplier follows from the normalized topological network on a sphere, as in ordinary anyon condensation; it is not a freely adjustable amplitude. The algebra has one copy of the identity, but that alone is not being promoted to a proof of all gapless-CFT admissibility conditions. The actual conformal fixed point, realization of the full algebra, and absence of additional dimension-zero twisted states must all be established. Neither physical \(F\) nor \(C_T\) has been obtained for this candidate. Consequently it is not a counterexample.

There is also a uniform construction using a spectator \(SU(2)_k\) and the diagonal algebra of the even-label lines. Its dimension is

\[
d(\mathcal D_k)=\sum_{j\ \mathrm{even}}d_j^2
=\frac{k+2}{4\sin^2[\pi/(k+2)]}
=\frac{\mathcal D_{SU(2)_k}^2}{2}.
\]

Retaining the spectator's sphere contribution gives the net shift

\[
F\big((\mathcal X_k\otimes SU(2)_k)/\mathcal D_k\big)
=F(\mathcal X_k)-\log\frac{\mathcal D_{SU(2)_k}}2.
\]

This construction is described in §III.1.2 of the same primary source through conformal embeddings. It lowers \(F\) by order \(\tfrac32\log k\), while preserving the stress coefficient under the topological gauging hypothesis. Its positive-mass endpoint becomes \(SU(2k)_1\), whose total quantum dimension is \(\sqrt{2k}\). If the corresponding mass flow exists, the F theorem still gives \(F_{\mathrm{new\ critical}}\geq\tfrac12\log(2k)\). This removes a naive negative-\(F\) expectation but does not control the target ratio.

## Holographic Euler normalization

Consider the classical four-dimensional action

\[
I_{\mathrm{Lor}}=\frac1{16\pi G}\int\sqrt{-g}
\left[R+\frac6{L^2}+\frac{\lambda L^2}{2}E_4\right],
\qquad E_4=R_{abcd}R^{abcd}-4R_{ab}R^{ab}+R^2.
\]

After including its Euler boundary completion, the Euclidean topological contribution is

\[
I_E^{\mathrm{Euler}}(X)=-\frac{\pi\lambda L^2}{G}\chi(X).
\]

The normalization agrees with [Parnachev–Poovuttikul, arXiv:1504.08244, §3](https://arxiv.org/abs/1504.08244). Since the round-sphere filling is a ball with Euler characteristic one, the classical formulas are

\[
F=\frac{\pi L^2}{2G}(1-2\lambda),
\qquad C_T=\frac{3L^2}{\pi^3G}.
\]

Thus a formal violation occurs for

\[
\lambda>\lambda_v:=\frac12\left(1-\frac{6k_s}{\pi^4}\right)
=0.293119797931012\ldots .
\]

These formulas are not a construction of a full boundary CFT. In particular, multiplying an existing boundary functional by \(e^{-c\chi(W)}\), with a chosen filling \(W\), is not an allowed three-dimensional scheme change. The same spin \(S^3\) bounds both \(B^4\) with \(\chi=1\) and \(B^4\#(S^2\times S^2)\) with \(\chi=3\). For real \(c\ne0\), the two prescriptions differ in modulus by \(e^{-2c}\). A standalone boundary functional cannot depend on this unsupplied choice. An actual gravitational theory may instead sum fillings with Euler weights, but this changes its global dynamics and requires a consistent full partition function.

## Canonical trace obstruction

There is a stronger test than flat-space graviton positivity. Suppose the leading canonical partition function on \(S^1_\beta\times S^2\) is exhausted by ordinary thermal AdS and the stable Schwarzschild–AdS branch, with the Euler term added and no additional leading saddle.

Thermal AdS has topology \(S^1\times B^3\) and Euler characteristic zero. Euclidean Schwarzschild–AdS has topology \(B^2\times S^2\) and Euler characteristic two. With \(x=r_h/L\), the standard solution gives

\[
\frac\beta L=\frac{4\pi x}{1+3x^2},
\qquad
I_{\mathrm{BH}}=\frac{\pi L^2}{G}
\left[\frac{x^2(1-x^2)}{1+3x^2}-2\lambda\right],
\qquad I_{\mathrm{thermal}}=0.
\]

The stable large-black-hole branch begins at \(x=1/\sqrt3\), where

\[
\beta_{\max}=\frac{2\pi L}{\sqrt3},
\qquad I_{\mathrm{BH}}=\frac{\pi L^2}{G}\left(\frac19-2\lambda\right).
\]

If \(\lambda>1/18\), the black hole already has smaller action than thermal AdS when it first appears. For \(\beta>\beta_{\max}\), no real Schwarzschild–AdS black hole exists. The asserted exhaustive-saddle prescription therefore produces a nonzero jump in \((G/L^2)\log Z\) at the finite interior temperature \(\beta_{\max}\).

That jump is incompatible with a canonical trace. For every unitary finite-central-charge CFT,

\[
\frac{d^2}{d\beta^2}\log\operatorname{Tr}e^{-\beta H}
=\operatorname{Var}_\beta(H)\geq0.
\]

A finite pointwise limit of positive rescalings of these functions is convex, hence continuous at every interior point of its temperature interval. First-order transitions may produce derivative jumps, but not jumps in the limiting \(\log Z\) itself. Therefore the unchanged two-saddle construction requires

\[
\boxed{\lambda\leq\frac1{18},
\qquad \frac F{C_T}\geq\frac{4\pi^4}{27}>k_s.}
\]

[Su–Wang–Li, arXiv:1905.07155, §3.1.2](https://arxiv.org/abs/1905.07155) obtain the same Hawking–Page endpoint in their convention \(\alpha=\lambda L^2/2\), while explicitly assuming that transition exists. The convexity argument above explains the boundary consistency problem if the standard saddles are asserted to be exhaustive. Corrections of order one cannot repair a jump of order \(L^2/G\).

This is a conditional obstruction, not a universal upper bound on every UV-completed Euler coefficient. A completion with additional leading saddles, new phases, or modified thermodynamics could evade the two-saddle hypothesis. Such data must be supplied before the formal Euler shift becomes a candidate full theory.

## Compact hyperbolic entropy

A second conditional constraint uses a compact hyperbolic spatial surface \(\Sigma_g\), \(g>1\), avoiding noncompact entanglement-regulator issues. The corresponding black hole obeys

\[
T=\frac{3r_h^2/L^2-1}{4\pi r_h},
\qquad
S=\frac{\operatorname{Vol}(\Sigma_g)}{4G}
\big(r_h^2-2\lambda L^2\big).
\]

If this saddle remains the physical canonical state to extremality, \(r_h^2=L^2/3\), nonnegative thermal entropy requires \(\lambda\leq1/6\). Even this weaker condition implies \(F/C_T\geq\pi^4/9>k_s\).

For \(\lambda>1/6\), the entropy turns negative below

\[
\frac{T_*}{T_0}=\frac{6\lambda-1}{2\sqrt{2\lambda}},
\qquad T_0=\frac1{2\pi L}.
\]

At the proposed violation threshold \(\lambda_v\), this equals \(0.495465327970227\ldots\). A violating completion must therefore alter this phase at a temperature of order the AdS scale, not only in an exponentially small low-temperature region. A competing saddle could do so; no claim of its absence has been proved.

## Surface variational caveat

The classical entropy functional, including the topological boundary completion for an anchored surface, contains

\[
S[\Sigma]=\frac{\operatorname{Area}(\Sigma)}{4G}
+\frac{\pi\lambda L^2}{G}\chi(\Sigma).
\]

For positive \(\lambda\), unrestricted minimization over arbitrary smooth homologous surfaces is unbounded below: add disjoint arbitrarily thin handles, each reducing \(\chi\) by two, with a summable total added area. This diagnoses a failure of that unrestricted exact functional. It does not prove a failure of a different replica prescription that permits only smooth extremal saddles; the pinching sequence need not provide such extrema. A UV cutoff or additional curvature terms can also change the conclusion. The higher-genus issue is explicitly discussed in [Chen et al., arXiv:2006.04851, §5](https://arxiv.org/abs/2006.04851).

## Judgment

The exact \(\operatorname{Rep}(G)\) result eliminates a broad noninvertible counterexample mechanism while preserving all sphere factors and the unique vacuum. Intrinsic braided symmetry, such as the proposed \(PSU(2)_{-10}\) example, escapes that reduction but currently lacks the required CFT observables and admissibility proof.

An arbitrary Euler term is likewise insufficient: as a boundary rescaling it lacks filling independence, and as a bulk modification it must repair explicit finite-temperature consistency problems of the simplest saddle prescription. These obstructions are sharper than an unspecified appeal to UV completion, but they do not exclude every possible completed theory with the formal violating coefficient.
