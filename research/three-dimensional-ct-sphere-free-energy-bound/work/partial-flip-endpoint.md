# Partial-flip endpoint near self-duality

## Status

This is an interrupted analytic continuation of the partial meson-flip SQCD calculation. It records a finite-support endpoint equation and a candidate extremum scaling. The endpoint calculation assumes the symmetric one-cut saddle. The proposed scaling of the F-extremum has not been proved: its missing ingredient is a controlled singular expansion of the F derivative. Work stopped at Owner's resource limit; no numerical scan or independent review was performed.

The supplied setup is a magnetic \(U(N_c)_0\) theory with \(n\) vectorlike pairs, rank fraction \(x=N_c/n=1/2-\epsilon\), and \(n^2/2\) singlets of charge \(2-2r\). The trial domain is \(1/2\leq r<1-x\). The parent derivation establishes a unique physical maximum and supplies

\[
\overline F'_\mathrm{wall}
=-\frac{\pi^2-4}{4}\epsilon+O(\epsilon^3),
\qquad r_\mathrm{wall}=1-x.
\]

These inputs are recorded as parent results, not rederived here.

## Compact coordinate and endpoint equation

Put

\[
a=1-r,\qquad \kappa=a-x=1-x-r>0,
\qquad y=\tanh(\pi\lambda).
\]

The quark-pair potential is

\[
V_r(\lambda)=-\ell(a+i\lambda)-\ell(a-i\lambda),
\]

and conversion of the hyperbolic Vandermonde to an ordinary logarithmic interaction gives the effective one-body potential

\[
U(y)=V_r(\lambda(y))+x\log(1-y^2).
\]

Using \(\ell'(z)=-\pi z\cot(\pi z)\), direct differentiation yields

\[
U'(y)=\frac{2\kappa y}{1-y^2}+B_a(y),
\]

\[
\boxed{
B_a(y)=
\frac{2a\cos^2(\pi a)y
-(\sin(2\pi a)/\pi)\operatorname{artanh}y}
{\sin^2(\pi a)+\cos^2(\pi a)y^2}.
}
\]

For the symmetric one-cut support \([-s,s]\), let \(\eta=\sqrt{1-s^2}\). The standard endpoint normalization condition is

\[
\int_{-s}^{s}\frac{tU'(t)}{\sqrt{s^2-t^2}}\,dt=2\pi x.
\]

Define

\[
J_a(s)=\frac1{2\pi}\int_{-s}^{s}
\frac{tB_a(t)}{\sqrt{s^2-t^2}}\,dt.
\]

The rational Jacobi part integrates explicitly, giving

\[
\boxed{\frac\kappa\eta=a-J_a(s).}
\]

At \(r=1/2\), \(B_a=0\), so \(\eta=2\kappa=2\epsilon\). The exact endpoint is therefore

\[
s=2\sqrt{x(1-x)},\qquad
\Lambda=\frac1\pi\operatorname{artanh}s
=\frac1\pi\log\frac1\epsilon+o(1).
\]

Throughout the near-self-dual trial interval, write \(r=1/2+\sigma\), with \(0\leq\sigma\leq\epsilon\). The explicit formula for \(B_a\) gives a uniform bound of the form

\[
|B_a(y)|\leq C\epsilon\bigl(1+|\operatorname{artanh}y|\bigr).
\]

The logarithmic endpoint singularity is integrable against the arcsine measure, uniformly in \(0<s\leq1\). Hence \(J_a(s)=O(\epsilon)\), and the endpoint equation gives

\[
\eta=2\kappa[1+O(\epsilon)],
\qquad
\Lambda=\frac1\pi\log\frac1\kappa+O(\epsilon),
\]

as \(\epsilon\to0\), uniformly for \(0<\kappa\leq\epsilon\), subject to the one-cut assumption.

## Candidate F-extremum scaling and immediate gap

The supplied critical-wall density is

\[
\rho_\mathrm{crit}(\lambda)
=\frac{\sin(\pi x)}{2x[\cosh(\pi\lambda)+\cos(\pi x)]}.
\]

At \(x=r=1/2\), this becomes \(\operatorname{sech}(\pi\lambda)\). The trial-R insertion at that point is

\[
\partial_rV_r(\lambda)=-2\pi\lambda\tanh(\pi\lambda),
\]

whose tail is \(-2\pi|\lambda|\). Moving inward from the convergence wall by \(\kappa\) produces excess formal full-line mass \(\kappa/x\), while the endpoint lies at \(\Lambda\sim\pi^{-1}\log(1/\kappa)\). This suggests, but does not establish,

\[
\overline F'(x,1-x-\kappa)
-\overline F'(x,1-x)
=2\kappa\log(1/\kappa)+O(\kappa).
\]

If this expansion holds uniformly in the joint limit needed for the stationary point, the supplied wall slope would imply

\[
\boxed{\kappa_*
\sim\frac{\pi^2-4}{8}
\frac\epsilon{\log(1/\epsilon)}.}
\]

The immediate missing step is a controlled comparison between the finite-support equilibrium density and the formal full-line density, strong enough for the unbounded insertion \(\partial_rV_r\). Endpoint location alone does not establish the coefficient \(2\) or a uniform \(O(\kappa)\) remainder. The conjectured stationary-gap formula must not be used as a proved physical result.


## Final batch synthesis

The subsequent [vectorlike charge-interval bound](vectorlike-charge-bound.md) supplies the previously missing sphere lower bound. Combined with the positive Fourier stress estimate, it proves the target on the strict-interior magnetic branch with 1/4 ≤ 1−s ≤ 1/2 and n(1−s) ≥ N. Earlier statements here leaving that middle interval unresolved describe the preceding saddle-only approach. The finite-rank convergence strip N−1 < n(1−s) < N and other infrared prescriptions remain outside the new proof. This update does not validate the explicitly unproved endpoint-optimizer scaling.
