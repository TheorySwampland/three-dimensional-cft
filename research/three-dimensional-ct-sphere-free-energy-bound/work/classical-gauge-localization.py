# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Reproduce constants and Selberg amplitudes in classical-gauge-localization.md."""

import mpmath as mp


mp.mp.dps = 40


def selberg(n, alpha, beta):
    return mp.fprod(
        mp.gamma(alpha + j) * mp.gamma(beta + j) * mp.gamma(j + 2)
        / mp.gamma(alpha + beta + n + j - 1)
        for j in range(n)
    )


def partition(group, rank, flavor):
    n, m = rank, flavor
    if group == "USp":
        exponent, alpha, beta = n * (2 * n + 1 - 2 * m), mp.mpf("1.5"), m - 2 * n
    elif group == "SO_odd":
        exponent, alpha, beta = n * (2 * n - 1 - 2 * m) - m, mp.mpf("1.5"), m - 2 * n + 1
    elif group == "SO_even":
        exponent, alpha, beta = 1 + n * (2 * n - 3 - 2 * m), mp.mpf("0.5"), m - 2 * n + 2
    else:
        raise ValueError(group)
    return mp.power(2, exponent) * selberg(n, alpha, beta) / (mp.pi**n * mp.factorial(n))


k_scalar = (4 * mp.pi**2 * mp.log(2) - 6 * mp.zeta(3)) / 3
c_abelian = 4 * mp.pi**4 * mp.log(2) / (3 * (mp.pi**2 + 2))
print("k_scalar", mp.nstr(k_scalar, 24))
print("common_classical_coefficient", mp.nstr(c_abelian, 24))


def symplectic_stress_upper(rank, flavor):
    n, m = rank, flavor
    return 3 * n / mp.pi**4 * (
        2 * n + 1 + m * mp.pi**2 / 2
        - (mp.pi**2 / 2 - 2) * m * (2 * n + 1) / (2 * m - 1)
    )


print("refined symplectic comparison F_lower - c_Ab * C_T_upper")
for n, m in [(1, 3), (1, 4), (2, 5), (3, 7)]:
    energy_lower = n * (2 * m - 1) * mp.log(2)
    comparison = energy_lower - c_abelian * symplectic_stress_upper(n, m)
    print(n, m, mp.nstr(comparison, 24))

illustrative_f = mp.log(12 * mp.pi)
illustrative_ct = 16 / (5 * mp.pi**2) - 3 / mp.pi**4
print("USp(2), M=3: F, C_T, scalar slack")
print(*(mp.nstr(value, 24) for value in [
    illustrative_f, illustrative_ct, illustrative_f - k_scalar * illustrative_ct
]))

print("normalized threshold amplitudes 2^H Z")
for n in [1, 2, 3]:
    for group, m, representation_dimension in [
        ("USp", 2 * n + 1, 2 * n),
        ("SO_odd", 2 * n, 2 * n + 1),
        ("SO_even", 2 * n - 1, 2 * n),
    ]:
        normalized = mp.power(2, representation_dimension * m) * partition(group, n, m)
        print(group, n, m, mp.nstr(normalized, 20))
