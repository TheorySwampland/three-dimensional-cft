# Meson flip and the F-extremum obstruction

## Result

Full meson flipping has an exact Aharony-dual description that must be used before interpreting negative localization contributions. Two consequences are concrete:

* At \(N_f=N_c\), full flips leave two free chiral multiplets. More general linear partial flips at this confining boundary remove the corresponding free meson variables; they do not furnish an independent negative-free-energy sector.
* At \(N_f=N_c+1\), a tempting large-flavor scaling produces a finite sphere functional while the electric flip charges approach two. Its only stationary point in the unitarity-compatible, convergent finite-scaling interval is a **strict minimum** of \(F\). It cannot be the superconformal R symmetry of a unitary fixed point.

The second statement is proved below by a perspective-convexity argument and requires no numerical scan. It rules out this particular scaling construction, not all finite-rank flipped SQCD theories or arbitrary partial flips. The new derivation awaits independent review.

## Sign of a flip contribution

For a chiral determinant at zero mass, write \(f(r)=-\ell(1-r)\) and \(t(r)=\tau_{RR}^{\rm chiral}(r)\). The exact oddness of \(\ell\) and the one-chiral stress formula imply

\[
f(2-r)=-f(r),\qquad t(2-r)=-t(r).
\]

Thus the guaranteed negative contributions obtained by reflecting the ordinary interval \(1/2\leq r<1\) occur for \(1<r_X\leq3/2\). The condition \(r_X>1\) alone does not imply negative \(F\): as \(r_X\to2^-\), its chiral free-energy contribution becomes positive and divergent. Moreover, individual determinants are not decoupled CFT factors.

## Full flip under Aharony duality

Start with compact \(U(N_c)_0\) SQCD with \(n=N_f\) vectorlike pairs and common trial R charge \(r\). The standard Aharony dual has gauge group \(U(n-N_c)_0\), magnetic quarks of charge \(1-r\), meson singlets \(M^i{}_j\), and two singlets \(V_\pm\) representing the electric monopoles. Its superpotential is

\[
W=M^i{}_j q_i\widetilde q^j+V_+v_-+V_-v_+,
\qquad r_V=n(1-r)-N_c+1.
\]

The duality and its sphere-functional/accidental-symmetry qualifications are reviewed in [Safdi–Klebanov–Lee, arXiv:1212.4502v3](https://arxiv.org/abs/1212.4502v3), Sections 2.3–2.4, building on [Aharony, hep-th/9703215](https://arxiv.org/abs/hep-th/9703215).

Adding electric singlets \(X^j{}_i\) with \(W_{\rm flip}=X^j{}_iQ_j\widetilde Q^i\) adds \(XM\) in the magnetic description. Integrating out the massive \((X,M)\) pairs leaves magnetic SQCD with the two monopole-flip terms. In the same localization normalization,

\[
Z_{\rm full\ flip}(N_c,n;r)
=e^{2\ell(1-r_V)}Z_{\rm SQCD}(n-N_c,n;1-r),
\]

because the meson factor \(e^{n^2\ell(1-2r)}\) cancels the flip factor \(e^{n^2\ell(2r-1)}\). Background contact phases are matched as part of the duality. No positive normalization factor or topological sector is removed.

At \(n=N_c=N\), the correct confining description instead has

\[
W=V_+V_-\det M.
\]

Full flipping adds \(XM\), and integrating out \(X,M\) leaves the two free fields \(V_\pm\). The sphere observables are consequently

\[
F=\log2,\qquad C_T=\frac3{4\pi^2},\qquad
F-k_sC_T=\frac{3\zeta(3)}{2\pi^2}>0.
\]

For \(N\geq2\), flipping \(h\) independent linear meson combinations similarly leaves \(N^2-h+2\) free chirals in the infrared: the residual determinant superpotential has degree \(N+2\geq4\), and cannot produce an interacting polynomial Wess–Zumino fixed point with all its elementary chiral fields at or above the unitarity bound. The degree-four case is marginally irrelevant in the standard confining description. The original \(X\) fields are eliminated or represented by descendants/composites; assigning them large trial charges does not add independent physical singlet primaries.

## Rank-one magnetic scaling

Now take \(N_c=n-1\), so the fully flipped theory has a rank-one magnetic description. Define

\[
r_q=1-\frac an,\qquad r_V=2-a,
\qquad r_X=2-\frac{2a}{n}.
\]

Charge conjugation fixes the topological R mixing to zero. If both monopole-flip superpotential couplings remain nonzero, the remaining trial parameter is \(a\). The exact one-dimensional integral is

\[
Z_n(a)=e^{2\ell(a-1)}I_n(a),
\qquad
I_n(a)=\int_{\mathbb R}d\sigma\,
\exp\left\{n\left[\ell\left(\frac an+i\sigma\right)
+\ell\left(\frac an-i\sigma\right)\right]\right\}.
\]

Convergence requires \(a>0\). Unitarity of the singlets \(V_\pm\) requires \(a\leq3/2\), with possible decoupling at equality. The magnetic monopoles \(v_\pm\) are removed from the chiral ring by the flip superpotential, so imposing \(a\geq1/2\) on them would be an incorrect shortcut.

Using \(\ell'(z)=-\pi z\cot(\pi z)\) and oddness,

\[
n\left[\ell\left(\frac an+i\sigma\right)
+\ell\left(\frac an-i\sigma\right)\right]
\longrightarrow-2aU(\sigma),
\qquad U(\sigma)=\pi\sigma\coth(\pi\sigma).
\]

On compact subsets of \(a>0\), the expansion has an \(O(n^{-2})\) first correction. The large-\(|\sigma|\) linear falloff supplies domination for the integral and its first two \(a\) derivatives. Thus the fixed-\(a\) limiting functional is

\[
F_\infty(a)=-2\ell(a-1)-\log I(a),\qquad
I(a)=\int_{\mathbb R}e^{-2aU(\sigma)}d\sigma.
\]

This finite result is only a trial functional. It still has to pass F maximization.

## Variance estimate from convexity

The removable value is \(U(0)=1\), and

\[
U''(\sigma)=2\pi^2\operatorname{csch}^2(\pi\sigma)
\left[\pi\sigma\coth(\pi\sigma)-1\right]>0.
\]

The continuous extension at zero is also positive. Therefore \(U\) is convex and coercive. Its perspective \(aU(t/a)\) is jointly convex for \(a>0\). Prékopa's marginal log-concavity theorem ([*On logarithmic concave measures and functions*, 1973](https://acta.bibl.u-szeged.hu/14411/1/math_034_335-343.pdf), Theorem 6) applied to

\[
aI(a)=\int_{\mathbb R}\exp[-2aU(t/a)]dt
\]

implies \((\log[aI(a)])''\leq0\). Equivalently, for the positive probability density proportional to \(e^{-2aU}\),

\[
4\operatorname{Var}_a(U)=(\log I)''\leq\frac1{a^2}.
\]

This provides the needed sharp one-dimensional variance estimate directly; no assumption about a large-flavor saddle is used in deriving it.

## The stationary point is a minimum

Differentiation gives

\[
F_\infty'(a)=2\langle U\rangle_a
+2\pi(a-1)\cot(\pi a).
\]

For \(1/2\leq a\leq3/2\), the second term is nonnegative, with its removable value understood at \(a=1\). Since \(U\geq1\), the derivative is strictly positive throughout this interval.

For \(0<a<1/2\),

\[
F_\infty''(a)
=-4\operatorname{Var}_a(U)
+2\pi\cot(\pi a)
+2\pi^2(1-a)\operatorname{csc}^2(\pi a).
\]

Using the variance estimate and \(\sin(\pi a)\leq\pi a\),

\[
F_\infty''(a)
\geq\frac{1-2a}{a^2}+2\pi\cot(\pi a)>0.
\]

Finally, \(I(a)\sim1/(\pi a)\) as \(a\to0^+\), so \(F_\infty'(a)\sim-1/a\). The derivative consequently crosses zero exactly once before \(a=1/2\), and that point is a strict minimum. There is no local maximum anywhere in \(0<a\leq3/2\).

The allowed variation of \(a\) is a genuine axial flavor mixing, not a gauge redundancy. A unitary superconformal point requires a negative trial-R Hessian in this direction, proportional to minus a positive flavor-current two-point coefficient. The minimum therefore rules out the proposed fixed-\(a\), finite-free-energy branch as a unitary conformal saddle.

## Remaining scope

This argument does not determine the full infrared endpoint of every finite \(n\) electric theory. If a monopole-flip coupling becomes irrelevant, \(V_\pm\) can become free and the constraint \(r_V=2-a\) must be released; that is a distinct extremization problem, with the free determinants retained. At ordinary large-flavor magnetic SQED, the monopole dimension grows with \(n\), making SQED plus free \(V_\pm\) a consistent candidate endpoint, but selecting that endpoint for a particular electric flow requires its own decoupling conditions.

Partial flips away from the confining boundary are not excluded by this note. A useful remaining candidate must retain a physical local F maximum, track every accidental symmetry, and place any allegedly negative singlet contribution in its actual physical charge range. The sign of a trial determinant by itself is insufficient.
