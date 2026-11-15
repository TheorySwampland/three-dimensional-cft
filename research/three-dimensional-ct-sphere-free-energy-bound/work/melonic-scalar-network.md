# Scalar cubic melonic network gap

Status, 2026-11-15: a new scalar comparison proves a positive leading sphere-to-stress gap for every stated positive scalar-cubic melonic network in the unitary dimension range. It includes the bounded sum-of-squares quartic model with an extensive number of auxiliary channels, which is distinct from the earlier fixed-number critical-vector calculation. A controlled-series interval certificate supplies the only non-elementary comparison step. The result also combines with the previous Yukawa theorem to cover mixed positive cubic networks. All statements remain at the conformal-saddle level; finite-rank completion and remainders remain unresolved. The derivation awaits independent review.

## Local candidate and normalization

[Chang–Colin-Ellerin–Peng–Rangamani, arXiv:2112.09157v2](https://arxiv.org/html/2112.09157v2), gives a scalar disordered-vector model with $N$ real fields and $M$ quadratic channels. Its [author source](../input/arxiv-2112.09157v2/source/3dvector-arxiv-v2.tex) is retained in the unit. For a fixed real coupling sample define

\[
Q_a(\phi)=g_{aij}\phi_i\phi_j,
\qquad
V(\phi)=\frac14\sum_{a=1}^M Q_a(\phi)^2\geq0.
\tag{1}
\]

This is a local bounded-below scalar interaction. Its normalized Hubbard–Stratonovich identity uses an imaginary auxiliary contour, not a convergent real integral with a negative quadratic action:

\[
\int\frac{ds}{2\sqrt\pi}
\exp\left(-\frac{s^2}{4}-\frac{i sQ}{2}\right)
=\exp(-Q^2/4),\qquad \sigma=is.
\]

The [completion note](melonic-scalar-completion.md) tracks this normalization, the auxiliary contact term, and a coercive ultraviolet stabilizer. In particular, the auxiliary sphere contribution has sign $+B(\Delta_\sigma)$; it is not subtracted as a spurious Gaussian sector. At the ordinary critical-vector endpoint $B(2)=-\zeta(3)/(8\pi^2)$, reproducing the familiar negative order-one sphere correction.

The source's conformal branch has $\lambda=M/N$, $x=\Delta_\phi\in(1/2,3/4)$, and $\Delta_\sigma=3-2x$. Its real singlet-spectrum window ends near $x=0.52765$, $\lambda=0.222$. That spectral result is not a finite-rank existence theorem. Microscopic positivity of (1) also does not preclude an unstable proposed large-rank saddle. The gap result below holds on the whole formal branch and hence on its candidate unitary window; it does not restore unitarity beyond the spectral collision.

## Positive scalar network

Consider finitely many scalar species, indexed by $i$, with large multiplicities $n_i$ and leading dimensions $z_i$. Allow positive active cubic melons $e=(i,j,k)$, including repeated incidences. The class includes auxiliary-field presentations such as $\sigma\phi\phi$ in (1); an arbitrary real cubic potential is not thereby declared stable or admissible.

Assume the usual symmetry-preserving replica-diagonal conformal saddle, its leading melonic two-particle-irreducible functional, the common metric/source completion, and positive on-shell vertex weights $p_e$. Let $\nu_{ie}$ count incidences of species $i$ in vertex $e$. The dimension constraints and stationarity equations are

\[
\sum_i\nu_{ie}z_i=3,
\qquad z_i\geq\frac12,
\qquad
n_i b(z_i)=\sum_e\nu_{ie}p_e,
\qquad b(z)=-B'(z),\quad p_e>0.
\tag{2}
\]

Here $B$ is the real-scalar determinant function of [arXiv:2412.10499v1](https://arxiv.org/html/2412.10499v1), in the convention $B(1/2)=F_s$, $B(3/2)=0$. Cubic marginality implies $z_i\leq2$ for every active scalar. The function $b$ is positive on the interior of this range except at $z=3/2$; (2) excludes an exactly midpoint dimension at positive finite $n_i,p_e$. Endpoint expressions used below are continuous limits.

Write $F^{(0)},C_T^{(0)}$ for the leading extensive observables. The new result is

\[
\boxed{
F^{(0)}-k_sC_T^{(0)}
\geq E(1)\sum_e p_e
>\frac{117}{2000}\sum_e p_e>0,
}
\tag{3}
\]

\[
E(1)=\frac{3\zeta(3)}{2\pi^2}-\frac{96F_s}{5\pi^2}
=0.0585626211089666\ldots .
\]

The weight sum scales with the large-rank parameter when the dimensions and positive ratios are held fixed. Equation (3) does not give a remainder bound at specified finite ranks or uniformly in a dimension approaching a free endpoint.

## Total stress response

The scalar cubic ladder has one structure per species. Put

\[
C_s(a)=2^{3-2a+s}\pi^{3/2}
\frac{\Gamma(3/2-a+s)}{\Gamma(a)},\qquad \tau=h-2.
\]

At spin two its universal block for a field of dimension $z$ is

\[
Q_z(h)=-\frac{C_0(z)}{C_0(3-z)}
\frac{C_2(3-z-\tau/2)}{C_2(z-\tau/2)}.
\tag{4}
\]

The rung contains the other two fields of the vertex, whose dimensions add to $3-z$. Consequently every incident vertex uses the same block (4). In propagator-normalized fluctuation variables,

\[
(Kv)_i=Q_{z_i}(h)
\sum_{e\ni i}\frac{\nu_{ie}p_e}{n_i b(z_i)}
\sum_{\text{other two incidences in }e}v_j.
\tag{5}
\]

Repeated fields are counted as incidences before the distinguished external leg is removed. At $h=3$,

\[
Q_z(3)=\frac z{3-z},\qquad
Q_z'(3)=Q_z(3)q(z),
\]

\[
q(z)=\frac12[\psi(1+z)+\psi(5/2-z)-\psi(4-z)-\psi(z-1/2)].
\]

The full right and left stress vectors are therefore

\[
R_i=z_i,\qquad L_i=n_i b(z_i)(3-z_i).
\tag{6}
\]

The constraints (2) prove $KR=R$ and $LK=L$. A connected positive active network gives a nonnegative irreducible $K(3)$ and a strictly positive $R$, so its unit eigenvalue is the simple Perron eigenvalue. Disconnected components are treated separately. The scalar diagonal resolvent has residue $-R_iL_i/(LK'R)$, and the [Ward-normalized scalar seed](melonic-stress-residue.md) yields

\[
\frac{C_T^{(0)}}{C_{T,s}}=\frac{64}{5\pi^2}LK'(3)R
=\sum_i n_i S_b(z_i),
\]

\[
\boxed{S_b(z)=\frac{64}{5\pi^2}z(3-z)b(z)q(z).}
\tag{7}
\]

This is the raw scalar constituent before the Yukawa-specific rearrangement in [the multispecies note](melonic-multispecies.md). It is not $T_b$ from that note. In particular,

\[
S_b(1/2)=1,\qquad S_b'(1/2)=-\frac{32}{15},
\qquad S_b(2)=-\frac8{5\pi^2}.
\]

A negative auxiliary constituent is permissible: only the complete Ward-normalized stress coefficient is a physical two-point norm. Dropping that contribution would change the observable.

## Vertex reduction

Define the dimension-dependent gap quotient

\[
\boxed{E(z)=\frac{B(z)-F_sS_b(z)}{b(z)}.}
\tag{8}
\]

Shadow reflection gives $B(3-z)=-B(z)$, $b(3-z)=b(z)$, and $q(3-z)=-q(z)$. Thus

\[
E(3-z)=-E(z).
\tag{9}
\]

The controlled-series calculation below proves

\[
\boxed{E(z)>0\text{ and }E'(z)<0\quad(1/2\leq z<3/2),
\qquad E(3/2)=0.}
\tag{10}
\]

The apparent pole in (8) at $z=1/2$ is removable; its value is $256F_s/(15\pi^2)=0.110336107770\ldots$.

Using the leading sphere formula and stationarity,

\[
F^{(0)}-k_sC_T^{(0)}
=\sum_i n_i b(z_i)E(z_i)
=\sum_e p_e\sum_i\nu_{ie}E(z_i).
\tag{11}
\]

For any cubic vertex, either all three dimensions are at most $3/2$, or exactly one exceeds $3/2$.

* In the first case at least one dimension is at most one, because the sum is three. Equation (10) makes its contribution at least $E(1)$; the other two are nonnegative.
* In the second case write the two lower dimensions as $x,y$. They obey $1/2\leq x,y\leq1$ and $1\leq x+y<3/2$. The reflected sum is $E(x)+E(y)-E(x+y)\geq2E(1)-E(1)=E(1)$.

Thus every vertex contributes at least $p_eE(1)$, proving (3). This argument uses neither a global maximum of the full scalar sphere functional nor a claim that all such saddles are unitary.

## Regular series for the comparison

To establish (10), set $t=3/2-z\in[0,1]$ and $s=t^2$. Gamma reflection gives

\[
b(t)=\frac\pi6t(1/4-t^2)\tan(\pi t)
=t^2(1-t^2)h(s).
\]

The cancellations at $t=1/2$ and $t=1$ are explicit in the positive partial-fraction representation

\[
\boxed{
h(s)=\frac43\sum_{\substack{m\geq3\\m\text{ odd}}}
\frac{m^2-1}{(m^2-4)(m^2-4s)}.}
\tag{12}
\]

The identity $\sum_{m\geq3,\,m\ {\rm odd}}(m^2-4)^{-1}=1/3$ follows by telescoping. It turns the tangent partial fractions into (12). In particular, $h(s)=\sum_{k\geq0}h_ks^k$ has

\[
h_0=\frac{\pi^2}{24},\qquad
0<h_k\leq h_0(4/9)^k,
\qquad h(1)=\frac{\pi^2}{16}.
\tag{13}
\]

Similarly the digamma integral gives

\[
q(3/2-t)=\frac{t}{1-t^2}+t r(s),
\]

\[
r(s)=\sum_{k\geq0}r_ks^k,
\qquad
r_k=\sum_{n=2}^{\infty}
\left[n^{-2k-2}-(n+1/2)^{-2k-2}\right]>0,
\]

\[
r_k\leq(\zeta(2)-1)4^{-k}.
\tag{14}
\]

Both series converge beyond the complete interval $0\leq s\leq1$.

Integrating $b(t)$ gives $B(3/2-t)=t^3J(s)$, with

\[
J_0=h_0/3,\qquad J_k=\frac{h_k-h_{k-1}}{2k+3}\quad(k\geq1).
\]

Put $a=64F_s/(5\pi^2)$ and

\[
U(s)=J(s)-a(9/4-s)h(s).
\]

Since $J(1)=F_s$ and $h(1)=\pi^2/16$, one has $U(1)=0$ exactly. If

\[
u_k=\frac{h_k-h_{k-1}}{2k+3}
-a\left(\frac94h_k-h_{k-1}\right)\quad(k\geq1),
\]

then a nonsingular divided difference is

\[
N(s)=\frac{U(s)}{1-s}
=-\sum_{k\geq1}u_k(1+s+\cdots+s^{k-1}).
\tag{15}
\]

Substitution into (8) gives

\[
E(3/2-t)=tW(s),\qquad
W(s)=\frac{N(s)}{h(s)}-a(9/4-s)r(s),
\]

\[
\frac{d}{dt}E(3/2-t)=W(s)+2sW'(s).
\tag{16}
\]

There is no endpoint subtraction by two nearly equal divergent quantities in (15)–(16).

## Controlled finite certificate

The [certificate program](melonic-scalar-series.py) uses 40 terms in (12), (14), and (15), and 512 exact rational cells in $s\in[0,1]$. It evaluates (16) with outward 100-digit interval arithmetic. The coefficients are computed from exact Bernoulli numbers and the interval value of $\pi$; for example

\[
h_k-h_{k-1}
=\frac{4^{k+1}-1}{12}\zeta(2k+2)
-\frac{4^k-1}{3}\zeta(2k),
\]

\[
r_k=(2-2^{2k+2})\zeta(2k+2)
+2^{2k+2}+(2/3)^{2k+2}-1.
\]

The bounds (13)–(14) control both the omitted series and their first derivatives by geometric sums. For (15), let $K=40$, $R=4/9$, and

\[
C=\frac{1+R}{2K+5}+2a.
\]

For every $k>K$,

\[
|u_k|\leq h_0 C R^{k-1}.
\]

Consequently the omitted value and derivative of $N$ are bounded by

\[
|N-N_K|\leq h_0C\sum_{k>K}kR^{k-1},
\qquad
|N'-N_K'|\leq\frac{h_0C}{2}\sum_{k>K}k(k-1)R^{k-1}.
\tag{17}
\]

The program uses the closed forms of these convergent geometric derivatives and keeps both signs for the unknown $N$ tails. The $h,r$ tails are nonnegative. It checks the positivity of the denominator and the derivative in every cell; an uncertified cell raises an error.

The [saved result](melonic-scalar-series.json) proves

\[
\frac{d}{dt}E(3/2-t)>0.080999762117>0
\qquad(0\leq t\leq1).
\tag{18}
\]

Together with $E(3/2)=0$, this proves (10). The same run uses a positive $\zeta(3)$ sum with integral-test tails to certify $E(1)>0.058562620408>117/2000$. The printed lower bounds are rounded down from exact dyadic interval endpoints.

Reproduce the finite certificate with

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/melonic-scalar-series.py
```

This is a certificate of the regular comparison function, not a scan of physical theories or an approximation to a stress integral.

## Extensive quartic channel family

For (1), let $x=\Delta_\phi$ and $y=3-2x$. The exact saddle ratio is

\[
\lambda=\frac{b(x)}{2b(y)},\qquad
\frac{F^{(0)}}N=B(x)+\lambda B(y),
\qquad
\frac{C_T^{(0)}}{NC_{T,s}}=S_b(x)+\lambda S_b(y).
\tag{19}
\]

Gamma reflection reduces the ratio and stress expression to equations (7) and (33) of the primary source. Its stress convention has $C_{T,\rm free}=3N/2$; dividing it by $16\pi^2$ gives the target convention. This supplies an independent published normalization anchor for (7).

In particular,

\[
\frac{C_T^{(0)}}{NC_{T,s}}
=1-\frac{40}{9\pi^2}\lambda+O(\lambda^2),
\qquad
\frac{F^{(0)}}N=F_s-\frac{\zeta(3)}{8\pi^2}\lambda+O(\lambda^2).
\]

The known fixed-number critical-vector gap is thus the tangent of this extensive-channel family, but does not by itself control its finite $\lambda$ behavior. The new theorem does:

\[
\boxed{
F^{(0)}-k_sC_T^{(0)}
\geq E(1)M b(3-2x)
=\frac{E(1)}2N b(x)>0
\quad(1/2<x<3/4).}
\tag{20}
\]

It therefore excludes an asymptotic violation on the candidate unitary portion of the branch, without mistaking the formal continuation past its singlet collision for an admissible CFT.

At the small-channel endpoint $b(2)=1/12$, so (20) approaches the lower coefficient $E(1)M/12>117M/24000=0.004875M$. This is weaker than, and consistent with, the previously derived $0.0135091\ldots M$ critical-vector gap. It is a comparison of endpoint coefficients, not a uniform interchange of the fixed-ratio and fixed-channel large-rank limits.

## Mixed scalar and Yukawa network

The scalar and fermion Ward eigenvectors in [the Yukawa-network theorem](melonic-multispecies.md) coexist with (6). For a connected network containing both scalar-cubic and scalar–Dirac–Dirac vertices, the raw constituent identity is

\[
\frac{C_T^{(0)}}{C_{T,s}}
=\sum_a M_aS_b(z_a)+\sum_iN_iS_f(x_i),
\]

\[
S_f(x)=\frac{64d(x)}{5\pi^2}
\left[-\frac{4x^2-12x+3}{4}p(x)
-\frac{(2x-3)(4x^2-12x+3)}{8(x-2)(x-1)}\right],
\]

where $d=-D'$ and $p$ is the earlier fermion digamma function. This is the bookkeeping before the Yukawa-only marginality shift producing $T_b,T_f$.

Explicitly,

\[
T_b(z)-S_b(z)=\frac{64zb(z)}{5\pi^2},
\qquad
T_f(x)-S_f(x)=\frac{64d(x)(x-3/2)}{5\pi^2}.
\]

On the allocated multiplicities of one Yukawa vertex, their total difference is $64p_e[z+x+y-3]/(5\pi^2)=0$. Thus the prior $T_b,T_f$ inequality applies to that vertex's raw stress contribution even when its scalar species also participates in a scalar-cubic vertex. No response shift is assigned independently to a full sector.

Allocate the field multiplicities to each positive vertex by $p_e/b$ or $p_e/d$, with incidence multiplicities retained. Each scalar vertex then obeys (3), and each Yukawa vertex obeys the preceding positive $21N_f/1000$ bound at its allocated stationary dimensions. Summing yields

\[
\boxed{
F^{(0)}-k_sC_T^{(0)}
>\frac{117}{2000}\sum_{e\ \rm scalar}p_e
+\frac{21}{1000}\sum_iN_i.}
\tag{21}
\]

The statement retains positive active weights, conformal saddle and metric/source matching, and the appropriate unitary dimension ranges. It does not assert microscopic boundedness for every formal cubic graph. For actual sum-of-squares auxiliary presentations, the contour and ultraviolet completion in the linked note provide the relevant local starting point; stable finite-rank infrared completion and a controlled remainder are still required. Neither an ensemble nor a leading saddle is silently promoted to a full theory satisfying every admissibility condition of the original universal proposition.

The subsequent [general-valency continuation](melonic-general-valency.md) extends the scalar residue to quartic and quintic melons and gives a sign-independent constituent bound in their unitary dimension range. Its [complete-melon Gram argument](melonic-weight-positivity.md) also proves nonnegative grouped weights under the stated Hermitian physical assumptions, including correlated disorder. These extensions retain the finite-rank and saddle qualifications above.
