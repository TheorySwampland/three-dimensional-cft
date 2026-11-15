"""Finite-coupling matching of the auxiliary spectral Hessian.

Run: uv run --with sympy --with mpmath stress-spectral-matching.py.
The matching constants are exact. The pillow decimal uses the previously
computed auxiliary derivative and is not a certified interval.
"""

import mpmath as mp
import sympy as sp


def main():
    log2 = sp.log(2)
    residues = [-5, 1, 4]
    first_logs = [-5-2*log2, -sp.Rational(5, 2)-2*log2, -5-2*log2]
    second_logs = [-4, -sp.Rational(31, 4), -4]
    d0 = sp.simplify(sum(r*l for r, l in zip(residues, first_logs))/(960*sp.pi**2))
    d1 = sp.simplify(sum(
        r*(l*l+ll) for r, l, ll in zip(residues, first_logs, second_logs)
    )/(1920*sp.pi**2))
    assert sum(residues) == 0
    assert sp.simplify(d0-1/(384*sp.pi**2)) == 0
    assert sp.simplify(d1+(2*log2+sp.Rational(9, 2))/(384*sp.pi**2)) == 0
    finite_wavefunction = 1/(576*sp.pi**2)
    offset = sp.simplify(d1+finite_wavefunction)
    expected = -(2*log2+sp.Rational(23, 6))/(384*sp.pi**2)
    assert sp.simplify(offset-expected) == 0
    print("finite-u constant matching =", d0)
    print("finite-u derivative matching =", d1)
    print("renormalized derivative offset at Q=mu =", offset)

    mp.mp.dps = 60
    s = mp.mpf("-0.2")
    a = 1-4*s
    theta = mp.pi*a/2
    # Here 2s/a=-2/9. Inverting the upper half and then setting v=t^9
    # removes the endpoint powers from the independent real integral.
    integral = mp.quad(lambda t: (
        9*(t**15+t)/(1+2*mp.cos(theta)*t**9+t**18)
    ), [0, 1])
    direct = mp.gamma(a+2+2*s)/mp.gamma(a+2)/a*integral
    closed = (
        -mp.pi/a*mp.gamma(a+2+2*s)/mp.gamma(a+2)
        * mp.cos(mp.pi*s)/(mp.cos(2*mp.pi*s)*mp.sin(2*mp.pi*s/a))
    )
    print("Stieltjes Mellin check absolute difference =", mp.nstr(abs(direct-closed), 15))

    kappa = -4/(3*mp.pi**2)
    derivative = mp.mpf("-0.005422833898441988")
    norm = mp.mpf("0.0141607656663")
    scalar = -kappa*kappa/2*(3+4*mp.log(2))
    residual = 512*kappa*derivative+scalar
    print("pillow spectral residual, numerical =", mp.nstr(residual, 20))
    print("complete pillow contribution, numerical =", mp.nstr(residual+norm, 20))
    print("qualification: inherited quadrature uncertainty; not an upper bound")


if __name__ == "__main__":
    main()
