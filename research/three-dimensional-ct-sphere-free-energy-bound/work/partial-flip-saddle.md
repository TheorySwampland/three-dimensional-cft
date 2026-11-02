# Saddle of the two-block partial flip

## Result and scope

Consider the symmetry-preserving two-block partial flip of three-dimensional \(\mathcal N=2\), \(U(N)_0\) SQCD, with \(n\) fundamental/antifundamental pairs and \(n^2/2\) singlets. Put \(x=N/n\). In the convergent magnetic frame, for every fixed \(0<x<1/2\), the leading Veneziano free energy has a unique maximum at

\[
\boxed{\frac12<r_*(x)<\min\left(\frac34,1-x\right).}
\]

Thus all magnetic elementary chiral charges lie in the positive interval

\[
R(q)=R(\widetilde q)=r_*\in(1/2,3/4),
\qquad R(Y)=2-2r_*\in(1/2,1).
\]

The result includes the nontrivial middle range \(1/4<x<1/2\), where the convergence boundary occurs before \(r=3/4\). The proof combines strict concavity, a positive derivative at \(r=1/2\), and an explicit negative derivative at that boundary. It establishes a physical extremization branch within the usual localization and Veneziano equilibrium framework, rather than assigning a convenient trial charge. It does not prove the desired \(F/C_T\) inequality for this family by itself, nor establish SCFT existence independently of that framework.

In the dual electric frame with rank fraction \(1-x>1/2\), the corresponding quark charge is \(1-r_*<1/2\), and the electric flip fields have charge \(2r_*>1\). Two electric monopoles must be retained as decoupled free chirals. Their naive electric trial charges must not be inserted into a divergent electric localization integral. The magnetic treatment and its global normalization are explained below; the companion duality analysis supplies the full operator interpretation.

The derivation has not undergone separate independent review, and no literature novelty claim is made.

## Full matrix integral

For general flip fraction \(f=1/k\), split the flavors into \(k\) equal blocks and flip the diagonal meson blocks. Their number is \(fn^2\). The block permutation symmetry, charge conjugation, and the retained non-Abelian flavor symmetries leave the common axial charge \(r\) as the symmetry-preserving trial parameter. Charge conjugation sets topological mixing to zero. The singlet charge is \(r_X=2-2r\).

Write

\[
f_{\rm ch}(r)=-\ell(1-r),\qquad
\ell'(z)=-\pi z\cot(\pi z),
\]

\[
V_r(\lambda)=-\ell(1-r+i\lambda)-\ell(1-r-i\lambda).
\]

The full connected \(U(N)\) sphere amplitude is

\[
Z_{N,n,f}(r)=
\frac{\exp[fn^2\ell(2r-1)]}{N!}
\int_{\mathbb R^N}\prod_i d\lambda_i\,
\prod_{i<j}4\sinh^2\!\bigl(\pi(\lambda_i-\lambda_j)\bigr)
\exp\!\left[-n\sum_iV_r(\lambda_i)\right].
\]

The measure is positive in its convergent real domain. No Weyl factor, Cartan normalization, or topological factor is divided out. The reflection identity \(f_{\rm ch}(2-r)=-f_{\rm ch}(r)\) gives

\[
F_{N,n,f}(r)=F_{\rm SQCD}(N,n;r)
+fn^2f_{\rm ch}(2-2r)
=F_{\rm SQCD}(N,n;r)-fn^2f_{\rm ch}(2r).
\]

The localization and extremization conventions follow [Jafferis, arXiv:1012.3210](https://arxiv.org/abs/1012.3210). For SQCD, [Safdi–Klebanov–Lee, arXiv:1212.4502v3](https://arxiv.org/html/1212.4502v3), Sections 2 and A, discuss the positive matrix integral, Veneziano saddle, convergence restriction, and the need to treat accidental monopole symmetries in a convergent magnetic description. The partial-flip conclusions here are derived below.

An eigenvalue escaping to infinity gives the finite-rank convergence condition

\[
n(1-r)>N-1.
\]

Its leading boundary is \(r=1-x\). All subsets of escaping eigenvalues are controlled by the same condition: for \(m\) eigenvalues moving together, the vector attraction at infinity is at most that for a single escaping eigenvalue per particle. In the strict large-rank interior used below, convergence has an \(O(n)\) margin.

## Equilibrium equation

Normalize the eigenvalue density by \(\int\rho=1\). The leading functional is

\[
\mathcal F_{x,f}(r)=
\inf_\rho\left\{
x\int V_r(\lambda)\rho(\lambda)d\lambda
-x^2\iint\rho(\lambda)\rho(\mu)
\log\left|2\sinh\pi(\lambda-\mu)\right|d\lambda d\mu
\right\}
+f f_{\rm ch}(2-2r).
\]

Here \(F/n^2\to\mathcal F\). The finite integral above fixes all additive constants in this functional. The Weyl factorial contributes below order \(n^2\); it is retained in the exact amplitude.

Put \(y=1-r\). The saddle equation is

\[
\boxed{
\frac{y\sinh(2\pi\lambda)-\lambda\sin(2\pi y)}
{\cosh(2\pi\lambda)-\cos(2\pi y)}
=x\,\operatorname{PV}\!\int\rho(\mu)
\coth\pi(\lambda-\mu)d\mu.}
\]

It follows from \(V_r'=2\pi x\operatorname{PV}\int\rho\coth\). The charge derivative is

\[
\partial_rV_r(\lambda)=
-2\pi\frac{y\sin(2\pi y)+\lambda\sinh(2\pi\lambda)}
{\cosh(2\pi\lambda)-\cos(2\pi y)}.
\]

This is strictly negative for \(0<y\leq1/2\). By the envelope theorem,

\[
\partial_r\mathcal F_{x,f}
=x\int\rho\,\partial_rV_r
-2f f_{\rm ch}'(2-2r).
\]

These formulas give the saddle and the actual R-charge stationarity condition together; minimizing the density at a fixed arbitrary \(r\) is not enough.

## Strict concavity

The harmonic function

\[
h(y,\lambda)=\operatorname{Re}\ell''(y+i\lambda)
\]

is nonnegative on \(0\leq y\leq1/2\). Its boundary values are

\[
h(0,\lambda)=0,
\qquad
h(1/2,\lambda)=\frac{\pi^2}{2}\operatorname{sech}^2(\pi\lambda)>0.
\]

There are no poles inside this strip; the apparent singularity at zero is removable. The real part tends to zero at imaginary infinity, uniformly across the strip. The harmonic maximum principle therefore gives \(h>0\) in the open strip. Consequently

\[
\partial_r^2V_r(\lambda)=-2h(1-r,\lambda)<0,
\qquad
\partial_\lambda^2V_r(\lambda)=2h(1-r,\lambda)>0
\]

for \(1/2<r<1\).

At finite rank and inside the convergence domain,

\[
F_{\rm SQCD}''(r)=
n\left\langle\sum_i\partial_r^2V_r(\lambda_i)\right\rangle
-\operatorname{Var}\!\left(n\sum_i\partial_rV_r(\lambda_i)\right)<0.
\]

Also \(f_{\rm ch}''(s)<0\) for \(s\in(1/2,1)\). The singlet term therefore preserves strict concavity on \(1/2<r<3/4\). At leading rank its curvature alone is strictly negative on every compact subinterval. Thus there can be at most one symmetry-preserving maximum in the interval of interest.

## Positive derivative at one half

Specialize now to \(f=1/2\). At \(r=1/2\), the variable \(z=\tanh\pi\lambda\) turns the gauge measure into a Jacobi ensemble with weight

\[
(1-z^2)^{n/2-N},\qquad -1<z<1.
\]

For \(0<x<1/2\), its normalized equilibrium density is

\[
\rho_z(z)=\frac{\sqrt{A^2-z^2}}{2\pi x(1-z^2)},
\qquad |z|\leq A,\qquad A^2=4x(1-x).
\]

For example, this follows from the resolvent

\[
G(z)=\frac{a z-(a+1)\sqrt{z^2-A^2}}{1-z^2},
\qquad a=\frac{1-2x}{2x}.
\]

Cancellation of its apparent poles at \(z=\pm1\) fixes \(A\), and \(G(z)\sim1/z\) fixes normalization.

The singlet derivative is \(-f_{\rm ch}'(1)=1\), so

\[
\partial_r\mathcal F_{x,1/2}(1/2)=1-J(x),
\]

\[
J(x)=\frac1\pi\int_{-A}^{A}
\frac{z\operatorname{arctanh}z\sqrt{A^2-z^2}}{1-z^2}dz.
\]

The integrand is nonnegative and increases with \(A\), including the growing integration interval. Since \(A\) increases to one as \(x\uparrow1/2\),

\[
J(x)<J(1/2)=\frac1\pi\int_{-1}^1
\frac{z\operatorname{arctanh}z}{\sqrt{1-z^2}}dz=1.
\]

The last integral is an immediate integration by parts. Therefore

\[
\boxed{\partial_r\mathcal F_{x,1/2}(1/2)>0
\qquad(0<x<1/2).}
\]

## Critical density at the convergence boundary

For \(1/4\leq x<1/2\), the boundary \(r=1-x\) occurs at or before \(3/4\), so its derivative must be controlled explicitly.

At that boundary \(y=x\), the equilibrium has full real support and density

\[
\boxed{\rho_x^{\rm crit}(\lambda)=
\frac{\sin(\pi x)}{2x[\cosh(\pi\lambda)+\cos(\pi x)]}.}
\]

Here is a direct derivation. With the Fourier convention \(\widehat f(\omega)=\int e^{i\omega\lambda}f(\lambda)d\lambda\), harmonic extension across the strip gives

\[
\widehat{\partial_\lambda^2V_r}(\omega)
=\frac{\pi\omega\sinh(y\omega)}{\sinh^2(\omega/2)}.
\]

The distributional transform of \(\operatorname{PV}\coth\pi\lambda\) is \(i\coth(\omega/2)\). Fourier transforming the derivative of the saddle equation therefore yields

\[
\widehat\rho(\omega)=\frac{\sinh(y\omega)}{x\sinh\omega}.
\]

Normalization at zero requires \(y=x\). Inverting this transform gives the displayed positive density. At \(x=1/2\) it reduces to \(\operatorname{sech}\pi\lambda\).

The solution has a finite first moment and solves the variational equation on its whole support. Uniqueness follows from positivity of the Fourier transform \(\pi\coth(\omega/2)/\omega\) of the interaction kernel \(-\log|2\sinh\pi\lambda|\), acting on zero-mass density variations. It is the critical limit of the confining equilibrium as \(r\uparrow1-x\). Equivalently, after \(z=\tanh\pi\lambda\), this limit removes a nonnegative endpoint logarithmic potential from a compact-interval logarithmic gas; the critical density has only integrable square-root endpoint singularities. The logarithmic observable \(\partial_rV\) remains integrable, giving the one-sided free-energy derivative below.

## Negative derivative at the boundary

Define

\[
W_y(\lambda)=-\partial_rV_r(\lambda)
=2\operatorname{Re}\left[\pi(y+i\lambda)\cot\pi(y+i\lambda)\right],
\]

\[
\mathcal J(x)=x\int\rho_x^{\rm crit}(\lambda)W_x(\lambda)d\lambda.
\]

The boundary derivative is

\[
\partial_r\mathcal F_{x,1/2}(1-x)
=-\mathcal J(x)-f_{\rm ch}'(2x).
\]

Two elementary identities evaluate its sign. First, strip Poisson extension for the harmonic function \(W\), using \(W_{-y}=W_y\), gives

\[
\mathcal J(x)+\mathcal J(1-x)
=W_{2x-1}(0)=-2f_{\rm ch}'(2x).
\]

To see the kernels explicitly, on a strip of width one they are

\[
K_{\rm top}(\lambda)=
\frac{\sin\pi x}{2(\cosh\pi\lambda+\cos\pi x)}
=x\rho_x^{\rm crit}(\lambda),
\]

\[
K_{\rm bottom}(\lambda)=
\frac{\sin\pi x}{2(\cosh\pi\lambda-\cos\pi x)}
=(1-x)\rho_{1-x}^{\rm crit}(\lambda).
\]

Apply them to \(W_{s+x-1}(\lambda)\) at strip height \(s=x\). The auxiliary expression \(\mathcal J(1-x)\) here is just the displayed positive-kernel integral; no claim about a physical high-rank saddle is needed.

Second, put \(\alpha=\pi x\), \(c=\cos\alpha\), \(s=\sin\alpha\), and \(M=\pi-2\alpha\). Direct substitution, followed by integration by parts in \(u=\pi\lambda\), yields

\[
\mathcal J(x)-\mathcal J(1-x)
=\frac{c}{2\pi s}
\left[\pi^2-\frac{M^2(1-2c^2)}{c^2}\right].
\]

For completeness, the integrals needed for this reduction are

\[
\int_{\mathbb R}\frac{du}{\cosh^2u-c^2}
=\frac{M}{sc},\qquad
\int_{\mathbb R}\frac{\cosh u\,du}{(\cosh^2u-c^2)^2}
=\frac{\pi}{2s^3},
\]

\[
\int_{\mathbb R}\frac{du}{(\cosh^2u-c^2)^2}
=\frac1{s^2c^2}-\frac{M(1-2c^2)}{2s^3c^3}.
\]

The last identity follows by differentiating the first with respect to \(c^2\). The term with \(u\sinh u\cosh u\) is integrated by parts; its boundary term vanishes exponentially.

Combining the two identities proves the explicit derivative

\[
\boxed{\partial_r\mathcal F_{x,1/2}(1-x)
=-\frac{c}{4\pi s}
\left[\pi^2-\frac{(\pi-2\alpha)^2(1-2c^2)}{c^2}\right]<0.}
\]

If \(1-2c^2\leq0\), positivity of the bracket is immediate. Otherwise use \(\pi-2\alpha=2\arcsin c\leq\pi c\), which bounds the subtracted term strictly below \(\pi^2\). This covers all \(0<x<1/2\). At \(x=1/4\) the derivative is exactly \(-\pi/4\); it tends to zero from below as \(x\uparrow1/2\).

For \(x<1/4\), the point \(r=3/4\) lies inside the convergence domain. Its singlet derivative vanishes, while its gauge derivative is strictly negative. Thus the right endpoint derivative is negative in that range as well.

Strict concavity and the two endpoint signs prove the unique interior maximum stated at the beginning.

## Dual operator and endpoint interpretation

For two equal flavor blocks, Aharony duality leaves the complementary off-diagonal meson blocks after integrating out each original flip field with its magnetic meson partner. Swapping the two right flavor blocks turns this complementary pattern into the same two-block pattern. The magnetic rank fraction is \(x=1-N_{c,\rm electric}/n\), and the quark charges obey \(r_{\rm electric}=1-r\).

The interior bound \(r_*<1-x\) gives the magnetic bare monopole charge

\[
R(v_\pm)=n(1-r_*-x)+1,
\]

which grows positively with \(n\) for fixed \(x<1/2\). The dual singlets \(V_\pm\), representing electric monopoles, decouple at \(R=1/2\); their couplings \(V_+v_-+V_-v_+\) are irrelevant in this interior regime. Their full contribution is two free chiral multiplets, including their \(O(1)\) sphere free energy and stress coefficient. They cannot be discarded from finite observables, although they do not affect \(\mathcal F=\lim F/n^2\). This is the same accidental-symmetry mechanism discussed in [arXiv:1212.4502v3, Section 2.4](https://arxiv.org/html/1212.4502v3#S2.SS4), applied here with the partial meson-flip pattern.

This explains why the negative electric flip determinant cannot be analyzed while keeping its naive electric monopole charges. The convergent magnetic branch has the positively charged fields displayed above and the free monopoles retained. At the self-dual endpoint \(x=1/2\), the monopole charges are \(O(1)\), and this fixed-\(x\) argument does not determine their finite-rank treatment.

As a separate weak-rank anchor, the small-\(x\) saddle has eigenvalue width \(O(\sqrt x)\), and

\[
\mathcal F_{x,1/2}(r)
=2x f_{\rm ch}(r)+\frac12f_{\rm ch}(2-2r)
+O(x^2|\log x|).
\]

The \(r\)-dependent derivative of the correction is \(O(x^2)\) on a neighborhood of \(r=3/4\). Since \(f_{\rm ch}'(3/4)=-\pi/4\) and \(f_{\rm ch}''(1/2)=-\pi^2/2\), extremization gives

\[
r_*(x)=\frac34-\frac{x}{2\pi}+O(x^2),
\qquad R(Y)=\frac12+\frac{x}{\pi}+O(x^2).
\]

Thus the endpoint is dominated by \(n^2/2\) nearly free singlets and is not a negative-flip regime. The middle-rank result above is stronger than this endpoint check: it establishes the unique physical charge interval throughout fixed \(0<x<1/2\).

The general-charge stress bound is developed separately in [partial-flip-stress-bound.md](partial-flip-stress-bound.md). A comparison of its finite coefficients with the fully normalized sphere free energy is still required before claiming a bound for the entire partially flipped family.


## Final batch synthesis

The subsequent [vectorlike charge-interval bound](vectorlike-charge-bound.md) supplies the previously missing sphere lower bound. Combined with the positive Fourier stress estimate, it proves the target on the strict-interior magnetic branch with 1/4 ≤ 1−s ≤ 1/2 and n(1−s) ≥ N. Earlier statements here leaving that middle interval unresolved describe the preceding saddle-only approach. The finite-rank convergence strip N−1 < n(1−s) < N and other infrared prescriptions remain outside the new proof. This update does not validate the explicitly unproved endpoint-optimizer scaling.
