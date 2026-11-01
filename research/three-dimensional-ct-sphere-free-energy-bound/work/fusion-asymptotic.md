# Fusion asymptotic

Status: fifth exploration batch. The four-puncture SSA inequality has a controlled thin-geometry interpretation, but its finite limit contains an endcap observable rather than an isolated stress two-point coefficient. An exact EMI calculation is given below, together with an actual classical-Einstein check of the annulus subtraction. The universal sphere bound remains unresolved; the derivations await independent review.

Sixth-batch continuation: [free-scalar-cap.md](free-scalar-cap.md) subsequently rules out the proposed sharp inequality \(e_{\rm cap}\geq k_sC_T\) in the actual free scalar. The cap observable and the asymptotic reduction below remain useful, but that suggested bridge is no longer an open proof step.

## Geometry and subtraction

Keep the geometry and the matched full-theory entropy convention of [twist-fusion.md](twist-fusion.md). Let

\[
w=R-r,\qquad \rho=\frac{R+r}{2},\qquad L=\pi\rho.
\]

The crossed region $C$ is exactly the width-$w$ tube around a lower semicircle of radius $\rho$, closed by two semicircular caps of radius $w/2$. The annulus $B$ is the corresponding closed tube of central length $2L$. The disjoint disks $A_1,A_2$ are its two endcaps completed to full disks.

The hierarchy is $\epsilon_{\rm UV}\ll w\ll\rho$: first remove the ultraviolet regulator at fixed geometry, then take $w/\rho\to0$. The exact finite SSA inequality is

\[
\mathcal X(w):=F(C)-\frac12(I_{\rm disjoint}+I_{\rm nested})\leq2F.
\]

Suppose the thin-region expansion has finite remainders

\[
F(C)=\kappa\frac{L}{w}+b_{\rm cap}+o(1),\qquad
F(B)=2\kappa\frac{L}{w}+b_{\rm ann}+o(1).
\]

Here $\kappa$ is the infinite-strip coefficient. Since $I_{\rm nested}=F(B)-2F$ and clustering gives $I_{\rm disjoint}\to0$,

\[
\boxed{
\lim_{w/\rho\to0}\mathcal X(w)=F+e_{\rm cap},\qquad
e_{\rm cap}:=b_{\rm cap}-\frac12b_{\rm ann}\leq F.
}
\]

The $1/w$ terms cancel. What survives is a finite cap contribution. The existence of these finite limits is an additional asymptotic condition; a fusion-channel change or infrared logarithm must be treated before using the formula in a general theory. The exact finite-$w$ SSA inequality does not require that condition.

Using the median radius matters when quoting individual constants. Replacing $L=\pi\rho$ by $L'=\pi R=L+\pi w/2$ shifts $b_{\rm cap}$ by $-\pi\kappa/2$ and $b_{\rm ann}$ by $-\pi\kappa$. Their combination $e_{\rm cap}$ is unchanged. Thus a different convention for the leading strip length cannot tune the finite SSA result.

## The opposite degeneration is the same limit

Set $R=1$ and $t=r/R$. The four endpoints are $(-1,-t,t,1)$. Define

\[
t_* =\left(\frac{1-\sqrt t}{1+\sqrt t}\right)^2.
\]

The real Möbius transformation

\[
f(z)=-\frac{1-\sqrt t}{1+\sqrt t}\frac{z+\sqrt t}{z-\sqrt t}
\]

preserves the upper half-plane and maps those endpoints to $(-t_*,t_*,1,-1)$, a cyclic permutation of the endpoints of the dual geometry. It exchanges the two semicircle pairings and maps $C(t)$ to the reflected crossed region $C(t_*)$, possibly using purity to replace an unbounded region by its complement. Consequently $F(C)$ and the sum of the two mutual informations are invariant under this exchange.

The dual strip aspect ratio is

\[
\frac{L_*}{w_*}=\frac{\pi(1+t)}{4\sqrt t}.
\]

Therefore the apparently different limit of two nearly tangent disks, $t\to0$, is conformally the thin capped-strip limit $t_*\to1$. When the finite remainder exists,

\[
F(C(t))=\frac{\pi\kappa}{4\sqrt t}+b_{\rm cap}+o(1),
\]

\[
I_{\rm disjoint}(t)=\frac{\pi\kappa}{2\sqrt t}+b_{\rm ann}-2F+o(1).
\]

The leading square-root singularities cancel in $\mathcal X$. This degeneration does not provide a separate route toward a round-circle perturbation.

## Why the finite part is not fixed by the Hessian

The cap has both size and deformation amplitude of order $w$. In a replica shape expansion, displacement has protected dimension two. A connected $k$-point contribution from the cap scales schematically as

\[
\underbrace{w^k}_{k\text{ line integrations}}
\underbrace{w^k}_{k\text{ displacement sources}}
\underbrace{w^{-2k}}_{k\text{-point displacement kernel}}
=O(1).
\]

Taking the replica derivative does not generate an additional power of $w$. Hence the quadratic term controlled by $C_T$ and the higher shape terms all contribute to the same finite cap constant. The scaled cap deformation has order-one amplitude; there is no small shape parameter that justifies dropping the higher correlators.

There is also no regular round-circle limit inside the four-distinct-puncture family: a round circle meets a reflection plane in at most two transverse points. Any attempted round limit must degenerate the punctures or place the entire circle in the reflection plane, simultaneously introducing a fusion limit. The thin cap is the surviving local geometry of that degeneration.

This shows precisely what additional estimate would be needed: a CFT-specific inequality $e_{\rm cap}\geq k_sC_T$ would suffice together with SSA, but it is a new finite-shape inequality, not a consequence of the known quadratic shape response. No such inequality is established here.

## Annulus check in Einstein holography

For the connected thin-annulus RT surface in classical Einstein AdS$_4$, put the boundary radial coordinate $r_{\rm radial}=\rho+wu$ and the bulk coordinate $z=wZ(u)$. Up to the overall gravitational normalization, the area functional is

\[
\mathcal A=\frac{2\pi\rho}{w}\int du\,(1+\varepsilon u)
\frac{\sqrt{1+Z'(u)^2}}{Z(u)^2},\qquad
\varepsilon=\frac w\rho.
\]

The leading strip solution $Z_0(u)$ is even. The explicit first-order term integrates to zero because it is odd in $u$, while the first-order profile variation vanishes by stationarity. With the perimeter regulator matched on both sides,

\[
F(B)=2\pi\kappa\frac\rho w+O(w/\rho),\qquad b_{\rm ann}=0.
\]

This is a direct thin-surface calculation in the stated classical branch. It does not determine the separate finite cap contribution. More generally, a local analytic expansion along a smooth tube begins with $\kappa\int ds/w$ and an even curvature term of the form $\beta w\int k^2ds$. The latter vanishes as $w/\rho$ here. An analytic term linear in the signed curvature is forbidden by exchanging the two sides of the strip. Nonanalytic or nonlocal infrared terms require separate control.

## Exact EMI cap calculation

The EMI entropy functional on a spatial plane is

\[
S_{\rm EMI}(A)=\lambda\int_{\partial A}ds\int_{\partial A}ds'
\frac{\mathbf n\cdot\mathbf n'}{|\mathbf x-\mathbf x'|^2},\qquad\lambda>0.
\]

Its normalization gives $F_{\rm disk}=2\pi^2\lambda$ and $\kappa=2\pi\lambda$. This functional is discussed in [Bueno–Casini–Lasso Andino–Moreno, 2107.12394](https://arxiv.org/abs/2107.12394), section 4. EMI is an analytic entropy model and is not a three-dimensional CFT; [Agón–Bueno–Casini, 2105.11464](https://arxiv.org/abs/2105.11464) establishes that limitation. It is used here to compute the geometric cancellation, not as an admissible theory example.

For disjoint planar regions, two applications of the divergence theorem give

\[
I_{\rm EMI}(X:Y)=8\lambda\int_Xd^2x\int_Yd^2y\,|x-y|^{-4}.
\]

Let $X,Y$ be the upper and lower parts of $B\setminus A$. The SSA gap is $I(X:Y\mid A)$. EMI has vanishing tripartite information, so this equals $I(X:Y)$ exactly. In the thin limit, only two neighborhoods of the cap disks survive. Contributions away from cap neighborhoods vanish: strip widths supply $w^2$, while the kernel decays as the fourth inverse power of separation. Rescaling each neighborhood by $w$ leaves two identical, convergent end integrals.

Scale one cap radius to one. The end regions are

\[
X_{\rm end}=\{(x,y): |x|<1,\ y>\sqrt{1-x^2}\},
\qquad Y_{\rm end}=-X_{\rm end} \text{under }y\mapsto-y.
\]

For $d=|x-x'|$ and $h=\sqrt{1-x^2}+\sqrt{1-x'^2}$, integration over the two semi-infinite vertical coordinates gives

\[
J(d,h)=\int_0^\infty\frac{v\,dv}{[d^2+(v+h)^2]^2}
=\frac1{2d^2}-\frac{h}{2d^3}\arctan\frac dh,
\]

with continuous limit $J(0,h)=1/(6h^2)$. Hence

\[
I_{\rm end}=8\lambda\int_{-1}^1dx\int_{-1}^1dx'\,J(d,h).
\]

Set $x=\cos\theta$, $x'=\cos\phi$, and then $u=(\theta+\phi)/2$, $v=(\theta-\phi)/2$. The ratio $d/h=|\tan v|$ reduces the double integral to

\[
\int_0^{\pi/2}dv\left[\left(\frac\pi2-v\right)\csc^2v-\cot v\right]
(1-v\cot v)=\frac32-\frac{\pi^2}{8}.
\]

For completeness, writing $b=\pi/2$, an antiderivative of the displayed integrand is

\[
\frac12v(b-v)\csc^2v-\left(\frac b2+v\right)\cot v-\frac{v^2}{2}.
\]

Its endpoint limits are $-3/2$ and $-\pi^2/8$. Therefore

\[
\boxed{I_{\rm end}=(12-\pi^2)\lambda>0.}
\]

The concentric-circle interaction is also elementary:

\[
I_{\rm nested}=4\pi^2\lambda\left[\frac{R^2+r^2}{R^2-r^2}-1\right]
=4\pi^2\lambda\left[\frac\rho w-1+\frac{w}{4\rho}\right].
\]

Thus $b_{\rm ann}=0$, $I_{\rm disjoint}\to0$, and the two ends give total SSA gap $2I_{\rm end}$. Using the exact finite SSA combination yields

\[
\boxed{
b_{\rm cap}=F_{\rm EMI}-I_{\rm end}=(3\pi^2-12)\lambda,
\qquad
\lim\mathcal X=(5\pi^2-12)\lambda.
}
\]

In particular $b_{\rm cap}/F_{\rm EMI}=0.8920728981\ldots$. The finite remainder is nonzero and the limiting SSA inequality is strict. If one uses the formal stress coefficient extracted from EMI shape response, $C_{T,\rm EMI}=16\lambda/\pi^2$, then $b_{\rm cap}/C_{T,\rm EMI}=10.8620012681\ldots$. That number is model-specific and is not a universal CFT coefficient.

## Global contribution and remaining gap

Retain topological terms in the full theory. Stacking a TQFT of sphere value $F_{\rm top}$ shifts

\[
F\mapsto F+F_{\rm top},\qquad
b_{\rm cap}\mapsto b_{\rm cap}+F_{\rm top},\qquad
b_{\rm ann}\mapsto b_{\rm ann}+2F_{\rm top},
\]

while leaving $\kappa$ unchanged. Consequently $e_{\rm cap}=b_{\rm cap}-b_{\rm ann}/2$ is invariant and $\lim\mathcal X$ shifts by $F_{\rm top}$, as its original definition requires. Setting $b_{\rm ann}=0$ after adding a topological factor would incorrectly discard this accounting.

The correlated separation limit therefore removes the strip divergence but does not isolate $C_T$. It leaves a finite endcap observable, with all orders of shape response potentially contributing. The remaining goal-specific task would be to bound this observable in actual CFTs or find another SSA geometry whose finite deformation becomes perturbatively small without introducing an uncontrolled fusion region. This batch does not supply the missing sharp coefficient $k_s$.

## Reproduction

The end integral and its closed form were evaluated with the companion program:

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/fusion-asymptotic.py
```

The analytic integration establishes the result; quadrature illustrates the identity.
