# Entropic route

Status: exploratory result, 2026-11-01. The universal sphere inequality remains unresolved. This note records a sharp conditional reduction, a proof obstruction, and a concrete failure of a tempting large-$N$ continuation. None is an admissible CFT counterexample.

## Source update

Two primary papers absent from the original input collection are directly relevant:

* [Herzog–Stergiou, arXiv:2610.33179v1](https://arxiv.org/html/2610.33179v1), submitted 2026-10-23, proposes a free-scalar upper envelope for the $C_T$-normalized hyperbolic heat capacity above the conformal temperature. Equations (9)–(14) distinguish this conjecture from the independent $C_T/F$ conjecture. Its local collider argument requires smoothness and absence of scalar modular-Hamiltonian boundary terms.
* [Kusuki–Tang, arXiv:2610.37449v1](https://arxiv.org/html/2610.37449v1), submitted 2026-10-27, proposes thermal/entanglement inequalities. The three-dimensional argument explicitly uses the original $C_T/F$ conjecture as an additional assumption; it does not prove it. Equations (S79)–(S81) recast that conjecture as a derivative condition on normalized spherical Rényi entropy.

These sources provide new formulations, not a resolution of the fixed proposition.

## Normalization requirement

The supplied problem concerns the full sphere partition function. An entropy proof must first match its replica prescription, gauge-sector sum, and any boundary or topological contribution to that full observable. The homogeneous bulk entropy density on hyperbolic space must not silently discard such contributions. For example, a decoupled modular TQFT changes $F$ while contributing no local stress correlator or ordinary bulk thermal entropy density.

The following reduction is therefore conditional on a matched entropy representation. It applies immediately to the conventional nongauge free-field examples. It is not, by itself, a reconstruction theorem for all admissible global completions.

## Sharp thermal reduction

Set

\[
T_0=(2\pi R)^{-1},\qquad x=T/T_0,\qquad
\Psi(x)=\frac{12R^2s_H(T)}{\pi^3 C_T},\qquad C_T>0.
\]

The disk-to-hyperbolic thermal map and the universal Rényi derivative give

\[
\Psi(1)=\frac{6F}{\pi^4 C_T},\qquad \Psi'(1)=1.
\]

The derivative input follows from [Perlmutter, arXiv:1308.1083v3](https://arxiv.org/abs/1308.1083v3); in the present convention $F'_q|_{q=1}=-\pi^4C_T/12$. The displayed normalization also agrees with equations (9)–(11) of Herzog–Stergiou.

Let $s$ denote a real conformal scalar. Then

\[
\Psi_s(1)=\frac{6k_s}{\pi^4},\qquad \Psi_s(0)=0.
\]

Suppose $\Psi$ has a finite limit at zero and is absolutely continuous on $(0,1]$, with an integrable derivative. The target is exactly equivalent to

\[
\boxed{\frac{6}{\pi^4 C_T}(F-k_sC_T)
=\Psi(0)+\int_0^1\bigl[\Psi'(x)-\Psi'_s(x)\bigr]\,dx\geq0.}
\]

This is an identity obtained by integrating the derivative and subtracting the scalar identity. With thermal phase transitions, the derivative should instead be treated as an entropy-increase measure, including jump contributions. An extension across the transition must still compute the same replica theory.

A sufficient, stronger statement is therefore

\[
\Psi(0)\geq0,\qquad \Psi'(x)\geq\Psi_s'(x)\quad(0<x<1).
\]

Only the integrated excess is necessary. A pointwise reverse envelope could fail while the target remains true. The recent high-temperature envelope controls $x\geq1$ after subtracting $\Psi(1)$, so it cannot supply this missing integrated lower-temperature information.

### Exact elementary check

For free scalar and Dirac fields define

\[
w_B(z)=\frac{z^3e^z}{(e^z-1)^2},\qquad
w_F(z)=\frac{z^3e^z}{(e^z+1)^2}.
\]

The standard hyperbolic spectral integrals give

\[
\Psi'_s(x)=\frac{16x}{\pi^4}\int_0^\infty w_B(z)\tanh(xz/2)\,dz,
\qquad
\Psi'_f(x)=\frac{16x}{\pi^4}\int_0^\infty w_F(z)\coth(xz/2)\,dz.
\]

These are equation (S11) of Herzog–Stergiou. To inspect the low-temperature side directly, put $t=\tanh(xz/2)$ and $t_1=\tanh(z/2)$. Subtraction gives

\[
\Psi'_s(x)-\Psi'_f(x)
=\frac{4x}{\pi^4}\int_0^\infty
\frac{z^3(t^2-t_1^2)}{\sinh^2(z/2)t}\,dz<0
\quad(0<x<1).
\]

Thus the sufficient reverse envelope holds for the free Dirac field, with zero residual entropy. This reproduces its known strict sphere inequality through an integrated positive response.

There is also a short comparison for the Einstein hyperbolic black-hole branch:

\[
\Psi_E(x)=\frac{(x+\sqrt{x^2+3})^2}{9},\qquad \Psi_E(0)=\frac13.
\]

For $0<x<1$, monotonicity of $\tanh$ and $\Psi'_s(1)=1$ imply $\Psi'_s(x)\leq x$. Writing $u=\sqrt{x^2+3}$, one has

\[
\Psi'_E(x)\geq x
\ \Longleftrightarrow\ 4x^2+6\geq5xu.
\]

Both sides are nonnegative, and their squared difference is

\[
(4x^2+6)^2-25x^2(x^2+3)
=9(1-x^2)(x^2+4)\geq0.
\]

Consequently $\Psi'_E\geq x\geq\Psi'_s$ throughout this interval. This is an exact statement for the specified classical branch, conditional on its dominance; it is not a finite-rank holographic theorem. The same argument reverses for $x>1$.

## Thermodynamic positivity is insufficient

The following independent finite-spectrum construction rules out a broad class of prospective proofs. Let a Hamiltonian have one ground state and $g$ degenerate excited states of energy $\Delta>0$:

\[
Z(\beta)=1+g e^{-\beta\Delta}.
\]

For every positive integer $g$, this has a unique ground state, positive spectral measure, and complete monotonicity: $(-1)^n\partial_\beta^nZ\geq0$. Its Gibbs density matrix satisfies all ordinary Rényi inequalities.

At $\beta_0\Delta=L=\log g$, the total excited-state probability is $1/2$. Direct differentiation gives

\[
S=\log2+\frac L2,\qquad
C=\beta_0^2\operatorname{Var}(H)=\frac{L^2}{4},\qquad
\kappa_3(\beta_0H)=0.
\]

Hence

\[
\frac SC=\frac2L+\frac{4\log2}{L^2}\longrightarrow0.
\]

No universal positive lower bound $S\geq kC$ follows from positivity, a unique ground state, standard Rényi inequalities, and a fixed cubic cumulant.

The cubic ratio can even be set to any prescribed finite $r$. Put $x=\beta_0\Delta$ and $p=ge^{-x}/(1+ge^{-x})$, and choose $x(1-2p)=r$. For sufficiently large $g$, continuity gives a solution with $x=\log g+O((\log g)^{-1})$. Then

\[
C=\frac{x^2-r^2}{4},\qquad
\frac{\kappa_3}{C}=r,\qquad
S=\log2-\log(1+r/x)+\frac{x-r}{2},
\]

and again $S/C\to0$. Since $dC/d\log T=\kappa_3-2C$, this also fixes a local logarithmic response ratio.

In fact it can reproduce the thermal normalization and a permitted collider curvature simultaneously. Define $\widehat\Psi(t)=S(T_0t)/C(T_0)$ for this toy system. Then

\[
\widehat\Psi'(1)=1,\qquad
\widehat\Psi''(1)=\frac{\kappa_3}{C}-3=r-3,\qquad
\widehat\Psi(1)=\frac SC\longrightarrow0.
\]

Taking $r=15/4$ gives $\widehat\Psi''(1)=3/4$, the same local curvature as the Einstein thermal function, while retaining positive heat capacity and zero ground-state entropy.

The example even obeys the entire high-temperature scalar envelope. To see this, write $y=\Delta/(T_0t)$ and $L=\log g$. At temperature $T_0t$,

\[
r(t)=\frac{\kappa_3(t)}{C(t)}
=y\tanh\!\frac{y-L}{2},\qquad
\frac{d\log\widehat\Psi'(t)}{d\log t}=r(t)-3.
\]

For $t\geq1$, $y$ decreases from its initial value $y_0>L$. The function $y\tanh((y-L)/2)$ is increasing for $y\geq L$ and nonpositive for $0\leq y\leq L$. Consequently $r(t)\leq r(1)=15/4$ and

\[
\widehat\Psi'(t)\leq t^{3/4}\leq t\leq\Psi_s'(t),\qquad t\geq1.
\]

The final inequality follows directly from monotonicity of $\tanh$ in the scalar spectral integral. Hence positivity, zero residual entropy, the normalized slope, an allowed local curvature, and the full high-temperature envelope can all coexist with $\widehat\Psi(1)\to0$. The construction addresses the logical insufficiency of these thermodynamic inputs; these finite quantum systems are not local three-dimensional CFTs, and $S,C$ are not the renormalized quantities $F,C_T$.

## Nonzero high-temperature growth

The finite-spectrum obstruction does not rely on allowing the high-temperature coefficient to vanish. This refinement is an independent thermodynamic construction, not a CFT counterexample.

Let \(\Psi_g\) be the normalized finite-spectrum entropy above and set

\[
\Psi_{\mathrm{mix}}(x)=\alpha\Psi_s(x)+(1-\alpha)\Psi_g(x),
\qquad 0<\alpha<1.
\]

Positive linear combinations arise by taking independent thermal sectors and normalizing by their total heat capacity at \(T_0\); arbitrary fixed weights can be approached by choosing multiplicities. The scalar contribution can be regulated before this construction. Both terms have zero residual entropy, unit derivative at one, and obey the scalar high-temperature derivative envelope, so the mixture has all three properties. It has genuine nonzero conformal power-law growth:

\[
\Psi_{\mathrm{mix}}(x)\sim\alpha A_s x^2\quad(x\to\infty),
\]

where \(\Psi_s(x)\sim A_sx^2\), because the finite-spectrum entropy approaches a constant. Yet

\[
\Psi_{\mathrm{mix}}(1)\longrightarrow\alpha\Psi_s(1)<\Psi_s(1)
\quad(g\to\infty).
\]

The same Einstein-like local curvature can also be retained. Differentiating the scalar integral above gives

\[
\Psi_s''(1)=1+\frac8{\pi^4}\int_0^\infty\frac{z^4}{\sinh^2z}\,dz
=\frac{19}{15},
\]

using \(\int_0^\infty z^4\operatorname{csch}^2z\,dz=3\zeta(4)\). Choose \(\alpha=4/5\) and tune the finite spectrum to \(\kappa_3/C=101/60\). Then \(\Psi_g''(1)=-79/60\) and \(\Psi_{\mathrm{mix}}''(1)=3/4\). The high-temperature envelope still holds: along the toy family its instantaneous cubic ratio is \(y\tanh[(y-\log g)/2]\), which for increasing temperature is at most \(\max(101/60,0)<15/4\). Thus \(\Psi_g'(x)\leq x^{3/4}\leq x\leq\Psi_s'(x)\) for \(x\geq1\), exactly as in the earlier argument.

This example has eighty percent of the scalar high-temperature growth, the prescribed local slope and curvature, positive heat capacity, and zero residual entropy, while its limiting intercept is twenty percent below the scalar value. Adding the conformal high-temperature power law to those thermodynamic hypotheses therefore does not prove the target. The artificial finite-level sector is not a local three-dimensional conformal sector; locality and the canonically normalized replica construction remain missing.

## Obstruction in the critical vector model

A natural next step was to test the low-temperature criterion in the critical $O(N)$ model at leading $N$. The standard homogeneous, unbroken saddle obeys

\[
\mathcal I(m,x)=\int_0^\infty dp\left[
\frac{p\tanh(\pi p)}{\sqrt{p^2+m^2}}
\coth\!\left(\frac{\pi\sqrt{p^2+m^2}}x\right)-1\right]=0.
\]

This gap equation is discussed by [Mukherjee, arXiv:1512.01226v1](https://arxiv.org/abs/1512.01226v1), whose work also explores alternate quantizations. For $0<x<1$,

\[
\mathcal I(0,x)=\int_0^\infty
[\tanh(\pi p)\coth(\pi p/x)-1]\,dp<0.
\]

The integrand decreases further with $m\geq0$, so no nonnegative real mass solves the conventional gap equation. Analytically continuing the high-temperature saddle therefore cannot establish the needed low-temperature integral.

A tentative repair by a constant scalar condensate also fails without changing boundary conditions. In units $R=1$, the fluctuation operator is

\[
-\nabla^2_{H^2}-\frac14+m^2.
\]

Its normalizable continuum begins at $m^2$, but on a constant field the eigenvalue is $m^2-1/4$. Thus a constant nonzero condensate would require $m=1/2$, not $m=0$. Moreover, a constant scalar is excluded by the boundary falloff inherited from the disk replica construction. [Hampapura–Lawrence–Stanojevic, arXiv:1811.04109v2](https://arxiv.org/abs/1811.04109v2), section 3.3, discusses this boundary issue and the instability at or near Rényi index one. A nonconstant condensate or alternate quantization requires a separate derivation of the physical replica boundary condition and dominant saddle.

This failure is useful: large-$N$ scalar saturation does not justify assuming a smooth low-temperature continuation or replacing missing entropy by a homogeneous order parameter.

## Metric deformation obstruction

The supplied [Parmentier–Bobev source](../input/arxiv-2606.30716v1/source/CFTonM3.tex), section 2.1.3, determines the negative quadratic metric response from $C_T$. Along any fixed deformation direction this has the form

\[
F(\epsilon)=F(0)-A C_T\epsilon^2+O(\epsilon^3),\qquad A>0.
\]

Even global maximality along that path would not compare $F(0)$ to its Hessian: the abstract function $a-b\epsilon^2$ has the property for arbitrary $a$ and $b>0$. The additive freedom in this toy function is not an allowed change of QFT normalization. It only shows that local response or maximality statements alone omit the required input. A proof needs a global sewing, spectral, or entropic constraint relating the absolute value to the response.

## Next direction

The most concrete remaining entropic target is an integrated low-temperature inequality with the physical replica boundary condition, allowing residual entropy and thermal phase transitions. A pointwise reverse envelope is a stronger candidate that works in elementary free-field and classical Einstein checks, but the vector-model saddle obstruction prevents treating it as a universal established fact. The global completion must be matched before importing the result into the fixed sphere proposition.
