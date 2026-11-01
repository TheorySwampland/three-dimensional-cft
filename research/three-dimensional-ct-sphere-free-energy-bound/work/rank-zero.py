# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Reproduce the rank-zero family calculation in computable-family.md.

Run: uv run research/three-dimensional-ct-sphere-free-energy-bound/work/rank-zero.py
The analytic proof does not depend on this numerical quadrature.
"""

import mpmath as mp


mp.mp.dps = 40
K_SCALAR = (4 * mp.pi**2 * mp.log(2) - 6 * mp.zeta(3)) / 3
ROTATION = mp.exp(-mp.j * mp.pi / 4)


def sphere_free_energy(k):
    return -mp.log(mp.sqrt(mp.mpf(2) / k) * mp.sin(mp.pi / (4 * k)))


def central_charge(k):
    if k == 2:
        return 3 / mp.pi**2 - 3 * (1 + mp.sqrt(2)) / mp.pi**3

    def gaussian(t):
        return ROTATION * mp.exp(-k * t**2 / (2 * mp.pi))

    denominator = mp.quad(
        lambda t: gaussian(t) * (mp.cosh(ROTATION * t) - 1),
        [-mp.inf, 0, mp.inf],
    )
    numerator = mp.quad(
        lambda t: gaussian(t) * mp.tanh(ROTATION * t / 2) ** 2,
        [-mp.inf, 0, mp.inf],
    )
    return 3 / mp.pi**2 * mp.re(numerator / denominator)


def central_charge_upper_bound(k):
    return 3 / (8 * mp.pi * k * mp.sin(mp.pi / (4 * k)))


print("k | F | C_T | F-k_s C_T | analytic lower bound on slack")
for level in [2, 3, 4, 5, 6, 10, 20, 100]:
    energy = sphere_free_energy(level)
    charge = central_charge(level)
    bound = charge if level == 2 else central_charge_upper_bound(level)
    values = [energy, charge, energy - K_SCALAR * charge, energy - K_SCALAR * bound]
    print(str(level) + " | " + " | ".join(mp.nstr(value, 16) for value in values))

minimal_energy = -mp.log(mp.sqrt((5 - mp.sqrt(5)) / 10))
minimal_charge = (
    3 / (8 * mp.pi**2)
    * mp.mpf(8) / 25
    * (8 - 5 * mp.sqrt(5 + 2 * mp.sqrt(5)) / mp.pi)
)
print("T_min: F, C_T, slack")
print(" | ".join(mp.nstr(x, 16) for x in [
    minimal_energy, minimal_charge, minimal_energy - K_SCALAR * minimal_charge
]))
