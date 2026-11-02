# Sextic collider normalization

Status, 2026-11-01: normalization, convergence, flavor transfer, and leading large-rank completeness for the sextic scalar collider cut. The dimensionless phase-space integral is bounded analytically in [sextic-collider.md](sextic-collider.md), sufficiently to determine the leading stronger-gap sign; its exact value is not claimed. This note does not assume exact finite-\(N\) scalar asymptotic states; it uses the fixed-order Wightman cutting prescription established in [collider-cut-normalization.md](collider-cut-normalization.md).

## Source amplitude

Take a real scalar with interaction \(\lambda\phi^6/6!\), and use the source \(T_{xy}\) at rest-frame momentum \(q=(Q,0,0)\). The detector points along \(x\). The first connected six-scalar source amplitude is, up to a common phase,

\[
\boxed{
{\cal A}_6(p_1,\ldots,p_6)
=2\lambda\sum_{i=1}^{6}
\frac{p_{ix}p_{iy}}{(q-p_i)^2}.
}
\]

The six terms select the scalar emitted directly from the bilinear source. Its other line joins the sextic vertex. The factor two is the ordinary stress vertex, not an extra final-state multiplicity.

There is no first-order off-diagonal insertion of the potential: varying its metric factor gives a trace, zero for \(h_{xy}\). The conformal-improvement vertex is proportional to \(q_xq_y=0\). A one-vertex contraction producing four or two outgoing scalars contains a tadpole; the quartic and mass counterterms remove those channels at the tuned tricritical point. Multiplicative wavefunction/stress counterterms act on the two-scalar Born form factor, which vanishes at this detector angle. Coupling counterterms affect the six-body squared amplitude only beyond order \(\lambda^2\).

Thus, at the first nonzero order, the complete real cut is the six-scalar channel. The two-particle virtual flux is zero in the selected polarization. This is the same reason the positive cut can be used without a cancellation against a divergent virtual contribution at that angle.

## Phase-space factor

Use

\[
d\Phi_m(q)
=(2\pi)^3\delta^{(3)}\!\left(q-\sum_i p_i\right)
\prod_i\frac{d^2p_i}{(2\pi)^2\,2E_i}.
\]

The collider normalization from the one-scalar stress spectral density is

\[
n_M=\frac{256\pi}{Q^4}W_{xy}(q;0).
\]

The six identical final scalars contribute \(1/6!\). Their six equal detector terms give

\[
\boxed{
n_M\big|_{\lambda^2}
=\frac{256\pi}{5!\,Q^4}
\int d\Phi_6(q)\,
|{\cal A}_6|^2E_1\delta_{2\pi}(\theta_1).
}
\]

In particular, the source amplitude already includes \(\lambda\); it must not be inserted again outside the squared amplitude.

Set \(Q=1\) and \(p_1=(e,e,0)\). The detected particle measure is \(e\,de/(8\pi^2)\), and its term in the source sum is identically zero. Define

\[
S=\sum_{i=2}^{6}\frac{p_{ix}p_{iy}}{1-2E_i}.
\]

Then

\[
n_M\big|_{\lambda^2}
=\frac{16\lambda^2}{15\pi}
\int_0^{1/2}e\,de\int d\Phi_5(q-p_1)\,S^2.
\]

The massless \(m\)-body volume in \(2+1\) dimensions is

\[
\Phi_m(Q)=\frac{Q^{m-3}}
{4^{m-1}(m-2)!\,\pi^{m-2}}.
\]

It follows recursively from
\(\Phi_2(Q;m,0)=1/(4Q)\) and
\(\Phi_m(Q)=\int_0^{Q^2}ds\,\Phi_2(Q;\sqrt{s},0)\Phi_{m-1}(\sqrt{s})/(2\pi)\).
In particular,

\[
\Phi_5(q-p_1)=\frac{1-2e}{1536\pi^3}.
\]

If brackets denote its normalized five-body measure, this gives

\[
\boxed{
\frac{n_M}{\gamma_\phi}\bigg|_{\lambda^2}
=256\int_0^{1/2}e(1-2e)\,de\,
\left\langle S^2\right\rangle_5,
\qquad
\gamma_\phi=\frac{\lambda^2}{368640\pi^4}.
}
\]

## Convergence

The contact amplitude lacks the auxiliary pair-mass numerator that softened the quartic-vector cut, so its convergence must be established anew. Put \(d_i=1-2E_i\). At fixed detected \(p_1=(e,e,0)\), momentum conservation implies, for \(i=2,\ldots,6\),

\[
p_{iy}^2\leq\frac{E_{\rm rest}\,d_i}{e},
\qquad E_{\rm rest}=1-e-E_i.
\]

This follows from positivity of the recoil invariant and the elementary bound \(\sin^2\theta\leq2(1-\cos\theta)\). Thus

\[
e\left(\frac{p_{ix}p_{iy}}{d_i}\right)^2
\leq\frac{E_i^2E_{\rm rest}}{d_i}.
\]

Cauchy–Schwarz bounds \(S^2\) by five times the sum of these five squares. To integrate one term, isolate scalar \(i\) from the remaining five-body phase space. The other four scalars have total momentum \(K=q-p_1-p_i\), with

\[
0\leq K^2\leq(q-p_i)^2=d_i,
\qquad
\Phi_4(K)=\frac{\sqrt{K^2}}{128\pi^2}.
\]

The possible collinear singularity is therefore bounded by \(d_i^{-1/2}\), integrable as \(E_i\to1/2\). The factor \(e\) has already canceled the possible \(1/e\) in the bound, leaving an ordinary integrable \(de\) endpoint. All remaining energy and angular factors lie in compact ranges. This proves absolute convergence of the six-body null-angle cut, including simultaneous soft and collinear limits. It is not a numerical cutoff assumption.

## General flavor tensor

For

\[
V=\frac1{6!}\lambda_{a_1\cdots a_6}
\phi_{a_1}\cdots\phi_{a_6},
\]

with completely symmetric real \(\lambda\), the total stress source is flavor diagonal. Every attachment to the sextic vertex has the same flavor tensor. Hence

\[
{\cal A}_{a_1\cdots a_6}
=2\lambda_{a_1\cdots a_6}S,
\]

and the inclusive flavor sum replaces \(\lambda^2\) by
\(\|\lambda\|^2=\lambda_{a_1\cdots a_6}\lambda_{a_1\cdots a_6}\).

The equation of motion fixes the corresponding anomalous-dimension matrix. With \(C_\phi=1/(4\pi)\),

\[
12(\gamma_\phi)_{ij}C_\phi
=\frac1{5!}\lambda_{i a_2\cdots a_6}
\lambda_{j a_2\cdots a_6}C_\phi^5,
\]

so

\[
(\gamma_\phi)_{ij}
=\frac{\lambda_{i a_2\cdots a_6}
\lambda_{j a_2\cdots a_6}}{368640\pi^4}.
\]

Tracing supplies precisely the same norm. If the scalar phase-space result is denoted \({\cal R}_6\), then

\[
\boxed{
n_M={\cal R}_6\,\operatorname{tr}\gamma_\phi
\quad\text{at order }\lambda^2.
}
\]

There is no additional factor of the number of flavors in this relation.

For the convention \(g_6(\phi_i\phi_i)^3/(6N^2)\),

\[
\lambda_{a_1\cdots a_6}
=\frac{8g_6}{N^2}
\sum_{\text{15 pairings}}\delta_{a_i a_j}\delta_{a_k a_l}\delta_{a_m a_n}.
\]

The pairing tensor has squared norm \(15N(N+2)(N+4)\). Consequently

\[
\|\lambda\|^2=\frac{960g_6^2(N+2)(N+4)}{N^3},
\qquad
\operatorname{tr}\gamma_\phi
=\frac{g_6^2(N+2)(N+4)}{384\pi^4N^3}
=N\gamma_\phi.
\]

This reproduces the normalization in [sextic-vector.md](sextic-vector.md).

## Completeness at fixed sextic coupling and large rank

The null detector provides a simpler all-coupling counting argument than a general three-stress graph. Consider a connected source amplitude \(T_{xy}\to2k\) leading scalar quanta with \(V\geq1\) sextic vertices. Resolve every sextic tensor into its three Kronecker pairings. There are \(3V+1\) flavor-pair slots, \(k\) open index paths ending on pairs of external flavors, and \(L\) closed index loops.

One-slot closed loops are tuned tadpoles and are absent. The stress slot also forces one additional slot beyond the naive minimum:

* If it lies on an open path, that path must contain at least two slots. Otherwise the source contracts directly to two external scalars and is disconnected from the interactions.
* If it lies on a closed loop, that loop must contain at least three slots. A two-slot stress–interaction loop is the transverse-traceless two-point subgraph \(\langle T_{xy}\phi^2\rangle\), which vanishes.

Therefore

\[
2L+k+1\leq3V+1,\qquad
L\leq\left\lfloor\frac{3V-k}{2}\right\rfloor.
\]

The amplitude scales as \(g_6^V N^{L-2V}\), and its flavor-summed square is bounded by

\[
N^{2L-4V+k}\leq N^{-V}.
\]

At \(V=1\), only the connected \(k=3\) tree survives critical tadpole subtraction. It gives the absolute \(g_6^2/N\) null flux. For \(V\geq2\), real squared amplitudes are \(O(N^{-2})\) or smaller. Their interference with the \(V=1,k=3\) amplitude is also \(O(N^{-2})\): its exponent is

\[
1+\left\lfloor\frac{3V-3}{2}\right\rfloor-2V\leq-2.
\]

The two-particle channel can have larger virtual terms, but its null-angle stress form factor is zero. Thus the complete leading absolute \(N^{-1}\) fermion-structure coefficient at fixed \(g_6=O(1)\) is determined by the same sextic tree cut:

\[
\boxed{
n_M={\cal R}_6\,N\gamma_\phi+O(N^{-2})
=\frac{{\cal R}_6\,g_6^2}{384\pi^4N}+O(N^{-2}).
}
\]

At the proposed Pisarski root \(g_{6,*}=192+O(N^{-1})\), this becomes
\(n_M=96{\cal R}_6/(\pi^4N)+O(N^{-2})\).
As in the existing sextic analysis, this transfer assumes the ordinary conformal large-\(N\) expansion about the tuned vacuum, not a nonperturbative existence theorem. A generic weak sextic coupling at exactly three dimensions is not itself an exactly marginal conformal manifold; the weak-coupling calculation first determines the diagram coefficient, and the index argument supplies its controlled large-rank use.
