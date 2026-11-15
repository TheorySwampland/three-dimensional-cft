# Bounds on melonic constituent stress functions

Status, 2026-11-15: elementary analytic inequalities give $0\leq T_b\leq1$ and $0\leq T_f\leq2$ throughout the scalar and Dirac dimension intervals used in the cubic melonic network calculation. The normalization and the decomposition into these functions belong to [the multispecies derivation](melonic-multispecies.md); this note proves the bounds once those response functions are supplied. Neither function is being interpreted as the stress coefficient of a standalone nonlocal generalized-free theory. The new derivation awaits independent review.

## Response function

Use the generalized-free sphere derivatives $B'$ and $D'$ defined in [the cubic GNY calculation](melonic-candidate.md):

\[
B'(\eta)=\frac\pi6
\frac{\Gamma(\eta)\Gamma(3-\eta)}
{\Gamma(3/2-\eta)\Gamma(\eta-3/2)},
\]

\[
D'(x)=-\frac{2\pi}{3}
\frac{\Gamma(x+1/2)\Gamma(7/2-x)}
{\Gamma(2-x)\Gamma(x-1)}.
\]

The scalar response function is

\[
T_b(\eta)=-\frac{64\eta B'(\eta)}{5\pi^2}
\left[(3-\eta)q(\eta)+1\right],
\quad \frac12\leq\eta\leq1,
\tag{1}
\]

\[
q(\eta)=\frac12\left[
\psi(1+\eta)+\psi(5/2-\eta)
-\psi(4-\eta)-\psi(\eta-1/2)\right].
\]

The Dirac response function is

\[
T_f(x)=D'(x)\left[
\frac{16(4x^2-12x+3)}{5\pi^2}p(x)
-\frac8{\pi^2}\left(\frac1{x-1}+\frac1{x-2}\right)
\right],
\quad1\leq x\leq\frac32,
\tag{2}
\]

\[
p(x)=\frac12\left[
\psi(x+1/2)+\psi(3-x)
-\psi(7/2-x)-\psi(x)\right].
\]

Here $\psi$ is the digamma function. Endpoint products involving poles are defined by their continuous limits.

## Tangent estimate

For $0\leq z<1/2$, the positive partial-fraction expansion is

\[
\frac{\tan(\pi z)}{\pi z}
=\frac8{\pi^2}\sum_{n=0}^{\infty}
\frac1{(2n+1)^2-4z^2}.
\]

Since

\[
(2n+1)^2-4z^2\geq(2n+1)^2(1-4z^2),
\qquad
\sum_{n\geq0}\frac1{(2n+1)^2}=\frac{\pi^2}{8},
\]

one obtains

\[
\boxed{\tan(\pi z)\leq\frac{\pi z}{1-4z^2}.}
\tag{3}
\]

All applications below retain the polynomial factor that cancels the apparent pole as $z\to1/2$.

## Scalar bound

Set $t=\eta-1/2$, so $0<t\leq1/2$. The digamma recurrence gives

\[
q(1/2+t)-\frac1{2t}
=\frac12\left\{
[\psi(3/2+t)-\psi(1+t)]
-[\psi(7/2-t)-\psi(2-t)]
\right\}.
\tag{4}
\]

The first difference on the right decreases with $t$, while the second increases: both follow from the strict decrease of the positive trigamma function. At $t=0$, the right side is $-1/30$. Therefore

\[
q(1/2+t)\leq\frac1{2t}-\frac1{30}.
\tag{5}
\]

Moreover $q$ is positive. For example, its integral representation is

\[
q(1/2+t)=\frac12\int_0^\infty ds\,
\frac{1-e^{-3s/2}}{1-e^{-s}}
\left(e^{-ts}-e^{-(2-t)s}\right)>0.
\tag{6}
\]

Gamma reflection reduces the sphere derivative to

\[
-B'(1/2+t)=\frac\pi6
(1-t)(1/2-t)(3/2-t)\tan(\pi t).
\tag{7}
\]

Substitute (5) and (3) into (1), retaining their nonnegative prefactors. The factor $(1/2+t)(1/2-t)/(1-4t^2)=1/4$ cancels, giving

\[
0\leq T_b(1/2+t)\leq U_b(t),
\]

\[
\begin{aligned}
U_b(t)
&=\frac8{15}(1-t)(3/2-t)
\left[(5/2-t)(1/2-t/30)+t\right]\\
&=1-\frac43t+\frac{31}{225}t^2
+\frac8{45}t^3+\frac4{225}t^4.
\end{aligned}
\tag{8}
\]

The remaining comparison is a polynomial inequality:

\[
1-U_b(t)
=\frac{t}{225}(300-31t-40t^2-4t^3)
\geq\frac{274}{225}t.
\]

Consequently

\[
\boxed{0\leq T_b(\eta)
\leq1-\frac{274}{225}(\eta-1/2)
\leq1,\qquad\frac12\leq\eta\leq1.}
\tag{9}
\]

Continuity covers both endpoints; direct limits give $T_b(1/2)=1$ and $T_b(1)=8/(3\pi^2)$. The proof does not require monotonicity of $T_b$ itself.

## Dirac bound

Set $u=x-1\in[0,1/2]$ and $P(u)=5+4u-4u^2$. Gamma reflection gives

\[
-D'(1+u)=\frac{2\pi}{3}
(1/4-u^2)(3/2-u)\tan(\pi u).
\tag{10}
\]

The relevant digamma combination decreases strictly:

\[
p'(x)=\frac12\left[
\psi'(x+1/2)-\psi'(x)
+\psi'(7/2-x)-\psi'(3-x)\right]<0,
\tag{11}
\]

because the trigamma function decreases. The endpoint values are $p(1)=1/6$ and $p(3/2)=0$, giving

\[
\boxed{0\leq p(1+u)\leq\frac16.}
\tag{12}
\]

Equation (2) is equivalently

\[
T_f(1+u)=\frac{16}{3\pi}
(1/4-u^2)(3/2-u)\tan(\pi u)
\left[\frac25P(u)p(1+u)
+\frac{1-2u}{u(1-u)}\right].
\tag{13}
\]

All factors are nonnegative. Combining (3) and (12) cancels $(1/4-u^2)/(1-4u^2)=1/4$ and gives

\[
0\leq T_f(1+u)\leq U_f(u)
=\frac43(3/2-u)
\left[\frac{uP(u)}{15}+\frac{1-2u}{1-u}\right].
\tag{14}
\]

Subtracting from two,

\[
2-U_f(u)=\frac{2u}{45(1-u)}
\left[8u^4-28u^3+22u^2-47u+60\right].
\]

The bracket is at least $60-28/8-47/2=33$ on $[0,1/2]$, after dropping its positive terms. It follows that

\[
\boxed{0\leq T_f(x)
\leq2-\frac{22(x-1)}{15(2-x)}
\leq2,\qquad1\leq x\leq3/2.}
\tag{15}
\]

Direct limits give $T_f(1)=2$ and $T_f(3/2)=0$. As with the scalar function, the asserted upper bound is analytic and needs neither a numerical scan nor an assumption about the function's derivative.

## Use in a network

When a completed melonic stress calculation writes the total coefficient in scalar units as a nonnegative sum of the constituent functions, (9) and (15) bound it by the corresponding free-field count. The explicit deficits may also be kept. Establishing that decomposition for a given multi-field model, matching its sphere functional, and establishing finite-rank admissibility remain separate tasks; the inequalities above do not by themselves establish the universal sphere bound.
