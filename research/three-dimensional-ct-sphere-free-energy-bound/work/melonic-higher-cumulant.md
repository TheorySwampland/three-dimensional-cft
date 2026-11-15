# Higher cumulants in a bounded random frame model

Status, 2026-11-15: the bounded random-frame quartic gives a concrete large-rank ensemble in which arbitrarily high disorder cumulants survive at leading order. Its disorder average reduces exactly, at a finite regulator, to a bilocal saddle coupled to one interacting scalar functional. The latter contains a nonzero three-vertex contribution already at cubic order in the quartic coupling, so the previous complete-two-vertex melonic ansatz does not apply. The sphere constant and stress coefficient have not been evaluated. This checkpoint was saved at Owner's requested batch cutoff; the derivation awaits independent review.

## Fixed sample and rank

Take $N$ real scalar fields and $M=\alpha N$ independent real Gaussian vectors $u_A$, with

\[
\mathbb E[u_{Ai}u_{Bj}]=\frac1N\delta_{AB}\delta_{ij},
\qquad A=1,\ldots,M.
\]

For each fixed sample, use the local action

\[
S_u[\phi]=\frac12\int\phi_i K\phi_i
+\frac g4\sum_{A=1}^M\int (u_A\cdot\phi)^4,
\qquad g>0.
\tag{1}
\]

Here $K$ is the common regulated scalar kinetic operator, including whichever local mass and curvature terms are being tuned. The random coefficients are constant in spacetime. Every sample has a nonnegative local quartic potential, so the usual real scalar regulator is available. This observation does not establish its infrared conformal branch.

Let $U$ be the $M\times N$ matrix of rows $u_A^T$. If $M\geq N$, it has full column rank almost surely and

\[
V_u(\phi)\geq\frac{g}{4M}
\left(\phi^TU^TU\phi\right)^2
\geq\frac{g\,\lambda_{\min}(U^TU)^2}{4M}\|\phi\|^4.
\tag{2}
\]

Thus the quartic is coercive and has a unique classical zero almost surely at finite rank. For $M<N$, the nullspace of $U$ has dimension $N-M$ almost surely. With the common kinetic operator in (1), those combinations decouple exactly as free fields. They must be retained in the full sphere and stress observables.

## Exact conditional Gaussian average

For fixed scalar configurations define the bilocal matrix

\[
G(x,y)=\frac1N\sum_i\phi_i(x)\phi_i(y).
\tag{3}
\]

Then $\chi_A(x)=u_A\cdot\phi(x)$, viewed as a random process over the disorder, is Gaussian with covariance $G$. Different $A$ are independent. Introduce the normalized single-field functional

\[
\mathcal Z_1[G]
=\mathbb E_{\chi\sim\mathcal N(0,G)}
\exp\left[-\frac g4\int\chi^4\right],
\qquad
\Phi[G]=-\log\mathcal Z_1[G].
\tag{4}
\]

At a finite spacetime regulator, the exact average of the interaction weight is

\[
\boxed{
\mathbb E_u\exp\left[-\frac g4\sum_A\int(u_A\cdot\phi)^4\right]
=\mathcal Z_1[G]^M.}
\tag{5}
\]

This is a conditional Gaussian identity; it does not approximate the quartic potential by a Gaussian random tensor.

For quenched observables one must apply the same identity to replicas. With replica indices $r,s$, the covariance is

\[
G^{rs}(x,y)=\frac1N\sum_i\phi_i^r(x)\phi_i^s(y),
\]

and $\mathcal Z_1$ in (4) is replaced by the normalized Gaussian expectation over the full replica covariance, with interaction $\sum_r\int(\chi^r)^4$. On a replica-diagonal saddle it factorizes into one copy of (4) per replica. Whether that saddle is the physical quenched saddle is a separate, unresolved question. The annealed average in (5) is not the sewing functional of a selected theory.

## Leading bilocal functional

At fixed finite spacetime regulator, the scalar flavor integral can be rewritten using its Gram matrix (3). Taking $N\to\infty$ with the number of regulated spacetime variables fixed gives the usual leading Gram entropy. Up to the inherited free-theory normalization,

\[
\boxed{
\frac1N\Gamma[G]
=\frac12\operatorname{Tr}(KG)
-\frac12\operatorname{Tr}\log G
-\frac12\operatorname{Tr}1
+\alpha\Phi[G].}
\tag{6}
\]

At $g=0$, $\Phi=0$, the saddle is $G=K^{-1}$, and (6) reproduces the $N$-scalar Gaussian determinant. The subtraction shown is that fixed Gaussian normalization, not an adjustable sphere constant. A continuum calculation would still need common local counterterms and a justified order of regulator and large-rank limits.

The functional $\Phi$ is an interacting one-scalar path integral with covariance $G$. In general it is not a finite polynomial in the bilocal $G$. Equation (6) is an explicit collective functional; identifying its complete continuum two-particle-irreducible representation requires retaining its entire expansion, not selecting only its second cumulant.

Let

\[
C_G(x,y)=\frac{\mathbb E_G\left[\chi(x)\chi(y)e^{-g\int\chi^4/4}\right]}
{\mathcal Z_1[G]}.
\]

Differentiation of the normalized Gaussian measure gives

\[
\frac{\delta\Phi}{\delta G}
=\frac12G^{-1}-\frac12G^{-1}C_GG^{-1}.
\]

The stationary equation of (6) is consequently

\[
\boxed{\alpha C_G=(\alpha-1)G+GKG.}
\tag{7}
\]

This is a concrete self-consistency equation replacing the usual finite melonic Schwinger–Dyson closure.

If a scale-invariant interacting limit makes the bare kinetic term irrelevant, then (7) would require $C_G=(1-1/\alpha)G$ at leading nonlocal order. Both covariances are positive in the regulated scalar construction, so a nonzero solution of this particular strong-coupling ansatz requires $\alpha>1$. For $\alpha<1$, dropping $GKG$ is inconsistent, in agreement with the exact free nullspace above. At $\alpha=1$ the same reduced ansatz degenerates. These statements do not exclude other infrared behavior or prove that a conformal solution exists for $\alpha>1$.

## Why higher cumulants survive

The quartic coupling tensor in (1) is proportional to

\[
\Lambda_{ijkl}=g\sum_{A=1}^M u_{Ai}u_{Aj}u_{Ak}u_{Al}.
\]

Independence of the rows implies that its connected $k$th cumulant has a factor $M$, while its $4k$ Gaussian components contribute $N^{-2k}$. Thus its natural scaling is

\[
\kappa_k(\Lambda,\ldots,\Lambda)\sim g^kM N^{-2k}.
\tag{8}
\]

There are connected contraction patterns with $2k$ independent scalar flavor loops. Their factor $N^{2k}$ leaves $g^kM=\alpha g^kN$. Hence these cumulants are not suppressed relative to the second cumulant at fixed $\alpha$ and $g$.

The exact functional (4) makes the same point without relying on index counting:

\[
\Phi[G]
=\sum_{k\geq1}\frac{(-1)^{k+1}}{k!}
\left(\frac g4\right)^k
\int\left\langle\chi(x_1)^4\cdots\chi(x_k)^4\right\rangle_{G,c}.
\tag{9}
\]

Every connected term in (9) is multiplied by $\alpha N$ in (6). At second order, the contribution with no self-contraction at either vertex is

\[
-\frac34 g^2\int_{x,y}G(x,y)^4.
\tag{10}
\]

At third order, the connected contraction with two propagators between each pair of vertices has Wick multiplicity $(4!)^3/(2!)^3=1728$, giving

\[
\boxed{+\frac92g^3\int_{x,y,z}
G(x,y)^2G(y,z)^2G(z,x)^2.}
\tag{11}
\]

The graph in (11) is two-particle irreducible with respect to its scalar propagator edges. Tadpole-containing terms are also present in the raw regulated functional; (10)–(11) identify particular nonzero monomials in that expansion, not a prescription to normal-order using a saddle-dependent covariance. Local critical subtraction must be carried out on the full functional.

Thus a bounded fixed-sample quartic can lead to additional leading vacuum and metric diagrams even though every complete two-vertex Gram block is nonnegative. The [weight-positivity theorem](melonic-weight-positivity.md) does not remove (11), nor does it permit assigning this three-vertex functional to a signed two-vertex edge.

If instead $M/N$ is sent to infinity while $g$ is scaled to keep the second cumulant of order $N$, then $g\sim\sqrt{N/M}$ and the $k$th contribution in this counting is $N(N/M)^{(k-2)/2}$. Higher cumulants then disappear for $k>2$, while the mean term grows and needs its own treatment. This identifies the additional limit required for a Gaussian-coupling universality argument; it is absent in the fixed-aspect-ratio model (1).

## Stress response and remaining calculation

The metric response must differentiate (6) and its saddle together. Suppressing indices and the common regulator, the on-shell quadratic response is

\[
W_{gg}^{(0)}
=N\left[\Gamma_{gg}
-\Gamma_{gG}(\Gamma_{GG})^{-1}\Gamma_{Gg}\right],
\tag{12}
\]

where $\Gamma$ in the bracket denotes the per-flavor functional in (6). The inverse is restricted to the correctly tuned physical saddle, with gauge or null directions treated as appropriate. The second variation of $\Phi$ contains the connected bilinear covariance of the interacting single-field measure in (4): varying its inverse quadratic kernel inserts $\chi(x)\chi(y)$, so a four-point function of that measure is required. It is not fixed by $C_G$ alone.

Equations (4), (7), and (12) specify a leading sphere/stress problem outside the previously solved complete-melon class. They do not yet solve it. A proposed conformal covariance $G$ would turn (4) into a one-component scalar theory with a nonlocal quadratic kernel and a local quartic interaction; that auxiliary problem is itself interacting. The original finite-sample theory (1) remains local. Large rank has therefore reduced the disorder dependence but has not made the remaining single-field functional Gaussian or solved its metric response.

The immediate missing work is: construct a stable replica-diagonal conformal solution of (7), tune all relevant finite-sample deformations consistently, evaluate the renormalized sphere value of (6), and compute the matched spin-two part of (12). None was completed before the batch cutoff. The bounded random-frame model is a concrete additional-leading-cumulant route, not an admissible counterexample or an established new CFT family.
