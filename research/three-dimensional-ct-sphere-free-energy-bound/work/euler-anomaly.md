# Euler bulk and boundary normalization

Status: 2026-11-01. The abstract positive Euler-TFT construction does not supply an arbitrary real shift of the sphere free energy of a standalone three-dimensional boundary theory. The reason is stronger than the filling-choice objection in [the earlier note](generalized-global-structure.md): the Euler theory is a legitimate reflection-positive invertible four-dimensional TFT, but its extended restriction relevant to a three-dimensional anomaly is trivial. This conclusion uses no holographic saddle assumption. The interpretation below awaits independent review.

## Invertibility is not a phase condition

For real \(\lambda\), let

\[
E_\lambda(W)=e^{\lambda\chi(W)}
\]

on closed oriented or spin four-manifolds. A bordism \(W:M_0\to M_1\), with closed three-dimensional ends, has the same formula because \(\chi(M_0)=0\). Euler-characteristic additivity under gluing gives composition, and cylinders have value one. Every state space on a closed three-manifold is the line \(\mathbb C\).

This theory is invertible, with inverse \(E_{-\lambda}\), and admits a reflection-positive structure. Reflection positivity does not require a cap or a general Euclidean bordism to act by a unitary map. In particular,

\[
E_\lambda(S^4)=e^{2\lambda},
\qquad E_\lambda(B^4)=e^\lambda\,1,
\qquad \|E_\lambda(B^4)\|^2=e^{2\lambda}>0.
\]

Thus it would be incorrect to reject a real Euler factor merely because it is not phase-valued. It would also be incorrect to call the full four-dimensional theory naturally equivalent to the trivial theory when \(\lambda\ne0\): such an equivalence must preserve closed four-manifold amplitudes. Continuous deformation to \(\lambda=0\) is weaker than equivalence as a fixed TFT.

The positive-real Euler parameter and the distinction between fixed theories and deformation classes are treated in [Freed–Hopkins, *Reflection Positivity and Invertible Topological Phases*, Example 4.21 and Theorem 8.29](https://arxiv.org/html/1604.06527v6).

## Truncated anomaly

The crucial additional fact is that an Euler TFT has a standard fully extended realization whose lower-dimensional truncation is the tensor-unit theory. For a four-dimensional Euler TFT,

\[
\boxed{\tau_{\leq3}E_\lambda\simeq\mathbf1.}
\]

This is explicit in [Freed, *Lectures on Field Theory and Topology*, Example 6.13, printed pages 87–88](https://abel.math.harvard.edu/~dafr/CBMS133.pdf): the assignments below the top dimension are tensor units. The positive Euler construction in Theorem 8.77, equation (8.80), printed page 130, also trivializes the reflection-structured lower-dimensional restriction. This supplies the compatibility with corners and reflection data, rather than just a convenient basis for closed-manifold lines.

A three-dimensional relative field theory coupled to this anomaly therefore admits an ordinary scalar-valued three-dimensional description through the compatible unitary trivialization. The real Euler coefficient remains in the bulk's four-dimensional amplitudes; it does not impose a multiplicative factor on the intrinsic boundary partition function.

For example, if \(\mathcal T\) is an ordinary boundary CFT, its relative sphere amplitude is a vector

\[
Z_{\mathcal T}(S^3)\,1\in E_\lambda(S^3)=\mathbb C.
\]

Pairing it with a bulk ball produces the combined bulk-plus-boundary amplitude

\[
Z_{\mathrm{combined}}(B^4;\mathcal T)
=e^\lambda Z_{\mathcal T}(S^3).
\]

That combined amplitude is not the target's standalone \(Z_{\mathcal T}(S^3)\). Equivalently, the intrinsic boundary modulus is recovered by

\[
|Z_{\mathcal T}(S^3)|
=\frac{|Z_{\mathrm{combined}}(B^4;\mathcal T)|}
{\sqrt{E_\lambda(S^4)}}.
\]

The cancellation concerns the norm of a **four-dimensional bulk cap**. It does not set the norm of the CFT's three-dimensional hemisphere state to one; that state retains its ordinary nontrivial sphere amplitude. In particular, the trivial three-dimensional boundary has sphere value one even though the four-dimensional Euler ball has value \(e^\lambda\).

## Trivialization freedom

Two compatible monoidal unitary trivializations of the truncated anomaly differ by an invertible reflection-positive three-dimensional TFT. Such a difference cannot change the sphere modulus. Indeed, its solid-torus state has norm squared

\[
Z(S^2\times S^1)=\dim\mathcal H(S^2)=1,
\]

and the meridian–longitude exchange is unitary on the one-dimensional torus state space. Hence \(|Z(S^3)|=1\), with the corresponding bounding spin choice in the spin case. The previously established topological sewing argument thus applies to the difference between trivializations, without assuming that the four-dimensional Euler theory itself is phase-valued.

A positive nonunitary change of line coordinates can change a displayed coefficient, but cannot furnish a new closed standalone amplitude. If the Hermitian metrics and all sewing contractions are transported with that change, the rescaling cancels. If they are not transported, the resulting assignment fails to preserve the supplied reflection/sewing data. Closed three-dimensional partition functions are scalar endomorphisms of the empty tensor unit and are invariant under a compatible change of basis.

Allowing different actual boundary degrees of freedom is a different operation. A boundary may have a nontrivial \(F\), but its own full three-dimensional theory must then be supplied. Neither bulk invertibility nor the Euler coefficient determines that boundary \(F\), and the universal conjecture still applies to that independently defined theory.

## Admissibility consequence

The fixed problem's wording should not be read as asserting that every invertible unitary TFT is phase-valued: the positive four-dimensional Euler theory is a counterexample to that auxiliary assertion. Nevertheless, the other clauses require an intrinsic generating functional and ordinary three-dimensional sewing, and they prevent the proposed real normalization shift.

There are only three distinct outcomes in this construction:

* Use the compatible unitary boundary trivialization: the result is an ordinary three-dimensional theory with its existing \(F\).
* Retain the factor \(e^{\lambda\chi(W)}\): the observable is a combined bulk-boundary amplitude, dependent on bulk filling data, outside the standalone sphere observable.
* Change coordinates while retaining an untransported norm or pairing: the result fails the specified sewing/reflection structure.

Consequently, adjoining a reflection-positive invertible Euler anomaly cannot turn a saturating free scalar into an admissible violating theory by reducing its real sphere free energy. This closes this particular normalization construction; it is not a proof of the universal stress-tensor bound.
