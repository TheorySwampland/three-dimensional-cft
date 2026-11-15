# Exactly three-dimensional sextic tensor remainder

Status, 2026-11-15: this continuation identified a distinct subleading tensor branch and a noncommuting-limit obstruction. It did not establish an admissible fixed point or compute a completed new sphere/stress pair. Owner ended the batch before further calculations. The algebraic reduction below is conditional on the displayed perturbative beta functions; its remaining gaps are explicit.

## New leading graph sector

[Bardy–Krajewski–Muller–Tanasa, arXiv:2602.17422v3](https://arxiv.org/html/2602.17422v3), revised September 1, 2026, studies the optimally scaled general $O(N)^3$ sextic theory. Its dominant graph sector includes more than complete two-vertex melons. The local short-range theory therefore deserves separate examination from [the complete-melon theorem](melonic-general-valency.md).

In its equation (46), the prism and wheel beta functions at $d=3$ begin

\[
\beta_1=\frac83\pi^2g_1^3+8\pi^2g_1g_2^2+\frac43\pi g_1^2,
\qquad
\beta_2=8\pi^2g_2^3+\frac83\pi^2g_1^2g_2.
\]

Near the perturbative origin, the real fixed manifold stated immediately afterwards is

\[
(g_1,g_2,g_3,g_4,g_5,g_6,g_7,g_8)
=(0,0,g_3,g_4,0,0,g_7,g_8).
\]

Thus the remaining exactly-three-dimensional question is a lifting of a vector-like flat manifold, rather than a nonzero extensive prism/wheel conformal saddle. Algebraic roots at order-one negative prism coupling obtained by treating the cubic truncation as exact are not controlled perturbative fixed points. The nonlocal long-range fixed line is outside the target theory class.

## Noncommuting dimension and rank limits

[Harribey, arXiv:2109.08034v2](https://arxiv.org/html/2109.08034v2), Section 2.4, provides next-to-leading rank beta functions for the $U(N)^3$ complex sextic tensor model. Its five couplings are scaled as

\[
\widetilde g_1=\frac{\bar g_1}{N^3},\quad
\widetilde g_2=\frac{\bar g_2}{N^4},\quad
\widetilde g_3=\frac{\bar g_3}{N^4},\quad
\widetilde g_4=\frac{\bar g_4}{N^5},\quad
\widetilde g_5=\frac{\bar g_5}{N^6}.
\tag{1}
\]

The wheel is $\bar g_1$. The apparent nonzero order-$\epsilon^0$ limits of the other couplings on its $d=3-\epsilon$ fixed branch do not define a controlled finite-rank $d=3$ fixed point. Equations (52)–(58) exhibit corrections proportional to $1/(\epsilon N)$ and explicitly organize the expansion at $\widetilde N=\epsilon N\gg1$. Sending $\epsilon\to0$ at fixed $N$ leaves that domain.

## Direct reduction on the flat manifold

An alternative is to set $\epsilon=0$ directly in the rank expansion. On the wheel-free surface $\bar g_1=0$, equations (39)–(50) of the same source give, through the displayed quadratic/cubic coupling order,

\[
\beta_3=\frac{2\pi}{9N}(2\bar g_2^2+9\bar g_3^2)+O(N^{-2}).
\tag{2}
\]

For real bounded leading values $\bar g_{i,0}$ in a regular $1/N$ expansion, a fixed point therefore requires

\[
\bar g_{2,0}=\bar g_{3,0}=0.
\tag{3}
\]

At (3), the displayed order-$1/N$ part of $\beta_4$ vanishes, while

\[
\beta_5
=\frac{4\pi\bar g_4^2}{243N}
\left(54-\pi^3\bar g_4\right)+O(N^{-2}).
\tag{4}
\]

Hence the nonzero necessary candidate singled out by this truncation is

\[
\boxed{\bar g_{4,0}=\frac{54}{\pi^3},\qquad
\bar g_{1,0}=\bar g_{2,0}=\bar g_{3,0}=0.}
\tag{5}
\]

The density-cubed coupling $\bar g_{5,0}$ is not fixed at this order. The $\bar g_4$ invariant is the density multiplied by the color-symmetrized pillow quartic. Its canonical tensor scaling differs from the vector density-cubed interaction, so (5) is not simply the previously studied $O(N^3)$ Pisarski root.

Equation (5) is only a necessary root of the known truncated equations. The source supplies beta functions through cubic order in couplings, and $54/\pi^3$ is not a small parameter. Completeness of the leading rank coefficient to all coupling orders has not been established. Higher-rank beta functions are needed to lift $\bar g_4$ and $\bar g_5$ and to decide whether the other couplings are induced. No beta-function zero is identified here with a constructed unitary CFT.

## Sphere and stress avenue

There is a potentially useful new counting simplification for a density-pillow interaction scaled by $N^{-5}$. A tadpole-free sextic vacuum graph with $V$ such vertices has $E=3V$ propagators. Each of its three color faces contains at least two propagators, so the number of closed index faces obeys

\[
F_{\rm face}\leq\left\lfloor\frac{9V}{2}\right\rfloor,
\qquad
N^{F_{\rm face}-5V}\leq N^{-V/2}.
\tag{6}
\]

At two vertices the fully paired contractions can reach absolute order $N^{-1}$, while graphs with three or more density-pillow vertices are smaller under this counting. A density-cubed vertex carries an additional inverse power of $N$ relative to the density-pillow scaling.

This suggests that the first nonzero sphere/stress gap of a suitably closed regular branch might reduce to the already positive generic quadratic sextic coefficient, even when $\bar g_4$ itself is order one. The [counting continuation](melonic-sextic-pillow-count.md) records the status of transferring (6) to stress insertions and the renormalized functional. The proposal is not yet a controlled observable theorem: local subdivergences, tuned mass/quartic insertions, the stress source, and induced couplings must be treated in the same normalization.

In particular, (2) does not force all finite-rank corrections to be integral powers of $1/N$. Terms first appearing at order $N^{-2}$ could balance $\bar g_2^2/N$ or $\bar g_3^2/N$ with $\bar g_2,\bar g_3=O(N^{-1/2})$. Their weaker $N^{-4}$ vertex scaling can then contribute at a different observable order. Such a branch requires a fresh expansion rather than substituting the regular ansatz into (6).

## Next calculation

The decisive next step is to obtain the first nonzero beta functions on the density-pillow/density-cubed surface, including whether enhanced fractional-power $\bar g_2,\bar g_3$ corrections are generated, and determine which coupling orders are complete at the relevant rank order. Only after this closure test should one evaluate the sphere and total-stress coefficient of that branch. The primary sources do not supply this completion, a bounded fixed-point potential, or a controlled finite-rank remainder. These gaps remain open at the batch stop.
