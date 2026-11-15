# Quartic tensor stabilization and the singlet instability

Status, 2026-11-15: an explicit rank-four tensor proves that real tetrahedral coupling with fixed standard melonic scaling cannot be stabilized by pillow and double-trace couplings of their usual fixed large-rank sizes. The required enhancement is sharp in its power of rank. Independently, retaining the usual quartic melonic conformal saddle in three dimensions forces a complex scalar singlet. These results exclude this particular escape from the positive cubic-network bounds; they do not exclude all bounded quartic theories or alternative large-rank limits. The new algebraic witness and its synthesis with the sourced conformal kernel await independent review.

## Fixed normalization

Let $\phi_{abc}$ be a real $N\times N\times N$ tensor. Use the tetrahedral invariant

\[
T=\sum_{a,a',b,b',c,c'}
\phi_{abc}\phi_{ab'c'}\phi_{a'bc'}\phi_{a'b'c},
\]

the three positive pillow invariants

\[
P_a=\sum_{a,a'}\left(\sum_{b,c}\phi_{abc}\phi_{a'bc}\right)^2,
\qquad P_b,\ P_c\quad\text{by permutation},
\]

and

\[
P=\frac{P_a+P_b+P_c}{3},\qquad
D=\left(\sum_{a,b,c}\phi_{abc}^2\right)^2.
\]

The large-rank convention is

\[
\boxed{V_N=\frac14\left[
\frac{g_t}{N^{3/2}}T+
\frac{g_p}{N^2}P+
\frac{g_d}{N^3}D\right].}
\tag{1}
\]

These are the standard invariant patterns and scaling powers used in [Giombi–Klebanov–Tarnopolsky, arXiv:1707.03866v2](https://arxiv.org/html/1707.03866v2), and explicitly normalized in [Benedetti, arXiv:2103.01813v2, equations (3.12)–(3.14)](https://arxiv.org/html/2103.01813v2). Coupling redefinitions between projector and pillow bases do not change the powers of $N$ at issue. Here $g_t,g_p,g_d$ are real and are held fixed as $N$ grows.

## Explicit negative tensor

Represent a tensor by its matrix slices $(A_c)_{ab}=\phi_{abc}$. Let

\[
J=\begin{pmatrix}
0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0
\end{pmatrix},
\qquad
K=\begin{pmatrix}
0&0&-1&0\\0&0&0&1\\1&0&0&0\\0&-1&0&0
\end{pmatrix}.
\]

They obey $J^T=-J$, $K^T=-K$, $J^2=K^2=-1$, and $JK=-KJ$. Choose four slices

\[
A_1=1_4,\qquad A_2=J,\qquad A_3=K,\qquad A_4=JK.
\tag{2}
\]

All other tensor entries vanish. This is already an $N=4$ tensor and embeds unchanged into every $N\geq4$.

The invariants can be evaluated without enumerating tensor components:

\[
T=\sum_{c,c'}\operatorname{tr}\left[(A_c^TA_{c'})^2\right],
\]

\[
P_a=\operatorname{tr}\left[\left(\sum_cA_cA_c^T\right)^2\right],
\quad
P_b=\operatorname{tr}\left[\left(\sum_cA_c^TA_c\right)^2\right],
\quad
P_c=\sum_{c,c'}\operatorname{tr}(A_c^TA_{c'})^2.
\]

Every diagonal product $A_c^TA_c$ is $1_4$, while every off-diagonal product is orthogonal and skew symmetric, with square $-1_4$. Hence the four diagonal terms in $T$ contribute $16$ and the twelve off-diagonal terms contribute $-48$. Also $\sum_c A_cA_c^T=\sum_c A_c^TA_c=4\,1_4$ and $\operatorname{tr}(A_c^TA_{c'})=4\delta_{cc'}$. Therefore

\[
\boxed{T=-32,\qquad P_a=P_b=P_c=P=64,\qquad D=256.}
\tag{3}
\]

The tensor has squared Euclidean norm $16$. These exact integer invariants were also evaluated directly with symbolic matrix arithmetic during the exploration.

## Necessary enhancement

For $g_t>0$, inserting (3) into (1) gives the necessary condition for boundedness below

\[
\boxed{\frac{2g_p}{\sqrt N}+
\frac{8g_d}{N^{3/2}}\geq g_t.}
\tag{4}
\]

A negative value on this tensor makes the homogeneous quartic potential tend to $-\infty$ along its amplitude ray. In particular, fixed $g_p,g_d=O(1)$ cannot satisfy (4) for fixed positive $g_t$ at arbitrarily large $N$.

For $g_t<0$, the rank-one tensor with $\phi_{111}=1$ has $T=P=D=1$. It gives the independent necessary condition

\[
\boxed{\frac{g_p}{\sqrt N}+
\frac{g_d}{N^{3/2}}\geq|g_t|.}
\tag{5}
\]

Thus the sign of a real tetrahedral coupling does not provide an escape. For nonzero fixed $g_t$, a bounded quartic completion must enhance the pillow coupling to order $\sqrt N$, enhance the double-trace coupling to order $N^{3/2}$, or use a combination of comparable size. The same conclusion holds with three separately bounded pillow couplings: the witness (3) has equal values for all three pillows.

This is a statement about the conventional fixed-coupling large-$N$ limit. It does not rule out $N$-dependent tetrahedral couplings tending to zero, an enhanced-interaction limit, or a double-scaled infrared limit. Such a proposal must recompute its leading dynamics rather than importing the standard melonic fixed point unchanged.

## Sufficient positive completion

The enhancement in (4) has the correct power of rank. For any real matrix $X$,

\[
|\operatorname{tr}X^2|\leq\operatorname{tr}(XX^T).
\]

Applying this to $X=A_c^TA_{c'}$ and summing proves $|T|\leq P_a$; symmetry gives the other two inequalities. In particular,

\[
|T|\leq P\leq D.
\tag{6}
\]

The first completion is explicitly a sum of squares, since

\[
P_a\pm T
=\frac12\sum_{c,c'}
\left\|A_c^TA_{c'}\pm A_{c'}^TA_c\right\|_F^2.
\tag{7}
\]

Consequently either of the following is sufficient for nonnegative (1):

\[
g_p\geq|g_t|\sqrt N,\quad g_d\geq0,
\qquad\text{or}\qquad
g_d\geq|g_t|N^{3/2},\quad g_p\geq0.
\tag{8}
\]

Equations (4)–(8) distinguish a real stabilization mechanism from a coupling normalization error. A finite-rank potential can certainly be made positive; it cannot simultaneously keep nonzero tetrahedral strength and all the standard rescaled pillow/double-trace couplings uniformly bounded. Other bounded quartic forms that are not sums of squares are not classified here. Within the stated invariant family, the negative witness obstructs the usual melonic scaling regardless of whether a proposed positive representation is available.

## Independent conformal obstruction

Suppose a modified ultraviolet completion nevertheless retains the standard real quartic melonic infrared saddle, with local ultraviolet kinetic term and $\Delta_\phi=3/4$. The scalar singlet kernel of [arXiv:1707.03866v2, equation (2.10)](https://arxiv.org/html/1707.03866v2) is

\[
k(h)=-\frac{3\Gamma(9/4)}{\Gamma(-3/4)}
\frac{\Gamma(3/4-h/2)\Gamma(h/2-3/4)}
{\Gamma(9/4-h/2)\Gamma(3/4+h/2)}.
\]

At a principal-series dimension $h=3/2+ir$, Gamma reflection simplifies this exactly to

\[
\boxed{k(3/2+ir)=
\frac{45}{8r(1+r^2)}\coth\frac{\pi r}{2},\qquad r>0.}
\tag{9}
\]

This function decreases strictly from infinity to zero: the positive numerator factor $\coth(\pi r/2)$ decreases, while $r(1+r^2)$ increases. Hence there is exactly one positive solution of

\[
r_*(1+r_*^2)\tanh(\pi r_*/2)=\frac{45}{8},
\]

and the singlet pair has dimensions $h=3/2\pm ir_*$. Numerically $r_*\simeq1.60037048942$; existence and nonzero imaginary part follow analytically and do not depend on this decimal.

The complex dimensions violate unitary radial quantization. Under the 2PI hypotheses of [Benedetti, arXiv:2103.01813v2, Proposition 1](https://arxiv.org/html/2103.01813v2), the interval with $1-k<0$ is also a negative fluctuation direction of the conformal saddle itself. This is a stronger diagnostic than simply observing an unbounded bare potential.

Pillow and double-trace stabilizers do not automatically change (9). Their standard leading symmetric 2PI contribution is local in the coincidence kernel, $\int G(x,x)^2$, in addition to the nonlocal melonic term $-\int G(x,y)^4$. The source gives the full singlet kernel in its equation (3.18), including the contact rung. In the matched conformal analytic prescription, equations (3.19)–(3.21) explain why this contact term does not alter the continued nonlocal eigenvalue. The source discusses this explicitly in a long-range version; only the quartic diagram/contact structure is used here. The short-range infrared normalization in (9) is supplied separately by arXiv:1707.03866.

Thus a stabilization that leaves this same nonlocal saddle and kernel cannot restore unitarity. If enhanced couplings add new nonlocal self-energies, produce a different scaling solution, or change the vacuum, that conclusion no longer substitutes for a new calculation. No classification of those alternative phases is asserted.

## Higher-degree stabilization

A positive sextic term can bound a negative quartic potential at large amplitude, but does not preserve the massless origin as a classical minimum. Along any negative quartic ray, the reduced potential has the form

\[
V(r)=\frac{m^2}{2}r^2-a r^4+b r^6,
\qquad a,b>0.
\]

At $m^2=0$, it is negative for sufficiently small nonzero $r$. The one-ray Landau potential instead has degenerate minima at

\[
m^2=\frac{a^2}{2b}>0,
\qquad r^2=\frac{a}{2b},
\]

with a nonzero order-parameter jump. This is a concrete classical reason why boundedness restored by an irrelevant higher-degree term does not validate the original symmetric conformal saddle. Quantum effects or another tuning can alter the phase diagram; this elementary argument is not a theorem that every stabilized tensor theory has a first-order transition.

Finally, the known long-range quartic constructions with imaginary tetrahedral coupling evade the real-coupling kernel sign by changing the theory. Their fractional kinetic term and imaginary interaction do not directly supply a full local reflection-positive finite-rank theory in the target class. They cannot be imported solely because some leading large-rank dimensions become real.

The remaining promising escape would need a concrete bounded real action with a genuinely different large-rank conformal solution and matched sphere/stress observables. Merely adding standard-size positive pillow or double-trace terms, or a high-degree stabilizer while retaining the same quartic melonic saddle, does not provide it.
