# Direct evaluation of the lattice Ward mass slope

Status, 2026-11-15: direct massless quadrature gives numerical evidence for a negative linear term in the regulator-specific Ward mismatch,
\[
\delta_{\rm metric}(m)=\delta_{\rm metric}(0)+\delta_1m+o(m),
\qquad \delta_1\simeq-0.012.
\]
The calculation evaluates the convergent coefficient in [the mass-derivative reduction](stress-ward-mass.md); it does not fit positive-mass data. The sign is strongly suggested by the observed mesh and reference dependence, but no interval certificate or analytic sign theorem is supplied. The known stress coefficient is not an input. This does not determine the physical critical-vector \(c_2\).

## Continuum pole subtraction

The massless lattice propagator cannot simply be sampled at its infinite zero mode. Instead, decompose it into a periodized continuum pole and a bounded remainder:
\[
C_\alpha(k)=\sum_{\ell\in\mathbb Z^3}
\frac{e^{-\alpha|k+2\pi\ell|^2}}{|k+2\pi\ell|^2},
\qquad G(k)=C_\alpha(k)+R_\alpha(k).
\tag{1}
\]
The corresponding continuum metric vertex is the periodization of
\[
v_\alpha^c(k)=2k_1k_2e^{-\alpha k^2}
\left(\frac1{k^4}+\frac\alpha{k^2}\right).
\]
Writing \(V=V_\alpha^c+S_\alpha\), both \(R_\alpha\) and \(S_\alpha\) are bounded at the origin, though direction-dependent limits remain.

For the unperiodized pole \(c_\alpha(k)=e^{-\alpha k^2}/k^2\), the singular convolution is
\[
\boxed{
(c_\alpha*c_\alpha)(r)
=\frac1{4\pi r}\int_0^{\pi/2}d\theta\,
\operatorname{erfc}\!\left(\sqrt\alpha\,r\cos\frac\theta2\right).}
\tag{2}
\]
Use \(c_\alpha(k)=\int_\alpha^\infty dt\,e^{-tk^2}\), perform the Gaussian momentum integral, and set \(t+s=T\), \(t/T=x\). The lower limit is \(T=\alpha/\min(x,1-x)\); the \(T\) integral gives an incomplete gamma function. Substituting \(x=(1-\cos\theta)/2\) gives (2), whose \(\alpha\to0\) limit is \(1/(8r)\).

Constant-metric covariance fixes the first vertex:
\[
(c_\alpha*v_\alpha^c)(k)
=-k_1k_2\frac{\partial}{\partial r^2}
(c_\alpha*c_\alpha)(r).
\tag{3}
\]
Periodizing (2)–(3) gives the singular parts of both \(H\) and \(J\). FFT convolution handles only the remainder terms:
\[
H=\tfrac12(C_\alpha*C_\alpha)+C_\alpha*R_\alpha
+\tfrac12R_\alpha*R_\alpha,
\]
\[
J=C_\alpha*V_\alpha^c+C_\alpha*S_\alpha
+R_\alpha*V_\alpha^c+R_\alpha*S_\alpha.
\tag{4}
\]

The zero-cell values are fixed by
\[
\int_B C_\alpha=\frac1{4\pi^{3/2}\sqrt\alpha},
\qquad
\int_B G=W=0.2527310098586634828964129477\ldots.
\tag{5}
\]
Here \(W\) is the cubic-lattice Watson integral used in the preceding lattice work. The off-diagonal vertex has zero integral by reflection symmetry. These conditions fix the quadrature cells rather than treating the zero mode as a free numerical parameter.

The implementation sums the 27 images with \(\ell_i=-1,0,1\). The nearest omitted image has radius at least \(3\pi\) in the Brillouin cube. The bound \(\operatorname{erfc}z\leq e^{-z^2}/(\sqrt\pi z)\) makes the image truncation far smaller than the reported mesh variation. Equation (2) uses 48 Gauss–Legendre nodes.

## Local lattice correction

Let \(r=|k|\) and \(S_4=\sum_i k_i^4\). The homogeneous lattice expansions are
\[
G(k)=\frac1{r^2}+\frac{S_4}{12r^4}+O(r^2),
\]
\[
V(k)=\frac{2k_1k_2}{r^4}
+k_1k_2\left[\frac{S_4}{3r^6}
-\frac{k_1^2+k_2^2}{3r^4}\right]+O(r^2).
\tag{6}
\]
Their bubble convolutions give
\[
H(k)=\frac1{16r}+h_0+H_1(k)+O(r^2),
\qquad J(k)=\frac{k_1k_2}{16r^3}+J_1(k)+O(r^2),
\]
\[
\boxed{
H_1(k)=\frac{5S_4-3r^4}{3072r^3},\qquad
J_1(k)=
\frac{k_1k_2[15S_4-20(k_1^2+k_2^2)r^2-9r^4]}
{3072r^5}.}
\tag{7}
\]
The constant \(h_0=0.0060820792915113219283882469201360064\ldots\) is fixed by the convergent Bessel integral in the preceding note.

To derive (7), evaluate \(H_1=G_c*\Delta G\) and \(J_1=G_c*\Delta V+\Delta G*V_c\) with polynomial ultraviolet parts subtracted. Feynman parametrization shifts the loop momentum to \(l+(1-x)k\); Gaussian tensor moments leave beta integrals. For example,
\[
\int_q\frac{q_i^4}{(q^2)^2(q-k)^2}
=\frac{5k_i^4+6k_i^2r^2-3r^4}{256r^3}.
\]
Summing over \(i\) and multiplying by \(1/12\) gives \(H_1\); the analogous degree-six moments give \(J_1\). The homogeneous coefficients are distinct from the analytic hard part \(h_0+O(k^2)\).

For the symmetrized Ward integrand, put \(n=k/r\), \(t=n_1^2+n_2^2\), and \(p=n_1^2n_2^2\). The continuum reference including \(h_0\) leaves
\[
\mathcal I_1-\mathcal I_1^c
=\frac{\mathcal P(n)}{r^2}+O(r^{-1}),
\]
\[
\mathcal P(n)=\frac8{3\pi}
\left(432p^2-432pt^2+609pt-304p
+27t^3-43t^2+21t\right),
\qquad
\langle\mathcal P\rangle_{S^2}=\frac{32}{105\pi}.
\tag{8}
\]
Consequently, subtracting \(\mathcal P(n)w(r)/r^2\) and adding
\[
\frac{16}{105\pi^3}\int_0^\infty w(r)\,dr
\tag{9}
\]
preserves the integral. The implementation uses \(w(r)=(1-r^2/R_{\rm loc}^2)^4_+\), whose radial integral is \(128R_{\rm loc}/315\).

The continuum cutoff is constant near the origin: \(\chi=1\) for \(r\leq R/2\), followed by \(\chi=(1-u^2)^4\), \(u=(r-R/2)/(R/2)\), on the transition interval. This avoids the large additional \(r^{-2}\) term generated by a cutoff with a nonzero quadratic Taylor coefficient at the origin. The exact continuum add-back remains
\[
-\frac{128}{15\pi^3}\int_0^R
\frac{\chi'(r)\,dr}{r(1+16h_0r)^2}.
\tag{10}
\]

## Numerical result

The [calculation](stress-ward-mass-evaluation.py) uses the same lattice symbol and shear vertex as the earlier direct Ward computation. No positive mass is introduced. With \(\alpha=1/2\), \(R=1\), and \(R_{\rm loc}=1/2\), it gives:

| Mesh | Direct estimate of \(\delta_1\) |
| --- | --- |
| \(32^3\) | \(-0.00244616970443\) |
| \(48^3\) | \(-0.0100220265389\) |
| \(64^3\) | \(-0.0114345905457\) |
| \(96^3\) | \(-0.0120634982857\) |
| \(128^3\) | \(-0.0121632254087\) |

Changing the pole subtraction and both radii to \(\alpha=1\), \(R=1.25\), \(R_{\rm loc}=0.4\) gives:

| Mesh | Alternative subtraction estimate |
| --- | --- |
| \(96^3\) | \(-0.0117869297197\) |
| \(128^3\) | \(-0.0120311671042\) |

The difference from the baseline result at the same mesh decreases from about \(2.8\times10^{-4}\) to \(1.3\times10^{-4}\), still larger than the final baseline mesh step. The tables record floating-point output, not error bars. The reliable numerical conclusion is the scale and apparent negative sign, approximately \(-1.2\times10^{-2}\).

The value
\[
-2h_0=-0.0121641585830226438567764938402720\ldots
\tag{11}
\]
is strikingly close to the \(128^3\) baseline result. **The identity \(\delta_1=-2h_0\) is conjectural.** The observed reference dependence is much larger than their difference, so the numerical agreement does not establish it.

Reproduction from the repository root:

    uv run --with numpy --with scipy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-ward-mass-evaluation.py --meshes 32,48,64,96,128
    uv run --with numpy --with scipy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-ward-mass-evaluation.py --meshes 96,128 --alpha 1 --radius 1.25 --local-radius .4

## Analytic continuation

An exact weighted-bubble identity provides a possible route to (11). Define
\[
C_i(k)=\int_q\cos q_i\,G(q)G(k-q).
\]
Reflection and interchange of the propagators give
\[
J_{12}(k)=-\tan\frac{k_2}{2}\,\partial_1C_2(k)
=-\tan\frac{k_1}{2}\,\partial_2C_1(k).
\tag{12}
\]
For example, \(V(q)=-\sin q_2\,\partial_1G(q)\). In the convolution write \(\sin(k_2-q_2)=\sin k_2\cos q_2-\cos k_2\sin q_2\); interchange symmetry gives \((G*(\sin q_2\,G))(k)=\tan(k_2/2)C_2(k)\), proving (12).

The lattice identity \((6-2\sum_i\cos q_i)G(q)=1\) also gives
\[
\sum_iC_i=6H-\frac W2.
\]
Thus \(L_i=C_i-(1+\cos k_i)H\) obeys
\[
\boxed{\sum_iL_i=\frac12\left(\frac HG-W\right).}
\tag{13}
\]
These formulas replace the metric vertex by derivatives of three weighted scalar bubbles and expose a possible integration-by-parts cancellation. The reduction of the complete slope integral to (11) has not been performed.

The direct massless evidence makes an even-power-only extrapolation an unsupported default. It does not certify the original Ward mismatch's massless intercept, complete the interacting stress calibration, or prove (11).
