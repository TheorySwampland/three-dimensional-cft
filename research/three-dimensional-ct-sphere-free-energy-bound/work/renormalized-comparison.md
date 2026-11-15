# Gaussian optimization and continuum subtraction

Status: exploration, 2026-11-15. Three natural repairs of [the positive Gaussian comparison](normalization-comparison.md) have precise limitations. A positive Gaussian reference cannot convexify a genuinely nonconvex total critical action. Covariance optimization introduces an explicitly negative susceptibility term. Most decisively, the standard local-subtraction filter applied to the actual sphere-gap functional is negative along a free massive-scalar flow, including arbitrarily close to its free conformal endpoint. These are sharp tests of proposed proof steps, not counterexamples to the fixed-point CFT inequality. The calculations below await independent review.

## Gaussian change of reference

Consider a finite-dimensional positive integral with total action \(S(x)\). Replacing its Gaussian reference by any positive precision matrix \(A\) writes

\[
S(x)=\frac12x^TAx+V_A(x),\qquad
\nabla^2V_A(x)=\nabla^2S(x)-A.
\tag{1}
\]

If \(\nabla^2S\) has a negative direction at even one configuration, no positive \(A\), local or nonlocal, makes \(V_A\) convex. Choosing \(A\) from a self-consistent mass or from the exact covariance does not alter this elementary obstruction.

For the explicitly Wick-tuned sextic action from the preceding note,

\[
S[\phi]=\frac12\langle\phi,K\phi\rangle
+g\int_{S^3}:\!\phi^6\!:\,_{C_\Lambda},\qquad
K=-\nabla^2+\frac34,
\tag{2}
\]

evaluate the Hessian on the normalized constant fluctuation at the constant configuration \(\phi^2=3C_\Lambda\). Its eigenvalue is

\[
\frac34-180gC_\Lambda^2.
\tag{3}
\]

Thus no positive Gaussian reference convexifies (2) whenever

\[
gC_\Lambda^2>\frac1{240}.
\tag{4}
\]

For \(g:\!\phi^4\!:\,_{C_\Lambda}\), the corresponding constant-mode eigenvalue at \(\phi=0\) is \(3/4-12gC_\Lambda\), so the obstruction occurs when \(gC_\Lambda>1/16\). These are statements about the displayed Wick-tuned actions. They do not replace a calculation of every additional counterterm in an arbitrary critical theory. Their point is that changing the reference covariance cannot by itself restore the convexity already lost in the proposed Wick-polynomial repair.

## Optimization susceptibility

There is a second issue even if one obtains a useful comparison at each fixed covariance. Let \(Q_a(x)\) be a linearly independent set of quadratic observables and define the constrained Gibbs functional

\[
\Gamma(q,C)=\inf_{p:\,\mathbb E_pQ=C}
\left\{\mathbb E_p S(q,x)+\int p\log p\right\}.
\tag{5}
\]

The integration measure, including its fixed normalization, is the same as in the partition function. Introduce

\[
W(q,J)=\log\int e^{-S(q,x)+J\cdot Q(x)}dx,
\qquad
\Gamma(q,C)=\sup_J[J\cdot C-W(q,J)].
\]

At the physical covariance, \(J=0\), and \(F(q)=\min_C\Gamma(q,C)\). Suppose the relevant derivatives exist and the quadratic susceptibility

\[
M_{ab}=\operatorname{Cov}_\mu(Q_a,Q_b)
\tag{6}
\]

is nonsingular on the chosen independent directions. Put \(v_a=\operatorname{Cov}_\mu(Q_a,S_q)\). Differentiating the Legendre transform and the stationarity equation gives

\[
\Gamma_{CC}=M^{-1},\qquad
\Gamma_{qC}=v^TM^{-1},
\]

\[
\boxed{F''=\Gamma_{qq}-v^TM^{-1}v.}
\tag{7}
\]

The subtracted term is the variance of the orthogonal quadratic projection of the centered metric score:

\[
P_QS_q=v^TM^{-1}(Q-\mathbb E Q),\qquad
\operatorname{Var}(P_QS_q)=v^TM^{-1}v.
\tag{8}
\]

In fact,

\[
\Gamma_{qq}=\mathbb E S_{qq}
-\operatorname{Var}(S_q-P_QS_q).
\tag{9}
\]

Thus when the metric score is quadratic, its entire fluctuation is restored by the negative term in (7). A fixed-covariance comparison does not control it.

The failure of positivity under optimization is exact even for two Gaussian variables. Relative to the fixed measure \((2\pi)^{-1}d^2x\), take

\[
S(q,x)=\frac12x^T\begin{pmatrix}1+q&0\\0&1-q\end{pmatrix}x,
\qquad |q|<1.
\]

For every positive covariance \(C\),

\[
\Gamma(0,C)=\frac12[\operatorname{Tr}C-2-\log\det C]\geq0,
\qquad \Gamma_{qq}(q,C)=0.
\tag{10}
\]

Nevertheless,

\[
F(q)=\frac12\log(1-q^2),\qquad
F'(0)=0,\qquad F(0)+\eta F''(0)=-\eta<0,
\tag{11}
\]

where \(\eta=3k_s/\pi^4\). This auxiliary integral is not a CFT. It proves that even a nonnegative gap functional for every fixed covariance cannot simply be minimized over covariance. A successful optimization method needs a quantitative budget for (8), in addition to its fixed-reference inequality.

## Continuum Wick comparison

The naive replacement of convex potentials by Wick-ordered potentials also fails in a UV-finite continuum comparison. Start with one free conformal scalar on the unit round sphere, with

\[
K=-\nabla^2+\frac34,\qquad
\lambda_k=k^2-\frac14,\qquad\text{multiplicity }k^2,
\quad k=1,2,\ldots .
\tag{12}
\]

Add a positive mass squared \(u\). In the local tadpole subtraction whose conformal finite one-point function vanishes, the relative sphere free energy is

\[
\boxed{
f(u)=F(u)-F_s
=\frac12\log\det{}_2(1+uK^{-1})
=\frac12\sum_{k=1}^{\infty}k^2
\left[\log\left(1+\frac u{\lambda_k}\right)-\frac u{\lambda_k}\right]<0
}
\tag{13}
\]

for \(u>0\). This series converges absolutely because \(K^{-1}\) is Hilbert–Schmidt in three dimensions. It is the genuine Gaussian expectation of the exponential of the integrated Wick square, with its fixed normalization; no subtraction of a divergent relative-entropy finite part is involved.

Indeed, the normalized interacting path measure \(\mu_u\) is Gaussian with covariance \((K+u)^{-1}\). Its relative entropy with respect to the conformal Gaussian \(\gamma\) is finite, and the exact comparison reads

\[
f(u)=\mathbb E_{\mu_u}V_u+D_{\rm KL}(\mu_u\Vert\gamma),
\qquad
\mathbb E_{\mu_u}V_u=u f'(u)<0,
\tag{14}
\]

\[
D_{\rm KL}(\mu_u\Vert\gamma)
=\frac12\sum_k k^2\left[
\log\left(1+\frac u{\lambda_k}\right)-\frac u{\lambda_k+u}\right]>0.
\tag{15}
\]

The positive relative entropy does not compensate the negative Wick interaction energy enough to make (13) positive.

Under the natural Wick-covariant uniform field dilation, the coupling becomes \(u\mapsto ue^{2s}\). Since

\[
f'(u)=-\frac u2\sum_k\frac{k^2}{\lambda_k(\lambda_k+u)}<0,
\qquad
f''(u)=-\frac12\sum_k\frac{k^2}{(\lambda_k+u)^2}<0,
\]

one obtains

\[
\boxed{\left.\frac{d^2}{ds^2}f(ue^{2s})\right|_{s=0}
=4u f'(u)+4u^2 f''(u)<0.}
\tag{16}
\]

Thus a Wick-ordered functional B-theorem with the same convexity sign as the unrenormalized theorem is false already for a local continuum Gaussian deformation. Choosing the exact massive Gaussian as the optimized reference makes its residual interaction and relative entropy both zero, but transfers the entire value (13) into the reference determinant. That determinant must still be included in an absolute sphere comparison.

The round spectrum and its zeta prescription are also used in [Santoni–Scardino, arXiv:2603.09799v1](https://arxiv.org/html/2603.09799v1), equations (11)–(13). That paper tests an interpolating sphere free energy. The Berger stress-response and gap-filter calculation below is a separate deduction.

## Exact massive Berger response

Let \(F(q,u)\) be the scalar determinant for the metric in the preceding note, with \(q=1\) round and with mass squared \(u\). Write

\[
H(u)=\left.\partial_q^2F(q,u)\right|_{q=1},
\qquad A=u-\frac14,
\]

\[
S_1(A)=\sum_{k=1}^{\infty}\frac1{k^2+A},\qquad
S_2(A)=\sum_{k=1}^{\infty}\frac1{(k^2+A)^2}.
\tag{17}
\]

The mode derivatives are \(\lambda'=-z^2-1/4\) and \(\lambda''=2z^2\). The finite sums over \(z=-k+1,-k+3,\ldots,k-1\) obey

\[
\frac1k\sum_z z^2=\frac{k^2-1}{3},\qquad
\frac1k\sum_z z^4=\frac{(k^2-1)(3k^2-7)}{15}.
\]

Consequently the determinant Hessian, with its local zeta subtraction, is

\[
\boxed{
H(u)=\frac A{15}+\frac1{24}
+\frac{16A^2-80A-87}{480}S_1(A)
+\frac{A(16A^2+40A+29)}{160}S_2(A).
}
\tag{18}
\]

To derive the finite polynomial part explicitly, the shell summand is

\[
\frac7{30}L-\frac{11A}{30}-\frac1{12}
+\frac{16A^2-80A-87}{480L}
+\frac{A(16A^2+40A+29)}{160L^2},
\qquad L=k^2+A.
\]

Use \(\zeta(-2)=0\) and \(\zeta(0)=-1/2\); the remaining two sums converge. The Mittag–Leffler expression is

\[
S_1(A)=\frac{\pi a\coth(\pi a)-1}{2a^2},
\qquad a=\sqrt A,\qquad S_2(A)=-\partial_A S_1(A),
\tag{19}
\]

with its regular analytic continuation when \(A\leq0\).

At \(u=0\), the useful exact sums are \(S_1=2\), \(S_2=\pi^2-8\), and \(S_3=32-3\pi^2\). Equations (13) and (18) give

\[
F(u)=F_s-\frac{\pi^2}{16}u^2+O(u^3),
\]

\[
\boxed{H(0)=-\frac{\pi^2}{32},\qquad H'(0)=\frac{\pi^2}{40}.}
\tag{20}
\]

The first value agrees with the free-scalar \(C_T\) in the target normalization. Away from \(u=0\), \(H(u)\) includes the response of a massive theory and is not being identified with a conformal stress coefficient.

## Counterterm filtered gap

Set \(x=mR\), so \(u=x^2\) after scaling the sphere to unit radius. Consider the proposed interpolating gap

\[
G(x)=F(1,x^2)+\eta H(x^2).
\tag{21}
\]

It agrees with \(F-k_sC_T\) at a conformal endpoint. Its UV value is zero by scalar saturation. The standard filter removing vacuum and Einstein terms is

\[
\mathcal P=(1-x\partial_x)\left(1-\frac13x\partial_x\right).
\tag{22}
\]

Radius variation is understood at fixed physical mass. Thus \(\mathcal P\) annihilates the local \(R^3\) and \(R\) contributions, including their Berger derivatives. This statement concerns the standard common UV prescription with those two power-law local subtractions, not arbitrary added higher-curvature terms singular in the mass.

Equation (20) gives

\[
G(x)=\frac{\eta\pi^2}{40}x^2+O(x^4).
\]

But \(\mathcal P[x^2]=-x^2/3\). Therefore

\[
\boxed{
\mathcal P G(x)=-\frac{\eta\pi^2}{120}x^2+O(x^4)
=-0.017015214606986\ldots\,x^2+O(x^4)<0
}
\tag{23}
\]

for every sufficiently small positive \(x\). This is a continuum local QFT counterexample to nonnegativity of the counterterm-filtered sphere-gap interpolant. It excludes applying the filter to the raw positive comparison and retaining its sign.

The infrared sign is explicit as well. For \(a=\sqrt{x^2-1/4}>0\), the round determinant is

\[
F(1,x^2)=-\frac{\pi a^3}{6}
+\pi\int_a^\infty\frac{t^2}{e^{2\pi t}-1}dt.
\tag{24}
\]

Using (18)–(19),

\[
H(x^2)=\frac{\pi(80a^4-40a^2-87)}{1920a}
+O(\operatorname{poly}(a)e^{-2\pi a}).
\]

Expansion in \(x\) gives

\[
F=-\frac\pi6x^3+\frac\pi{16}x-\frac\pi{256x}+O(x^{-3}),
\]

\[
H=\frac\pi{24}x^3-\frac{7\pi}{192}x
-\frac{641\pi}{15360x}+O(x^{-3}).
\]

Since \(\mathcal P[x^{-1}]=8x^{-1}/3\),

\[
\boxed{
\mathcal P G(x)
=-\frac{\pi(60+641\eta)}{5760x}+O(x^{-3})
=-\frac{0.105052572787147\ldots}{x}+O(x^{-3}).
}
\tag{25}
\]

It approaches the trivial infrared endpoint from below. Neither (23) nor (25) contradicts the target: the intermediate massive theories are not CFTs, and both endpoint gaps equal zero.

## Consequence for continuation

The positive finite-cutoff theorem remains valid in its original domain. Its extension cannot be obtained merely by changing to a positive Gaussian covariance, replacing bare powers by Wick powers while retaining strong-B convexity, optimizing a fixed-covariance inequality, or applying the usual vacuum/Einstein subtraction filter while retaining positivity.

A viable variational repair must control the explicit susceptibility \(v^TM^{-1}v\) together with the absolute optimized determinant. A viable RG repair needs a different positive continuum functional, rather than \(\mathcal P G\). These are concrete additional requirements. No corresponding universal estimate is established here.
