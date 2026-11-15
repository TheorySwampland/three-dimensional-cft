# Thermal handlebody sewing with a finite scalar amplitude

Status: exploration, 2026-11-15. A restricted genus-one sewing family has finite absolute control by ordinary radial thermal traces. Its interface has vanishing second fundamental form, so the first-derivative seam mechanism of the round-sphere torus cut is absent. The free scalar cross amplitude is given exactly by an absolutely convergent gamma-function sum. The resulting sphere metric is nonround; no comparison with the target round-sphere free energy is established. The geometric and scalar calculations await independent review.

## Cap geometry

Let

\[
X(a,b)=S^2_{+,a}\times S^1_b,
\qquad
ds_X^2=a^2(d\theta^2+\sin^2\theta\,d\phi^2)+b^2d\psi^2,
\quad 0\leq\theta\leq\frac\pi2,
\tag{1}
\]

where both angles have period \(2\pi\). Its boundary is a flat torus with squared radii \((a^2,b^2)\), and \(K_{ab}=0\) at the equator. Take a second cap \(Y=X(b,a)\), and exchange its meridian and longitude when identifying the two boundary tori. Their induced metrics then agree. The cross gluing has topology \(S^3\); each meridian is glued to the other cap's longitude.

Both first normal derivatives vanish at the interface. The cross metric is \(C^1\), with a finite jump in its second derivatives and curvature. Its two identity doubles, by contrast, are exactly the smooth products

\[
D_X=S^2_a\times S^1_b,
\qquad D_Y=S^2_b\times S^1_a.
\tag{2}
\]

For a spin theory, choose the bounding spin structure on both torus cycles. The circle in each identity double then has the thermal, antiperiodic spin structure, so its amplitude is an ordinary positive trace rather than a supertrace. Cycle exchange preserves this choice, and the cross gluing has the unique spin structure of \(S^3\).

There is no Weyl map identifying the cross metric with the round sphere: its separating torus is totally geodesic, while a torus cannot be umbilic in the round conformal class. The construction does not take a limit of round Clifford-torus caps while discarding a finite metric cost.

## Finite absolute inequality

Write \(Z_{\rm rad}(\beta)=\operatorname{Tr}_{\mathcal H(S^2)}e^{-\beta D}\), with the unique conformal vacuum at \(D=0\). Assume the traces are finite at the two positive inverse temperatures below. The product geometries (2) give

\[
\|\Psi_X\|^2=Z_{\rm rad}(\beta),\qquad
\|\Psi_Y\|^2=Z_{\rm rad}(\beta'),
\qquad
\beta=\frac{2\pi b}{a},\quad
\beta'=\frac{2\pi a}{b}=\frac{4\pi^2}{\beta}.
\tag{3}
\]

The vacuum energy vanishes in the conformal cylinder prescription; these are full ordinary thermal traces. The cycle exchange acts unitarily between the corresponding boundary Hilbert spaces. Cauchy–Schwarz then yields

\[
\boxed{
|Z(S^3,g_{a,b})|\leq
\sqrt{Z_{\rm rad}(\beta)Z_{\rm rad}(4\pi^2/\beta)},
}
\]

\[
\boxed{
F[g_{a,b}]\geq
-\frac12\left[\log Z_{\rm rad}(\beta)
+\log Z_{\rm rad}(4\pi^2/\beta)\right].
}
\tag{4}
\]

The cap states have not been normalized to unit norm. Their actual norms are the two independently normalized traces in (3). This is an absolute amplitude inequality on a particular nonround sphere family, rather than a homogeneous equation among sphere-boundary channels.

To state (4) exclusively with smooth metrics, flatten each cap to a product collar of width \(\epsilon\), then use exactly the same modified cap in its identity and cross gluing. At every positive \(\epsilon\), Cauchy–Schwarz is exact. The local cubic and linear counterterm integrals obey

\[
C_{\rm cross}=C_X+C_Y
=\frac12(C_{D_X}+C_{D_Y}),
\tag{5}
\]

so their matched subtraction preserves the inequality. The norms converge to the smooth products (2).

Because the original first normal derivative is zero, flattening changes the metric by \(O(\epsilon^2)\), rather than \(O(\epsilon)\), over width \(\epsilon\). Its normal Fourier transform scales as \(\epsilon^3\); the high-momentum stress kernel therefore gives

\[
\int dp\,|p|^3|\delta g_\epsilon(p)|^2=O(\epsilon^2).
\tag{6}
\]

There is no logarithmic or finite quadratic collar cost of the type found in [the round-cut seam analysis](heegaard-seam.md). Under the standard local short-distance expansion of the metric functional, higher terms also vanish, and the limiting amplitude in (4) is independent of the flattening profile. This is the explicit regularity premise for a general CFT. Without invoking it, the finite-\(\epsilon\) inequality remains exact with the corresponding slightly modified norm geometries. For the free scalar, the convergent overlap calculation below supplies an independent finite-limit construction.

## Scalar Dirichlet to Neumann operator

For a conformal scalar on (1), \(R_X=2/a^2\). A boundary mode \(e^{im\phi+in\psi}\) has radial equation

\[
u''+\cot\theta\,u'
-\frac{m^2}{\sin^2\theta}u
-\left(\frac{a^2n^2}{b^2}+\frac14\right)u=0.
\tag{7}
\]

The north-pole regular solution is proportional to the Ferrers function

\[
\mathsf P_{-1/2+ian/b}^{-|m|}(\cos\theta).
\]

The outward normal derivative at the equator gives the positive Dirichlet-to-Neumann eigenvalue. Using the values of \(\mathsf P\) and its derivative at zero, [DLMF 14.5.1–14.5.2](https://dlmf.nist.gov/14.5), gives

\[
\boxed{
A_{mn}(a,b)=\frac2a
\left|\frac{\Gamma(|m|/2+3/4+ian/(2b))}
{\Gamma(|m|/2+1/4+ian/(2b))}\right|^2,
\qquad B_{mn}=A_{nm}(b,a).
}
\tag{8}
\]

The boundary conformal-curvature term proportional to \(K\) vanishes. In particular, the zero mode has a finite positive eigenvalue, so no zero-mode normalization is omitted.

For normalized real Gaussian wavefunctions with scalar kernels \(A,B>0\), the negative logarithm of their overlap is \(\tfrac14\log[(A+B)^2/(4AB)]\). Thus the entire finite scalar overlap cost is

\[
\boxed{
L(a/b)=\frac14\sum_{m,n\in\mathbb Z}
\log\frac{(A_{mn}+B_{mn})^2}{4A_{mn}B_{mn}}\geq0.
}
\tag{9}
\]

Summing over the full integer lattice counts each real mode correctly: a conjugate pair corresponds to its two real sine/cosine modes. The summand is individually nonnegative.

## Absolute convergence and sphere value

Both Dirichlet-to-Neumann operators have the same principal symbol

\[
p=\sqrt{m^2/a^2+n^2/b^2}.
\]

Their order-zero symbols vanish because the boundary is totally geodesic. Their difference is therefore \(O(p^{-1})\), their logarithmic ratio is \(O(p^{-2})\), and the summand in (9) is \(O(p^{-4})\). The two-dimensional lattice sum converges absolutely. This also follows directly from the uniform gamma-ratio asymptotic for (8).

The scalar radial trace is

\[
\log Z_{{\rm rad},s}(\beta)
=-\sum_{\ell=0}^{\infty}(2\ell+1)
\log\left(1-e^{-\beta(\ell+1/2)}\right).
\tag{10}
\]

Its conformal vacuum energy is zero. Restoring the two actual cap norms in (3), rather than assigning them unit norm, now gives the exact finite result

\[
\boxed{
F_s[g_{a,b}]
=-\frac12\left[\log Z_{{\rm rad},s}(\beta)
+\log Z_{{\rm rad},s}(4\pi^2/\beta)\right]+L(a/b).
}
\tag{11}
\]

The result is invariant under \(a\leftrightarrow b\), or \(\beta\leftrightarrow4\pi^2/\beta\), and under an overall scale change. All sums in (9)–(11) converge without a finite-part prescription. The determinant factors of the individual caps are already fixed by their thermal doubles and cancel only in the normalized overlap calculation.

At \(a=b=1\), putting \(p=\sqrt{m^2+n^2}\), the gamma ratio gives

\[
\log A_{mn}-\log B_{mn}
=\frac{m^2-n^2}{4p^4}+O(p^{-4}).
\]

Accordingly, in polar lattice coordinates,

\[
\frac14\log\frac{(A_{mn}+B_{mn})^2}{4A_{mn}B_{mn}}
=\frac{\cos^2(2\vartheta)}{256p^4}+O(p^{-6}).
\tag{12}
\]

For a square cutoff \(|m|,|n|\leq M\), the leading omitted integral is

\[
L-L_M\sim\frac{\pi/2+4/3}{512M^2}.
\tag{13}
\]

This is an asymptotic tail coefficient, not an interval remainder bound.

## Numerical illustration

The companion [program](thermal-handlebody-sewing.py) evaluates the convergent sums. At \(a=b\),

\[
\log Z_{{\rm rad},s}(2\pi)=0.0444183063772156\ldots .
\]

| Square cutoff \(M\) | \(L_M\) |
| --- | --- |
| 32 | 0.0150465329301 |
| 128 | 0.0150515582185 |
| 512 | 0.0150518801396 |

Adding the leading tail from (13), with the midpoint scale \(M+1/2\), suggests

\[
L(1)\simeq0.0150519017,
\qquad F_s[g_{1,1}]\simeq-0.0293664046.
\tag{14}
\]

These are numerical illustrations, not certified enclosures. The exact result is (11). In particular, the displayed nonround value must not be substituted for the positive round-sphere \(F_s\). The local maximum of the round metric gives no global comparison large enough to make that substitution.

Reproduce the illustration from the repository root with

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/thermal-handlebody-sewing.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/thermal-handlebody-sewing.py --ratio 0.5
```

## Remaining comparison

This family supplies an explicit absolute positive-genus amplitude controlled by the ordinary radial spectrum, together with its exact free-scalar value. It does not require fractional powers of the metric fidelity kernel, analytic replica continuation, or an unrenormalized round-torus seam.

The remaining target-specific step is a finite comparison between \(F(S^3_{\rm round})\) and \(F[g_{a,b}]\), with enough control of the accompanying thermal traces and overlap to be sharp for the free scalar. The \(TT\) Hessian fixes only the infinitesimal round response; no sign or integral bound for that finite metric change is supplied by (4). Thus the construction advances the normalization-sensitive sewing route without proving the universal sphere inequality.

## Toric conformal reduction

A further calculation isolates the conformal difference from the round sphere. Away from the shrinking circles, write a general toric metric as

\[
ds^2=d\chi^2+A(\chi)^2d\phi^2+B(\chi)^2d\psi^2.
\]

Divide by the Weyl factor \(AB\), and set

\[
dr=\frac{d\chi}{\sqrt{AB}},\qquad
u=\frac12\log(A/B).
\]

The conformal representative becomes

\[
d\widehat s^2=dr^2+e^{2u(r)}d\phi^2+e^{-2u(r)}d\psi^2.
\tag{15}
\]

Put \(v=u'\). Its orthonormal Ricci components are \((-2v^2,-v',v')\), and the scalar curvature is \(-2v^2\). The Cotton tensor vanishes precisely when

\[
\boxed{u'''=2(u')^3,\qquad (v')^2-v^4=\text{constant}.}
\tag{16}
\]

For the round metric \(A=\cos\chi\), \(B=\sin\chi\), the constant is \(-1/4\). For each equal-radius thermal cap \(A=\sin\theta\), \(B=1\), it is \(+1/4\). At the cross interface, \(v=0\), while \(v'\) jumps from \(-1/2\) to \(+1/2\) in the common orientation. Thus each cap is locally conformally flat, and the plumbing's nonconformality is concentrated in a Cotton jump at the interface. The Weyl representative (15) is used only away from the circle axes; it is not a globally smooth replacement at their degeneration.

This gives a specific alternative to comparing arbitrary metric functionals: organize a controlled interface deformation by the Cotton jump and track its finite generating functional. No inequality for that interface response has been derived.

## Continuation checkpoint

The comparison exploration was stopped at Owner's requested compute cutoff. No numerical process remains live, and no new round-sphere inequality was established. Aspect-ratio variation alone does not provide a vacuum-normalized endpoint: \(\beta\beta'=4\pi^2\), so both thermal traces cannot simultaneously be sent to their low-temperature vacuum limits. Every finite aspect ratio also retains the totally geodesic torus, hence remains outside the round conformal class.

An exploratory evaluation of the existing gamma-function sum at square cutoff \(M=512\) gave the following additional values; neither their anisotropic tails nor a limiting expansion were certified:

| \(b/a\) | Overlap cost \(L_M\), approximately | \(F_s[g_{a,b}]\), approximately |
| --- | --- | --- |
| \(1/4\) | 0.13240 | −0.39054 |
| \(1/8\) | 0.30954 | −1.70324 |
| \(1/16\) | 0.68480 | −7.20282 |
| \(1/32\) | 1.46231 | −29.83857 |

These observations suggest testing a finite limit of \((b/a)L(a/b)\), but no interchange of the anisotropic lattice sum with that limit has been justified. The next calculation can either establish such a limit with uniform gamma-ratio bounds, or specify a smooth interface interpolation using (15)–(16), retaining its full stress one-point response and its scalar benchmark. Neither a monotonicity theorem for that finite interpolation nor an analytic optimization of the aspect ratio has been obtained. The exact convergent scalar amplitude (11) remains the available absolute starting datum.
