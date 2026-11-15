# Physical tilted-link row diagnostic

The subsequent [majorant proof](tilted-link-majorant.md) establishes the uniform rank-two row bound \(0.983372642904<1\) by an outward-interval certificate. The representative quadrature below records the diagnostic that motivated that proof.

For the physical Cauchy link, including its determinant rather than the stripped-root reference, define on ordered rank-two configurations

\[
T_\alpha(x,y)=\det[k(x_a-y_b)]
\exp\!\left\{\alpha\left[
2+b(2\pi(x_2-x_1))+b(2\pi(y_2-y_1))
+\sum_{a,b}a(2\pi(x_a-y_b))\right]\right\},
\]

where \(\alpha=3k_s/\pi^4\), \(k(x)=(2\cosh\pi x)^{-1}\), and \(a,b\) are the established stress insertions. This retains the physical root repulsion and couples the stress tilt directly to each link.

Translation invariance makes the row integral depend only on \(d=y_2-y_1>0\). Put \(y=(-d/2,d/2)\), \(x=(c-s/2,c+s/2)\), with \(s>0\). The ordered measure is exactly \(dc\,ds\), with no remaining Weyl factor. The determinant can be evaluated stably as

\[
\det[k(x_a-y_b)]
=4\sinh(\pi s)\sinh(\pi d)\prod_{a,b}k(x_a-y_b).
\]

The [two-dimensional quadrature](tilted-link-row.py) gives the following representative values:

| \(d\) | \(\int_{x_1<x_2}T_\alpha(x,y)d^2x\) |
| --- | --- |
| 0.5 | 0.679021136784272 |
| 1 | 0.723094669268322 |
| 2 | 0.713724842451558 |

For comparison, the one-particle row and the separated-particle limit are

\[
q_\alpha=e^\alpha\int_{\mathbb R}k(x)e^{\alpha a(2\pi x)}dx
=0.844624999584275\ldots,
\qquad q_\alpha^2=0.713391389922736\ldots.
\]

The three values support a uniform row bound below one as a useful candidate. They also show numerically that the separated-particle limit cannot simply be used as a uniform upper envelope: the value at separation one is larger. No global maximum or operator bound is proved by these samples.

The nested adaptive quadrature reports outer error estimates of order \(10^{-8}\) or less. These are floating-point diagnostics, not rigorous enclosures, and the inner integration errors are not propagated into a certified total error. The calculation is reproduced with

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/tilted-link-row.py
```

The uniform step is now supplied by the majorant proof: three compact ordering sectors cover all configurations, and a certified \(4/3\) permanent comparison implies the strict row contraction without enlarging this sample set.
