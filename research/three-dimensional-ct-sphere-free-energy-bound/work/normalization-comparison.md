# Gaussian comparison for the sphere gap

Status: exploration, 2026-11-15. There is a positive comparison, sharp at the free scalar, for arbitrary-strength even convex homogeneous scalar interactions at every finite spherical mode cutoff. It uses the actual Berger metric response, the absolute Gaussian determinant, relative entropy, and the Gaussian strong B-theorem. Its positive decomposition is given in (16). The interacting continuum CFT conclusion is not established: explicit first-order critical counterterms already destroy the convexity premise. This identifies a concrete renormalization problem for a new proof mechanism, rather than another normalized modular-response bound. The derivation awaits independent review.

## Absolute comparison

The interaction interpolation in [the Fermi-gas bound](fermi-gas-bound.md) has an exact information-theoretic version. Let \(\gamma\) be a normalized reference measure, put

\[
f=-\log\mathbb E_\gamma e^{-V},
\qquad d\mu=e^{f-V}d\gamma.
\]

Then

\[
\boxed{f=\mathbb E_\mu V+D_{\rm KL}(\mu\Vert\gamma).}
\tag{1}
\]

If the full partition function is \(Z=Z_0\mathbb E_\gamma e^{-V}\), this is an absolute free-energy difference \(F-F_0=f\). The fixed \(Z_0\) must be retained. Equation (1) contains the concavity lower bound \(f\geq\mathbb E_\mu V\), and keeps its positive remainder.

The algebraic quantum version is also exact. For genuine trace-class Gibbs operators on a common Hilbert space,

\[
\rho=\frac{e^{-(K_0+V)}}{Z},\qquad
\rho_0=\frac{e^{-K_0}}{Z_0},
\qquad
F-F_0=\operatorname{Tr}(\rho V)+D(\rho\Vert\rho_0).
\tag{2}
\]

No commutativity is required. Using (2) for this research problem would require the displayed traces to equal the full sphere amplitudes. An ordinary radial thermal trace or a normalized ball density matrix does not supply that identification. The scalar construction below instead works directly with a regulated sphere path integral and its Gaussian determinant.

## Metric gap functional

Use the Berger family

\[
ds_q^2=\frac14(\sigma_1^2+\sigma_2^2+q\sigma_3^2),
\qquad q=1\ \text{at the round sphere}.
\tag{3}
\]

For a conformal theory in the target normalization,

\[
F'(1)=0,\qquad F''(1)=-\frac{\pi^4}{3}C_T.
\tag{4}
\]

This follows from the supplied [squashed-sphere source](../input/arxiv-2606.30716v1/source/CFTonM3.tex), section 2.1, converting its Hopf parameter by \(q=(1+\alpha)^{-1}\). The vanishing first derivative makes the Hessian invariant under this parameter conversion.

Define

\[
\eta=\frac{3k_s}{\pi^4}
=0.206880202068988\ldots,
\qquad
\mathcal G[F]=F(1)+\eta F''(1).
\tag{5}
\]

At a conformally renormalized fixed point, \(\mathcal G[F]=F-k_sC_T\). At a finite cutoff it is only the indicated metric functional; equation (4) is not asserted for the cutoff theory. A real free scalar has \(\mathcal G[F_s]=0\) after conformal renormalization.

## Gaussian mode transport

Take \(N\) real conformally coupled scalar fields with an interaction

\[
\int_{S^3_q}d\mathrm{vol}_q\,P(\phi_1,\ldots,\phi_N),
\tag{6}
\]

where \(P\) is nonnegative, even, convex and homogeneous of degree \(p>0\). Positive multiples of \((\phi_i\phi_i)^{p/2}\) are examples for even integers \(p\geq2\). The same argument permits any convex homogeneous interaction in the finite coefficient space with the metric transformation below. It does not cover a mixture of distinct degrees by simply replacing \(p\) with their maximum.

The geometric data are

\[
d\mathrm{vol}_q=\sqrt q\,d\mathrm{vol}_1,
\qquad R(q)=2(4-q),
\]

\[
\lambda_{nz}(q)=n(n+2)+(q^{-1}-1)z^2+\frac{4-q}{4},
\quad z=-n,-n+2,\ldots,n,
\tag{7}
\]

for the conformal Laplacian. Each \(z\) has multiplicity \(n+1\). A real basis may be chosen by pairing conjugate modes. The basis functions are independent of \(q\), apart from the factor \(q^{-1/4}\) needed for their \(L^2(g_q)\) normalization. At the round point,

\[
\lambda_i:=\lambda_{n_i z_i}(1)=(n_i+1)^2-\frac14>0.
\]

Keep finitely many complete round multiplets. Equivalently, choose a conformal-Laplacian spectral cutoff between adjacent round eigenvalues and differentiate in a sufficiently small neighborhood of \(q=1\), before any eigenvalue crosses it. This gives the same fixed finite set for the derivatives used here.

Flatten the Gaussian kinetic term to standard independent real coordinates \(x_i\). With all free determinants and measure factors retained in \(Z_{0,\Lambda}(q)\), the ratio has the exact form

\[
Z_\Lambda(q)=Z_{0,\Lambda}(q)e^{-f_\Lambda(q)},
\qquad
f_\Lambda(q)=\Phi_\Lambda(\boldsymbol s(q)),
\]

\[
\Phi_\Lambda(\boldsymbol s)
=-\log\mathbb E_\gamma e^{-V(e^{\operatorname{diag}(\boldsymbol s)}x)},
\qquad
s_i(q)=\frac12\log\frac{\lambda_i}{\lambda_i(q)}
+\left(\frac1{2p}-\frac14\right)\log q.
\tag{8}
\]

Here \(V\) is the round interaction, including its coupling, and \(\gamma\) is the normalized standard Gaussian in all retained real modes. The last term in \(s_i\) absorbs the factor \(q^{1/2-p/4}\) from (6); homogeneity is essential. No independent sphere normalization has been introduced.

## Convexity input

The Gaussian strong B-theorem of [Cordero-Erausquin–Fradelizi–Maurey, JFA 214 (2004), theorem 1](https://perso.math.u-pem.fr/fradelizi.matthieu/pdf/Bconjecture.pdf) states that, for a centrally symmetric convex set \(K\), its Gaussian measure after independent coordinate dilations is log-concave in the logarithmic dilation parameters. It implies the functional form needed here:

\[
\boxed{\nabla_{\boldsymbol s}^{2}\Phi_\Lambda\succeq0.}
\tag{9}
\]

For completeness, the passage to a convex potential is constructive. In \(\mathbb R^{d+m}\), take the centrally symmetric convex set

\[
K_{m,\epsilon}=\{(x,y):V(x)/m+|y|/\epsilon\leq1\}.
\]

Apply the set theorem while dilating the \(x\) coordinates and leaving \(y\) fixed. Divide by the Gaussian density at zero in \(\mathbb R^m\) times \(\operatorname{Vol}(B_m)\epsilon^m\), then let \(\epsilon\to0\). The resulting integral is

\[
\mathbb E_\gamma\left(1-\frac{V(e^{-\boldsymbol s}x)}m\right)_+^m,
\]

and remains log-concave in \(\boldsymbol s\). Dominated convergence as \(m\to\infty\) yields \(\mathbb E_\gamma e^{-V(e^{-\boldsymbol s}x)}\). Reversing \(\boldsymbol s\) and taking minus its logarithm proves (9). Unbounded convex sets are obtained by the usual increasing bounded approximation.

Let \(\mu\) denote the interacting measure at \(\boldsymbol s=0\), and put \(\Phi_i=\partial_{s_i}\Phi|_0\). Gaussian integration by parts gives

\[
\Phi_i=\mathbb E_\mu[x_i\partial_iV]
=1-\mathbb E_\mu x_i^2\geq0.
\tag{10}
\]

The final inequality follows from the Brascamp–Lieb covariance inequality: the total potential \(|x|^2/2+V\) has Hessian at least the identity, and evenness sets the mean to zero. Euler's homogeneous-function identity also gives

\[
\sum_i\Phi_i=p\mathbb E_\mu V.
\tag{11}
\]

All these statements are at a finite positive integral, where the required moments exist. Smooth convex potentials suffice; approximation handles the standard nonsmooth convex version.

## Positive decomposition

Set

\[
r_i=\frac{z_i^2}{\lambda_i},\qquad
d_i=\frac1{4\lambda_i},\qquad
w_i=\frac12(r_i+d_i-1)^2+d_i\geq0.
\tag{12}
\]

Differentiating (8) and using \(\lambda_i'(1)=-z_i^2-1/4\), \(\lambda_i''(1)=2z_i^2\), gives

\[
s_i''(1)=\frac12(r_i+d_i)^2-r_i+\frac14-\frac1{2p}
=w_i-\frac{p+2}{4p}.
\tag{13}
\]

The chain rule, (9), (10), and (11) then imply

\[
f_\Lambda''(1)
=\boldsymbol s'{}^{T}(\nabla^2\Phi_\Lambda)\boldsymbol s'
+\sum_iw_i\Phi_i-\frac{p+2}{4}\mathbb E_\mu V
\geq-\frac{p+2}{4}\mathbb E_\mu V.
\tag{14}
\]

Equation (1), applied at \(q=1\), reads

\[
f_\Lambda(1)=D_{\rm KL}(\mu\Vert\gamma)+\mathbb E_\mu V.
\tag{15}
\]

Combining them gives the exact decomposition

\[
\boxed{
\begin{aligned}
\mathcal G[F_\Lambda]-\mathcal G[F_{0,\Lambda}]
={}&D_{\rm KL}(\mu\Vert\gamma)
+\left(1-\frac{\eta(p+2)}4\right)\mathbb E_\mu V\\
&+\eta\,\boldsymbol s'{}^{T}(\nabla^2\Phi_\Lambda)\boldsymbol s'
+\eta\sum_iw_i\Phi_i.
\end{aligned}}
\tag{16}
\]

Every term is nonnegative if \(p\leq4/\eta-2=17.3348612385\ldots\). In particular, for the classically marginal sextic interaction,

\[
\boxed{
\mathcal G[F_\Lambda]-\mathcal G[F_{0,\Lambda}]
\geq D_{\rm KL}(\mu\Vert\gamma)
+0.586239595862\ldots\,\mathbb E_\mu V\geq0.
}
\tag{17}
\]

The displayed coefficient is \(1-2\eta\); no perturbative expansion in the coupling or limit in the number of field components was used. At \(V=0\), all four terms in (16) vanish. Thus the comparison has the exact free-scalar equality required by the target, unlike a generic positive entropy inequality with unavoidable scalar slack.

This is a theorem about regulated positive scalar integrals with the stated action and actual Berger transport. Its constants are uniform in the number of retained modes. It is not a theorem that their interacting critical continuum limit obeys the same inequality after renormalization.

## Explicit critical counterterm

The transfer issue occurs already for one scalar at first order in a sextic coupling. If \(C_\Lambda\) denotes the Gaussian tadpole subtraction, the Wick polynomial is

\[
:\!\phi^6\!:\,_{C_\Lambda}
=\phi^6-15C_\Lambda\phi^4+45C_\Lambda^2\phi^2-15C_\Lambda^3.
\tag{18}
\]

The lower-degree terms remove tadpoles and tune the relevant scalar channels; they cannot be omitted from the critical theory. For positive \(g\), the second derivative of \(g:\!\phi^6\!:\,_{C_\Lambda}\) is

\[
30g(\phi^4-6C_\Lambda\phi^2+3C_\Lambda^2),
\tag{19}
\]

which is negative at \(\phi^2=3C_\Lambda\). Its minimum value is

\[
\min_\phi g:\!\phi^6\!:\,_{C_\Lambda}
=-g(40+20\sqrt{10})C_\Lambda^3.
\tag{20}
\]

Adding a constant to make this potential nonnegative would change the absolute partition function and would not repair its nonconvexity. The added constant is of the same ultraviolet order as a sphere vacuum counterterm.

The scale is explicit in the round-mode reference. Keeping \(n=0,\ldots,M-1\), homogeneity of the round sphere and a telescoping sum give

\[
\begin{aligned}
C_\Lambda=\langle\phi(x)^2\rangle_\gamma
&=\frac1{2\pi^2}\sum_{k=1}^{M}\frac{k^2}{k^2-1/4}\\
&=\frac1{2\pi^2}\left(M+\frac12-\frac1{4M+2}\right)
=\frac{\Lambda}{2\pi^2}-\frac1{8\pi^2\Lambda},
\qquad\Lambda=M+\frac12.
\end{aligned}
\tag{21}
\]

Its conformal finite part vanishes, but the quartic, mass and vacuum subtractions in (18) remain essential. Using only the divergent local part of (21), rather than its full regulated value, does not remove the nonconvexity in (19). Away from the round sphere, the counterterm prescription must be local and fixed covariantly; replacing it silently by the full squashed-sphere coincident Green function would be a different, generally nonlocal prescription.

The analogous issue for a quartic interaction is already visible in \(:\!\phi^4\!:\,_{C}=\phi^4-6C\phi^2+3C^2\), whose Hessian is negative for \(\phi^2<C\). Thus the problem is not confined to the possible Pisarski branch or to a high-order correction.

## Renormalized transfer criterion

Suppose first that the interaction itself remains in the convex homogeneous class and that only source-dependent local terms \(C_\Lambda(q)\) have to be added to \(F_\Lambda(q)\). Relative to the free reference, put

\[
\mathcal C_\Lambda
=\Delta C_\Lambda(1)+\eta\Delta C_\Lambda''(1).
\tag{22}
\]

Then the renormalized target gap is controlled by the limit of the right side of (16) plus \(\mathcal C_\Lambda\), provided that the full matched metric derivatives converge to (4). Positivity of the separate raw terms does not imply positivity after this subtraction.

For example, the two relevant geometric power divergences do not drop out of \(\mathcal G\). In the convention (3),

\[
\mathcal G[\operatorname{Vol}(S^3_q)]
=2\pi^2(1-\eta/4),
\]

\[
\mathcal G\left[\int_{S^3_q}R\,d\mathrm{vol}_q\right]
=12\pi^2(1-7\eta/12),
\tag{23}
\]

and both coefficients are positive. Their counterterm coefficients need not be. Field-dependent critical counterterms such as (18) are a further issue: they change the probability measure and invalidate (9)–(11), so they cannot be accounted for by \(\mathcal C_\Lambda\) alone.

The concrete next target is therefore a renormalization-stable extension of the functional B comparison to the required Wick-ordered critical potential, with the fixed local vacuum and curvature subtractions retained. Such a result would give a normalization-sensitive inequality with exact scalar saturation and an explicit stress-response coefficient. Equation (16) supplies a nonperturbative positive starting point; equations (18)–(23) specify the physical terms that a successful extension must control. No positivity is assigned to a subtracted KL finite part on its own, and no universal CFT conclusion is obtained here.

The subsequent [continuum repair analysis](renormalized-comparison.md) rules out a direct Wick-ordered B-convexity statement, an uncorrected covariance optimization, and positivity of the usual counterterm-filtered Berger gap. It identifies the missing optimization susceptibility explicitly and gives a continuum massive-scalar counterexample to the proposed RG interpolant. A successful extension must therefore change or strengthen those proof steps; it cannot simply retain their original signs after subtraction.
