# Rank three tilted-link variational diagnostic

One compact rank-three test was evaluated to see whether the failure of a simple pointwise permanent majorant also produces an operator-norm violation. It did not: a Gaussian Slater trial state concentrated near that pointwise geometry has Rayleigh quotient approximately \(0.2800454\). This is a numerical diagnostic, not a proof that the full rank-three tilted operator is a contraction.

## Zero-momentum fiber

Write an ordered rank-three configuration in center and gap coordinates as

\[
x(c,u,v)=\left(c-\frac{2u+v}{3},\ c+\frac{u-v}{3},\ c+\frac{u+2v}{3}\right),
\qquad u,v>0.
\]

The Jacobian is exactly \(d^3x=dc\,du\,dv\). For the physical tilted link,

\[
T_{\alpha,3}(x,y)=\det[k(x_a-y_b)]
\exp\!\left\{\alpha\left[
3+\sum_{a<b}b(2\pi x_{ab})+\sum_{a<b}b(2\pi y_{ab})
+\sum_{a,b}a(2\pi(x_a-y_b))\right]\right\},
\]

the zero-total-momentum fiber is

\[
\mathcal K_0(u,v;u',v')
=\int_{\mathbb R}T_{\alpha,3}(x(c,u,v),x(0,u',v'))dc.
\]

The Cauchy determinant is evaluated through its positive product formula on ordered configurations. This retains the physical root repulsion and avoids cancellation between the six determinant terms.

## Compact trial

Choose

\[
\psi(u,v)=uv(u+v)e^{-3(u^2+uv+v^2)}
\mathbf1_{(0,2)^2}(u,v).
\]

Its Vandermonde factor is that of a Gaussian Hermite Slater state after removing the center coordinate. On the equal-gap line it peaks at \(u=v=1/\sqrt6\), near the configuration with equal gaps \(\log4/\pi\) that motivated the test.

The [companion program](tilted-link-variational.py) integrates the center over \([-6,6]\), uses tensor-product Gauss–Legendre quadrature on the compact gap square, and evaluates the trial Rayleigh quotient. It also diagonalizes the same finite weighted kernel matrix as a diagnostic of other states on that compact square.

| Gap nodes per axis | Center nodes | Trial Rayleigh quotient | Compact Nyström largest eigenvalue |
| --- | --- | --- | --- |
| 12 | 128 | 0.280044822338585 | 0.462587093400961 |
| 20 | 192 | 0.280045426167725 | 0.462587632329336 |

The change under this single refinement is about \(6\times10^{-7}\). These calculations use floating-point quadrature without a rigorous error enclosure. The finite Nyström eigenvalue is neither a certified upper bound on the compact operator nor an upper bound on the full fiber. A value below one therefore cannot establish contraction.

The center truncation itself is exponentially suppressed: for gaps at most two, every centered particle coordinate has magnitude at most two. For \(|c|\geq C>4\), the absolute determinant expansion and \(k(z)\leq e^{-\pi|z|}\) give

\[
\int_{|c|>C}T_{\alpha,3}\,dc
\leq\frac4\pi
e^{\alpha(9+9\pi^2/4)}e^{-3\pi(C-4)}.
\]

The numerical quadrature error still requires separate control if a certified spectral statement is attempted.

Reproduce the refined diagnostic with

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/tilted-link-variational.py
```

The test supplies no operator counterexample from this particular clustered geometry. It leaves open both the full rank-three contraction and possible variational states outside the tested compact region.
