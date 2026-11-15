# Finite coupling matching of the pillow spectral derivative

Status, 2026-11-15: the derivative-level matching left open in [the auxiliary continuum calculation](stress-spectral-auxiliary.md) is fixed by keeping the quartic coupling finite independently of the scalar spectral parameter. The exact finite offset agrees with the previously used local-\(L\) meromorphic subtraction. This identifies that numerical spectral derivative with the pillow trace derivative in the common finite-coupling prescription. The complete pillow contribution is approximately \(c_{2,\mathrm a}=0.33657\), with inherited quadrature uncertainty. It is not an interval bound and does not determine the complete \(c_2\).

## Independent regulator

Keep \(u\) finite while varying
\[
G_s=\mu^{-2s}L^{-1+s},\qquad H_s(p)=\mu^{-4s}h_s|p|^{-a},\qquad a=1-4s,
\]
\[
h_s=\frac{\Gamma(\frac12+s)^2\Gamma(\frac12-2s)}
{2(4\pi)^{3/2}\Gamma(1-s)^2\Gamma(1+2s)}.
\]
The finite-coupling auxiliary propagator and matching scale are
\[
D_{s,u}(p)=\frac{2u|p|^a}{|p|^a+M_s^a},\qquad
M_s^a=2u\mu^{-4s}h_s.
\tag{1}
\]
Thus \(M_0=u/8\). The spectral derivative is taken at fixed \(u\), not by identifying \(s\) with an ultraviolet cutoff. A common covariant ultraviolet regulator is retained while the scalar mass and critical linear counterterm are matched. The nonlocal residual saddle vanishes by [the preceding continuum argument](stress-response-continuation.md). After local vacuum and Einstein subtractions, remove the ultraviolet regulator at finite \(u\), and take \(Q/M_0\to0\) last.

The local auxiliary term has zero first TT variation. Its second variation contributes \(-\operatorname{Tr}D/(4u)\), independently of the external metric momentum; this is a local vacuum term. Use
\[
2\mathcal F_1''=A+T-N,
\quad A=\operatorname{Tr}(KG''),\quad
T=\operatorname{Tr}[D(G'\odot G')],\quad
N=\operatorname{Tr}(DH'DH').
\tag{2}
\]
All scalar metric vertices remain those of the covariant spectral family.

## Self-energy matching

The critical flat self-energy is \(K_s=k(s)\mu^{2s}(p^2)^{1-s}\), with
\[
k(s)=\frac4{3\pi^2}\left[\frac1s-\frac73+O(s)\right].
\]
The finite-coupling mass-subtracted small-momentum expansion is
\[
K_{s,u}(p)-K_{s,u}(0)
=\mu^{2s}\left[k(s)|p|^{2-2s}+z(s)M_s^{-2s}p^2\right]+o(p^2).
\tag{3}
\]
Initially take \(s<0\), and then continue near zero. Taylor expanding the scalar line gives
\[
\frac16\int_kD_{s,u}(k)\Delta_kG_s(k)
=\mu^{2s}M_s^{-2s}z(s),
\]
\[
\boxed{
z(s)=-\frac{(1-s)(1-2s)}{6\pi a h_s}
\csc\frac{2\pi s}{a}.}
\tag{4}
\]
The radial beta integral is \(\int_0^\infty dk\,k^{-1-2s}/(k^a+M_s^a)\). Thus this coefficient is fixed by the finite-\(u\) theory, not an independently chosen off-shell counterterm.

Put
\[
Z(s)=\frac{\Gamma(-\frac32-s)\Gamma(\frac52+s)^2}
{(4\pi)^{3/2}\Gamma(-s)\Gamma(5+2s)},\qquad
b(s)=\frac{s-2}{s}Z(s).
\tag{5}
\]
The nonlocal identity \(\operatorname{Tr}(LG_s'')=\mu^{-2s}Q^{3+2s}b(s)\) follows by differentiating \(\operatorname{Tr}(LG_s)\): the \(L''G_s\) term is local and \(\operatorname{Tr}(L'G_s')=\mu^{-2s}Q^{3+2s}Z(s)/s\). Consequently
\[
\boxed{\Delta A_s=Q^3(Q/M_s)^{2s}z(s)b(s).}
\tag{6}
\]

## Momentum norm matching

The nonlocal soft tail of the critical quadratic norm has radial density
\[
c_N(s)Q^{3+2s}p^{-1-2s},\qquad c_N(s)=2^{-2s}a_3(s),
\]
where \(a_3(s)\) is the exact beta-function coefficient in equation (9) of [the auxiliary calculation](stress-spectral-auxiliary.md). The factor \(2^{-2s}\) converts its prolate coordinate \(u\sim2p/Q\) to physical loop momentum.

Finite coupling multiplies this tail by
\[
w_s(p)^2=[1+(p/M_s)^a]^{-2}.
\]
After subtracting the critical meromorphic value, the unweighted scaleless power is zero in the same continuation. The remaining Mellin integral gives
\[
\boxed{\Delta N_s=Q^3(Q/M_s)^{2s}c_N(s)m_N(s),}
\]
\[
\boxed{
m_N(s)=\frac1a\Gamma\left(-\frac{2s}{a}\right)
\Gamma\left(2+\frac{2s}{a}\right).}
\tag{7}
\]
This tail comes from the scalar-loop soft region in the bubble vertex. A fixed-parameter ultraviolet expansion omitting that region misses the matching term.

## Coordinate exchange matching

For \(0<a<2\), the noncontact finite-coupling kernel has the Stieltjes representation
\[
D_{s,u}(r)=D_s(r)W_a(M_sr),\qquad r>0,
\]
\[
\boxed{
W_a(z)=\frac1{\Gamma(a+2)}\int_0^\infty dy\,
\frac{y^{a+1}e^{-y}}
{1+2(y/z)^a\cos(\pi a/2)+(y/z)^{2a}}.}
\tag{8}
\]
Derive it from the positive spectral density of \([(p^2)^{a/2}+M_s^a]^{-1}\), Fourier transforming each massive resolvent. The full propagator also contains \(2u\delta(x-y)\). In the crossed TT term this multiplies \(G_s'(x,x)^2=0\) in the common rotationally covariant regulator; in the self-energy it belongs to the already subtracted mass. No product of unregulated coincident distributions is assigned.

The critical short-distance soft term of the crossed integral is
\[
c_T(s)Q^{3+2s}r^{-1+2s},\qquad c_T(s)=2L_sb_3(s),
\]
with \(L_s,b_3(s)\) from equations (14)–(15) of the auxiliary note. Equation (8) gives
\[
\boxed{\Delta T_s=Q^3(Q/M_s)^{2s}c_T(s)m_T(s),}
\]
\[
\boxed{
m_T(s)=-\frac\pi a
\frac{\Gamma(a+2+2s)}{\Gamma(a+2)}
\frac{\cos(\pi s)}
{\cos(2\pi s)\sin(2\pi s/a)}.}
\tag{9}
\]
Indeed, interchange the \(y,z\) integrals in their convergence strip and put \(v=(z/y)^a\). The last integral is
\[
\frac1a\frac{\Gamma(a+2+2s)}{\Gamma(a+2)}
\int_0^\infty\frac{v^{1+2s/a}\,dv}
{v^2+2v\cos(\pi a/2)+1}.
\]
Factoring the denominator gives (9); \(a=1-4s\) turns its sine numerator into \(-\cos(\pi s)\).

## Exhaustion of nonlocal matching term

The three terms above exhaust the surviving \(Q^3\) response and its spectral derivative. The argument uses scale separation, not only agreement of numerical normalizations.

* In the self-energy, the finite-\(u\) difference consists of the mass and local \(p^2\) term (3), followed by terms with extra powers of \(p/M_s\). The mass is tuned in the same prescription. The regular low-momentum auxiliary difference is suppressed by \((p/M_s)^a\).
* In the momentum norm, the primitive hard region has an ordinary Taylor expansion in the external vector \(q\). Reflection symmetry leaves even local momentum polynomials. Its only nonsuppressed nonlocal hard-soft overlap is the \(p^{-1-2s}\) tail; the next soft term has two more inverse powers of \(p\).
* In the coordinate exchange, the \(r^{-4}\) and \(r^{-2}\) hard terms have local coefficients in \(q\). The first nonlocal term is exactly \(c_TQ^{3+2s}r^{-1+2s}\); the next soft term has two more powers of \(r\). The regular long-distance change of (8) is suppressed by a positive power of \(Q/M_s\).

Choose a fixed real interval around zero with \(a\) bounded away from zero and two. The omitted terms decay by a uniform positive power of \(Q/M_s\), with at most logarithms after one \(s\) derivative. The Mellin formulas initially converge on a negative-\(s\) strip and continue to zero after their poles are combined. Primitive local subtractions cannot supply a real parity-even \(|q|^3\) term in three dimensions. These facts permit (6)–(9) to be combined and differentiated while \(u\) remains independent.

## Exact finite offset

Combining the three terms,
\[
\mathcal F_{1,u}''(s)-\mathcal F_{1,\mathrm{mer}}''(s)
=Q^3(Q/M_s)^{2s}d(s)+o(Q^3),
\]
\[
d(s)=\frac12[z(s)b(s)+c_T(s)m_T(s)-c_N(s)m_N(s)].
\tag{10}
\]
The pole cancels. Let \(X_A=szb\), \(X_T=sc_Tm_T\), and \(X_N=-sc_Nm_N\). Their analytic jets are

| Quantity | \(480\pi^2X_i(0)\) | \((\log X_i)'(0)\) | \((\log X_i)''(0)\) |
| --- | --- | --- | --- |
| \(X_A\) | \(-5\) | \(-5-2\log2\) | \(-4\) |
| \(X_T\) | \(1\) | \(-5/2-2\log2\) | \(-31/4\) |
| \(X_N\) | \(4\) | \(-5-2\log2\) | \(-4\) |

Logarithmic derivatives mean \(X_i'/X_i\); the negative first row has no branch ambiguity. The algebra and a general two-parameter pole-divisor identity are in [the trace-residue note](stress-trace-residue.md). The table yields
\[
\boxed{
d(0)=\frac1{384\pi^2},\qquad
d'(0)=-\frac{2\log2+9/2}{384\pi^2}.}
\tag{11}
\]
At fixed \(u\),
\[
\left.\partial_s\mathcal F_{1,u}''\right|_0
=\left.\partial_s\mathcal F_{1,\mathrm{mer}}''\right|_0
+Q^3\left[d'(0)+2d(0)\log\frac Q{M_0}\right]+o(Q^3).
\tag{12}
\]
The value \(d(0)\) accounts for the finite leading stress normalization. Its derivative supplies the additional matching needed by the pillow.

## Pillow trace convention

The independently established finite-coupling self-energy is
\[
K_u(p)-K_u(0)
=\frac8{3\pi^2}p^2\left[\log\frac{M_0}{|p|}+\frac13\right]+o(p^2);
\]
see [the finite-coupling derivation](stress-finite-coupling.md). To impose \(K_{\rm ren}=\kappa L\log(L/\mu^2)\), subtract
\[
a_u=k_{-1}\left[2\log\frac{M_0}\mu+\frac23\right],
\qquad k_{-1}=\frac4{3\pi^2}=-\kappa.
\tag{13}
\]
At fixed \(u\) and common regulator the trace identity is ordinary differentiation:
\[
\frac12\operatorname{Tr}(\ell A_{\rm ren})
=\left.\partial_s\mathcal F_{1,u}\right|_0
-\frac{a_u}{2}\operatorname{Tr}\ell,
\qquad \ell=\log(L/\mu^2).
\tag{14}
\]
There is no derivative of a spectral-line pole counterterm in (14). Since \([\operatorname{Tr}\ell]''=-Q^3/256\), equations (12)–(14) cancel all \(M_0\) dependence:
\[
\boxed{
\mathcal D_{\rm pillow}(Q,\mu):=
\left[\frac12\operatorname{Tr}(\ell A_{\rm ren})\right]''
=\left.\partial_s\mathcal F_{1,\mathrm{mer}}''\right|_0
+\frac{Q^3}{384\pi^2}
\left[2\log\frac Q{2\mu}-\frac{23}{6}\right].}
\tag{15}
\]
This is exactly the local-\(L\) subtraction used in the previous numerical calculation. Its finite constant now follows from finite coupling with an independent spectral variation, rather than only from the \(c_1\) check or scale dependence.

For the wavefunction shift of the pillow square itself, the finite-\(u\) identity is \(\operatorname{Tr}(KG)=2\operatorname{Tr}1-\operatorname{Tr}D/u\). The final term equals \(-4\partial_{\log u}\mathcal F_1\). At \(s=0\), (10)–(11) show that its nonlocal \(Q^3\) Hessian vanishes in the critical limit. Thus the shift (13) introduces no further surviving nonlocal pillow term. This statement is at \(s=0\); its spectral derivative need not vanish, which is why the separate matching was necessary.

## Numerical pillow contribution

The matched continuum result is
\[
\mathcal D_{\rm pillow}(Q,Q)/Q^3\simeq-0.00542283390.
\]
The cutoff and centered-difference comparisons in the auxiliary note support roughly \(-0.005423\), without a certified interval. The complete pillow identity gives
\[
c_{2,\mathrm a}
=c_{2,\mathrm{a,norm}}
+512\kappa\frac{\mathcal D_{\rm pillow}}{Q^3}
-\frac{\kappa^2}{2}\left[3-4\log\frac Q{2\mu}\right].
\tag{16}
\]
With \(c_{2,\mathrm{a,norm}}\simeq0.0141607656663\),
\[
\boxed{
c_{2,\mathrm{a,residual}}\simeq0.3224131,\qquad
c_{2,\mathrm a}\simeq0.3365739.}
\tag{17}
\]
Scale dependence cancels exactly. This is a partial contribution to \(c_2\), not a finite-rank stress estimate. The analytic upper bound on the positive norm does not turn the numerical residual into a rigorous upper bound.

The finite negative prism sewing and tetrahedron norm remain available. Their signs can reduce a prospective upper bound, but complete prism matching and the tetrahedron linear/second response must still be included before bounding the physical \(c_2\).

Reproduction of the exact matching and numerical assembly:

~~~sh
uv run --with sympy --with mpmath research/three-dimensional-ct-sphere-free-energy-bound/work/stress-spectral-matching.py
~~~

The script also checks the Stieltjes Mellin integral at \(s=-1/5\); a change of variable removes its endpoint fractional power, and 60-digit evaluation agrees to approximately \(10^{-60}\). The new derivation and resulting pillow assignment await independent review.
