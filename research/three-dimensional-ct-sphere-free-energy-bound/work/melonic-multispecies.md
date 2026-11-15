# Positive cubic Yukawa network bound

Status, 2026-11-15: the spin-two residue extends from the earlier single-species model to an arbitrary finite network of positive cubic melonic Yukawa interactions. The total leading stress coefficient becomes a sum of explicit scalar and Dirac response functions. Analytic bounds on those functions and a sphere decomposition over the interaction vertices prove a positive leading target gap for the entire stated network class. This remains a saddle result, with finite-rank admissibility and remainders unresolved. The new derivation awaits independent review.

## Result and scope

Take finitely many real scalar species $\sigma_a$, with multiplicities $M_a$, and two-component Dirac species $\psi_i$, with multiplicities $N_i$. All multiplicities grow at fixed positive ratios. The active interactions are independent flavor-disordered cubic Yukawa vertices

\[
e=(a;i,j):\qquad \sigma_a\bar\psi_i\psi_j+\text{Hermitian conjugate},
\]

with the diagonal $i=j$ case understood in the Hermitian-coupling convention of [the original GNY model](melonic-candidate.md). The interaction graph may have cycles, repeated vertices, and different conformal dimensions at different species. A vertex has one scalar incidence and two fermion incidences, counted twice when $i=j$.

Assume a symmetry-preserving replica-diagonal conformal saddle with positive effective weights for every active melon, no additional leading interactions, and the same regulator, critical source tuning, and full sphere normalization for the metric and sphere observables. The local coupling samples are not identified with their disorder ensemble. Let $F^{(0)}$ and $C_T^{(0)}$ denote the leading large-rank observables; actual quenched observables require $\overline F=F^{(0)}+o(N)$ and $\overline C_T=C_T^{(0)}+o(N)$ under the saddle assumptions.

For the active fields, suppose

\[
\frac12<\eta_a:=\Delta_{\sigma_a}<1,
\qquad
1<x_i:=\Delta_{\psi_i}<\frac32,
\qquad
\eta_a+x_i+x_j=3\quad(e=(a;i,j)).
\tag{1}
\]

These are the strict unitary dimension ranges implied by an interacting cubic vertex. Define $M_{\rm tot}=\sum_aM_a$ and $N_{\rm tot}=\sum_iN_i$, with $N_{\rm tot}$ counting Dirac rather than Majorana fields. Then

\[
\boxed{
\frac{C_T^{(0)}}{C_{T,s}}\leq M_{\rm tot}+2N_{\rm tot},
\qquad
F^{(0)}\geq M_{\rm tot}F_s+N_{\rm tot}D(5/4),
}
\tag{2}
\]

where $C_{T,s}=3/(32\pi^2)$ and $D$ is the generalized-free Dirac sphere function defined below. Consequently,

\[
\boxed{
F^{(0)}-k_sC_T^{(0)}
\geq [D(5/4)-2F_s]N_{\rm tot}
>\frac{21}{1000}N_{\rm tot}>0.
}
\tag{3}
\]

The exact coefficient in the first lower bound is $0.0243044579179221\ldots$. The rational constant in the second bound uses an analytic chord estimate and elementary constant enclosures, rather than a numerical integral. It is deliberately weaker.

Disconnected active components add. Decoupled free scalars preserve the result with zero additional target gap; free Dirac fields add $2(F_M-F_s)>0$. The strict result concerns components containing an active Yukawa interaction. No claim is made for arbitrary nonpositive or correlated melon weights, other leading vertices, a nonlocal kinetic theory, or an unstable replica saddle.

## Positive vertex allocation

Let $B(\eta)$ and $D(x)$ be the one-real-scalar and one-Dirac sphere determinant functions from [Fraser-Taliente–Wheater, arXiv:2412.10499v1](https://arxiv.org/html/2412.10499v1), retained in the [unit's source](../input/arxiv-2412.10499v1/source/00-MelonicFExtremisation.tex). Set

\[
b_a=-B'(\eta_a)>0,\qquad d_i=-D'(x_i)>0.
\]

The leading sphere functional and its constrained stationarity equations are

\[
F^{(0)}=\sum_aM_aB(\eta_a)+\sum_iN_iD(x_i),
\]

\[
\boxed{
M_ab_a=\sum_{e\ni a}p_e,
\qquad
N_id_i=\sum_e\nu_{ie}p_e,
\qquad p_e>0.}
\tag{4}
\]

Here $\nu_{ie}$ counts fermion incidences. The $p_e$ are the positive on-shell melon weights, equivalently the positive Lagrange multipliers in the marginality-constrained sphere functional. Their positivity is part of the stated class, not inferred from an arbitrary formal stationary point.

For each vertex $e=(a;i,j)$ allocate

\[
M_{a,e}=\frac{p_e}{b_a},\qquad
N_{i,e}=\frac{p_e}{d_i},\qquad
N_{j,e}=\frac{p_e}{d_j}.
\tag{5}
\]

A repeated fermion incidence receives two copies. These auxiliary positive real numbers need not be integer flavor counts; they decompose a functional and do not posit separate full QFTs. Equation (4) shows that the allocated multiplicities sum to the original ones.

The [mixed-Yukawa sphere theorem](melonic-mixed-saddle.md) proves that, for any positive triple $(M,N_1,N_2)$, the function

\[
M B(\eta)+N_1D(x)+N_2D(y),
\qquad\eta+x+y=3,
\]

has a unique interior stationary point, which is its global maximum on the unitary dimension triangle. For the multiplicities (5), its stationary equations are all equal to $p_e$, so its maximum occurs at exactly the dimensions of that vertex in the original network. Comparing with the allowed boundary trial point $(\eta,x,y)=(1/2,5/4,5/4)$ gives

\[
M_{a,e}B(\eta_a)+N_{i,e}D(x_i)+N_{j,e}D(x_j)
\geq M_{a,e}F_s+(N_{i,e}+N_{j,e})D(5/4).
\]

Summation over vertices proves the sphere bound in (2), without requiring the network's full constrained sphere functional to be globally concave or to have a unique stationary point. The same vertex proof supplies additional nonnegative asymmetry terms when useful.

## Universal spin two blocks

The single-species Fourier reduction extends because the rung seen by fermion $i$ has dimension $\eta_a+x_j=3-x_i$ at every incident vertex. Define

\[
C_s(z)=2^{3-2z+s}\pi^{3/2}
\frac{\Gamma(3/2-z+s)}{\Gamma(z)},
\qquad
c(x)=2^{3-2x}\pi^{3/2}
\frac{\Gamma(2-x)}{\Gamma(x+1/2)}.
\]

For exchanged dimension $h$ and spin two, put

\[
a_i=x_i+\frac{3-h}{2},\qquad
T(a)=C_2(a)
\begin{pmatrix}7-2a&0\\-2&-2(a-1)\end{pmatrix},
\qquad
J=\begin{pmatrix}1&2\\0&-1\end{pmatrix}.
\]

The fermion block is

\[
\boxed{
A_i(h)=-\frac{c(x_i)}{c(3-x_i)}
T(a_i)^{-1}J\,T(a_i+3-2x_i).}
\tag{6}
\]

The scalar block, with $\tau=h-2$, is

\[
\boxed{
B_a(h)=-\frac{C_0(\eta_a)}{C_0(3-\eta_a)}
\frac{C_2(3-\eta_a-\tau/2)}{C_2(\eta_a-\tau/2)}.}
\tag{7}
\]

Neither block depends on which partner shares the vertex. Formula (6) may contain the algebraic combination $3-2x_i<1/2$; it is a rung exponent, not the dimension of an additional physical scalar.

Normalize the bilocal fluctuations by their respective propagator amplitudes. Each fermion has a two-component parity-even structure vector $v_i$ and each scalar a component $c_a$. With $e_1=(1,0)^T$ and $r=(1,1)$, the full ladder acts as

\[
(Kv)_i=A_i(h)\sum_{e=(a;i,j)}\alpha_{ie}(v_j+e_1c_a),
\qquad
(Kc)_a=B_a(h)\sum_{e=(a;i,j)}\beta_{ae}\,r(v_i+v_j),
\tag{8}
\]

where fermion incidences are counted in

\[
\alpha_{ie}=\frac{\nu_{ie}p_e}{N_id_i},\qquad
\beta_{ae}=\frac{p_e}{M_ab_a},
\qquad\sum_e\alpha_{ie}=\sum_e\beta_{ae}=1.
\]

For a self-edge, (8) contains $v_i$ as its partner and two equal terms in the scalar row. Thus both variations of the fermion bubble remain present. No orientation factor is fitted to the Ward root.

## Stress eigenvector and residue

At $h=3$, (6) simplifies to the positive matrix

\[
A(x)=\begin{pmatrix}
-\dfrac{(x-1)(2x-3)}{(x-2)(2x-7)}&-\dfrac{4(x-1)}{2x-7}\\[5pt]
\dfrac4{(x-2)(2x-7)}&\dfrac{2x-3}{2x-7}
\end{pmatrix},
\qquad B(\eta)=\frac\eta{3-\eta}.
\tag{9}
\]

Its two useful identities are

\[
A(x)\binom{2-x}{1}=\binom{x-1}{1},
\qquad
\ell(x)A(x)=(x,x-3/4),
\quad \ell(x)=(3-x,9/4-x).
\tag{10}
\]

Therefore the full right and left stress eigenvectors are

\[
R_i=\binom{x_i-1}{1},\qquad R_a=\eta_a,
\]

\[
L_i=N_id_i\ell(x_i),\qquad
L_a=M_ab_a(3-\eta_a).
\tag{11}
\]

For example, each incoming fermionic right-vector combination is $R_j+e_1R_a=(2-x_i,1)^T$, by (1). On the left, each edge contributes $p_e[\ell(x_i)A(x_i)+\eta_a r]=p_e\ell(x_j)$, and its scalar column receives $p_e(x_i+x_j)=p_e(3-\eta_a)$. Equation (4) then proves $KR=R$ and $LK=L$.

For a connected active network, $K(3)$ is nonnegative and irreducible on these components. All entries of $R$ are positive. Perron–Frobenius therefore makes eigenvalue one simple. A disconnected network is handled componentwise. This proves the needed stress projector rather than assuming that an arbitrary kernel eigenvalue belongs to the total stress tensor.

The scalar diagonal resolvent has the pole

\[
[(1-K(h))^{-1}]_{aa}
\sim-\frac{R_aL_a}{(h-3)LK'(3)R}.
\]

The [Ward-normalized scalar spectral density](melonic-stress-residue.md) is

\[
\rho_\eta=\frac{45\pi}{64}
\frac{\Gamma(3/2-\eta)^2\Gamma(\eta-1/2)\Gamma(\eta+1)}
{\Gamma(\eta)^2\Gamma(5/2-\eta)\Gamma(4-\eta)}.
\]

With the external scalar seed normalized by $1/M_a$, its stress residue gives

\[
\frac{C_T^{(0)}}{C_{T,s}}
=\frac{3\eta_a^2M_a}{2\rho_{\eta_a}}
\frac{LK'R}{R_aL_a}
=\boxed{\frac{64}{5\pi^2}LK'(3)R.}
\tag{12}
\]

The final equality uses $3\eta/(2\rho_\eta b(\eta)(3-\eta))=64/(5\pi^2)$. The result is independent of the chosen external scalar species, as required for one total translation-generating stress tensor.

## Additive response identity

Define

\[
p(x)=\frac12[\psi(x+1/2)+\psi(3-x)-\psi(7/2-x)-\psi(x)],
\]

\[
q(\eta)=\frac12[\psi(1+\eta)+\psi(5/2-\eta)-\psi(4-\eta)-\psi(\eta-1/2)],
\quad f(x)=4x^2-12x+3.
\]

Differentiating the Fourier blocks at $h=3$ gives

\[
\ell(x)A'(x)\binom{2-x}{1}
=-\frac{f(x)}4p(x)
-\frac{(2x-3)f(x)}{8(x-2)(x-1)},
\qquad B'_a(3)=B_a(3)q(\eta_a).
\tag{13}
\]

Here $A'$ denotes the exchanged-dimension derivative of (6), with $x$ held fixed. The derivative must not be taken merely along the rational matrix (9), which has already been specialized to $h=3$.

Inserting (13) into (12), then using

\[
\sum_aM_ab_a\eta_a
+\sum_iN_id_i(x_i-3/2)
=\sum_ep_e(\eta_a+x_i+x_j-3)=0,
\tag{14}
\]

produces the main stress identity

\[
\boxed{\frac{C_T^{(0)}}{C_{T,s}}
=\sum_aM_aT_b(\eta_a)+\sum_iN_iT_f(x_i),}
\tag{15}
\]

\[
T_b(\eta)=\frac{64\eta b(\eta)}{5\pi^2}
[(3-\eta)q(\eta)+1],
\]

\[
T_f(x)=d(x)\left[
-\frac{16f(x)}{5\pi^2}p(x)
+\frac8{\pi^2}\left(\frac1{x-1}+\frac1{x-2}\right)
\right].
\]

These functions are constituent terms in the local interacting stress response. They are not stress coefficients assigned independently to nonlocal generalized-free fields. The cancellation (14) and the total-stress projector are essential to their interpretation.

The [constituent bound](melonic-constituent-bound.md) proves analytically

\[
0\leq T_b(\eta)\leq1,\qquad
0\leq T_f(x)\leq2,
\]

on the full intervals in (1), with explicit positive deficits away from the free endpoints. This proves the stress half of (2), and hence (3).

## Two different fermion species

A single off-diagonal interaction has a five-component rather than three-component ladder:

\[
K(h)=\begin{pmatrix}
0&A_x&A_xe_1\\
A_y&0&A_ye_1\\
B_\eta r&B_\eta r&0
\end{pmatrix}.
\]

The scalar Schur complement $\kappa(h)$ gives

\[
\kappa'(3)=q(\eta)
+\frac{f(x)p(x)+f(y)p(y)}{4(x+y)(x+y-3)}
+R(x,y),
\]

\[
R(x,y)=\frac{8x^2y^2-24x^2y+16x^2-24xy^2+62xy-33x+16y^2-33y+12}
{8(x-2)(x-1)(x+y)(y-2)(y-1)}.
\]

The useful cancellation behind (15) is particularly explicit here:

\[
\eta(x+y)R(x,y)
=\eta+\frac58\left[
\frac1{x-1}+\frac1{x-2}+\frac1{y-1}+\frac1{y-2}\right].
\]

Setting $x=y$ recovers the earlier single-species residue with $N=N_1+N_2$. The asymmetric point $(\eta,x,y)=(3/5,11/10,13/10)$ has $N_1/M=3/8$, $N_2/M=0.154919610234237\ldots$, and $C_T^{(0)}/(MC_{T,s})=1.63293183848747\ldots$. This is an illustration of the analytic formula, not a finite-rank CFT construction.

## Continuation and limitation

The [diagonal-network derivation](melonic-diagonal-network.md) gives a complementary, simpler reduction when every vertex is $\sigma_a\bar\psi_i\psi_i$: connectedness forces common dimensions, and a reversible species kernel projects the stress response onto the old total-ratio result. The present theorem allows distinct fermion dimensions and covers arbitrary positive cubic networks through (12)–(15).

The [companion calculation](melonic-multispecies.py) checks the elementary constant enclosure in (3) and illustrates the asymmetric residue. Its [saved output](melonic-multispecies.json) gives the rigorous chord-based constant $0.021886422144>21/1000$. Run it from the repository root with

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/melonic-multispecies.py
```

The new theorem needs no scan over the continuous dimension domain or over interaction graphs. Its proof remains conditional on the conformal melonic framework, common metric/source normalization, positive active weights, and stable saddle. It supplies no finite-rank remainder, no automatic infrared completion for a random coupling sample, and no universal proof for all local three-dimensional CFTs.

The subsequent [scalar network theorem](melonic-scalar-network.md) covers positive scalar-cubic auxiliary vertices and combines them with the present Yukawa vertices. It tracks the raw scalar response and the marginality-dependent response shifts separately, so mixed networks inherit a leading gap without assigning the Yukawa-only shift to an entire scalar sector. The same finite-rank and physical-completion qualifications remain.
