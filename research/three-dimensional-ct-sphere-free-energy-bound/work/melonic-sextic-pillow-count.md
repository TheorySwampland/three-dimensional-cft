# Sextic pillow face count at the free scalar boundary

Status, 2026-11-15: provisional continuation stopped at Owner's batch cutoff. A stranded-graph reduction isolates the quadratic sextic correction for a restricted density-times-pillow action at fixed three-dimensional large rank. The argument below is conditional on the tuned massless expansion and on suppressing the other sextic invariant couplings as stated. It does not establish a physical fixed point at the formal value $g_4=54/\pi^3$, and does not establish the all-loop completeness of the beta functions used to identify that value. The new counting reduction awaits independent review.

## Restricted interaction

The candidate comes from [Harribey, arXiv:2109.08034v2](https://arxiv.org/html/2109.08034v2), the short-range $U(N)^3$ sextic model. Its field has $N^3$ complex components, hence $2N^3$ canonically normalized real scalar components. The branch under investigation sets the wheel and the other two sextic couplings to zero at the displayed order. Its remaining interactions have the schematic normalization

\[
V_6=\frac{g_4}{N^5}\rho P+\frac{g_5}{N^6}\rho^3,
\qquad
\rho=\bar\phi_{abc}\phi_{abc},
\tag{1}
\]

where $P$ is a quartic pillow invariant, or the color-symmetric sum of them. Fixed numerical factors in the source's invariant basis do not affect the powers of $N$ below. Both $g_4$ and $g_5$ are held fixed as $N\to\infty$.

The motivating truncated beta equations have a nonzero necessary root $g_4=54/\pi^3$, while leaving $g_5$ unresolved at that order. That observation is not used as a premise for the graph counting. In particular, a zero of the displayed low-loop polynomial is not asserted to be an exact three-dimensional CFT.

## Vacuum face bound

Consider a Wick graph with $V_4$ density-times-pillow vertices and $V_5$ density-cubed vertices. Put $V=V_4+V_5$. There are $E=3V$ propagators, each carrying three colored strands. At each sextic invariant, every colored strand pairs a complex field with a conjugate field.

After excluding propagators that start and end at the same spacetime interaction vertex, every closed color face traverses at least two propagators. Therefore

\[
\sum_{\text{color face }f}\operatorname{length}(f)=3E=9V,
\qquad
F\leq\left\lfloor\frac{9V}{2}\right\rfloor.
\tag{2}
\]

The associated rank weight obeys

\[
\boxed{
N^{F-5V_4-6V_5}
\leq N^{-\lceil V/2\rceil-V_5}.}
\tag{3}
\]

This bound does not require planarity or melonic dominance. It uses the three stranded index colors and the absence of spacetime tadpoles. At $V=2$, it permits an absolute $g_4^2/N$ term, while a $g_4g_5$ term is at most $N^{-2}$ and a $g_5^2$ term at most $N^{-3}$. Every term with $V\geq3$ is at most $N^{-2}$.

The $V=2$ pillow-pillow scaling is attained by pairing the two copies of the same invariant with opposite complex orientation. Each of the nine index contractions closes a two-propagator face, giving $F=9$. This is the positive contribution to the squared sextic coupling tensor; cancellation cannot remove the leading norm for a nonzero fixed $g_4$ in the restricted action (1).

## Two stress insertions

For the separated, transverse-traceless stress two-point function, the interaction potential enters the stress only through a metric trace, and scalar improvements have zero transverse-traceless projection. Thus both stress insertions can be treated as flavor-diagonal bilinear vertices, as in [the sextic vector counting argument](sextic-counting.md).

Erase a stress insertion and join its two adjacent scalar propagator segments. This operation preserves each colored face and hence the rank power. Erasing both stress insertions therefore produces a vacuum skeleton with $3V$ propagators. There are three possibilities for a self-loop in that skeleton:

* A self-loop containing no stress insertion was already an ordinary scalar tadpole. It vanishes in the massless dimensional prescription, or is removed by the common critical relevant-source subtraction.
* A self-loop containing exactly one stress insertion is a stress–scalar-bilinear subgraph. Its nonlocal transverse-traceless projection vanishes, independently of how the remaining legs at that interaction vertex are connected.
* A self-loop containing both stress insertions attaches the rest of the graph to their loop at one spacetime interaction point. The rest carries zero external momentum and is a scalar mass insertion. The fully tuned zero-momentum mass subtraction removes this term before interpreting the nonlocal stress response. Bare regulator-dependent tadpoles cannot be dropped after assigning a finite stress coefficient.

After these subtractions, every surviving nonlocal stress graph has a self-loop-free compressed skeleton. The bound (3) therefore applies unchanged. In particular, a linear-$g_4$ graph vanishes: with one sextic interaction its compressed skeleton consists entirely of self-loops. There is no surviving $g_4/N$ term despite the loose face bound at $V=1$.

Second metric seagulls and vacuum/Einstein counterterms have to be retained in the full regulated functional, but their purely local momentum terms do not change the separated nonlocal stress coefficient. The statement here concerns that coefficient after the critical subtraction, not an unrenormalized off-shell sphere Hessian.

## Conditional leading gap

Rewrite (1) in terms of canonical real scalar components and its completely symmetric real sextic coupling tensor. At quadratic order, the general sextic relation already established in [the sextic-vector derivation](sextic-vector.md) is

\[
\frac{\delta C_T}{C_{T,s}}
=-\frac{32}{15}\operatorname{tr}\gamma_\phi,
\qquad C_{T,s}=\frac3{32\pi^2}.
\tag{4}
\]

The trace of the leading anomalous-dimension matrix is a positive constant times the squared real coupling-tensor norm. Equations (2)–(3) imply, for the restricted action,

\[
\operatorname{tr}\gamma_\phi
=\frac{A_Pg_4^2}{N}+O(N^{-2}),
\qquad A_P>0.
\tag{5}
\]

The coefficient $A_P$ depends on the source's precise invariant and coupling normalization and has not been evaluated in this continuation. Its positivity and rank order follow from the attained two-vertex norm. Neither a value for it nor a finite-rank error enclosure is claimed.

The order-$g_4^2/N$ sphere vacuum diagram is proportional to the conformally renormalized integral of a dimension-three sextic two-point function. That integral vanishes at $d=3$, as derived explicitly in the preceding sextic note. All surviving higher-vertex vacuum diagrams obey (3). Consequently the same formal conformal expansion gives

\[
F=2N^3F_s+O(N^{-2}),
\]

\[
C_T=2N^3C_{T,s}
-\frac{32A_Pg_4^2}{15N}C_{T,s}+O(N^{-2}),
\]

\[
\boxed{
F-k_sC_T
=\frac{32F_sA_Pg_4^2}{15N}+O(N^{-2}).}
\tag{6}
\]

Thus the first nonzero correction favors the target if a physical branch has exactly the restricted scaling (1) and the usual controlled massless expansion. The argument is all-coupling in the limited sense that higher powers of fixed $g_4,g_5$ cannot enter this same rank order. It is not a convergence proof for the perturbation series or a uniform nonperturbative remainder bound.

## Unresolved fixed-point condition

The principal gap is the relation between (1) and a full finite-$N$ fixed point. Setting the other invariant couplings to zero in a truncated beta system does not prove that the corresponding subspace is preserved to all loop orders. Induced wheel or other sextic couplings can have fractional or enhanced large-rank scaling. If their effective vertex coefficients are larger than $N^{-5}$, the estimate (3) no longer controls their contribution, and they could change the leading balance.

If every induced sextic invariant instead has a coefficient bounded by a constant times $N^{-5}$, the same face bound applies to the whole sextic interaction. Its leading quadratic norm remains nonnegative, including all cross terms, so the sign mechanism survives. Establishing that suppression requires the actual beta equations and branch analysis; it is not supplied by the density-times-pillow calculation.

The formal root $54/\pi^3$ is at order-one rescaled coupling. The all-loop completeness of the beta polynomial that selects it, the role of $g_5$, boundedness of the resulting full potential, relevant-source tuning, and the actual conformal vacuum remain unresolved. Equation (6) should therefore be used as a conditional exclusion of one proposed scaling route, not as a claimed new family of admissible CFTs or a resolution of the universal proposition.
