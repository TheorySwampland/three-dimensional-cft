# Critical vector collider cut

Status, 2026-11-01: the first fermion-structure coefficient \(n_M=b+O(N^{-1})\) of critical \(O(N)\) has been evaluated exactly within the usual renormalized asymptotic \(1/N\) expansion:

\[
\boxed{
b=\frac{20320}{9\pi^2}-\frac{686}{3}
=0.09405017914483508218\ldots .
}
\]

The derivation uses a positive, convergent four-scalar cut, then eliminates both decay angles and integrates the remaining rational mass expression. The finite-coupling completion, source metric insertion, leading flavor counting, and fixed-order Wightman detector identity are specified below. This is not a claim about asymptotic particles in the exact finite-\(N\) CFT. The derivation awaits independent review; no finite-\(N\) remainder bound or literature-novelty claim is made.

## Observable

Use \(C_{T,s}=3/(32\pi^2)\) and

\[
\langle TTT\rangle_{\rm even}
=n_s\langle TTT\rangle_s+n_M\langle TTT\rangle_M,\qquad
t_4=4\frac{n_s-n_M}{n_s+n_M}.
\]

At large \(N\), write \(n_M=b+O(N^{-1})\). A source \(T_{xy}\) with rest-frame momentum \(q=(Q,0,0)\) has energy distribution

\[
\langle{\cal E}(\theta)\rangle_{T_{xy}}
=\frac{Q}{2\pi}\left[1-\frac{t_4}{4}\cos4\theta\right].
\]

The direction \(\theta=0\) is a null channel for the free scalar. Let

\[
W_{xy}(q;\theta)
=\int d^3x\,e^{iqx}
\langle0|T_{xy}(x){\cal E}(\theta)T_{xy}(0)|0\rangle .
\]

The one-real-scalar source spectral norm is \(Q^3/256\). Thus

\[
\boxed{
b=\frac{256\pi}{Q^4}
W_{xy}(q;0)\big|_{N^0}
}
\]

whenever the right side is computed in the matched critical detector prescription. The correction to the source normalization is unnecessary here: its leading energy-flux numerator already vanishes. [collider-cut-normalization.md](collider-cut-normalization.md) derives this conversion and the phase-space symmetry factors directly.

## Local completion and metric source

Start from the ordinary scalar theory

\[
S=\int d^3x\left[
\frac12(\partial\phi_i)^2+\frac{u}{4N}(\phi_i\phi_i)^2
\right]
\]

with the critical mass counterterm understood. Introduce the real Hubbard–Stratonovich field \(s\) through \(is\phi_i\phi_i/(2\sqrt N)\). In the Euclidean convention of [stress-prism-continuation.md](stress-prism-continuation.md),

\[
H(k)=\frac1{16|k|},\qquad
D_u(k)=\left[H(k)+\frac1{2u}\right]^{-1}
=\frac{16u|k|}{u+8|k|}.
\]

The critical propagator is \(D(k)=16|k|\).
For the source \(g_{xy}=g_{yx}=h\), the scalar-line insertion is

\[
G'_h(\ell+q,\ell)=
\frac{2\ell_x\ell_y}{\ell^2(\ell+q)^2}.
\]

At zero spatial source momentum the conformal improvement vanishes, because its off-diagonal vertex is proportional to \(q_xq_y=0\). The potential and auxiliary quadratic term contribute only through the metric trace at first order and hence have no \(h_{xy}\) insertion. The same applies to the critical mass counterterm.

The metric insertion on a resummed auxiliary propagator must nevertheless be retained:

\[
D'_u=-D_uH'_hD_u,
\]

\[
H'_h(q;k,-q-k)=
\frac{k_xk_y(2Q_E+|k|+|q+k|)}
{8|k||q+k|(Q_E+|k|+|q+k|)^2}.
\]

The bubble derivative is ultraviolet finite. It follows from differentiating the local scalar bubble before its resummation, and does not assign an independent metric completion to a guessed nonlocal auxiliary action.

## Four-scalar form factor

Let \(p_1,\ldots,p_4\) be outgoing future massless momenta, with
\(\sum_i p_i=q=(Q,0,0)\), and put

\[
K=p_1+p_2,\qquad
m_{12}=\sqrt{K^2},\qquad
m_{34}=\sqrt{(q-K)^2},\qquad
d_i=(q-p_i)^2=Q^2-2QE_i.
\]

At leading order, the flavor decomposition is

\[
{\cal M}_{i_1i_2i_3i_4}
=\frac1N\left[
\delta_{i_1i_2}\delta_{i_3i_4}A_{12;34}
+\delta_{i_1i_3}\delta_{i_2i_4}A_{13;24}
+\delta_{i_1i_4}\delta_{i_2i_3}A_{14;23}
\right].
\]

An overall common phase is suppressed. The critical pairing amplitude obtained by differentiating the connected scalar four-point function is

\[
\boxed{\begin{aligned}
A_{12;34}=32\Bigg[
&m_{12}\left(\frac{p_{3x}p_{3y}}{d_3}
             +\frac{p_{4x}p_{4y}}{d_4}\right)
+m_{34}\left(\frac{p_{1x}p_{1y}}{d_1}
             +\frac{p_{2x}p_{2y}}{d_2}\right)\\
&-\frac{K_xK_y(2Q+m_{12}+m_{34})}
{(Q+m_{12}+m_{34})^2}
\Bigg].
\end{aligned}}
\]

The first line inserts the source on each external scalar leg of the resummed exchange. The second line inserts it in the bubble chain through \(D'_h\). The latter is the induced \(Tss\) triangle and cannot be discarded.

The relative minus sign can be followed directly from Euclidean signature. The resummed connected four-point function is proportional to \(-D\,G_1G_2G_3G_4/N\). Its first metric variation is proportional to
\(-[D'+D\sum_iG'_i/G_i]/N\).
For the physical form factor, the common Feynman continuation has

\[
Q_E\to-iQ,\qquad |K_E|\to-im_{12},\qquad
|(q-K)_E|\to-im_{34},\qquad
(q-p_i)_E^2\to-d_i.
\]

Every invariant in the massless triangle has the same Feynman sign. The external-line terms and the \(D'=-DH'D\) term then have the relative sign displayed above.

At finite positive \(u\), define

\[
f_u(m)=\frac1{1-8im/u},\qquad |f_u(m)|\leq1.
\]

The corresponding amplitude is

\[
\begin{aligned}
A^{(u)}_{12;34}=32\Bigg[
&f_u(m_{12})m_{12}
\left(\frac{p_{3x}p_{3y}}{d_3}+\frac{p_{4x}p_{4y}}{d_4}\right)\\
&+f_u(m_{34})m_{34}
\left(\frac{p_{1x}p_{1y}}{d_1}+\frac{p_{2x}p_{2y}}{d_2}\right)\\
&-f_u(m_{12})f_u(m_{34})
\frac{K_xK_y(2Q+m_{12}+m_{34})}{(Q+m_{12}+m_{34})^2}
\Bigg].
\end{aligned}
\]

This gives a definite local finite-coupling prescription for approaching the critical source amplitude.

## Inclusive integral

Use

\[
d\Phi_m(q)
=(2\pi)^3\delta^{(3)}\!\left(q-\sum_i p_i\right)
\prod_i\frac{d^2p_i}{(2\pi)^2\,2E_i}.
\]

The three diagonal flavor squares contribute at order \(N^0\); interference between distinct pairings is suppressed by one power of \(N\). Including \(1/4!\) and using permutation symmetry gives

\[
W^{(4)}_{xy}(q;0)
=\frac12\int d\Phi_4(q)\,
|A_{12;34}|^2 E_1\delta_{2\pi}(\theta_1).
\]

Set the detected momentum to \(p_1=(e,e,0)\), with \(0<e<Q/2\), and \(P=q-p_1\). Then

\[
\boxed{
b_{\rm cut}=
\frac{16}{\pi Q^4}
\int_0^{Q/2} e\,de\int d\Phi_3(P)\,|A_{12;34}|^2.
}
\]

This integral is strictly positive. Its interpretation as the asymptotic CFT coefficient \(b\) follows from the fixed-order matching below.

The three-body measure is especially simple in three spacetime dimensions. Decay \(P\to p_2+(p_3+p_4)\), put \(M=\sqrt{P^2}\), and write \(m_{34}=Mz\). Two two-body phase spaces give

\[
d\Phi_3(P)=\frac{dz}{16\pi}\,
\frac{d\theta}{2\pi}\frac{d\psi}{2\pi},
\qquad 0<z<1.
\]

Thus the calculation has four integration variables, independently of \(N\).

## Convergence

At the detected angle, \(p_{1x}p_{1y}=0\). For each remaining scalar \(i\), let \(E_{\rm other}=Q-E_i-e\). Elementary null-momentum kinematics gives

\[
p_{iy}^2\leq\frac{E_{\rm other}\,d_i}{e}.
\]

The pair mass multiplying emission from line \(i\) is the invariant mass of two particles contained in \(q-p_i\), so \(m_{\rm pair}^2\leq d_i\). Consequently

\[
\left|\frac{m_{\rm pair}p_{ix}p_{iy}}{d_i}\right|
\leq E_i\sqrt{\frac{E_{\rm other}}e}.
\]

Summing over \(i=2,3,4\), the external bracket is at most
\(Q\sqrt{Q/e}\).
For the triangle term, \(|\mathbf K|\leq Q/2\),
\(|K_xK_y|\leq Q^2/8\), and \(m_{12}+m_{34}\leq Q\), giving the sufficient bound \(3Q/8\). Therefore

\[
|A_{12;34}|
\leq32Q\left(\sqrt{\frac Qe}+\frac38\right).
\]

The same majorant holds for \(A^{(u)}\) because every \(f_u\) has modulus at most one. Multiplication by the phase-space factor \(e\,de\) makes its square integrable at \(e=0\), uniformly over every other endpoint, including all collinear boundaries. The positive integral is finite, and dominated convergence proves

\[
b_{\rm cut}(u/Q)\longrightarrow b_{\rm cut}
\qquad (u/Q\longrightarrow\infty)
\]

within the stated massless inclusive-cut prescription. This is stronger than observing numerical stability near a few selected singular configurations.

## Exact angle and mass integral

An elementary reduction replaces the four-dimensional quadrature by a rational mass integral. The derivation and symbolic construction are in [collider-vector-angle.md](collider-vector-angle.md) and [collider-vector-angle.py](collider-vector-angle.py).

At \(Q=1\), write \(a=m_{12}\), \(b=m_{34}\), \(E=(1+a^2-b^2)/2\), and \(k^2=E^2-a^2\). Here \(b\) inside the mass integral denotes a pair mass; the collider coefficient is denoted \(b_{\rm cut}\) until the final comparison. The allowed pair masses obey \(a,b\geq0\), \(a+b\leq1\). Let \({\cal L}(a,b)\) be the average of \(e|A|^2/1024\) over the two pair-decay angles. Then

\[
b_{\rm cut}=\frac{1024}{\pi^2}
\int_0^1 da\int_0^{1-a}db\,{\cal L}(a,b).
\]

The first angle requires only the averages of \(1/(E^2-k^2\cos^2\psi)\) and its square. For example,

\[
\left\langle\frac1{E^2-k^2\cos^2\psi}\right\rangle=\frac1{Ea},
\qquad
\left\langle\frac{\cos^2\psi}{E^2-k^2\cos^2\psi}\right\rangle
=\frac1{a(E+a)}.
\]

After that average, the second angle enters through \(x=2e=E+k\cos\beta\). Its rational integrand has at most third-order poles at \(x=0\), second-order poles at \(x=a^2-b^2\), and a linear polynomial. The needed inverse moments are

\[
\left\langle x^{-1}\right\rangle=\frac1a,\quad
\left\langle x^{-2}\right\rangle=\frac E{a^3},\quad
\left\langle x^{-3}\right\rangle=\frac{3E^2-a^2}{2a^5},
\]

\[
\left\langle(x+b^2-a^2)^{-1}\right\rangle=\frac1b,\qquad
\left\langle(x+b^2-a^2)^{-2}\right\rangle=\frac{1-E}{b^3}.
\]

All apparent \(a=b\) poles cancel in the resulting rational \({\cal L}\).

Now put \(t=a+b\), \(v=a-b\), and average the integrand under exchange of the two pairs. The Jacobian is \(da\,db=dt\,dv/2\), with \(0<t<1\), \(-t<v<t\). Define

\[
{\cal F}(t,v)=256\left[
{\cal L}\!\left(\frac{t+v}{2},\frac{t-v}{2}\right)
+{\cal L}\!\left(\frac{t-v}{2},\frac{t+v}{2}\right)
\right].
\]

This is even in \(v\). Its only nonpolynomial \(v\)-dependence has poles at \(v=\pm1\) of order at most four and at \(v=\pm1/t\) of order one. Partial fractions therefore give

\[
b_{\rm cut}=\frac1{\pi^2}\int_0^1dt\,
\left[R(t)+L(t)\ell_1(t)+M(t)\ell_2(t)\right],
\]

\[
\ell_1(t)=\log\frac{1-t}{1+t},\qquad
\ell_2(t)=\log\frac{1-t^2}{1+t^2},
\]

\[
\begin{aligned}
R(t)={}&4t^3+\frac{512}{15}t^2-\frac{2668}{5}t+\frac{23216}{15}
-\frac{28768}{15(1+t)}-\frac{21088}{15(1+t)^2}\\
&+\frac{5632}{3(1+t)^3}-\frac{128}{(1+t)^4}
+\frac{16}{t}+\frac{16}{t^2},\\
L(t)={}&2t^4-4t^2+136t-958
+\frac{2816}{1+t}-\frac{2304}{(1+t)^2}
-\frac{16}{t}+\frac8{t^3},\\
M(t)={}&8t-\frac{16}{t}+\frac8{t^3}.
\end{aligned}
\]

These expressions follow by rational residue extraction, not numerical fitting. [collider-vector-exact.py](collider-vector-exact.py) constructs them directly from the angle-reduced expression.

The apparent singularities at \(t=0\) cancel. To integrate without separating divergent quantities, group the expression into four finite blocks:

| Block | Integral from \(0\) to \(1\) |
| --- | --- |
| \(R-16/t-16/t^2\) | \(56567/45-(28768/15)\log2\) |
| \((2t^4-4t^2+136t-958)\ell_1\) | \(-2029/15+(28768/15)\log2\) |
| \([2816/(1+t)-2304/(1+t)^2]\ell_1\) | \(1152-704\pi^2/3\) |
| The remaining combined endpoint block | \(6\pi^2-16\) |

For example,

\[
\int_0^1\frac{\ell_1(t)}{1+t}dt=-\frac{\pi^2}{12},
\qquad
\int_0^1\frac{\ell_1(t)}{(1+t)^2}dt=-\frac12,
\]

and the singular cancellations can be integrated directly:

\[
\int_0^1\left[\frac{16}{t^2}+\frac8{t^3}\ell_1(t)\right]dt=-8,
\]

\[
\int_0^1\left[\frac{16}{t}+\frac8{t^3}\ell_2(t)\right]dt
=8\log2-8.
\]

The remaining \(t\ell_2\), \(t^{-1}\ell_1\), and \(t^{-1}\ell_2\) integrals are elementary logarithmic integrals. Adding the four blocks cancels every \(\log2\), and yields

\[
\boxed{
b_{\rm cut}=\frac1{\pi^2}\left(\frac{20320}{9}
-\frac{686}{3}\pi^2\right).
}
\]

The sign follows independently from the original positive cut. A useful rigorous upper bound is \(b_{\rm cut}<1/10\). It is equivalent to \(\pi^2>203200/20589\). The elementary Machin identity gives the rational lower bound

\[
\pi>
16\left(\frac15-\frac1{3\cdot5^3}
+\frac1{5\cdot5^5}-\frac1{7\cdot5^7}\right)
-\frac4{239},
\]

whose square already exceeds that threshold.

## Numerical illustration

The companion [collider-vector-cut.py](collider-vector-cut.py) implements the phase space in variables \((e,z,\theta,\psi)\) and the complete pairing amplitude. Its on-shell and momentum-conservation residuals are at ordinary double-precision roundoff.

| Sobol points | Scramble seed | \(b_{\rm cut}\) |
| --- | --- | --- |
| \(2^{20}\) | 1 | \(0.09406227668\) |
| \(2^{22}\) | 2 | \(0.09405162652\) |
| \(2^{22}\) | 3 | \(0.09404917112\) |

For the last run, the external square, triangle square, and interference contribute, respectively,

\[
0.1365127872,\qquad
0.01928682788,\qquad
-0.06175044391.
\]

The induced triangle is therefore material to the value. These exploratory quadratures preceded the exact mass integration. Their sampling variation is not a certified enclosure; the closed expression above now determines the coefficient without numerical quadrature.

For reproduction:

    uv run --with numpy --with scipy research/three-dimensional-ct-sphere-free-energy-bound/work/collider-vector-cut.py --power 22 --seed 3

## Critical detector matching

Several relevant parts of the inclusive identification can be established without assuming a finite-\(N\) particle interpretation.

* The two-scalar source form factor at rest is \(p_xp_y\) times a rotational scalar. Virtual corrections, wavefunction normalization, and the conformal improvement cannot remove this tensor factor. Its contribution to the selected detector direction is identically zero before removing a rotational infrared regulator.
* A connected source amplitude to \(2k\) leading scalar quanta scales as \(N^{1-k}\). Its flavor-summed square scales as \(N^{2-k}\). Thus only the four-scalar sector can contribute at order \(N^0\) beyond the vanishing two-scalar channel.
* The auxiliary field is a continuum, not a stable massive particle. Its critical spectral density is \(32m\). Cutting its scalar bubble gives exactly the same value:
  \[
  \frac1{2!}\,N\,\frac1N\,|16m|^2\,\Phi_2(m)
  =\frac12(256m^2)\frac1{4m}=32m.
  \]
  Resolving every such cut into its two scalar momenta produces the energy weights used above.
* The metric source has been inserted on both external scalar lines and the induced auxiliary line. There is no first-order off-diagonal potential or mass seagull. Local source-contact terms have no nonzero-timelike-momentum spectral discontinuity; they cannot supply a separate detected contribution at infinity.

The detector can be carried through this fixed-order cut sum explicitly. After smearing the source and taking the outgoing stationary point at future null infinity, the free scalar expansion gives

\[
\phi(R+v,R\mathbf n)\sim
\frac1{2(2\pi)^{3/2}\sqrt R}
\int_0^\infty\frac{d\omega}{\sqrt\omega}
\left[e^{-i\pi/4}a(\omega\mathbf n)e^{-i\omega v}
+\mathrm{h.c.}\right].
\]

The bilinear null stress, after integrating its improvement total derivative, therefore gives the distributional cut-line identity

\[
\mathcal E(\mathbf n)=
\frac1{8\pi^2}\int_0^\infty d\omega\,
\omega\,a^\dagger(\omega\mathbf n)a(\omega\mathbf n).
\]

Insert this identity after forming the inclusive Schwinger–Keldysh largest-time sum in the finite-\(u\), critically tuned local theory. Cutting a resummed auxiliary line uses \(D_u^*(\operatorname{cut}H)D_u\), so it resolves into the same two scalar lines and the sum of their energy weights. The flavor counting leaves only the two- and four-scalar channels at the required order; the former and its multiplicative counterterms vanish in this polarization. No uncomputed \(O(N^0)\) detector term remains. The finite majorant above permits the critical coupling limit of the surviving cut.

This identifies \(b=b_{\rm cut}\) within the standard renormalized asymptotic \(1/N\) calculation. Equivalently, define the order-\(N^0\) Wightman \(TTT\) distribution first and apply the detector as a linear functional of its scalar and fermion tensor structures. The calculation does not require interchanging the entire nonperturbative \(1/N\) series with the detector limit.

[Belitsky et al., arXiv:1309.0769v2, sections 1–3](https://arxiv.org/html/1309.0769) distinguishes precisely the intrinsic Wightman observable from its perturbative weighted-cross-section representation. [collider-cut-normalization.md](collider-cut-normalization.md) gives the stationary-phase and fixed-order cut argument in more detail. An exact finite-\(N\) critical scalar has no ordinary massless LSZ pole; no such pole is assumed here.

Consequently the formal asymptotic result is

\[
n_M=\frac{20320}{9\pi^2}-\frac{686}{3}+O(N^{-1}),\qquad
t_4=4-\frac{8b}{N}+O(N^{-2}),
\]

with \(8b=0.75240143315868065745\ldots\). The constant-order stronger gap in [collider-free-reference.md](collider-free-reference.md) is now an analytic result:

\[
F-F_{\rm ref}
=0.013509132869274
-\frac{3\zeta(3)}{8\pi^2}b+O(N^{-1})
=0.00921360860773540350545\ldots+O(N^{-1}).
\]

Equivalently, the exact constant is

\[
d_{\rm ref}=
\frac{\frac59\log2+\frac{685}{8}\zeta(3)}{\pi^2}
-\frac{1695\,\zeta(3)}{2\pi^4}.
\]

The subtraction form \(d_0-3\zeta(3)b/(8\pi^2)\) is better conditioned for numerical evaluation.

Its sign needs no decimal approximation. Since \(b<1/10\), \(\log2>2/3\), \(\zeta(3)<5/4\), and \(\pi^2>9\), its constant term is greater than

\[
\frac1{\pi^2}\left[\frac{10}{27}-\frac{13}{64}
-\frac{25}{216}\right]
=\frac{89}{1728\pi^2}>0.
\]

Thus the critical vector model passes the stronger comparison at leading nontrivial large rank, within the stated conformal expansion. This does not change the original already-positive leading sphere-bound gap or supply a finite-\(N\) remainder bound. The complete new collider calculation awaits independent review.

## Mixed-channel corollary

The same result has a direct extension in the fixed-rank critical double-trace setting of [mixed-vector.md](mixed-vector.md). Retain that note's conformal-branch assumptions, take every scalar sector size \(N_I\) large at fixed positive ratios, and let \(P\) be the orthogonal projector of rank \(r\) onto the critical auxiliary channels.

The external-exchange amplitude for flavors in sectors \(I,J\) carries
\(P_{IJ}/\sqrt{N_I N_J}\) times the same kinematic amplitude above. The induced source insertion has the identical factor: its bubble is proportional to the identity in channel space, and \(P H'_h P=H'_h P\). Therefore the leading inclusive flavor sum gives

\[
\sum_{I,J}N_I N_J
\left(\frac{P_{IJ}}{\sqrt{N_I N_J}}\right)^2
=\sum_{I,J}P_{IJ}^2
=\operatorname{Tr}P^2=r.
\]

The different pairing interferences remain subleading when all \(N_I\) scale together. Hence

\[
\boxed{
n_M=r\,b+O(N^{-1}),\qquad
F-F_{\rm ref}=r\,d_{\rm ref}+O(N^{-1}),
}
\]

with the same positive \(b\) and \(d_{\rm ref}\) computed above. This is a leading rank-counting corollary of the same cut, not a new finite-rank existence theorem or a remainder estimate.
