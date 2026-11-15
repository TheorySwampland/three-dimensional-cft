# Trace residue and finite coupling matching

Status, 2026-11-15: the three finite-coupling matching terms proposed for the auxiliary spectral Hessian have an exact combined expansion,
\[
d(s)=\frac1{384\pi^2}
-\frac{2\log2+9/2}{384\pi^2}s+O(s^2).
\tag{1}
\]
Their residues cancel before either coefficient is extracted. Combining (1) with the finite-coupling wavefunction normalization reproduces the complete finite offset previously obtained by differentiating the local-\(L\) subtraction in [the continuum spectral calculation](stress-spectral-auxiliary.md). This is an algebraic evaluation of the specified matching terms. The region analysis establishing their completeness belongs to the finite-coupling matching calculation; no complete \(c_2\) follows here.

## Matching expression

Set \(Q=\mu=1\) until restoring the external scale. Use
\[
h_s=
\frac{\Gamma(\frac12+s)^2\Gamma(\frac12-2s)}
{2(4\pi)^{3/2}\Gamma(1-s)^2\Gamma(1+2s)},
\qquad a=1-4s,\qquad k_{-1}=\frac4{3\pi^2}.
\]
Let \(Z(s)=[\operatorname{Tr}(L/\mu^2)^s]''/Q^3\) be the exact scalar trace-power Hessian,
\[
Z(s)=
\frac{\Gamma(-\frac32-s)\Gamma(\frac52+s)^2}
{(4\pi)^{3/2}\Gamma(-s)\Gamma(5+2s)},
\qquad b(s)=\frac{s-2}{s}Z(s).
\tag{2}
\]
The hard self-energy coefficient, and the two soft matching moments, are
\[
\bar z(s)=
-\frac{(1-s)(1-2s)}
{6\pi a h_s}\csc\frac{2\pi s}{a},
\]
\[
m_N(s)=\frac{\Gamma(-2s/a)\Gamma(2+2s/a)}a,
\]
\[
m_T(s)=
-\frac{\pi}{a}
\frac{\Gamma(a+2+2s)}{\Gamma(a+2)}
\frac{\cos\pi s}{\cos2\pi s\,\sin(2\pi s/a)}.
\tag{3}
\]
With \(a_3,L_s,b_3\) defined in the continuum spectral note, put
\[
c_N(s)=2^{-2s}a_3(s),\qquad c_T(s)=2L_sb_3(s).
\]
The correction whose finite coefficients are needed is
\[
\boxed{
d(s)=\frac12\left[\bar z(s)b(s)+c_T(s)m_T(s)-c_N(s)m_N(s)\right].}
\tag{4}
\]
The common scale factor \(M_s^{-2s}\) must be restored in the complete finite-coupling expression. Equation (4) isolates the dimensionless coefficient used in that matching.

## Exact expansion

Remove the simple pole from each term:
\[
X_A=s\bar z\,b,\qquad
X_T=sc_Tm_T,\qquad
X_N=-sc_Nm_N.
\]
The needed Taylor data are:

| Function | \(X_i(0)\) | \((\log|X_i|)'(0)\) | \((\log|X_i|)''(0)\) |
| --- | --- | --- | --- |
| \(X_A\) | \(-5/(480\pi^2)\) | \(-5-2\log2\) | \(-4\) |
| \(X_T\) | \(1/(480\pi^2)\) | \(-5/2-2\log2\) | \(-31/4\) |
| \(X_N\) | \(4/(480\pi^2)\) | \(-5-2\log2\) | \(-4\) |

These entries follow from elementary Gamma-function derivatives. In particular,
\[
(\log h_s)'_0=0,\qquad(\log h_s)''_0=2\pi^2,
\]
\[
s\bar z(s)=-k_{-1}\left[
1-3s+\left(2-\frac{\pi^2}{3}\right)s^2+O(s^3)
\right].
\tag{5}
\]
For the scalar trace,
\[
Z(s)=-\frac{s}{256}\left[1+Bs+
\frac{B^2+2\pi^2/3+5/4}{2}s^2+O(s^3)\right],
\qquad B=-2\log2-\frac32.
\tag{6}
\]
Multiplying (5) by \(b(s)\) gives the first row.

For the other rows, use the reflection formula with \(x=2s/a\):
\[
sm_N=-\frac{1+x}{2}\frac{\pi x}{\sin\pi x},
\]
\[
sm_T=-\frac12\frac{\pi x}{\sin\pi x}
\frac{\Gamma(3-2s)}{\Gamma(3-4s)}
\frac{\cos\pi s}{\cos2\pi s}.
\tag{7}
\]
The separate logarithmic derivatives are
\[
\begin{array}{c|cc}
&(\log|\cdot|)'_0&(\log|\cdot|)''_0\\ \hline
c_N&-7-2\log2&-16-4\pi^2/3\\
sm_N&2&12+4\pi^2/3\\
c_T&2\gamma_{\rm E}-2\log2-11/2&-7\pi^2/3-91/4\\
sm_T&3-2\gamma_{\rm E}&15+7\pi^2/3 .
\end{array}
\tag{8}
\]
All Euler constants and \(\pi^2\) terms in the logarithmic second derivatives cancel as displayed in the table.

Since \(\sum_iX_i(0)=0\),
\[
d(0)=\frac12\sum_iX_i'(0),\qquad
d'(0)=\frac14\sum_iX_i''(0).
\]
Writing \(u=-5-2\log2\), the remaining sums reduce to
\[
d(0)=\frac{(u+5/2)-u}{960\pi^2}
=\frac1{384\pi^2},
\]
\[
d'(0)=\frac{(u+5/2)^2-u^2-15/4}{1920\pi^2}
=-\frac{2\log2+9/2}{384\pi^2},
\]
proving (1) without a numerical fit.

## Counterterm comparison

The finite-coupling local wavefunction normalization in the matching calculation is
\[
a(u)=k_{-1}\left[2\log\frac M\mu+\frac23\right].
\]
After the common \(M_s\)-dependent terms have canceled, the proposed physical spectral derivative differs from the meromorphic derivative by
\[
d'(0)+\frac{k_{-1}}{768}
+\frac{k_{-1}}{256}\log\frac Q\mu.
\]
Equation (1) turns this into
\[
\boxed{
\frac1{384\pi^2}
\left[2\log\frac Q{2\mu}-\frac{23}{6}\right].}
\tag{9}
\]
This is exactly the derivative of the local-\(L\) trace insertion already calculated in equation (22) of the continuum spectral note. The agreement includes the scale-independent constant, not only the logarithmic term. Conditional on the completeness of the finite-coupling matching regions, there is no additional finite derivative shift beyond that insertion.

## Pole divisor identity

The reason a separate regulator is needed can be expressed precisely. Suppose
\[
F(s,\epsilon)=\frac{r(s,\epsilon)}{s+\epsilon}+h(s,\epsilon),
\]
with analytic \(r,h\), and define the residue along the pole divisor
\[
R(s)=r(s,-s).
\]
Taylor expansion gives
\[
\boxed{
[s^1]F(s,0)
-\operatorname{FP}_{\epsilon=0}\partial_sF(0,\epsilon)
=\frac12R''(0),}
\tag{10}
\]
\[
\boxed{
\operatorname{FP}_{s=0}F(s,0)
-\operatorname{FP}_{\epsilon=0}F(0,\epsilon)
=R'(0).}
\tag{11}
\]
The first coefficient is the linear Laurent coefficient after the spectral line is taken; the second operation differentiates the family while the independent regulator is held fixed. Terms analytic in both variables cancel from the difference. Replacing \(r\) by \(r+(s+\epsilon)q\) and \(h\) by \(h-q\) leaves the result unchanged, so it depends only on the residue on the divisor.

For example, a momentum regulator on the auxiliary line,
\[
D_{s,\epsilon}(p)=
\frac{\mu^{4s+2\epsilon}}{h_s}(p^2)^{1/2-2s-\epsilon},
\]
gives the exact scalar self-energy
\[
K_{s,\epsilon}(p)=
\mu^{2s+2\epsilon}(p^2)^{1-s-\epsilon}k(s,\epsilon),
\]
\[
k(s,\epsilon)=
\frac{\Gamma(\frac12+s)\Gamma(2-2s-\epsilon)
\Gamma(s+\epsilon-1)}
{(4\pi)^{3/2}h_s\Gamma(1-s)
\Gamma(-\frac12+2s+\epsilon)\Gamma(\frac52-s-\epsilon)}.
\tag{12}
\]
Its residue on \(s+\epsilon=0\) is a local multiple of \(L\):
\[
\boxed{
R_K(s)=\frac{(1-s)(1/2-s)}{6\pi^2h_s}.}
\tag{13}
\]
Consequently,
\[
R_K'(0)=-3k_{-1},\qquad
R_K''(0)=(4-2\pi^2)k_{-1}.
\tag{14}
\]
The finite local coefficient in \(k(s,0)\) is \(-7k_{-1}/3\), whereas that in \(k(0,\epsilon)\) is \(2k_{-1}/3\); their difference is exactly \(R_K'(0)\). The corresponding first-derivative difference is the local term \(k_{-1}(2-\pi^2)L\). Thus matching the flat kernel at one point does not by itself determine the derivative prescription.

Equations (10)–(14) apply to this specified line regulator; they do not silently extend it to all metric vertices. In particular, multiplying every auxiliary propagator by a momentum power without differentiating its metric completion is not a common covariant regulator. The finite-coupling calculation avoids that ambiguity by retaining the original local completion and its source vertices. Its exact combined correction (9), rather than an isolated residue shift, is the relevant comparison for the pillow trace.
