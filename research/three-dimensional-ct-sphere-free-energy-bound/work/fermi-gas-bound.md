# All-rank ADHM sphere bound

## Result

For the standard massless, zero-FI \(\mathcal N=4\) \(U(N)\) ADHM theory with one adjoint hypermultiplet and \(M\) fundamental hypermultiplets, the target holds at every positive integer rank and flavor number:

\[
\boxed{F-k_sC_T>0\qquad(N\geq1,\ M\geq1).}
\]

This is a theorem within the usual localization description of the infrared SCFT, with the full compact \(U(N)\) normalization and all free or topological factors retained. It covers the fixed-flavor, arbitrarily large-rank family outside the earlier gauge-node elimination theorem. The proof combines an analytic argument for every \(N\geq8\) with a compact one-variable interval certificate that supplies a uniform inequality at \(1\leq N\leq7\). No matrix-model integral, large-rank expansion, or nonperturbative remainder is estimated numerically. The derivation awaits independent review; no claim of literature novelty is made.

The useful general mechanism is to compare the stress insertion with the positive pair energy in a normalized classical integral. Concavity in its auxiliary interaction coupling then controls the mean pair energy by an absolute free-energy difference. This auxiliary interpolation need not be a family of physical CFTs.

The same mechanism also proves the target for arbitrary finite product-unitary gauge theories with at least one adjoint hypermultiplet at each node, provided the weights of the remaining hypermultiplets span the full Cartan space. The remaining matter may include fundamentals, bifundamentals, further adjoints, or other finite-dimensional unitary representations. In particular, one fundamental anchor suffices for a connected bifundamental quiver. The exact statement and proof are given below.

## Normalized integral and response

Set \(k(x)=(2\cosh\pi x)^{-1}\). The round integral is

\[
Z_{N,M}=\frac{2^{-N}}{N!}\int_{\mathbb R^N}
\prod_i k(x_i)^M
\prod_{i<j}\tanh^2\!\bigl(\pi(x_i-x_j)\bigr)\,d^Nx.
\tag{1}
\]

It is the standard \(N_f\) matrix model in [*3d \(\mathcal N=4\) OPE Coefficients from Fermi Gas*, arXiv:2004.13603v2, Section 4](https://arxiv.org/html/2004.13603v2#S4), after changing variables. Here the factor \(2^{-N}\) from the adjoint zero weights and the Weyl factor \(1/N!\) are both retained. The [companion analytic derivation](fermi-gas-density.md) gives the equivalent positive Fermi-kernel determinant and the exact normalization directly.

Use \(t_i=2\pi x_i\), and define

\[
V(t)=-2\log\tanh(|t|/2),\qquad
E=\sum_{i<j}V(t_i-t_j),
\]

\[
a(t)=\frac{\pi^2+t^2}{4\cosh^2(t/2)},\qquad
b(t)=\frac{t^2}{4\sinh^2(t/2)},\qquad K(t)=a(t)+b(t).
\]

The removable limits are \(a(0)=a_0=\pi^2/4\), \(b(0)=1\), and \(K(0)=1+a_0\). The dilation Ward identity gives the dimensionless stress response

\[
\boxed{
H:=\frac{\pi^4}{3}C_T
=N+Na_0+M\left\langle\sum_i a(t_i)\right\rangle
+\left\langle\sum_{i\ne j}K(t_i-t_j)\right\rangle.}
\tag{2}
\]

In particular, its pair sum is ordered, while \(E\) is an unordered sum. The derivation and decay conditions are given in [the companion note](fermi-gas-density.md#stress-insertion).

## Interaction comparison

Keep the one-body measure, \(2^{-N}\), and \(1/N!\) fixed, and replace the pair weight in (1) by \(e^{-\lambda E}\), \(0\leq\lambda\leq1\). Then

\[
F_\lambda'=\langle E\rangle_\lambda,
\qquad F_\lambda''=-\operatorname{Var}_\lambda(E)\leq0.
\]

Therefore

\[
\boxed{F\geq F_0+\langle E\rangle,\qquad
F_0\geq N(M+1)\log2+\log(N!).}
\tag{3}
\]

The second inequality follows from \(\int k(x)^Mdx\leq2^{-M}\). Both the positive pair singularity and its first two moments are integrable in this interpolation. These are auxiliary positive-integral inequalities; no RG monotonicity assumption is made.

More generally, whenever a normalized positive integral has an insertion bound \(H\leq A\langle E\rangle+B\), equation (3) yields

\[
F-\alpha H\geq F_0-\alpha B+(1-\alpha A)\langle E\rangle,
\qquad \alpha=\frac{3k_s}{\pi^4}.
\]

Thus \(\alpha A\leq1\) makes an explicit lower bound on \(F_0\) sufficient. The following two kernel estimates implement this mechanism in complementary rank ranges.

## All large ranks

The positive-Fourier comparison in [fermi-gas-density.md](fermi-gas-density.md#positive-fourier-comparison) proves

\[
H\leq\frac{45\pi^2}{92}\langle E\rangle
+N\pi^2\left(\frac M4+\frac{24}{23}\right).
\tag{4}
\]

It uses the bounded minorant

\[
4\left(e^{-|t|}+\frac1{15}e^{-3|t|}\right)\leq V(t)
\]

and the nonnegative Fourier transform of a suitable multiple of that minorant minus \(K\). The diagonal terms are retained in the configuration inequality before being subtracted, which fixes the additive term in (4).

Since \(\alpha<0.207\) and \(\pi^2<9.87\), the coefficient of \(\langle E\rangle\) in the resulting gap is positive. The complete rational comparison in the companion note gives

\[
\boxed{F-k_sC_T>0.069N\qquad(N\geq8,\ M\geq1).}
\tag{5}
\]

The same inequality holds simultaneously at every such rank and flavor number; it is not an asymptotic statement.

## Compact kernel inequality

For every real \(t\),

\[
\boxed{K(t)\leq1+\frac{48}{5}e^{-|t|}.}
\tag{6}
\]

The functions are even. For \(0\leq t\leq1\), the elementary bounds \(a\leq\pi^2/4\), \(b\leq1\), \(\pi^2<10\), and \(e<3\) give

\[
K(t)\leq1+\frac{\pi^2}{4}
<1+\frac{48}{5e}
\leq1+\frac{48}{5}e^{-t}.
\]

For \(t\geq4\), put \(y=e^{-t}\). The exact expressions are

\[
a(t)=\frac{(\pi^2+t^2)y}{(1+y)^2},\qquad
b(t)=\frac{t^2y}{(1-y)^2}.
\]

Since \(e^{-4}<1/50\) and \((1-1/50)^{-2}<25/24\),

\[
K(t)\leq e^{-t}\left(10+\frac{49}{24}t^2\right).
\]

This last expression decreases for \(t\geq4\), and its value at four is smaller than \(64/75<1\). Equation (6) follows in this range as well. The estimate \(e^{-4}<1/50\) already follows from \(e>8/3\).

For the compact remaining interval \([1,4]\), [fermi-gas-bound.py](fermi-gas-bound.py) covers it by 3000 exact rational boxes of width \(1/1000\). On every box it evaluates

\[
1+\frac{48}{5}e^{-t}
-\frac{(\pi^2+t^2)e^{-t}}{(1+e^{-t})^2}
-\frac{t^2e^{-t}}{(1-e^{-t})^2}
\]

with outward interval arithmetic and requires a strictly positive lower endpoint. The [saved certificate](fermi-gas-bound.json) has a minimum certified margin of \(0.045016153769\), on the box \([2.415,2.416]\). This is a finite covering certificate, not a sampled pointwise minimum. The analytic outer intervals and this covering prove (6) on the whole real line.

## Low-rank completion

The positive series for \(V\) gives \(V(t)\geq4e^{-|t|}\). Hence (6) implies

\[
\boxed{2K(t)\leq\frac{24}{5}V(t)+2.}
\tag{7}
\]

At a collision \(V\) diverges positively and the inequality is automatic. Applying (7) to each unordered pair in (2), and using \(a\leq a_0\), gives

\[
H\leq\frac{24}{5}\langle E\rangle
+N\left[N+(M+1)a_0\right].
\]

Since \((24/5)\alpha<0.9936<1\), equation (3) yields

\[
\boxed{
F-k_sC_T\geq\log(N!)
+N\left[(M+1)(\log2-\alpha\pi^2/4)-\alpha N\right].}
\tag{8}
\]

The flavor slope \(\log2-\alpha\pi^2/4\) is positive. Thus the lower bound is weakest at \(M=1\). The same interval certificate proves the following lower bounds, using \(\alpha<207/1000\):

| Rank \(N\) | Certified lower bound on \(F-k_sC_T\), valid for all \(M\geq1\) |
| --- | --- |
| 1 | \(0.157790305607\) |
| 2 | \(0.594727791774\) |
| 3 | \(1.023130386049\) |
| 4 | \(1.325215052776\) |
| 5 | \(1.436443270817\) |
| 6 | \(1.315993045652\) |
| 7 | \(0.935693500315\) |

All displayed values are rounded downward. Together with (5), they establish the result at every positive integer \(N,M\).

## Additional matter and coupled node

Take a nonempty finite product gauge group \(\prod_iU(N_i)\), and designate one adjoint hypermultiplet at every node. Let the other conventional \(\mathcal N=4\) hypermultiplets have total complex representation dimension \(d\). Their weights, with multiplicity, form the rows of an integer matrix \(Q\in\mathbb Z^{d\times R}\), where \(R=\sum_iN_i\) is the total Cartan rank. Require

\[
\boxed{\operatorname{rank}Q=R.}
\tag{9}
\]

This condition concerns the matter other than the designated adjoints. It permits arbitrary bifundamentals, extra adjoints, and other finite-dimensional unitary representations of the full product group. In particular, \(d\geq R\). Zero weights are retained in \(d\), although they do not help the rank condition.

The designated adjoint combines with the vector determinant to produce the pair factor in (1) at each node. Keep all other matter determinants fixed in the reference measure, and interpolate only the pair potentials:

\[
Z_\lambda=\frac{2^{-R}}{\prod_iN_i!}
\int_{\mathbb R^R}d^R\sigma\,
\prod_{w\text{ other}}k(w\cdot\sigma)
e^{-\lambda E},
\qquad E=\sum_iE_i\geq0.
\]

The full-rank condition makes \(\sum_w|w\cdot\sigma|\) a norm, so this reference measure decays exponentially in every Cartan direction. Its logarithmic pair-energy moments are finite, and the same concavity argument proves \(F\geq F_0+\langle E\rangle\).

The reference integral is precisely the positive Abelian integral already controlled by [the charge-matrix bound](abelian-localization.md#sphere-bound), with the extra fixed factors \(2^{-R}/\prod_iN_i!\). Choose \(R\) independent rows forming \(Q_B\). Bounding the other factors by \(1/2\), changing variables to \(Q_B\sigma\), and using \(\int k=1/2\) gives

\[
Z_0\leq\frac{2^{-R}}{\prod_iN_i!}
\frac{2^{-(d-R)}}{|\det Q_B|}\left(\frac12\right)^R
\leq\frac{2^{-(R+d)}}{\prod_iN_i!}.
\]

The final step uses the integer charge lattice: the nonzero minor has \(|\det Q_B|\geq1\). Consequently

\[
\boxed{F_0\geq(R+d)\log2+\sum_i\log(N_i!).}
\tag{10}
\]

All Weyl and charge-lattice factors are retained. A nonunit minor can strengthen this bound; it is never divided away as a separate topological normalization.

The global dilation Ward identity contributes one bounded insertion \(a(2\pi w\cdot\sigma)\leq a_0\) per other weight. The configuration inequalities (4) and (7), now with no separately counted fundamental term, give

\[
B_i=\begin{cases}
N_i(N_i+a_0),&1\leq N_i\leq7,\\
24\pi^2N_i/23,&N_i\geq8,
\end{cases}
\qquad
H\leq A\langle E\rangle+\sum_iB_i+da_0,
\]

where \(A=45\pi^2/92\) bounds both nodewise pair coefficients and \(\alpha A<1\). The original coupled measure is used throughout. Combining this insertion bound with (10) yields

\[
\boxed{
F-k_sC_T\geq
\sum_i\left[\log(N_i!)+2N_i\log2-\alpha(B_i+N_ia_0)\right]
+(d-R)(\log2-\alpha\pi^2/4)>0.}
\tag{11}
\]

Each node term is exactly the already-certified \(M=1\) gap bound: use the seven low-rank bounds above or (5) when \(N_i\geq8\). The remaining term is nonnegative because \(d\geq R\) and \(\log2-\alpha\pi^2/4>0\). Thus no new numerical certificate is needed. This is a statement about the coupled localization integral, not an assumption that the interacting nodes' physical observables add as if they were decoupled factors.

A connected graph of ordinary bifundamental hypermultiplets with a fundamental at one node satisfies (9). Indeed, a vector annihilated by all bifundamental weights has equal Cartan coordinates along every edge; connectivity propagates that equality throughout the graph, and the anchored fundamental weights set the common value to zero. For a graph with several connected components, one fundamental anchor per component suffices. The ranks and graph shape are arbitrary, and additional matter can only preserve the full-rank condition.

Condition (9) controls all Cartan directions collectively, so the reference may remain coupled across gauge nodes. The usual physical-R and infrared-SCFT assumptions remain in force for this enlarged class.

## Certificate and scope

The certificate uses \(\texttt{mpmath.iv}\) with 50 decimal digits. Every rational box is enclosed outward before evaluating the kernel. Every lower bound uses the lower endpoint; any nonpositive endpoint raises an exception. The bound \(\alpha<207/1000\) is itself checked by interval arithmetic using a positive 32-term partial sum as a lower bound on \(\zeta(3)\). The program also checks the positive flavor slope and every rank in the seven-element endpoint set.

From the repository root, reproduce the finite certificate with

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/fermi-gas-bound.py
```

The program was run successfully; its saved output is linked above. The full proof uses exact auxiliary-integral concavity and pointwise or positive-Fourier kernel inequalities, together with this finite interval calculation. It assumes neither a convergent Airy expansion nor a sign for omitted nonperturbative terms.

The theorem retains the standard global form, the physical \(\mathcal N=4\) R symmetry, and the conventional full localization measure. It does not divide out the adjoint trace hypermultiplet or any additional free factor. The \(N\) Cartan zero weights used in deriving (1) are determinant weights, not a claim of \(N\) independent physical tensor factors. A different global quotient, Chern–Simons/BF coupling, or nonstandard infrared interpretation requires its own analysis. The universal CFT proposition remains unresolved.
