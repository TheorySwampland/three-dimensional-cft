"""Rational certificates for the ordinary SQCD localization bounds."""

from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path


def log_ratio_interval(numerator, denominator, count=24):
    x = Q(numerator - denominator, numerator + denominator)
    partial = 2 * sum(x ** (2 * j + 1) / (2 * j + 1) for j in range(count))
    tail = 2 * x ** (2 * count + 1) / ((2 * count + 1) * (1 - x * x))
    return partial, partial + tail


def main():
    previous = run_path(Path(__file__).with_name("gauge-charge-continuation.py"))
    p_lo, p_hi, l_lo, l_hi, z_lo, z_hi = previous["constant_interval"]()
    k_lo = (4 * p_lo**2 * l_lo - 6 * z_hi) / 3
    k_hi = (4 * p_hi**2 * l_hi - 6 * z_lo) / 3
    root_lo = Q(1732050807568877, 10**15)
    root_hi = Q(1732050807568878, 10**15)
    assert root_lo**2 < 3 < root_hi**2

    # Concavity tangents to t_0 at a=2/3 and a=3/4.
    t23_hi = Q(80, 243) - 2 * root_lo / (27 * p_hi)
    d23_lo = Q(8, 729) * (root_lo * (20 * p_lo - 81 / p_lo) - 54)
    d23_hi = Q(8, 729) * (root_hi * (20 * p_hi - 81 / p_hi) - 54)
    t34_hi = Q(7, 16) - Q(11, 24) / p_hi
    d34_lo = 7 * p_lo / 8 - Q(11, 6) - 3 / p_lo
    d34_hi = 7 * p_hi / 8 - Q(11, 6) - 3 / p_hi
    assert d23_lo > 0 > d34_hi
    join = Q(3549, 5000)
    tangent_left_hi = t23_hi + (join - Q(2, 3)) * d23_hi
    tangent_right_hi = t34_hi + (join - Q(3, 4)) * d34_lo
    assert max(tangent_left_hi, tangent_right_hi) < Q(733, 2500)

    # Simple all-flavor theorem, n >= 2N.
    h_lo, h_hi = log_ratio_interval(11, 10)
    L_lo = l_lo - p_hi**2 / (750 * (1 - p_hi**2 / 800))
    A_lo = L_lo - Q(9, 10) * k_hi / p_lo**2
    delta_lo = 2 * A_lo + h_lo - 3 * k_hi / p_lo**4
    coefficient_lo = p_lo**4 * (L_lo + h_lo / 2) / (3 * (Q(1, 2) + 3 * p_hi**2 / 10))
    assert L_lo > 3 * p_hi**2 * h_hi / 10
    assert A_lo > 0 and delta_lo > Q(22981, 10**6)
    assert coefficient_lo > k_hi
    print(f"t_0(a) < 0.2932: certified at tangent join {join}")
    print(f"all n >= 2N: c_SQCD - k_s > {float(coefficient_lo - k_hi):.12f}")
    print(f"all n >= 2N: delta > {float(delta_lo):.12f}")

    # The n=2N-1 endpoint uses a=23/40 and the sharper stress bound.
    h_lo, _ = log_ratio_interval(23, 20)
    L_lo = l_lo - 99 * p_hi**2 / (32000 * (1 - 9 * p_hi**2 / 3200))
    L_hi = l_hi - 99 * p_lo**2 / (32000 * (1 - 9 * p_lo**2 / 3200))
    A_lo = L_lo - Q(2199, 2500) * k_hi / p_lo**2
    A_hi = L_hi - Q(2199, 2500) * k_lo / p_hi**2
    delta_lo = 2 * A_lo + h_lo - 3 * k_hi / p_lo**4
    assert delta_lo > Q(59037, 10**6)
    assert A_hi + l_hi < Q(756226, 10**6)
    assert l_lo > Q(693147, 10**6)
    polynomial_at_12 = Q(59037 * 12**2 - 756226 * 12 + 693147, 10**6)
    difference_at_12 = Q(118074 * 12 - 697189, 10**6)
    assert polynomial_at_12 > 0 and difference_at_12 > 0
    print("n=2N-1: D > (59037 N^2 - 756226 N + 693147)/1000000")
    print(f"N=12 lower gap: {polynomial_at_12}; subsequent differences increase")

    # Matched magnetic branch with two singlets of charge 1 <= v <= 3/2.
    beta_lo = Q(5, 4) - Q(13, 6) / p_lo
    beta_hi = Q(5, 4) - Q(13, 6) / p_hi
    alpha_lo = l_lo - 3 * k_hi * beta_hi / (2 * p_lo**2)
    alpha_hi = l_hi - 3 * k_lo * beta_lo / (2 * p_hi**2)
    B_hi = 3 * k_hi / p_lo**4
    z_lo = 3 * z_lo / (2 * p_hi**2)
    g_hi = 1 - 3 * k_lo / (4 * p_hi**2)
    assert Q(121099, 10**6) < alpha_lo <= alpha_hi < Q(121102, 10**6)
    assert B_hi < Q(206881, 10**6)
    assert z_lo > Q(182690, 10**6)
    assert g_hi < Q(489550, 10**6)
    assert 327768**2 - 4 * 35317 * 875837 < 0
    assert 488556 * 2 - 613720 > 0
    assert 2 * 121099 - 206881 + 3 * 182690 > 0
    assert 121099 - 206881 + 6 * 182690 - 489550 > 0
    print("magnetic branch: all-rank meson-compensated gap certified for 1 <= v <= 3/2")


if __name__ == "__main__":
    main()
