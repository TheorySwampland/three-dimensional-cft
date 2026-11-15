# Balanced reference normalization obstruction

## Result

The proposed universal reference-volume bound

\[
\mathcal V_0:=\int_{\mathbb R^R}e^{-[S_0(\sigma)-S_0(0)]}d^R\sigma\leq1
\]

is false even for a fully balanced, connected, finite-type unitary quiver. An explicit counterexample is the linear chain of \(L=300\) gauge nodes \(U(2)\), with two fundamental hypermultiplets at each endpoint and none at the interior nodes. Every node has effective flavor number four and excess zero. With the standard reference obtained by replacing every vector \(4\sinh^2\) factor by \(4\cosh^2\),

\[
\boxed{\mathcal V_0>8\exp\!\left(\frac{1051}{5544}\right)>8.}
\tag{1}
\]

A second explicit example is an equal-rank cycle of \(80\) nodes \(U(2)\), with one fundamental at a single node:

\[
\boxed{\mathcal V_0>\exp\!\left(\frac{800}{693}\right)>1.}
\tag{2}
\]

The latter has one excess-one node and otherwise balanced nodes. The proof of both inequalities is analytic, with elementary rational bounds and no numerical rank scan or quadrature. The derivation awaits independent review.

These are counterexamples to an auxiliary absolute-normalization inequality, not to \(F\geq k_sC_T\). In particular, the full reference free energy is

\[
F_0=S_0(0)+\sum_i\log(N_i!)-\log\mathcal V_0.
\]

Thus (1) disproves the proposed strengthening \(F_0\geq S_0(0)+\sum_i\log(N_i!)\). It leaves the physical stress comparison, including the positive root energy and graph energy, intact.

The subsequent [stress-tilted transfer theorem](quiver-stress-tilt.md) proves the physical sphere bound for both rank-two families at every length. It retains the root repulsion in the transfer kernel, so the auxiliary obstruction above remains valid without preventing that completion.

## Rank-two link and separated interval

Use the exact reference kernel from [the positive-kernel construction](quiver-reference.md),

\[
R_2(x,y)=4\cosh\pi(x_1-x_2)\cosh\pi(y_1-y_2)
\prod_{a,b=1}^2k(x_a-y_b),
\qquad k(t)=\frac1{2\cosh\pi t}.
\]

Restrict one coordinate of each configuration to

\[
I_-=[-5/2,-1/2],\qquad I_+=[1/2,5/2].
\]

On the ordered assignment \(x_1,y_1\in I_-\), \(x_2,y_2\in I_+\), all cross-interval distances are at least one. Dividing out the matched one-particle factors gives the exact identity

\[
\frac{R_2(x,y)}{k(x_1-y_1)k(x_2-y_2)}
=\frac{\cosh\pi(x_2-x_1)\cosh\pi(y_2-y_1)}
{\cosh\pi(y_2-x_1)\cosh\pi(x_2-y_1)}.
\]

All four arguments displayed on the right are positive. The leading exponentials cancel because the sums of the two numerator and denominator distances agree. Writing \(\cosh u=e^u(1+e^{-2u})/2\) therefore gives

\[
\boxed{R_2(x,y)\geq c\,k(x_1-y_1)k(x_2-y_2),
\qquad c=(1+e^{-2\pi})^{-2}>\frac{99}{100}.}
\tag{3}
\]

For the last inequality, \(\pi>3\) and \(e>5/2\) imply \(e^{2\pi}>200\); then \((200/201)^2>99/100\). Both coordinate assignments at a node have the same integrand because \(R_2\) is symmetric. The disjoint interval restriction consequently supplies a factor \(2^L\) when there are \(L\) integrated gauge nodes.

## Restricted one-particle operator

Let \(K_I\) be the integral operator with kernel \(k(u-v)\) on \(I=[-1,1]\), with Lebesgue measure. It is positive and trace class: \(k\) has nonnegative Fourier transform, and its restriction is a continuous positive kernel on a compact interval. For the constant vector, define its Rayleigh quotient

\[
\lambda_R=\frac{\langle1,K_I1\rangle}{\langle1,1\rangle}
=\int_{-2}^{2}\left(1-\frac{|t|}{2}\right)k(t)dt.
\]

Extending the last integrand outside \([-2,2]\) only adds negative values. Hence

\[
\lambda_R\geq\int_{\mathbb R}\left(1-\frac{|t|}{2}\right)k(t)dt
=\frac12-\frac{G}{\pi^2}>\frac25,
\tag{4}
\]

where

\[
G=\sum_{n=0}^\infty\frac{(-1)^n}{(2n+1)^2}
\]

is Catalan's constant. The moment used in (4) is \(\int|t|k(t)dt=2G/\pi^2\), obtained by integrating the exponential series for \(\operatorname{sech}\). For a purely rational bound, the alternating series gives \(G<1-1/9+1/25<19/20\), while \(\pi^2>19/2\).

For every integer \(m\geq1\), positivity and the spectral theorem give

\[
\boxed{\langle1,K_I^m1\rangle\geq2\lambda_R^m.}
\tag{5}
\]

Indeed, divide by \(\|1\|_2^2=2\) to obtain a probability spectral measure and apply Jensen to \(t^m\). Also the largest eigenvalue is at least \(\lambda_R\), so for every integer \(m\geq2\),

\[
\boxed{\operatorname{Tr}K_I^m\geq\lambda_R^m.}
\tag{6}
\]

The trace and matrix element are exactly the closed-chain and open-chain integrals of the restricted kernel. Translation identifies the restrictions to \(I_-\) and \(I_+\) with \(K_I\).

Combining (3) and (4), put

\[
\boxed{b:=8c\lambda_R^2>\frac{792}{625}>1,
\qquad \log b>\frac{167}{792}.}
\tag{7}
\]

The logarithmic bound uses \(\log z\geq(z-1)/z\) for \(z>1\).

## Fully balanced linear chain

Take a chain of \(L\) rank-two gauge nodes, with two fundamentals at each endpoint. There are \(4(L-1)+8=4L+4\) hypermultiplet weights, \(G=4L\), and \(R=2L\), so

\[
s_0:=S_0(0)=(2L+4)\log2.
\]

Introduce a fixed configuration \(x^{(0)}=(0,0)\) and close the chain through it, setting \(x^{(L+1)}=x^{(0)}\). The reference density, without Weyl factors, is exactly

\[
\boxed{e^{-S_0}=\frac14\prod_{i=0}^{L}R_2(x^{(i)},x^{(i+1)}).}
\tag{8}
\]

Every gauge node appears at two link endpoints and supplies its required \(4\cosh^2\) root factor. The two links incident to the fixed node give the two fundamental determinants at each chain endpoint. The fixed node itself contributes the extra factor \(\Delta_c(0)^2=4\), which explains the explicit division in (8).

Consequently,

\[
\mathcal V_0=2^{2L+2}\int_{\mathbb R^{2L}}
\prod_{i=0}^{L}R_2(x^{(i)},x^{(i+1)})\prod_{i=1}^Ld^2x^{(i)}.
\tag{9}
\]

Restrict every gauge configuration to one particle in each of \(I_-\) and \(I_+\). At either fixed-node endpoint,

\[
R_2(0,x)=4\cosh\pi(x_1-x_2)k(x_1)^2k(x_2)^2
\geq4k(5/2)^4.
\]

Use (3) on the \(L-1\) internal links. The two particle paths then factorize into open restricted-kernel chains. Equations (5) and (9), including the \(2^L\) label assignments, give

\[
\begin{aligned}
\mathcal V_0
&\geq2^{2L+2}\,2^L\,[4k(5/2)^4]^2
c^{L-1}[2\lambda_R^{L-1}]^2\\
&=2^{11}k(5/2)^8\,b^{L-1}.
\end{aligned}
\tag{10}
\]

Since \(k(5/2)>e^{-5\pi/2}/2\),

\[
\mathcal V_0>8e^{-20\pi}b^{L-1}.
\]

At \(L=300\), use \(\pi<22/7\) and (7):

\[
-20\pi+299\log b
> -\frac{440}{7}+299\frac{167}{792}
=\frac{1051}{5544}>0.
\]

This proves (1). All nodes in this finite \(A_{300}\) graph are balanced, and its endpoint fundamentals anchor the common gauge direction. The reference is finite, as follows either from the existing anchored-graph reference bound or from [the propagation estimate](quiver-reference-propagation.md) together with the integrable fixed-node endpoint kernel. No removal of a central gauge factor is involved.

## One-anchor affine cycle

For the second example, take an ordinary cycle of \(L\geq3\) rank-two nodes and one fundamental at a single node. The reference density is

\[
e^{-S_0}=\prod_{i=1}^L R_2(x^{(i)},x^{(i+1)})
k(x_1^{(1)})k(x_2^{(1)}),
\qquad x^{(L+1)}=x^{(1)},
\]

with \(s_0=2(L+1)\log2\). On the same separated intervals, the anchor determinant is at least \(k(5/2)^2\). Equations (3) and (6) therefore yield

\[
\begin{aligned}
\mathcal V_0
&\geq2^{2L+2}\,2^L c^L k(5/2)^2
[\operatorname{Tr}K_I^L]^2\\
&\geq4k(5/2)^2b^L>e^{-5\pi}b^L.
\end{aligned}
\]

At \(L=80\),

\[
-5\pi+80\log b
> -\frac{110}{7}+80\frac{167}{792}
=\frac{800}{693}>0,
\]

which proves (2). The reference convergence of this one-anchor cycle is already guaranteed by the propagation estimate.

## Exact four-node example

A small fully balanced example has \(\mathcal V_0<1\), so a low-rank success alone does not supply the disputed general normalization. Take the \(D_4\) star with central rank two, three rank-one leaves, and one central fundamental. Let \(d\) be the difference of the two central eigenvalues. Each leaf integrates to

\[
I(d)=\int_{\mathbb R}k(x-y_1)k(x-y_2)dx
=\frac{d}{2\sinh\pi d}.
\]

Integrating the central mean coordinate against the central fundamental pair supplies a fourth copy of \(I(d)\). With the central Weyl factor \(1/2\),

\[
Z_0=\frac18\int_{\mathbb R}
\frac{d^4\cosh^2\pi d}{\sinh^4\pi d}\,dd
=\frac1{12\pi^3}+\frac1{360\pi}.
\]

For the last equality, use \(\cosh^2u\,\operatorname{csch}^4u=\operatorname{csch}^4u+\operatorname{csch}^2u\) and

\[
\int_0^\infty u^4\operatorname{csch}^2u\,du=\frac{\pi^4}{30},
\qquad
\int_0^\infty u^4\operatorname{csch}^4u\,du
=\frac{\pi^2}{3}-\frac{\pi^4}{45}.
\]

These follow by integrating the positive exponential series for the two kernels. Here \(s_0=6\log2\), and hence

\[
\mathcal V_0=128Z_0
=\frac{32}{3\pi^3}+\frac{16}{45\pi}
=0.457193215708\ldots<1.
\]

The exact value is a finite normalization check, not an ingredient in the counterexample proof.

## Consequence for the proof route

The finite lower bounds (10) and their cycle counterpart retain the multiplicity of assigning separated eigenvalues to particle labels at every unframed node. Their factors grow exponentially with the graph length, while the endpoint or anchor restriction incurs a fixed cost. This is a proved lower-bound mechanism; no asymptotic equality for the reference partition function is assumed.

The Weyl factors cancel these label multiplicities in the physical partition function. The proposed volume inequality effectively asks for an additional full \(\prod_iN_i!\) suppression after the root repulsion has been removed, and (1) shows that this suppression is unavailable in general. A proof covering these balanced boundary classes must retain more of the root interaction or positive graph energy, or use a different absolute reference estimate. The counterexample supplies no negative value of the physical target slack.
