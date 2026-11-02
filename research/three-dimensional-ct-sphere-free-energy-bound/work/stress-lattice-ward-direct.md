# Direct lattice metric Ward normalization

Status, 2026-11-02: a zero-external-momentum Brillouin-zone integral determines the finite metric normalization without fitting a known \(C_T\). Finite-mass values show numerical mesh convergence. The massless value is approximately \(-0.113\), with extrapolation-ansatz dependence still unresolved. No certified massless interval or completed stress calibration is claimed.

## Ward identity

For lattice spacing \(a\), define

\[
\lambda(k)=m^2+\sum_i\frac4{a^2}\sin^2\frac{ak_i}{2},
\qquad
G(k)=\lambda(k)^{-1},\qquad
\nu_i=\frac{\sin(ak_i)}a,\quad c_i=\cos(ak_i).
\]

The off-diagonal metric source has

\[
G'_h(k)=2\nu_1\nu_2G(k)^2.
\]

With convolution over the Brillouin zone,

\[
H=\frac12G*G,\qquad D=H^{-1},\qquad
H'_h=G*G'_h,\qquad D'_h=-D^2H'_h,
\]

\[
K=G*D,\qquad K'_h=G'_h*D+G*D'_h.
\]

The finite metric mismatch is

\[
\delta_{\rm metric}
=\lim_{p\to0}
\left[
\frac{K'_h(p)}{-2p_1p_2}
-\frac{\partial K(p)}{\partial p^2}
\right],
\]

with the shared infrared prescription specified below. At positive mass the periodic kernels are smooth, so differentiation and integration commute:

\[
\boxed{
\delta_{\rm metric}(m)=
-\frac12\int_{\rm BZ}\frac{d^3k}{(2\pi)^3}
\left[
D\,\partial_1\partial_2G'_h
+D'_h\,\partial_1\partial_2G
+D\,\partial_1^2G
\right].}
\tag{1}
\]

The first derivative of the half-density measure vanishes for a TT off-diagonal source. A covariant finite wavefunction counterterm \(K\mapsto K-a_0L\) changes the two terms defining \(\delta_{\rm metric}\) by the same amount and cancels from (1). The scalar mass subtraction is independent of external momentum; its first off-diagonal response vanishes by reflection symmetry. No sphere-to-flat conversion is used.

The required derivatives are elementary:

\[
\partial_1\partial_2G=8\nu_1\nu_2G^3,\qquad
\partial_1^2G=8\nu_1^2G^3-2c_1G^2,
\]

\[
\partial_1\partial_2G'_h
=2c_1c_2G^2
-8(c_1\nu_2^2+c_2\nu_1^2)G^3
+48\nu_1^2\nu_2^2G^4.
\tag{2}
\]

The implementation averages the last term of (1) between directions one and two. Cubic symmetry makes this exactly equivalent after integration.

## Infrared prescription

The strictly massless leading continuum integrand is

\[
\mathcal I_{\rm IR}(k)
=\frac{64}{|k|^3}
\left(n_2^2-5n_1^2n_2^2\right),
\qquad n_i=k_i/|k|.
\]

Its spherical average is zero, but its absolute value is not integrable at the origin. A Cartesian mesh must not be used to assign its finite part implicitly.

The computation keeps \(m>0\), subtracts a continuum massive reference inside a compact ball, and adds back that reference's analytic integral. The continuum kernels are

\[
G_m(k)=\frac1{k^2+m^2},\qquad
D_m(k)=\frac{8\pi|k|}{\arctan(|k|/(2m))},
\]

\[
D'_{m,h}(k)=-2k_1k_2\frac{\partial D_m}{\partial k^2}.
\]

Choose

\[
\chi_R(k)=\left(1-\frac{k^2}{R^2}\right)^4
\mathbf1_{\{|k|<R\}},\qquad R<\pi/a.
\]

If \(\mathcal I_m^{\rm cont}\) is (1)'s continuum integrand, its angular average is a radial total derivative. Consequently

\[
I_{\rm ref}(m,R)
=\int_k\chi_R(k)\mathcal I_m^{\rm cont}(k)
=-\frac2{15\pi^2}\int_0^Rdk\,\chi_R'(k)
\frac{k^5D_m(k)}{(k^2+m^2)^3}.
\tag{3}
\]

The estimator is

\[
\sum_{\rm mesh}w_k
\left[\mathcal I_m^{\rm lattice}(k)
-\chi_R(k)\mathcal I_m^{\rm cont}(k)\right]
+I_{\rm ref}(m,R).
\tag{4}
\]

Thus the subtraction changes numerical conditioning, not the finite-mass value.

The reference has a nonzero limiting integral,

\[
\lim_{m\to0}I_{\rm ref}(m,R)=\frac{32}{15\pi^2}.
\]

This constant is retained. Discarding it would change the Ward prescription. The issue is fixed by a covariant finite-\(u\) continuum comparison: with \(D_{u,m}=(H_m+1/(2u))^{-1}\), the radial boundary vanishes at both zero and infinity for \(m>0\), and the complete metric mismatch is zero. Setting \(m=0\) before differentiating instead leaves a boundary term \(-32/(15\pi^2)\). The massive infrared layer restores the missing positive constant. This explains why the order of limits matters.

## Numerical result

The implementation [stress-lattice-ward-direct.py](stress-lattice-ward-direct.py) uses real FFTs and analytic trigonometric derivatives. The largest run used approximately \(3.44\) GiB, below the \(8\) GiB cap.

Representative values of the infrared-subtracted estimator are:

| Mesh | Mass in lattice units | \(\delta_{\rm metric}(m)\) |
| --- | --- | --- |
| 64 | 0.2 | -0.10763575132792952 |
| 128 | 0.2 | -0.10762595184223278 |
| 128 | 0.1 | -0.11173939019264365 |
| 256 | 0.1 | -0.11173480251706738 |
| 256 | 0.075 | -0.11241279802183557 |
| 256 | 0.05 | -0.11289878306639670 |
| 384 | 0.05 | -0.11289638699141755 |
| 384 | 0.04 | -0.11302630104914521 |
| 384 | 0.03 | -0.11311960568452414 |

The equal-mass comparisons separate mesh error from the mass extrapolation. At mesh 128 and mass \(0.1\), varying \(R\) between \(0.75\), \(1\), and \(1.25\) changes the result by about \(2.0\times10^{-6}\), comparable to the observed mesh error.

The raw data are [the small-mesh run](stress-lattice-ward-direct-small.json), [mesh 256](stress-lattice-ward-direct-256.json), [mesh 384](stress-lattice-ward-direct-384.json), [radius 0.75](stress-lattice-ward-direct-radius075.json), and [radius 1.25](stress-lattice-ward-direct-radius125.json).

## Massless extrapolation

No small-mass expansion sufficient to exclude \(O(m)\) or \(m^2\log m\) terms has been proved. Fits must therefore remain diagnostics. Using the most resolved data with \(m\le0.075\) gives:

| Ansatz | Extrapolated value |
| --- | --- |
| Constant plus \(m^2\) | -0.1132641 |
| Constant plus \(m,m^2\) | -0.1131816 |
| Constant plus \(m^2,m^2\log m\) | -0.1132202 |
| Constant plus \(m,m^2\log m\) | -0.1130481 |
| Constant plus \(m^2,m^3\) | -0.1132326 |

A purely linear fit gives about \(-0.11365\) with larger residuals. Some three-parameter fits to only three low-mass points have zero residual by construction; they provide no error certificate.

[stress-lattice-ward-fit.py](stress-lattice-ward-fit.py) and [its output](stress-lattice-ward-fit.json) preserve the fit comparisons. The robust numerical conclusion is a finite negative normalization shift of order \(-0.113\), obtained independently of \(C_T\). The massless intercept remains extrapolative.

If the physical metric is related by \(h_{\rm phys}=(1+\delta_{\rm metric}/N)h_{\rm lattice}\), the leading stress coefficient obeys

\[
c_{1,\rm physical}=c_{1,\rm lattice}-2\delta_{\rm metric}.
\]

The observed shift is therefore about \(+0.226\) in \(c_1\). It explains much of the earlier lattice discrepancy but does not by itself complete the known-\(c_1\) continuum check or evaluate the auxiliary determinant derivative needed for \(c_2\).
