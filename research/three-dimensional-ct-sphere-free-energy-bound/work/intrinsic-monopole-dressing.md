# Charge five monopole dressing in the intrinsic candidate

Status, 2026-11-15: there is no cocharacter, Chern–Simons Gauss-law, Bose-statistics, or rotation-spin obstruction to a scalar-phase-charge-five monopole in the full \(SU(10)_2\) symmetric-scalar theory. An explicit dressing uses seven scalar and two conjugate-scalar modes in an integer GNO flux. Nine is the minimum scalar-mode count in this construction class. This is a statement about allowed disorder quantum numbers; it does not compute an infrared scaling dimension or prove survival as a finite-dimension operator of the proposed strongly coupled fixed point.

## Global form and charge convention

Use one complex symmetric scalar \(\Phi^{ij}=\Phi^{ji}\), with phase charge \(+1\), and its conjugate with phase charge \(-1\). The gauge group is the full simply connected \(SU(10)\), not \(SU(10)/\mathbb Z_2\). A Dirac singularity is labeled by a cocharacter

\[
\frac1{2\pi}\int_{S^2}F=\operatorname{diag}(m_1,\ldots,m_{10}),
\qquad m_i\in\mathbb Z,\qquad\sum_i m_i=0,
\]

modulo Weyl permutations. In particular, the tempting flux with five \(+1/2\) and five \(-1/2\) entries is excluded: its transition function closes only modulo the central element \(-\mathbf1\), so it changes the global gauge form.

Take the integer bosonic Chern–Simons level to be \(k=2\), with fundamental-trace normalization. A flux block with value \(m\) gives the bare monopole the determinant character \((\det g_{\rm block})^{km}\) under its centralizer. This fixes the level convention for the calculation. The shifted denominator \(k+10\) appearing in quantum-group data is not inserted as a second shift in this Gauss-law charge.

For a dressing containing \(p\) positive scalar modes and \(q\) conjugate modes, let

\[
Q=p-q,
\qquad n_i=\text{number of upper color indices }i
-\text{number of lower color indices }i.
\]

Then \(\sum_i n_i=2Q\). Cartan Gauss law is

\[
km_i+n_i-\frac{2Q}{10}=0.
\]

At \(Q=5\), this is the integer equation

\[
\boxed{n_i=1-2m_i.}
\tag{1}
\]

The center selection rule permits \(Q\in5\mathbb Z\): the scalar has center charge two, and the bare monopole character is center neutral. This condition is necessary but is not sufficient. The residual non-Abelian representations and rotation spin must also be checked.

The monopole-harmonic convention follows [Assel, arXiv:1811.11111v2, Sections 1–2](https://arxiv.org/html/1811.11111v2): the spherically symmetric bare Dirac singularity carries spin zero, while a scalar mode of weight \(w\) has

\[
j=\frac{|w(m)|}{2}+\ell,\qquad\ell\in\mathbb Z_{\geq0}.
\]

Here \(w(m)=m_i+m_j\) for \(\Phi^{ij}\), and the sign reverses for its conjugate. The mode spins already account for the charge–monopole angular momentum. Adding a separate anyon spin to them would double count that effect. The source's discussion also distinguishes this kinematic construction from the unknown strong-coupling infrared dimensions.

## A nine scalar mode construction

Choose

\[
\boxed{m=(1,1,-1,-1,0,0,0,0,0,0).}
\tag{2}
\]

Denote the positive, negative, and zero-flux color spaces by \(A\cong\mathbb C^2\), \(B\cong\mathbb C^2\), and \(C\cong\mathbb C^6\). The centralizer is the full group

\[
H=S(U(2)_A\times U(2)_B\times U(6)_C).
\]

Its bare Chern–Simons character is \((\det A)^2(\det B)^{-2}\). Use the following scalar-mode occupations; the subscripts denote color blocks rather than covariant index positions:

| Mode | Number | Magnetic charge | Spatial spin |
| --- | --- | --- | --- |
| \(\Phi_{AC}\) | 2 | \(+1\) | \(1/2\) |
| \(\Phi_{BC}\) | 3 | \(-1\) | \(1/2\) |
| \(\Phi_{BC}\) | 1 | \(-1\) | \(3/2\) |
| \(\Phi_{BB}\) | 1 | \(-2\) | \(1\) |
| \(\Phi^\dagger_{AA}\) | 2 | \(-2\) | \(1\) |

Thus \(p=7\), \(q=2\), and \(Q=5\). Only the indicated \(j=3/2\) mode is above its lowest allowed harmonic. Contract the six \(C\) indices with \(\epsilon_C\). The remaining representation analysis shows that this contraction need not vanish and can give a spatial scalar.

Write \(V_j\) for a spin-\(j\) representation. The \(C\)-epsilon forces exterior powers of the other color and harmonic labels; it does not turn the underlying scalar quanta into fermions. For the two \(AC\) modes,

\[
\Lambda^2(A\otimes V_{1/2})
\supset \operatorname{Sym}^2A\otimes\Lambda^2V_{1/2}.
\]

Choose this summand. It is gauge spin one under \(SU(2)_A\) and spatial spin zero.

For the three lowest \(BC\) modes, \(\Lambda^3(B\otimes V_{1/2})\) has gauge spin \(1/2\) and spatial spin \(1/2\), up to its determinant character. Multiplying by the additional \(BC\) mode in \(B\otimes V_{3/2}\), choose gauge spin one and spatial spin one. The \(\Phi_{BB}\) mode has gauge spin one under \(SU(2)_B\) and spatial spin one.

The two identical \(\Phi^\dagger_{AA}\) modes occupy a symmetric Bose product. It contains

\[
\operatorname{Sym}^2(V_1^{A}\otimes V_1^{\rm rot})
\supset\Lambda^2V_1^{A}\otimes\Lambda^2V_1^{\rm rot}
\cong V_1^{A}\otimes V_1^{\rm rot}.
\]

The two antisymmetries compensate, so this is a permitted bosonic state. Contract the two gauge triplets at each of the \(A\) and \(B\) factors. Three spatial spin-one factors remain, and \(V_1^{\otimes3}\) contains a scalar. They come from distinct mode groups, so its antisymmetric invariant does not vanish by identical-boson symmetry.

This gives simultaneous singlets of \(SU(2)_A\), \(SU(2)_B\), \(SU(6)_C\), and spatial rotations. The total color-index weights are

\[
(n_A,n_B,n_C)=(-1,-1; 3,3; 1,1,1,1,1,1),
\]

exactly (1). More strongly, the dressing character under the full centralizer is

\[
\chi_{\rm dress}=(\det A)^{-1}(\det B)^3\det C.
\]

Multiplying by the bare monopole gives

\[
\chi_{\rm bare}\chi_{\rm dress}=\det A\det B\det C=1
\quad\text{on }H.
\]

Thus the cancellation respects the compact centralizer, including its finite identifications, rather than only its Lie algebra. Gauge averaging over the orbit of (2) supplies the usual gauge-invariant disorder boundary condition; no residual Wilson line is required by these quantum numbers.

The [finite-character program](intrinsic-monopole-dressing.py) independently implements the exterior and symmetric powers of this occupation sector. Projecting both residual gauge \(SU(2)\) factors gives spatial-spin multiplicities

\[
(J,\mathrm{multiplicity})=(0,9),(1,23),(2,26),(3,20),(4,11),(5,4),(6,1).
\]

In particular, the sector contains nine rotation singlets before dynamical relations and infrared mixing. This is not a count of distinct infrared conformal primaries.

## Minimal scalar count

Nine is minimal among dressings made only from scalar and conjugate-scalar monopole modes, allowing arbitrary harmonics but no independent gauge-field letters. To obtain \(Q=5\), a smaller count could only be \((p,q)=(5,0)\) or \((6,1)\).

For \(q=0\), equation (1) requires every \(m_i\leq0\), so tracelessness forces \(m=0\). Five symmetric tensors cannot make the required \(SU(10)\) epsilon invariant: each scalar's two symmetric indices would enter the same epsilon, annihilating the contraction. Harmonic labels do not alter that index symmetry.

For \(q=1\), there are only two lower color indices. Every positive flux entry must therefore be \(+1\), and there can be at most two of them. Up to Weyl permutations, the only nonzero possibilities are

\[
(1,-1,0^8),\qquad
(1,1,-2,0^7),\qquad
(1,1,-1,-1,0^6).
\]

In the first two cases the zero-flux block requires a determinant invariant of \(SU(8)\) or \(SU(7)\). With at most two lower indices there is no opposite epsilon to pair with it. Each positive symmetric scalar can supply at most one index to the required epsilon, so six positive scalars are insufficient.

In the third case, the six zero-block indices could be supplied. However, both lower indices of the single conjugate scalar must lie in the positive-flux \(U(2)\) block, with no positive scalar index there. Its representation \(\operatorname{Sym}^2 A^*\) cannot supply the required \((\det A)^{-1}\), since it is a nontrivial \(SU(2)\) triplet. The zero-flux case \(m=0\) again fails the epsilon-index count. This excludes every seven-scalar-mode candidate, and the construction above saturates the lower bound of nine.

The argument does not minimize scaling dimension, the number of higher-harmonic excitations among all nine-mode constructions, or operator complexity after including independent gauge-field letters. None of those stronger minimality claims is needed to establish the allowed charge-five scalar quantum numbers.

## Minimal nonzero flux

There is also a scalar dressing in the smallest nonzero full-\(SU(10)\) flux,

\[
m=(1,-1,0^8).
\]

It requires at least eight positive scalar modes: for \(p\leq7\), \(q=p-5\leq2\), the zero block still requires one \(SU(8)\) epsilon, and each symmetric positive scalar contributes at most one of its eight indices. Thus at least eleven scalar modes are required in this flux.

The bound is attained. Use two \(\Phi_{+C}\) modes filling \(V_{1/2}\), and six \(\Phi_{-C}\) modes filling \(V_{1/2}\oplus V_{3/2}\). Contract their eight \(C\) indices with \(\epsilon_C\). The filled harmonic spaces have determinant one under spatial \(SU(2)\), so this baryon piece is a scalar. Multiply it by

\[
\Phi^\dagger_{+-;j=0}\,
\bigl(\Phi^\dagger_{++;j=1}\cdot\Phi^\dagger_{--;j=1}\bigr),
\]

where the dot couples the two distinct spin-one modes to spin zero. This has \(p=8,q=3\), net index weights \((-1,3,1^8)\), and the required inverse Chern–Simons character. Its maximum harmonic spin is again \(3/2\).

This explains why solving only the Cartan equation for six scalars and one conjugate in the smallest flux was misleading: the residual \(SU(8)\) epsilon is the missing constraint.

## Consequence for the phase-breaking problem

The [degree-ten polynomial obstruction](intrinsic-potential-search.md) concerns a potential built from one matrix value \(\Phi\) and its conjugate. The monopole insertion is a disorder boundary condition with nontrivial harmonic dressing, so it lies outside that statement.

The center identifies the order-five subgroup of the scalar phase rotation with gauge transformations. Accordingly, the charge-five monopole carries the smallest nonzero charge under the faithful continuous phase symmetry, whereas \(\det\Phi\) has twice that charge. If a nonzero finite-dimension scalar operator in this sector survives at the desired fixed point, a Hermitian deformation \(\lambda\mathcal M_5+\bar\lambda\mathcal M_5^\dagger\) is a kinematically allowed way to break that continuous symmetry. Its relevance is uncomputed.

Because \(SU(10)\) is simply connected, the GNO label is not a conserved Abelian topological charge. Screening, monopole mixing, and possible bubbling must be treated in an actual dynamical construction. The mode-count calculation does not establish that the regulated state survives with finite dimension at Chern–Simons level two or that the proposed exceptional topological algebra exists in that same critical theory. It also gives no estimate of \(F\) or \(C_T\).

The subsequent [local-line analysis](intrinsic-local-deformation.md) resolves a conditional compatibility question: if the monopole survives as a genuine bulk point operator and the critical topological category actually exists, its local perturbation preserves that one-form structure and passes through the supplied condensation. A separate [spin–charge test](intrinsic-spin-charge.md) shows that a surviving bosonic unit-phase-charge operator is incompatible with the minimal \(U(1)_{-5}\) one-scalar residual description under the specified primitive current map.

The next question is now specific: determine the renormalization and scaling dimension of the allowed \(Q=5,J=0\) sector, and its compatibility with the proposed topological lines. A prohibition based solely on full-\(SU(10)\) flux quantization, center charge, or Bose statistics is no longer available.

## Reproduction

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/intrinsic-monopole-dressing.py
```

The program checks the finite representation multiplicities and compact-character Gauss-law cancellation with exact integer arithmetic. The global minimal scalar-mode count follows from the preceding invariant-tensor argument, not a bounded flux scan. The new derivation awaits independent review.
