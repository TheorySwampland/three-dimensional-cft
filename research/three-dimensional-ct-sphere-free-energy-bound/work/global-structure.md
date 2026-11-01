# Global structure and finite gauging

Status: exploratory result, 2026-11-01. The universal inequality remains unresolved. The results below isolate one operation that can lower its gap and close the decoupled unitary topological-factor loophole beyond modular TQFTs. These arguments have not received a separately commissioned independent review.

Write

\[
\Delta(\mathcal T)=F(\mathcal T)-k_s C_T(\mathcal T),
\qquad k_s=\frac{4\pi^2\log 2-6\zeta(3)}3.
\]

## Topological factor

**Claim.** A full unitary three-dimensional TQFT \(\mathcal Q\) with \(\dim\mathcal H_{\mathcal Q}(S^2)=1\) obeys \(|Z_{\mathcal Q}(S^3)|\leq1\), including a spin TQFT with consistent unitary framing conventions. No modular-category classification is needed.

**Derivation.** A solid torus prepares a vector \(\psi\in\mathcal H_{\mathcal Q}(T^2)\). Gluing it to its reflected copy by the identity gives \(S^2\times S^1\). Consequently sewing and the trace axiom give

\[
\langle\psi,\psi\rangle
=Z_{\mathcal Q}(S^2\times S^1)
=\operatorname{Tr}_{\mathcal H_{\mathcal Q}(S^2)}1=1.
\]

Gluing instead by the mapping class \(S\) that exchanges meridian and longitude gives \(S^3\). Diffeomorphisms act unitarily, possibly projectively by unit-modulus phases, so

\[
|Z_{\mathcal Q}(S^3)|
=|\langle\psi,U(S)\psi\rangle|
\leq\|\psi\|\,\|U(S)\psi\|=1.
\]

In the spin case choose the bounding spin structure on both boundary-torus cycles. It extends over either solid torus and is preserved by the exchange. The identity double then has antiperiodic time spin structure and gives the ordinary trace, rather than a supertrace. The unique vacuum is even. Invertible framing phases do not change the inequality.

Thus \(F(\mathcal Q)\geq0\) and \(C_T(\mathcal Q)=0\); tensoring with such a factor cannot make \(\Delta\) negative. If \(\mathcal Q\) is invertible, \(\mathcal H(T^2)\) is one-dimensional, so the same overlap has modulus exactly one. More generally the argument gives \(|Z(S^3)|\leq n\) when \(\dim\mathcal H(S^2)=n\); a sum of \(n\) trivial theories attains this and explains why the unique-vacuum assumption matters.

The familiar trace and Heegaard sewing formulas appear in [Witten, *Quantum Field Theory and the Jones Polynomial*, §4, especially (4.38)–(4.41)](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/witten.pdf). The inequality and the spin choice above are the present deduction from those sewing axioms. Full Hilbert-space unitarity, including positivity on \(\mathcal H(T^2)\), is essential: positivity of flat-space local correlators alone would not suffice. This result applies to decoupled TQFT factors, not to arbitrary gapless global completions.

## One-form gauging

Let \(A\) be a finite Abelian anomaly-free one-form symmetry, with the ordinary finite higher-gauge-field measure. The gauged partition function on a closed three-manifold is

\[
Z_{\mathcal T/A}(M)
=\frac{|H^0(M,A)|}{|H^1(M,A)|}
\sum_{B\in H^2(M,A)}Z_{\mathcal T}(M;B),
\]

with any specified allowed topological weight included in the summand. The measure is the degree-two specialization of [Monnier, *Higher abelian Dijkgraaf–Witten theory*, equations (4.1), (5.3), and §6](https://arxiv.org/html/1502.04706v3). His construction supplies a gluing-compatible measure rather than an adjustable sphere normalization.

Since \(H^1(S^3,A)=H^2(S^3,A)=0\) and \(|H^0(S^3,A)|=|A|\), a normalized topological weight on the trivial background gives

\[
Z_{\mathcal T/A}(S^3)=|A|Z_{\mathcal T}(S^3),
\qquad F(\mathcal T/A)=F(\mathcal T)-\log|A|.
\]

The multiplicative factor is independent of the metric. Normalized stress correlators in the trivial background are therefore unchanged:

\[
C_T(\mathcal T/A)=C_T(\mathcal T),
\qquad \Delta(\mathcal T/A)=\Delta(\mathcal T)-\log|A|.
\]

This has the opposite sign to finite ordinary zero-form gauging. It is a concrete search mechanism, not a counterexample by itself. The gauged theory must still satisfy the complete contract, especially its unique conformal vacuum.

**Necessary strengthened inequality.** If the proposed universal bound is true and \(\mathcal T/A\) is admissible, then

\[
F(\mathcal T)\geq k_s C_T(\mathcal T)+\log|A|.
\]

Thus finding a fully admissible pair with \(0\leq\Delta(\mathcal T)<\log|A|\) would refute the universal claim after gauging. Checking merely \(\Delta(\mathcal T)\geq0\) before gauging is insufficient.

The same reasoning covers anomaly cancellation by a supplied unitary TQFT \(\mathcal Q\) followed by diagonal gauging, provided the diagonal symmetry is anomaly-free and the result is admissible:

\[
\Delta\big((\mathcal T\otimes\mathcal Q)/A\big)
=\Delta(\mathcal T)+F(\mathcal Q)-\log|A|.
\]

All topological contributions must be retained. One cannot simply remove \(\mathcal Q\) from the path integral while keeping its anomaly cancellation.

## Ineffective-action trap

Gauging a completely trivial one-form action produces a decoupled untwisted degree-two finite gauge theory. Its partition function is

\[
Z_{B^2A}(M)=\frac{|H^2(M,A)|\,|H^0(M,A)|}{|H^1(M,A)|}.
\]

In particular,

\[
Z_{B^2A}(S^3)=|A|,
\qquad Z_{B^2A}(S^2\times S^1)=|A|.
\]

The second equation counts \(|A|\) states on \(S^2\). Since this factor is topological, they are dimension-zero states. Thus the tempting negative free energy \(-\log|A|\) comes with additional conformal vacua and is excluded by the problem statement. For this untwisted theory each selected vacuum gives a trivial sector; selecting one does not preserve the full \(|A|\) sphere multiplier.

Likewise, an invertible two-form symmetry in three dimensions is represented by topological point operators. A faithful nontrivial such symmetry cannot be realized in a one-dimensional dimension-zero operator space: scalar multiples of the identity do not generate distinct physical defects. This rules out the simplest higher-form variants, without asserting a classification of all generalized symmetries.

## Concrete route

[Choi–Gang–Kim, *Infrared phases of 3D Class R theories*, §3.4](https://arxiv.org/html/2206.11982v1) explicitly treats the \(SU(2)\) versus \(SO(3)\) global form of supersymmetric theories. In the published numbering, (3.41) is the finite one-form gauging formula. Equation (3.42) gives a factor \(2\) in the sphere partition function for anomaly-free \(\mathbb Z_2\) gauging, and a factor \(\sqrt2\) when a \(U(1)_{-2}\) factor is included to cancel the relevant anomaly. The paper includes interacting rank-zero \(\mathcal N=4\) infrared fixed points as well as gapped examples.

This family is a concrete candidate for a new test because its global normalization is explicit and the supplied bound paper does not list it among its checked families. A useful next calculation is the physical round-sphere \(F\) and squashing-derived \(C_T\), with the superconformal R-symmetry fixed, for one of the interacting examples after the full gauging factor. No such numerical sign test was completed in this note. Topologically twisted partition functions alone would not supply the target physical \(F\).

## Remaining obstacle

The topological argument does not compare the sphere amplitude of a gapless CFT to its stress-tensor coefficient. Its unit norm relies on a finite one-dimensional topological \(S^2\) state space. For a gapless CFT, gluing includes a nontrivial metric and a thermal spectrum; replacing that trace by one would be invalid.

Finite one-form gauging identifies exactly how a global completion can lower \(F\) at unchanged \(C_T\). What remains missing is either an admissible computed pair violating the strengthened inequality or a theorem forcing the required \(\log|A|\) margin in every such CFT. Existing closure under products, ordinary finite gauging, and decoupled topological factors does not establish that margin.
