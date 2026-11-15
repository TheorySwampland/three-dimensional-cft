# Bosonic QED sphere correction from the boundary current

Status, 2026-11-15: the Maxwell boundary identity and large-rank photon counting give the scalar-QED relation $F_1=P/4-2/(3\pi^2)$, where $P$ is the next proper-photon-polarization coefficient. Using the new topological-current source yields $F_1=22/\pi^2-1$. That input explicitly conflicts with an older current calculation, so this numerical sphere coefficient is conditional on the stated source choice. The interpolation is a deduction within the conformal large-$N$ framework, not a primary-source quotation or a finite-$N$ theorem. The next stress coefficient is also unknown. The derivation awaits independent review.

## Common branch and normalization

Start with the critical $O(2N)$ model, written as $N$ complex scalars of charge one under a selected compact $U(1)$ subgroup. Couple that current to a compact four-dimensional Maxwell field on a half-space, at zero theta angle. The critical scalar mass and the Hubbard–Stratonovich tadpole are tuned throughout. The auxiliary boundary family is not a standalone three-dimensional theory; only its decoupled cusps are used for the target observable.

Write $g^2$ for the bulk Maxwell coupling, $\tau=2\pi i/g^2$, and define

\[
\lambda=Ng^2,\qquad
x=\frac{\lambda}{\lambda+16}\in[0,1],
\qquad t=\operatorname{Im}\tau
=\frac{\pi N}{8}\frac{1-x}{x}.
\tag{1}
\]

The endpoints $x=0$ and $x=1$ are, respectively, the ungauged critical $O(2N)$ theory and critical scalar QED with the same compact $U(1)$ normalization. The latter is the branch with a critical density-channel auxiliary field, not the tricritical branch obtained by omitting it. Its scalar action and auxiliary formulation are equations (43)–(44) of [Guo–Li, arXiv:2606.26623v1](https://arxiv.org/html/2606.26623v1).

The common compact-group and unit-charge convention is essential for the finite sphere constant. In particular, no gauge zero-mode factor or decoupled boundary factor is divided out separately.

## Proper polarization

At leading order, the transverse photon propagator on the boundary is

\[
D^{(0)}_{ab}(p)=\frac{16x}{N|p|}P_{ab}(p),
\qquad
P_{ab}=\delta_{ab}-\frac{p_ap_b}{p^2}.
\tag{2}
\]

Define the dimensionless next proper-polarization coefficient $\Pi_1(x)$ by

\[
\Gamma^{(2)}_{ab}(p)
=\frac{N|p|}{16}
\left[\frac1x+\frac{\Pi_1(x)}N+O(N^{-2})\right]P_{ab}(p).
\tag{3}
\]

Thus inversion gives

\[
D_{ab}(p)=\frac{16x}{N|p|}
\left[1-\frac{x\Pi_1(x)}N+O(N^{-2})\right]P_{ab}(p).
\tag{4}
\]

This is the proper polarization, not the connected matter-current correlator after external photon exchange. Using the latter in (3) would count reducible photon chains again.

At this order,

\[
\boxed{\Pi_1(x)=A+Bx.}
\tag{5}
\]

The degree bound follows directly from the effective action after integrating out the $N$ fundamental scalars. With canonically rescaled auxiliary fields, an $r$-leg vertex is $O(N^{1-r/2})$. An order-$1/N$ auxiliary two-point self-energy therefore has either one quartic vertex or two cubic vertices. Charge conjugation makes the action even in the photon field $A_a$, while the density auxiliary field $\sigma$ is even.

* A quartic vertex with two external photon legs is $AAAA$ or $AA\sigma\sigma$. Its internal contraction has respectively one photon or no photon.
* Two cubic vertices with one external photon each must both be $AA\sigma$, so their internal lines are one photon and one $\sigma$.
* Diagrams with both external photons on one $AA\sigma$ vertex and a second vertex supplying an auxiliary tadpole are removed by the common critical saddle tuning. They are not an additional independent contribution to the proper polarization.

The leading $\sigma$ propagator has no $x$ dependence, while each internal photon contributes precisely the factor $x$ in (2). Seagull vertices are included in this counting. Repeated leading quadratic bubbles have already been resummed in (2), and next-order counterterm insertions have the same allowed degree. There is consequently no quadratic or higher power of $x$ in the order shown in (5).

This argument requires the usual charge-conjugation-invariant critical branch. It does not apply unchanged to a nonzero Chern–Simons coupling, additional boundary marginal interactions, or a shifted saddle.

## Two endpoint coefficients

At $x=0$, the proper photon self-energy is the current two-point function of the ungauged critical $O(2N)$ model. Its relative correction is

\[
\boxed{A=-\frac{32}{9\pi^2}.}
\tag{6}
\]

This is [Diab et al., arXiv:1601.07198v2](https://arxiv.org/html/1601.07198v2), equation (1.9), with the number of real components set to $2N$. The relative correction is independent of the normalization of the chosen $O(2N)$ generator. For unit charges its leading proper-current coefficient is $N/(8\pi^2)$, giving the leading inverse photon coefficient $N/16$ in (3).

At $x=1$, the topological current is

\[
J_{\rm top}^{a}=\frac{i}{4\pi}\epsilon^{abc}F_{bc}.
\]

The supplied next-order result is

\[
C_J^{\rm top}
=\frac8{\pi^4N}
\left[1+\frac1N\left(4-\frac{272}{3\pi^2}\right)
+O(N^{-2})\right],
\tag{7}
\]

from [Guo–Li](https://arxiv.org/html/2606.26623v1), equations (18) and (60). This is a separated-point coefficient; a parity-even local background counterterm cannot shift its nonlocal momentum term. Matching (4) to (7) fixes

\[
\boxed{A+B=\frac{272}{3\pi^2}-4,
\qquad B=\frac{848}{9\pi^2}-4.}
\tag{8}
\]

The source reports a disagreement with the older current calculation of Huh et al. The present deduction takes the explicitly stated coefficient (7) as its input. The [focused current-subgraph calculation](bosonic-qed-current-subgraph.md) independently evaluates the disputed gauge self-energy insertion: it agrees with the new source's Appendix F and identifies a finite-term sign typo in its displayed equation (55). With the old table multiplicity included, that subgraph change accounts for the reported total discrepancy if the other diagrams agree as stated by the source. Those remaining diagrams have not been independently audited. Without the ungauged endpoint (6) and the degree argument (5), the single endpoint value (7) would be insufficient to determine the sphere integral.

The discrepancy is material: [Huh–Strack–Sachdev, arXiv:1307.6863v2](https://arxiv.org/html/1307.6863v2), equation (5), reports a relative topological-propagator correction of approximately $+0.578/N$, corresponding to $P\simeq-0.578$, whereas (8) gives $P\simeq5.18645$. The disputed insertion changes the relative current coefficient by $512/(9\pi^2)=5.764\ldots$. A change in a properly normalized separated-current coefficient cannot be absorbed into a local three-dimensional background counterterm. The subgraph check supports (7), while the completed endpoint still retains the other diagrams as accepted source input.

It is useful to keep that input variable. If the correctly normalized endpoint proper polarization is $\Pi_1(1)=P$, then $B=P-A$. The derivation below gives the general relation $F_1=P/4-2/(3\pi^2)$. This relation isolates the source-dependent coefficient from the interpolation argument; the numerical value in (14) uses the choice (8).

## Boundary derivative

Let $F_\partial$ be the boundary free energy of the Maxwell hemisphere system. The exact source identity is

\[
\frac{\partial F_\partial}{\partial t}
=\frac\pi8c_{22}-\frac1{4t}.
\tag{9}
\]

It is equation (3.6) of [Di Pietro–Gaiotto–Lauria–Wu, arXiv:1902.09567v2](https://arxiv.org/html/1902.09567v2). Their equation (2.54) has $V_2=-2\pi I$, so the topological-current convention above gives $c_{22}=4\pi^2C_J^{\rm top}$. Equations (3)–(4) therefore imply along the full auxiliary family

\[
c_{22}(x)=\frac{32x}{\pi^2N}
\left[1-\frac{x\Pi_1(x)}N+O(N^{-2})\right].
\tag{10}
\]

Since $dt/dx=-\pi N/(8x^2)$, (9) becomes

\[
\boxed{
\frac{dF_\partial}{dx}
=\frac{2x-1}{4x(1-x)}
+\frac{A+Bx}{2N}+O(N^{-2}).}
\tag{11}
\]

This fixes the integration weight; it is not inferred by assigning a sphere contribution to the endpoint propagator alone.

## Absolute cusp matching

At the ungauged cusp, the free Maxwell contribution is $\tfrac14\log(t/2)$. Matching the additive constant to the full critical $O(2N)$ sphere value gives

\[
\boxed{
F_\partial(x)=F_{O(2N)}
+\frac14\log\frac{\pi N}{16x(1-x)}
+\frac1N\left(\frac A2x+\frac B4x^2\right)
+O(N^{-2}).}
\tag{12}
\]

The compact Maxwell $S$-dual cusp prescription removes its decoupled Dirichlet contribution by adding $\tfrac14\log(2t)$, as in equations (3.14)–(3.15) of the same source. Taking $x\to1$ in (12) yields

\[
F_{\rm scalar\ QED}
=F_{O(2N)}+\frac12\log\frac{\pi N}{8}
+\frac1N\left(\frac A2+\frac B4\right)+O(N^{-2}).
\tag{13}
\]

The logarithmic term retains the usual gauge normalization. The two Maxwell subtractions concern the auxiliary four-dimensional system, not a removable topological sector of the final three-dimensional theory.

Using

\[
F_{O(2N)}=2NF_s-\frac{\zeta(3)}{8\pi^2}
+\frac2{9\pi^2N}+O(N^{-2}),
\]

with the next critical-vector sphere term already recorded in [the scalar analysis](alternative-mechanism.md), gives the new coefficient

\[
\boxed{
F_{\rm scalar\ QED}
=2NF_s+\frac12\log\frac{\pi N}{8}
-\frac{\zeta(3)}{8\pi^2}
+\frac1N\left(\frac{22}{\pi^2}-1\right)
+O(N^{-2}).}
\tag{14}
\]

Here $22/\pi^2-1=1.22906604013143\ldots$. The sphere coefficient is large enough that substituting small $N$ in the lower-order truncation is particularly unreliable. No claim of convergence or an error enclosure follows from (14).

## Fermion check and remaining scope

For $n$ free Dirac fermions at the ungauged endpoint, $A=0$. Their gauged endpoint has $\Pi_1(1)=368/(9\pi^2)-4$. Equations (11)–(13) give

\[
F_{\rm QED,fermion}
=nF_{\rm Dirac}+\frac12\log\frac{\pi n}{8}
+\frac1n\left(\frac{92}{9\pi^2}-1\right)+O(n^{-2}),
\]

which is exactly equation (5.8) of the Maxwell-boundary source after setting $n=2N_f$. This checks the integration factor, the complex/two-component flavor counting, and the gauge logarithm.

The scalar derivation assumes that the common critical large-$N$ boundary branch can be followed to the gauged cusp, order by order, with mass and tadpole tuning retained. The bounded polynomial dependence in (5) makes this limiting operation explicit at the computed order. It does not prove a uniform remainder or existence of a specific small-$N$ CFT.

In particular, write the next target-normalized stress expansion as

\[
C_T=\frac{3}{16\pi^2}
\left[N+\left(\frac{2476}{45\pi^2}-4\right)
+\frac{c_{T,2}}N+\cdots\right].
\]

Then the order-$1/N$ target gap contains the still-unknown combination

\[
\left(\frac{22}{\pi^2}-1\right)-2F_s c_{T,2}.
\]

Equation (14) is consequently a new sphere input, not a completed matched correction to $F-k_sC_T$, a finite-flavor sign theorem, or an admissible counterexample.
