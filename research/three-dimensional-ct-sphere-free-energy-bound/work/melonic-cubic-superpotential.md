# Cubic random superpotential and the sphere bound

Status, 2026-11-15: the three-dimensional random cubic $\mathcal N=1$ model supplies a genuine local microscopic candidate, unlike the quartic-superpotential tensor model at its upper critical dimension. In the stable, replica-diagonal melonic saddle, a comparison of the complete leading two-particle-irreducible metric functional with the $\mathcal N=2$ cubic model gives a positive leading sphere-bound gap. This is conditional on that conformal saddle and its metric/source completion; it does not establish a finite-rank fixed point or control a finite-rank remainder. The new comparison and kernel-slope calculation await independent review.

## Microscopic candidate

[Popov, arXiv:1907.02440v1](https://arxiv.org/html/1907.02440v1#S3), section 3, studies $M$ real scalar superfields with

\[
S=\int d^3x\,d^2\theta\,
\left[\frac12(D\Phi_i)^2+C_{ijk}\Phi_i\Phi_j\Phi_k\right],
\qquad
\mathbb E[C_{ijk}^2]\propto\frac{J^2}{M^2}.
\tag{1}
\]

The coefficients are real, symmetric, and constant over spacetime. The conformal saddle has component dimensions

\[
\Delta_\phi=\frac23,\qquad
\Delta_\psi=\frac76,\qquad
\Delta_F=\frac53.
\tag{2}
\]

The source gives real low-lying bilinear spectra and the expected stress supermultiplet. It does not compute its normalized stress two-point coefficient or prove the fixed point of every finite-$M$ sample.

For a fixed coefficient tensor, (1) is an ordinary local supersymmetric Lagrangian. Eliminating the auxiliary field gives

\[
V_C(\phi)=\frac12\sum_i\left(\frac{\partial W_C}{\partial\phi_i}\right)^2\geq0.
\]

There is also a useful genericity statement. A homogeneous cubic has a nonzero common complex zero of all its first derivatives precisely when its projective cubic hypersurface is singular. This discriminant is a nonzero polynomial in its coefficients: the Fermat cubic $\sum_i\phi_i^3$ is an explicit nonsingular example. A nondegenerate Gaussian distribution on real symmetric coefficient tensors therefore avoids that discriminant with probability one. For such a sample, compactness of the real unit sphere gives

\[
V_C(\phi)\geq c_C|\phi|^4,
\qquad c_C>0,
\tag{3}
\]

and the classical zero is unique. Equation (3) removes an unbounded-potential or generic flat-direction objection. Critical relevant-source tuning, infrared conformality, and quantum vacuum uniqueness remain separate requirements.

## Leading metric functional

Let $G(X,Y)$ denote the flavor-diagonal bilocal propagator, initially written in $\mathcal N=1$ superspace. The disorder average generates a cubic interaction in $G$, and the leading action per real multiplet has the usual form

\[
\Gamma_1[G,\Sigma;g]/M
=\frac12\operatorname{STr}\log(\mathcal K_g-\Sigma)
+\frac12\operatorname{STr}(\Sigma G)
-\lambda_1\int_{X,Y}G(X,Y)^3,
\tag{4}
\]

up to sign/auxiliary-contour conventions shared below. The value of the positive coefficient $\lambda_1$ can be absorbed into the normalization of the conformal propagator. For a general metric, (4) means its component expansion with a common covariant regulator; rigid supersymmetry on the deformed manifold is not assumed.

Compare this to the $\mathcal N=2$ model of [Chang–Colin-Ellerin–Peng–Rangamani, arXiv:2108.00027](https://arxiv.org/abs/2108.00027), with $N$ complex chiral fields and a complex Gaussian cubic superpotential. Write each complex field as two real $\mathcal N=1$ fields, $Z_i\propto X_i+iY_i$. The real superpotential is proportional to $\operatorname{Re}(C_{ijk}Z_iZ_jZ_k)$. Its covariance is proportional to

\[
\operatorname{Re}\left[
\sum_i Z_i(X)\overline Z_i(Y)\right]^3
=A(X,Y)^3-3A(X,Y)B(X,Y)^2,
\tag{5}
\]

where

\[
A=\sum_i[X_i(X)X_i(Y)+Y_i(X)Y_i(Y)],
\]

\[
B=\sum_i[Y_i(X)X_i(Y)-X_i(X)Y_i(Y)].
\]

For the flavor-symmetric saddle, the mixed bilocal $B$ vanishes. The averaged action and a pure common-metric source preserve the reflection $Y_i\mapsto-Y_i$, accompanied by complex conjugation of the Gaussian couplings; this sends $B\mapsto-B$. Consequently $B=0$ remains a stationary branch under a small pure metric variation. On that branch, (5) is just $A^3$.

After dividing by the $2N$ real multiplets, the restricted leading action is precisely (4), with a different constant value of $\lambda_1$. The kinetic terms of the real scalars, Majorana fermions and auxiliary fields match component by component. The coefficient change affects the normalization of $G$, not the conformal metric functional. The extra bilocal channel contributes through its fluctuation determinant at order one, rather than order $N$.

It follows, conditional on the stable symmetric saddle and matched sources, that the full leading pure-metric generating functional per real multiplet agrees in the two models. In particular,

\[
\boxed{
\frac{F_{\mathcal N=1,M}}M
=\frac{F_{\mathcal N=2,N}}{2N}+O(M^{-1}),
\qquad
\frac{C_{T,\mathcal N=1,M}}M
=\frac{C_{T,\mathcal N=2,N}}{2N}+O(M^{-1}).}
\tag{6}
\]

This is a comparison of the stationary functional with its metric dependence retained, not an inference from the equality of two-point scaling dimensions. It also does not identify the full theories or their bilinear spectra. The auxiliary measure is normalized in the original local theory and matched at the free point; no sphere factor is independently adjusted. A competing replica or internal-symmetry-breaking saddle would invalidate this application of (6).

## Explicit leading gap

The $\mathcal N=2$ cubic model has physical chiral charge $r=2/3$. Its round value and stress coefficient follow from the standard localization formula used in [the Wess–Zumino result](wess-zumino.md) and [the chiral insertion](n2-squashing.md). Thus (6) gives

\[
\boxed{
\frac FM=-\frac12\ell\left(\frac13\right)+O(M^{-1})
=0.1453953485922509\ldots+O(M^{-1}),}
\tag{7}
\]

\[
\boxed{
\frac{C_T}M
=\frac{16}{81\pi^2}-\frac1{3\sqrt3\pi^3}+O(M^{-1})
=0.01380725027079230\ldots+O(M^{-1}).}
\tag{8}
\]

Here $\ell'(z)=-\pi z\cot(\pi z)$ and $\ell(0)=0$. In particular,

\[
\frac F{C_T}\longrightarrow10.5303623633026\ldots>k_s,
\]

\[
\boxed{
\frac{F-k_sC_T}M
=0.05264738886875998\ldots+O(M^{-1}).}
\tag{9}
\]

The sign does not depend on the numerical quadrature: the existing one-chiral Wess–Zumino inequality gives the stronger leading comparison $F\geq(4\pi^2\log2/3)C_T$ under (6), whose coefficient is $k_s+2\zeta(3)$. The constant in (9) is the numerical value of the exact leading difference. There is no certified finite-$M$ threshold.

## Stress kernel normalization target

The direct $\mathcal N=1$ ladder computation provides a useful independent route to the remaining normalization problem. Popov's equations (3.3)–(3.4) give

\[
k_B(h,s)=
-\frac{2^{4/3}\sqrt\pi}{3\Gamma(1/6)}
\frac{\Gamma(\frac23-\frac h2+\frac s2)
\Gamma(\frac16+\frac h2+\frac s2)}
{\Gamma(\frac43-\frac h2+\frac s2)
\Gamma(\frac56+\frac h2+\frac s2)},
\]

\[
k_{BF}(h,s)=-k_B(h-\tfrac12,s-\tfrac12).
\tag{10}
\]

The stress superprimary has $(h,s)=(5/2,3/2)$ and $k_{BF}=1$. Differentiating (10) and using the digamma reflection and recurrence identities gives the exact slope

\[
\begin{aligned}
\left.\partial_h k_{BF}(h,\tfrac32)\right|_{h=5/2}
&=\frac12\left[
\psi(5/6)-\psi(1/6)+\psi(5/3)-\psi(7/3)
\right]\\
&=\boxed{\frac{2\pi}{\sqrt3}-\frac98}
=2.5025987284684357\ldots.
\end{aligned}
\tag{11}
\]

The scalar bottom-component spin-two root in the other tower is approximately $3.51911$, not the stress tensor. The physical stress tensor is a descendant of the fermionic superprimary in (10). Therefore a residue at $h=3,s=2$ in the $k_B$ sector cannot compute $C_T$. Equation (11) supplies the denominator of the correct residue; deriving its spectral seed and supercurrent Ward normalization would provide a direct check of (8). The source's eigenvalue equation alone does not fix those factors.

## Disorder and a finite-rank witness

The ensemble-averaged normalized correlators are not automatically a standalone member of the target theory class. The admissible object must be a fixed sample with its own full partition function and conformal limit. This does not make all disorder-based counterexample searches invalid: if almost every member of a probability family is an admissible CFT and the two observables are integrable, then

\[
\mathbb E\left[-\log|Z_C(S^3)|\right]
-k_s\mathbb E[C_T(C)]<0
\quad\Longrightarrow\quad
\mathbb P\{F(C)-k_sC_T(C)<0\}>0.
\tag{12}
\]

This is simply the expectation of the actual sample gap. It needs neither an interpretation of the averaged theory as a CFT nor self-averaging. It does require the *quenched* sphere average in (12), a shared sample normalization, and controlled finite-rank errors. Replacing it by $-\log\mathbb E|Z_C|$ would change the observable and does not establish (12).

For the present branch, the leading gap (9) is positive and extensive. A violation would therefore require a different physical saddle or a breakdown of the stated large-rank expansion, not a small correction to this diagonal melonic solution. The universal sphere-bound problem remains open.
