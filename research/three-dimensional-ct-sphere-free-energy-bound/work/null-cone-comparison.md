# Null cone comparison and stress normalization

Status, 2026-11-15: the regular null-cone route left open by the spacelike cap obstruction has a precise limitation. Smooth null cuts retain the same sphere constant and have no shape Hessian along the cone. Their SSA lattice cancels that constant. Approaching the cone within a uniformly controlled quadratic shape expansion suppresses the stress response as well. Adding a distant region produces mutual-information inequalities, but the leading stress exchange has a coefficient independent of \(C_T\), calculated below. Singular contact limits and higher connected data remain possible routes; these results do not exclude all null constructions or settle the universal bound.

## Matched entropy and regular cut

As in the other entropic notes, assume an entropy prescription whose circular finite term has been matched to the full sphere observable, including its global sector normalization. This assumption favors the proposed proof route; it is not silently inferred for every gauge-theory algebra.

In Minkowski space take the future cone from \((-R,\boldsymbol0)\). A regular cut is

\[
X_\gamma(\theta)=
\bigl(\gamma(\theta)-R,\,
\gamma(\theta)\cos\theta,\,
\gamma(\theta)\sin\theta\bigr),
\qquad \gamma(\theta)>0.
\tag{1}
\]

The induced line element is \(ds^2=\gamma(\theta)^2d\theta^2\): radial and time derivatives cancel. The cut is a spacelike circle even when \(\gamma\) varies.

The null Markov theorem and the odd-dimensional entropy classification in [Casini–Testé–Torroba, arXiv:1802.04278v3](https://arxiv.org/html/1802.04278v3), sections 2 and 3.2.1, imply in three dimensions

\[
S_\epsilon[\gamma]
=\frac{\alpha}{\epsilon}\int_0^{2\pi}\gamma(\theta)d\theta-F+o(1)
\tag{2}
\]

for a fixed smooth positive cut, with the common local regulator understood. There is no nonconstant cutoff-independent shape functional on this regular null-cone family. In particular its finite part is \(-F\), not a multiple of the local stress coefficient.

Let \(A_\gamma\) denote the corresponding cone region. For two regular cuts, their lattice operations are described ray by ray by

\[
\gamma_{\cap}=\min(\gamma_1,\gamma_2),
\qquad
\gamma_{\cup}=\max(\gamma_1,\gamma_2).
\tag{3}
\]

Matched smoothing handles nondifferentiable crossing points. The perimeter terms cancel pointwise, and the finite constants cancel as \(1+1-1-1=0\). The SSA combination is exactly Markovian.

There is also a geometric reason that repeated smooth operations cannot insert a new coefficient of \(F\). A finite collection with \(\gamma_j\geq r_*>0\) contains a common cone neighborhood of the tip. Every finite minimum and maximum remains positive on the complete angular circle and has the same disk topology. Any sum of its SSA cells still has zero sphere-constant coefficient. This extends the weak-round-disk cancellation in [the cap note](free-scalar-cap.md) to finite-amplitude regular cuts of a common cone.

## Quadratic approach to the null family

There is a quantitative check on combining Markov saturation with the disk stress Hessian. Write small normal deformations of the round circle as

\[
r/R=1+\varepsilon f_s(\theta),\qquad
t/R=\varepsilon f_t(\theta),
\]

\[
f_a(\theta)=\frac1{\sqrt\pi}
\sum_{\ell\geq2}
\left[a_{\ell,a,c}\cos(\ell\theta)
+a_{\ell,a,s}\sin(\ell\theta)\right].
\]

The omitted zero and first harmonics are the conformal zero modes. The Lorentzian normal metric in the entanglement-density formula of [Faulkner–Leigh–Parrikar, arXiv:1511.05179v2](https://arxiv.org/html/1511.05179v2), equation (63) and its spherical conformal image, gives

\[
\boxed{
F_{\rm ent}[f_s,f_t]
=F+\frac{\pi^3C_T}{24}\varepsilon^2
\sum_{\ell\geq2}\ell(\ell^2-1)
\left[
a_{\ell,s,c}^2+a_{\ell,s,s}^2
-a_{\ell,t,c}^2-a_{\ell,t,s}^2
\right]+O(\varepsilon^3).}
\tag{4}
\]

The spatial normalization is the one used in the problem's original entanglement source. The relative minus sign follows from the timelike normal; no positivity of a timelike shape variation is being assumed.

On the cone, \(f_t=f_s\), so (4) vanishes, in agreement with the exact finite-amplitude statement (2). More generally set \(f_t=(1-\delta)f_s\), \(0\leq\delta\leq1\), and define

\[
\|f_s\|_{\mathcal H}^2=
\sum_{\ell\geq2}\ell(\ell^2-1)
(a_{\ell,s,c}^2+a_{\ell,s,s}^2).
\]

Then the quadratic shape excess is

\[
\boxed{
\Delta F^{(2)}
=\frac{\pi^3C_T}{24}\varepsilon^2
(2\delta-\delta^2)\|f_s\|_{\mathcal H}^2.}
\tag{5}
\]

For a family with bounded \(\varepsilon^2\|f_s\|_{\mathcal H}^2\), this stress signal tends to zero with \(\delta\). Keeping a nonzero quadratic signal while taking \(\delta\to0\) requires an unbounded shape norm, for instance growing Fourier frequency. Such a limit needs its own uniform control of the higher shape terms and local regulator scales. It cannot be justified solely by quoting the fixed-profile Hessian. Equation (5) is a diagnostic of that loss of control, not a no-go theorem for a carefully analyzed singular limit.

## What the leading stress exchange measures

Adding another separated region \(B\) gives the mutual-information superadditivity inequalities studied by [Casini–Testé–Torroba, arXiv:2103.15847v2](https://arxiv.org/html/2103.15847v2). The source derives their primary-exchange coefficients and Lorentz characters. Here is their explicit specialization to the stress tensor in the target convention.

Normalize a primary by dividing by the square root of its two-point coefficient. Its leading two-replica exchange in the mutual information is unchanged by that normalization: the inverse norms in the twist coefficients cancel the two propagator norms. For \(T\), this removes \(C_T\). For two spatial spheres,

\[
I_T(A:B)
=5c(3)\left(\frac{R_AR_B}{L^2}\right)^6
+\text{higher terms in this channel},
\]

\[
c(\Delta)=
\frac{\sqrt\pi\,\Gamma(1+2\Delta)}
{4\Gamma(3/2+2\Delta)},
\qquad c(3)=\frac{512}{3003}.
\]

Consequently

\[
\boxed{
I_T(A:B)=\frac{2560}{3003}
\left(\frac{R_AR_B}{L^2}\right)^6+\cdots.}
\tag{6}
\]

This is the isolated contribution of one stress multiplet. It need not be the leading term of the total mutual information: lower-dimension primaries and their descendants may dominate or contribute at the same displayed order. Multiple independent stress tensors contribute according to their multiplicity, not according to the sum of their two-point normalizations.

For relatively boosted spheres, let

\[
z=2(n_1\cdot l)(n_2\cdot l)-n_1\cdot n_2\geq1,
\]

using the timelike orientation vectors \(n_1,n_2\) and separation direction \(l\) of the source. Its equation (4.56) specializes to

\[
I_T\sim\frac{512}{3003}
\left(\frac{R_AR_B}{L^2}\right)^6
(16z^4-12z^2+1).
\tag{7}
\]

The infinitesimal null-superadditivity operator acts on a monomial \(z^k\), at \(d=\Delta=3\), by

\[
\mathcal L z^k=(6+k)(5-k)z^k+k(k-1)z^{k-2}.
\]

Thus this stress channel gives

\[
\boxed{
\mathcal L(16z^4-12z^2+1)
=160z^4-96z^2+6\geq70>0
\qquad(z\geq1).}
\tag{8}
\]

The inequality has strict stress-channel slack, but its magnitude contains neither \(C_T\) nor \(F\). It cannot by itself recover their ratio. Stress conservation does not turn this leading channel into a scalar-saturating absolute normalization estimate. Higher connected twist/stress data can depend on \(C_T\); they are not fixed by (6)–(8).

## Remaining singular problem

The regularity requirement \(\gamma>0\) matters. A sequence whose minimum radius tends to zero can produce a pinched cut outside the smooth disk class. At every regulated member of the regular sequence, the constant in (2) still appears once and the Markov combination still cancels it.

If a proposed limit instead assigns separate sphere constants to several limiting components, it must calculate the contact or fusion contribution at the tip, with the order of the null, pinch, and ultraviolet limits specified. Dropping this junction datum changes the limiting entropy. The pinching discontinuity between interacting and free theories discussed in the original problem source does not supply its absolute sphere normalization or a stress-dependent bound.

The useful remaining opportunity is therefore a singular null sewing construction with a controlled contact amplitude, or an inequality involving higher connected data that relates (4) to the finite normalization. Regular null Markov saturation, its uniformly perturbative neighborhood, and the isolated leading stress exchange do not provide that bridge. This restriction leaves the original universal CFT proposition unresolved.
