# Collider cut normalization

Status, 2026-11-01: normalization, fixed-order cut identification, and convergence reduction for the first nonzero collider channel of the critical \(O(N)\) model. These formulas are intended for the accompanying four-scalar form factor. Within the ordinary renormalized \(1/N\) expansion, the bilinear detector identity and leading-cut enumeration identify its inclusive cut with the order-\(N^0\) null-angle flux. This statement does not posit exact finite-\(N\) asymptotic scalar particles, and this note does not numerically determine \(b\).

## Source and detector convention

Use Minkowski signature \((+--)\), source momentum \(q=(Q,0,0)\), \(Q>0\), and the source component \(T_{xy}\). Normalize scalar states by

\[
\langle p,a|p',b\rangle
=2E_p(2\pi)^2\delta^{(2)}(\mathbf p-\mathbf p')\delta_{ab},
\qquad
d\Pi(p)=\frac{d^2\mathbf p}{(2\pi)^2\,2E_p}.
\]

The energy detector at angle \(\theta\) has weight
\(\sum_iE_i\delta_{2\pi}(\theta-\theta_i)\), where the periodic delta function integrates to one. In particular, the integral of the normalized detector distribution over the circle is \(Q\).

The exact definition is the Wightman matrix element of the energy-flow operator. A particle-weighted cut representation is a perturbative realization with an infrared prescription, not an assertion that an interacting CFT has asymptotic particles. This distinction and the perturbative inclusive representation are explained in [Belitsky et al., arXiv:1309.0769v2, equations (1.1)–(1.2) and the discussion following them](https://arxiv.org/html/1309.0769).

For two massless particles in \(2+1\) dimensions,

\[
d\Phi_2(q;p_1,p_2)
=(2\pi)^3\delta^{(3)}(q-p_1-p_2)d\Pi(p_1)d\Pi(p_2)
=\frac{d\theta}{8\pi Q}.
\]

The canonical free scalar source matrix element is

\[
\langle p_1,a;p_2,b|T_{xy}(0)|0\rangle
=-2p_{1x}p_{1y}\delta_{ab}
=-\frac{Q^2}{4}\sin(2\theta)\delta_{ab}.
\]

At rest, the conformal improvement is proportional to \(q_xq_y\) and vanishes. Including the identical-particle factor gives the scalar spectral norm

\[
\begin{aligned}
\rho_{xy,s}(q)
&=\frac1{2!}\int d\Phi_2\,
\left|\frac{Q^2}{4}\sin2\theta\right|^2\\
&=\frac{Q^3}{256}.
\end{aligned}
\]

This agrees with twice the imaginary part of the continued Euclidean answer
\(\langle T_{xy}T_{xy}\rangle_E=|p|^3/512\).

The normalized free scalar energy distribution is therefore

\[
\mathcal E_s(\theta)
=\frac{Q}{\pi}\sin^2(2\theta)
=\frac{Q}{2\pi}(1-\cos4\theta).
\]

The Majorana distribution is the complementary polarization pattern,
\(\mathcal E_M(\theta)=Q(1+\cos4\theta)/(2\pi)\), in the same \(C_T\) normalization. Hence a parity-even CFT has

\[
\mathcal E_{xy}(\theta)
=\frac{Q}{2\pi}\left(1-\frac{t_4}{4}\cos4\theta\right),
\qquad
\rho_{xy}(q)=\frac{Q^3}{256}(n_s+n_M).
\]

At the free-scalar null angle \(\theta=0\), the unnormalized weighted spectral density is exactly

\[
\boxed{
W_{xy}(q;0)=\rho_{xy}(q)\mathcal E_{xy}(0)
=\frac{Q^4}{256\pi}n_M .
}
\]

Thus, if \(n_M=b+O(N^{-1})\),

\[
\boxed{
b=\frac{256\pi}{Q^4}
\left.W_{xy}(q;0)\right|_{N^0}.
}
\]

There is no denominator correction at this order: the leading null-angle numerator vanishes.

## Flavor and phase-space reduction

Suppose the complete leading four-scalar form factor is written

\[
\mathcal M_{a_1a_2a_3a_4}
=\frac1N\left[
\delta_{a_1a_2}\delta_{a_3a_4}A_{12;34}
+\delta_{a_1a_3}\delta_{a_2a_4}A_{13;24}
+\delta_{a_1a_4}\delta_{a_2a_3}A_{14;23}
\right].
\]

The diagonal flavor sums are \(N^2\); crossed flavor sums are only \(N\). Therefore the leading inclusive square consists of the three diagonal pairing squares. With all momenta labeled and the factor \(1/4!\), symmetry of the three pairings gives

\[
W_4(q;0)
=\frac18\int d\Phi_4\,|A_{12;34}|^2
\sum_{i=1}^4E_i\delta_{2\pi}(\theta_i)+O(N^{-1}).
\]

If \(A_{12;34}\) is symmetric under exchanging the two members of either pair and exchanging the pairs, all four detected-particle terms have the same integral. It follows that

\[
\boxed{
b_{\rm cut}
=\frac{128\pi}{Q^4}\int d\Phi_4\,
|A_{12;34}|^2E_1\delta_{2\pi}(\theta_1).
}
\]

Fix \(p_1=(e,e,0)\). The remaining total momentum is
\(P=q-p_1\), with \(P^2=Q(Q-2e)\) and \(0<e<Q/2\). Since
\(d\Pi(p_1)=de\,d\theta_1/(8\pi^2)\),

\[
\boxed{
b_{\rm cut}
=\frac{16}{\pi Q^4}
\int_0^{Q/2}e\,de\int d\Phi_3(P)\,|A_{12;34}|^2.
}
\]

The total massless three-particle phase volume is constant:

\[
\Phi_3(P)=\frac1{16\pi}.
\]

One useful explicit parameterization sets \(m=\sqrt{(p_3+p_4)^2}\) and factorizes into two decays:

\[
d\Phi_3(P)=\frac{dm\,d\alpha\,d\beta}
{64\pi^3\sqrt{P^2}},
\quad
0<m<\sqrt{P^2},\quad
0<\alpha,\beta<2\pi.
\]

The two angles are the rest-frame decay angles at the two stages. Lorentz boosts then reconstruct the three momenta in the source frame. At \(Q=1\), the reduction is

\[
b_{\rm cut}=\frac1{\pi^2}
\int_0^{1/2}e\,de\,
\left\langle |A_{12;34}|^2\right\rangle_{\Phi_3},
\]

where the angle brackets denote the normalized three-body phase-space average.

## Leading-channel counting

The leading \(T\to2k\phi\) amplitude scales as \(N^{1-k}\): an induced \(T\sigma^k\) vertex has size \(N^{1-k/2}\), and its \(k\) pair-creation vertices contribute \(N^{-k/2}\). External emission diagrams have the same counting. The leading flavor sum is \(N^k\), so the inclusive square scales as \(N^{2-k}\). Consequently, beyond the two-particle channel, only four scalar particles contribute at order \(N^0\).

The two-particle virtual correction has no independent null-angle contribution. Rotational covariance at source rest makes the \(T_{xy}\to\phi\phi\) matrix element proportional to \(p_xp_y\) times a scalar form factor. It vanishes for a particle emitted along the \(x\) axis, including with a rotationally invariant scalar-mass regulator. This statement does not require the correction to the form factor to be small or real.

The four-particle amplitude must include both the external scalar-emission terms and the induced \(T\sigma\sigma\) triangle. Squaring only an external-emission subset would miss contributions at the same order and would not respect the metric Ward identity.

The auxiliary line is not a stable massive particle. In the convention of the stress notes, \(D_E(k)=16|k|\), while the physical Hermitian scalar is \(i s\). Its positive leading spectral density at timelike invariant mass \(m\) is \(32m\). Resolving it into two scalar particles gives the same result:

\[
\frac1{2!}\sum_{a,b}\frac{\delta_{ab}^2}{N}
\Phi_2(m)|D(m)|^2
=\frac12\frac1{4m}(256m^2)=32m.
\]

Thus the two-scalar cut reproduces the auxiliary continuum spectral density with its exact normalization. For energy flow, that continuum must be measured through its resolved massless pair; treating it as a single massive final particle would give the wrong angular observable.

## Detector-line identity at fixed order

The on-shell identity can be derived directly in \(2+1\) dimensions. Write a leading scalar cut field as

\[
\phi(t,\mathbf x)=\int d\Pi(p)
\left[a(p)e^{-ip\cdot x}+a^\dagger(p)e^{ip\cdot x}\right].
\]

First smear the source into a finite-energy outgoing packet. Put \(x=(R+v,R\mathbf n)\), take \(R\to\infty\) at fixed retarded time \(v\), and only afterwards integrate over \(v\). Stationary phase in the momentum angle gives

\[
\phi_{\rm out}(R+v,R\mathbf n)
=\frac1{2(2\pi)^{3/2}\sqrt R}
\int_0^\infty\frac{d\omega}{\sqrt\omega}
\left[e^{-i\pi/4}a(\omega\mathbf n)e^{-i\omega v}
+e^{i\pi/4}a^\dagger(\omega\mathbf n)e^{i\omega v}\right]
o(R^{-1/2}).
\]

The other angular stationary point is an incoming wave arriving at retarded time of order \(-2R\); it is absent in this ordered outgoing limit. Reversing the null limit and the retarded-time integration would incorrectly retain it.

The leading outgoing flux is \(T^{0r}=(\partial_v\phi)^2\). Inserting the expansion, normal ordering, and using the retarded-time Fourier delta function yields

\[
\boxed{
\mathcal E(\mathbf n)
=\frac1{8\pi^2}\int_0^\infty d\omega\,
\omega\,a^\dagger(\omega\mathbf n)a(\omega\mathbf n).
}
\]

Equivalently, the scalar line crossing the detector obeys the distributional identity

\[
\boxed{
\langle0|\phi(y)\mathcal E(\mathbf n)\phi(z)|0\rangle_0
=\int d\Pi(p)\,E_p\,
\delta_{2\pi}(\theta_p-\theta_{\mathbf n})
e^{-ip\cdot(y-z)}.
}
\]

The limit is understood against the source wave packets; the sharp source momentum is taken afterwards. This fixes the energy weight and all factors in the inclusive formula without an interacting-particle assumption.

In the local finite-\(u\) scalar action, the off-diagonal flux operator is bilinear:

\[
T^{0r}
=-\partial_t\phi_i\,\partial_r\phi_i
+\text{improvement}.
\]

The potential and the scalar mass counterterm have no \(0r\) component. The improvement is a second retarded-time derivative in the outgoing limit; its integral vanishes for the smeared finite-energy source. Renormalized wavefunction factors and local stress counterterms multiply the two-particle null form factor or this integrated total derivative, and therefore produce no separate order-\(N^0\) flux at the selected angle.

Apply the Schwinger–Keldysh largest-time sum to the fixed-order Wightman diagrams before taking the detector limit. The displayed identity replaces each scalar cut line passing through the detector by its energy weight. Cutting a resummed auxiliary propagator obeys the Dyson cut identity: its discontinuity is the product of the two external resummed propagators and the scalar-bubble discontinuity between them. The preceding spectral check resolves that bubble into its two massless scalar momenta with the same energy weights. Hence the detector can land inside a bubble chain, but that is already part of the resolved four-particle inclusive sum; it is not an additional final species or a new light-ray insertion.

Together with the leading-multiplicity counting and the exact two-particle null above, this leaves precisely the complete four-scalar source amplitude at order \(N^0\). The source-induced \(Tss\) triangle is essential to this statement. There is no separate unevaluated detector vertex at this order.

## Global endpoint bound for the candidate form factor

Write \(m_{ij}=\sqrt{(p_i+p_j)^2}\), \(K_{12}=p_1+p_2\), and \(d_i=(q-p_i)^2\). The candidate full pairing amplitude obtained by differentiating the resummed four-point function is

\[
\begin{aligned}
A_{12;34}=32\bigg[
&m_{12}\left(\frac{p_{3x}p_{3y}}{d_3}
+\frac{p_{4x}p_{4y}}{d_4}\right)
+m_{34}\left(\frac{p_{1x}p_{1y}}{d_1}
+\frac{p_{2x}p_{2y}}{d_2}\right)\\
&-K_{12,x}K_{12,y}
\frac{2Q+m_{12}+m_{34}}{(Q+m_{12}+m_{34})^2}
\bigg].
\end{aligned}
\]

The overall phase is immaterial for this note. This section bounds the displayed expression; it does not independently establish its relative sign or its full cut matching.

The detector sets \(p_{1y}=0\), so its external-emission term vanishes. For \(i=2,3,4\), put
\(E_{\rm other}=Q-E_i-e\), the sum of energies excluding \(p_1,p_i\). Momentum conservation and \(\sin^2\theta\leq2(1-\cos\theta)\) imply

\[
\begin{aligned}
p_{iy}^2
&=\left(\sum_{j\ne1,i}E_j\sin\theta_j\right)^2\\
&\leq2E_{\rm other}\sum_{j\ne1,i}E_j(1-\cos\theta_j)
\leq\frac{E_{\rm other}}e\,d_i.
\end{aligned}
\]

The pair mass multiplying emission from leg \(i\) is a subset of the positive-energy momenta in \(q-p_i\), so \(m_{\rm pair}^2\leq d_i\). Therefore

\[
\left|m_{\rm pair}\frac{p_{ix}p_{iy}}{d_i}\right|
\leq E_i\sqrt{\frac{E_{\rm other}}e}.
\]

This removes every apparent collinear \(d_i^{-1}\) divergence in one estimate. The sum of the three terms is at most \(Q\sqrt{Q/e}\).
For the induced triangle, the two pair systems have relative spatial momentum at most \(Q/2\), and \(m_{12}+m_{34}\leq Q\). Consequently its absolute value is at most \(3Q/8\).
Altogether

\[
\boxed{
|A_{12;34}|\leq32Q
\left(\sqrt{\frac Qe}+\frac38\right).
}
\]

Since the detected measure is \(e\,de\) and \(\Phi_3\) is finite, this is an integrable majorant at \(e=0\), uniform over all internal collinear limits. It also controls \(e\to Q/2\); the vanishing invariant mass of the remaining three-particle system introduces no divergent total phase volume.

## Critical limit and scope

The fixed-order identification is made in the renormalized large-\(N\) expansion of the local theory, not through exact finite-\(N\) LSZ. At finite \(u\), the critical channel masses in the source amplitude are dressed by

\[
f_u(m)=\frac1{1-8im/u},\qquad |f_u(m)|\leq1.
\]

Each external-emission term has the corresponding single factor, and the induced triangle has their product. The endpoint majorant therefore holds uniformly in positive \(u\). It justifies the \(Q/u\to0\) critical limit of the inclusive real contribution by dominated convergence. A rotational infrared prescription can be retained while organizing the cut sum; the two-particle null is exact before its removal, and the remaining real integral has no uncanceled soft or collinear divergence.

The coefficient to be extracted is the detector functional of the renormalized order-\(N^0\) critical Wightman \(TTT\) distribution. Stress conservation and conformal symmetry restrict that distribution to the fixed parity-even tensor structures. The detector is a linear functional of their coefficients. The cut calculation above evaluates this fixed-order functional, so within the standard asymptotic \(1/N\) framework,

\[
\boxed{b=b_{\rm cut}.}
\]

It is unnecessary to exchange an exact finite-\(N\) detector limit with an infinite summed \(1/N\) series. Indeed, the exact critical \(\phi\) field has an anomalous dimension and no isolated scalar LSZ pole, and no such nonperturbative particle statement is claimed. The result has the same perturbative scope as the other large-\(N\) CFT coefficients in this research unit. Numerical quadrature error and finite-\(N\) remainder control remain separate questions.
