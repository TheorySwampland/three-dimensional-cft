# Finite opposite edge remainder in the tetrahedron

Status, 2026-11-15: the opposite-edge graph has a positive, absolutely convergent remainder after subtracting the midpoint extension of its constant-metric first vertex. A weighted Cauchy inequality gives an explicit analytic upper bound on this remainder. The original graph also has reference and mixed terms; the mixed term has a nonzero nonlocal logarithm. The bound below therefore does not establish an upper bound on the complete tetrahedron or on \(c_2\).

## Vertex and subtraction

Take \(q=(0,0,Q)\), \(Q>0\), and
\[
G(r)=\frac1{4\pi r},\qquad H(r)=\frac{C_H}{r^2},
\qquad C_H=\frac1{32\pi^2}.
\]
For a TT shear, the separated first bubble vertex is
\[
H'_q(x,y)=-2H(r)n_1n_2e^{iq\cdot(x+y)/2}V(Qr,n_3),
\qquad r=|x-y|,\quad n=(x-y)/r,
\]
\[
V(z,c)=\int_0^1dt\,
[1+z\sqrt{t(1-t)}]e^{-z\sqrt{t(1-t)}}
\cos[(t-\tfrac12)zc].
\tag{1}
\]
This is the position-space form of the exact first vertex used in [the auxiliary calculation](stress-spectral-auxiliary.md).

Define the midpoint reference and remainder by
\[
L'_q(x,y)=-2H(r)n_1n_2e^{iq\cdot(x+y)/2},
\qquad E'_q=H'_q-L'_q.
\tag{2}
\]
The reference is a specified extension of the constant-metric vertex; it is not asserted to be the full vertex of a separately admissible theory. Write \(E'_q=H e_q\), so
\[
e_q=-2n_1n_2e^{iq\cdot(x+y)/2}[V(Qr,n_3)-1].
\]
The opposite-edge term splits as
\[
I_{\rm opp}=I_{LL}+2I_{LE}+I_{EE},
\qquad
I_{EE}=\int_{1234}\left(\prod_{i<j}H_{ij}\right)e_{q,12}e_{-q,34}.
\tag{3}
\]
The translation-conserving volume is stripped in every expression below. Equivalently, introduce a finite box in the pair centers, divide by its volume, and take the infinite-volume limit.

## Weighted Cauchy inequality

The direct diagonal Cauchy bound has a logarithmically divergent three-vertex subgraph. A distance weight avoids it. Pointwise,
\[
|e_{12}e_{34}|
\leq\frac12\left[
|e_{12}|^2\frac{r_{34}^2}{r_{12}^2}
+|e_{34}|^2\frac{r_{12}^2}{r_{34}^2}
\right].
\tag{4}
\]
The two terms have equal integrals by exchanging the pairs. The factor \(r_{34}^2\) cancels \(H_{34}\), and the two remaining chains are elementary:
\[
\int_{\mathbb R^3}\frac{d^3x}{|x-x_1|^2|x-x_2|^2}
=\frac{\pi^3}{r_{12}}.
\]
Consequently,
\[
|I_{EE}|
\leq C_H^6\pi^6\int_{\mathbb R^3}d^3r\,\frac{|e_q(r)|^2}{r^6}.
\]
Azimuthal averaging gives the finite norm
\[
\boxed{
|I_{EE}|\leq\frac{Q^3}{2^{30}\pi^5}\mathcal B,\qquad
\mathcal B=\int_0^\infty\frac{dz}{z^4}
\int_{-1}^1dc\,(1-c^2)^2[V(z,c)-1]^2.}
\tag{5}
\]
There is no subtraction inside this norm. Near zero, \(V-1=O(z^2)\); at infinity, \(|V|\leq1\). Thus (5) is finite. Applying (4) first on bounded regions and then using monotone convergence proves absolute convergence of the original four-point remainder, including its overlapping collision regions.

The distance power two is useful because it removes one edge exactly. A weighted diagonal integral with no such cancellation would reintroduce the subdivision that the remainder was intended to isolate.

## Positivity of the finite remainder

For the Riesz kernel used here, the cross-pair kernel
\[
\mathcal K((x_1,x_2),(x_3,x_4))
=H_{13}H_{14}H_{23}H_{24}
\]
is positive semidefinite. This is a special property of the infinitely divisible Riesz kernel, not a consequence valid for every positive matrix \(H\).

A direct proof uses \(H_\epsilon(x,y)=C_H/(\epsilon^2+|x-y|^2)\). For real coefficients \(a_i\) with \(\sum_i a_i=0\),
\[
\sum_{ij}a_ia_j\log H_\epsilon(x_i,x_j)
=\int_0^\infty\frac{dt}{t}e^{-\epsilon^2t}
\sum_{ij}a_ia_j e^{-t|x_i-x_j|^2}\geq0.
\tag{6}
\]
Each Gaussian kernel is positive semidefinite. Summing the four cross logarithms lifts this conditional positivity to pair space: the associated signed endpoint measure has total charge zero whenever the pair coefficients sum to zero.

To turn conditional positivity into ordinary positivity, choose a base pair \(P_0\) and center the logarithmic kernel:
\[
B(P,P')=C(P,P')-C(P,P_0)-C(P_0,P')+C(P_0,P_0).
\]
This centered kernel is positive semidefinite. Its entrywise exponential is positive semidefinite by the power series and the Schur product theorem. Restoring the two positive row/column factors recovers \(\exp C=\mathcal K_\epsilon\).

Apply this kernel to the pair function \(E'_q\), first with finite support. The integrable upper bound (5) dominates the limit \(\epsilon\to0\), so
\[
\boxed{0\leq I_{EE}\leq\frac{Q^3}{2^{30}\pi^5}\mathcal B.}
\tag{7}
\]
This positivity applies to the convergent remainder. It does not imply positivity of a finite part assigned to the divergent reference graph.

## Explicit analytic bound

For \(m\geq0\) and real \(\omega\), define
\[
J(m,\omega)=\int_0^\infty\frac{dz}{z^4}
\left[(1+mz)e^{-mz}\cos(\omega z)-1\right]^2.
\]
The integral converges at both ends. Expanding the square, applying the Laplace integral to all terms with one common lower cutoff, and canceling the endpoint terms gives
\[
\boxed{
J(m,\omega)=
\frac{m^3}{3}\left[
2-2\log2+\frac12\log\left(1+\frac{\omega^2}{m^2}\right)
\right]
+\frac{m\omega^2}{3}
+\frac{\omega^3}{3}\arctan\frac{\omega}{m}.}
\tag{8}
\]
Its continuous \(m=0\) limit is \(\pi|\omega|^3/6\). The logarithmic constants in the individual Laplace terms cancel; (8) does not depend on a separate finite-part prescription.

Jensen's inequality in the normalized \(t\) integral of (1) gives
\[
\mathcal B\leq
\int_{-1}^1dc\,(1-c^2)^2
\int_0^1dt\,J\!\left(\sqrt{t(1-t)},c(t-\tfrac12)\right).
\tag{9}
\]
Use \(\log(1+x^2)\leq x^2\) and \(|\arctan x|\leq\pi/2\) in (8):
\[
J(m,\omega)
\leq\frac23(1-\log2)m^3+\frac12m\omega^2+\frac\pi6|\omega|^3.
\]
All moments in (9) are elementary:
\[
\int_0^1[t(1-t)]^{3/2}dt=\frac{3\pi}{128},\quad
\int_0^1\sqrt{t(1-t)}(t-\tfrac12)^2dt=\frac{\pi}{128},\quad
\int_0^1|t-\tfrac12|^3dt=\frac1{32},
\]
\[
\int_{-1}^1(1-c^2)^2dc=\frac{16}{15},\quad
\int_{-1}^1c^2(1-c^2)^2dc=\frac{16}{105},\quad
\int_{-1}^1|c|^3(1-c^2)^2dc=\frac1{12}.
\]
Therefore
\[
\boxed{
\mathcal B\leq
\pi\left[\frac{1-\log2}{60}+\frac1{1680}+\frac1{2304}\right],}
\]
\[
\boxed{
0\leq I_{EE}\leq
\frac{Q^3}{2^{30}\pi^4}
\left[\frac{1-\log2}{60}+\frac1{1680}+\frac1{2304}\right].}
\tag{10}
\]
At \(Q=1\), the last upper bound is \(5.8737445474\ldots\times10^{-14}\).

In the strict tetrahedron expression of [the first-vertex reduction](stress-tetrahedron-response.md), the coefficient converting \(I_{\rm opp}/Q^3\) to the corresponding \(c_2\) contribution is \(3\cdot2^{38}\pi^2\). The explicitly isolated remainder thus contributes between zero and
\[
\boxed{
\frac{(64/5)(1-\log2)+83/105}{\pi^2}
=0.478052826391716\ldots.}
\tag{11}
\]
Equation (11) applies only to the finite remainder with that specified coefficient. It omits the reference, mixed, and other tetrahedron terms.

## Numerical norm

The [companion program](stress-tetrahedron-opposite.py) evaluates the positive norm in (5), without evaluating the original nine-dimensional graph. At a radial cutoff \(R=64\), quadrature orders \(32,64,128\) give
\[
\mathcal B\simeq0.01707150345,\quad
0.01707150180,\quad
0.01707150175.
\]
This would sharpen the right-hand side of (11) to about \(0.4228471\), but the quadrature is not an interval calculation. The analytic result remains (10)–(11).

A separate tail estimate is rigorous. From monotonicity of \((1+x)e^{-x}\) and \(t(1-t)\geq t/2\) on \(0<t<1/2\),
\[
|V(z,c)|\leq\frac{24}{z^2}.
\]
Replacing \([V-1]^2\) by one beyond \(R\) adds \(16/(45R^3)\). The absolute error of that tail replacement is at most
\[
\frac{16}{15}\left[\frac{48}{5R^5}+\frac{576}{7R^7}\right].
\tag{12}
\]
This controls the radial tail only, not the finite-range quadrature error.

## Reference and mixed term

The [reference continuation](stress-opposite-reference.md) gives a convergent projective representation for \(I_{LL}\), and evaluates the mixed nonlocal logarithm exactly:
\[
I_{LE}\supset
\frac{Q^3}{90\cdot2^{30}\pi^6}\log(1/\rho).
\tag{13}
\]
It also reduces a specified finite part of the mixed term to a simplex integral with an elementary subgraph function. Its conversion to the common finite-coupling endpoint forest remains necessary.

In particular, a Cauchy inequality using the finite part of \(I_{LL}\) and the finite norm \(I_{EE}\) is not justified: the unrenormalized reference vector lies outside the finite pair-kernel norm domain, and the mixed pairing has the nonzero pole (13). Positivity in (7) does not remove that pole.

Likewise, an argument that every hard region is merely a local polynomial fails after replacing a marked physical \(H'\) by its short-distance expansion. The marked vertex contains the nonanalytic soft term proportional to \(Q^3r^3\); it produces (13) when inserted into the nominally hard tetrahedron region. This overlap must be matched before using the remainder bound in a total \(c_2\) estimate.

Reproduction:

~~~sh
uv run --with numpy --with scipy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-tetrahedron-opposite.py --orders 32,64,128 --cutoff 64
~~~

The bound and the reference subtraction are new results awaiting independent review. No full tetrahedron coefficient or universal sphere bound follows from them alone.
