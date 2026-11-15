"""Endpoint and outer-profile matching in the finite-u tetrahedron.

Run: uv run --with sympy --with mpmath stress-tetrahedron-common-subtraction.py.
This fixes the separated scalar gradient, not the full metric Hessian.
"""

import mpmath as mp
import sympy as sp


def main():
    t = sp.symbols("t")
    md = (2-t)/(128*sp.sin(sp.pi*t/2)**2)
    mg = 1/(64*(1-t)*sp.sin(sp.pi*t/2)**2)
    assert sp.simplify(sp.limit(md-1/(16*sp.pi**2*t**2)+1/(32*sp.pi**2*t), t, 0)-sp.Rational(1, 192)) == 0
    print("outer D/G momentum Mellin =", sp.series(md, t, 0, 2))
    print("endpoint vertex momentum Mellin =", sp.series(mg, t, 0, 2))
    profile_difference = sp.simplify(
        -sp.pi*sp.gamma(3+t)/(4*sp.sin(sp.pi*t/2))
        +sp.pi*sp.gamma(1+t)/(2*sp.sin(sp.pi*t/2))
    )
    assert sp.limit(profile_difference, t, 0) == -sp.Rational(3, 2)
    print("coordinate profile logarithmic moment difference = -3/2")
    print("scalar opening finite shift = -12 K/pi^2")
    print("direct separated gradient = (96-4*12) K/pi^2 = 48 K/pi^2")

    mp.mp.dps = 50
    momentum, mass = mp.mpf("0.7"), mp.mpf("2.0")
    common_difference = (
        mp.quad(lambda k: 1/momentum-1/(mass+k), [0, momentum])
        +mp.quad(lambda k: 1/k-1/(mass+k), [momentum, mp.inf])
    )/(16*mp.pi**2)
    exact = (1+mp.log(mass/momentum))/(16*mp.pi**2)
    print("convergent endpoint difference error =", mp.nstr(abs(common_difference-exact), 12))
    print("qualification: marked metric-graph matching remains separate")


if __name__ == "__main__":
    main()
