"""Scalar coincidence Hessian and its spectral-power derivative.

Run with uv run --with sympy stress-response-continuation.py.
This computes one saddle-matching ingredient, not the full stress coefficient.
"""

import sympy as sp


def main():
    s = sp.symbols("s", real=True)
    mass, momentum, scale, coupling = sp.symbols("m Q mu u", positive=True)
    pi = sp.pi

    polarization = (
        mass * (5 * mass**2 + 3 * momentum**2 / 4) / (96 * pi)
        + (mass**2 + momentum**2 / 4)**2
        / (16 * pi * momentum) * sp.atan(momentum / (2 * mass))
    )
    coincidence = sp.simplify(-sp.diff(polarization, mass) / mass)
    coincidence_expected = -(
        2 * momentum * mass
        + (momentum**2 + 4 * mass**2) * sp.atan(momentum / (2 * mass))
    ) / (16 * pi * momentum)
    assert sp.simplify(coincidence - coincidence_expected) == 0

    coefficient = (
        sp.gamma(-sp.Rational(1, 2) - s)
        * sp.gamma(sp.Rational(3, 2) + s)**2
        / ((4 * pi)**sp.Rational(3, 2)
           * sp.gamma(1 - s) * sp.gamma(3 + 2 * s))
        * momentum * (momentum / scale)**(2 * s)
    )
    value = sp.simplify(coefficient.subs(s, 0))
    derivative = sp.simplify(sp.diff(coefficient, s).subs(s, 0))
    expected_derivative = -momentum / 32 * (
        2 * sp.log(momentum / (2 * scale)) - 1
    )
    assert value == -momentum / 32
    assert sp.simplify(derivative - expected_derivative) == 0

    susceptibility = (
        scale**(-4 * s) * mass**(-1 + 4 * s)
        * sp.gamma(sp.Rational(1, 2) - 2 * s)
        / ((4 * pi)**sp.Rational(3, 2) * sp.gamma(2 - 2 * s))
    )
    assert sp.simplify(susceptibility.subs(s, 0)) == 1 / (8 * pi * mass)
    susceptibility_log_derivative = sp.simplify(
        (sp.diff(susceptibility, s) / susceptibility).subs(s, 0)
    )
    assert sp.simplify(
        susceptibility_log_derivative - 4 * sp.log(2 * mass / scale) - 2
    ) == 0

    saddle = coincidence / (1 / (8 * pi * mass) + 1 / coupling)
    print("nonlocal coincidence Hessian =", coincidence)
    print("massless nonlocal Hessian =", value)
    print("spectral derivative =", sp.expand_log(derivative, force=True))
    print("susceptibility logarithmic derivative =",
          sp.expand_log(susceptibility_log_derivative, force=True))
    print("small-mass nonlocal saddle Hessian =", sp.series(saddle, mass, 0, 3))


if __name__ == "__main__":
    main()
