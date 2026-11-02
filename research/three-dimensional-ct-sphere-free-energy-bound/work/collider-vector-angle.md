# Collider decay-angle reduction

Status, 2026-11-01: exact algebraic reduction of the last decay angle in the four-scalar collider integral. This leaves a rational integral over the triangular pair-mass domain. It does not perform that remaining integration. The normalization and physical scope are in [collider-vector-cut.md](collider-vector-cut.md).

## Kinematic variable

Set the source energy to one and let \(a=m_{12}\), \(b=m_{34}\), with \(a,b>0\), \(a+b<1\). Define

\[
E=\frac{1+a^2-b^2}{2},\qquad P=1-E,\qquad
k^2=E^2-a^2=P^2-b^2,\qquad \delta=b^2-a^2.
\]

For the final pair-\(12\) angle \(\beta\), write

\[
x=2e=E+k\cos\beta,\qquad
K_x=E-\frac{a^2}{x},\qquad
K_y^2=k^2-K_x^2,\qquad y=x+\delta.
\]

The brackets below are the normalized uniform average over \(\beta\). Both \(x\) and \(y\) are positive in the interior. The arcsine moments are

\[
\langle x\rangle=E,\quad
\langle x^{-1}\rangle=\frac1a,\quad
\langle x^{-2}\rangle=\frac E{a^3},\quad
\langle x^{-3}\rangle=\frac{3E^2-a^2}{2a^5},
\]

\[
\langle y^{-1}\rangle=\frac1b,\qquad
\langle y^{-2}\rangle=\frac P{b^3}.
\]

They follow by differentiating
\(\langle(z+k\cos\beta)^{-1}\rangle=(z^2-k^2)^{-1/2}\) at fixed \(k\).

## Input from the first angular average

Let \(U\) and \(V\) denote the two pair-\(34\) tensor components used in the preceding calculation. After averaging that angle, the needed combinations simplify to

\[
t:=\frac{a\langle U\rangle}{k^2}
-\frac{2+a+b}{(1+a+b)^2}
=\frac{b(E+2a+1)}{2(E+a)^2},
\]

\[
{\rm Var}(U)=
\frac{(k^2+2a^2b^2)^2}{8a^3E(E+a)^2},
\qquad
\langle V^2\rangle=
\frac{b^2(a^2+b^2-1)^2}{32aE(E+a)^2}.
\]

The remaining average is

\[
\begin{aligned}
\mathcal M(a,b):=\frac{\langle e|A_{12;34}|^2\rangle}{1024}
={}&
\left\langle\frac x2K_y^2
\left[tK_x+\frac{b(K_x-x/2)}{x+\delta}\right]^2\right\rangle\\
&+\frac{a^2}{2k^4}
\left[
\langle xK_x^2K_y^2\rangle\,{\rm Var}(U)
+\langle x(K_x^2-K_y^2)^2\rangle\,\langle V^2\rangle
\right].
\end{aligned}
\]

## Variance part

The moments of \(K_x\) are short:

\[
\langle xK_x^2\rangle=E^3-2Ea^2+a^3,
\]

\[
\langle xK_x^4\rangle
=E^5-4E^3a^2+\frac72E^2a^3-\frac12a^5.
\]

Consequently

\[
\langle xK_x^2K_y^2\rangle
=\frac{a^2}{2}(2E-a)(E-a)^2,
\]

\[
\langle x(K_x^2-K_y^2)^2\rangle
=(E-a)^2(E^3+2E^2a-3Ea^2+2a^3).
\]

The apparent \(k^{-4}\) cancels, and the variance contribution is

\[
\boxed{
\mathcal M_{\rm var}
=\frac{a^2}{2(E+a)^2}
\left[
\frac{a^2(2E-a)}2{\rm Var}(U)
+(E^3+2E^2a-3Ea^2+2a^3)\langle V^2\rangle
\right].
}
\]

## Mean part

Define three polynomial coefficients

\[
\alpha=Et-\frac b2,\qquad
\beta_0=t(E\delta-a^2)+Eb,\qquad
\chi=-a^2(t\delta+b).
\]

The deterministic integrand becomes

\[
f(x)=\frac{a^2(-x^2+2Ex-a^2)
(\alpha x^2+\beta_0x+\chi)^2}
{2x^3(x+\delta)^2}.
\]

It has only a linear polynomial part and poles of order at most three at \(x=0\) and two at \(x=-\delta\):

\[
f(x)=Q(x)+\frac{p_1}x+\frac{p_2}{x^2}+\frac{p_3}{x^3}
+\frac{r_1}{x+\delta}+\frac{r_2}{(x+\delta)^2}.
\]

One convenient exact coefficient algorithm is:

1. Form the numerator \(N(x)=a^2(-x^2+2Ex-a^2)(\alpha x^2+\beta_0x+\chi)^2/2\).
2. Divide it by \(D(x)=x^3(x+\delta)^2\), obtaining a quotient \(Q\) and a remainder \(R\).
3. Set
   \[
   p_3=\frac{R(0)}{\delta^2},\qquad
   p_2=\frac{R'(0)}{\delta^2}-\frac{2R(0)}{\delta^3},
   \]
   \[
   p_1=\frac{R''(0)}{2\delta^2}
   -\frac{2R'(0)}{\delta^3}+\frac{3R(0)}{\delta^4},
   \]
   \[
   r_2=-\frac{R(-\delta)}{\delta^3},\qquad
   r_1=-\frac{R'(-\delta)}{\delta^3}
   -\frac{3R(-\delta)}{\delta^4}.
   \]

The quotient is
\[
Q(x)=-\frac{\alpha a^2}{2}
[-2\alpha E-2\alpha\delta+\alpha x+2\beta_0].
\]
Using the arcsine moments gives

\[
\boxed{
\mathcal M_{\rm mean}
=Q(E)+\frac{p_1}a+\frac{Ep_2}{a^3}
+\frac{(3E^2-a^2)p_3}{2a^5}
+\frac{r_1}b+\frac{Pr_2}{b^3}.
}
\]

Although the partial fractions contain powers of \(\delta^{-1}\), those cancel after combination. The symbolic program [collider-vector-angle.py](collider-vector-angle.py) performs this cancellation exactly. Its final denominator is

\[
16(a+b)^4(1+a-b)^4(1+a+b)^4(1+a^2-b^2),
\]

with no pole at \(a=b>0\). Its numerator is a finite polynomial; keeping the factored mean/variance construction is more readable than expanding it.

A single direct angular quadrature at \(a=1/5,b=3/10\) gave
\(\mathcal M_{\rm mean}=0.00075959304983996342021033379058\ldots\), agreeing with the residue construction to the working forty-digit precision. The identity itself follows from polynomial division and the displayed arcsine moments.

## Remaining mass integral

The final expression is a rational function of the two masses:

\[
\boxed{
b_{\rm cut}=\frac{1024}{\pi^2}
\int_0^1 da\int_0^{1-a}db\,
\bigl[\mathcal M_{\rm mean}(a,b)+\mathcal M_{\rm var}(a,b)\bigr].
}
\]

The exact expression is returned by the program's function named build, together with the two separate contributions. It can be symmetrized under \(a\leftrightarrow b\) without changing this integral. For further analytic integration, \(s=a+b\), \(v=a-b\) gives \(0<s<1\), \(-s<v<s\), \(da\,db=ds\,dv/2\), and \(E+a=(1+s)(1+v)/2\).
