"""Ordered marked-graph identities at finite coupling.

Run with uv run --with sympy stress-adjacent-matching.py.
The exact matrix check verifies ordering; it is not a continuum C_T calculation.
"""

import sympy as s


def main():
    H = s.Matrix([[3, 1], [1, 2]])
    Ha = s.Matrix([[1, 2], [0, -1]])
    Hb = Ha.T
    Hab = s.Matrix([[2, 1], [1, 0]])
    c = s.Rational(2, 5)
    D0 = H.inv()
    D = (H+c*s.eye(2)).inv()
    W = s.eye(2)-c*D
    Da = -D*Ha*D
    Db = -D*Hb*D
    Dab = D*Ha*D*Hb*D+D*Hb*D*Ha*D-D*Hab*D
    D0a = -D0*Ha*D0
    D0b = -D0*Hb*D0
    D0ab = D0*Ha*D0*Hb*D0+D0*Hb*D0*Ha*D0-D0*Hab*D0
    rhs = W*D0ab*W-c*(W*D0a*W*D0b*W+W*D0b*W*D0a*W)
    assert s.simplify(Dab-rhs) == s.zeros(2)
    marked_theta = 2*s.trace(Hab*D+Ha*Db+Hb*Da+H*Dab)
    assert s.simplify(marked_theta+2*c*s.trace(Dab)) == 0
    print("noncommuting second-vertex identity: exact")
    print("completed theta mark ledger: exact")

    x = s.symbols("x", positive=True)
    w = 1/(1+x)
    first_moment = s.integrate(w*(1-w)/x, (x, 0, s.oo))
    second_moment = s.integrate(w*(1-w)*(1-2*w)/x, (x, 0, s.oo))
    assert first_moment == 1 and second_moment == 0
    print("hard smearing moments:", first_moment, second_moment)
    scalar_second = 4*s.Rational(1, 128)
    scalar_crossed = 8*s.Rational(-2, 512)
    assert scalar_second+scalar_crossed == 0
    print("scalar wavefunction coefficients:", scalar_second, scalar_crossed)

    e, ell, a = s.symbols("epsilon log_c a")
    kernel = s.pi/s.sin(s.pi*e)*s.exp(-e*ell)*a/e
    residue = s.residue(kernel, e, 0)
    assert residue == -a*ell
    print("one triangle Mellin-Barnes residue:", residue)
    print("qualification: logarithmic soft metric sector remains to be matched")


if __name__ == "__main__":
    main()
