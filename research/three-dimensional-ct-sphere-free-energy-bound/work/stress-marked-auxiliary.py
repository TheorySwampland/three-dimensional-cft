"""Finite-u correction from differentiating the auxiliary resolvent twice.

Run: uv run --with mpmath --with sympy stress-marked-auxiliary.py.
This is one marked contribution to Q_x'', not the complete tetrahedron.
"""

import mpmath as mp
import sympy as sp


def j3(t):
    delta = t-1
    if abs(delta) < mp.mpf(".1"):
        return mp.fsum(
            2*(-delta)**n/((n+1)*(n+2)*(n+3))
            for n in range(80)
        )
    return (1-3*t)/(2*(1-t)**2)-t*t*mp.log(t)/(1-t)**3


def main():
    mp.mp.dps = 60

    # Fold t>1 into (0,1), then x=e^{-z} resolves the logarithmic endpoint.
    def density(z):
        if z == mp.inf:
            return mp.mpf(0)
        x = mp.exp(-z)
        return (
            mp.asinh(x)/mp.sqrt(1+x*x)
            * (x*j3(x)+j3(1/x)/(x*x))*x
        )

    integral = mp.quad(density, [0, 1, 2, 4, 8, 16, mp.inf])
    profile_moment = 32/mp.pi**2*integral
    hessian = -profile_moment/(15*mp.pi**2)
    c2_piece = 64*hessian
    lower = (46*mp.log(2)-18*mp.log(3)-mp.pi)/15
    upper_c2 = -2048/(15*mp.pi**4)*lower
    print("positive radial integral =", mp.nstr(integral, 40))
    print("profile moment =", mp.nstr(profile_moment, 40))
    print("marked Qx Hessian / Q^3 =", mp.nstr(hessian, 40))
    print("marked c2 contribution, numerical =", mp.nstr(c2_piece, 40))
    print("analytic upper bound on this contribution =", mp.nstr(upper_c2, 40))

    t = sp.symbols("t", positive=True)
    rational_lower = sp.simplify(sp.Rational(4, 3)*(
        sp.integrate(t*t/((1+t*t)*(t+3)), (t, 0, 1))
        + sp.integrate(t/((1+t*t)*(t+3)), (t, 1, sp.oo))
    ))
    expected = (46*sp.log(2)-18*sp.log(3)-sp.pi)/15
    assert sp.simplify(rational_lower-expected) == 0
    print("exact lower integral =", rational_lower)
    print("scope: add only once in the direct marked-graph ledger")


if __name__ == "__main__":
    main()
