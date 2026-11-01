# Pillow subtraction and prism collision

Status, 2026-11-01: a new algebraic subtraction identity and explicit short-distance calculation. These reduce the regulator question in [stress-next-order.md](stress-next-order.md), but do not evaluate the complete next-order stress coefficient. The final prism sign statement below remains conditional on implementing the stated common regulator and critical subtraction.

## Pillow subtraction

Use the fixed-measure kernels \(G=L^{-1}\), \(H=G\odot G/2\), \(D=H^{-1}\), where \(\odot\) is pointwise multiplication of bilocal kernels. Set

\[
K=G\odot D,\qquad A=KG .
\]

The adjacent quartic contraction is exactly

\[
Q_{\rm a}=\operatorname{Tr}(A^2).
\]

Moreover,

\[
\operatorname{Tr}(KG)=\int_{x,y}G_{xy}^2D_{yx}
=2\operatorname{Tr}(HD)=2\operatorname{Tr}1.
\]

Both identities hold at a common finite kernel regulator, before any continuum manipulations. Therefore a multiplicative local wavefunction subtraction \(K\mapsto K-\kappa L\), with \(\kappa\) any scalar coefficient, gives

\[
Q_{\rm a}\mapsto Q_{\rm a}+(\kappa^2-4\kappa)\operatorname{Tr}1.
\]

The change is local and has no nonanalytic \(|p|^3\) stress response. This does not justify independently regulating \(G,D,H\): the inverse relation is essential. At finite quartic coupling, \(H=G^2/2+1/(2u)\) instead gives \(\operatorname{Tr}(KG)=2\operatorname{Tr}1-\operatorname{Tr}D/u\), so the strict critical relation must be reached consistently.

The expected wavefunction pole can be checked explicitly. For the analytic flat kernel

\[
D_\delta(x)=-\frac{16\mu^{2\delta}}{\pi^2|x|^{4-2\delta}},
\qquad
K_\delta(x)=-\frac{4\mu^{2\delta}}{\pi^3|x|^{5-2\delta}},
\]

the Fourier transform gives

\[
K_\delta(p)=
-\frac{2^{2\delta}}{\pi^{3/2}}
\frac{\Gamma(\delta-1)}{\Gamma(5/2-\delta)}
\mu^{2\delta}(p^2)^{1-\delta}
=\frac4{3\pi^2}p^2
\left[\frac1\delta-\log\frac{p^2}{\mu^2}
+\frac{11}3-2\gamma_E+O(\delta)\right].
\]

Thus the pole is \(\gamma_{\phi,1}L/\delta\), with \(\gamma_{\phi,1}=4/(3\pi^2)\). A change in the normalization of \(D_\delta\) shifts the displayed finite constant. The exact trace identity explains why a consistent multiplicative wavefunction subtraction cannot change the nonlocal pillow response.

## Prism pair collision

Retain

\[
R=V-512H^{\otimes3}\delta_3,\qquad
V_{123}=G_{12}G_{23}G_{31}.
\]

Put \(x_1=X+r/2\), \(x_2=X-r/2\), \(x_3=y\), \(n=r/|r|\), and \(C=1/(4\pi)\). The flat convolution is

\[
(H*H)(r)=\frac1{1024\pi |r|}.
\]

For a transverse-traceless metric variation \(h\), the leading short-distance scalar variation is

\[
G'_h(X+r/2,X-r/2)
=-\frac{C}{2|r|}h_{ij}(X)n_in_j+O(|r|^0).
\]

Consequently

\[
V'_h\big|_{|r|^{-1}}
=\frac C{|r|}
\left[2G_{Xy}G'_{h,Xy}
-\frac12h_{ij}n_in_jG_{Xy}^2\right].
\]

The long-leg variation of the star term gives

\[
512(H*H)(r)H'_{h,Xy}
=\frac{2C}{|r|}G_{Xy}G'_{h,Xy}.
\]

The variation of its two short legs gives the remaining term
\(-C h_{ij}n_in_jG_{Xy}^2/(2|r|)\). Hence the entire \(1/|r|\) singularity cancels in \(R'_h\), with its normalization fixed explicitly.

To identify the next potentially dangerous term, write the Green-function parametrix

\[
G_g(X+r/2,X-r/2)=\frac C{|r|}+w_g(X)+O(|r|).
\]

Here \(w_g\) is the renormalized smooth coincidence value, not a freely adjustable normalization. Then

\[
H_g=\frac{C^2}{2|r|^2}+\frac{Cw_g(X)}{|r|}+\cdots.
\]

The convolution needed for the cross term is

\[
\int d^3z\,\frac1{|z|^2|z-r|}
=-4\pi\log|r|+\text{constant},
\]

where the constant depends on the infrared completion. Inserting both cross terms gives the local collision formula

\[
\boxed{
R_g(X+r/2,X-r/2,y)
\supset\frac{16}{\pi^2}w_g(X)G_g(X,y)^2\log|r|.}
\]

At flat space \(w=0\), and \(w'_h=0\) in the TT channel because the separated scalar–stress two-point function vanishes. The remaining nonsmooth term of \(R'_h\) therefore starts at order \(|r|\); smooth terms in its Taylor expansion do not give a large-momentum tail. The resulting pair-hard behavior is \(R'_h=O(|K|^{-4})\).

This is stronger than simply observing that the flat three-\(\sigma\) correlator vanishes. It also shows why the second metric variation requires extra care:

\[
R''_{h,h}\supset
\frac{16}{\pi^2}w''_{h,h}(X)G_0(X,y)^2\log|r|,
\]

even though \(w'_h=0\). Flat and linear tadpole subtraction alone does not set \(w''\) to zero.

## Sewing convergence

For fixed nonzero external TT momentum, the pair-hard norm has behavior

\[
\int d|K|\,|K|^2\,|K|^2\,|R'_h|^2
=O\!\left(\int^\infty\frac{d|K|}{|K|^4}\right).
\]

The factors are the pair-hard measure, two auxiliary propagators, and the squared kernel. In the simultaneous collapse of all three auxiliary insertions, a constant metric variation is a coordinate change and the term with one metric derivative is also removable locally. Curvature is the first invariant. Thus

\[
R'_h=O(p^2\rho^{-1})
\quad\Longrightarrow\quad
\widetilde R'_h=O(p^2|K|^{-5})
\]

in the six relative momentum dimensions. Multiplication by \(D^3=O(|K|^3)\) gives the convergent radial integral \(\int^\infty d|K|/|K|^2\).

The infrared power count is also favorable. One soft auxiliary leg has at worst \(R'_h=O(1/|k|)\), giving \(d^3k\,D(k)|R'_h|^2=O(|k|d|k|)\). With two soft legs, the scalar box can have three soft denominators, but its TT insertion has numerator \(2l_1l_2=O(|l|^2)\), because the hard external momentum has no transverse component. The simultaneous pinch is therefore at worst \(O(\lambda^{-1})\). The star-subtraction term has the same degree: the tensor triangle with one soft scalar leg is \(O(\lambda)\), compensating the two factors \(H(k)\sim1/|k|\). These counts support a finite, positive sewing norm for \(R'_h\).

## Evanescent coincidence residue

The explicitly found \(R''\) logarithm clarifies the possible evanescent term. In a pair-hard region, schematic momentum behavior is

\[
R_{0,\delta}\sim\delta |K|^{-2}H(Q),
\qquad
R''_{h,h}\big|_w\sim |K|^{-3}w''_{h,h}H(Q).
\]

Additional logarithms of \(K\) can accompany the first expression. Sewing the three auxiliary legs factorizes a possible logarithmic hard residue into

\[
w''_{h,h}
\int_Q H(Q)^2D(Q)
=w''_{h,h}\int_Q H(Q).
\]

Since \(H(Q)=1/(16|Q|)\), the remaining factor is a scaleless quadratic tadpole. This residue has the structure of a mass counterterm multiplying the scalar coincidence response. It has no intrinsic \(|p|^3\) scale: a nonzero retained coefficient would instead introduce a dimension-two mass scale multiplying \(w''\). Critical mass/tadpole subtraction should remove it. A geometry-dependent critical saddle with \(w_g=0\) removes it already at the kernel level.

This is a factorization argument for the dangerous collision, not a completed calculation of the regulated off-round counterterm action. Before assigning a sign to a separately named prism contribution, the argument must be matched to the common covariant regulator used for the other diagrams.

If that matching confirms that no nonlocal residue remains, the finite norm gives

\[
\mathcal C[P]/12
=-\frac{512}{6|p|^3}\,
R'_h\cdot D^{\otimes3}\cdot R'_{-h}
-\frac{1024}{45\pi^4}
\le-\frac{1024}{45\pi^4}.
\]

The implication is conditional. The complete \(c_2\) still also needs the tetrahedron, pillow, and common counterterm responses.
