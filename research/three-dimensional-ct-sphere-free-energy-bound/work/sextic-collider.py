"""Analytic constants in the sextic scalar collider bound."""

import sympy as sp

r = sp.symbols("r", real=True, nonnegative=True)
diagonal = sp.integrate(
    sp.Rational(32, 5) * r * (1-r)**4 * (r*r-r+1), (r, 0, 1)
)
cross_bound = 6 * sp.sqrt(2) / 175
ratio_bound = 5 * diagonal + 20 * cross_bound
simple_ratio_bound = sp.Rational(40, 21)
fs = sp.log(2)/8 - 3*sp.zeta(3)/(16*sp.pi**2)
fm = sp.log(2)/8 + 3*sp.zeta(3)/(16*sp.pi**2)
gap_coefficient_bound = sp.Rational(32, 15)*fs - (fm-fs)*ratio_bound
elementary_gap_bound = sp.Rational(29, 1260)
pisarski_bound = 96*elementary_gap_bound/sp.pi**4

print("One diagonal contribution:", diagonal)
print("Cross absolute bound:", cross_bound)
print("R6 upper bound:", ratio_bound, "=", sp.N(ratio_bound, 20))
print("Simple R6 upper bound:", simple_ratio_bound)
print("Gap coefficient lower bound:", sp.N(gap_coefficient_bound, 20))
print("Elementary gap coefficient lower bound:", elementary_gap_bound)
print("Pisarski 1/N coefficient lower bound:", pisarski_bound, "=", sp.N(pisarski_bound, 20))
