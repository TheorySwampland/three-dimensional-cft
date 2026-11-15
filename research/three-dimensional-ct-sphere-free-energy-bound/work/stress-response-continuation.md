# Critical saddle in the flat spectral response

Status, 2026-11-15: an exact scalar-coincidence Hessian and an order-of-limits argument remove the residual geometry-dependent critical saddle from the flat auxiliary-determinant response after the common scalar mass subtraction. The same statement holds for its spectral-power derivative. This resolves one matching dependency in the pillow calculation; the auxiliary determinant response, the wavefunction prescription, and the full next stress coefficient remain unevaluated.

## Continuum prescription

Use the TT source and conformal scalar operator of [the metric prescription](stress-metric-prescription.md), with external momentum \(q=(0,0,Q)\), \(Q>0\). Introduce an infrared mass \(m>0\), retain a finite quartic coupling \(u\), and use one covariant ultraviolet regulator at scale \(\Lambda\). The order of limits here is

\[
m\longrightarrow0\quad\text{at fixed }Q,u,\Lambda,
\qquad \Lambda\longrightarrow\infty,
\qquad Q/u\longrightarrow0.
\tag{1}
\]

The last two limits are taken after local subtraction. This does not justify exchanging the massless limit with zero-external-momentum differentiation in the lattice Ward calculation, or dropping a saddle term at finite volume.

For the spectral family, distinguish its parameter \(s\) from a scalar auxiliary source \(\sigma\):

\[
G_s=\mu^{-2s}L_{g,m}^{-1+s},\qquad
P_s=G_s^{-1},\qquad
G_{s,\sigma}=(P_s+\sigma)^{-1}.
\tag{2}
\]

Thus \(\sigma\) is added to the inverse fractional kinetic operator, as in [the critical linear-counterterm calculation](stress-critical-linear.md); it is not inserted inside \(L\) before taking a power. Only the metric dependence in \(G_s\) is a spectral power. This family is a computational device, not a proposed family of local CFTs at \(s\ne0\).

## Exact coincidence Hessian

Write \(w_s''(Q)=[\operatorname{Tr}G_s]''/V\), with the momentum-conserving volume stripped and local momentum polynomials subtracted. All saddle Hessians below denote this nonlocal projection. At \(s=0\), the massive scalar stress polarization already used in [the Fourier-grid note](stress-auxiliary-flat-grid.md) is

\[
\Pi(m,Q)=
\frac{m(5m^2+3Q^2/4)}{96\pi}
+\frac{(m^2+Q^2/4)^2}{16\pi Q}
\arctan\frac Q{2m}.
\]

Since \(F_s''=-\Pi\) and \(\partial_{m^2}F_s=\operatorname{Tr}G/2\), differentiation gives

\[
\boxed{
w_0''(m,Q)=
-\frac{2Qm+(Q^2+4m^2)\arctan(Q/(2m))}{16\pi Q}.}
\tag{3}
\]

In particular,

\[
w_0''(m,Q)=-\frac Q{32}-\frac{m^2}{8Q}
+\frac{m^3}{3\pi Q^2}+O(m^4),
\qquad
w_0''(0,Q)=-\frac Q{32}.
\tag{4}
\]

There is no infrared divergence in this nonzero-momentum coincidence response. This is different from the zero-momentum scalar susceptibility below.

This qualification matters. In dimensional regularization the scalar determinant also has the explicit seagull polynomial \(S(m,Q)=m^3/(6\pi)+mQ^2/(64\pi)\), so its full Hessian is \(S-\Pi\). The full coincidence Hessian consequently contains

\[
w_{0,\mathrm{full}}''=w_0''+\frac m{2\pi}+\frac{Q^2}{64\pi m}.
\]

The last term diverges as \(m\to0\). It is local in the metric momentum and must not be confused with the finite nonlocal response (4). The full saddle has a corresponding local \(Q^2/8\) limit. Neither a claim that the full off-shell saddle vanishes nor a prescription discarding these terms before differentiation is being made.

The entire massless spectral family follows from the trace-power Hessian in [the scalar pillow residual](stress-pillow-residual.md), with its power replaced by \(s-1\):

\[
\boxed{
w_s''(0,Q)=
\frac{\Gamma(-\frac12-s)\Gamma(\frac32+s)^2}
{(4\pi)^{3/2}\Gamma(1-s)\Gamma(3+2s)}
\,Q\left(\frac Q\mu\right)^{2s}.}
\tag{5}
\]

The equation is a meromorphic spectral identity near \(s=0\), with the same local subtraction as the trace-power calculation. It is not a continuation in spacetime dimension. The logarithmic derivative of its Gamma coefficient is \(-1-2\log2\), so

\[
\boxed{
\left.\partial_s w_s''(0,Q)\right|_{s=0}
=-\frac Q{32}\left[2\log\frac Q{2\mu}-1\right].}
\tag{6}
\]

Equations (3), (5), and (6) give explicit metric-coincidence inputs for the critical subtraction, without a lattice fit.

## Divergent scalar susceptibility

At fixed \(m>0\), the response to a constant auxiliary source in (2) is governed by

\[
I_s(m)=\int_kG_s(k)^2
=\frac{\mu^{-4s}}{(4\pi)^{3/2}}
\frac{\Gamma(\frac12-2s)}{\Gamma(2-2s)}m^{-1+4s}.
\tag{7}
\]

Ultraviolet regulator corrections to (7) stay bounded as \(m\to0\). For real \(s\) in a sufficiently small neighborhood of zero, the displayed infrared term diverges. At zero,

\[
I_0(m)=\frac1{8\pi m},\qquad
\left.\partial_s\log I_s(m)\right|_0
=4\log\frac{2m}\mu+2.
\tag{8}
\]

The first TT saddle response vanishes. Projecting the second gap equation onto its nonlocal momentum dependence gives

\[
\sigma_{0,s}''(Q)=\frac{w_s''(m,Q)}{I_s(m)+1/u}.
\tag{9}
\]

Combining (3) and (8) yields the explicit ordinary-kernel behavior

\[
\sigma_{0,0}''(Q)=-\frac{\pi mQ}{4}+O(m^2),
\tag{10}
\]

and differentiating the leading term of (9) in \(s\) gives

\[
\left.\partial_s\sigma_{0,s}''\right|_0
=-\frac{\pi mQ}{4}
\left[2\log\frac Q{2\mu}-4\log\frac{2m}\mu-3\right]
+o(m\log m).
\tag{11}
\]

Both nonlocal quantities vanish. Their local seagull terms were separated above. Nevertheless this fact alone is insufficient to discard a saddle contribution to the nonlocal response: it can multiply a divergent tadpole. The common subtraction is essential.

## Matched residual

Keep all kernels at the same finite \(u,\Lambda,m\), and set

\[
H_{s,m}=\frac12G_{s,m}*G_{s,m}+\frac1{2u},\qquad
D_{s,m}=H_{s,m}^{-1},\qquad
K_{s,m}=G_{s,m}*D_{s,m}.
\]

Let the critical linear counterterm be fixed in the massless infinite-volume theory with this same ultraviolet regulator:

\[
\rho_{1,s}=\int_k
\bigl[K_{s,0}(k)-K_{s,0}(0)\bigr]G_{s,0}(k)^2.
\tag{12}
\]

Its continuum finite-\(u\) value and derivative were evaluated in [the critical subtraction note](stress-critical-linear.md). For this argument, the defining equation (12) is more important than its closed form.

The generalization of that note's finite-volume coefficient is

\[
K_{{\rm crit},s}
=\frac{
\int_kK_{s,m}(k)G_{s,m}(k)^2+K_{s,m}(0)/u-\rho_{1,s}
}{I_s(m)+1/u}.
\]

After the direct scalar mass insertion has been subtracted, the remaining saddle contribution to the nonlocal auxiliary free-energy Hessian is therefore

\[
\Delta_s''(m,Q)
=-\frac12\bigl(K_{{\rm crit},s}-K_{s,m}(0)\bigr)w_s''(m,Q)
=-\frac{w_s''(m,Q)}{2[I_s(m)+1/u]}\,R_s(m),
\tag{13}
\]

where

\[
R_s(m)=\int_k
\bigl[K_{s,m}(k)-K_{s,m}(0)\bigr]G_{s,m}(k)^2-\rho_{1,s}.
\tag{14}
\]

The numerator tends to zero, rather than supplying a compensating \(1/m\) pole. At a fixed ultraviolet regulator this follows by dominated convergence. One useful infrared estimate, uniform for real \(|s|\leq\epsilon<1/12\), is

\[
|K_{s,m}(p)-K_{s,m}(0)|
\leq C |p|^{2-2\epsilon}(1+|\log|p||),
\qquad 0<|p|<p_0,
\tag{15}
\]

with a similar estimate containing extra logarithms after one \(s\) derivative. To obtain it, split the convolution into internal momenta smaller and larger than \(2|p|\). In the first region use \(G_{s,m}(k)\lesssim (m+|k|)^{-2+2s}\) and \(D_{s,m}(k)\lesssim(m+|k|)^{1-4s}\); in the second region use the symmetric second difference of the rotationally invariant convolution. The large-region radial integral is logarithmic at \(s=0\), giving the logarithm shown in (15). Smooth ultraviolet terms give an additional \(O(p^2)\) term already covered there. The massive bound for \(|p|<m\) is stronger and is bounded by the same right-hand side.

Multiplication by \(G_{s,m}(p)^2\) and the radial measure bounds the small-momentum integral by a constant times \(p^{-6\epsilon}(1+|\log p|)^jdp\), which is integrable. The same reasoning applies to the first spectral derivative. Consequently \(R_s(m)\to0\) and \(\partial_sR_s(m)\to0\) uniformly on a smaller interval around zero. Using (7), (13), and the bounded nonlocal limit (5) gives

\[
\boxed{
\lim_{m\to0}\Delta_0''(m,Q)=0,
\qquad
\lim_{m\to0}\left.\partial_s\Delta_s''(m,Q)\right|_0=0.}
\tag{16}
\]

Even a bounded numerator would suffice: the suppression is \(m^{1-4s}\), and the spectral derivative only adds logarithms. Since \(K_{{\rm crit},s}-K_{s,m}(0)\) is independent of the external metric momentum, the separately retained local seagull polynomials remain local under this multiplication. Fixing the mass subtraction at its strictly massless value instead of \(K_{s,m}(0)\) changes the nonlocal expression (13) by a term that also vanishes at fixed \(u,\Lambda\), since \(K_{s,m}(0)\to K_{s,0}(0)\).

## Consequence and remaining calculation

Equation (16) allows the nonzero-momentum flat calculation of the consistently subtracted \(\partial_s\mathcal F_1''(0)\) to omit the *residual* geometry-dependent saddle after the scalar mass insertion and the critical linear counterterm have been matched. It does not authorize omitting either subtraction before the limit. In particular, the finite-volume weighted coefficient \(\operatorname{Tr}(KG^2)/\operatorname{Tr}G^2\) used by the old FFT prototype is not interchangeable with the massless critical coefficient.

The direct auxiliary determinant still requires the full first and second metric variations of \(H_s\), including the finite-\(u\) local term, followed by its wavefunction subtraction. The latter changes the spectral derivative by a multiple of \(\operatorname{Tr}\log L\), as explained in [the pillow residual](stress-pillow-residual.md); (16) does not remove it. The tetrahedron, prism matching, and full \(c_2\) are also unaffected by this isolated saddle result.

The symbolic identities in (3), (6), (8), and the leading behavior (10) are reproduced by:

```sh
uv run --with sympy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-response-continuation.py
```

The derivation is a new partial result awaiting independent review. It supplies no finite-rank remainder estimate and no proof of the universal sphere bound.
