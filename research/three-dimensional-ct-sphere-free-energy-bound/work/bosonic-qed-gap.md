# Bosonic QED and the sphere gap

Status, 2026-11-15: a recent stress calculation and the full compact-gauge sphere normalization give a matched large-flavor test for nonsupersymmetric critical scalar QED. Its gap grows as one half of the logarithm of the flavor number, but its first truncation becomes negative below approximately four flavors. This is not a counterexample: neither the conformal branch nor the omitted terms are controlled there. A boundary-coupling deduction expresses the next sphere coefficient in terms of the endpoint photon polarization; the published endpoint inputs disagree, and the same-order target gap also contains an unknown stress coefficient. The useful result is an explicit conditional coefficient and remainder criterion for this previously untreated candidate.

## Theory and full normalization

Take a compact $U(1)$ gauge field with $N$ charge-one complex scalars, zero Chern–Simons level, and the critical quartic interaction. A convenient ultraviolet action is

\[
\mathcal L=\sum_{i=1}^N|D_A\phi_i|^2
+r\sum_i|\phi_i|^2
+\frac\lambda2\left(\sum_i|\phi_i|^2\right)^2
+\frac1{4e^2}F_{\mu\nu}^2.
\]

Tune the scalar mass and pass to the critical infrared branch, when it exists. At large $N$, both the Maxwell and Hubbard–Stratonovich quadratic terms are irrelevant. This is the critical scalar-QED or $CP^{N-1}$ branch, not its tricritical counterpart. All statements below assume its physical conformal expansion with the common background-metric prescription.

The compact group and the absence of a monopole deformation are distinct choices. A theory often called noncompact scalar QED can retain a compact $U(1)$ connection and integer flux sectors while setting monopole couplings to zero, preserving its topological $U(1)$ symmetry. The sphere formulas below use that full normalization. They must not be imported unchanged into an independently normalized theory with gauge group $\mathbb R$.

On $S^3$, all smooth $U(1)$ bundles are topologically trivial, but the constant gauge transformations still matter. [Klebanov–Pufu–Sachdev–Safdi, arXiv:1112.5342v2](https://arxiv.org/html/1112.5342v2), equations (2.12)–(2.13), divides by their volume $2\pi\sqrt{\operatorname{Vol}(S^3)}$ and retains the nonconstant gauge Jacobian. Their equation (3.23) then gives

\[
\delta F_A=\frac12\log\frac{\pi N}{8}.
\tag{1}
\]

The radius-dependent pieces cancel between the transverse gauge determinant, the scalar Jacobian, and that zero-mode factor. The same normalization reproduces $F_{U(1)_k}=\tfrac12\log|k|$ in the pure Chern–Simons check. Thus the logarithm in (1) is part of the absolute full-theory sphere amplitude, not a disposable gauge artifact.

## Matched leading expansion

Write

\[
F_s=\frac{\log2}{8}-\frac{3\zeta(3)}{16\pi^2},
\qquad C_{T,s}=\frac3{32\pi^2},
\qquad F_s=k_sC_{T,s}.
\]

The critical scalar channel adds $-\zeta(3)/(8\pi^2)$ to the sphere free energy. The leading result is

\[
F_N=2NF_s+\frac12\log\frac{\pi N}{8}
-\frac{\zeta(3)}{8\pi^2}+O(N^{-1}).
\tag{2}
\]

[Guo–Li, arXiv:2606.26623v1](https://arxiv.org/html/2606.26623v1), equations (43)–(44), specifies the same critical scalar branch. Its equations (3)–(4), (58)–(59), and (64) give the Ward-normalized stress response

\[
\boxed{
C_{T,N}=2NC_{T,s}
\left[1+\frac{c_1}{N}+O(N^{-2})\right],
\qquad
c_1=\frac{2476}{45\pi^2}-4
=1.574916682187296\ldots.}
\tag{3}
\]

In the source's later notation $c_T=16\pi^2C_T$, one free real scalar has $c_T=3/2$, and $N$ free complex scalars have $c_T=3N$. The stress renormalization required by the translation Ward identity is already included in (3).

Combining the two observables cancels their entire order-$N$ scalar contribution:

\[
\boxed{
D_N:=F_N-k_sC_{T,N}
=d_0(N)+O(N^{-1}),
\qquad
d_0(N)=\frac12\log\frac{\pi N}{8}-c_0,}
\]

\[
c_0=\frac{\zeta(3)}{8\pi^2}+2F_sc_1
=0.21620581854574293\ldots .
\tag{4}
\]

Consequently this branch favors the target for sufficiently large $N$, conditional on the stated conformal asymptotic expansion. There is no explicit finite threshold without a remainder bound. The zero of the known function is

\[
N_*^{\rm trunc}=\frac8\pi e^{2c_0}
=3.9240461120535266\ldots,
\tag{5}
\]

which is a truncation crossover, not a critical flavor number.

| $N$ | Known gap $d_0(N)$ |
| --- | --- |
| $2$ | $-0.336988056181$ |
| $3$ | $-0.134255502127$ |
| $4$ | $0.009585534099$ |
| $5$ | $0.121157309756$ |
| $8$ | $0.356159124379$ |

For example, proving the target at $N=4$ from (4) alone would require a lower bound on the omitted combined contribution stronger than $-0.00958553$. The sign of a sphere-only correction does not meet this requirement.

## New sphere coefficient and unresolved stress order

The [boundary-coupling calculation](bosonic-qed-boundary-free-energy.md) combines an exact hemisphere variation formula with the large-$N$ photon-polarization line count. Using the topological-current coefficient specified by Guo–Li, it obtains the conditional expansion

\[
\boxed{
F_N=2NF_s+\frac12\log\frac{\pi N}{8}
-\frac{\zeta(3)}{8\pi^2}
+\frac{f_1}{N}+O(N^{-2}),
\qquad f_1=\frac{22}{\pi^2}-1
=1.229066040131431\ldots.}
\tag{6}
\]

This is a deduction under the specified critical boundary branch, compact-gauge cusp normalization, and common conformal subtraction. The linked note supplies its diagram counting, source conventions, and a fermionic normalization check. It is not claimed as an already published scalar-QED sphere formula or as a finite-$N$ enclosure; it awaits independent review.

There is an additional source dependency: the new topological-current result used by this deduction explicitly differs from the older Huh–Strack–Sachdev calculation in a finite diagram. The older result corresponds to $P\simeq-0.578$, while the new one gives $P\simeq5.18645$; this is not a negligible numerical difference. This note does not adjudicate it. If the endpoint proper-polarization coefficient is denoted by $P$, the interpolation gives the more general $f_1=P/4-2/(3\pi^2)$; equation (6) follows from the new source's $P=272/(3\pi^2)-4$.

The focused [gauge self-energy insertion](bosonic-qed-current-subgraph.md) independently supports the new paper's appendix value and identifies a sign typo in its displayed comparison equation. The exact shift in the normalized current coefficient is $512/(9\pi^2)$. Other current diagrams remain accepted primary-source input; the numerical sphere coefficient is still presented with that dependency rather than as a full independent current computation.

Define the still unknown stress coefficient by

\[
C_{T,N}=2NC_{T,s}
\left[1+\frac{c_1}{N}+\frac{c_2}{N^2}+O(N^{-3})\right].
\]

Then the matched next gap is

\[
\boxed{
D_N=d_0(N)+\frac{f_1-2F_sc_2}{N}+O(N^{-2}).}
\tag{7}
\]

The next term favors the target if and only if

\[
c_2<\frac{f_1}{2F_s}
=9.631114023694967\ldots .
\tag{8}
\]

No bound of this strength on $c_2$ has been obtained here. Even if (8) were proved, a specified small-$N$ sign would still require control of the remaining term in (7). With explicit bounds $c_2\leq C$ and $|R_N|\leq B/N^2$, one would have the concrete sufficient test

\[
d_0(N)+\frac{f_1-2F_sC}{N}-\frac B{N^2}\geq0.
\tag{9}
\]

The constants $B,C$ are missing physical input, not values fitted from the desired inequality.

## Two flavors and deconfined criticality

The $N=2$ truncation of (3) gives $c_T=10.72475004656\ldots$. The primary stress paper itself warns that this extrapolation is uncontrolled: at the same flavor number its truncated topological-current coefficient becomes negative. That violates current two-point positivity and is a direct internal signal that those low-order expressions cannot establish a unitary finite-$N$ datum.

The same paper quotes candidate $SO(5)$ DQCP stress values $c_T\simeq6.36$ and $6.95$. The former uses an explicitly unconfirmed interpretation of a squared OPE coefficient in the fuzzy-sphere source; the latter comes from a bootstrap extremal solution with additional spectrum assumptions. They are not certified bounds on every admissible $N=2$ scalar-QED CFT. If either estimate ultimately described the specified full theory, the target would require respectively

\[
F\gtrsim0.270541912251,
\qquad F\gtrsim0.295639353796.
\tag{10}
\]

These numbers are useful targets for a direct sphere computation, not a comparison with a known $F$. The leading sphere expression at $N=2$ is $0.119221752940\ldots$, while the new sphere correction $f_1/N$ is $0.614533020066\ldots$, larger than the leading finite gap. Neither number is a controlled estimate of the actual small-flavor sphere value.

The multicritical-versus-pseudocritical distinction also remains material. [Li–Shen, arXiv:2606.09985v1](https://arxiv.org/html/2606.09985v1) studies a candidate unitary multicritical point with a relevant $SO(5)$ singlet using bootstrap sparseness assumptions. Approximate conformal spectra on a weakly first-order trajectory are not sufficient for the full-theory admissibility contract. No claim that all proposed DQCP realizations flow to the same conformal branch is made here.

## Useful next calculation

The present source combination changes the target from an unmatched large-$N$ comparison to the explicit expansion (7). A useful next computation is the order-$N^{-2}$ relative stress correction $c_2$ in critical scalar QED, or a rigorous upper estimate sufficient for (8), in the same metric/critical-source prescription as (6). A direct controlled finite-flavor sphere value together with a stress enclosure would be even more decisive.

The sphere and gauge determinants must retain the compact-group zero mode and any actual decoupled sectors. A negative low-order extrapolation, or a formal continuation into a branch whose current norm is negative, is not a violating admissible CFT. No counterexample or universal proof has been obtained.

The [companion calculation](bosonic-qed-gap.py) reproduces the constants and truncation table. It performs no matrix integral, bootstrap certification, or remainder estimate.
