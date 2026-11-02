# Balanced-tail stress kernel

## Result

For every finite \(q\geq2\), the stress coefficient of the standard \(T[SU(q)]\) theory reduces to **one real integral of finite Appell-matrix expressions**. The construction below supplies the higher-rank recurrence missing from [the first quiver note](quiver-kernel.md). Its cost grows through finite matrix size, rather than through the \(q(q-1)/2\)-dimensional localization integral.

This is an exact representation within the standard positive localization framework. It does not yet prove a uniform upper bound on \(C_T\) sufficient to establish the target for all \(q\). The main missing estimate is stated at the end. The derivation awaits separate review; no novelty claim is made.

Subsequent continuation: [polya-stress-asymptotic.md](polya-stress-asymptotic.md) supplies a global density remainder bound and obtains \(H_q=q^2\log q+O(q^2)\), with an explicit finite error inequality. This proves eventual target satisfaction, while an all-finite-rank theorem remains unproved.

As a nontrivial normalization and recurrence check, the representation gives

\[
\frac{\pi^4}{3}C_T(T[SU(2)])=\frac13+\frac{4\pi^2}{9},
\]

and permits the exact integration

\[
\boxed{\frac{\pi^4}{3}C_T(T[SU(3)])
=\frac9{10}+\frac{11\pi^2}{6}-\frac{8\pi^4}{225}.}
\]

Thus \(C_T(T[SU(3)])=0.47831799545383878\ldots\) in the target convention, or \(75.53295028882315\ldots\) in the convention with an additional \((4\pi)^{-2}\) in the correlator. The latter agrees with the numerical \(75.5\) quoted in [arXiv:1910.03600v2, Appendix A.3](https://arxiv.org/html/1910.03600v2#A1.SS3). These evaluations check the new representation; a collection of positive finite-rank examples is not its main result.

## Round process

The tail has gauge ranks \(1,\ldots,q-1\), bifundamental hypermultiplets between consecutive nodes, and \(q\) fundamentals at the last node. All masses and FI parameters vanish. Its full sphere value is

\[
F_q=\frac{q(q-1)}2\log(2\pi)+\sum_{j=1}^{q-1}\log(j!),
\]

with the normalization inherited from [Benvenuti–Pasquetti, arXiv:1105.2551v2](https://arxiv.org/abs/1105.2551v2). No gauge-volume or topological factor is removed.

Set \(\lambda_i^{(r)}=e^{2\pi\sigma_i^{(r)}}\) and \(t_i^{(r)}=\log\lambda_i^{(r)}\). The whole-tail density in the positive variables, up to its fixed normalization, is

\[
\frac{\prod_{r=1}^{q-1}\Delta(\lambda^{(r)})^2}
{\prod_{r=1}^{q-1}\prod_{i=1}^{r}\prod_{j=1}^{r+1}
(\lambda_i^{(r)}+\lambda_j^{(r+1)})},
\qquad \lambda^{(q)}=(1,\ldots,1).
\]

All one-body powers of \(\lambda\) cancel. The rectangular Cauchy determinant turns the process into a chain of determinants with one new particle at each level. The [Pólya derivation](tail-polya.md) gives the following explicit marginal at level \(r\), with \(p=q-r\):

\[
\mathbb P_{r,p}(t_1,\ldots,t_r)
\propto\Delta(t)\det\!\left[(-\partial_{t_i})^{j-1}g_p(t_i)\right]_{i,j=1}^r.
\]

Here

\[
g_1(t)=\frac1{4\cosh^2(t/2)},\qquad
g_p=g_1^{*p},\qquad
\phi_p(\omega)=\int e^{i\omega t}g_p(t)dt
=\left(\frac{\pi\omega}{\sinh\pi\omega}\right)^p.
\]

The moment generating function is \(M_p(z)=(\pi z/\sin\pi z)^p\), initially for \(|\operatorname{Re}z|<1\).

Define monic Appell polynomials and dual functions by

\[
\sum_{j\geq0}\frac{A_j^{(p)}(t)}{j!}z^j
=\frac{e^{tz}}{M_p(z)},
\qquad
Q_j^{(p)}(t)=\frac{(-\partial_t)^j g_p(t)}{j!}.
\]

Integration by parts gives \(\int A_i^{(p)}Q_j^{(p)}=\delta_{ij}\). We orient the one-level kernel as

\[
K_{r,p}(t,s)=\sum_{j=0}^{r-1}Q_j^{(p)}(t)A_j^{(p)}(s).
\]

This is the transpose of the equally valid one-level convention in the Pólya note. It fixes the orientation needed for adjacent-level kernels below.

## Explicit adjacent-level kernel

Consider lower level \(r\), with convolution power \(p+1\), and upper level \(r+1\), with power \(p\). Let \(H_p(t)=\int_{-\infty}^t g_p(s)ds\) and \(\ell=H_1\). The four blocks are

\[
K_{00}(t,t')=K_{r,p+1}(t,t'),\qquad
K_{11}(s,s')=K_{r+1,p}(s,s'),
\]

\[
\boxed{K_{01}(t,s)=H_{p+1}(t)-\ell(t-s)
-\sum_{j=1}^{r}\frac{Q_{j-1}^{(p+1)}(t)A_j^{(p)}(s)}{j},}
\]

\[
\boxed{K_{10}(s,t)=-\sum_{j=1}^{r}
jQ_j^{(p)}(s)A_{j-1}^{(p+1)}(t).}
\]

The adjacent pair density, counting all lower/upper particle pairs, is

\[
\rho_{r,r+1}(t,s)=K_{00}(t,t)K_{11}(s,s)-K_{01}(t,s)K_{10}(s,t).
\]

The same-level ordered-pair density is \(K(t,t)K(s,s)-K(t,s)K(s,t)\). These formulas require no Hermitian-kernel assumption.

### Derivation of the adjacent block

The rectangular Cauchy determinant has a final row of ones. Subtracting a multiple of that row from each other row replaces its transition by the integrable expression

\[
\frac1{x+y}-\frac1{x+1}.
\]

In logarithmic variables, with the Jacobian assigned to the first argument of the kernel, this becomes

\[
T(t,s)=\ell(t-s)-\ell(t).
\]

Introduce a virtual particle whose transition to the upper level is one; it encodes the last row. Backward propagation of the upper dual functions gives

\[
G_0(t)=H_{p+1}(t)-\ell(t),\qquad
G_j(t)=-\frac1j Q_{j-1}^{(p+1)}(t)\quad(j\geq1).
\]

Forward propagation of a lower Appell polynomial gives

\[
\int A_i^{(p+1)}(t)T(t,s)dt
=a_i-\frac{A_{i+1}^{(p)}(s)}{i+1},
\]

for constants \(a_i\). Differentiating in \(s\) verifies this identity because convolution with \(g_1\) changes the Appell generating function from \(e^{sz}/M_{p+1}(z)\) to \(e^{sz}/M_p(z)\).

The resulting moment matrix has entries \(M_{i0}=a_i\), \(M_{i,i+1}=-1/(i+1)\), and virtual last row \(M_{rj}=\delta_{j0}\). Its inverse is explicit. Substituting it into the two-level determinant correlation formula cancels all \(a_i\) and gives the displayed blocks.

For \(r=p=1\), the adjacent density simplifies to

\[
\rho_{1,2}(t,s)=g_2(t)g_1(s)
-[H_2(t)-\ell(t-s)]g_1'(s).
\]

Its marginals are \(2g_2(t)\) and \(g_1(s)-s g_1'(s)\), as required. At \(t=s=0\) it equals \(1/24\), also obtained by integrating the remaining eigenvalue directly in the three-variable \(T[SU(3)]\) measure.

## Finite Fourier matrix

To reduce the stress integral further, define the finite multiplication matrix

\[
E_{ij}^{(r,p)}(z)=\int e^{zt}A_i^{(p)}(t)Q_j^{(p)}(t)dt,
\qquad 0\leq i,j<r.
\]

Let

\[
c_a^{(p)}(z)=[w^a]\frac{M_p(z+w)}{M_p(w)}.
\]

Then a finite coefficient extraction gives

\[
\boxed{E_{ij}^{(r,p)}(z)=\frac{i!}{j!}
\sum_{a=0}^{\min(i,j)}\binom ja z^{j-a}c_{i-a}^{(p)}(z).}
\]

Only derivatives through order \(r-1\) are needed. In particular \(E(0)=I\). Define the one-level and ordered-pair characteristic functions

\[
A_{r,p}(z)=\operatorname{tr}E^{(r,p)}(z),
\]

\[
B_{r,p}(z)=A_{r,p}(z)A_{r,p}(-z)
-\operatorname{tr}\!\left[E^{(r,p)}(z)E^{(r,p)}(-z)\right].
\]

They equal \(\mathbb E\sum_i e^{zt_i}\) and \(\mathbb E\sum_{i\neq j}e^{z(t_i-t_j)}\), respectively.

The adjacent characteristic function is also finite. Put

\[
E_L=E^{(r,p+1)}(z),\qquad E_U=E^{(r+1,p)}(-z),
\]

\[
S_{r,p}(z)=M_p(-z)
\sum_{a=0}^{r-1}(r-a)(-z)^a c_a^{(p+1)}(z),
\]

\[
D_{r,p}(z)=\sum_{a,b=1}^{r}\frac ba
(E_L)_{b-1,a-1}(E_U)_{a,b}.
\]

Then

\[
\boxed{C_{r,p}(z)=A_{r,p+1}(z)A_{r+1,p}(-z)
+S_{r,p}(z)-D_{r,p}(z).}
\]

This is \(\mathbb E\sum_{i=1}^{r}\sum_{j=1}^{r+1}e^{z(t_i-s_j)}\). To derive it, insert the adjacent blocks and integrate. The term containing \(\ell(t-s)K_{10}\) vanishes after integration along a fixed difference: each summand contains a derivative of order \(j\) against a polynomial of degree \(j-1\). For the CDF term use \(\int e^{zt}H_p(t)dt=-M_p(z)/z\), initially in \(-1<\operatorname{Re}z<0\), followed by analytic continuation. The apparent inverse powers cancel and leave the finite sum \(S\).

Useful exact anchors are

\[
A_{r,p}(0)=r,\quad B_{r,p}(0)=r(r-1),\quad
C_{r,p}(0)=r(r+1),\quad
C_{1,p}(z)=2M_{2p+1}(z).
\]

## One-dimensional stress formula

The dilation identity in [the non-Abelian note](nonabelian-localization.md) expresses the stress response through bounded hypermultiplet and root insertions. In logarithmic variables these are

\[
a(t)=\frac{\pi^2+t^2}{4}\operatorname{sech}^2(t/2),
\qquad
b(t)=\frac{t^2}{4}\operatorname{csch}^2(t/2).
\]

For the Fourier convention \(\widehat f(\omega)=\int e^{i\omega t}f(t)dt\), let \(\phi(\omega)=\pi\omega/\sinh\pi\omega\). Then

\[
\widehat a=\pi^2\phi-\phi'',
\qquad
\widehat b=-\frac{(\phi^2)'}{\omega},
\]

with removable limits \(\widehat a(0)=4\pi^2/3\), \(\widehat b(0)=2\pi^2/3\). Both transforms are nonnegative on the real axis.

Define

\[
\mathcal A_q(\omega)=qA_{q-1,1}(i\omega)
+\sum_{r=1}^{q-2}C_{r,q-r-1}(i\omega),
\]

\[
\mathcal B_q(\omega)=\sum_{r=1}^{q-1}B_{r,q-r}(i\omega).
\]

The top fundamentals supply the first term in \(\mathcal A_q\); bifundamental edges supply the second. The root term uses ordered pairs, which is why no extra factor of two appears in \(\mathcal B_q\). The final result is

\[
\boxed{
\frac{\pi^4}{3}C_T(T[SU(q)])
=\frac{q(q-1)}2+
\frac1\pi\int_0^\infty d\omega\,
\operatorname{Re}\!\left[
\widehat a(\omega)\mathcal A_q(\omega)
+\widehat b(\omega)\mathcal B_q(\omega)\right].
}
\]

Every object in the integrand is specified by finite coefficient extraction from \(M_p\). The original density is positive and exponentially decaying; the insertions are bounded. The Fourier kernels decay exponentially, and the finite characteristic functions are bounded on the real frequency axis. These facts justify the exchanges used to derive the integral.

## Exact three-flavor-tail integral

For \(q=3\), put \(x=\pi\omega\) and \(\varphi(x)=x/\sinh x\). The finite expressions simplify to

\[
\mathcal A_3=6\varphi+3x\varphi'+2\varphi^3,
\qquad
\mathcal B_3=2\varphi^2+4x\varphi\varphi'.
\]

After integration by parts, the dimensionless response is

\[
H_3=3+\frac92I_2+\frac{15}2J_2+2I_4-2J_4-4L_4,
\]

where

\[
I_2=\int_0^\infty\varphi^2dx=\frac{\pi^2}{6},
\quad J_2=\int_0^\infty(\varphi')^2dx=\frac{\pi^2}{18}-\frac13,
\]

\[
I_4=\int_0^\infty\varphi^4dx=\frac{\pi^2}{3}-\frac{\pi^4}{45},
\quad J_4=\int_0^\infty\varphi^2(\varphi')^2dx
=-\frac1{30}+\frac{\pi^2}{18}-\frac{\pi^4}{225},
\]

\[
L_4=\int_0^\infty\frac{\varphi^3\varphi'}x dx
=-\frac1{12}-\frac{\pi^2}{36}.
\]

These integrals follow from the exponential series for \(\operatorname{csch}^2x\) and \(\operatorname{csch}^4x\), with common lower cutoffs when individual integration-by-parts terms diverge. For example \(\int_\epsilon^\infty x^2\operatorname{csch}^4x\,dx=1/\epsilon-1/3-\pi^2/9+O(\epsilon)\); its divergence cancels in \(J_2,J_4,L_4\). Substitution proves the exact \(H_3\) given at the start.

## Remaining uniform estimate

The recurrence is explicit, but replacing every characteristic function by its particle-count bound loses the required cancellations and returns an \(O(q^3)\) estimate. The sphere value instead grows as \(\frac12q^2\log q\).

The Appell kernel is not Hermitian. As shown in [the Pólya note](tail-polya.md), its pair correlation need not be bounded pointwise by the product of one-point densities. Therefore that common determinantal-process shortcut cannot be used here.

A possible sufficient route is to bound the one-level intensity at the scale \(r/(\pi^2p)+O(\sqrt{r/p})\), together with a Fourier linear-statistic variance bound. Such estimates would control the positive Fourier kernels while retaining \(O(q^2\log q)\) scaling. They are not assumed in the result above. The universal proposition and the all-\(q\) balanced-tail inequality remain unresolved by this calculation.

The [companion program](tail-stress-kernel.py) evaluates the one-dimensional representation. It reproduces the exact two- and three-flavor-tail formulas; its optional higher-rank output is a numerical use of the recurrence, not a replacement for a uniform analytic estimate.
