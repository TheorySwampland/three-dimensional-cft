# Critical-vector stress correction at the next order

Status, 2026-11-01: partial analytic reduction, not a determination of the coefficient or a bound on it. This batch stopped at Owner's quota instruction. No finite-rank counterexample follows. The new result is an explicitly normalized two-loop auxiliary-field functional and an algebraic reduction of its prism term containing a computable sextic contribution. Its remaining term and regulator matching are unresolved. A parallel bootstrap calculation identifies a concrete missing higher-twist contribution in [stress-bootstrap.md](stress-bootstrap.md).

After Owner resumed the task, the [prism continuation](stress-prism-continuation.md) reduced the remaining first-variation sewing to an explicit convergent momentum integral, with negative contribution approximately \(-0.0049\), and evaluated a finite auxiliary self-energy. The full prism matching and the complete \(c_2\) remain unresolved; the continuation records the current distinction between the finite term and the conditional full-prism sign.

## Target and normalization

Write

\[
\frac{C_T}{NC_{T,s}}=1-\frac{40}{9\pi^2N}+\frac{c_2}{N^2}+O(N^{-3}),
\qquad C_{T,s}=\frac3{32\pi^2}.
\]

The already established sphere coefficient gives a nonnegative next-order coefficient of the gap precisely if

\[
c_2\le\frac4{9\pi^2F_s}=0.705746995098265908625336\ldots.
\]

The coefficient \(c_2\) is distinct from the still uncontrolled finite-\(N\) remainder. The leading stress correction is from [Diab et al., arXiv:1601.07198v2](https://arxiv.org/html/1601.07198v2), and the sphere coefficient is from [Fraser-Taliente, arXiv:2507.16896v2](https://arxiv.org/html/2507.16896v2). Neither source computes \(c_2\).

Choose momentum \(p=(0,0,p_3)\), and a metric perturbation \(g_{12}=g_{21}=h\). The scalar improvement has zero \(12\) vertex at this momentum. In the Fourier convention \(\int_k=\int d^3k/(2\pi)^3\), the free bubble is

\[
\langle T_{12}(p)T_{12}(-p)\rangle_s
=2\int_k\frac{k_1^2k_2^2}{k^2(k+p)^2}
=\frac{|p|^3}{512}.
\]

For example, Feynman parametrization reduces its coefficient to \(2B(5/2,5/2)/(24\pi)=1/512\). Thus the general tensor normalization is

\[
\langle T_{\mu\nu}(p)T_{\rho\sigma}(-p)\rangle
=\frac{\pi^2 C_T}{24}|p|^3\Pi_{\mu\nu,\rho\sigma}(p)
\]

modulo contact terms, with \(\Pi_{12,12}=1/2\). For a contribution \(X[g]\) to \(F=-\log Z\), define the linear extraction operation

\[
\mathcal C[X]=-
\frac{512}{|p|^3}
\left[\frac{\delta^2X}{\delta h(p)\delta h(-p)}\right]_{|p|^3}.
\tag{1}
\]

The overall momentum-conserving delta function is stripped. The bracket retains the nonlocal \(|p|^3\) coefficient after the local terms are removed; it is not an instruction to discard subdivergences. This gives \(\mathcal C[F_s[g]]=1\). If \(F=NF_s+F_1+F_2/N+\cdots\), then \(c_2=\mathcal C[F_2]\), with no further flavor factor.

## Auxiliary-field functional

Start with the local scalar theory

\[
S=\frac12\int_g\phi_iL_g\phi_i
+\frac{u}{4N}\int_g(\phi_i\phi_i)^2,
\qquad L_g=-\nabla_g^2+\frac18R_g+r.
\]

The Hubbard–Stratonovich representation uses a real integration variable \(s\) and the quadratic operator \(L_g+is/\sqrt N\), together with \(s^2/(4u)\). After integrating all \(N\) real scalar flavors, and expanding about the critical saddle,

\[
S_{\rm eff}=\frac N2\operatorname{Tr}\log L_g
+\frac12sHs
-\frac{i}{6\sqrt N}\operatorname{Tr}(Gs)^3
-\frac1{8N}\operatorname{Tr}(Gs)^4+\cdots,
\]

where \(G=L_g^{-1}\) and

\[
H(x,y)=\frac12G(x,y)^2+\frac1{2u}\delta_g(x,y),
\qquad D=H^{-1}.
\]

All traces here are spatial. The only flavor trace was the displayed factor \(N\). The factors of \(i\) specify the auxiliary contour convention; they are important for the cubic-squared sign. At the massless flat fixed point,

\[
G(x,y)=\frac1{4\pi|x-y|},\qquad
H(p)=\frac1{16|p|},\qquad D(p)=16|p|.
\tag{2}
\]

At finite \(u\), \(D(p)=16u|p|/(u+8|p|)\). This can be used before the infrared limit in a regulated computation based on the local theory.

The Gaussian cumulant formula gives the following complete list of connected two-loop auxiliary vacuum contractions:

\[
F_2=-\frac14Q_{\rm a}-\frac18Q_{\rm x}
+\frac1{12}P+\frac18B+F_{2,\rm ct}.
\tag{3}
\]

Here all variables are integrated using the metric measure, and

\[
\begin{aligned}
Q_{\rm a}&=\int_{1234}G_{12}G_{23}G_{34}G_{41}D_{12}D_{34},\\
Q_{\rm x}&=\int_{1234}G_{12}G_{23}G_{34}G_{41}D_{13}D_{24},\\
P&=\int_{1\ldots6}G_{12}G_{23}G_{31}D_{14}D_{25}D_{36}G_{45}G_{56}G_{64},\\
B&=\int_{1\ldots6}G_{12}G_{23}G_{31}D_{12}D_{36}D_{45}G_{45}G_{56}G_{64}.
\end{aligned}
\]

The quartic vertex has two adjacent pairings and one crossing pairing. The two cubic vertices have six contractions with three bridges and nine contractions with one bridge and a tadpole on each vertex. These multiplicities give (3). The sign of \(P\) is positive in the real-\(s\) convention of (2). In the physical imaginary-contour convention the propagator has the opposite sign and the corresponding displayed cubic-squared coefficient is negative; the product is identical.

Equation (3), with its metric derivatives taken before the regulator is removed, is a finite-regulator computational expression. It is not yet a finite renormalized value of \(c_2\). The critical mass tuning, saddle contribution, and counterterm functional must be included in \(F_{2,\rm ct}\). At a correctly tuned translationally invariant critical saddle, the first metric derivative of a scalar tadpole vanishes in the transverse-traceless channel. This removes the naive dumbbell contribution once the tadpole counterterm is combined consistently. Dropping tadpoles before specifying their subtraction on a curved background is unsafe.

For an implementation using a fixed Hilbert-space measure, the elementary derivative rules are

\[
\dot G=-G\dot L G,\quad
\ddot G=2G\dot L G\dot L G-G\ddot L G,
\qquad
\dot D=-D\dot H D,\quad
\ddot D=2D\dot H D\dot H D-D\ddot H D.
\tag{4}
\]

The density factors are absorbed into the conjugated operator \(L\). Its second variation includes the metric seagull. Equations (3)–(4) generate insertions on every scalar line and every induced auxiliary line; treating \(D\) as a fixed nonlocal kernel omits stress insertions.

## Prism reduction

The following reduction uses the strict three-dimensional fixed-point kernels. Define the symmetric cubic kernel

\[
V(x_1,x_2,x_3)=G_{12}G_{23}G_{31}.
\]

The star–triangle integral

\[
\int d^3z\frac1{|x_1-z|^2|x_2-z|^2|x_3-z|^2}
=\frac{\pi^3}{|x_{12}||x_{23}||x_{31}|}
\]

and (2) imply the fully normalized identity

\[
V(x_1,x_2,x_3)=512\int d^3z\,
H(x_1,z)H(x_2,z)H(x_3,z).
\tag{5}
\]

Equivalently, amputating all three auxiliary legs gives \(D^{\otimes3}V=512\delta_{12}\delta_{13}\). This is the contact form of the vanishing separated three-\(\sigma\) correlator at leading order in three dimensions. It does not make the metric derivative vanish.

For a general metric, let \(\delta_3\) denote the diagonal trilinear distribution and introduce

\[
R=V-512H^{\otimes3}\delta_3,
\qquad J[g]=\int_{x,y}G_g(x,y)^6.
\]

With the critical fixed-point relation \(H=G^2/2\), ordinary kernel algebra gives

\[
\begin{aligned}
P=V\cdot D^{\otimes3}\cdot V
&=R\cdot D^{\otimes3}\cdot R
+1024\int_xG_g(x,x)^3
-512^2\int_{x,y}H_g(x,y)^3\\
&=R\cdot D^{\otimes3}\cdot R
+1024\int_xG_g(x,x)^3-32768J[g].
\tag{6}
\end{aligned}
\]

This identity is algebraic once the same regulated kernels are used throughout. The tadpole term has to be removed by the same critical subtraction as in (3), not independently. In a conformally normal-ordered flat expansion, \(G(x,x)=0\), and the scalar–stress two-point function implies its linear transverse-traceless metric variation is zero. It therefore has no surviving quadratic contribution in that prescription.

Equation (5) gives \(R_0=0\) for the unregulated flat kernels. Consequently the formal strict-\(d=3\) quadratic expression is

\[
P''=2R'\cdot D^{\otimes3}\cdot R'-32768J''.
\tag{7}
\]

The \(R'\) term is not zero. The nonzero critical-boson correlator \(\langle T\sigma\sigma\sigma\rangle\) is explicitly known: see [Li, arXiv:1906.05834, Section 4](https://arxiv.org/abs/1906.05834), and [Jain–Dhruva, arXiv:2308.04490v1, Section 4.1.2](https://arxiv.org/html/2308.04490v1). These sources supply the nonlocal shadow-transform shape; the kernel formula here fixes our normalization directly. This is a useful replacement for performing all of the scalar triangle integrations again.

## Evaluated algebraic term

The functional \(J[g]\) in (6) has a stress response that can be identified without a new multiloop integral. Consider one scalar with perturbation \(\lambda\phi^6/6!\). The connected vacuum term is

\[
\delta F=-\frac{\lambda^2}{2\,6!}J[g].
\]

The equation of motion gives, at order \(\lambda^2\),

\[
12\gamma_\phi C_\phi
=\frac{\lambda^2}{120}C_\phi^5,
\quad C_\phi=\frac1{4\pi},
\qquad
\gamma_\phi=\frac{\lambda^2}{368640\pi^4}.
\]

The leading sextic stress relation is \(\delta C_T/C_{T,s}=-(32/15)\gamma_\phi\), including the Ward-normalized stress insertion and wavefunction subtraction. Its source and the transfer from the epsilon expansion to the upper-critical-dimension diagram coefficient are recorded in [sextic-vector.md](sextic-vector.md), using [Henriksson, arXiv:2008.12600v2, equation (6.46)](https://arxiv.org/abs/2008.12600v2). Combining this relation with the vacuum factor gives

\[
\boxed{\mathcal C[J]=\frac1{120\pi^4}.}
\tag{8}
\]

Hence the explicit \(-32768J/12\) term in the algebraic prism decomposition contributes

\[
\boxed{-\frac{1024}{45\pi^4}
=-0.233608129528816871859832\ldots.}
\tag{9}
\]

This is a partial master evaluation, **not** the complete prism contribution, **not** a regulator-independent diagram decomposition of the final \(c_2\), and **not** an upper bound on it. The remainder in (6), its regulator terms, \(Q_{\rm a}\), \(Q_{\rm x}\), and the counterterm response are still required. An unrenormalized expression resembling a positive quadratic norm in (7) does not establish a sign for its subtracted \(|p|^3\) coefficient.

## Regulator obstruction

The distinction between (6) and (7) matters. An analytic exponent regulator changes the star–triangle identity, so \(R_0\) need only be \(O(\delta)\). Terms containing \(R_0\) can multiply \(1/\delta\) ultraviolet poles and survive. A cutoff similarly destroys the exact fixed-point kernel identity before its removal. Thus (7) alone is not a finished regulated integral representation.

The sphere paper [arXiv:2507.16896v2, equations (63), (72), and (99)–(102)](https://arxiv.org/html/2507.16896v2) makes this concrete: shifting the auxiliary exponent requires a compensating quadratic interaction in the action. At \(d=3\), its short-range coupling counterterm is

\[
Z_g=1+\frac{16}{3\pi^2N\delta}+O(N^{-2}),
\]

and it contributes a term proportional to \(\delta^{-1}\operatorname{Tr}(H D_\delta)\) to \(F_2\). The coefficient follows from \(\Gamma_{\rm tet}=-8/\pi^2\), \(\Gamma_{\rm pr}=0\), and \(\gamma_{\phi,1}=4/(3\pi^2)\) in that paper's equation (72). Its metric derivative must include both kernels and the regulator action. The source specifies flat and conformally flat sphere kernels; a computation of the transverse-traceless response must provide the compatible off-round metric completion or work from the regulated local scalar theory. Merely replacing \(|x-y|^{-4}\) by \(|x-y|^{-4+2\delta}\) inside the displayed prism integral is insufficient.

## Bootstrap connection

The independent calculation in [stress-bootstrap.md](stress-bootstrap.md) fixes the Ward and flavor conversion:

\[
a_{S,2}=\frac3{32N}\left(1+\frac{88}{9\pi^2N}+\frac{b_2}{N^2}+\cdots\right),
\qquad c_2=\frac{1024}{81\pi^4}-b_2.
\]

The desired coefficient inequality is therefore exactly \(b_2\ge-0.575964700915589868703207\ldots\). That note identifies a nonzero missing crossed-channel contribution from the scalar \(\sigma\phi_T^2\), with coefficient \(6272/(81\pi^4N^3)\) multiplying \((u/v)^{1/2}G_{3,0}^{(3)}(v,u)\). The rest of the required higher-twist squared-anomalous-dimension moments is unavailable in the inputs used here. This prevents completing \(c_2\) by simply reusing the existing next-order nonsinglet-current calculation.

## Continuation point

The immediate computational task is to complete the regulated TT response of (3), retaining the exact decomposition (6) where helpful. The most useful already reduced ingredient is the known \(\langle T\sigma\sigma\sigma\rangle\) shape for \(R'\); its sewing contribution and the evanescent contact terms must be matched to one common covariant regulator. A finite answer should reproduce the leading coefficient \(-40/(9\pi^2)\) in the same normalization before it is used at the next order.

[stress-next-order.py](stress-next-order.py) reproduces the Ward constants, the free \(T_{12}\) bubble, the sextic equation-of-motion normalization, and (8)–(9). It was run successfully with `uv run --with sympy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-next-order.py`. It does not compute the unresolved integrals or a finite-\(N\) error bound.
