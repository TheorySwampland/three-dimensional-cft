# Alternative nonsupersymmetric mechanism

Research status, 2026-11-01: no admissible counterexample found. The useful result is an explicit diagnosis of the formal noncompact Abelian Chern–Simons construction. A separate next-order critical-vector calculation identifies a missing coefficient rather than supplying a sign test. These derivations await independent review.

## Noncompact Chern–Simons obstruction

Consider the proposed decoupled factor with real gauge group \(\mathbb R\) and action

\[
S=\frac{k}{4\pi}\int A\wedge dA,\qquad k\ne0.
\]

Since there is no compact charge lattice, a continuous level and a formal Gaussian sphere integral may appear to allow an arbitrary positive sphere modulus, including a value greater than one. Such an integral is not sufficient to define the full theory in the input contract.

The obstruction can be located directly in the solid-torus state. On a spatial torus, let \(x=\oint_a A\) and \(y=\oint_b A\), with \(a\cdot b=1\). The reduced phase space is \(\mathbb R^2\), with symplectic form

\[
\Omega=\frac{k}{2\pi}\,dx\wedge dy.
\]

Up to an orientation sign, canonical quantization gives

\[
[\widehat x,\widehat y]=i\hbar_k,
\qquad \hbar_k=\frac{2\pi}{|k|},
\qquad \mathcal H(T^2)=L^2(\mathbb R,dx).
\]

The sign of \(k\) changes the orientation or complex conjugation of the Fourier kernel, without affecting the following norm argument. The canonical commutator and the preparation of a state with fixed contractible holonomy are the standard radial-quantization ingredients in [Porrati–Yu, arXiv:2104.12799, Section 2.1](https://arxiv.org/html/2104.12799). Their compact theory includes the large-gauge projection; the present argument deliberately omits that projection because the proposed gauge group is \(\mathbb R\).

Let \(a\) be the contractible meridian of a solid torus with no line insertion. Smooth flatness imposes \(x=0\). Equivalently, its state \(v\) obeys

\[
e^{iq\widehat x}v=v\qquad\text{for every }q\in\mathbb R.
\]

There is no nonzero vector in \(L^2(\mathbb R,dx)\) with this property: it would have support only at \(x=0\), a set of Lebesgue measure zero. The familiar formal state is \(v(x)\propto\delta(x)\), which is a distribution rather than a Hilbert-space vector. Its identity double is not a finite norm.

This fails the particular sewing requirement needed for the proposed factor. If the full topological theory has \(\mathcal H(S^2)=\mathbb C\), cylinder evolution and the trace gluing require

\[
Z(S^2\times S^1)=\operatorname{Tr}_{\mathcal H(S^2)}1=1.
\]

The same manifold is the identity double of the solid torus, so the same construction must give

\[
\langle v,v\rangle=1.
\]

For a normalized vector, the meridian–longitude exchange \(U_S\) is unitary and therefore

\[
|Z(S^3)|=|\langle v,U_Sv\rangle|\le1.
\]

This inequality does **not** require \(\mathcal H(T^2)\) to be finite dimensional. The failure is the nonnormalizable handlebody state and its incompatible identity gluing; merely identifying an infinite-dimensional torus Hilbert space would not establish the failure. This is the noncompact realization of the more general Heegaard argument already recorded in [the global-structure note](global-structure.md).

### Gaussian illustration

The discrepancy between distributional normalization and Hilbert normalization is explicit. Take

\[
v_\epsilon(x)=(\pi\epsilon^2)^{-1/4}
\exp\left(-\frac{x^2}{2\epsilon^2}\right),
\qquad \|v_\epsilon\|=1,
\]

and the unitary Fourier exchange

\[
(U_S f)(x)=\frac1{\sqrt{2\pi\hbar_k}}
\int_{\mathbb R}dy\,e^{ixy/\hbar_k}f(y).
\]

An elementary two-variable Gaussian integral gives

\[
\langle v_\epsilon,U_Sv_\epsilon\rangle
=\sqrt{\frac{2\epsilon^2/\hbar_k}
{1+\epsilon^4/\hbar_k^2}}
\le1.
\]

The overlap tends to zero as \(\epsilon\to0\). An unnormalized delta sequence instead leaves a finite Fourier-kernel value at the origin while its identity norm diverges. Keeping only the former would change the sewing normalization. The Gaussian family is an illustration of the Hilbert-space obstruction, not an asserted conformal or topological regulator.

The same argument applies to nondegenerate \(\mathbb R^m\) Abelian Chern–Simons theory: the empty solid torus would require a joint exact eigenvector for \(m\) continuous meridian holonomies, hence a distribution on \(\mathbb R^m\). A proposed alternative completion must supply a nonzero finite-norm handlebody state and consistent gluing. If it does so while retaining a one-dimensional sphere state space and unitary mapping-class action, its sphere modulus is again at most one.

This conclusion concerns the decoupled noncompact topological proposal. It does not classify gapless theories with dynamical charged matter, for which the pure-flatness constraint on the handlebody state need not hold.

## Critical-vector next order

[Fraser-Taliente, arXiv:2507.16896v2, equations (27) and (30)](https://arxiv.org/html/2507.16896v2) establishes the critical \(O(N)\) sphere free energy through order \(N^{-1}\), resolving the regulator discrepancy in the earlier calculation. At \(d=3\), the anomalous-dimension coefficient is \(\widehat\gamma_{\phi,1}=4/(3\pi^2)\), and its formula specializes to

\[
F_{O(N)}
=NF_s-\frac{\zeta(3)}{8\pi^2}
+\frac4{9\pi^2N}+O(N^{-2}).
\]

The normalized stress coefficient is known at the preceding order,

\[
\frac{C_T}{NC_{T,s}}
=1-\frac{40}{9\pi^2N}+O(N^{-2}).
\]

The source for this leading stress correction is [Diab–Fei–Giombi–Klebanov–Tarnopolsky, arXiv:1601.07198](https://arxiv.org/abs/1601.07198). The primary analytic-bootstrap calculation [Alday–Henriksson–van Loon, arXiv:1907.02445](https://arxiv.org/abs/1907.02445) obtains non-singlet structure constants and \(C_J\) at the next order; it does not claim the required singlet stress coefficient. A search of the subsequent primary literature did not locate that coefficient. This is a search result, not a proof that it is unavailable.

Writing the missing coefficient as

\[
\frac{C_T}{NC_{T,s}}
=1-\frac{40}{9\pi^2N}+\frac{c_2}{N^2}+O(N^{-3}),
\]

the correctly matched gap would be

\[
D_{O(N)}
=0.0135091328692739615\ldots
+\frac{\frac4{9\pi^2}-F_sc_2}{N}
+O(N^{-2}).
\]

The positive sphere correction \(4/(9\pi^2)=0.04503163717437234\ldots\) is not by itself the next-order gap correction. The latter is nonnegative exactly when

\[
c_2\le\frac4{9\pi^2F_s}
=0.7057469950982659\ldots.
\]

Even obtaining \(c_2\) would leave the finite-rank remainder problem in the input contract. In particular, substituting \(N=1\) in the truncated sphere expression gives a value above the free-scalar ultraviolet free energy, so this truncation is not a controlled Ising estimate.

## Disposition

The formal noncompact topological mechanism is excluded by its explicit failure to provide the handlebody state required by the specified sewing contract. The vector-model extension is stalled at a precise missing local observable, rather than at the newly available sphere calculation. No finite admissible theory with negative gap follows from either route.
