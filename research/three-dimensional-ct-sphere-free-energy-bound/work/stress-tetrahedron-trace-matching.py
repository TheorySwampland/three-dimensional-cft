"""Finite-u matching of fixed-vertex tetrahedron traces.

Run with uv run --with sympy --with mpmath stress-tetrahedron-trace-matching.py.
Individual constants are not a complete physical tetrahedron coefficient.
"""

import mpmath as mp
import sympy as sp


def main():
    t = sp.symbols("t")
    x = 8*t/(1-4*t)
    fn = -(1+x)*(sp.pi*x/sp.sin(sp.pi*x))/(480*sp.pi**2*t)
    print("norm matching Laurent =", sp.series(fn, t, 0, 2))

    # Log jets of 960*pi^2*t*F_T. The Fourier, Gamma, and sinc factors
    # must be expanded together before removing the pole.
    first = (4*sp.EulerGamma-6)+4*(sp.Rational(3, 2)-sp.EulerGamma)
    second = (
        -20-4*sp.pi**2/3
        +16*sp.pi**2/3
        +20-8*sp.pi**2/3
        +4*sp.pi**2
    )
    assert sp.simplify(first) == 0
    assert sp.simplify(second-16*sp.pi**2/3) == 0
    ft_linear = sp.simplify(second/(1920*sp.pi**2))
    assert ft_linear == sp.Rational(1, 360)
    print("cross matching finite = 0; linear =", ft_linear)

    jt = (
        2*sp.gamma(-sp.Rational(3, 2)-t)
        * sp.gamma(sp.Rational(5, 2))*sp.gamma(sp.Rational(5, 2)+t)
        / ((4*sp.pi)**sp.Rational(3, 2)*sp.gamma(1-t)*sp.gamma(5+t))
    )
    assert sp.simplify(jt.subs(t, 0)) == sp.Rational(1, 128)
    assert sp.simplify(sp.diff(jt, t).subs(t, 0)) == -sp.Rational(25, 1536)
    print("scalar chain J'(0) at Q=mu =", -sp.Rational(25, 1536))
    print("matched M constant =", -sp.Rational(647, 27000)/sp.pi**2)

    mp.mp.dps = 70
    eps = mp.mpf("1e-15")

    def crossed_matching(s):
        a = 1-4*s
        rd = (
            4**(-2*s)*mp.gamma(2-2*s)*mp.gamma(-mp.mpf(".5"))
            / mp.gamma(-mp.mpf(".5")+2*s)
        )
        mt = -mp.pi/a*mp.gamma(3)/mp.gamma(a+2)/(
            mp.cos(2*mp.pi*s)*mp.sin(4*mp.pi*s/a)
        )
        return -rd*mt/(240*mp.pi**2)

    residue = 1/(960*mp.pi**2)
    linear = (
        crossed_matching(eps)-crossed_matching(-eps)-2*residue/eps
    )/(2*eps)
    print("independent Gamma-jet linear =", mp.nstr(linear, 35))
    print("matched Td constant, numerical =",
          mp.nstr(mp.mpf("-0.000605615468660745")+mp.mpf(1)/360, 30))


if __name__ == "__main__":
    main()
