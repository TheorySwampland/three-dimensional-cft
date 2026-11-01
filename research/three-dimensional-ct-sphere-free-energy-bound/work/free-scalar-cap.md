# Free scalar cap obstruction

Status: resumed exploration. The proposed auxiliary inequality $e_{\rm cap}\geq k_sC_T$ cannot complete the four-puncture cap route. In the actual three-dimensional free conformal scalar vacuum, the relevant SSA gap has a strictly positive lower limit. Consequently every finite cap limit, if it exists, obeys $e_{{\rm cap},s}<F_s=k_sC_{T,s}$. The stronger finite-geometry statement below does not assume existence of a cap expansion. This does not refute the original sphere bound, which the free scalar saturates. The new application of the cited entanglement theorems awaits independent review.

## Exact quantity to bound

Use the regions of [fusion-asymptotic.md](fusion-asymptotic.md): $A=A_1\cup A_2$ is the pair of cap disks, $B$ is the annulus, and $C,\overline C$ are the crossed regions. Put

\[
X=C\setminus A,\qquad Y=\overline C\setminus A.
\]

Then $C=A\cup X$, $\overline C=A\cup Y$, and $B=A\cup X\cup Y$. At a common ultraviolet regulator,

\[
\Delta_{\rm SSA}=2S(C)-S(A)-S(B)=I(X:Y\mid A)\geq0.
\]

The matched perimeter terms cancel. Define the finite effective cap quantity at any nondegenerate geometry by

\[
e(t)=F(C(t))-F-\frac12[I_{\rm disjoint}(t)+I_{\rm nested}(t)],
\qquad t=r/R.
\]

The exact relation is

\[
\Delta_{\rm SSA}(t)=2[F-e(t)].
\]

The earlier endcap expansion, when valid, identifies $\lim_{t\to1}e(t)=e_{\rm cap}$. It is enough here to prove a strictly positive lower bound on $\Delta_{\rm SSA}$, uniform as $t\to1$. Strictness at each fixed $t$ alone would not suffice.

## Finite entanglement witness independent of the conditioner

The following elementary consequence of squashed entanglement is the useful tool. Suppose local trace-preserving channels acting separately inside $X$ and $Y$ produce a fixed finite-dimensional entangled marginal $\sigma_{ab}$. They act trivially on the conditioning system $A$. Data processing and the definition of squashed entanglement imply

\[
I(X:Y\mid A)\geq I(a:b\mid A)\geq2E_{\rm sq}(\sigma_{ab})>0.
\]

The lower bound is independent of the state or size of $A$. In particular, no factorization or clustering assumption about the distant second cap disk is needed.

[Christandl–Winter, quant-ph/0308088](https://arxiv.org/abs/quant-ph/0308088) defines $E_{\rm sq}$ as half the infimum of conditional mutual information over all extensions. [Brandão–Christandl–Yard, 1010.1750v5](https://arxiv.org/html/1010.1750v5), theorem (9) and corollary (12), proves faithfulness using the distance to separable states in the one-way LOCC norm. The bound is independent of the conditioning dimension. Its precise numerical prefactor is unnecessary here; entropy units are taken to be natural logarithms throughout this note.

More explicitly, let

\[
\delta_0=\operatorname{dist}_{\rm LOCC^\rightarrow}(\sigma_{ab},\operatorname{Sep})>0.
\]

For any sufficiently accurate regulated approximation $\sigma_{ab,\epsilon}$, this distance is at least $\delta_0/2$. The cited theorem then gives a fixed positive bound $\gamma=c\delta_0^2/4$, with $c>0$ the theorem's constant in the chosen entropy units. This is a nonconstructive positive number, not a numerical estimate of the cap gap or a universal multiple of $C_T$.

### Completion of local filters

Vacuum distillability initially supplies selective local completely positive maps. One must not apply data processing to a normalized postselected branch as though it were trace preserving.

Instead rescale each filter so that its success effect satisfies $T(1_2)\leq1$, and add a local failure flag. In the Heisenberg picture, a channel to a three-dimensional output is

\[
\Phi^*(M)=T(M_{\rm success})+M_{\rm fail,fail}[1-T(1_2)],
\]

with off-diagonal success/failure blocks discarded. It is unital and completely positive, hence trace preserving in the state picture. Apply this construction on both sides.

The resulting fixed finite-dimensional state $\sigma_{ab}$ is entangled: projecting both local flags onto success produces the original entangled two-qubit branch with positive probability. Such local projections could not produce an entangled branch from a separable state. The full flagged state, not the postselected branch, is the state used in the CMI inequality.

## A fixed witness in the thin geometry

Translate to the center of the right cap disk and measure spatial coordinates in its radius $w/2$, where $w=R-r$. The cap disk becomes the unit disk. As $w/\rho\to0$, with $\rho=(R+r)/2$, the two arms approach

\[
X_{\rm end}=\{(x,y):|x|<1,\ y>\sqrt{1-x^2}\},\qquad
Y_{\rm end}=\{(x,y):|x|<1,\ y<-\sqrt{1-x^2}\}.
\]

Choose fixed disks $U_\pm$ of radius $1/4$, centered at $(0,\pm2)$. Their closures have positive separation from each other and from the boundaries of these arms. For all sufficiently small $w/\rho$, their translated and rescaled copies lie inside $X$ and $Y$. Small causal diamonds based on these disks remain inside the corresponding local algebras by the time-slice property.

The free scalar vacuum is one-copy distillable between these two diamonds. [Verch–Werner, quant-ph/0403089v3](https://arxiv.org/html/quant-ph/0403089v3), theorem 6.2, derives this from the Reeh–Schlieder property and noncommuting local observable algebras; its algebraic statement is independent of spacetime dimension. Those assumptions hold for the standard $2+1$-dimensional free scalar. Definition 5.2 gives the required local maps to an NPT two-qubit state. Lemma 6.3 permits their approximation by maps into the local observable C*-algebras.

Choose those maps once for the fixed reference diamonds, and complete them with flags as above. Translations and dilations map them to the physical cap. The conformal vacuum is invariant under these transformations, so the output state $\sigma_{ab}$ is the same for every sufficiently thin geometry. Its positive entanglement witness does not shrink with $w/\rho$.

It follows that there are constants $\gamma_s>0$ and $\eta_0>0$, depending on this fixed scalar-vacuum witness, such that

\[
\boxed{
\Delta_{{\rm SSA},s}(w/\rho)\geq\gamma_s
\quad\text{for}\quad0<w/\rho<\eta_0.
}
\]

Only one endcap was used. The proof neither adds presumed independent contributions from the two ends nor assumes their CMI factorizes.

## Order of the continuum limits

The finite-dimensional witness is extracted before taking an entropy difference or subtracting any constant term. For the free scalar, bounded local observables can be built from Weyl operators with smooth compactly supported smearing functions. Their vacuum expectations and finite products have the standard Gaussian continuum limit. The C*-algebra approximation in the distillability theorem allows a finite set of bounded observables to be chosen with a strict NPT margin. Factor its positive Choi matrix as $B^*B$, approximate the entries of $B$ by finite Weyl sums, and use the same factorization at the regulator. Positivity is then exact at every regulator. The finite sums of absolute coefficients provide a regulator-independent operator-norm bound, so the filters can be rescaled to contractions and completed with failure flags. The resulting finite output matrices converge entrywise, hence in trace norm, while retaining the entanglement margin.

At each regulator the conditioning region may contain many oscillator degrees of freedom. If finite-dimensional conditioning is needed for the quoted theorem, truncate those oscillators first and then remove that truncation. Conditional-entropy continuity with finite output systems $a,b$ makes this extension independent of the size of the conditioning Hilbert space; see [Alicki–Fannes, quant-ph/0312081](https://arxiv.org/abs/quant-ph/0312081). The entangled finite marginal, and hence its positive lower bound, is retained.

The required hierarchy is

\[
\epsilon_{\rm UV}/w\longrightarrow0
\quad\text{before}\quad w/\rho\longrightarrow0.
\]

The marginal convergence concerns observables in fixed diamonds after rescaling, and is independent of the far cap and annulus radius. Thus the lower bound survives as

\[
\liminf_{w/\rho\to0}\liminf_{\epsilon_{\rm UV}/w\to0}
I_\epsilon(X:Y\mid A)\geq\gamma_s>0.
\]

The SSA combination here has its perimeter divergences canceled before the geometric limit. This is a positive lower bound on that finite full combination; it is not an assertion that an arbitrary subtracted constant part of a divergent relative entropy must be positive.

## Consequence for the proposed cap bridge

Since the real conformal scalar exactly satisfies $F_s=k_sC_{T,s}$,

\[
\boxed{
\limsup_{t\to1}e_s(t)\leq F_s-\frac{\gamma_s}{2}
<k_sC_{T,s}.
}
\]

If a finite cap limit exists, this proves $e_{{\rm cap},s}<k_sC_{T,s}$ and refutes the proposed auxiliary bound on an admissible theory. If that limit does not exist, every limiting upper value still lies strictly below the required threshold, so the same proposed limiting proof step is unavailable. The conclusion is about the cap bridge; the original sphere inequality remains intact.

The exact conformal exchange $t\mapsto[(1-\sqrt t)/(1+\sqrt t)]^2$ established in the preceding note maps the opposite degeneration to this one and preserves the SSA gap. Thus $t\to0$ cannot restore saturation.

In fact this family has a positive uniform scalar gap over all $0<t<1$. On a compact middle interval, every geometry contains two separated diamonds with interiors stable under a small change of $t$. Each such neighborhood has a fixed entangled output witness. A finite subcover gives a positive minimum of their finitely many bounds; combine it with the bounds at the two endpoints. No continuity of an infinite-dimensional entropy is used in this compactness argument. Therefore optimizing the single semicircle modulus cannot approach scalar saturation.

## What a modified geometry would have to change

The witness argument extends to any family of SSA decompositions that, after a vacuum-preserving conformal transformation, contains the same two separated open diamonds inside $X$ and $Y$. Such a conformally nondegenerate family cannot approach a Markov equality in this vacuum, regardless of how its conditioning region changes.

A possible escape must lose this fixed configuration: for example, one arm could become arbitrarily thin relative to every common scale, the two arms could acquire infinite conformal separation, or the construction could approach a null Markov geometry. These are necessary ways to evade this particular witness argument, not evidence that an alternative construction succeeds. A numerical value for the optimal gap, or a classification of all such degenerations, is not obtained here.

### A topological obstruction to purely weak round deformations

There is also a simple reason ordinary weak-deformation SSA cells do not retain the absolute sphere constant. For a bounded regular planar region $R$, let $b_0(R)$ count connected components, $b_\partial(R)$ count boundary components, and $\chi(R)$ be its Euler characteristic. Then

\[
b_\partial(R)=2b_0(R)-\chi(R).
\]

Euler characteristic is additive under the relevant unions and intersections. Hence the coefficient of the baseline sphere term in an SSA combination for regions $C,D$ is

\[
\begin{aligned}
&b_\partial(C\cap D)+b_\partial(C\cup D)-b_\partial(C)-b_\partial(D)\\
&\qquad=2[b_0(C\cap D)+b_0(C\cup D)-b_0(C)-b_0(D)].
\end{aligned}
\]

For connected $C,D$ with connected union and an intersection having $k$ components, this coefficient is $2(k-1)$. Two weak normal deformations of the same round disk remain star-shaped with a common interior point, so their intersection is connected and this coefficient is zero. Adding any number of such SSA cells does not restore an $F$ term that cancels in each cell.

To retain the normalization in this class of constructions, at least one step must have a disconnected intersection or another topology-changing degeneration. If those steps retain fixed scaled vacuum witnesses, their positive gaps obstruct free-scalar saturation. This is a restriction on positive combinations of geometrically nondegenerate SSA steps; it does not rule out every many-cell, singular, or null construction. A new route would need to control its topology-changing degenerations and their finite amplitudes directly.

### Many separated contacts do not dilute the witness

One witness alone would not exclude dividing an inequality by a growing topology coefficient. A stronger statement handles an important many-cell class.

Suppose $M$ pairwise disjoint local neighborhoods contain pairs of diamonds in $X$ and $Y$, and each pair is a conformal image of a fixed reference configuration. Apply the local extraction channels simultaneously, retaining all failure flags. The marginal on each output pair $a_jb_j$ is the same entangled state as before: trace-preserving operations on other neighborhoods do not change that marginal. The outputs need not be independent.

Data processing followed by the CMI chain rule gives

\[
\begin{aligned}
I(X:Y\mid A)
&\geq I(a_1\cdots a_M:b_1\cdots b_M\mid A)\\
&=\sum_{j=1}^{M}I(a_j:b_1\cdots b_M\mid A a_1\cdots a_{j-1})\\
&\geq\sum_{j=1}^{M}I(a_j:b_j\mid A a_1\cdots a_{j-1})\\
&\geq2\sum_{j=1}^{M}E_{\rm sq}(\sigma_{a_jb_j})
\geq M\gamma_s.
\end{aligned}
\]

The same proof works for a fixed compact class of reference configurations with a common positive witness bound. This is the strong-superadditivity mechanism of squashed entanglement, used here without a factorization assumption on vacuum correlations.

For connected $C,D$ whose intersection has $k$ components, the baseline $F$ coefficient is $2(k-1)$. If the geometry provides $M\geq c_0(k-1)$ disjoint witness neighborhoods for some fixed $c_0>0$, then the scalar slack per unit $F$ coefficient is bounded below:

\[
\frac{\Delta_{{\rm SSA},s}}{2(k-1)}\geq\frac{c_0\gamma_s}{2}>0.
\]

Thus increasing the number of well-separated, conformally nondegenerate topology changes cannot restore scalar saturation after normalizing the absolute $F$ term. Positive weighted sums of steps in this class retain the corresponding positive slack.

A typical local contact covered by the argument has the interiors of the two regions on opposite sides of two approaching smooth boundaries. If the normal separation is $\ell$ and the boundary curvatures are $o(1/\ell)$, an isotropic rescaling by $\ell$ gives separated limiting half-planes in $X$ and $Y$, which contain a fixed diamond pair. A collection of such contacts separated by several times their local scales supplies the disjoint neighborhoods above. By contrast, weak same-sided normal deformations can produce thin difference lobes with shrinking relative interiors; in the round-disk regime their connected intersection makes the $F$ coefficient vanish.

This leaves concrete exceptions to investigate: contact neighborhoods may overlap so densely that no extensive disjoint subset exists; their conformal shape may degenerate so the finite entanglement witnesses lose a uniform bound; or the construction may approach null rather than spacelike geometry. The argument does not classify those cases, and does not claim a no-go theorem for all possible many-cell sewing inequalities.

## Gaussian alternative retained for future quantification

An independent calculation suggests a quantitative route, though it is not needed for the strict result above. For a finite bosonic Gaussian covariance $V$ in units $[q,p]=i$, with symplectic eigenvalues $\nu_j\geq1/2$,

\[
S(V)=N+\frac12\int_{-1/2}^{1/2}ds\,\log\det(V+is\Omega).
\]

This follows by integrating $\log(\nu_j+s)$ and using Williamson decomposition. In a CMI combination the $N$ terms cancel, and each integrand is a nonnegative log-determinant SSA combination because $V+is\Omega$ is positive Hermitian. Thus zero quantum CMI would imply the classical Markov equality for the full Wigner covariance at $s=0$.

For the free scalar, the equal-time field covariance is $X(x,y)=1/(4\pi|x-y|)$. Conditioning its Gaussian field values on the unit disk gives the exterior Dirichlet Green kernel of the fractional Laplacian $(-\Delta)^{1/2}$, which is strictly positive between separated points outside that disk. This supplies a conditional covariance witness. Turning it into a certified numerical lower bound for the original two-cap conditioner additionally requires control of the continuum Schur complement and of the distant obstacle. The finite-output distillability proof avoids those convergence steps. No numerical Gaussian lower bound is used in the conclusion of this note.
