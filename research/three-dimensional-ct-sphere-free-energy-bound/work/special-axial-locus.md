# Special axial locus and the missing curvature

## Result

The supersymmetry-enhanced squashing loci determine a useful relation between the physical squashing response and an axial-mass curvature, but do not determine either curvature separately. At the conformal point their second-derivative identity is precisely the existing \(\mathcal N=4\) Ward relation. Consequently the protected Cauchy/character simplification alone does not close the higher-rank tail recursion in [the quiver-kernel note](quiver-kernel.md).

More precisely, if \(\mathcal F=-\log Z\) is the locally analytic free energy before taking its real part, and \(\mathcal F_0(m,\zeta)=\mathcal F(1,0;m,\zeta)\), then

\[
\boxed{\left.\mathcal F_{bb}-\mathcal F_{TT}\right|_{b=1,T=0}
=D^2\mathcal F_0,
\qquad D=m\cdot\partial_m-\zeta\cdot\partial_\zeta.}
\]

Thus a mass-dependent conditional tail Hessian still needs its transverse axial curvature \(\mathcal F_{TT}\). The Euler derivative on the right is known from the exact round determinant.

## Convention and source

Use the axial parameter \(T\) of Bullimore–Crew–Zhang, [arXiv:2010.09741v2](https://arxiv.org/abs/2010.09741v2), Section 4.4, equations (121)–(130). A hypermultiplet contributes

\[
Z_{\rm hyp}(b,T;m)=
\frac{s_b(-m+T/2+iQ/4)}{s_b(-m-T/2-iQ/4)},
\qquad Q=b+b^{-1}.
\]

In the ordinary real-mass convention for chiral determinants, the two hyper chirals have axial charge \(-1/2\), while the adjoint chiral in an \(\mathcal N=4\) vector has axial charge \(+1\).

At

\[
T_\pm(b)=\pm\frac{i}{2}(b-b^{-1}),
\]

the plus branch hyper determinant becomes \([2\cosh(\pi bm)]^{-1}\), and the minus branch exchanges \(b\) and \(b^{-1}\). The corresponding vector factor and its Cartan prefactor rescale the full measure consistently. In a standard \(\mathcal N=4\) Yang–Mills quiver without Chern–Simons terms this gives

\[
Z(b,T_+(b);m,\zeta)=Z(1,0;bm,\zeta/b),
\]

and the branch with the reciprocal rescaling. The full normalization is fixed by the same localization integral at \(b=1\); no positive sphere constant is inserted.

The supersymmetry explanation and determinant identities appear independently in Minahan–Naseer–Thull, [arXiv:2107.07151v2](https://arxiv.org/abs/2107.07151v2), Section 4 and Appendix A, equations (A.5)–(A.9). Their axial parameter has the opposite sign to the \(T\) convention used here. In particular, the Cartan adjoint determinant produces the power of \(b\) required to cancel the change of integration variables. Fixed contact phases must be treated consistently; the statements here use the parity-compatible Yang–Mills localization convention.

## Differentiating the locus

The ordinary squashed determinant is invariant under \(b\leftrightarrow b^{-1}\) at fixed \(T,m,\zeta\). Hence

\[
\mathcal F_b=\mathcal F_{bT}=0\qquad(b=1).
\]

The first derivative of the plus-branch identity, using \(T_+'(1)=i\), gives

\[
i\mathcal F_T=D\mathcal F_0,
\qquad \mathcal F_T=-iD\mathcal F_0.
\]

The second derivative uses \(T_+''(1)=-i\) and

\[
\left.\frac{d^2}{db^2}\mathcal F_0(bm,\zeta/b)\right|_{b=1}
=(D^2-D)\mathcal F_0.
\]

It follows that

\[
\mathcal F_{bb}-\mathcal F_{TT}-i\mathcal F_T
=(D^2-D)\mathcal F_0,
\]

which is the boxed relation after substituting the first derivative. The minus branch supplies the same equation, not a second independent equation for the two curvatures.

At \(m=\zeta=0\), \(D\mathcal F_0=D^2\mathcal F_0=0\). Therefore

\[
\mathcal F_{bb}=\mathcal F_{TT},\qquad
\operatorname{Re}\mathcal F_{bb}=\frac{\pi^4}{3}C_T.
\]

This is the expected equality of the axial-current and stress-multiplet responses in the chosen \(\mathcal N=4\) normalization. It leaves their common value undetermined.

## Explicit ambiguity

Even knowledge of both special-locus kernels for all masses and FI parameters does not remove the missing information. For any sufficiently regular function \(H(m,\zeta)\), consider the formal analytic change

\[
\delta\mathcal F=H(m,\zeta)
\left[T^2+\frac14(b-b^{-1})^2\right].
\]

This vanishes identically on both special loci. It preserves the full round kernel at \(b=1,T=0\), the \(b\leftrightarrow b^{-1}\) symmetry, and the first-derivative relation. It also preserves the boxed curvature difference, because

\[
\delta\mathcal F_{bb}=\delta\mathcal F_{TT}=2H.
\]

For a self-mirror tail one can choose \(H(m,\zeta)=H(\zeta,m)\), preserving that additional symmetry too. Thus the special-locus data and these Ward identities cannot reconstruct \(C_T\). This is an ambiguity among analytic generating functions, not a construction of new admissible QFTs or an allowed counterterm for the original problem.

Full off-locus Ruijsenaars/Macdonald difference equations could impose extra conditions on \(H\). The argument does not rule out such an approach; it shows that only their protected specialization or the corresponding Verma-module characters are insufficient. A transverse derivative or a bound on it remains necessary.

## What the transverse curvature contains

At zero masses and FI parameters, write the positive round integrand as \(W\). Let \(r_G\) be the total gauge rank, \(v\) denote \(\pi\) times each hypermultiplet weight, and \(u\) denote \(\pi\) times each positive root. Define

\[
S=\sum_{\rm hyp}v\tanh v-2\sum_{\alpha>0}u\coth u.
\]

Direct differentiation of the chiral determinants at \(b=1,T=0\) gives

\[
\partial_T\log W=i(S-r_G),
\qquad
\partial_T^2\log W=-\frac{\pi^2}{4}
\sum_{\rm hyp}\operatorname{sech}^2v.
\]

The term \(-ir_G\) comes from the zero weights of the adjoint chirals. Their round determinant equals one, but its axial derivative is nonzero; dropping that factor would spoil the identity.

Dilation of the positive integral gives \(\langle S\rangle=r_G\), and hence

\[
\boxed{\mathcal F_{TT}
=\operatorname{Var}(S)+\frac{\pi^2}{4}
\left\langle\sum_{\rm hyp}\operatorname{sech}^2v\right\rangle.}
\]

A second dilation identity gives

\[
\operatorname{Var}(S)=r_G+
\left\langle\sum_{\rm hyp}v^2\operatorname{sech}^2v
+2\sum_{\alpha>0}u^2\operatorname{csch}^2u\right\rangle,
\]

recovering the direct stress-insertion formula. The protected specialization has therefore not removed the difficult variance; it has expressed the same unknown response in the axial direction.

## Conditional leaf illustration

For the already solved balanced \(U(1)\) leaf, with \(\delta=m_1-m_2\),

\[
\mathcal F_0(\delta)=\log\frac{2\sinh(\pi\delta)}{\delta},
\qquad D=\delta\partial_\delta.
\]

The independently derived leaf stress kernel supplies \(\mathcal F_{bb}=\pi^2L(\delta)/2\). The relation above then yields its explicit transverse curvature

\[
\mathcal F_{TT}(\delta)=
\frac{2\pi}{3\delta}\coth(\pi\delta)
+\frac{\pi^2}{3}(\delta^2-2)\operatorname{csch}^2(\pi\delta).
\]

Its removable limit is \(\mathcal F_{TT}(0)=1/3+4\pi^2/9\). This value came from the stress-sensitive leaf calculation, not from the simplified round kernel alone. The analogous mass-dependent transverse curvature is the missing higher-rank input.
