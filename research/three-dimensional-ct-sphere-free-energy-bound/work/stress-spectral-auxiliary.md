# Auxiliary spectral response in continuum momentum space

Status, 2026-11-15: the full direct auxiliary Hessian is reduced to three explicitly evaluated continuum pieces in a specified meromorphic prescription. Their poles cancel analytically. A local scalar wavefunction subtraction, fixed from the self-energy pole rather than fitted to the stress coefficient, restores the known leading stress normalization numerically. The subtracted spectral derivative is approximately \(-0.0054228Q^3\) at \(Q=\mu\). Its identification with the pillow trace derivative still requires the mixed-regulator matching explained below. No physical value of the complete \(c_2\), or even an unconditional full pillow coefficient, is claimed.

## Direct decomposition

Use the scalar metric operator and TT source of [the metric prescription](stress-metric-prescription.md), with \(q=(0,0,Q)\). The residual nonlocal critical-saddle term has already been removed in the ordered finite-\(u\) continuum limit in [the saddle continuation](stress-response-continuation.md). Here the explicit critical kernels are

\[
G_s=\mu^{-2s}L^{-1+s},\quad
P_s=G_s^{-1},\quad
H_s=\tfrac12G_s\odot G_s,\quad D_s=H_s^{-1},\quad K_s=G_s\odot D_s.
\]

A prime denotes the metric variation, and a dot denotes \(\partial_s\). The second variation of \(\mathcal F_1=\tfrac12\operatorname{Tr}\log H_s\) is exactly

\[
2\mathcal F_1''=A_s+T_s-N_s,
\quad
A_s=\operatorname{Tr}(K_sG_s''),
\quad T_s=\operatorname{Tr}[D_s(G_s'\odot G_s')],
\quad N_s=\operatorname{Tr}(D_sH_s'D_sH_s').
\tag{1}
\]

The scalar seagull remains in \(G_s''\). The individual terms have nonlocal ultraviolet poles; they are combined before a stress response is assigned. All formulas below strip the external volume. The calculation sets \(Q=\mu=1\) until the scale dependence is restored.

## Self-energy trace

The flat bubble is

\[
H_s(p)=\mu^{-4s}h_s|p|^{-1+4s},\qquad
h_s=\frac{\Gamma(\frac12+s)^2\Gamma(\frac12-2s)}
{2(4\pi)^{3/2}\Gamma(1-s)^2\Gamma(1+2s)}.
\]

A Riesz convolution gives \(K_s=k(s)P_s\), where

\[
k(s)=\frac{
\Gamma(\frac12+s)\Gamma(2-2s)\Gamma(s-1)
}{(4\pi)^{3/2}h_s\Gamma(1-s)\Gamma(-\frac12+2s)\Gamma(\frac52-s)}
=\frac4{3\pi^2}\left[\frac1s-\frac73+O(s)\right].
\tag{2}
\]

The remaining trace is one-loop rather than a new multiloop master. Differentiating \(P_sG_s=1\) gives

\[
S_s:=\operatorname{Tr}(P_sG_s'')
=-(1-s)[\operatorname{Tr}\log L]''-\operatorname{Tr}(P_s'G_s').
\tag{3}
\]

For a directly computable expression across \(s=0\), put

\[
B=B(\tfrac52,\tfrac52)=\frac{3\pi}{128},\qquad
\Psi(z)=zB_z(\tfrac52,\tfrac52)-B_z(\tfrac72,\tfrac52),
\]

where \(B_z\) is the incomplete beta function, and define

\[
\mathcal E_s=
\mathbb E_{z\sim\mathrm{Beta}(1+s,1-s)}
\left[B-\frac{2\Psi(z)}{z^2}\right].
\]

Then

\[
\operatorname{Tr}(P_s'G_s')
=-\frac{(1-s)^2Q^3}{6\pi}
\left[B+\frac{s}{1-s}\mathcal E_s\right],
\qquad
S_s=\frac{(1-s)Q^3}{256}-\operatorname{Tr}(P_s'G_s').
\tag{4}
\]

To derive (4), write the two divided differences as Feynman-parameter integrals. The tensor momentum integral is \(Q^3[y(1-y)]^{3/2}/(24\pi)\). The average over two uniform parameters is \([zB-2\Psi(z)]/[z(1-z)]\). Subtracting its endpoint value before continuing the remaining beta weight gives (4). All beta parameters in the final expectation are positive near zero, including at negative \(s\).

In particular,

\[
S_0=\frac{Q^3}{128},\qquad
\dot S_0=-\frac{Q^3}{128}\left(2\log2-\frac1{12}\right),
\qquad A_s=k(s)S_s.
\tag{5}
\]

Thus \(\operatorname{Res}_{s=0}A_s=Q^3/(96\pi^2)\).

## Quadratic first vertex

Let \(r=|p|\), \(r'=|p+q|\), \(a=3/2+s\), and \(b=1/2+s\). A Feynman integral for the first bubble variation gives

\[
H_s'(p,p+q)=\mu^{-4s}h_s(1-4s)p_1p_2J_s(p,q),
\]

\[
J_s=\mathbb E_{x\sim\mathrm{Beta}(a,b)}\int_0^1dt\,
\left[|p+(1-t)q|^2+\frac{t(1-t)Q^2}{x}\right]^{-3/2+2s}.
\tag{6}
\]

The beta representation follows by first integrating the scalar loop with the divided-difference metric insertion. Its constant-metric limit is \(J_s(p,0)=r^{-3+4s}\), fixing the normalization without using \(C_T\).

At \(s=0\), the parameter integral is elementary:

\[
J_0=\frac{2(r+r'+2Q)}{rr'(r+r'+Q)^2}.
\tag{7}
\]

Use prolate coordinates \(u=(r+r')/Q\geq1\), \(v=(r-r')/Q\in[-1,1]\). Azimuthal averaging and then the \(v\) integral reduce the entire critical quadratic term to

\[
N_0(U)=\frac{Q^3}{240\pi^2}\int_1^Udu\,
\left[u^2-4+\frac4{u+1}+\frac4{(u+1)^2}\right].
\tag{8}
\]

This expression contains a logarithm, not only removable local power divergences. Its logarithmic coefficient is \(Q^3/(60\pi^2)\).

For general \(s\), let \(I_s(u)\) be the \(v\)-integrated norm density divided by \(Q^3\). Its first three ultraviolet terms are

\[
I_s(u)=a_0(s)u^2+a_2(s)+a_3(s)u^{-1-2s}+O(u^{-2}),
\]

\[
a_0=\frac{(1-4s)^2}{240\pi^2},\qquad
a_2=\frac{(1-4s)^2}{\pi^2}
\left(\frac{s^2}{315}+\frac s{105}-\frac1{60}\right),
\]

\[
a_3=\frac{2^{4+2s}(1-4s)^2}{240\pi^2}
\frac{B(3-s,-\frac32-s)B(\frac52+s,\frac52+s)}
{B(\frac32+s,\frac12+s)}.
\tag{9}
\]

The nonanalytic third term comes from the small-\(x\) region in (6). Expanding only at fixed \(x\) misses it. Define the convergent remainder

\[
R_N(s)=\int_1^\infty du\,
\left[I_s(u)-a_0u^2-a_2-a_3u^{-1-2s}\right].
\]

Continuing the three explicit terms gives the prescription

\[
\frac{N_s}{Q^3}=R_N(s)-\frac{a_0(s)}3-a_2(s)+\frac{a_3(s)}{2s}.
\tag{10}
\]

The exact coefficients are

\[
a_3(0)=\frac1{60\pi^2},\quad
\frac{\dot a_3(0)}{a_3(0)}=-7,\quad
\frac{\ddot a_3(0)}{a_3(0)}=33-\frac{4\pi^2}{3},
\]

\[
\boxed{
\frac{N_s}{Q^3}=
\frac1{120\pi^2s}
-\frac{25/3+4\log2}{240\pi^2}
+s\left[\dot R_N(0)+\frac{29/21-4\pi^2/3}{240\pi^2}\right]+O(s^2).}
\tag{11}
\]

The linear coefficient is approximately \(-0.0052983\). This is a coefficient of the stated meromorphic norm, not a stress coefficient. Its quadrature uses the explicitly differentiated spectral family, rather than a dimension derivative.

For reproduction and tail control, the derivative of the subtracted density is

\[
\partial_s\left[I_s-a_0u^2-a_2-a_3u^{-1-2s}\right]_{s=0}
=-\frac{13}{315\pi^2u^2}
+\frac{61/7+2\log u}{60\pi^2u^3}
+O(u^{-4}\log u).
\tag{12}
\]

Adding the integrated first two terms of this tail gives the following estimates of the linear coefficient in (11):

| Prolate cutoff | Estimated linear coefficient |
| --- | --- |
| 16 | -0.00529490 |
| 32 | -0.00529784 |
| 64 | -0.00529824 |
| 128 | -0.00529830 |

The tail estimate is asymptotic, not a certified enclosure.

## Crossed first vertex

The crossed term in (1) can be evaluated without a six-dimensional momentum integral. Put \(\nu=3/2+s\), \(m_t=\sqrt{t(1-t)}\), and

\[
V_s(r,c)=\int_0^1dt\,
\frac{2^{1-\nu}}{\Gamma(\nu)}(m_tr)^\nu K_\nu(m_tr)
\cos[(t-\tfrac12)rc],
\]

\[
W_s(r)=\frac{15}{16}\int_{-1}^1dc\,(1-c^2)^2V_s(r,c)^2.
\tag{13}
\]

Here \(K_\nu\) is the modified Bessel function, and \(Q=1\). The metric variation of the scalar resolvent gives

\[
G_s'(x,y)=-\mu^{-2s}(1+2s)g_s\,n_1n_2\,r^{-1-2s}V_s(r,c),
\qquad
g_s=\frac{\Gamma(\frac12+s)}{4^{1-s}\pi^{3/2}\Gamma(1-s)}.
\]

The flat auxiliary position-space kernel is \(D_s(r)=\mu^{4s}d_s r^{-4+4s}\), with

\[
d_s=\frac{4^{1/2-2s}\Gamma(2-2s)}
{\pi^{3/2}\Gamma(-\frac12+2s)h_s}.
\]

Consequently

\[
T_s=L_s\int_0^\infty dr\,r^{-4}W_s(r),\qquad
L_s=\frac{4\pi}{15}d_s[(1+2s)g_s]^2.
\tag{14}
\]

The small-distance subtraction is explicit:

\[
W_s(r)=1+b_2(s)r^2+2b_3(s)r^{3+2s}+O(r^4),
\]

\[
b_2=-\frac1{6(1+2s)}-\frac1{84},\qquad
b_3=2^{-3-2s}\frac{\Gamma(-\frac32-s)}{\Gamma(\frac32+s)}
B(\tfrac52+s,\tfrac52+s).
\tag{15}
\]

Subtract these terms on \(0<r<1\), integrate the remaining function, and add

\[
-\frac{L_s}{3}-L_sb_2(s)+\frac{L_sb_3(s)}s.
\tag{16}
\]

The implementation expands the subtracted Bessel integrand before evaluating it at small \(r\), avoiding cancellation of order-one terms followed by division by \(r^4\). The independent [Bessel master](stress-bessel-master.md) reduces the same radial/angular integral to an endpoint-subtracted hypergeometric integral; it supplies an alternative without Bessel order differentiation.

At zero, \(L_0=-4/(15\pi^3)\) and \(b_3(0)=\pi/128\), so

\[
\operatorname{Res}_{s=0}T_s=-\frac{Q^3}{480\pi^2}.
\tag{17}
\]

## Pole cancellation and local wavefunction term

Equations (5), (11), and (17) prove the complete nonlocal pole cancellation in (1):

\[
\frac1{96\pi^2}-\frac1{480\pi^2}-\frac1{120\pi^2}=0.
\tag{18}
\]

The finite meromorphic Hessian before scalar wavefunction subtraction approaches \(7Q^3/(1152\pi^2)\) numerically. This is not the known physical leading coefficient \(5Q^3/(576\pi^2)\).

The missing finite term is fixed by the local self-energy pole. Put \(k_{-1}=4/(3\pi^2)\) and subtract

\[
a(s)L,\qquad a(s)=k_{-1}\left(\frac1s-\frac73\right).
\tag{19}
\]

Then the flat renormalized self-energy tends to

\[
K_{s}-a(s)L\longrightarrow
-k_{-1}L\log(L/\mu^2)=\kappa L\log(L/\mu^2),
\qquad \kappa=-\frac4{3\pi^2},
\]

which is precisely the flat convention used in the pillow square completion. The corresponding free-energy insertion is

\[
\mathcal F_{\rm wf}(s,g)=-\frac{a(s)}2\operatorname{Tr}(LG_s).
\tag{20}
\]

Its metric Hessian must be differentiated before the pole is removed. The trace-power identity gives

\[
[\operatorname{Tr}(LG_s)]''
=\frac{\Gamma(-\frac32-s)\Gamma(\frac52+s)^2}
{(4\pi)^{3/2}\Gamma(-s)\Gamma(5+2s)}
Q^3(Q/\mu)^{2s}
\]

\[
=-\frac{Q^3}{256}\left[s+
\left(2\log\frac Q{2\mu}-\frac32\right)s^2+O(s^3)\right].
\tag{21}
\]

Therefore

\[
\boxed{
\mathcal F_{\rm wf}''(0)=\frac{Q^3}{384\pi^2},\qquad
\partial_s\mathcal F_{\rm wf}''(0)
=\frac{Q^3}{384\pi^2}
\left[2\log\frac Q{2\mu}-\frac{23}{6}\right].}
\tag{22}
\]

The first number restores the leading stress response without fitting a counterterm to \(C_T\). The second supplies exactly the logarithmic scale dependence needed for cancellation against the scalar log-squared term in the pillow residual. A scale-independent finite matching issue remains.

## Numerical continuation and matching requirement

The script [stress-spectral-auxiliary.py](stress-spectral-auxiliary.py) evaluates all three terms of (1), the explicit residues, and (20). A representative run with prolate/radial cutoff 64, scalar beta order 512, Feynman-parameter order 128, angular order 80, segment order 40, and centered step \(s=\pm0.0005\) gives

\[
\mathcal F_{1,\mathrm{mer}}''(0)\simeq0.00061566785\,Q^3,
\]

\[
(\mathcal F_{1,\mathrm{mer}}+\mathcal F_{\rm wf})''(0)
\simeq0.00087952607\,Q^3,
\qquad
\frac5{576\pi^2}=0.00087952416\ldots,
\]

\[
\partial_s(\mathcal F_{1,\mathrm{mer}}+\mathcal F_{\rm wf})''(0)
\simeq-0.00542283\,Q^3\quad(Q=\mu).
\tag{23}
\]

These are numerical estimates with explicit continuum subtractions, not interval enclosures. The leading-coefficient agreement is a useful check on the complete direct response and on the finite evanescent term (22).

Halving the centered step at cutoff 64 gives the zero estimate \(0.0008795246415\) and derivative \(-0.00542283390\). At cutoff 32 and step \(0.0005\), the derivative is \(-0.00542304270\). Thus the demonstrated numerical limitation is dominated by the residual asymptotic tail, rather than the tested centered-difference step. No smaller error bar is asserted.

The remaining issue is specific. In this calculation \(s\) both changes the scalar spectral family and locates the meromorphic self-energy pole. Differentiating the counterterm (20) produces a term involving \(a'(s)\operatorname{Tr}(LG_s)\); it cannot be discarded solely because \(\operatorname{Tr}1\) is locally trivial after setting \(s=0\). To insert (23) into the pillow identity

\[
\operatorname{Tr}(\ell A)=2\partial_s\mathcal F_1(0,g),
\]

one must either introduce a distinct common ultraviolet regulator and verify that differentiating the spectral family reproduces (20), or derive the finite trace-residue term that relates the two orders of continuation. Matching the flat renormalized kernel and the leading stress response, although both achieved here, does not alone prove this derivative-level identity. The [new sphere calculation](../input/arxiv-2611.07394v1/source/squashed-sphere.tex) likewise retains finite spectral residues rather than differentiating already-continued summands.

There is a useful exact rearrangement for this next calculation. Before taking a regulator limit, differentiation of (1) cancels the difficult \(\dot H_s'\) vertex:

\[
\begin{aligned}
\partial_s\mathcal F_1''={}&
\tfrac12\operatorname{Tr}(\dot K G'')
+\tfrac12\operatorname{Tr}(K\dot G'')
+\operatorname{Tr}(K'\dot G')\\
&+\tfrac12\operatorname{Tr}[\dot D(G'\odot G')]
+\operatorname{Tr}[D'(\dot G\odot G')]
-\operatorname{Tr}(\dot D D H'^2).
\end{aligned}
\tag{24}
\]

All undotted vertices in (24) are already explicit. At separated critical points, \(D'=4DG'/G\), while \(\dot G/G=-2[\log(\mu r)+\gamma_E]\) and \(\dot D/D=4[\log(\mu r)+\gamma_E]-6\). Thus the two Hadamard terms reduce to a logarithmically weighted crossed diagram. Equation (24) permits a two-parameter regulator calculation without reconstructing a new metric three-point function.

Reproduction:

```sh
uv run --with numpy --with scipy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-spectral-auxiliary.py --combined --cutoff 64 --nx 512 --nt 128 --nv 80 --nu 40 --step .0005
```

The full physical next-order stress coefficient still requires the remaining tetrahedron/prism completion and derivative-level common-prescription matching. The new calculation advances the auxiliary response itself; it is not a finite-rank test of the universal bound.
