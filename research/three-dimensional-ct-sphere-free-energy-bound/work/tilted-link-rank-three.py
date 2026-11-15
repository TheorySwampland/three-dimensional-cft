# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Certify the rank-three obstruction to a scalar permanent majorant.

The single configuration is x=y=(-log(4)/pi,0,log(4)/pi).
No optimization, grid, or matrix-model integral is used.
"""

from fractions import Fraction
import json

from mpmath import iv


iv.dps = 50
partial_zeta = sum((iv.mpf(1) / j**3 for j in range(1, 33)), iv.mpf(0))
# Integral-test tail: 0 < zeta(3)-partial_zeta < integral_32^infinity x^-3 dx.
zeta_enclosure = iv.mpf([
    partial_zeta.a,
    (partial_zeta + iv.mpf(1) / (2 * 32**2)).b,
])
alpha = (4 * iv.pi**2 * iv.ln(2) - 6 * zeta_enclosure) / iv.pi**4
a_zero = iv.pi**2 / 4
t = iv.ln(16)


def a(value):
    exponential = iv.exp(-value)
    return (iv.pi**2 + value**2) * exponential / (1 + exponential)**2


def b(value):
    exponential = iv.exp(-value)
    return value**2 * exponential / (1 - exponential)**2


r_one = iv.mpf(8) / 17 * iv.exp(alpha * (a(t) - a_zero))
r_two = iv.mpf(32) / 257 * iv.exp(alpha * (a(2 * t) - a_zero))
f_one = iv.mpf(225) / 289 * iv.exp(2 * alpha * (a(t) + b(t)))
f_two = iv.mpf(65025) / 66049 * iv.exp(2 * alpha * (a(2 * t) + b(2 * t)))
ratio = f_one**2 * f_two / (1 + 2 * r_one**2 + r_two**2 + 2 * r_one**2 * r_two)
proposed_constant = (iv.mpf(4) / 3)**(iv.mpf(3) / 2)
mass_lower = iv.exp(alpha * a_zero) / 2

ratio_rational = Fraction(1863057, 1000000)
mass_rational = Fraction(833023, 1000000)
if not ratio.a > iv.mpf(ratio_rational.numerator) / ratio_rational.denominator:
    raise ArithmeticError("The proposed lower bound on the rank-three ratio failed.")
if not (ratio - proposed_constant).a > iv.mpf(3234) / 10000:
    raise ArithmeticError("The rank-three extrapolation was not refuted.")
if not mass_lower.a > iv.mpf(mass_rational.numerator) / mass_rational.denominator:
    raise ArithmeticError("The Jensen lower bound on the scalar kernel mass failed.")
product_lower = ratio_rational * mass_rational**3
if not product_lower > Fraction(10769, 10000):
    raise ArithmeticError("The scalar-majorant Schur obstruction failed.")

print(json.dumps({
    "certified": True,
    "interval_decimal_precision": 50,
    "configuration": "x=y=(-log(4)/pi,0,log(4)/pi)",
    "ratio_lower_bound": "1.863057",
    "margin_above_proposed_4_over_3_power_lower_bound": "0.3234",
    "scalar_kernel_mass_lower_bound": "0.833023",
    "scalar_majorant_schur_bound_lower_bound": "1.0769",
}, indent=2))
