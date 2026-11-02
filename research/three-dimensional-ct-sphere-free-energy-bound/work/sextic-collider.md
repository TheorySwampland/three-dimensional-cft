# Sextic scalar collider bound

Status, 2026-11-01: an analytic bound on the first nonzero fermion structure in the sextic scalar stress three-point function. The six-particle cut is convergent and obeys

\[
\boxed{
0\leq n_M={\cal R}_6\,\operatorname{tr}\gamma_\phi,
\qquad
{\cal R}_6\leq\frac{92}{105}+\frac{24\sqrt2}{35}
<\frac{40}{21},
}
\]

at quadratic order in a symmetric sextic coupling tensor. This is sufficient to prove a positive leading correction to the stronger comparison \(F\geq n_sF_s+n_MF_M\), in the conformal perturbative sense specified below. A separate large-rank index count transfers the result to the leading Pisarski-branch coefficient under the existing conformal-branch assumptions. The derivation awaits independent review. No finite-\(N\) existence theorem, remainder bound, or claim of literature novelty is made.

## Cut and normalization

Take one real scalar with \(V=\lambda\phi^6/6!\), a source \(T_{xy}\) at \(q=(Q,0,0)\), and an energy detector along \(x\). Its leading six-scalar source amplitude is

\[
{\cal A}_6=2\lambda\sum_{i=1}^{6}
\frac{p_{ix}p_{iy}}{(q-p_i)^2}.
\]

The interaction has no off-diagonal first metric variation. The source improvement vanishes because \(q_xq_y=0\); the detector improvement is a retarded-time total derivative. Critical mass and quartic tuning removes lower-multiplicity tadpoles. The two-particle virtual channel remains zero at the selected detector angle.

The phase-space factors, fixed-order detector prescription, and general flavor tensor are derived in [sextic-collider-normalization.md](sextic-collider-normalization.md). Set \(Q=1\), fix the detected momentum to \(p_1=(e,e,0)\), and write

\[
d_i=1-2E_i,\qquad
v_i=\frac{p_{ix}p_{iy}}{d_i},\qquad
S=\sum_{i=2}^{6}v_i.
\]

Then

\[
{\cal R}_6
=393216\pi^3
\int_0^{1/2}e\,de
\int d\Phi_5(q-p_1)\,S^2,
\]

or, using \(\Phi_5(q-p_1)=(1-2e)/(1536\pi^3)\),

\[
{\cal R}_6
=256\int_0^{1/2}e(1-2e)\,de\,
\langle S^2\rangle_5.
\]

For a single scalar,
\(\gamma_\phi=\lambda^2/(368640\pi^4)\).
For a completely symmetric real tensor \(\lambda_{a_1\ldots a_6}\), the same tensor factors out of every source attachment, so \(\lambda^2\) is replaced by \(\|\lambda\|^2\). The equation of motion gives
\(\operatorname{tr}\gamma_\phi=\|\lambda\|^2/(368640\pi^4)\).
Thus the same dimensionless \({\cal R}_6\) applies to every such sextic tensor.

Permutation symmetry among the five undetected scalars gives

\[
{\cal R}_6=5D+20C,
\]

where \(D\) is the contribution from one \(v_i^2\), and \(C\) is that from one ordered distinct pair \(v_iv_j\), with the common prefactor above included. No independence of final-state momenta is assumed.

## Exact diagonal term

Choose \(p_2=(x,x\cos\theta,x\sin\theta)\), with \(0<x<1/2\). The other four scalars have invariant mass squared

\[
s=1-2e-2x+2ex(1-\cos\theta).
\]

Their integrated phase volume is \(\Phi_4(s)=\sqrt s/(128\pi^2)\). Since the measure of \(p_2\) is \(dx\,d\theta/(8\pi^2)\),

\[
D=\frac{384}{\pi}
\int e\,de\,dx\,d\theta\,
\Theta(s)\sqrt s\,
\frac{x^4\cos^2\theta\sin^2\theta}{(1-2x)^2}.
\]

For fixed \(x,\theta\), put
\(A=1-2x\), \(B=2(1-x+x\cos\theta)\).
The allowed detected energy is \(0<e<A/B\leq1/2\), and

\[
\int_0^{A/B}e\sqrt{A-Be}\,de
=\frac{4A^{5/2}}{15B^2}.
\]

Consequently

\[
D=\frac{128}{5\pi}
\int_0^{1/2}dx\int_0^{2\pi}d\theta\,
\frac{x^4\sqrt{1-2x}\cos^2\theta\sin^2\theta}
{(1-x+x\cos\theta)^2}.
\]

Put \(r=\sqrt{1-2x}\). The elementary angular average is

\[
\left\langle
\frac{x^4\cos^2\theta\sin^2\theta}
{(1-x+x\cos\theta)^2}
\right\rangle_\theta
=\frac{(1-r)^4(r^2-r+1)}{8r}.
\]

It follows by polynomial division in \(\cos\theta\) and the two averages
\(\langle(a+b\cos\theta)^{-1}\rangle=(a^2-b^2)^{-1/2}\) and
\(\langle(a+b\cos\theta)^{-2}\rangle=a(a^2-b^2)^{-3/2}\),
with \(a=(1+r^2)/2\), \(b=(1-r^2)/2\).
The final beta integral gives

\[
\boxed{
D=\frac{32}{5}\int_0^1
r(1-r)^4(r^2-r+1)\,dr
=\frac{92}{525}.
}
\]

The naive Cauchy bound \({\cal R}_6\leq25D\) is too weak for the stronger sphere comparison. The interference bound below uses the angular structure that this shortcut discards.

## Interference reduction

Let two undetected particles have energies \(x,y\in(0,1/2)\) and relative angle \(\delta\). Define

\[
A=1-x-y,\qquad
s=A^2-x^2-y^2-2xy\cos\delta,\qquad
Z=(1-2x)(1-2y).
\]

Only \(s\geq0\) contributes. The three unobserved scalars have constant integrated phase volume \(\Phi_3=1/(16\pi)\). Before integrating the detected energy, let \(L=q-p_2-p_3\). Its maximum is

\[
e_{\max}=\frac{L^2}{2(L^0-L^x)},\qquad
\int_0^{e_{\max}}e\,de
=\frac{(L^2)^2}{8(L^0-L^x)^2}.
\]

The remaining common azimuth of \(p_2,p_3\) can also be integrated exactly. Put \(r=\sqrt s\), \(\ell^2=A^2-s\), and

\[
B=(x^4+y^4)\cos2\delta
+4xy(x^2+y^2)\cos\delta+6x^2y^2.
\]

The result is the three-dimensional integral

\[
\boxed{\begin{aligned}
C=\frac{12}{\pi}\int_0^{1/2}dx\int_0^{1/2}dy
\int_0^{2\pi}d\delta\,
\Theta(s)\frac{r\,x^2y^2}{Z}
\left[
A\cos2\delta
-\frac{(A+4r)B}{(A+r)^4}
\right].
\end{aligned}}
\]

For clarity, if the two momentum angles relative to their sum are \(\theta_2,\theta_3\), then

\[
B=\ell^4\cos[2(\theta_2+\theta_3)].
\]

The azimuthal integration uses the zeroth and fourth harmonics of
\((A+\ell\cos\alpha)^{-2}\):

\[
\int_0^{2\pi}
\frac{\cos(n\alpha)\,d\alpha}{(A+\ell\cos\alpha)^2}
=\frac{2\pi}{r^3}
\left(-\frac{\ell}{A+r}\right)^n(A+nr),
\qquad n=0,4.
\]

These identities account for the full interference, including either sign; no positivity of the individual cross term is assumed.

## Rigorous interference bound

Since \(|B|\leq\ell^4=(A-r)^2(A+r)^2\),

\[
\left|\frac{(A+4r)B}{(A+r)^4}\right|
\leq(A+4r)\frac{(A-r)^2}{(A+r)^2}
\leq A.
\]

The last inequality follows by putting \(u=r/A\in[0,1]\):
\((1+4u)(1-u)^2\leq(1+u)^2\).
The absolute value of the full square bracket is therefore at most \(2A\).

The remaining angular square root has a useful uniform estimate. Because

\[
s=Z-4xy\cos^2(\delta/2)
\]

and \(\sqrt{(1-u)_+}\leq(1+u/2)^{-1}\) for all \(u\geq0\),

\[
\int_0^{2\pi}\Theta(s)\sqrt s\,d\delta
\leq\frac{2\pi Z}{\sqrt{Z+2xy}}.
\]

Combining the two estimates gives

\[
\begin{aligned}
|C|
&\leq48\int_0^{1/2}dx\int_0^{1/2}dy\,
\frac{(1-x-y)x^2y^2}{\sqrt{Z+2xy}}\\
&\leq\frac{48}{\sqrt2}
\int_0^{1/2}dx\int_0^{1/2}dy\,
(1-x-y)x^{3/2}y^{3/2}\\
&=\boxed{\frac{6\sqrt2}{175}}.
\end{aligned}
\]

The last double integral is \(1/700\). The estimates hold through \(Z\to0\) by their integrable limiting expressions; dividing by \(Z\) in the interior has not introduced an endpoint omission.

Therefore

\[
0\leq{\cal R}_6=5D+20C
\leq\frac{92}{105}+\frac{24\sqrt2}{35}
<\frac{40}{21},
\]

where the final inequality uses \(\sqrt2<3/2\). This is an analytic upper bound on the complete positive cut, not a numerical sign test.

## Stronger sphere comparison

Retain the already derived quadratic sextic coefficients

\[
\delta F=0,\qquad
\frac{\delta C_T}{C_{T,s}}
=-\frac{32}{15}\operatorname{tr}\gamma_\phi .
\]

Their conformal perturbative scope and source are recorded in [sextic-vector.md](sextic-vector.md). The collider-weighted reference is
\(F_{\rm ref}=F_s C_T/C_{T,s}+(F_M-F_s)n_M\).
Consequently

\[
\delta(F-F_{\rm ref})
=\left[\frac{32}{15}F_s-(F_M-F_s){\cal R}_6\right]
\operatorname{tr}\gamma_\phi
\]

at the first nonzero order. The bound above gives

\[
\frac{32}{15}F_s-(F_M-F_s){\cal R}_6
>
\frac4{15}\log2-\frac{39\zeta(3)}{35\pi^2}.
\]

Using \(\log2>2/3\), \(\zeta(3)<5/4\), and \(\pi^2>9\),

\[
\boxed{
\delta(F-F_{\rm ref})
>\frac{29}{1260}\operatorname{tr}\gamma_\phi>0
}
\]

for a nonzero sextic tensor, at the stated order. Thus the stronger comparison passes this near-free direction by a rigorous bound, although the exact value of \({\cal R}_6\) has not been evaluated.

A generic weak sextic coupling in exactly three dimensions is not an exactly marginal family of CFTs. The primary statement here concerns the first conformal perturbative diagram coefficient and its use at an appropriate fixed-point branch, not a finite-coupling inequality along an arbitrary RG trajectory.

## Large-rank branch

For \(V=g_6(\phi_i\phi_i)^3/(6N^2)\), the companion normalization note proves a new inclusive large-\(N\) count, rather than reusing the earlier two-stress count without modification. A connected \(T\to2k\) amplitude with \(V\) sextic vertices and \(L\) flavor loops obeys

\[
L\leq\left\lfloor\frac{3V-k}{2}\right\rfloor
\]

after critical tadpoles and the vanishing \(T_{xy}\phi^2\) subgraph are removed. Every higher-vertex real amplitude or interference is subleading to the one-vertex six-body cut. Hence

\[
n_M=\frac{{\cal R}_6g_6^2}{384\pi^4N}+O(N^{-2}).
\]

At the proposed Pisarski root \(g_{6,*}=192+O(N^{-1})\),

\[
\operatorname{tr}\gamma_\phi=\frac{96}{\pi^4N}+O(N^{-2}),
\]

and the coefficient of \(N^{-1}\) in the stronger gap is greater than

\[
\boxed{\frac{232}{105\pi^4}=0.0226829\ldots.}
\]

This retains the existing assumptions about the physical conformal large-\(N\) expansion and the tuned vacuum. It does not establish a nonperturbative fixed point or an error-controlled result at any specified finite rank.

The [companion program](sextic-collider.py) reproduces the exact diagonal integral, the interference bound, and the elementary positive constants. No high-dimensional numerical scan is needed for the conclusion.
