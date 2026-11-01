# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Illustrate the analytic Abelian N=4 localization bound.

Run from the repository root:
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/abelian-localization.py
The arbitrary-charge-matrix proof is in abelian-localization.md.
"""

import json

import mpmath as mp


mp.mp.dps = 50
K_SCALAR = (4 * mp.pi**2 * mp.log(2) - 6 * mp.zeta(3)) / 3
K_ABELIAN = 4 * mp.pi**4 * mp.log(2) / (3 * (mp.pi**2 + 2))


def hyper(x):
    return 1 / (2 * mp.cosh(mp.pi * x))


def insertion(x):
    return (
        mp.pi**2 / 4 * (1 + 4 * x**2) / mp.cosh(mp.pi * x) ** 2
        + mp.pi * x * mp.tanh(mp.pi * x)
    )


def abelian_example(charges):
    def weight(sigma):
        return mp.fprod(hyper(q * sigma) for q in charges)

    partition = 2 * mp.quad(weight, [0, 1, mp.inf])
    numerator = 2 * mp.quad(
        lambda sigma: weight(sigma) * mp.fsum(insertion(q * sigma) for q in charges),
        [0, 1, mp.inf],
    )
    energy = -mp.log(partition)
    charge = 3 * numerator / (mp.pi**4 * partition)
    return {
        "charge_vector": charges,
        "F": mp.nstr(energy, 25),
        "C_T": mp.nstr(charge, 25),
        "F_minus_ks_CT": mp.nstr(energy - K_SCALAR * charge, 25),
        "F_minus_kAb_CT": mp.nstr(energy - K_ABELIAN * charge, 25),
    }


print(json.dumps({
    "k_scalar": mp.nstr(K_SCALAR, 25),
    "k_abelian": mp.nstr(K_ABELIAN, 25),
    "gap_lower_bound_per_hyper": mp.nstr(
        mp.log(2) - K_SCALAR * (3 / (4 * mp.pi**2) + 3 / (2 * mp.pi**4)), 25
    ),
    "example": [abelian_example(q) for q in [[1], [1, 1], [2, 2], [2, 3], [1, 2, 3]]],
}, indent=2))
