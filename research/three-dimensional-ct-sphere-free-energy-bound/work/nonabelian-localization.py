# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Evaluate the exact SQCD sphere value and analytic bounds; no quadrature."""

import mpmath as mp


mp.mp.dps = 50
K_SCALAR = (4 * mp.pi**2 * mp.log(2) - 6 * mp.zeta(3)) / 3
C_UNIFORM = 4 * mp.pi**4 * mp.log(2) / (3 * (mp.pi**2 + 2))


def sphere_free_energy(rank, flavor):
    if rank < 1 or flavor < 2 * rank:
        raise ValueError("Require rank>=1 and flavor>=2*rank.")
    alpha = mp.mpf(flavor) / 2 - rank + 1
    log_z = -rank * mp.log(2 * mp.pi)
    log_z += mp.fsum(
        2 * mp.loggamma(alpha + j) + mp.loggamma(j + 1)
        - mp.loggamma(2 * alpha + rank + j - 1)
        for j in range(rank)
    )
    return -log_z


def stress_upper_bound(rank, flavor):
    return 3 / mp.pi**4 * (rank**2 + rank * flavor * mp.pi**2 / 4)


print("uniform F/C_T lower bound:", mp.nstr(C_UNIFORM, 30))
print("N M | exact F | F lower bound | C_T upper bound | slack lower bound")
for rank, flavor in [(1, 2), (2, 4), (3, 6), (4, 8), (3, 9), (10, 20)]:
    energy = sphere_free_energy(rank, flavor)
    energy_bound = rank * flavor * mp.log(2) + mp.log(mp.pi / 2)
    stress_bound = stress_upper_bound(rank, flavor)
    gap_bound = energy_bound - K_SCALAR * stress_bound
    print(f"{rank} {flavor} | " + " | ".join(mp.nstr(value, 18) for value in
          [energy, energy_bound, stress_bound, gap_bound]))
