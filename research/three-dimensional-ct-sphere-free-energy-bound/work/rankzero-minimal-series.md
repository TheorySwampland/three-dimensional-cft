# Rank-zero minimal series

## Status

This continuation identifies a concrete complex-measure family beyond the minimal theory already treated in [computable-family.md](computable-family.md). Its physical round-sphere localization problem reduces to a finite Bethe sum, and the Bethe equations reduce further to a single polynomial of degree \(r+1\). No new physical \(F\), \(C_T\), or bound sign has been computed here. The batch ended before matching the logarithm, dilogarithm, and contact-term conventions to the known rank-one answer.

## Source and physical family

Gang–Kim–Stubbs, [arXiv:2310.09080 / PRL 132, 131601](https://journals.aps.org/prl/pdf/10.1103/PhysRevLett.132.131601), equations (2)–(10), proposes rank-zero \(\mathcal N=4\) theories \(T_r\). Their UV description has gauge group \(U(1)^r\), one charge-one chiral per node, and

\[
K_{ab}=2\min(a,b),\qquad
W_{\rm mono}=\sum_{i=1}^{r-1}V_{m_i}.
\]

The monopole fluxes are \(m_1=(2,-1,0,\ldots)\), followed by the rows \((-1,2,-1)\) along the chain. Footnote 6 specifies the level convention: \(K\) is the bare matrix in \(U(1)_{-1/2}\) quantization, with conventional effective UV matrix \(K-\tfrac12I\). The surviving flavor generator is

\[
A=\sum_{a=1}^r aM_a,\qquad R_\nu=R_0+\nu A.
\]

The physical point is \(\nu=0\); the topological twists are \(\nu=\pm1\). The index and localization give enhancement evidence. A topologically twisted modular amplitude must not be substituted for the physical sphere value. Unit charges at every node screen the full ordinary electric charge lattice.

## Finite localization formula

Equations (26)–(30) of the same primary source give

\[
\mathcal W(u;\zeta)
=\frac12u^TKu+\zeta\sum_a au_a
+\frac1{(2\pi i)^2}\sum_a\operatorname{Li}_2(x_a),
\qquad x_a=e^{2\pi iu_a},
\]

\[
\Omega(u;\nu)
=\sum_a\frac{\log(1-x_a)}{2\pi i}
+(\nu-1)\sum_a au_a,
\]

\[
\mathcal H=e^{2\pi i\Omega}\det\partial_u^2\mathcal W,
\qquad
\mathcal F=\exp\!\left[2\pi i
\left(\mathcal W-u_a\partial_a\mathcal W
-\zeta\partial_\zeta\mathcal W\right)\right],
\qquad
Z_{g,p}=\sum_{\rm Bethe}\mathcal H^{g-1}\mathcal F^p.
\]

The Bethe equations are

\[
1-x_a=\eta^a\prod_{b=1}^r x_b^{2\min(a,b)},
\qquad \eta=e^{2\pi i\zeta}.
\]

For the physical round sphere, footnote 39 requires a background large gauge transformation to zero R flux on the base:

\[
\zeta\longmapsto\zeta+(\nu-1),
\qquad
\Omega\longmapsto\Omega-(\nu-1)\partial_\zeta\mathcal W.
\]

The latter cancels the explicit axial-mixing term in \(\Omega\). At zero real mass, the transformed Bethe parameter is therefore \(\eta=e^{2\pi i(\nu-1)}\), and the handle operator becomes

\[
\mathcal H_0(x)
=\prod_a(1-x_a)
\det\!\left(K+\operatorname{diag}\frac{x_a}{1-x_a}\right).
\]

This gives a finite route to the physical \(Z_{S^3}(\nu)=Z_{0,1}(\nu)\). The source's prescribed transformation must also be applied consistently to the fibering operator and its background contact terms. In particular, the fact that \(\eta=1\) at both the physical point and a twist does not make their sphere amplitudes equal: the background shifts affect the fibering weights.

## Scalar Bethe reduction

The following is an algebraic derivation obtained in this continuation, independent of assigning physical phases to the finite sum. Let

\[
Q_a(z)=U_a(z/2),\qquad Q_0=1,
\qquad h=\eta^{-1/2},
\]

where the square root is chosen continuously near \(\eta=1\). Solve

\[
P_r(z;\eta)=Q_{r+1}(z)-hQ_r(z)=0.
\tag{1}
\]

For a root at which the indicated denominators are nonzero, set

\[
x_a=1-Q_a^{-2}
=\frac{Q_{a-1}Q_{a+1}}{Q_a^2}.
\tag{2}
\]

The Chebyshev identity \(Q_a^2-Q_{a-1}Q_{a+1}=1\) gives the equality in (2). Telescoping the product, using \(Q_{r+1}=hQ_r\), gives

\[
\prod_{b=1}^r x_b^{\min(a,b)}
=\frac{h^a}{Q_a}.
\]

Consequently,

\[
\eta^a\prod_bx_b^{2\min(a,b)}
=\eta^ah^{2a}Q_a^{-2}
=Q_a^{-2}=1-x_a.
\]

Thus (1) gives a scalar representation of the Bethe solutions wherever (2) is regular. It is degree \(r+1\), matching the source's vacuum count. At \(\eta=1\), its distinct roots are explicitly

\[
z_j=2\cos\frac{(2j+1)\pi}{2r+3},
\qquad j=0,\ldots,r.
\tag{3}
\]

Some roots can have vanishing intermediate \(Q_a\) when \(2r+3\) is composite. Those are singular coordinates in (2), not a license to discard a term in the partition function. A generic-\(\eta\) regulator and the combined Bethe-sum limit are required. This issue is absent from the polynomial itself.

## Remaining calculation

The concrete next step is to match the transformed finite sum at \(r=1\) to the known \(T_{\min}\) amplitude and Hessian, fixing the relative branches between vacua. Only then should (1) be used to continue the vacua near \(\nu=0\) and differentiate the complete sum. For the enhanced \(\mathcal N=4\) theory, in the normalization derived in [computable-family.md](computable-family.md),

\[
F(\nu)=-\log|Z_{S^3}(\nu)|,
\qquad
C_T=-\frac3{\pi^4}F''(0).
\]

No rank-one matching, higher-rank numerical value, or asymptotic bound follows merely from the Chebyshev reduction. The new useful result is that this matching and differentiation can be carried out using \(r+1\) algebraic branches instead of an oscillatory \(r\)-dimensional integral. Neither the 2D minimal-model central charge nor the twisted modular matrix supplies the missing physical Hessian.

The broader \(T_{N,k}\) construction in Creutzig–Garner–Kim, [arXiv:2406.00138v2](https://arxiv.org/html/2406.00138v2), contains this family as \(N=1\) and gives additional proposed mirror descriptions. It was located as a possible later source, but no new physical sphere or stress-tensor formula from that paper was used here.
