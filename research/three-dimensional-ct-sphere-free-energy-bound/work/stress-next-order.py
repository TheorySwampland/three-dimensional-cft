"""Exact algebra for the critical-vector next-order stress calculation.

Run with: uv run --with sympy stress-next-order.py
This does not evaluate the full coefficient c2 or its remainder.
"""

import sympy as s

pi = s.pi
fs = s.log(2) / 8 - 3 * s.zeta(3) / (16 * pi**2)
threshold = 4 / (9 * pi**2 * fs)
ward_constant = 1024 / (81 * pi**4)

# T12 free bubble: 2 int_0^1 dx [x(1-x)]^(3/2)/(24 pi).
tt_bubble = s.simplify(2 * s.gamma(s.Rational(5, 2))**2 /
                       (s.gamma(5) * 24 * pi))

# phi^6 interaction lambda phi^6/6!: EOM fixes gamma/lambda^2.
gamma_over_lambda2 = 1 / (1440 * (4 * pi)**4)
ct_over_lambda2 = s.simplify(-s.Rational(32, 15) * gamma_over_lambda2)

# W(lambda)=W(0)-lambda^2 J/(2*6!), J=int G_g^6.
ct_of_j = s.simplify(-2 * s.factorial(6) * ct_over_lambda2)
collapsed_prism = s.simplify(-s.Rational(32768, 12) * ct_of_j)

for label, value in [
    ("free T12 bubble / |p|^3", tt_bubble),
    ("c2 threshold", threshold),
    ("Ward constant c2+b2", ward_constant),
    ("b2 lower threshold", ward_constant - threshold),
    ("gamma_phi / lambda^2 for lambda phi^6/6!", gamma_over_lambda2),
    ("delta CT/Cs / lambda^2", ct_over_lambda2),
    ("CT functional of J", ct_of_j),
    ("collapsed prism algebraic term", collapsed_prism),
]:
    print(f"{label}: {value} = {s.N(value, 24)}")
