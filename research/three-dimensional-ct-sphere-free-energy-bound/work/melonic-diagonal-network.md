# Diagonal Yukawa network and the common stress channel

Status, 2026-11-15: an arbitrary connected network of diagonal cubic Yukawa vertices reduces to the previously solved single-ratio melonic model in its leading common-metric sector. The reduction includes the full stress-residue projector, not just the scaling dimensions. The effective edge weights obey a positive transportation problem with an exact existence criterion. The result retains the replica-diagonal conformal-saddle and finite-rank qualifications of [the cubic GNY calculation](melonic-candidate.md), and awaits independent review.

## Model and conclusion

Let scalar species $a$ contain $M_a$ real fields and fermion species $i$ contain $N_i$ Dirac fields. All multiplicities grow proportionally to a common large-rank parameter; the number of species is fixed. Allow independent Gaussian-disordered vertices only of the form

\[
g^{ai}_{\alpha r}{}^{s}\,
\sigma_a^\alpha\bar\psi_{ir}\psi_i^s.
\]

An edge $(a,i)$ is present when this coupling has nonzero leading variance. Both fermion legs belong to the same species, although their internal flavor indices need not coincide. This is the meaning of *diagonal* here. Vertices mixing distinct fermion species are outside this result.

Put

\[
M=\sum_aM_a,\qquad N=\sum_iN_i,\qquad
\lambda=\frac MN,
\qquad r_a=\frac{M_a}M,\qquad s_i=\frac{N_i}N.
\]

Assume a connected all-edge-active conformal saddle with positive scalar and fermion two-point amplitudes, no extra leading interactions, and the common metric/source completion of the earlier model. Then its leading sphere and total stress observables are

\[
\boxed{\overline F=N\mathcal F(\lambda)+o(N),
\qquad
\overline C_T=NC_{T,s}\mathcal C(\lambda)+o(N),}
\tag{1}
\]

where $\mathcal F,\mathcal C$ are exactly the functions in [the one-ratio calculation](melonic-candidate.md), independently of the graph and positive variance values. Therefore

\[
\boxed{\overline F-k_s\overline C_T
>\frac{59}{10000}N+o(N).}
\tag{2}
\]

The last expression compares leading coefficients; the remainder is not bounded at a specified finite rank. An ensemble is not a standalone CFT. Applying this result to finite samples requires their infrared admissibility, replica/saddle control, and a matched quenched prescription. Heterogeneous diagonal variances alone do not create a new leading counterexample mechanism.

## Dimension collapse

Every active edge imposes the melonic marginality condition

\[
\eta_a+2x_i=3,
\qquad \eta_a=\Delta_{\sigma_a},\quad x_i=\Delta_{\psi_i}.
\]

A path through the connected bipartite graph therefore forces

\[
x_i=x,qquad \eta_a=\eta=3-2x
\]

for all species. In the unitary interacting branch, $1<x<5/4$ and $1/2<\eta<1$. Dimension collapse by itself does not establish (1): the stress response still depends on the coupled propagator equations and their residue. Those are treated next.

## Amplitude balance

Write the positive melon coefficient of edge $(a,i)$ as $w_{ai}$. For example, with coupling variance $J_{ai}/N_i^2$ and the conventional flavor sums, $w_{ai}=M_aJ_{ai}$. The species-resolved leading infrared 2PI functional is

\[
\Gamma_{\rm IR}
=\sum_a\frac{M_a}{2}\operatorname{Tr}\log F_a^{-1}
-\sum_iN_i\operatorname{Tr}\log G_i^{-1}
+\sum_{a,i}w_{ai}\,\mathcal I[F_a,G_i],
\tag{3}
\]

\[
\mathcal I[F,G]=\frac12\int_{X\times X}
F(x,y)\operatorname{tr}\bigl[G(x,y)G(y,x)\bigr].
\]

The integral includes the common metric measures; the traces over spinor indices and space are distinguished. Irrelevant bare kinetic terms have been removed only in the same leading conformal limit used for the original cubic model. Critical source subtraction and local terms are understood in that prescription. The scalar sign in the fermion loop is contained in $\operatorname{tr}(GG)$.

For a common-shape ansatz write

\[
F_a=f_aF,
\qquad G_i=g_iG,
\qquad f_a,g_i>0,
\qquad E_{ai}=w_{ai}f_ag_i^2.
\]

Varying (3) gives the scalar and fermion self-energy equations. They reduce to one common pair precisely when, for some $J_*>0$,

\[
\boxed{\sum_iE_{ai}=M_aJ_*,
\qquad
\sum_aE_{ai}=N_i\lambda J_*.}
\tag{4}
\]

The factor two from the two fermion legs is already included in the derivative of $\mathcal I$; it must not be added again to the second equation. Summing either condition gives $\sum_{ai}E_{ai}=MJ_*$. The common equations are then exactly

\[
F^{-1}=J_*\operatorname{tr}(GG),
\qquad
G^{-1}=-\lambda J_*FG,
\tag{5}
\]

with the same kernel products and signs as the earlier GNY saddle. Thus the conformal dimension is determined by the same $\lambda(x)$, and the variance data only determine the relative amplitudes $f_a,g_i$.

## Positive scaling criterion

Normalize the edge flow by

\[
e_{ai}=\frac{E_{ai}}{MJ_*}.
\]

It has row margins $r_a$ and column margins $s_i$. For a set $A$ of scalar vertices, let $\mathcal N(A)$ be its fermionic neighborhood. A finite positive amplitude scaling exists if and only if

\[
\boxed{\sum_{a\in A}r_a
<\sum_{i\in\mathcal N(A)}s_i
\quad\text{for every nonempty proper scalar subset }A.}
\tag{6}
\]

The empty and full subsets are the equality exceptions. If $\mathcal N(A)$ is every fermion vertex, strictness follows automatically from $A$ being proper. For disconnected support the criterion is applied separately in each component, with equal total row and column mass in that component.

Necessity is elementary:

\[
s(\mathcal N(A))-r(A)
=\sum_{a\notin A,\ i\in\mathcal N(A)}e_{ai}>0.
\]

Connectedness guarantees at least one crossing edge for every nonempty proper $A$. Conversely, reserve a small positive amount $\epsilon$ on every allowed edge. Since the finite collection of strict inequalities (6) has positive slack, $\epsilon$ can be chosen so that the remaining margins satisfy the nonnegative weighted Hall inequalities. The usual source–row–column–sink max-flow construction supplies the remaining nonnegative transport. Restoring the reserved amounts gives a strictly positive feasible edge flow.

To obtain the required multiplicative amplitude form, minimize

\[
\sum_{(a,i)}e_{ai}\left(\log\frac{e_{ai}}{w_{ai}}-1\right)
\]

over the transport polytope. A minimizing edge cannot vanish: moving toward a strictly positive feasible transport would have derivative $-\infty$ at that boundary. Interior stationarity therefore gives

\[
e_{ai}=w_{ai}u_av_i,\qquad u_a,v_i>0.
\]

Choose $f_a$ proportional to $u_a$ and $g_i$ proportional to $\sqrt{v_i}$, absorbing the common scale into $J_*$. Strict convexity makes $e$ unique, while the factors have the expected reciprocal scaling freedom on a connected graph. This supplies (4) without assuming equal variances.

A tight inequality with a crossing edge forces that edge's flow to zero. It does not supply a finite positive-amplitude all-edge-active saddle. In that case a possible infrared branch must drop edges, change the assumed scaling, or otherwise leave the present ansatz.

## Common metric functional

Conditions (4) are independent of the spacetime metric. If $F[g],G[g]$ solve the common leading equations on a deformed smooth background, then $f_aF[g],g_iG[g]$ solve every species equation with the same constants $f_a,g_i$. This statement holds for the full bilocal equations, not merely their conformal dimensions on the sphere.

Substitution into (3) gives

\[
\Gamma_{\rm IR}\big|_{\rm common}
=\frac M2\operatorname{Tr}\log F^{-1}
-N\operatorname{Tr}\log G^{-1}
+MJ_*\mathcal I[F,G]
+\Gamma_{\rm local}.
\tag{7}
\]

The amplitude logarithms multiply traces of the identity. In the common conformal prescription they do not shift the real sphere constant or separated-point stress coefficient. Equation (7) is the single-ratio generating functional, with the same inherited absolute normalization. It is not a prescription to normalize each species independently on the sphere.

On a stable branch continuously selected by the common metric, this proves equality of the leading metric functionals and hence their metric responses. No claim is made that all other fluctuation channels are identical. An instability or competing nonuniform saddle can invalidate the assumed branch; (7) does not decide that dynamical question.

## Stress projector

The ladder formulation gives an independent constructive way to see exactly which part of the response is unchanged. Define

\[
P_{ai}=\frac{e_{ai}}{r_a},\qquad
Q_{ia}=\frac{e_{ai}}{s_i}.
\]

Both are row stochastic, and $r_aP_{ai}=s_iQ_{ia}=e_{ai}$. Use the normalized species fluctuations $\delta F_a/f_a$ and $\delta G_i/g_i$. With $A(h)$ and $B_0(h)$ the spacetime blocks in [the single-ratio ladder](melonic-candidate.md#spin-two-ladder), its action is

\[
v_i\longmapsto A(h)v_i+A(h)\binom10\sum_aQ_{ia}c_a,
\]

\[
c_a\longmapsto B_0(h)\sum_iP_{ai}(1,1)v_i,
\tag{8}
\]

where $v_i$ has the two fermionic tensor structures and $c_a$ is the scalar component. Eliminating the fermion block produces the scalar Schur complement

\[
\boxed{K_{\rm scalar}^{\rm eff}(h)=\kappa(h)PQ,
\qquad R_{\rm scalar}(h)=[1-\kappa(h)PQ]^{-1}.}
\tag{9}
\]

The normalized matrix

\[
W=D_r^{-1/2}eD_s^{-1/2}
\]

obeys $D_r^{1/2}PQD_r^{-1/2}=WW^T$. Therefore every eigenvalue of $PQ$ is nonnegative. Stochasticity bounds them above by one; connected support makes eigenvalue one simple. Its right eigenvector is the all-ones vector and its stationary left vector is $r$. Hence the Perron projector is

\[
\Pi_{ab}=r_b.
\]

At $h=3$, the earlier calculation gives $\kappa(3)=1$. All other eigenvalues $\mu<1$ remain regular there, while the stress pole is

\[
\boxed{\mathop{\rm Res}_{h=3}R_{ab}(h)
=-\frac{r_b}{\kappa'(3)}.}
\tag{10}
\]

For external scalars of species $a$, the normalized connected four-point seed carries $1/M_a$. Its stress residue therefore contains

\[
\frac{r_a}{M_a\kappa'(3)}=\frac1{M\kappa'(3)},
\]

exactly the total-scalar normalization in [the scalar Ward-residue formula](melonic-stress-residue.md). This proves the $C_T$ part of (1), with no dependence on the edge flow. It also explains why replacing $M$ by one selected species multiplicity, or differentiating an arbitrary nonuniform eigenvalue, would give the wrong total stress coefficient.

## Example and consequence

Take two scalar and two fermion species with

\[
r=(2/3,1/3),\qquad s=(1/4,3/4),\qquad
e=\frac1{60}\begin{pmatrix}12&28\\3&17\end{pmatrix}.
\]

Then

\[
PQ=\frac1{225}\begin{pmatrix}152&73\\146&79\end{pmatrix},
\qquad \operatorname{spec}(PQ)=\{1,2/75\}.
\]

The nonuniform bilinear spectrum is altered by the second eigenvalue, while the stress residue is unchanged. This is a genuinely interacting connected graph, not a disjoint tensor product of single-ratio theories.

For a disconnected active graph, apply the result to each connected interacting component and retain any free fields. Free Dirac fields have a strictly positive scalar-reference gap and free real scalars saturate. Thus any leading conformal saddle built only from these diagonal vertices, with the stated common-metric and positive-amplitude assumptions on its active components, inherits a positive leading gap from the earlier one-ratio theorem. A new melonic counterexample search needs off-diagonal fermion vertices, additional leading interactions, or a controlled failure of these saddle assumptions.
