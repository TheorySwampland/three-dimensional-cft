# Rank two physical tilted-link majorant

## Result

Let \(\Omega_2=\{x_1<x_2\}\), with Lebesgue measure \(d^2x\), and use the physical Cauchy link

\[
\begin{aligned}
T_\alpha(x,y)={}&\det[k(x_a-y_b)]_{a,b=1}^2\\
&\times\exp\!\left\{\alpha\left[
2+b(2\pi(x_2-x_1))+b(2\pi(y_2-y_1))
+\sum_{a,b=1}^2a(2\pi(x_a-y_b))\right]\right\},
\end{aligned}
\]

where \(\alpha=3k_s/\pi^4\), \(k(u)=(2\cosh\pi u)^{-1}\), and

\[
a(t)=\frac{\pi^2+t^2}{4\cosh^2(t/2)},
\qquad b(t)=\frac{t^2}{4\sinh^2(t/2)}.
\]

Define the one-particle tilted kernel

\[
q_\alpha(u)=k(u)e^{\alpha[1+a(2\pi u)]}.
\]

The analytic reductions and outward-interval certificate below prove

\[
\boxed{T_\alpha(x,y)\leq\frac43
\operatorname{per}[q_\alpha(x_a-y_b)]_{a,b=1}^2
\qquad(x,y\in\Omega_2).}
\tag{1}
\]

Consequently the physical tilted link is a strict uniform row contraction:

\[
\boxed{
\sup_{y\in\Omega_2}\int_{\Omega_2}T_\alpha(x,y)d^2x
<0.983372642904<1.}
\tag{2}
\]

It is also a positive semidefinite kernel and has the same upper bound on its \(L^2(\Omega_2)\) operator norm. This supplies a physical transfer estimate retaining root repulsion, rather than an absolute-volume bound for the stripped-root reference. Its application to complete quivers requires the corresponding endpoint or framing factors. The derivation and computational certificate await independent review.

## Ratio reduction

For ordered configurations, set

\[
P=k(x_1-y_1)k(x_2-y_2),\qquad
Q=k(x_1-y_2)k(x_2-y_1),\qquad \eta=Q/P\in[0,1],
\]

\[
A=a(2\pi(x_1-y_1))+a(2\pi(x_2-y_2)),
\quad
B=a(2\pi(x_1-y_2))+a(2\pi(x_2-y_1)),
\]

\[
S=b(2\pi(x_2-x_1))+b(2\pi(y_2-y_1)).
\]

The factor \(e^{2\alpha}\) cancels between the tilted determinant and permanent, leaving

\[
\boxed{
\frac{T_\alpha(x,y)}{\operatorname{per}[q_\alpha(x_a-y_b)]}
=\frac{(1-\eta)e^{\alpha S}}
{e^{-\alpha B}+\eta e^{-\alpha A}}.}
\tag{3}
\]

For nonnegative \(A,B,S\), this expression increases with \(\alpha,A,B,S\) and decreases with \(\eta\). These monotonicities determine every direction of the interval bounds used below.

## Compact ordering sector

There are six orders of the two \(x\) and two \(y\) coordinates, preserving the order inside each pair. Exchanging the configurations and reflecting the line reduce them to the three types \(XXYY\), \(XYXY\), and \(XYYX\). Let \(u,v,w\geq0\) be the three adjacent gaps in the chosen order and put

\[
p=e^{-2\pi u},\qquad q=e^{-2\pi v},\qquad r=e^{-2\pi w}.
\]

Each sector is thus represented by a closed unit cube. Its faces include all coincident-point and infinite-gap limits. Every formula below extends continuously to those faces, with denominators bounded away from zero.

For \(z=e^{-t}\), define

\[
\mathfrak a(z)=\frac{(\pi^2+\log^2z)z}{(1+z)^2},
\qquad
\mathfrak b(z)=\frac{\log^2z\,z}{(1-z)^2}.
\]

They are \(a(t)\), \(b(t)\), respectively. Their removable endpoint values are

\[
\mathfrak a(0)=\mathfrak b(0)=0,
\qquad \mathfrak a(1)=\frac{\pi^2}{4},
\qquad \mathfrak b(1)=1.
\]

The following table gives exact rational expressions for \(\eta\) and its complement. Write \(D\) for the denominator in each row.

| Sector | \(D\) | \(\eta\) | \(1-\eta\) |
| --- | --- | --- | --- |
| \(XXYY\) | \((1+pqr)(1+q)\) | \((1+pq)(1+qr)/D\) | \(q(1-p)(1-r)/D\) |
| \(XYXY\) | \((1+pqr)(1+q)\) | \(q(1+p)(1+r)/D\) | \((1-pq)(1-qr)/D\) |
| \(XYYX\) | \((1+pq)(1+qr)\) | \(q(1+p)(1+r)/D\) | \((1-q)(1-pqr)/D\) |

The insertions are:

| Sector | \(A\) | \(B\) | \(S\) |
| --- | --- | --- | --- |
| \(XXYY\) | \(\mathfrak a(pq)+\mathfrak a(qr)\) | \(\mathfrak a(pqr)+\mathfrak a(q)\) | \(\mathfrak b(p)+\mathfrak b(r)\) |
| \(XYXY\) | \(\mathfrak a(p)+\mathfrak a(r)\) | \(\mathfrak a(pqr)+\mathfrak a(q)\) | \(\mathfrak b(pq)+\mathfrak b(qr)\) |
| \(XYYX\) | \(\mathfrak a(p)+\mathfrak a(r)\) | \(\mathfrak a(pq)+\mathfrak a(qr)\) | \(\mathfrak b(pqr)+\mathfrak b(q)\) |

For example, \(XYYX\) has positions \(x=(0,u+v+w)\), \(y=(u,u+v)\), after a common translation. Substituting \(k(t)=e^{-\pi|t|}/(1+e^{-2\pi|t|})\) gives its row of the tables directly. The other orders follow in the same way.

## Monotone box bound

Both \(\mathfrak a\) and \(\mathfrak b\) increase on \([0,1]\). In the distance variable \(t>0\),

\[
\frac{a'(t)}{a(t)}=\frac{2t}{\pi^2+t^2}-\tanh(t/2)<0,
\qquad
\frac{b'(t)}{b(t)}=\frac2t-\coth(t/2)<0.
\]

For the first inequality, \(\tanh x\geq x/(1+x^2)\) follows by differentiating \((1+x^2)\sinh x-x\cosh x\); its derivative is \(x\sinh x+x^2\cosh x\geq0\). Since \(\pi^2>4\), this lower bound on \(\tanh(t/2)\) is larger than \(2t/(\pi^2+t^2)\). The second inequality follows from \(\tanh x<x\).

The same argument applies after replacing \(\pi^2\) in \(\mathfrak a\) by the rational upper bound \(987/100>4\). The certificate makes that replacement and also increases \(\alpha\) to \(207/1000\). Equation (3) increases under both changes, so it is sufficient to bound this enlarged expression.

On a box \([p_-,p_+]\times[q_-,q_+]\times[r_-,r_+]\), all three insertions attain their upper bounds by evaluating their arguments at upper endpoints. The minimum of \(\eta\) is also explicit:

\[
\begin{array}{c|c}
XXYY &(p_-,q_+,r_-)\\
XYXY &(p_-,q_-,r_-)\\
XYYX &(p_-,q_-,r_-).
\end{array}
\]

To see this, \(\eta\) increases with \(p,r\) in all three sectors. It decreases with \(q\) in \(XXYY\) and increases with \(q\) in the other two. Differentiation of the displayed rational formulas gives nonnegative factors \(1-q\), \(1-qr\), or \(1-prq^2\) for the relevant signs. In \(XXYY\), one can instead differentiate \(q/[(1+q)(1+prq)]\), whose derivative has the sign of \(1-prq^2\), and use the factorized complement.

At that same minimum corner, the table supplies \(1-\eta_{\min}\) directly as a nonnegative product. Thus a rigorous box upper bound is obtained from (3) by using upper endpoints for \(1-\eta_{\min}\), \(A,B,S\), and a lower endpoint for \(\eta_{\min}\). This avoids cancellation near coincident configurations.

## Finite interval certificate

The [certificate program](tilted-link-majorant.py) implements this bound with \(50\)-decimal-digit `mpmath.iv` arithmetic. It starts from each complete unit cube and bisects any box whose outward upper bound is not yet below \(4/3\). Floating-point estimates select the next bisection direction only; they never accept a box or establish an inequality. Every accepted box is checked with outward interval arithmetic.

The bisections use exact dyadic endpoints. Exhausting the pending stack proves coverage by the recursively partitioned boxes; the program also sums their volumes as exact rational numbers and requires the result to equal one in each sector. It fails if any box remains uncertified beyond the resource or depth limit. The endpoint limits \(z=0,1\) are supplied exactly, rather than evaluating singular formulas there.

The [saved certificate](tilted-link-majorant.json) gives:

| Sector | Visited box count | Certified leaf count | Maximum depth | Exact covered volume | Smallest certified margin below \(4/3\) |
| --- | --- | --- | --- | --- | --- |
| \(XXYY\) | 5 | 3 | 2 | 1 | 0.128294569311 |
| \(XYXY\) | 13839 | 6920 | 20 | 1 | 0.000001151844 |
| \(XYYX\) | 9139 | 4570 | 20 | 1 | 0.000001105603 |

The output bounds are rounded outward using integer arithmetic on the exact dyadic interval endpoints. The certificate verifies \(\pi^2<987/100\), and verifies \(\alpha<207/1000\) using the finite positive lower bound \(\sum_{k=1}^{32}k^{-3}<\zeta(3)\). All three compactified sectors are covered, which proves (1) for every finite ordered configuration and its continuous boundary limits.

Reproduce it from the repository root with

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/tilted-link-majorant.py
```

## Row contraction

Put \(a_0=\pi^2/4\). The exact one-particle integrals are

\[
\int k(u)du=\frac12,
\qquad
\int k(u)a(2\pi u)du=\frac{a_0-1}{2}.
\]

The second follows by evaluating the zeroth and second moments of \(\operatorname{sech}^3\), or by differentiating its Fourier transform. Since \(0\leq a\leq a_0\), the convex chord bound for the exponential gives

\[
\int q_\alpha(u)du\leq
\overline q:=\frac{e^\alpha}{2}
\left[1+(e^{\alpha a_0}-1)\frac{a_0-1}{a_0}\right].
\tag{4}
\]

The right side increases with \(\alpha\) and \(a_0\geq1\). The certificate substitutes \(\alpha=207/1000\), \(a_0=987/400\), yielding the outward bounds

\[
\overline q<0.858795366882,
\qquad
\frac43\overline q^{\,2}<0.983372642904.
\]

The permanent in (1) is symmetric in the two \(x\) coordinates. Its integral over the ordered chamber equals half its integral over \(\mathbb R^2\); the latter has two factorized terms. Hence

\[
\int_{\Omega_2}\operatorname{per}[q_\alpha(x_a-y_b)]d^2x
=\left(\int q_\alpha\right)^2\leq\overline q^{\,2},
\]

independently of \(y\). This proves (2), with contraction margin greater than \(0.016627357096\). No additional Weyl factor is inserted after passing to the ordered chamber.

## Positivity and operator norm

The determinant \(\det[k(x_a-y_b)]\) is an exterior-power Gram kernel because \(\widehat k=k>0\). The hypermultiplet insertion \(a\) is also positive definite, since its Fourier transform is nonnegative. Consequently

\[
\Gamma(x,y)=\sum_{a,b}a(2\pi(x_a-y_b))
\]

is a Gram kernel of summed one-particle feature vectors. Its entrywise exponential \(e^{\alpha\Gamma(x,y)}\) is positive semidefinite by its nonnegative power series and the Schur product theorem. Multiplying by the determinant kernel preserves positivity, and the remaining root factors act by positive diagonal congruence. Thus \(T_\alpha\) is positive semidefinite.

Its symmetry makes (2) a column bound as well. Schur's test proves the \(L^2(\Omega_2)\) operator-norm estimate stated at the start. This supplies uniform control through any number of unframed rank-two links; a complete sphere inequality still uses the matched boundary or framing functional of the specific quiver.
