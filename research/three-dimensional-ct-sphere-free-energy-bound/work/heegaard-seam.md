# Heegaard sewing and the metric seam

Research status, 2026-11-01: a concrete obstruction to transferring the topological Heegaard inequality directly to a gapless CFT. The geometry statement is exact. The stress coefficient below follows from local metric response, with an explicit smooth-metric limiting prescription and an independent free-scalar calculation. These deductions await separate review and do not settle the sphere bound.

## Geometric obstruction

Write the unit round sphere as

\[
ds^2=d\chi^2+\cos^2\chi\,d\phi^2+\sin^2\chi\,d\theta^2,
\qquad 0\leq\chi\leq\frac\pi2,
\]

where both angles have period \(2\pi\). The Clifford torus \(\Sigma:\chi=\pi/4\) divides the sphere into isometric solid tori. Its induced metric and second fundamental form, using the outward normal of \(\chi\leq\pi/4\), obey

\[
h=\frac12(d\phi^2+d\theta^2),\qquad
K^a{}_b=\operatorname{diag}(-1,1),\qquad
K=0,\qquad \widehat K_{ab}\widehat K^{ab}=2.
\]

Exchanging the two angular cycles glues the complementary caps smoothly to the round sphere. The identity reflection double instead gives the topology \(S^2\times S^1\) with a metric whose first normal derivative jumps. It is not the usual smooth product thermal geometry.

A Weyl rescaling cannot remove this mismatch. For \(g\mapsto e^{2\omega}g\),

\[
\widehat K_{ab}\mapsto e^\omega\widehat K_{ab}.
\]

Thus the Clifford torus cannot become totally geodesic or acquire a product collar within the round-sphere conformal class. This is not peculiar to the Clifford embedding. Any torus that became totally geodesic after a Weyl transformation would be umbilic in the original round sphere. Its intrinsic Gaussian curvature would then be \(1+\lambda^2>0\), contradicting Gauss–Bonnet for a torus. Consequently no genus-one cut of a round-conformal sphere admits the required reflection-smooth collar.

### Shape optimization

The mismatch cannot even be made arbitrarily small by optimizing the torus embedding. Let \(\Sigma\subset S^3\) be a smooth connected closed embedded surface, let \(k_1,k_2\) be its principal curvatures in the unit round metric, and put \(H=(k_1+k_2)/2=K/2\). Its spherical Willmore energy is

\[
W(\Sigma)=\int_\Sigma dA\,(1+H^2).
\]

Writing \(\mathcal K_\Sigma\) for its intrinsic Gaussian curvature, the Gauss equation gives

\[
\mathcal K_\Sigma=1+k_1k_2,
\qquad
\widehat K^2=\frac12(k_1-k_2)^2
=2(1+H^2-\mathcal K_\Sigma).
\]

Therefore Gauss–Bonnet implies the exact identity

\[
\int_\Sigma dA\,\widehat K^2
=2W(\Sigma)-4\pi\chi(\Sigma).
\]

[Marques–Neves, *Min-Max theory and the Willmore conjecture*, Theorem A, printed page 685](https://annals.math.princeton.edu/wp-content/uploads/annals-v179-n2-p06-p.pdf) proves \(W(\Sigma)\geq2\pi^2\) for every such embedded surface of genus \(g\geq1\), with equality precisely for conformal images of the Clifford torus. It follows that

\[
\boxed{\int_\Sigma dA\,\widehat K^2
\geq4\pi^2+8\pi(g-1).}
\]

For a torus, the minimum is exactly \(4\pi^2\), attained by the Clifford torus and its conformal images. The integral itself is invariant under ambient Weyl rescaling: the area form contributes \(e^{2\omega}\), while \(\widehat K^2\) contributes \(e^{-2\omega}\). The lower bound thus also holds for torus cuts in any smooth metric conformal to the round sphere.

Under the metric-only seam limit stated below, the coefficient \(A_\Sigma\) in \(F[g_\epsilon]=-A_\Sigma\log(L/\epsilon)+O(1)\) consequently satisfies

\[
A_\Sigma\geq\frac{\pi^3 C_T}{3}
+\frac{2\pi^2 C_T}{3}(g-1).
\]

In particular, a different genus-one cut cannot reduce the stress-controlled logarithmic coefficient below the Clifford value. This is a bound on the coefficient at a fixed smooth cut; it does not assert a uniform bound on the finite remainder in simultaneous degenerations of the cut and smoothing scale.

The geometric integral inequality is unconditional under the stated embedding hypotheses. Applying it to the full seam coefficient retains the local-response and absence-of-added-seam-interaction assumptions below. For a nonminimal cut, mean-curvature improvement terms must also be treated consistently. One may first choose a smooth Weyl representative with \(n\cdot\partial\omega=-H\) along \(\Sigma\), which makes \(K=0\) there while preserving \(\int\widehat K^2\) and the closed-sphere conformal class. This removes the trace jump; it cannot remove the shear or its geometric lower bound.

## Smooth reflected-double limit

Let \(r\) be signed normal distance from the gluing surface. Near the identity double, in an orthonormal tangential frame,

\[
g_{rr}=1,\quad g_{ra}=0,\quad
g_{ab}(r)=h_{ab}-2|r|K_{ab}+O(r^2).
\]

The Clifford cut is minimal, so the leading perturbation is traceless. Define a family of smooth closed metrics \(g_\epsilon\) by replacing \(|r|\) in a fixed small collar by \(f_\epsilon(r)=\epsilon f(r/\epsilon)\), where \(f\) is smooth and even and equals \(|u|\) for \(|u|\geq2\). Complete the higher Taylor terms smoothly and leave the metric fixed outside the collar. The profile can be chosen with \(f(0)=0\), keeping the boundary torus metric fixed. Each positive \(\epsilon\) defines an ordinary smooth background in the supplied QFT contract.

First remove the QFT ultraviolet regulator at fixed \(\epsilon\), using the prescribed conformal counterterms. Then take the geometric limit \(\epsilon\to0\). Under the ordinary local short-distance expansion of the metric functional, with no separately added physical defect or seam interaction, the real free energy has the asymptotic form

\[
\boxed{
F[g_\epsilon]
=-\frac{\pi C_T}{12}
\int_\Sigma d^2x\sqrt h\,
\widehat K_{ab}\widehat K^{ab}
\log\frac L\epsilon+O(1).
}
\]

Here \(K_{ab}\) is the second fundamental form of one original cap, not its jump across the double; the traceless jump has magnitude \(2\widehat K_{ab}\). The fixed macroscopic scale \(L\) only parametrizes the finite remainder. For the Clifford torus,

\[
\int_\Sigma\sqrt h\,\widehat K^2=4\pi^2,
\qquad
F[g_\epsilon]
=-\frac{\pi^3 C_T}{3}\log\frac L\epsilon+O(1).
\]

Thus the reflected norm grows, rather than approaching a finite trace to which the topological argument could be applied.

### Stress derivation

Use the Fourier convention \(f(p)=\int d^3x\,e^{-ipx}f(x)\). The parity-even, nonlocal part of the stress two-point function is

\[
\langle T_{ij}(p)T_{kl}(-p)\rangle'
=\frac{\pi^2 C_T}{24}|p|^3\Pi_{ij,kl}(p),
\]

where the prime removes the momentum-conservation delta function and \(\Pi\) is the orthogonal transverse-traceless projector. This convention gives \(\langle T_{xy}T_{xy}\rangle'=\pi^2C_T|p_z|^3/48\). The same Fourier transform is exhibited in [Bueno–Cano–Ruipérez, arXiv:1802.00018, equations (5.15)–(5.17)](https://arxiv.org/abs/1802.00018).

The quadratic real free-energy response is

\[
F^{(2)}=-\frac18\int\frac{d^3p}{(2\pi)^3}
\delta g_{ij}(p)\delta g_{kl}(-p)
\langle T_{ij}(p)T_{kl}(-p)\rangle'.
\]

For momenta normal to a locally planar seam, the leading traceless perturbation is already transverse-traceless. In the range \(L^{-1}\ll|p_r|\ll\epsilon^{-1}\),

\[
\delta g_{ab}(p_r)=\frac{4\widehat K_{ab}}{p_r^2},
\]

because \(\partial_r^2|r|=2\delta(r)\). Per unit tangential area this gives

\[
F^{(2)}_{\rm seam}
=-\frac{\pi^2 C_T}{192}
16\widehat K^2\int\frac{dp_r}{2\pi|p_r|}
=-\frac{\pi C_T}{12}\widehat K^2\log\frac L\epsilon+O(1).
\]

The ultraviolet logarithm is local on the seam. Dimensional counting explains why higher connected stress correlators do not change this coefficient in the stated metric-only limit. Each extra power of the local first-derivative mismatch supplies another factor of \(K\), of mass dimension one. An order-\(K^n\) contribution per unit seam area has high-momentum scaling \(K^n\int dp\,p^{1-n}\); only \(n=2\) is logarithmic, and \(n>2\) is ultraviolet convergent. Higher Taylor coefficients of the metric similarly add inverse powers of momentum. The permitted parity-even local bulk counterterms have already been removed at fixed \(\epsilon\); the parity-odd gravitational contact term changes only the phase.

This counting assumes that smoothing introduces only the metric. Adding a distinct seam interaction would define a different limiting problem and could contribute additional data. For a conformal scalar the usual curvature improvement needs attention: at the minimal Clifford cut, the distributional scalar-curvature term is proportional to the trace jump \([K]\), which vanishes. The leading traceless perturbation also has \(R^{(1)}=0\). Hence it does not induce an order-\(K\) delta-function source for \(\phi^2\), and the dangerous additional scalar seam coupling is absent in this construction. The exact free-scalar check below includes the conformal curvature term; it affects only lower terms in the large-momentum symbol.

## Free-scalar check

For a real conformal scalar, the solid-torus path integral prepares a Gaussian wavefunctional. Its quadratic kernel is the Dirichlet-to-Neumann operator, including the usual conformal terms. At a minimal cut, its high tangential-momentum symbol for the complementary two caps is

\[
A_\pm(p,u)=p\pm\frac12\widehat K_{ab}u^au^b+O(p^{-1}),
\qquad u^au_a=1.
\]

To obtain the displayed subleading term, write the normal mode as \(\varphi\sim e^{\int\lambda dr}\). The equation \(\lambda^2+\lambda'+K\lambda-p(r)^2+O(1)=0\), together with \(p'=-K_{ab}u^au^b p\), gives \(\lambda=p-K/2+K_{ab}u^au^b/2+O(p^{-1})\). Here \(K=0\), and the other cap reverses \(K_{ab}\).

For one real Gaussian mode with kernels \(A\) and \(B\), the normalized overlap obeys

\[
-\log\langle\psi_A,\psi_B\rangle
=\frac14\log\frac{(A+B)^2}{4AB}.
\]

Setting \(A=p+\delta\), \(B=p-\delta\), \(\delta=\widehat K_{ab}u^au^b/2\), gives the leading term \((\widehat K_{ab}u^au^b)^2/(16p^2)\). For a traceless two-dimensional tensor,

\[
\int_0^{2\pi}d\theta\,
(\widehat K_{ab}u^au^b)^2
=\frac\pi2\widehat K_{ab}\widehat K^{ab}.
\]

Integrating the mode density therefore yields

\[
-\log\langle\psi_+,\psi_-\rangle
=\frac1{128\pi}\int_\Sigma\sqrt h\,\widehat K^2
\log\frac L\epsilon+O(1).
\]

Since \(C_{T,s}=3/(32\pi^2)\), this coefficient is exactly \(\pi C_{T,s}/12\). On the Clifford torus it is \(\pi/32\). This is an actual conformal free-field calculation of the ultraviolet loss of overlap, not a finite-spectrum model offered as a CFT counterexample.

## Sewing limitation

Two regulator statements must be distinguished.

* Smoothing the reflected metric as defined above gives a well-defined family of smooth closed backgrounds and the displayed logarithm.
* Applying a Hilbert-space overlap inequality requires a common sewing-compatible regulator for both the cross gluing and the identity gluing of the same cap states.

If the original cap geometry is kept at a finite QFT cutoff, its cross gluing is the round sphere while its identity gluing has the crease. The norm contains the logarithmic enhancement, so Cauchy–Schwarz is dominated by that term. Subtracting it from the norm does not preserve a finite inequality: it changes the pairing unless a common renormalized gluing prescription is supplied, and its finite remainder is not fixed by positivity.

Alternatively, one can modify both caps to have smooth product collars before gluing. Their cross gluing is then also modified in a shrinking collar. A perturbation of amplitude \(K\epsilon\) over width \(\epsilon\) has a finite order-\(C_TK^2\) quadratic response, because the stress kernel scales as \(|p|^3\). Consequently the cross-glued free energy can approach the round-sphere value plus a profile-dependent finite contribution; convergence of the metrics pointwise is insufficient to identify that limit with \(F(S^3)\). This is a geometric regulator dependence, not an allowed independent rescaling of the full sphere partition function.

The result identifies the extra information a genus-one proof would need: a canonical treatment of the metric seam and a bound on the remaining finite overlap, with its collar contribution related to the fixed round-sphere normalization. The topological norm argument alone supplies neither.
