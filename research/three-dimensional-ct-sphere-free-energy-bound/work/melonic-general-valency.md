# General-valency melonic stress response

Status, 2026-11-15: the scalar stress-residue identity extends from cubic interactions to arbitrary scalar melon valency. This gives a leading-order sphere bound for quartic and quintic scalar melon networks without assuming positive effective interaction weights. A stronger allocation bound applies when the weights are positive. These are conditional conformal-saddle results; they neither establish a local finite-rank CFT nor repair the known unstable quartic bosonic saddle. The new derivation awaits independent review.

The starting point is the general leading melonic 2PI action in [Fraser-Taliente–Wheater, arXiv:2412.10499v1, Section 5.2](https://arxiv.org/html/2412.10499v1). Its [retained source](../input/arxiv-2412.10499v1/source/03-FtildeCalculation.tex) writes the complete melon as a monomial in the dressed propagators and derives the corresponding marginality constraint. The stress normalization is the scalar seed already matched to the published coefficient in [the scalar-network note](melonic-scalar-network.md); no new stress normalization is chosen here.

## Assumption

Let scalar species have multiplicities $n_i>0$, conformal dimensions $z_i\geq1/2$, and diagonal propagators at a symmetry-preserving conformal saddle. These are physical scalar primaries, or auxiliary variables whose separated-point correlators represent such primaries; gauge-charged variables without positive physical two-point norms are outside this assumption. A melon $e$ has incidence multiplicities $\nu_{ie}$ and valency $q_e=\sum_i\nu_{ie}$. Assume a leading 2PI functional consisting of complete two-vertex melons, with no additional nonlocal leading term. Let $p_e$ denote its on-shell coefficient in the constrained sphere functional. For the sign-independent statement, the $p_e$ may be real with either sign. The saddle equations are

\[
\sum_i\nu_{ie}z_i=3,
\qquad
n_i b_i=\sum_e\nu_{ie}p_e,
\qquad b_i=b(z_i)=-B'(z_i).
\tag{1}
\]

The normalized sphere functional is

\[
F^{(0)}=\sum_i n_i B(z_i),
\qquad B(1/2)=F_s,\quad B(3/2)=0.
\tag{2}
\]

This uses the common regulated metric and source completion of the underlying 2PI construction. Merely assigning a generalized-free determinant to a collection of dimensions is insufficient. Disordered realizations additionally require the intended replica saddle; an annealed functional is not silently identified with the full quenched finite-sample theory.

Initially take $1/2<z_i<2$, $z_i\neq3/2$, so $b_i>0$ and the infrared kinetic term can be omitted. Endpoint statements below mean regular limits, not a claim that the same omission remains valid when the leading anomalous dimension vanishes. For signed weights assume that the physical stress pole in each connected interacting sector is simple. For positive weights this follows from the Perron argument below. Independent stress sectors must be resolved and their physical observables summed.

## Stress residue

Define

\[
C_s(a)=2^{3-2a+s}\pi^{3/2}
\frac{\Gamma(3/2-a+s)}{\Gamma(a)},
\qquad \tau=h-2,
\]

\[
Q_z(h)=-\frac{C_0(z)}{C_0(3-z)}
\frac{C_2(3-z-\tau/2)}{C_2(z-\tau/2)}.
\tag{3}
\]

Differentiating the self-energy with respect to a propagator gives the spin-two ladder

\[
K_{ij}(h)=Q_{z_i}(h)
\sum_e\frac{\nu_{ie}p_e}{n_i b_i}
\bigl(\nu_{je}-\delta_{ij}\bigr).
\tag{4}
\]

The factor in parentheses removes the distinguished external incidence before the remaining incidences are counted. Formula (4) holds for repeated species and all valencies. The other fields in the self-energy have total dimension $3-z_i$ by (1); this is why the same conformal integral $Q_{z_i}$ appears independently of $q_e$.

At $h=3$,

\[
Q_z(3)=\frac z{3-z},\qquad Q_z'(3)=\frac z{3-z}q(z),
\]

\[
q(z)=\frac12\left[
\psi(1+z)+\psi(5/2-z)-\psi(4-z)-\psi(z-1/2)
\right].
\tag{5}
\]

The Ward vectors remain

\[
R_i=z_i,\qquad L_i=n_i b_i(3-z_i).
\tag{6}
\]

Indeed, for each distinguished incidence,

\[
\sum_j(\nu_{je}-\delta_{ij})z_j=3-z_i,
\]

so (1) gives $KR=R$. Conversely,

\[
\sum_i\nu_{ie}z_i(\nu_{je}-\delta_{ij})
=\nu_{je}(3-z_j),
\]

which proves $LK=L$. Neither identity uses a sign assumption. If all $p_e>0$, the connected ladder $K(3)$ is nonnegative and irreducible and $R>0$, so its unit eigenvalue is simple. With signed weights simplicity is an explicit assumption, not a consequence of this calculation.

The diagonal resolvent residue is $-R_iL_i/(LK'R)$. Substitution into the previously normalized scalar Ward identity gives

\[
\boxed{
\frac{C_T^{(0)}}{C_{T,s}}
=\frac{64}{5\pi^2}LK'(3)R
=\sum_i n_iS_b(z_i),
}
\tag{7}
\]

\[
S_b(z)=\frac{64}{5\pi^2}z(3-z)b(z)q(z).
\tag{8}
\]

Thus the complete leading stress response is independent of the interaction valency after its stationary dimensions and multiplicities have been fixed. This extends the earlier cubic calculation; it does not assert that a signed ladder has a physical spectrum or positive stress norm.

## Sign-independent quartic and quintic bound

The existing [controlled scalar calculation](melonic-scalar-network.md#vertex-reduction) proves

\[
E(z):=\frac{B(z)-F_sS_b(z)}{b(z)}>0
\quad (1/2\leq z<3/2),
\qquad E'(z)<0,\quad E(3/2)=0.
\tag{9}
\]

For $q_e\geq4$, unitarity and marginality imply, for every incidence in that vertex,

\[
\frac12\leq z_i\leq 3-\frac{q_e-1}{2}\leq\frac32.
\tag{10}
\]

Suppose every active scalar occurs in at least one vertex of valency at least four, and no additional scalar species lies outside the interval (10). This includes all scalar-only networks whose active vertices have valency four or five, and can include cubic vertices sharing the same restricted species. Equations (2), (7), and (9) imply

\[
\boxed{
F^{(0)}-k_sC_T^{(0)}
=\sum_i n_i b(z_i)E(z_i)\geq0.
}
\tag{11}
\]

The gap is strictly positive whenever a species with nonzero leading multiplicity has $1/2<z_i<3/2$. This is a constituent-wise statement, so negative $p_e$ and cancellations among the stationary equations cannot reverse it. No sum-of-squares representation of the microscopic potential is assumed.

It follows that replacing a positive quartic interaction by a bounded non-sum-of-squares quartic interaction cannot produce a leading violation merely by changing the signs of the melon coefficients, as long as the same local conformal 2PI and simple-stress-pole assumptions continue to hold. If the altered interaction changes the leading diagrams, the theorem no longer supplies its sphere or stress functional.

## Sign-independent Yukawa extension

Allow additional cubic Yukawa vertices containing one scalar and two Dirac incidences. The full scalar and fermion Ward vectors from [the mixed-network calculation](melonic-scalar-network.md#mixed-scalar-and-yukawa-network) are unchanged when some scalar-cubic vertices are replaced by scalar vertices of higher valency. The scalar row uses only the sum $3-z_i$ of the other incidence dimensions, as in (4). Every fermion row still belongs to a cubic Yukawa vertex, so its original two-structure block and the constraint $z+x+y=3$ are unchanged. The same left-vector cancellation therefore gives the raw response

\[
\frac{C_T^{(0)}}{C_{T,s}}
=\sum_a M_aS_b(z_a)+\sum_iN_iS_f(x_i),
\qquad
F^{(0)}=\sum_a M_a B(z_a)+\sum_iN_iD(x_i).
\tag{12}
\]

As before, signed weights require a physical simple stress pole rather than a Perron inference. The fermion function is the raw $S_f$, with no Yukawa-only redistribution into the scalar sector. The new [analytic raw-fermion estimate](melonic-fermion-raw-gap.md) proves

\[
D(x)-F_sS_f(x)
\geq c_f(3/2-x),
\quad
c_f=2D(1)-\frac{832F_s}{15\pi^2}>\frac1{25},
\quad 1\leq x\leq3/2.
\tag{13}
\]

Consequently, if all scalar dimensions satisfy $1/2\leq z_a\leq3/2$,

\[
\boxed{
F^{(0)}-k_sC_T^{(0)}
\geq\sum_aM_ab(z_a)E(z_a)
+c_f\sum_iN_i(3/2-x_i)\geq0.
}
\tag{14}
\]

This statement is independent of the signs of the effective interaction weights. It is strict if an extensive scalar has an interior dimension or a Dirac constituent has $x_i<3/2$. In particular, scalar vertices of valency at least four mixed with cubic Yukawa vertices satisfy the scalar dimension condition automatically. The remaining signed scalar-cubic issue is precisely the possible appearance of a scalar above $3/2$.

## Positive-weight allocation

For $p_e>0$, (1) also gives the exact vertex decomposition

\[
F^{(0)}-k_sC_T^{(0)}
=\sum_ep_e\sum_i\nu_{ie}E(z_i).
\tag{15}
\]

The cubic result already establishes $\sum_i\nu_{ie}E(z_i)\geq E(1)$, including a possible scalar above $3/2$, using the shadow identity $E(3-z)=-E(z)$. For quartic and quintic vertices every term is nonnegative and at least one incidence satisfies $z_i\leq3/q_e$. Therefore

\[
\sum_i\nu_{ie}E(z_i)\geq E(3/q_e)>E(1)
\qquad (q_e=4,5).
\tag{16}
\]

For a quintic vertex each $z_i\leq1$, giving the additionally useful bound $\sum_i\nu_{ie}E(z_i)\geq5E(1)$. Consequently an arbitrary positive scalar network of cubic, quartic, and quintic vertices obeys

\[
\boxed{
F^{(0)}-k_sC_T^{(0)}
\geq E(1)\sum_{e:q_e=3}p_e
+E(3/4)\sum_{e:q_e=4}p_e
+\max\{E(3/5),5E(1)\}\sum_{e:q_e=5}p_e.
}
\tag{17}
\]

In particular it exceeds $117\sum_ep_e/2000$. This uses the previously proved certificate $E(1)>117/2000$; no unchanged numerical certificate has been rerun.

When cubic Yukawa vertices are also present, allocate multiplicities to scalar and Yukawa incidences using (1) and its fermion counterpart. The established raw-response redistribution vanishes separately on each Yukawa vertex because $z+x+y=3$. The earlier positive Yukawa bound therefore combines with (17) to give the coarser universal statement

\[
F^{(0)}-k_sC_T^{(0)}
>\frac{117}{2000}\sum_{e\,\mathrm{scalar}}p_e
+\frac{21}{1000}\sum_iN_i.
\tag{18}
\]

Here the scalar sum can contain cubic, quartic, and quintic melons, including scalar dimensions above $3/2$ in cubic vertices. Every active fermion multiplicity is fully allocated to its Yukawa incidences. This positive-weight result is complementary to the sign-independent result (14), whose scalar dimensions must stay at or below $3/2$.

## Sextic endpoint and polynomial scope

For a sextic melon, marginality and scalar unitarity force every incident $z_i=1/2$. At that point $b(1/2)=0$. With finite positive multiplicities and positive active weights, (1) would require

\[
0=n_i b(1/2)=\sum_{e\ni i}\nu_{ie}p_e>0,
\]

which is impossible. Thus no positive sextic melon is active in the extensive strongly coupled saddle described here. A vertex of valency greater than six is excluded already by the dimension sum. Sextic vector or tensor effects with anomalous dimensions or interactions beginning at subleading order require a separate expansion; this theorem gives no conclusion about their first nonzero gap.

For local polynomial interactions among scalar and spin-one-half primaries with no derivatives, unitarity leaves only a short list at this leading melonic scaling. Four fermions have dimension at least four and cannot obey the dimension-three constraint. Two fermions and two scalars saturate the free bounds and are inactive at a positive extensive saddle, by the analogous stationarity argument. The nontrivial two-fermion possibility is cubic Yukawa, already controlled in [the positive-network theorem](melonic-multispecies.md). Scalar cubic, quartic, and quintic vertices are covered above when their on-shell weights are positive; quartic and quintic scalar networks have the additional sign-independent result (11).

This classification concerns the dimension sum of the complete-melon ansatz. It does not classify all local CFT interactions, gauge theories, higher-spin constituents, or strongly correlated diagrams outside that ansatz. An odd real scalar polynomial is not supplied with a bounded potential merely by appearing in the list. A local stabilizer, a controlled finite-rank critical point, and the same full sphere normalization remain necessary to turn any formal saddle into an admissible theory.

## Remaining escape

Algebraically, a signed-weight loophole must involve a scalar above $3/2$, a failure of the complete-melon metric/source completion, or a singular stress sector. Dimension counting confines a scalar above $3/2$ to a scalar cubic vertex; it cannot occur in a scalar quartic vertex or in a cubic Yukawa vertex. The auxiliary sum-of-squares cubic construction already has positive weights and satisfies the earlier bound.

The complementary [complete-melon positivity theorem](melonic-weight-positivity.md) now removes the signed-weight option under its physical hypotheses: a complete two-vertex Hermitian Wick contraction is a positive Gram norm, and the matched sphere integral turns it into a nonnegative on-shell multiplier. This remains true with correlated disorder or consistently inherited mixed auxiliary contours. Its explicit coercive non-sum-of-squares quartic example shows why microscopic boundedness alone does not imply a positive auxiliary Gaussian representation; it also explains why a negative eigenvalue of an auxiliary quadratic form does not generate a negative physical complete-melon weight. A genuinely different signed auxiliary saddle must violate some stated Gram, kinematic-grouping, or complete-melon hypothesis. The algebraic sign-independent result (14) does not need that positivity theorem.

For the standard real tetrahedral tensor candidate, the separate [quartic stabilization note](melonic-quartic-stability.md) supplies a stronger microscopic obstruction: an explicit rank-four tensor forces the pillow or double-trace stabilizer to grow beyond its standard fixed-coupling melonic scaling. Retaining the usual conformal quartic kernel independently forces a complex singlet pair. Those obstructions and the gap theorem answer different questions: the latter shows that even a physically repaired quartic saddle with the same complete-melon response would not produce a leading negative gap.

All displayed observables are leading extensive coefficients at fixed dimension and multiplicity ratios. A positive coefficient excludes an asymptotic violation only for a controlled family with smaller remainders. It does not prove the original inequality at a specified finite rank, and a vanishing leading coefficient gives no sign information about the first correction.
