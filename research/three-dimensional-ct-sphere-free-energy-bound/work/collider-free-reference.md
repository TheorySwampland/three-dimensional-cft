# Collider-weighted free reference

Status: targeted exploration, updated 2026-11-15. The proposed stronger comparison survives the leading Gross–Neveu test. The critical scalar vector test initially required a stress three-point coefficient not located in the primary literature; the subsequent [inclusive-cut calculation](collider-vector-cut.md) evaluates that coefficient and proves a positive leading stronger gap. A newly posted primary calculation agrees with that coefficient and sharpens the Gross–Neveu result, as recorded in [the source continuation](collider-source-continuation.md). No admissible violation or universal proof is obtained. The new derivations below await independent review.

## Comparison

Normalize the parity-even stress three-point function using a real scalar and a Majorana fermion:

\[
\langle TTT\rangle_{\rm even}
=n_s\langle TTT\rangle_s+n_M\langle TTT\rangle_M,
\qquad
\frac{C_T}{C_{T,s}}=n_s+n_M.
\]

Both free fields have \(C_{T,s}=C_{T,M}=3/(32\pi^2)\). Energy-flux positivity gives \(n_s,n_M\geq0\), and

\[
t_4=4\frac{n_s-n_M}{n_s+n_M}.
\]

The corresponding free sphere constants are

\[
F_s=\frac{\log2}{8}-\frac{3\zeta(3)}{16\pi^2},
\qquad
F_M=\frac{\log2}{8}+\frac{3\zeta(3)}{16\pi^2}.
\]

Define the linear comparison functional

\[
F_{\rm ref}:=n_sF_s+n_MF_M
=\left(\frac{4\pi^2\log2}{3}-\frac{\zeta(3)}2t_4\right)C_T.
\]

The candidate inequality is

\[
\boxed{F\geq F_{\rm ref}.}
\]

It implies the target because

\[
F_{\rm ref}-k_sC_T
=\frac{\zeta(3)}2(4-t_4)C_T\geq0.
\]

It is saturated by every finite free scalar/Majorana product and reduces at \(t_4=0\) to the coefficient \(4\pi^2\log2/3=9.12145128514282\ldots\) already proved for the specified Wess–Zumino subclass. For noninteger \(n_s,n_M\), \(F_{\rm ref}\) is a linear functional of actual CFT data, not a claim that the reference itself is a full QFT. A parity-odd stress structure is permitted; it does not enter this comparison.

The conventions for this free basis are stated in [*Bootstrapping the 3d Ising Stress Tensor*, arXiv:2411.15300](https://arxiv.org/abs/2411.15300). This note makes no claim that the proposed sphere functional inequality follows from collider positivity.

## Gross–Neveu test

Let \(N\) count the free-Majorana units of the large-rank Gross–Neveu model. The standard sphere and stress expansions are

\[
F_{\rm GN}=NF_M+\frac{\zeta(3)}{8\pi^2}+O(N^{-1}),
\qquad
\frac{C_{T,\rm GN}}{C_{T,s}}
=N+\frac8{9\pi^2}+O(N^{-1}).
\]

The stress formula is [Diab–Fei–Giombi–Klebanov–Tarnopolsky, arXiv:1601.07198, equation (1.18)](https://arxiv.org/html/1601.07198); the sphere formula, including its controlled order in the formal expansion, follows from [Fraser-Taliente, arXiv:2507.16896v2, equation (37)](https://arxiv.org/html/2507.16896v2). The convention \(N=\widetilde N\operatorname{tr}\mathbb 1\) in the first source equals the number of free Majorana units in three dimensions.

Before using any next-order \(TTT\) data, subtraction gives

\[
F_{\rm GN}-F_M\frac{C_{T,\rm GN}}{C_{T,s}}
=\frac{\zeta(3)}{8\pi^2}-\frac{8F_M}{9\pi^2}+O(N^{-1})
=0.00536412463718345\ldots+O(N^{-1}).
\]

Since \(F_M>F_s\) and \(n_s\geq0\),

\[
F_{\rm GN}-F_{\rm ref}
=\left(F_{\rm GN}-F_M\frac{C_{T,\rm GN}}{C_{T,s}}\right)
+(F_M-F_s)n_s.
\]

Thus the leading nontrivial large-rank result is positive regardless of the unknown scalar share in \(TTT\). It supports the stronger comparison in this asymptotic regime. No finite-rank remainder enclosure or explicit rank threshold is claimed.

The scalar share is now available from [Guo–Li, arXiv:2611.07394v1](https://arxiv.org/abs/2611.07394v1): \(n_s=20344/(9\pi^2)-686/3+O(N^{-1})\). In the same normalization this improves the stronger gap to \(0.0219999437356792\ldots+O(N^{-1})\); the [continuation](collider-source-continuation.md) gives the substitution and a complementary-endpoint identity.

## Critical scalar test

For critical \(O(N)\), the known constant-order gap is

\[
F-k_sC_T=d_0+O(N^{-1}),
\qquad d_0=\frac{40F_s}{9\pi^2}-\frac{\zeta(3)}{8\pi^2}
=0.01350913286927396\ldots.
\]

Suppose the scalar endpoint is approached with

\[
n_M=b+O(N^{-1}),\qquad
n_s=N-\frac{40}{9\pi^2}-b+O(N^{-1}).
\]

Then the stronger gap is

\[
F-F_{\rm ref}
=d_0-\frac{3\zeta(3)}{8\pi^2}b+O(N^{-1}).
\]

Consequently its constant term is nonnegative exactly when

\[
\boxed{b\leq0.2957814434486558\ldots.}
\]

Equivalently, if \(t_4=4-a/N+O(N^{-2})\), the threshold is \(a\leq2.3662515475892466\ldots\), because \(a=8b\). A controlled calculation of this single local coefficient would therefore provide a decisive leading-order test of the stronger comparison without requiring a new sphere calculation.

No primary calculation of \(b\) was located at the original checkpoint. The leading slightly-broken higher-spin result fixes the free scalar endpoint but does not determine this subleading tensor-structure split. The 2025-updated [Henriksson data review, Section 2.5.2](https://arxiv.org/html/2201.09520) recorded that historical gap. The newer Guo–Li source, submitted 2026-11-05 and read on resumption, gives exactly the coefficient below; the earlier absence-of-literature statement is no longer current.

The subsequent fixed-order inclusive calculation gives

\[
b=\frac{20320}{9\pi^2}-\frac{686}{3}
=0.094050179144835\ldots,\qquad
a=8b=0.752401433158681\ldots .
\]

The [full derivation](collider-vector-cut.md) includes the induced source vertex, detector normalization, a convergent cut integral, and its exact angle and mass integrations. It establishes \(b<1/10\) analytically, so the stronger leading gap is

\[
d_{\rm ref}=d_0-\frac{3\zeta(3)}{8\pi^2}b
=0.0092136086077354\ldots
>\frac{89}{1728\pi^2}>0.
\]

This is a result within the standard asymptotic critical-vector expansion. It does not supply a remainder bound at a specified finite rank, and the new coefficient awaits independent review.

The published Ising values \(n_s=0.933444559\) and \(n_M=0.013094116\) give

\[
F_{\rm ref,Ising}=0.0609938885266305\ldots.
\]

This lies below the central fuzzy-sphere estimate \(0.0612(5)\), but within its quoted uncertainty. It supplies neither a certified confirmation nor a counterexample.

## Matched Rényi reformulation

Assume the spherical Rényi prescription matches the full sphere functional, as required in [the entropic note](entropic-route.md). Define

\[
F_{q,\rm ref}=n_sF_{q,s}+n_MF_{q,M},
\qquad
R_{\rm ref}(q)=\frac{F_q/F}{F_{q,\rm ref}/F_{\rm ref}}.
\]

The universal first derivative \(F'_1=-\pi^4C_T/12\), applied separately to the theory and to the reference functional, gives

\[
R_{\rm ref}(1)=1,
\qquad
R'_{\rm ref}(1)=\frac{\pi^4C_T}{12}
\left(\frac1{F_{\rm ref}}-\frac1F\right).
\]

For positive \(F\), the stronger sphere inequality is exactly the condition \(R'_{\rm ref}(1)\geq0\). A full upper comparison \(R_{\rm ref}(q)\leq1\) for \(q<1\) would imply it, but no such comparison is established. In particular, matching the separated-point \(TTT\) coefficients does not by itself justify matching second Rényi derivatives: the free-scalar modular-Hamiltonian boundary term requires its own prescription. The safe first-derivative identity already provides the desired precise reformulation.
