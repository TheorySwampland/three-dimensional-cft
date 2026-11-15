# Vectorlike quiver bound by weighted gauge integration

## Result

The weighted version of the [successive gauge-integration argument](quiver-finite-bound.md) extends the [unequal-charge SQCD bound](gauge-charge-continuation.md) to positive \(\mathcal N=2\) quiver integrals. The full product gauge group is \(\prod_{i=1}^{L}U(N_i)_0\), with standard Weyl and charge-lattice normalization, zero FI parameter, and no Chern–Simons or BF phase. Each matter pair consists of conjugate fundamental or bifundamental representations, and its two chirals have the same R charge \(s_A\). Write

\[
a_A=1-s_A,\qquad 0<a_A\leq\frac12.
\]

Different pairs may have different charges. A bifundamental pair between nodes \(i,j\) has complex representation dimension \(d_A=N_iN_j\); a fundamental pair at node \(i\) has \(d_A=N_i\). Introduce the weighted totals

\[
W=\sum_A d_Aa_A,\qquad
W_3=\sum_A d_Aa_A^3,\qquad
G=\sum_iN_i^2.
\]

For a chosen node ordering, define the remaining weighted flavor count

\[
S_i=\sum_{A\text{ fundamental at }i}a_A
+\sum_{j>i}N_j\sum_{A\text{ joining }i,j}a_A.
\tag{1}
\]

Each bifundamental pair is counted at its earlier endpoint only, so

\[
\sum_iN_iS_i=W.
\tag{2}
\]

Two uniform results follow.

* If every pair has \(1/12\leq a_A\leq1/2\) and an ordering satisfies \(S_i\geq N_i\) at every step, then

    \[
    \boxed{F_{\rm gauge}\geq c_{12}C_{T,\rm gauge}
    +L\log\frac\pi2,
    \qquad
    c_{12}=\frac{1620\pi^4\log2}
    {5670+\pi^2(\pi^2+1065)}
    =6.719308400079\ldots>k_s.}
    \tag{3}
    \]

* If every pair has \(0<a_A\leq1/2\) and an ordering satisfies \(S_i\geq51N_i/50\) at every step, then

    \[
    \boxed{F_{\rm gauge}\geq c_*C_{T,\rm gauge}
    +L\log\frac\pi2,
    \qquad
    c_*=\frac{2\pi^4\log2}
    {3(50/51+4\pi^2/9+4/3)}
    =6.718075301258\ldots>k_s.}
    \tag{4}
    \]

There is also a convergence-strip extension: if \(a_A\in[1/4,1/2]\), every \(N_i\geq23\), and an ordering satisfies \(S_i\geq N_i-1/2\), then the target follows from a sum of explicit positive rank polynomials, as derived below.

Here \(C_{T,\rm gauge}\) denotes the fixed-charge squashing response of the gauge integral. It equals the corresponding contribution to physical \(C_T\) only when the supplied charges and localization formula describe the physical superconformal R symmetry. Equations (3)–(4) do not construct an SCFT at arbitrary trial charges. Ordinary gauge-singlet chirals with charges in \([1/2,1]\) preserve these inequalities after their sphere and stress contributions are added. The derivation awaits independent review.

## Weighted conditional inequality

For one vectorlike pair define

\[
f_a(x)=\exp[\ell(a+ix)+\ell(a-ix)],
\qquad k(x)=\frac1{2\cosh\pi x}.
\]

The [determinant comparison](vectorlike-charge-bound.md#determinant-comparison), valid throughout \(0<a\leq1/2\), is

\[
0<f_a(x)\leq k(x)^{2a}.
\tag{5}
\]

Hold all other gauge variables fixed while integrating a rank-\(N\) node. Its pair masses are real numbers \(\mu_\alpha\), with a positive exponent \(\beta_\alpha=2a_\alpha\) for each flavor. Neighboring eigenvalues are included separately, so a pair joining a rank-\(N_j\) node supplies \(N_j\) such masses. Let

\[
B=\sum_\alpha\beta_\alpha=2S,
\qquad
K_\mu(\sigma)=\prod_{b=1}^{N}k(\sigma_b-\mu).
\]

After (5), the conditional sphere integral is at most

\[
\int d\nu_N(\sigma)\prod_\alpha
K_{\mu_\alpha}(\sigma)^{\beta_\alpha},
\]

where \(d\nu_N\) is the positive translation-invariant hyperbolic Vandermonde measure including \(1/N!\). Weighted Hölder with exponents \(B/\beta_\alpha\) gives

\[
\begin{aligned}
\int d\nu_N\prod_\alpha K_{\mu_\alpha}^{\beta_\alpha}
&\leq\prod_\alpha
\left[\int d\nu_N K_{\mu_\alpha}^{B}\right]^{\beta_\alpha/B}\\
&=Z^{\rm sech}_{N,B}(0).
\end{aligned}
\tag{6}
\]

The last equality shifts all rank-\(N\) eigenvalues by the same mass. It requires no equality among the charges and holds for real \(B\). The conditional integrals converge whenever \(B>2N-2\). In the stated theorems, \(B\geq2N\).

The real-exponent Selberg/Wallis bound is

\[
Z^{\rm sech}_{N,B}(0)\leq\frac2\pi\,2^{-NB}
\qquad(B\geq2N).
\tag{7}
\]

It uses the standard compact gauge normalization. The real exponent \(B\) is only a comparison parameter, not a proposed physical number of flavors.

## Sphere product and convergence

The original positive quiver integral contains one factor \(f_{a_A}(w\cdot\sigma)\) per weight of each vectorlike pair. Apply (6) to its first node. The bound is independent of all remaining eigenvalues, so remove that node and its incident pairs and continue. Tonelli's theorem and (7) give

\[
\boxed{
Z_{\rm gauge}\leq\prod_{i=1}^{L}Z^{\rm sech}_{N_i,2S_i}(0)
\leq\left(\frac2\pi\right)^L2^{-2W}.}
\tag{8}
\]

Thus both ordering hypotheses imply

\[
\boxed{F_{\rm gauge}\geq2W\log2+L\log\frac\pi2.}
\tag{9}
\]

The product is finite, which also proves absolute convergence. Each connected component has a fundamental anchor: its last integrated node has \(S_i\) supplied entirely by fundamentals. Therefore the construction does not retain a free overall gauge \(U(1)\).

For the dilation identity below, one may decrease every determinant exponent by a common factor \(1-\epsilon\), with \(\epsilon>0\) small enough that \((1-\epsilon)S_i>N_i-1\) at every step. Equations (5)–(6) still prove convergence. Since \(-\log f_a(x)=2\pi a|x|+o(|x|)\), the original measure has an exponential moment of the weighted absolute pair arguments. The fundamental anchors and bifundamental connections make these arguments control all Coulomb directions. Hence the global dilation has no boundary term.

## Stress estimate

Let \(t_0(a)=\tau_{RR}^{\rm chiral}(1-a,0)\). For each pair, the [positive Fourier residual](partial-flip-stress-bound.md) decomposes its insertion into a dilation term plus \(R_a(x)\), with

\[
R_a(x)\leq R_a(0)=2t_0(a)
\qquad(0<a\leq1/2).
\]

Every fundamental or bifundamental argument \(x=w\cdot\sigma\) is homogeneous under simultaneous dilation of all Cartan variables. The dilation terms therefore cancel the linear root insertion exactly as in SQCD. If \(R=\sum_iN_i\), the full identity is

\[
\tau_{RR}^{\rm gauge}
=\frac{2R}{\pi^2}
+\frac4{\pi^2}\left\langle\sum_{i}\sum_{b<c}u_{ibc}^2\operatorname{csch}^2u_{ibc}\right\rangle
+\left\langle\sum_A\sum_{w\in A}R_{a_A}(w\cdot\sigma)\right\rangle,
\]

where \(u_{ibc}=\pi(\sigma_b^{(i)}-\sigma_c^{(i)})\). Using \(u^2\operatorname{csch}^2u\leq1\) and \(C_T=3\tau_{RR}/(2\pi^2)\) gives

\[
\boxed{C_{T,\rm gauge}\leq\frac3{\pi^4}
\left[G+\pi^2\sum_A d_At_0(a_A)\right].}
\tag{10}
\]

The expectation is taken in the original quiver measure. No differentiation of the upper bound (8) or squashing-dependent reoptimization of the R charges is used.

The [charge-moment estimate](gauge-charge-continuation.md#charge-moment-estimate) supplies

\[
t_0(a)\leq c_0a-b_1a^3,
\qquad
c_0=\frac49+\frac4{3\pi^2},
\qquad
b_1=\frac89-\frac{8\pi^2}{135}>0.
\]

Consequently

\[
\boxed{C_{T,\rm gauge}\leq\frac3{\pi^4}
\left[G+\pi^2c_0W-\pi^2b_1W_3\right].}
\tag{11}
\]

Together with (9), this yields a more flexible sufficient condition than either fixed interval:

\[
\boxed{
F_{\rm gauge}-k_sC_{T,\rm gauge}
\geq2W\log2
-\frac{3k_s}{\pi^4}\left[G+\pi^2c_0W-\pi^2b_1W_3\right]
+L\log\frac\pi2.}
\tag{12}
\]

## Uniform coefficient

For (3), multiply \(S_i\geq N_i\) by \(N_i\) and sum to get \(G\leq W\). The pairwise lower cutoff gives \(W_3\geq W/144\). Therefore

\[
C_{T,\rm gauge}\leq\frac{3W}{\pi^4}
\left[1+\pi^2\left(c_0-\frac{b_1}{144}\right)\right].
\]

Combining with (9) gives exactly \(c_{12}\) in (3). For (4), the stronger ordering condition gives \(G\leq50W/51\); dropping the negative cubic term in (11) yields \(c_*\).

The margins over \(k_s\) are the same constants already certified by [exact rational series arithmetic](gauge-charge-continuation.py):

\[
c_{12}-k_s>0.00197091,
\qquad c_*-k_s>0.00073781.
\]

No new numerical constant check is needed for this extension. The quiver step changes only the weighted rank counting and the conditional Hölder inequality.

## Convergence strip

Suppose instead that every pair has \(1/4\leq a_A\leq1/2\) and an ordering satisfies \(S_i\geq N_i-1/2\). The [Chebyshev endpoint bound](gauge-charge-continuation.md#convergence-strip-endpoint) is

\[
Z^{\rm sech}_{N,B}(0)\leq2^{-(NB-N+1)}
\qquad(B\geq2N-1).
\]

The same weighted Hölder product therefore proves

\[
F_{\rm gauge}\geq(2W-R+L)\log2,
\qquad R=\sum_iN_i.
\tag{13}
\]

The strict convergence margin is retained, since \(2S_i\geq2N_i-1>2N_i-2\). The stress estimate also remains valid. In this charge interval, use

\[
\sum_A d_At_0(a_A)\leq\beta W,
\qquad \beta=\frac54-\frac{13}{6\pi}.
\]

Set \(A=\log2-3k_s\beta/(2\pi^2)>0\) and \(B=3k_s/\pi^4\). Then

\[
F_{\rm gauge}-k_sC_{T,\rm gauge}
\geq2AW-BG-(R-L)\log2.
\]

Equation (2) and the weakened ordering give \(W\geq G-R/2\). Hence

\[
F_{\rm gauge}-k_sC_{T,\rm gauge}
\geq\sum_{i=1}^{L}
\left[A(2N_i^2-N_i)-BN_i^2-(N_i-1)\log2\right].
\]

The same rational enclosures as in the SQCD strip theorem imply

\[
\boxed{
F_{\rm gauge}-k_sC_{T,\rm gauge}
>\sum_{i=1}^{L}P(N_i),
\qquad
P(N)=\frac{35317N^2-814247N+693148}{10^6}.}
\tag{14}
\]

The established certificate has \(P(23)>0\) and \(P(N+1)>P(N)\) for \(N\geq23\), so every quiver meeting these conditions with all \(N_i\geq23\) obeys the target. More generally, a positive sum of these polynomials suffices even when some ranks are smaller. This is a sufficient integral condition; no claim is made that monopole unitarity automatically enforces the ordering for a general quiver.

## Order and example

The ordering condition is decidable by the same monotone construction as for the \(\mathcal N=4\) theorem. Start with no chosen node; add a node when its fundamental weight plus its edges to already chosen nodes meets the chosen threshold: \(N_i\), \(51N_i/50\), or \(N_i-1/2\) for the strip result. Additions only help the remaining nodes. Completion gives the desired integration order in reverse; a stalled construction means that the specified condition fails for every order.

A rooted tree can satisfy (3) if its root's fundamental weight is at least its rank and each other node obeys

\[
\sum_{A\text{ fundamental at }i}a_A
+N_{\operatorname{parent}(i)}
\sum_{A\text{ joining }i,\operatorname{parent}(i)}a_A
\geq N_i.
\]

All charges must still belong to the stated interval. For example, at the level of the localization inequality, a common-rank-\(N\) tree with all pairs assigned \(a=1/4\), \(4N\) fundamental pairs at the root, \(3N\) at every other node, and one bifundamental pair per tree edge obeys \(S_i=N_i\). This is an illustration of the weighted condition, not a claim that this trial assignment is the physical extremum of that quiver. Cycles and multiple pairs between two nodes are equally allowed by (1).

## Physical scope

Applying (3) or (4) to an admissible CFT requires an actual local unitary fixed point, the physical superconformal R assignment, and the standard localization formula with its full global normalization. A superpotential may constrain the charges, and accidental symmetries or decoupled operators may change them. Stationarity of a trial free energy does not supply these facts. The equal charge within each conjugate pair is required for the positive determinant used here; an R assignment with different conjugate charges is outside this argument. A topological-R mixing prescription that changes the zero-FI integral must also be treated separately.

Gauge-singlet chirals with physical charges in \([1/2,1]\) contribute additively to the localization free energy and its fixed-charge response, even when their superpotential fixes charges of the gauge sector. Their stronger [Wess–Zumino inequality](wess-zumino.md) preserves (3)–(4). Singlets above charge one, subtraction prescriptions for accidental operators, and all free or topological factors must be included explicitly rather than discarded.

The theorem does not alter gauge global form, divide out a diagonal \(U(1)\), or remove a topological sector. It does not cover a nonzero Chern–Simons/BF phase, chiral matter without positive conjugate pairing, or quivers whose weighted ordering fails. These analytic extensions exclude the stated quiver class as a counterexample source; they do not settle the universal proposition.
