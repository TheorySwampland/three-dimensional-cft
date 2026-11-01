# Special unitary localization bound

Status, 2026-11-01: analytic sixth-batch result, awaiting independent review. The result covers the standard zero-mass, zero-Chern–Simons \(\mathcal N=4\), \(SU(N)\) SQCD family with \(N\geq2\) and \(M\geq2N-1\) full fundamental hypermultiplets. It uses the ordinary infrared superconformal localization prescription, with the simply connected gauge group and its complete sphere normalization. It is a subclass result, not a resolution of the universal proposition.

## Result

In the target normalization,

\[
\boxed{
F_{SU(N),M}\geq c_{\rm Ab} C_{T,SU(N),M},
\qquad
c_{\rm Ab}=\frac{4\pi^4\log2}{3(\pi^2+2)}
=7.58450852329\ldots>k_s .
}
\]

The endpoint \(M=2N-1\) needs a stronger stress estimate than the elementary dimension bound. A moment of the traceless Jacobi ensemble supplies it. No numerical estimate or large-rank expansion is used in the proof.

For integral traceless magnetic charges \(m_i\), the bare monopole dimension obeys

\[
\Delta(m)=\frac M2\sum_i|m_i|-\sum_{i<j}|m_i-m_j|
\geq\left(\frac M2-N+1\right)\sum_i|m_i|.
\]

Every nonzero such charge has \(\sum_i|m_i|\geq2\), so the stated range has \(\Delta(m)\geq1\). This is the good range needed here; it avoids accidental free monopoles of ultraviolet R charge below the standard superconformal assignment. As with the earlier localization results, existence of every infrared SCFT is not independently proved by the integral estimate.

## Full sphere normalization

The localization determinant and squashing prescription are those of [Chang–Fluder–Lin–Shao–Wang, arXiv:1910.03600v2, equations (2.15), (A.10)–(A.13)](https://arxiv.org/html/1910.03600v2). Their stress coefficient is divided by \(16\pi^2\) for the convention used here. The general root formula is used directly.

Define the auxiliary \(U(N)\) integral with a real Fourier parameter \(\eta\):

\[
Z_{U;N,M}(\eta)
=\frac1{N!}\int_{\mathbb R^N}d^Nx\,
e^{2\pi i\eta\sum_i x_i}
\frac{\prod_{i<j}[2\sinh\pi(x_i-x_j)]^2}
{\prod_i(2\cosh\pi x_i)^M}.
\]

The \(SU(N)\) sphere integral is

\[
\begin{aligned}
Z_{SU;N,M}
&=\frac1{N!}\int_{\mathbb R^N}d^Nx\,
\delta\!\left(\sum_i x_i\right)
\frac{\prod_{i<j}[2\sinh\pi(x_i-x_j)]^2}
{\prod_i(2\cosh\pi x_i)^M}\\
&=\int_{\mathbb R}d\eta\,Z_{U;N,M}(\eta).
\end{aligned}
\]

In particular, no arbitrary factor of \(N\), torus volume, or decoupled partition function is removed. Fourier inversion imposes precisely the displayed delta function. The parameter \(\eta\) is an integration variable for that constraint; it is not an additional \(SU(N)\) background coupling.

Put \(a=M/2-N+1>0\). The substitutions \(t_i=e^{2\pi x_i}\), then \(z_i=t_i/(1+t_i)\), give the beta-two Jacobi integral

\[
Z_{U;N,M}(\eta)
=\frac1{N!(2\pi)^N}
\int_{[0,1]^N}\prod_i
z_i^{a+i\eta-1}(1-z_i)^{a-i\eta-1}\,d^Nz
\prod_{i<j}(z_i-z_j)^2.
\]

Its Selberg evaluation is

\[
\boxed{
Z_{U;N,M}(\eta)=
\frac1{(2\pi)^N}
\prod_{j=0}^{N-1}
\frac{\Gamma(a+j+i\eta)\Gamma(a+j-i\eta)\Gamma(j+1)}
{\Gamma(M-N+j+1)}.
}
\]

Thus this Fourier transform, although obtained from an oscillatory integral, is positive for real \(\eta\). Define

\[
\Phi_{N,a}(\eta):=
\frac{Z_{U;N,M}(\eta)}{Z_{U;N,M}(0)}
=\prod_{j=0}^{N-1}\phi_{a+j}(\eta),
\qquad
\phi_c(\eta)=\frac{|\Gamma(c+i\eta)|^2}{\Gamma(c)^2}.
\]

The gamma integral implies \(0<\phi_c(\eta)\leq1\). Stirling decay makes \(\Phi\) and the polynomial insertions below integrable. Fourier inversion and differentiated inversion can therefore be taken with a Gaussian Fourier regulator and its limit; no unjustified interchange of two absolutely divergent raw integrals is needed.

## Sphere estimate above the endpoint

At \(M=2N\), \(a=1\), and

\[
\int_{\mathbb R}\Phi_{N,1}(\eta)\,d\eta
\leq\int_{\mathbb R}\phi_1(\eta)\,d\eta
=\int_{\mathbb R}\frac{\pi\eta}{\sinh\pi\eta}\,d\eta
=\frac\pi2.
\]

Let \(B_N=2^{2N^2}Z_{U;N,2N}(0)\). The Selberg product gives

\[
B_1=\frac2\pi,\qquad
\frac{B_{N+1}}{B_N}
=\frac{2^{4N+1}}
{\pi(2N+1)\binom{2N}{N}^2}<1.
\]

For the last inequality, gamma log convexity gives
\(\Gamma(N+1)^2<\Gamma(N+\tfrac12)\Gamma(N+\tfrac32)\);
the duplication formula then yields
\(\binom{2N}{N}>4^N/\sqrt{\pi(N+\tfrac12)}\).
Consequently

\[
Z_{SU;N,2N}\leq Z_{U;N,2N}(0)\frac\pi2
\leq2^{-2N^2}.
\]

Every extra fundamental hypermultiplet multiplies the positive traceless integrand by \(\prod_i(2\cosh\pi x_i)^{-1}\leq2^{-N}\). Hence

\[
\boxed{F_{SU;N,M}\geq NM\log2,\qquad M\geq2N.}
\]

## Stress estimate

Write

\[
h(x)=g(x)+\pi x\tanh\pi x,\qquad
g(x)=\frac{\pi^2}{4}(1+4x^2)\operatorname{sech}^2\pi x,
\qquad u_{ij}=\pi(x_i-x_j).
\]

Differentiating the full vector and hypermultiplet determinant gives

\[
C_T=\frac3{\pi^4}
\left\langle
M\sum_i h(x_i)
-2\sum_{i<j}
\left[u_{ij}\coth u_{ij}-u_{ij}^2\operatorname{csch}^2u_{ij}\right]
\right\rangle_{SU}.
\]

A simultaneous dilation inside the \((N-1)\)-dimensional traceless hyperplane gives

\[
\left\langle
M\sum_i\pi x_i\tanh\pi x_i
-2\sum_{i<j}u_{ij}\coth u_{ij}
\right\rangle_{SU}=N-1.
\]

The density decays exponentially in this good range, and root collisions cause zeros rather than integration boundaries. Therefore

\[
C_T=\frac3{\pi^4}\left[
N-1+
\left\langle M\sum_i g(x_i)
+2\sum_{i<j}u_{ij}^2\operatorname{csch}^2u_{ij}\right\rangle_{SU}
\right].
\]

The elementary bounds \(g(x)\leq\pi^2/4\) and \(u^2\operatorname{csch}^2u\leq1\) imply

\[
\boxed{
C_T\leq\frac3{\pi^4}\left(N^2-1+\frac{NM\pi^2}{4}\right).
}
\]

For \(M\geq2N\), \(N^2-1\leq NM/2\). Combining this with the sphere estimate proves the stated coefficient \(c_{\rm Ab}\) throughout that range.

## Endpoint sphere estimate

At \(M=2N-1\), \(a=1/2\). The same Selberg product and gamma duplication identity give

\[
Z_{U;N,2N-1}(0)=2^{-(2N^2-2N+1)}.
\]

One can also obtain this directly by induction: the value at \(N=1\) is \(1/2\), and the ratio of consecutive values is \(2^{-4N}\).
Since \(\phi_{1/2}(\eta)=\operatorname{sech}\pi\eta\),

\[
\int_{\mathbb R}\Phi_{N,1/2}(\eta)\,d\eta
\leq\int_{\mathbb R}\operatorname{sech}\pi\eta\,d\eta=1.
\]

It follows that

\[
\boxed{F_{SU;N,2N-1}\geq(2N^2-2N+1)\log2.}
\]

The stronger estimate \(F\geq NM\log2\) is not claimed here. For example, \(SU(2)\) with three full flavors has \(Z=1/(12\pi)\), so it would fail that stronger estimate.

## Endpoint Jacobi moment

The stress insertion admits the useful improvement

\[
\boxed{
g(x)\leq\frac{\pi^2}{4}
-\left(\frac{\pi^2}{4}-1\right)\tanh^2\pi x .
}
\]

Indeed, with \(u=\pi x\), subtracting the right side from \(g(x)\) leaves
\((u^2-\sinh^2u)/\cosh^2u\leq0\).

The needed expectation is obtainable without a multidimensional integral. In the Jacobi representation let

\[
A=\frac M2+i\eta,\qquad
S_1=\sum_i z_i,\quad S_2=\sum_i z_i^2,\quad
E_2=\sum_{i<j}z_i z_j.
\]

The normalized complex Jacobi expectation at fixed \(\eta\) obeys

\[
\langle S_1\rangle_\eta=\frac{NA}{M},\qquad
\langle E_2\rangle_\eta=
\frac{N(N-1)A(A-1)}{2M(M-1)},
\]

\[
\langle S_2\rangle_\eta
=\frac{NA[(M-N)A+NM-1]}{M(M^2-1)}.
\]

These follow by integrating the total derivatives with test vectors
\(z_i(1-z_i)\), \(z_i(1-z_i)\sum_{j\ne i}z_j\), and \(z_i^2(1-z_i)\), respectively.
For clarity, the latter two identities before solving are

\[
2(M-1)\langle E_2\rangle_\eta
=(N-1)(A-1)\langle S_1\rangle_\eta,
\]

\[
(M+1)\langle S_2\rangle_\eta
=(A+N)\langle S_1\rangle_\eta-2\langle E_2\rangle_\eta.
\]

Because \(\tanh\pi x_i=2z_i-1\), these formulas give the real polynomial

\[
\left\langle\sum_i\tanh^2\pi x_i\right\rangle_\eta
=\frac{N}{M^2-1}
\left(MN-1-\frac{4(M-N)}M\eta^2\right).
\]

The \(SU(N)\) expectation is its average against the positive normalized measure proportional to \(\Phi_{N,a}(\eta)d\eta\).
At the endpoint, this measure is the probability density \(\operatorname{sech}\pi\eta\), reweighted by \(\prod_{j=1}^{N-1}\phi_{j+1/2}(\eta)\).
Each extra factor decreases with \(|\eta|\):

\[
\frac{d}{d\eta}\log\phi_c(\eta)
=-2\sum_{\ell=0}^{\infty}
\frac{\eta}{(c+\ell)^2+\eta^2}<0
\qquad(\eta>0).
\]

Reweighting an even distribution by a decreasing function of \(|\eta|\) reduces the expectation of the increasing function \(\eta^2\). This follows, for example, by writing the covariance as an average of
\((\eta^2-\xi^2)(w(|\eta|)-w(|\xi|))\leq0\).
The normalized base density has \(\langle\eta^2\rangle=1/4\), from the Fourier transform of \(\operatorname{sech}\).
Therefore

\[
\boxed{
\left\langle\sum_i\tanh^2\pi x_i\right\rangle_{SU;N,2N-1}
\geq \frac{2N^2-1}{2(2N-1)}.
}
\]

Notice that positivity is used only after the exact Fourier transform. The complex fixed-\(\eta\) Jacobi expectation itself is not treated as a probability distribution.

## Endpoint comparison

Combining this moment with the stress bound gives

\[
\boxed{
C_{T,SU;N,2N-1}
\leq\frac3{\pi^4}
\left[
\left(2+\frac{\pi^2}{4}\right)N^2
-\frac{\pi^2}{4}N-\frac32+\frac{\pi^2}{8}
\right].
}
\]

Let the square bracket be \(B(N)\). The difference between the lower sphere bound and \(c_{\rm Ab}\) times this upper stress bound is

\[
\frac{\log2}{\pi^2+2}
\left[
(\pi^2-4)N^2-(\pi^2+4)N+\frac{\pi^2}{2}+8
\right]>0,\qquad N\geq2.
\]

The bracket equals \(5\pi^2/2-16>0\) at \(N=2\), and its derivative is already positive there and increases thereafter. This proves the remaining endpoint.

## Scope

The proof retains the simply connected \(SU(N)\) normalization through its traceless delta function. Fundamental matter does not admit a quotient of that gauge group by a nontrivial center subgroup without changing the matter/global data. The calculation does not claim a theorem for such changed theories, for arbitrary quivers, or for complex Chern–Simons localization measures.

The companion calculation [special-unitary-localization.py](special-unitary-localization.py) evaluates the one-dimensional Fourier density and the analytic bounds. It illustrates the estimates; the sign and all-rank statement follow from the derivation above.
