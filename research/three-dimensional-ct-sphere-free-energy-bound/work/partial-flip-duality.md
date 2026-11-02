# Block meson flip and its physical branch

## Family

Let \(n=ks\) flavors of compact \(U(N_c)_0\) SQCD be divided into \(k\geq2\) equal blocks. Introduce an \(s\times s\) singlet matrix \(X_a\) for each block and

\[
W_{\rm e}=\sum_{a=1}^{k}\operatorname{Tr}(X_aQ_a\widetilde Q_a).
\]

There are \(n^2/k\) flip fields. Write \(f=1/k\) for the flipped fraction and \(x=N_c/n\). The simultaneous block permutation symmetry and charge conjugation select a common elementary quark R charge \(r\) on the symmetry-preserving branch. They also set the topological mixing to zero. Then

\[
R(X_a)=2-2r.
\]

The relevant interval for genuinely negative flip contributions is

\[
\frac14\leq r<\frac12,
\qquad 1<R(X_a)\leq\frac32.
\]

The lower endpoint follows from unitarity of the surviving off-block mesons \(Q_a\widetilde Q_b\), \(a\neq b\), whose R charge is \(2r\). Equality requires checking their free-field decoupling. The flipped diagonal mesons vanish in the chiral ring and do not impose another primary-operator bound.

## Magnetic description

Applying ordinary Aharony duality and then integrating the massive \((X_a,M_{aa})\) pairs gives

\[
U(n-N_c)_0\quad\text{with}\quad n\ (q,\widetilde q),
\quad M_{ab}\ (a\neq b),\quad V_\pm,
\]

\[
W_{\rm m}=\sum_{a\neq b}\operatorname{Tr}(M_{ab}q_a\widetilde q_b)
+V_+v_-+V_-v_+.
\]

The charges are

\[
R(q)=1-r,\qquad R(M_{ab})=2r,
\]

\[
R(V_\pm)=n(1-r)-N_c+1=:R_V,
\qquad R(v_\pm)=n(r+x-1)+1=2-R_V.
\]

The electric \(X_a\) maps to the diagonal magnetic meson \(-q_a\widetilde q_a\). Thus negative elementary flip determinants are replaced by magnetic gauge composites and \((1-f)n^2\) surviving meson singlets. The deformation follows directly from the standard duality in [Aharony, hep-th/9703215](https://arxiv.org/abs/hep-th/9703215); the charge, convergence, and accidental-symmetry framework is given in [Safdi–Klebanov–Lee, arXiv:1212.4502v3](https://arxiv.org/abs/1212.4502v3), Sections 2.3–2.4.

The compact gauge global form, Weyl factors and contact phases are inherited from that duality. Block permutations are global symmetries, not an additional finite gauging: no \(k!\) or other arbitrary positive factor divides the sphere amplitude. Unit-charge fundamentals screen the electric Wilson charge lattice.

## Exact localization accounting

Define \(f_{\rm ch}(r)=-\ell(1-r)\). In the standard normalization,

\[
Z_{\rm e}^{\rm block}(r)
=e^{fn^2\ell(2r-1)}Z_{\rm SQCD}(N_c,n;r),
\]

\[
Z_{\rm e}^{\rm block}(r)
=e^{(1-f)n^2\ell(1-2r)+2\ell(1-R_V)}
Z_{\rm SQCD}(n-N_c,n;1-r).
\]

The cancellation uses \(\ell(-z)=-\ell(z)\). The same identity for squashed determinants transfers the stress response. In particular, at fixed trial \(r\), a diagonal flip contributes minus the one-chiral \(F\) and \(\tau_{RR}\) at charge \(2r\).

If the two \(V\) couplings become irrelevant and the singlets decouple, the physical magnetic trial functional is instead

\[
F_{\rm dec}(r)=F_{\rm SQCD}(n-N_c,n;1-r)
+(1-f)n^2f_{\rm ch}(2r)+\log2.
\]

The last term retains both free chirals. Their stress contribution is \(3/(4\pi^2)\). The obsolete relation \(R_V=n(1-r)-N_c+1\) must not be imposed on those free fields after decoupling.

A gauge integral evaluated at a trial charge is not by itself an independent conformal tensor factor. Consequently this rearrangement does not prove the desired bound just by identifying positive singlet terms.

## Monopole constraint and convergence

With monopole-flip couplings active, unitarity of the electric monopole singlets requires

\[
r\leq1-x+\frac1{2n}.
\]

The ordinary electric integral converges for \(R_V>0\). The ordinary magnetic integral converges for \(R(v_\pm)>0\), or

\[
r>1-x-\frac1n.
\]

Both unmodified descriptions therefore have an ordinary convergent integral only in a width-\(O(1/n)\) strip around \(r+x=1\). Outside that overlap, duality may require analytic continuation or a different physical decoupled description. A divergent magnetic integral is not a positive measure to which a localization inequality can be applied.

Since unflipped mesons require \(r\geq1/4\),

\[
x>\frac34+\frac1{2n}
\]

forces accidental-monopole treatment for every candidate in the negative-flip interval. Raw electric F maximization there is not sufficient. In the decoupled magnetic phase, the condition \(r+x>1\) by a fixed amount makes the magnetic monopole dimension extensive in \(n\); coupling it to a free \(V\) then has dimension greater than two and is irrelevant, consistently with decoupling.

The two monopoles contribute only \(O(1)\) to \(F\) when their charges remain finite in the overlap strip, but their first and second derivatives with respect to \(r\) can be \(O(n)\) and \(O(n^2)\). Dropping them before checking the F-maximization Hessian can therefore be incorrect even in a leading Veneziano calculation.

## Curvature of the magnetic branch

In the convergent magnetic negative-flip interval, \(R(q)=1-r\in(1/2,3/4]\). The gauge integral is positive. Its concavity under block axial mixing can be established directly.

For \(0<y\leq1/2\) and real \(\sigma\),

\[
\operatorname{Re}\ell''(y+i\sigma)>0.
\]

For completeness, put \(\alpha=2\pi y\), \(u=2\pi|\sigma|\). Up to the positive denominator \((\cosh u-\cos\alpha)^2\), the numerator divided by \(\pi\) is

\[
N(u)=\sin\alpha\,[u\sinh u-\cosh u+\cos\alpha]
+\alpha[1-\cos\alpha\cosh u].
\]

It obeys

\[
N(0)=(1-\cos\alpha)(\alpha-\sin\alpha)>0,
\]

\[
N'(u)=\sin\alpha\,u\cosh u-\alpha\cos\alpha\sinh u\geq0.
\]

For \(\alpha\geq\pi/2\) the derivative is manifestly nonnegative. For \(\alpha<\pi/2\), it follows from \(\tan\alpha/\alpha\geq1\geq\tanh u/u\).

Allow block charges \(r_a\), rather than varying only their common value. Magnetic quarks have charge \(1-r_a\), while \(M_{ab}\) has charge \(r_a+r_b\). The Hessian of the gauge contribution to \(F\) is the sum of a strictly negative diagonal term, by the displayed inequality, and minus a covariance matrix. It is therefore negative definite on the block axial directions. The surviving singlets add a negative semidefinite Hessian because

\[
f_{\rm ch}''(R)=-\ell''(1-R)<0
\quad(1/2\leq R<1).
\]

Thus a stationary point of the convergent, monopole-decoupled magnetic functional has the correct curvature in these directions, including relative block axial variations. This supplies a physical test that a common-charge stationary point alone would not provide in a generic flipping construction. It does not replace checks of unrelated accidental symmetries or additional operator sectors.

## Controlled endpoint

Let \(\epsilon=1-x\to0\) after taking the Veneziano limit, with fixed \(f<1\). The magnetic gauge rank is \(\epsilon n\), and the large flavor-to-rank expansion gives

\[
\frac{F_{\rm dec}}{n^2}
=(1-f)f_{\rm ch}(2r)+2\epsilon f_{\rm ch}(1-r)
+O\bigl(\epsilon^2\log(1/\epsilon)\bigr).
\]

The first term counts the surviving meson singlets. The gauge-measure corrections start at the stated subleading order. Since

\[
f_{\rm ch}'(1/2)=0,\quad f_{\rm ch}''(1/2)=-\frac{\pi^2}{2},
\quad f_{\rm ch}'(3/4)=-\frac\pi4,
\]

the physical common-charge maximum satisfies

\[
r=\frac14+\frac{\epsilon}{4\pi(1-f)}
+O\bigl(\epsilon^2\log(1/\epsilon)\bigr).
\]

Hence

\[
R_X=\frac32-\frac{\epsilon}{2\pi(1-f)}+\cdots,
\qquad R_M=\frac12+\frac{\epsilon}{2\pi(1-f)}+\cdots.
\]

This is a genuine physical negative-flip range in the electric description, under the usual large-flavor SCFT assumptions. Nevertheless, the dual surviving singlets approach free chirals and dominate the gap:

\[
\boxed{\frac{F-k_sC_T}{n^2}
=(1-f)\frac{3\zeta(3)}{4\pi^2}+O(\epsilon)>0}
\]

for sufficiently small \(\epsilon\) in the controlled expansion. Their free contribution supplies the leading term; magnetic quarks contribute \(O(\epsilon n^2)\), and vectors contribute at lower order. The magnetic monopole dimension is \(n(r-\epsilon)+1\), so the irrelevance of the \(Vv\) coupling is self-consistent near this endpoint.

At the other endpoint \(x\to0\), with fixed nonzero \(f\), the electric large-flavor expansion instead gives

\[
r=\frac34-\frac{x}{4\pi f}+O\bigl(x^2\log(1/x)\bigr),
\qquad R_X=\frac12+\frac{x}{2\pi f}+\cdots.
\]

This endpoint has no negative flip contribution and is dominated by nearly free \(X\) fields. Its leading gap is \(f n^2\,3\zeta(3)/(4\pi^2)\).

## What duality does not settle

The endpoints are controlled, but no structural argument here forces a free-dominated theory throughout the interior Veneziano interval. Off-block cubic couplings can remain interacting. For \(k=2\), exchanging the two right flavor blocks maps the off-block pattern back to the diagonal pattern, giving a useful rank-complement duality. The two monopole-flip terms are still present, so this is not an unconditional self-duality fixing the exact R charge to \(1/2\).

Indeed, at \(N_c=n/2\) the analytic partition identity gives

\[
F_{\rm block}(r)=F_{\rm block}(1-r)-2\ell\bigl(n(r-1/2)\bigr),
\qquad F_{\rm block}'(1/2)=n.
\]

The finite-rank saddle therefore cannot be inferred merely by imposing a symmetric leading-order R charge. A continuing counterexample search must use the correct convergent/decoupled branch and retain the complete stress response. The existence and gap of an interior saddle remain a separate calculation.


## Final batch synthesis

The subsequent [vectorlike charge-interval bound](vectorlike-charge-bound.md) supplies the previously missing sphere lower bound. Combined with the positive Fourier stress estimate, it proves the target on the strict-interior magnetic branch with 1/4 ≤ 1−s ≤ 1/2 and n(1−s) ≥ N. Earlier statements here leaving that middle interval unresolved describe the preceding saddle-only approach. The finite-rank convergence strip N−1 < n(1−s) < N and other infrared prescriptions remain outside the new proof. This update does not validate the explicitly unproved endpoint-optimizer scaling.
