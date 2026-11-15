# Scalar ladder residue and stress normalization

Status, 2026-11-15: an explicit normalization reduces the stress coefficient in a mixed melonic model to the scalar component of its ladder resolvent. This is a calculation tool, not a value of the stress coefficient for a new admissible theory. It retains the full matrix mixing and fixes the normalization against one real free scalar. The endpoint expansion below gives a concrete finite-part target for the disordered cubic Gross–Neveu–Yukawa candidate.

## Scalar spectral measure

Let $M$ real scalar fields have leading scaling dimension $\Delta$, with their two-point functions normalized to one. Use conformal blocks and partial waves as in [Chang–Colin-Ellerin–Peng–Rangamani, arXiv:2112.09157v2, Appendix A, equations (28) and (32)](https://arxiv.org/html/2112.09157v2#A3). Their scalar generalized-free spectral density at the stress location $h=3$, $J=2$ is

\[
\rho_\Delta
=\frac{45\pi}{64}
\frac{\Gamma(\frac32-\Delta)^2\Gamma(\Delta-\frac12)\Gamma(\Delta+1)}
{\Gamma(\Delta)^2\Gamma(\frac52-\Delta)\Gamma(4-\Delta)}.
\tag{1}
\]

The Gamma recurrence and reflection identities give the equivalent elementary expression

\[
\boxed{
\rho_\Delta
=-\frac{45\pi\Delta\tan(\pi\Delta)}
{64(\frac32-\Delta)(1-\Delta)(2-\Delta)(3-\Delta)}.}
\tag{2}
\]

At removable singularities such as $\Delta=1$, take the continuous limit. In the candidate interval $1/2<\Delta<1$, $\rho_\Delta$ is positive. The external-scalar generalized-free seed is universal; model dependence enters through the ladder resolvent.

## Matrix resolvent

Let $K(h,J)$ be the full ladder matrix in a basis containing the scalar–scalar three-point structure, labeled $c$. Put

\[
R_{cc}(h)=\left[(1-K(h,2))^{-1}\right]_{cc},
\qquad
\mathcal R_T=\mathop{\rm Res}_{h=3}R_{cc}(h).
\tag{3}
\]

Assume the scalar seed and mixed-kernel conventions are matched, the stress pole is simple, and no other spin-two conserved operator coincides with it in the interacting singlet channel. The stress-block coefficient is then

\[
a_{\sigma\sigma T}=-\frac{\rho_\Delta}{M}\mathcal R_T.
\tag{4}
\]

The source convention has free-scalar central charge $3/2$, whereas this unit uses $C_{T,s}=3/(32\pi^2)$. Thus the source central charge is $16\pi^2$ times the target central charge. Combining its Ward relation $C_T^{\rm source}=9\Delta^2/(4a_{\sigma\sigma T})$ with (4) yields

\[
\boxed{
\frac{C_T}{M C_{T,s}}
=-\frac{3\Delta^2}{2\rho_\Delta\mathcal R_T}.}
\tag{5}
\]

In particular, an eigenvalue derivative of the full ladder matrix alone does not determine $C_T$: the scalar projection of its pole, or equivalently the appropriate left- and right-eigenvector factors, is required.

If the scalar–scalar matrix entry vanishes and the remaining structures form a block $A$, the Schur complement is

\[
\kappa(h)=K_{cA}(h)[1-K_{AA}(h)]^{-1}K_{Ac}(h),
\qquad R_{cc}(h)=\frac1{1-\kappa(h)}.
\tag{6}
\]

Whenever the auxiliary block is invertible near the stress pole,

\[
\boxed{
\frac{C_T}{M C_{T,s}}
=\frac{3\Delta^2}{2\rho_\Delta}\kappa'(3),
\qquad\kappa(3)=1.}
\tag{7}
\]

The prime differentiates the exchanged conformal dimension $h$ at fixed external dimensions and fixed theory parameters. It is not a derivative along the family of theories. These formulas do not permit changing an off-diagonal kernel factor just to force a preferred central charge; the kernel must first satisfy the metric Ward normalization.

## Scalar endpoint

Write $\epsilon=\Delta-1/2$. Equation (2) has the Laurent expansion

\[
\rho_{1/2+\epsilon}
=\frac{3}{16\epsilon}+\frac{91}{80}
+\left(\frac{4321}{1200}-\frac{\pi^2}{16}\right)\epsilon
+O(\epsilon^2).
\tag{8}
\]

The pole is expected: the generalized-free spin-two double-trace pole approaches the stress location as $\Delta\to1/2$. The correct free limit of (7) requires

\[
\kappa'(3)=\frac1{2\epsilon}+a_0+O(\epsilon).
\tag{9}
\]

Substitution gives the simple matched expansion

\[
\boxed{
\frac{C_T}{M C_{T,s}}
=1+\left(2a_0-\frac{31}{15}\right)\epsilon+O(\epsilon^2).}
\tag{10}
\]

This simultaneously provides a normalization check and reduces the first departure from scalar saturation to the finite part $a_0$ of one effective ladder derivative.

For the cubic disordered GNY family with $N$ Dirac fermions and $\lambda=M/N$, the gap equation in [Prakash, arXiv:2207.13983v2, equation (9)](https://arxiv.org/html/2207.13983v2#S3) implies

\[
\lambda\epsilon\longrightarrow\frac5{8\pi}.
\]

Consequently, if

\[
\frac{C_T}{C_{T,s}}=M+\chi_\infty N+o(N)
\]

in the large-$\lambda$ expansion of the leading large-rank result, then

\[
\boxed{\chi_\infty=\frac5{8\pi}\left(2a_0-\frac{31}{15}\right).}
\tag{11}
\]

The [candidate analysis](melonic-candidate.md) gives the corresponding sphere excess $F_D(5/4)=0.151918567470318\ldots$ per Dirac species. Thus the endpoint sign changes precisely when

\[
\chi_\infty>\frac{F_D(5/4)}{F_s}
=2.380905497098548\ldots,
\]

or equivalently

\[
a_0>7.017201508194416\ldots.
\tag{12}
\]

Neither (11) nor (12) assigns a value to $a_0$. Evaluating the correctly normalized mixed kernel is the remaining stress calculation. Finite-rank conformal existence, quenched normalization, and remainder control remain separate requirements before an asymptotic sign could identify an admissible counterexample.
