# Shared logarithm checkpoint for the tetrahedron

Status, 2026-11-15: stopped at Owner's batch computation cutoff. The shared \(H\log p\) matching and common finite offset remain unresolved. This continuation fixes the explicit scale polynomial of the outer-\(D_u/G\) scalar-trace reference and records why it cannot be combined with the outer-opposite reference as a completed tetrahedron. No new numerical calculation was run.

## Fixed outer scalar reference

Let \(L=\log(M/\mu)\), \(Q=\mu\), and retain the actual outer kernel \(S_{D,u}=D_u/(\alpha G)\) while holding the two critical \(S'\) vertices fixed. This is the outer-line reference, not the full adjacent graph with its inner \(W_uB\) factor.

Use the symmetric outer Mellin convention of [the scalar trace](stress-tetrahedron-scalar-trace.md):
\[
\frac{\mathcal N_S(\epsilon)}{Q^3}
=\frac{c_S}{2\epsilon}+n_0+n_1\epsilon+O(\epsilon^2),
\qquad c_S=\frac3{327680\pi^4},
\]
\[
P_{\rm pure}/Q^3=\frac{n_1}{32\pi^2}.
\tag{1}
\]
The previously evaluated coefficient is \(n_0\simeq1.13568676\times10^{-7}\); this continuation does not refine it.

The finite-coupling outer kernel has the \(-1\) contact,
\[
S_{D,u}(p)
=\frac{2L-1-\log(p^2/\mu^2)}{32\pi^2}+o(1).
\]
Therefore its critical low-momentum reference is
\[
\frac{P_{{\rm IR},\epsilon}}{Q^3}
=\frac{\partial_\epsilon(\mathcal N_S/Q^3)
+(2L-1)\mathcal N_S/Q^3}{32\pi^2}.
\tag{2}
\]
The exact outer Mellin moment from [the common subtraction](stress-tetrahedron-common-subtraction.md) supplies
\[
\frac{\Delta P_{{\rm out},\epsilon}}{Q^3}
=c_Se^{-2\epsilon L}
\frac{1+\epsilon}{64\sin^2(\pi\epsilon)}.
\tag{3}
\]
Its double and simple poles cancel those of (2). The resulting finite outer reference is
\[
\boxed{
\frac{\mathcal P_{\rm out}(L)}{Q^3}
=\frac{P_{\rm pure}}{Q^3}
+\frac{(2L-1)n_0}{32\pi^2}
+\frac{c_S(L^2-L)}{32\pi^2}
+\frac{c_S}{192}.}
\tag{4}
\]
Equation (4) retains the \(-1\) outer contact. Replacing it by the \(+2\) endpoint contact without its inner-star matching changes the graph.

## Partial logarithmic ledger

In the pure-log strict \(B_0+C_0\) basis, the multiplier of \(P_S/Q^3\) in \(c_2\) is
\[
K_P=-\frac{2^{27}\pi^2}{3}.
\]
Thus (4) contributes
\[
K_P\,\mathcal P_{\rm out}(L)/Q^3
\supset
-\frac{64}{5\pi^4}L^2
-\frac{2^{22}}3(2n_0-c_S)L.
\tag{5}
\]

For comparison, the already matched simple-trace references give
\[
\frac{64}{\pi^2}
[48A+128T-64N+40T_d+16M]
\supset
-\frac{64}{5\pi^4}L^2+\frac{64}{3\pi^4}L.
\tag{6}
\]
The actual outer-opposite first-pair sector separately contains
\[
\frac{256}{15\pi^4}L;
\tag{7}
\]
see [the outer-opposite matching](stress-opposite-matching.md).

Equations (5)–(7) are a ledger of reference pieces, not the logarithms of a completed graph. Their quadratic logarithms do not cancel. This explicitly demonstrates that the outer scalar trace cannot stand in for the full adjacent sector.

Changing to the endpoint-\(+2\) basis also changes the trace coefficients through the contact in \(F=(S*S)/G\). The parent calculation records the corresponding \(T,N\) change. Mixing the \(+2\) scalar trace with the pure-log coefficients in (6) is not a valid subtraction.

## Missing marked contribution

The actual adjacent graph is
\[
I_{{\rm adj},u}
=\int_{123}D_{u,13}G'_{12}G'_{23}[W_uB_{13}](2).
\]
The unmarked inner \(W_u\) is absent from (4). When one instead differentiates a star-reduced functional, its \(W_u'\) and \(W_u''\) terms belong to the auxiliary-marked graph sectors and must be counted only once.

The local scalar-wavefunction and constant auxiliary-normalization cographs have already been closed by the finite-coupling metric ledger. They must not be introduced again to repair (5)–(7). The remaining sector is the momentum-dependent logarithmic soft kernel and its marked star completion.

The common operator Mellin representation retains two independent auxiliary-line parameters and Fréchet metric derivatives of \(D_0^{1-\epsilon_i}\). Its triangle pole gives a fixed-\(u\) theta counterterm, not an integrated theta lift. This fixes the allowed continuation but has not yet been applied through the complete adjacent pole period. The finite conversion of that period, together with the inner-opposite contribution, is what is still needed to cancel (7) and determine the shared finite offset.

No cancellation coefficient is inferred merely by demanding a finite final answer. No complete tetrahedron coefficient, upper bound on \(c_2\), or new numerical result follows from this checkpoint.
