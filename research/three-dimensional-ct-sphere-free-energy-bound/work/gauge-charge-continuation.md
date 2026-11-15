# Vectorlike gauge charge continuation

Status, 2026-11-15: three analytic extensions of the positive-measure gauge bound are established below. They enlarge the allowed charge interval, permit unequal flavor charges, and cover a portion of the finite-rank convergence strip. A separate Fourier argument extends the stress estimate to the ordinary SQCD meson-unitarity interval. These are localization statements with the full compact gauge normalization; application to an SCFT still requires its physical R symmetry and infrared interpretation. The derivation awaits independent review.

## Statement

Consider the standard compact \(U(N)_0\) integral with \(n\) vectorlike fundamental pairs, zero FI parameter, and no Chern–Simons phase. The two chirals in pair \(j\) have common charge \(s_j\). Set

\[
a_j=1-s_j,\qquad S=\sum_{j=1}^n a_j,\qquad Q_3=\sum_{j=1}^n a_j^3.
\]

Use the full Weyl measure and retain all singlet and free sectors when interpreting the result physically. The following statements hold for the gauge integral:

1. If \(1/12\leq a_j\leq1/2\) and \(S\geq N\), then

    \[
    \boxed{
    F_{\rm gauge}\geq c_{12}C_{T,\rm gauge}+\log(\pi/2),\qquad
    c_{12}=\frac{1620\pi^4\log2}{5670+\pi^2(\pi^2+1065)}
    =6.719308400079\ldots>k_s.
    }
    \]

2. If \(0<a_j\leq1/2\) and \(S\geq51N/50\), the lower charge cutoff can be removed:

    \[
    \boxed{
    F_{\rm gauge}\geq c_*C_{T,\rm gauge}+\log(\pi/2),\qquad
    c_*=
    \frac{2\pi^4\log2}{3(50/51+4\pi^2/9+4/3)}
    =6.718075301258\ldots>k_s.
    }
    \]

3. If \(1/4\leq a_j\leq1/2\), \(S\geq N-1/2\), and \(N\geq23\), then

    \[
    \boxed{
    F_{\rm gauge}-k_sC_{T,\rm gauge}
    >\frac{35317N^2-814247N+693148}{10^6}>0.
    }
    \]

Ordinary singlets with charges in \([1/2,1]\) preserve these target inequalities, by the stronger [Wess–Zumino bound](wess-zumino.md). A flip singlet with charge above one is outside that statement and must be retained explicitly. None of the three results treats an oscillatory measure or proves SCFT existence at an arbitrary trial charge.

## Unequal-charge reduction

Write

\[
V_a(x)=-\ell(a+ix)-\ell(a-ix),\qquad
t_0(a)=\tau_{RR}^{\rm chiral}(1-a,0).
\]

The normalized input is the same chiral determinant and stress response used in [the elementary insertion](n2-squashing.md), derived there from [Nishioka–Yonekura, arXiv:1303.1522](https://arxiv.org/abs/1303.1522). The partition function is

\[
Z_{\rm gauge}=\frac1{N!}\int_{\mathbb R^N}d^Nx\,
\prod_{i<k}4\sinh^2\!\bigl(\pi(x_i-x_k)\bigr)
\exp\left[-\sum_{i=1}^N\sum_{j=1}^nV_{a_j}(x_i)\right].
\]

The determinant comparison in [the preceding charge bound](vectorlike-charge-bound.md) actually holds throughout \(0<a\leq1/2\):

\[
V_a(x)\geq2a\log(2\cosh\pi x).
\]

Its proof uses only \(\tan(\pi a)\geq\pi a\), the sign of \(\cos\pi a\), and the large-mass asymptotic; it does not require \(a\geq1/4\). Multiplying the pair comparisons gives

\[
Z_{\rm gauge}\leq Z^{\rm sech}_{N,2S}.
\]

The dilation identity in [the magnetic stress estimate](partial-flip-stress-bound.md) also adds over unequal pairs. The residual estimate therefore gives

\[
\boxed{
C_{T,\rm gauge}\leq\frac3{\pi^4}
\left[N^2+\pi^2N\sum_jt_0(a_j)\right].
}
\]

The generic single-eigenvalue convergence condition is \(S>N-1\). All stated theorems stay within it, so the dilation integration by parts has vanishing boundary terms.

For \(S\geq N\), the real-exponent Selberg estimate in [the non-Abelian bound](nonabelian-localization.md) yields

\[
F_{\rm gauge}\geq2NS\log2+\log(\pi/2).
\]

The flavor charges need not be equal, and \(2S\) need not be an integer: it is an exponent in a comparison integral, not a proposed physical number of hypermultiplets.

## Charge moment estimate

The convergent one-chiral series has positive coefficients \(b_m\):

\[
t_0(a)=c_0a-\sum_{m\geq1}b_ma^{2m+1},\qquad
c_0=\frac49+\frac4{3\pi^2},\qquad
b_1=\frac89-\frac{8\pi^2}{135}>0.
\]

Consequently

\[
\sum_jt_0(a_j)\leq c_0S-b_1Q_3.
\]

Together with the sphere estimate, this gives the useful general criterion

\[
\boxed{
F_{\rm gauge}-k_sC_{T,\rm gauge}
\geq N\left[
2S\log2-\frac{3k_s}{\pi^4}
\bigl(N+\pi^2c_0S-\pi^2b_1Q_3\bigr)
\right]+\log(\pi/2).
}
\]

For \(a_j\geq1/12\), one has \(Q_3\geq S/144\), while \(N^2\leq NS\). Thus

\[
C_{T,\rm gauge}\leq\frac{3NS}{\pi^4}
\left[1+\pi^2\left(c_0-\frac{b_1}{144}\right)\right],
\qquad
c_0-\frac{b_1}{144}
=\frac{3240+\pi^2(\pi^2+1065)}{2430\pi^2}.
\]

This proves the first coefficient. For arbitrary positive \(a_j\leq1/2\), drop the negative cubic correction and use \(N^2\leq(50/51)NS\). This proves the second coefficient. The mild excess of \(S/N\) compensates for the limiting value of \(t_0(a)/a\) as \(a\to0\).

The two margins are small but analytic. The [companion rational calculation](gauge-charge-continuation.py) brackets \(\pi\) by Machin's arctangent formula, \(\log2\) by its positive \(\operatorname{artanh}(1/3)\) series, and \(\zeta(3)\) by its positive series with integral-test tails. Exact rational arithmetic gives

\[
c_{12}-k_s>0.00197091,\qquad c_*-k_s>0.00073781.
\]

These signs do not rely on rounded matrix-integral values or a scan of charges.

## Convergence-strip endpoint

For the real-exponent comparison integral, set

\[
M=2S,\qquad u=M/2-N+1>0.
\]

The compact variable \(x=e^{2\pi\sigma}/(1+e^{2\pi\sigma})\) gives the Jacobi weight \([x(1-x)]^{u-1}\). Including the Weyl normalization, Selberg's formula is

\[
Z^{\rm sech}_{N,M}
=(2\pi)^{-N}\prod_{j=0}^{N-1}
\frac{\Gamma(u+j)^2\Gamma(j+1)}{\Gamma(2u+N+j-1)}.
\]

At \(M=2N-1\), the weight is the arcsine weight. Its shifted monic Chebyshev polynomials are \(p_0=1\) and

\[
p_j(x)=2^{1-2j}T_j(2x-1),\qquad j\geq1.
\]

Their squared norms are \(h_0=\pi\), \(h_j=\pi2^{1-4j}\). The normalized Vandermonde integral is the product of these norms, so

\[
\boxed{Z^{\rm sech}_{N,2N-1}=2^{-2N(N-1)-1}.}
\]

For every real \(M\geq2N-1\), each extra power of \((2\cosh\pi\sigma)^{-1}\) is at most \(1/2\). Hence

\[
\boxed{F^{\rm sech}_{N,M}\geq(NM-N+1)\log2.}
\]

If all \(a_j\geq1/4\), monotonicity of \(t_0(a)/a\) gives

\[
\sum_jt_0(a_j)\leq\beta S,\qquad
\beta=\frac54-\frac{13}{6\pi}.
\]

Define

\[
A=\log2-\frac{3k_s\beta}{2\pi^2},\qquad
B=\frac{3k_s}{\pi^4}.
\]

The normalized sphere and stress estimates imply

\[
D_{\rm gauge}\geq ANM-BN^2-(N-1)\log2.
\]

Here \(A>0\), so its minimum over \(M\geq2N-1\) occurs at the endpoint. Exact rational bounds give

\[
A>\frac{121099}{10^6},\qquad
B<\frac{206881}{10^6},\qquad
\log2<\frac{693148}{10^6}.
\]

It follows that

\[
D_{\rm gauge}>P(N):=
\frac{35317N^2-814247N+693148}{10^6}.
\]

Now \(P(23)=4051/6250>0\), and

\[
P(N+1)-P(N)=\frac{70634N-778930}{10^6}>0
\quad(N\geq23).
\]

This proves the third result at every stated rank, with no finite-rank scan. The threshold is conservative; a failure of this lower estimate below rank 23 is not a violation of the target.

When the bare monopoles survive as chiral primaries, their standard charge is \(S-N+1\). Their unitarity condition then requires \(S\geq N-1/2\), explaining the physical relevance of the endpoint. If monopoles are lifted or flipped, that implication need not hold. Accidental symmetries must also be included in the physical R assignment. In particular, the electric monopole singlets of a partial-flip dual description cannot automatically be treated as free in this strip: the coupling to a magnetic monopole may become relevant, and the resulting singlet can have charge above one. The theorem excludes the gauge contribution under its stated hypotheses, not every such completed partial-flip theory.

## Extended Fourier positivity

There is a separate extension useful for ordinary SQCD. The Fourier representation of the residual stress insertion remains convergent for \(0<a<1\):

\[
R_a(\sigma)=\frac4{\pi^2}\int_0^\infty k_a(t)\cos(2\sigma t)\,dt,
\]

\[
k_a(t)=
\frac{\sinh(2at)(2\sinh t\cosh t-t)
-2a\cosh(2at)\sinh^2t}{\sinh^4t}.
\]

In fact,

\[
\boxed{k_a(t)\geq0\quad\text{for }0<a\leq3/4,\ t>0.}
\]

Set \(H(t)=2\coth t-t\operatorname{csch}^2t>0\). The sign condition is \(H(t)\tanh(2at)\geq2a\). Since \(\tanh(bt)/b\) decreases with \(b>0\), it suffices to prove this for \(2a=3/2\). Put \(v=\tanh(t/2)\). Elementary triple-angle algebra gives

\[
H(t)\tanh(3t/2)-\frac32
=\frac{v(3-v^2+2v^4)
-\operatorname{artanh}v\,(1-v^2)^2(3+v^2)}
{2v(1+3v^2)}.
\]

The integral bound \(\operatorname{artanh}v\leq v/(1-v^2)\) bounds the numerator from below by \(v^3+3v^5\). The last expression is therefore at least \(v^2/2>0\). This proves positivity throughout the larger interval and hence

\[
R_a(\sigma)\leq R_a(0)=2t_0(a),\qquad 0<a\leq3/4.
\]

Thus the same unequal-flavor stress estimate holds for all \(0<a_j\leq3/4\) in the convergent positive integral. For an unflipped common-charge SQCD presentation, this includes the meson-unitarity range \(s\geq1/4\).

The sphere comparison used in the preceding theorems does not extend with the same sign to \(a>1/2\). In that interval \(V_a(x)-2a\log(2\cosh\pi x)\leq0\), so extending the stress bound alone is insufficient. A physical lower comparison such as \(F_{\rm physical}\geq F_{\rm trial}(s=1/2)\), if established for the relevant SQCD branch, would be useful. A stationary F-extremum alone does not prove that global comparison. No ordinary-SQCD sphere theorem based on it is asserted here.

## Reproduction and remaining scope

Run

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/gauge-charge-continuation.py
```

The program performs the exact rational constant certificates and the rank-23 polynomial check. The determinant comparison, Chebyshev endpoint, and Fourier positivity are analytic derivations above. The universal CFT proposition remains unresolved; the new statements do not cover Chern–Simons phases, arbitrary representations, singlets outside the controlled interval, or unidentified accidental symmetry prescriptions.
