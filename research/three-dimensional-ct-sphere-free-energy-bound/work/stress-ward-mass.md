# Small mass derivative of the lattice Ward mismatch

Status, 2026-11-15: the coefficient of the possible linear mass term in the direct lattice Ward mismatch is reduced to an absolutely convergent massless Brillouin-zone integral. This avoids fitting a sequence of positive masses. The coefficient is not evaluated here, so a linear term is neither asserted nor excluded. The reduction also identifies why dependence of the bare propagator on \(m^2\) does not by itself exclude an \(O(m)\) term.

Use the lattice prescription of [the direct Ward calculation](stress-lattice-ward-direct.md), with lattice spacing one. All momentum integrals have measure \(d^3k/(2\pi)^3\), and the Brillouin zone is \(B=[-\pi,\pi]^3\). Write

\[
\omega(k)=4\sum_i\sin^2(k_i/2),\quad
G_m(k)=(\omega(k)+m^2)^{-1},\quad
V_m(k)=2\sin k_1\sin k_2\,G_m(k)^2.
\]

Here \(V_m\) is the first metric variation \(G'_{h,m}\), not a mass derivative. Define

\[
H_m=\tfrac12G_m*G_m,\quad
J_m=G_m*V_m,\quad
D_m=H_m^{-1},\quad E_m=-D_m^2J_m.
\]

Thus \(E_m=D'_{h,m}\). The Ward mismatch is

\[
\delta(m)=\int_B\mathcal I_m(k),\qquad
\mathcal I_m=-\frac12\left[D_m A_m+E_m B_m\right],
\tag{1}
\]

\[
A_m=\partial_{12}V_m+\partial_{11}G_m,
\qquad B_m=\partial_{12}G_m.
\]

## Linear mass response

For a smooth periodic test function \(f\), the only linear term in the scalar propagator comes from the neighborhood of \(k=0\):

\[
\int_B f(k)[G_m(k)-G_0(k)]
=-\frac{m}{4\pi}f(0)+o(m).
\tag{2}
\]

To see the coefficient, replace \(\omega(k)\) by \(k^2\) in a small fixed ball; the difference of these replacements is differentiable in \(m^2\) at the order needed in (2). The radial continuum integral is

\[
\int_{\mathbb R^3}\frac{d^3k}{(2\pi)^3}
\left[\frac1{k^2+m^2}-\frac1{k^2}\right]
=-\frac m{4\pi}.
\]

For \(V_m\), the analogous leading distribution is proportional to the angular average of \(k_1k_2\), which vanishes. Subtracting \(f(0)\), and then the linear Taylor terms, makes its remainder differentiable at \(m=0^+\), with derivative zero. Consequently, in distribution notation with the normalized periodic delta distribution,

\[
\partial_mG_m|_{0^+}=-\frac1{4\pi}\delta_B,
\qquad
\partial_mV_m|_{0^+}=0.
\tag{3}
\]

For each fixed nonzero external momentum the two soft regions in the bubble are disjoint. Equations (2)–(3) therefore imply

\[
\partial_mH_m|_{0^+}=-\frac{G_0}{4\pi},\qquad
\partial_mJ_m|_{0^+}=-\frac{V_0}{4\pi}.
\tag{4}
\]

The corresponding inverse-kernel derivatives are explicit:

\[
\boxed{
d_1:=\partial_mD_m|_{0^+}
=\frac{D_0^2G_0}{4\pi},\qquad
e_1:=\partial_mE_m|_{0^+}
=\frac{D_0^2V_0+2D_0G_0E_0}{4\pi}.}
\tag{5}
\]

Since the pointwise derivatives of \(G_m,V_m,A_m,B_m\) vanish at every nonzero momentum, the pointwise derivative of (1) is

\[
\mathcal I_1(k)=-\frac12[d_1(k)A_0(k)+e_1(k)B_0(k)].
\tag{6}
\]

Equation (6) cannot be integrated without an infrared subtraction. Its leading behavior is of degree minus four. In particular, the derivative of a finite positive-mass integral is not obtained by setting \(m=0\) in the old unsubtracted integrand.

## Lattice bubble constant

The necessary subtraction includes one more term than the leading continuum bubble. There is an isotropic constant \(h_0\) such that

\[
H_0(k)=\frac1{16|k|}+h_0+O(|k|),
\qquad
J_0(k)=\frac{k_1k_2}{16|k|^3}+O(|k|).
\tag{7}
\]

The absence of a degree-zero term in the second expansion follows by separating the hard analytic part from the soft continuum part. A hard analytic term with off-diagonal tensor symmetry starts at \(k_1k_2\); the first correction to the soft scalar dispersion has two additional powers of momentum. Both statements hold for the given reflection-symmetric nearest-neighbor lattice symbol.

The constant \(h_0\) is the same hard part obtained by taking zero external momentum and small positive mass. The Schwinger representation gives an absolutely convergent one-dimensional integral:

\[
\boxed{
h_0=\frac12\int_0^\infty dt\,t
\left[(e^{-2t}I_0(2t))^3-(4\pi t)^{-3/2}\right].}
\tag{8}
\]

Here \(I_0\) is the modified Bessel function. Indeed, \(H_m(0)=\tfrac12\int_0^\infty dt\,t e^{-m^2t}(e^{-2t}I_0(2t))^3\), while the subtracted continuum expression is \(1/(16\pi m)\). The integrand in (8) is \(O(t^{-1/2})\) at zero and \(O(t^{-3/2})\) at infinity. Numerical quadrature with a large-\(t\) asymptotic tail gives

\[
h_0=0.0060820792915113219283882469201360064\ldots.
\tag{9}
\]

The decimal is an illustration, not an interval certificate. For reproduction, expand

\[
e^{-2t}I_0(2t)\sim(4\pi t)^{-1/2}
\sum_{j\ge0}\frac{[(2j)!]^2}{(j!)^3 64^j}\,t^{-j}.
\]

Cubing this series and integrating its terms supplies the tail of (8). Using 22 terms beyond cutoffs \(64,128,256\) agrees to more than 30 significant figures.

## Convergent derivative

Use the radial comparison kernels

\[
g_m(r)=(r^2+m^2)^{-1},\qquad
v_m(k)=2k_1k_2g_m(r)^2,
\]

\[
h_m^c(r)=\frac1{8\pi r}\arctan\frac r{2m}+h_0,
\qquad d_m^c=(h_m^c)^{-1},
\qquad e_m^c=-2k_1k_2\partial_{r^2}d_m^c.
\tag{10}
\]

The constant \(h_0\) has zero first off-diagonal metric variation. Let \(\mathcal I_m^c\) denote (1) constructed from these continuum kernels. Choose a radial \(C^1\) cutoff \(\chi(r)\), supported inside \(r<R<\pi\), with \(\chi(0)=1\) and \(\chi'(r)=O(r)\). The polynomial cutoff in the previous direct calculation meets these conditions.

The angular integral of \(\mathcal I_m^c\) is the same constant-metric total derivative used in [the Ward matching note](stress-ward-matching.md). Its exact compactly supported integral is

\[
I_\chi^c(m)
=-\frac1{15\pi^2}\int_0^R dr\,\chi'(r)
\frac{2r^5d_m^c(r)}{(r^2+m^2)^3}.
\tag{11}
\]

At fixed nonzero \(r\),

\[
d_0^c=\frac{16r}{1+16h_0r},\qquad
d_1^c=\partial_m d_m^c|_{0^+}
=\frac{64}{\pi(1+16h_0r)^2},
\]

\[
e_1^c=-2k_1k_2\partial_{r^2}d_1^c.
\tag{12}
\]

Let \(\mathcal I_1^c=-\tfrac12[d_1^c A_0^c+e_1^c B_0^c]\). Differentiating (11) gives

\[
\boxed{
(I_\chi^c)'(0^+)
=-\frac{128}{15\pi^3}
\int_0^Rdr\,
\frac{\chi'(r)}{r(1+16h_0r)^2}.}
\tag{13}
\]

The soft region \(r=O(m)\) of (11) changes the integral only by \(O(m^2)\), because \(\chi'(r)=O(r)\). It contributes no additional linear boundary term.

Combining (6) and (13) yields the new reduction:

\[
\boxed{
\delta'(0^+)=
\int_B\left[\mathcal I_1(k)-\chi(|k|)\mathcal I_1^c(k)\right]
-\frac{128}{15\pi^3}
\int_0^Rdr\,
\frac{\chi'(r)}{r(1+16h_0r)^2}.}
\tag{14}
\]

The three-dimensional integral in (14) is absolutely convergent. From (7), \(D_0-d_0^c=O(r^3)\) and \(E_0-e_0^c=O(r^3)\), while \(G_0-g_0=O(1)\) and \(V_0-v_0=O(1)\). Equation (5) then gives \(d_1-d_1^c=O(r^2)\) and \(e_1-e_1^c=O(r^2)\). Since \(A_0,B_0=O(r^{-4})\), and their lattice corrections are \(O(r^{-2})\), the subtracted integrand is \(O(r^{-2})\). The same bounds follow in the matched region \(r=O(m)\) by keeping \(r^2+m^2\) in the scalar denominators; that region does not leave a further linear term after subtraction.

Subtracting only \(h_m^c-h_0\) would leave a degree-minus-three term with vanishing spherical average. Including \(h_0\) removes this conditionally integrable remainder and makes (14) suitable for direct numerical quadrature. Varying \(\chi\) changes the two displayed terms oppositely, so their sum is cutoff independent.

## Consequence for continuation

The old fits with and without a linear term address a coefficient that is now a specified convergent integral. Evaluating (14) is a smaller task than another positive-mass extrapolation and does not require a known stress coefficient as input. If that integral vanishes, the next task is the \(m^2\log m\) coefficient; if it does not, its value should be fixed in the extrapolation rather than fitted freely. Neither outcome follows from the even dependence of the bare lattice symbol on \(m\).

This continuation concerns the regulator-specific metric matching coefficient. It does not calculate the complete critical-vector \(c_2\), and it does not turn the earlier uncalibrated stress-grid data into a physical stress measurement.
