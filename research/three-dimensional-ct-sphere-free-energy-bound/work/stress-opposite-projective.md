# Projective pole measure and finite regulator conversion

Status, 2026-11-15: the normalized pole measure of the mixed opposite-edge graph factorizes into elementary beta and uniform distributions. Its logarithmic moment is exact. This gives an explicit finite conversion from the dimensionless endpoint regulator to an independent Schwinger-scale Mellin regulator. It does not by itself identify either finite part with the full finite-coupling tetrahedron.

## Pole measure

Use the notation of [the opposite reference calculation](stress-opposite-reference.md). In the Cheng–Wu gauge \(c+d+e+f=1\), put
\[
A=(c+e)(d+f),\quad B=(c+d)(e+f),\quad
\delta=cf-de,\quad C=AB-\delta^2,
\]
\[
\Delta=ab+Aa+Bb+C.
\]
The positive period
\[
\mathcal P=\int da\,db\,dc\,dd\,de\,
a b^{-1/2}\delta^2\Delta^{-7/2}=\frac{32\pi}{45}
\tag{1}
\]
defines a probability measure after division by \(\mathcal P\). The physical vertex parameter \(t\) in the pole has an independent \(\mathrm{Beta}(5/2,5/2)\) distribution, because its residue contains \([t(1-t)]^{3/2}\).

The reference calculation integrates \(a\) first. Given \(b,c,d,e,f\),
\[
\xi=\frac{a(b+A)}{Bb+C+a(b+A)}
\sim\mathrm{Beta}(2,3/2),
\]
\[
a=\frac{Bb+C}{b+A}\frac{\xi}{1-\xi}.
\tag{2}
\]
This is a useful conditional integration variable: a source resistance \(R_t=j_t^{\mathsf T}\mathsf A^{-1}j_t\) is affine in \(\xi\).

For the cross-edge table use
\[
x=c+d,\qquad y=c+e,\qquad
\rho=\frac{c-xy}{\sqrt{x(1-x)y(1-y)}}.
\]
For positive \(\rho\), \(x\) lies in the interval
\[
x_-=\frac{\rho^2y}{1-y+\rho^2y},\qquad
x_+=\frac{y}{\rho^2(1-y)+y}.
\tag{3}
\]
The negative-\(\rho\) contribution is obtained by interchanging the two columns of the table. The \(t\)-integrated reference and mixed graph are invariant under that interchange.

Introduce
\[
u=\frac{b}{b+C/B}.
\]
After the \(a\) integral, the conditional \(u\) weight at fixed \(\rho\) is proportional to
\[
u^{-1/2}(1-u)^2(1-\rho^2u)^{-2}.
\]
The hypergeometric factor in the marginal \(\rho\) density cancels when this conditional density is restored. The normalized joint density is particularly simple:
\[
\boxed{
p(\rho,u)=\frac32
\frac{\rho\,u^{-1/2}(1-u)^2}{(1-\rho^2u)^2},
\quad 0<\rho,u<1.}
\tag{4}
\]
Thus \(u\sim\mathrm{Beta}(1/2,2)\), and, conditionally on \(u\),
\[
p(\rho^2=z\mid u)=\frac{1-u}{(1-uz)^2}.
\]
If \(v\) is uniform on \([0,1]\),
\[
\boxed{\rho^2=\frac{v}{1-u+uv}.}
\tag{5}
\]

At fixed \(\rho\), the remaining \(y\) density is proportional to
\[
\frac1{\sqrt{y(1-y)}
[\rho^2+(1-\rho^2)^2y(1-y)]}.
\]
An exact inverse map uses a uniform angle \(w\in[0,\pi]\):
\[
\theta=\operatorname{atan2}
\bigl(2\rho\sin w,(1+\rho^2)\cos w\bigr),
\qquad y=\frac{1-\cos\theta}{2}.
\tag{6}
\]
Then \(x\) is uniform on (3). Reconstruct the positive table and the remaining edge parameter by
\[
c=xy+\rho\sqrt{AB},\quad d=x-c,\quad e=y-c,\quad
f=1-x-y+c,
\]
\[
\boxed{b=A(1-\rho^2)\frac{u}{1-u}.}
\tag{7}
\]
Finally draw \(\xi\) from (2). Equations (2), (5)–(7) give an exact normalized sampling or quadrature construction for (1), without a poorly resolved generic Dirichlet tail. They are a factorization of the analytic measure, not a numerical fitted importance distribution.

## Exact logarithmic moment

The marginal \(\rho\) density is
\[
p(\rho)=\frac85\rho\,{}_2F_1(2,1/2;7/2;\rho^2).
\]
Its needed moments are
\[
\mathbb E\log\rho=\frac73-4\log2,
\]
\[
\mathbb E\log(1-\rho^2)=3-6\log2,
\]
\[
\boxed{
\mathbb E\log(1+\rho)
=\frac34+\frac{3\pi^2}{16}-3\log2.}
\tag{8}
\]
For example, the conditional cumulative distribution in (5) gives
\[
\mathbb E[\log\rho\mid u]
=\frac{1-u}{2u}\log(1-u),\qquad
\mathbb E[\log(1-\rho^2)\mid u]
=\frac{\log(1-u)}u.
\]
The remaining \(u\) averages are derivatives of beta integrals.

For the third identity in (8), the marginal cumulative distribution is
\[
F(\rho)=\frac12\left[
5-\frac3{\rho^2}
+\frac{3(1-\rho^2)^2}{\rho^3}\operatorname{atanh}\rho
\right].
\]
Integration by parts gives
\[
\mathbb E\log(1+\rho)
=\log2-\int_0^1\frac{F(\rho)}{1+\rho}\,d\rho.
\]
The integral is \(4\log2-3/4-3\pi^2/16\). Its terms at the lower endpoint must be combined before taking the limit.

The angle map (6) also gives
\[
\mathbb E[\log A\mid\rho]
=2\log\rho-4\log(1+\rho).
\]
Using (7) and
\[
\mathbb E\log u-\mathbb E\log(1-u)=-1-2\log2
\]
therefore yields
\[
\boxed{
\mathbb E_{\mathcal P}\log b
=\frac{11}{3}-4\log2-\frac{3\pi^2}{4}.}
\tag{9}
\]
For the independent vertex parameter,
\[
\mathbb E_t\log[t(1-t)]=\frac76-4\log2.
\]
Consequently the logarithmic source-mass factor \(B_t=t(1-t)/b\) obeys
\[
\boxed{
\mathbb E_{\mathcal P,t}\log B_t
=\frac{3\pi^2}{4}-\frac52
=4.902203300817018964\ldots.}
\tag{10}
\]
This expectation is in the explicitly stated cross-edge Cheng–Wu gauge. A logarithm of a homogeneous projective variable is gauge-dependent; that dependence matters in the regulator conversion.

## Independent Schwinger scale

Let \(\lambda\) be the sum of the four *physical cross-edge* Schwinger parameters. Thus \(c+d+e+f=1\) after factoring out \(\lambda\). The common-scale part of the mixed graph before continuation is
\[
\int_0^\infty d\lambda\,\lambda^{1/2}
\exp\left[-\frac{Q^2(R_t+B_t/x)}{4\lambda}\right].
\]
Keep the dimensionless endpoint regulator \(x^\eta\) independent and add a scale regulator \((\lambda/\mu^2)^{-\epsilon}\). Integrating \(\lambda\) gives
\[
\Gamma(\epsilon-3/2)
\left[\frac{Q^2(R_t+B_t/x)}4\right]^{3/2-\epsilon}
\mu^{2\epsilon}.
\tag{11}
\]
The endpoint pole is on \(\eta+\epsilon=0\), not on either coordinate separately.

Let
\[
r_x=\frac{Q^3}{180\,2^{30}\pi^6}
\]
be the endpoint residue from the reference note. Its analytic numerator has \(\epsilon\) derivative
\[
r_x\left[
\psi(-3/2)+\log\frac{4\mu^2}{Q^2}
-\mathbb E\log B_t
\right].
\]
The remaining subtracted integrand is analytic in both parameters near the origin. The finite part along the scale axis therefore differs from the endpoint-axis finite part by this derivative:
\[
\boxed{
\operatorname{FP}_{\epsilon=0}I_{LE}(0,\epsilon)
-\operatorname{FP}_{\eta=0}I_{LE}(\eta,0)
=
r_x\left[
\frac{31}{6}-\gamma_{\rm E}
-\frac{3\pi^2}{4}
+2\log\frac{\mu}{Q}
\right].}
\tag{12}
\]
The same shift applies before subtracting \(I_{LL}\), since its reference-only term has no endpoint pole and is analytic at this point.

At \(Q=\mu\), the bracket is \(-2.812752299051885158\ldots\). In the strict coefficient multiplying \(I_{\rm opp}\), the shift per mixed term is \(-0.123202838139260670\ldots\). This size is a reason to retain the distinction; it is not a physical stress correction.

If instead \(\lambda\) is defined as the sum of *all six* edge parameters, then \(B_t\) in the simplex gauge is \(B_t^{\rm cross}(1+a+b)\). The bracket in (12) acquires the further term
\[
-\mathbb E_{\mathcal P}\log(1+a+b).
\]
Thus (12) must not be reused for another Schwinger-scale convention without its projective logarithm.

The finite-coupling graph profile is a separate choice. Equation (12) supplies a complete conversion between two specified analytic regulators, not a substitute for inserting the actual \(D_u''\) and endpoint-forest weights in the tetrahedron.

## Conditional integration

At fixed \(b,c,d,e,f,t\), write
\[
z=\tfrac12-t,\quad
N_1=b+\tfrac14-zV+z^2,
\]
\[
N_0=\frac b4+\frac{1-W^2}{16}
+\frac{z(UW-V)}4+z^2B,
\]
where \(U,V,W\) are the pair-coordinate combinations in the reference note. Then
\[
\boxed{
\frac{bR_t}{t(1-t)}
=
\frac{b}{t(1-t)}
\left[
\frac{N_0}{Bb+C}(1-\xi)
+\frac{N_1}{b+A}\xi
\right].}
\tag{13}
\]
The reference source is obtained with \(z=0\). Consequently the final \(\xi\) integral can be performed deterministically with a small Gauss–Jacobi rule instead of sampled.

For the endpoint finite function
\[
\mathcal I(y)
=\int_0^1\frac{(1+yx)^{3/2}-1}{x\sqrt{1-x}}\,dx,
\]
every even derivative of positive order is positive. Since (13) is affine in \(\xi\), Gauss–Jacobi quadrature for the weight \(\xi(1-\xi)^{1/2}\) gives a lower bound on its conditional expectation. Gauss–Lobatto with both endpoints gives an upper bound. Interior Lobatto nodes use the modified weight \(\xi^2(1-\xi)^{3/2}\); divide their weights by \(\xi(1-\xi)\), and determine the two endpoint weights from total mass one and mean \(4/7\). This brackets the conditional integral without an empirical quadrature-error estimate. It does not certify the remaining outer integration.

For the reference term, the conditional power is also available exactly through a Gauss hypergeometric function. The companion [projective calculation](stress-opposite-projective.py) reproduces (8)–(12) and demonstrates the conditional brackets. No complete finite mixed coefficient or physical \(c_2\) is asserted in this note.

## Antithetic control of the finite cross integrand

The elementary endpoint function satisfies the useful global inequality
\[
\boxed{
0\leq \mathcal I(y)-\frac\pi2y^{3/2}
\leq\frac{3\pi}{2}\sqrt y,\qquad y\geq0.}
\tag{14}
\]
The lower bound follows from \((1+z)^{3/2}\geq1+z^{3/2}\). For the upper bound, write
\[
(1+z)^{3/2}-z^{3/2}-1
=\frac32\int_0^1[\sqrt{z+t}-\sqrt t]\,dt
\leq\frac32\sqrt z
\]
and use the beta integral \(\int_0^1[x(1-x)]^{-1/2}dx=\pi\).

For each fixed graph configuration, let \(Y=bR_{\rm ref}\). Positive definiteness of the graph Gaussian gives vectors \(v,w\) such that
\[
Y_t=bR_t=\|v+zw\|^2,\qquad z=\tfrac12-t,\qquad
\|v\|^2=Y,\quad \|w\|^2=b(\mathsf A^{-1})_{ss}\leq1.
\tag{15}
\]
The last inequality is the electrical-network bound on the effective resistance across the edge with conductance \(b\).

Let \(\beta=B(5/2,5/2)=3\pi/128\), \(n=t(1-t)\), and
\(f(y)=\mathcal I(y)-\pi y^{3/2}/2\). The endpoint finite cross, divided by its residue and with the exact \(2\log2\) term separated, is the pole-measure expectation of
\[
\mathcal G=
\frac1\beta\int_0^1dt\,
\left[
\frac\pi2(Y_t^{3/2}-Y^{3/2})
+n^{3/2}f(Y_t/n)
\right].
\tag{16}
\]
Pairing \(t\) with \(1-t\) makes the first term nonnegative by convexity of \(\|v\|^3\), and the second is nonnegative by (14). Thus the dimensionless endpoint finite part itself obeys
\[
\operatorname{FP}_{\eta=0}I_{LE,\eta}/r_x\geq2\log2.
\]
This statement is in the endpoint scheme, before the finite conversion (12).

The Hessian of \(\|v\|^3\) has operator norm \(6\|v\|\). Therefore its central difference is bounded by \(3z^2(\sqrt Y+|z|)\), while (14) bounds the second term using \(\sqrt{Y_t}\leq\sqrt Y+|z|\). Integrating the elementary \(t\) moments gives
\[
\boxed{0\leq\mathcal G\leq4+16\sqrt Y.}
\tag{17}
\]
At the pointwise antithetic level, before averaging over a uniform \(t\), the bound is \(0\leq\mathcal G_{\rm pair}(t)\leq8+16\sqrt Y\), since \(z^2+n=1/4\).

This explains why a uniform-\(t\) proposal with antithetic pairing avoids the unbounded \(n^{-3/2}\) weights of a direct beta proposal. In particular,
\(\mathbb E[\mathcal G_{\rm pair}^2]\leq128+512\mathbb E Y\). The latter is finite because the positive reference integral controls \(\mathbb E Y^{3/2}\). This is a finite-variance statement for the specified estimator; it does not by itself give a deterministic error enclosure for an outer quasi-Monte Carlo average or a physical stress bound.

## Logarithm of the hard marked edge

The marginal of \(x=c+d\) is simpler than the previously used marginal of \(y\). After integrating \(a,b\), the positive-correlation joint weight is proportional to
\[
\frac{\rho^2\,{}_2F_1(2,1/2;7/2;\rho^2)}
{(1-\rho^2)[y(1-y)]^{3/2}}\,dx\,dy\,d\rho
\]
on the odds-ratio domain (3). At fixed \(x,\rho\), put \(B=x(1-x)\). The \(y\) integration is
\[
\int_{y_-}^{y_+}\frac{dy}{[y(1-y)]^{3/2}}
=\frac{2(1-\rho^2)}{\rho\sqrt B}.
\]
For example, set \(\tau=\sqrt{y/(1-y)}\); its endpoints are
\(\rho\sqrt{x/(1-x)}\) and \(\sqrt{x/(1-x)}/\rho\).
The surviving density factorizes, proving
\[
\boxed{x\sim\mathrm{Beta}(1/2,1/2),\qquad x\ \text{independent of }\rho.}
\tag{18}
\]
In particular, \(\mathbb E\log B=-4\log2\).

Equation (2) can be rewritten as
\[
a=B\frac{1-\rho^2}{1-\rho^2u}\frac{\xi}{1-\xi}.
\]
The conditional map (5) gives
\[
\mathbb E[\log(1-\rho^2u)\mid u]
=1+\frac{\log(1-u)}u,
\]
so its full mean is \(4-6\log2\). Also
\[
\mathbb E\log\frac{\xi}{1-\xi}
=\psi(2)-\psi(3/2)=-1+2\log2.
\]
Combining these identities with (8) proves
\[
\boxed{\mathbb E_{\mathcal P}\log a=-2-2\log2.}
\tag{19}
\]

## Logarithm of a cross edge

The full signed-correlation measure is invariant under row and column permutations of the cross-edge table. Therefore all four cross-edge logarithms have the same mean, and this mean is one quarter of \(\mathbb E\log(cdef)\). A positive-\(\rho\) sample alone does not have equality between its diagonal and off-diagonal edge means; the product is the appropriate invariant quantity.

An elementary conditional integration gives
\[
\boxed{
\mathbb E[\log(cdef)\mid\rho]
=4\log\rho-4\log2-6\log(1+\rho)
+2\log(1-\rho)-2.}
\tag{20}
\]
Here is an explicit derivation. Set \(r=\rho\),
\[
t=\sqrt{\frac{x}{1-x}},\qquad
s=\frac1t\sqrt{\frac{y}{1-y}},
\qquad r<s<r^{-1}.
\]
The exact conditional joint density is
\[
\frac{2r}{\pi(1-r^2)}
\frac{t^2+s^{-2}}{(1+t^2)^2}\,dt\,ds.
\tag{21}
\]
With \(D=(1+t^2)(1+s^2t^2)\), the table entries are
\[
c=\frac{t^2s(t^2s+r)}D,\quad
d=\frac{t^2(1-rs)}D,\quad
e=\frac{t^2s(s-r)}D,\quad
f=\frac{1+rt^2s}D.
\]
The \(t\) integrals reduce to
\[
\int_0^\infty\frac{\log(t^2+\alpha^2)}{(1+t^2)^2}\,dt
=\frac\pi2\left[\log(1+\alpha)-\frac1{1+\alpha}\right],
\]
\[
\int_0^\infty\frac{t^2\log(t^2+\alpha^2)}{(1+t^2)^2}\,dt
=\frac\pi2\left[\log(1+\alpha)+\frac1{1+\alpha}\right].
\]
For the remaining integral put \(\ell=\sqrt r\), \(k=\sqrt s\), and define
\[
\begin{aligned}
L(k)={}&4\log k+3\log(k+\ell)+\log(k-\ell)
+3\log(1+\ell k)+\log(1-\ell k)\\
&-8\log2-8\log(1+k^2),\\
h(k)={}&2+\frac{2k}{k+\ell}
+\frac{2\ell k}{1+\ell k}-\frac{8k^2}{1+k^2}.
\end{aligned}
\]
After the \(t\) integration the expression is
\[
\frac\pi4\left[(1+s^{-2})L(k)+(1-s^{-2})h(k)\right].
\]
A primitive including \(ds=2k\,dk\) is
\[
\begin{aligned}
\mathcal F(k)={}&(k^2-k^{-2})L(k)
-2(\ell+\ell^{-1})(k-k^{-1})\\
&+(r-r^{-1})
\log\frac{(1-\ell k)(k+\ell)}
{(1+\ell k)(k-\ell)}.
\end{aligned}
\]
It can be checked directly using
\[
kL'(k)-2h(k)
=2k\ell\left[\frac1{k^2-\ell^2}
-\frac1{1-\ell^2k^2}\right].
\]
The endpoint logarithms cancel within \(\mathcal F\):
\[
\begin{aligned}
\mathcal F(\ell)
=(r-r^{-1})[&
4\log r-4\log2-6\log(1+r)\\
&+2\log(1-r)-2],\qquad
\mathcal F(1/\ell)=-\mathcal F(\ell).
\end{aligned}
\]
Multiplication by \(r/[2(1-r^2)]\) gives (20).

Averaging (20) using the already derived moments (8) now proves
\[
\boxed{
\mathbb E_{\mathcal P}\log c
=\mathbb E\log d=\mathbb E\log e=\mathbb E\log f
=\frac{11}{6}-2\log2-\frac{3\pi^2}{8}
=\frac12\mathbb E\log b.}
\tag{22}
\]
All integrations in this proof converge. No fitted or numerically inferred constant is used.

## Weighted logarithmic ledger

The edge moments needed when a matched graph profile is assigned to each of the six edges are now explicit:
\[
4\mathbb E\log c+\mathbb E\log a+\mathbb E\log b
=9-14\log2-\frac{9\pi^2}{4}.
\tag{23}
\]
For example, the combination
\[
-1-\frac{\log2}{3}-\mathbb E\log B_t
-\frac{4\mathbb E\log c+\mathbb E\log a+\mathbb E\log b}{6}
\]
simplifies exactly to
\[
\boxed{2\log2-\frac{3\pi^2}{8}.}
\tag{24}
\]
Equation (24) is an algebraic consequence of the pole measure. Using it as a physical finite offset still requires the separately derived marked and unmarked graph profiles; arbitrary reassignments of those profiles are not covered.
