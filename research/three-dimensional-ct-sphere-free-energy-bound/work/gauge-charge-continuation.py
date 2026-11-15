"""Exact rational certificates for the vectorlike charge continuation.

Run with uv run. No matrix-integral scan is performed.
"""

from fractions import Fraction as Q


def alternating_interval(term, count):
    partial = sum(((-1) ** j) * term(j) for j in range(count))
    next_partial = partial + ((-1) ** count) * term(count)
    return min(partial, next_partial), max(partial, next_partial)


def arctan_interval(inverse, count):
    return alternating_interval(
        lambda j: Q(1, (2 * j + 1) * inverse ** (2 * j + 1)), count
    )


def constant_interval():
    a_lo, a_hi = arctan_interval(5, 24)
    b_lo, b_hi = arctan_interval(239, 8)
    pi_lo, pi_hi = 16 * a_lo - 4 * b_hi, 16 * a_hi - 4 * b_lo
    count = 24
    log_lo = 2 * sum(Q(1, (2 * j + 1) * 3 ** (2 * j + 1)) for j in range(count))
    log_hi = log_lo + Q(9, 4 * (2 * count + 1) * 3 ** (2 * count + 1))
    # The elementary integral test brackets the positive zeta tail.
    count = 512
    zeta_partial = sum(Q(1, j**3) for j in range(1, count + 1))
    zeta_lo = zeta_partial + Q(1, 2 * (count + 1) ** 2)
    zeta_hi = zeta_partial + Q(1, 2 * count**2)
    return pi_lo, pi_hi, log_lo, log_hi, zeta_lo, zeta_hi


def main():
    p_lo, p_hi, l_lo, l_hi, z_lo, z_hi = constant_interval()
    k_lo = (4 * p_lo**2 * l_lo - 6 * z_hi) / 3
    k_hi = (4 * p_hi**2 * l_hi - 6 * z_lo) / 3
    c12_lo = 1620 * p_lo**4 * l_lo / (5670 + p_hi**2 * (p_hi**2 + 1065))
    cstar_lo = 2 * p_lo**4 * l_lo / (3 * (Q(50, 51) + 4 * p_hi**2 / 9 + Q(4, 3)))
    beta_hi = Q(5, 4) - Q(13, 6) / p_hi
    a_lo = l_lo - 3 * k_hi * beta_hi / (2 * p_lo**2)
    b_hi = 3 * k_hi / p_lo**4
    assert c12_lo > k_hi
    assert cstar_lo > k_hi
    assert a_lo > Q(121099, 10**6)
    assert b_hi < Q(206881, 10**6)
    assert l_hi < Q(693148, 10**6)
    print(f"k_s interval: [{float(k_lo):.14f}, {float(k_hi):.14f}]")
    print(f"c_12 - k_s > {float(c12_lo - k_hi):.14f}")
    print(f"c_star - k_s > {float(cstar_lo - k_hi):.14f}")
    print("Half-strip certificate: (35317 N^2 - 814247 N + 693148)/1000000")
    at_23 = Q(35317 * 23**2 - 814247 * 23 + 693148, 10**6)
    difference_at_23 = Q(70634 * 23 - 778930, 10**6)
    assert at_23 > 0 and difference_at_23 > 0
    print(f"N=23 lower gap: {at_23}; subsequent differences increase from {difference_at_23}")


if __name__ == "__main__":
    main()
