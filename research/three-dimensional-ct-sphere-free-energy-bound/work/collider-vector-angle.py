"""Exact rational elimination of the final collider decay angle.

Run with uv run --with sympy collider-vector-angle.py.
The returned quantity is <e |A|^2>/1024 at fixed pair masses a,b.
"""

import sympy as sp


def build():
    a, b = sp.symbols("a b", positive=True)
    energy = (1 + a**2 - b**2) / 2
    other = 1 - energy
    delta = b**2 - a**2
    momentum2 = energy**2 - a**2
    t = b * (energy + 2 * a + 1) / (2 * (energy + a) ** 2)
    alpha = energy * t - b / 2
    beta = t * (energy * delta - a**2) + energy * b
    chi = -a**2 * (t * delta + b)
    w = alpha * delta**2 - beta * delta + chi
    polynomial_mean = alpha * a**2 * (
        alpha * energy + 2 * alpha * delta - 2 * beta
    ) / 2
    p3 = -chi**2 * a**4 / (2 * delta**2)
    p2 = -chi * a**2 * (
        beta * a**2 * delta - chi * energy * delta - chi * a**2
    ) / delta**3
    p1 = -a**2 * (
        2 * alpha * chi * a**2 * delta**2
        + beta**2 * a**2 * delta**2
        - 4 * beta * chi * energy * delta**2
        - 4 * beta * chi * a**2 * delta
        + 4 * chi**2 * energy * delta
        + 3 * chi**2 * a**2
        + chi**2 * delta**2
    ) / (2 * delta**4)
    r2 = a**2 * w**2 * (
        2 * energy * delta + a**2 + delta**2
    ) / (2 * delta**3)
    r1 = -a**2 * w * (
        4 * alpha * energy * delta**3
        + alpha * a**2 * delta**2
        + 3 * alpha * delta**4
        + beta * a**2 * delta
        - beta * delta**3
        - 4 * chi * energy * delta
        - 3 * chi * a**2
        - chi * delta**2
    ) / (2 * delta**4)
    mean = sp.factor(
        polynomial_mean
        + p1 / a
        + p2 * energy / a**3
        + p3 * (3 * energy**2 - a**2) / (2 * a**5)
        + r1 / b
        + r2 * other / b**3
    )
    var_u = (momentum2 + 2 * a**2 * b**2) ** 2 / (
        8 * a**3 * energy * (energy + a) ** 2
    )
    mean_v2 = b**2 * (a**2 + b**2 - 1) ** 2 / (
        32 * a * energy * (energy + a) ** 2
    )
    noise = sp.factor(
        a**2
        / (2 * (energy + a) ** 2)
        * (
            a**2 * (2 * energy - a) * var_u / 2
            + (energy**3 + 2 * energy**2 * a - 3 * energy * a**2 + 2 * a**3)
            * mean_v2
        )
    )
    return a, b, mean, noise, sp.factor(mean + noise)


if __name__ == "__main__":
    a, b, mean, noise, total = build()
    print("<e |A|^2>/1024 =", total)
    print("Denominator =", sp.factor(sp.denom(total)))
    print("At a=1/5,b=3/10:", sp.N(total.subs({a: sp.Rational(1, 5), b: sp.Rational(3, 10)}), 20))
