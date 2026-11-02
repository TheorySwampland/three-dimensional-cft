"""Exact remaining mass integral for the critical-vector collider coefficient."""

import importlib.util
from pathlib import Path

import sympy as sp


spec = importlib.util.spec_from_file_location(
    "collider_angle", Path(__file__).with_name("collider-vector-angle.py")
)
angle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(angle)
a, b, _, _, mass_function = angle.build()
t, v = sp.symbols("t v", positive=True)

# Includes the a,b -> t=a+b,v=a-b Jacobian and pair-exchange average.
# b_collider = integral_0^1 dt integral_-t^t dv density(t,v) / pi**2.
density = sp.factor(
    256
    * (mass_function + mass_function.xreplace({a: b, b: a}))
    .subs({a: (t + v) / 2, b: (t - v) / 2})
)
numerator, denominator = sp.fraction(density)
polynomial, _ = sp.div(numerator, denominator, v)
polynomial_integral = sp.integrate(polynomial, (v, 0, t))
pole = sp.cancel(density * (v - 1) ** 4)
residue = {
    j: sp.factor(sp.diff(pole, v, 4 - j).subs(v, 1) / sp.factorial(4 - j))
    for j in range(1, 5)
}
moving_residue = sp.factor(sp.cancel(density * (v - 1 / t)).subs(v, 1 / t))
rational = sp.factor(
    2
    * (
        polynomial_integral
        + sum(
            residue[j]
            * (-1) ** j
            * sp.Rational(1, j - 1)
            * ((1 - t) ** (1 - j) - (1 + t) ** (1 - j))
            for j in range(2, 5)
        )
    )
)
log_linear = sp.factor(2 * residue[1])
log_quadratic = sp.factor(2 * moving_residue)
print("R(t) =", sp.apart(rational, t))
print("L(t) =", sp.apart(log_linear, t))
print("M(t) =", sp.apart(log_quadratic, t))

# Integrate the four individually finite blocks shown in the note.
regular_rational_integral = sp.Rational(56567, 45) - sp.Rational(28768, 15) * sp.log(2)
polynomial_log_integral = -sp.Rational(2029, 15) + sp.Rational(28768, 15) * sp.log(2)
regular_pole_log_integral = 1152 - sp.Rational(704, 3) * sp.pi**2
combined_endpoint_integral = 6 * sp.pi**2 - 16
answer = sp.factor(
    (
        regular_rational_integral
        + polynomial_log_integral
        + regular_pole_log_integral
        + combined_endpoint_integral
    )
    / sp.pi**2
)
print("b =", answer)
print("b decimal =", sp.N(answer, 40))
print("8 b =", sp.N(8 * answer, 40))

fs = sp.log(2) / 8 - 3 * sp.zeta(3) / (16 * sp.pi**2)
d0 = 40 * fs / (9 * sp.pi**2) - sp.zeta(3) / (8 * sp.pi**2)
gap = d0 - 3 * sp.zeta(3) * answer / (8 * sp.pi**2)
print("Leading stronger gap =", sp.N(gap, 40))

pi_lower = 16 * (
    sp.Rational(1, 5)
    - sp.Rational(1, 3 * 5**3)
    + sp.Rational(1, 5 * 5**5)
    - sp.Rational(1, 7 * 5**7)
) - sp.Rational(4, 239)
print("Rational Machin lower bound proves b < 1/10:", pi_lower**2 > sp.Rational(203200, 20589))
