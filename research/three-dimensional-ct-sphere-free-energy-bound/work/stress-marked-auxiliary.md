# Finite coupling variation of the marked auxiliary line

Status, 2026-11-15: differentiating the actual finite-coupling auxiliary resolvent produces a nonlocal matching term that is absent if the flat scalar opening is differentiated after replacing its filter by one. That term is evaluated below and has an analytic negative upper bound. It is one entry in the complete marked-graph sum, not an additional independent diagram or a bound on the complete tetrahedron.

## Marked resolvent identity

Let \(H=G^2/2\), \(D_0=H^{-1}\), and
\[
D_u=(H+cI)^{-1},\qquad c=\frac1{2u},\qquad
W=(I+cD_0)^{-1}=HD_u.
\]
Use a common covariant boundary-state measure, or its unitarily transported fixed-measure form. The additional density seagulls between these descriptions have a local trace and do not alter the nonlocal coefficient.

At zero metric source,
\[
W(p)=\frac{M}{M+|p|},\qquad D_0(p)=16|p|,\qquad M=u/8.
\]
For the two TT sources \(q,-q\), the exact first and second variations are
\[
D'_{u,q}=WD'_{0,q}W,
\]
\[
\boxed{
D''_{u,q,-q}
=WD''_{0,q,-q}W
-c\left(WD'_{0,q}WD'_{0,-q}W
+WD'_{0,-q}WD'_{0,q}W\right).}
\tag{1}
\]
The second term follows by differentiating \(W'=-cWD_0'W\). It is required even though the unvaried flat filter tends to the identity at fixed momentum.

There are two auxiliary diagonals in \(Q_x\). Denote their unmarked opening by
\[
S_{x,u}(p)=H(p)f(p/M).
\]
The exact finite-coupling box calculation in [the self-energy note](stress-finite-coupling.md) gives
\[
f(y)=\frac{32}{\pi^2}\int_0^\infty dt\,\frac{g(t)}{1+yt},
\]
\[
g(t)=\frac{tL(t)}{\sqrt{1+t^2}},\qquad
L(t)=
\begin{cases}
\operatorname{arsinh}t,&t<1,\\
\operatorname{arsinh}(1/t),&t>1.
\end{cases}
\tag{2}
\]
All factors in this integral are positive.

The extra contribution from the last two terms of (1), including the two choices of the marked diagonal, is
\[
\Delta Q_x''
=-4c\,\operatorname{Tr}
\left(S_{x,u}WD'_{0,q}WD'_{0,-q}W\right).
\tag{3}
\]
This term is already included if the full inverse-kernel identity
\[
2\operatorname{Tr}(S_{x,u}D_u'')
=
4\operatorname{Tr}(S_{x,u}D_uH'D_uH'D_u)
-2\operatorname{Tr}(D_uS_{x,u}D_uH'')
\]
is used directly. Equation (3) must not then be added again.

## Nonlocal hard-soft contribution

Write
\[
B_q(p)=\sqrt{D_0(p)D_0(p+q)}\,H'_q(p,p+q).
\]
The known quadratic norm has the angular-integrated soft ultraviolet tail
\[
\int_p |B_q(p)|^2
\supset \frac{Q^3}{60\pi^2}\int^\infty\frac{dp}{p}.
\tag{4}
\]
The underlying scalar-loop soft region is essential: the fixed-parameter hard expansion contains only local even powers of \(q\) and does not reproduce (4).

Since \(D_0'=-D_0H'D_0\), the integrand of (3) contains
\[
-4c\,f(p/M)D_0(p+q)W(p)^2W(p+q)|B_q(p)|^2.
\]
In the hard-soft region \(p\sim M\gg Q\), \(cD_0(p+q)=p/M+O(Q/M)\). Combining with (4),
\[
\boxed{
\frac{\Delta Q_x''}{Q^3}
=-\frac1{15\pi^2}
\int_0^\infty dy\,\frac{f(y)}{(1+y)^3}.}
\tag{5}
\]
The matching integral converges at both ends. The ordinary soft region \(p=O(Q)\) is suppressed by \(Q\log(M/Q)/M\). Higher terms in the hard-soft tail carry positive powers of \(Q/M\), while the primitive hard terms are the local polynomials excluded from (5). Thus (5) is a genuine finite-coupling matching term in this marked-line split.

Equation (5) does not establish that all other marked graphs have the same sign. In particular, complete scalar wavefunction hard regions cancel only after all source placements are summed; see [the marked-graph ledger](stress-adjacent-matching.md).

## One-dimensional evaluation

Interchange the two positive integrals in (2) and (5). Set
\[
J_3(t)=\int_0^\infty\frac{dy}{(1+y)^3(1+ty)}
=\int_0^1\frac{x^2\,dx}{t+(1-t)x}.
\]
Its elementary form is
\[
J_3(t)=\frac{1-3t}{2(1-t)^2}
-\frac{t^2\log t}{(1-t)^3},\qquad J_3(1)=\frac13.
\tag{6}
\]
Consequently
\[
\int_0^\infty dy\,\frac{f(y)}{(1+y)^3}
=\frac{32}{\pi^2}\mathcal I,
\qquad
\mathcal I=\int_0^\infty g(t)J_3(t)\,dt.
\]
A stable finite-interval form follows by inverting \(t>1\):
\[
\mathcal I=\int_0^1dx\,\frac{\operatorname{arsinh}x}{\sqrt{1+x^2}}
\left[xJ_3(x)+\frac{J_3(1/x)}{x^2}\right].
\tag{7}
\]
The remaining logarithmic endpoint is resolved by \(x=e^{-z}\) in the code.

The numerical values are
\[
\mathcal I=0.76931217563302524349\ldots,
\]
\[
\int_0^\infty dy\,\frac{f(y)}{(1+y)^3}
=2.49432384721920511936\ldots,
\]
\[
\frac{\Delta Q_x''}{Q^3}
=-0.01684852297250396962\ldots.
\tag{8}
\]
Since the tetrahedron enters \(F_2\) as \(-Q_x/8\), its stress extraction multiplies \(Q_x''/Q^3\) by \(64\). The contribution associated specifically with (3) is therefore
\[
\Delta c_{2,x}=-1.0783054702402541\ldots.
\]
This decimal is an evaluation of one fixed marked-line term, not a measurement of \(c_{2,x}\).

## Analytic component bound

Jensen's inequality with probability density \(3x^2\) on \([0,1]\) gives
\[
J_3(t)\geq\frac4{3(t+3)}.
\]
Also \(\operatorname{arsinh}z\geq z/\sqrt{1+z^2}\) for \(z\geq0\), so
\[
g(t)\geq
\begin{cases}
t^2/(1+t^2),&t\leq1,\\
t/(1+t^2),&t\geq1.
\end{cases}
\]
The resulting two rational integrals are elementary:
\[
\mathcal I\geq\frac43\left[
\int_0^1\frac{t^2\,dt}{(1+t^2)(t+3)}
+\int_1^\infty\frac{t\,dt}{(1+t^2)(t+3)}
\right]
=\frac{46\log2-18\log3-\pi}{15}.
\]
Thus the fixed component satisfies the rigorous bound
\[
\boxed{
\Delta c_{2,x}
\leq-\frac{2048(46\log2-18\log3-\pi)}
{225\pi^4}
=-0.8380137020164\ldots.}
\tag{9}
\]
The proof uses positive ordinary integrals, without a finite-part positivity assumption or a numerical enclosure.

## Role in the complete calculation

The source placements in (3) act twice on the same auxiliary diagonal. They are distinct from two marks on different diagonals, scalar-adjacent marks, and scalar/opposite marks. Differentiating an already reduced inner-star expression can move (3) into derivatives of \(W\); this is a reorganization, not a new contribution.

The complete scalar-wavefunction hard region is an instructive warning against assigning a physical sign to one part of that reorganization. If its hard scalar opening is \(z_u p^2\), the four single-second-scalar-vertex terms contribute \(+z_uQ^3/32\). Summing the second mark over all three remaining scalar lines and both auxiliary lines gives \(-z_uQ^3/32\) by the constant-metric Ward identity. The finite coefficient cancels with its logarithm. The [common marked ledger](stress-adjacent-matching.md) also cancels the complete constant auxiliary-normalization region. Equation (9) must not be used in a total bound while compensating placements from those classes are omitted.

The [companion calculation](stress-marked-auxiliary.py) evaluates (7) and proves the rational lower integral symbolically:

~~~sh
uv run --with mpmath --with sympy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-marked-auxiliary.py
~~~

The [outer-opposite first-pair matching](stress-opposite-matching.md) now combines its reference and mixed terms with the actual outer profiles. Its explicit logarithm still requires the inner-\(W_u\) completion and the other marked sectors before forming \(c_2\). No unchanged pillow calculation is repeated here.
