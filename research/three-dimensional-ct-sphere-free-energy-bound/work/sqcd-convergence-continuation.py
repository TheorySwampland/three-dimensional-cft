"""Exact certificates for convergence-preserving ordinary SQCD bounds.

All polynomial signs use rational Bernstein coefficients on fixed intervals.
There is no matrix-integral, charge, or rank scan.
"""

from fractions import Fraction as Q
from math import comb
from pathlib import Path
from runpy import run_path


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return result


def power(polynomial, exponent):
    result = [1]
    for _ in range(exponent):
        result = multiply(result, polynomial)
    return result


def bernstein(polynomial, left, right):
    degree = len(polynomial) - 1
    width = right - left
    translated = [
        width**j * sum(Q(polynomial[k]) * comb(k, j) * left ** (k - j)
                       for k in range(j, degree + 1))
        for j in range(degree + 1)
    ]
    return [
        sum(translated[k] * Q(comb(j, k), comb(degree, k)) for k in range(j + 1))
        for j in range(degree + 1)
    ]


def log_ratio_interval(numerator, denominator, count=24):
    x = Q(numerator - denominator, numerator + denominator)
    partial = 2 * sum(x ** (2 * j + 1) / (2 * j + 1) for j in range(count))
    tail = 2 * x ** (2 * count + 1) / ((2 * count + 1) * (1 - x * x))
    return partial, partial + tail


def main():
    # Root comparison: q^3(1-q)(1+...+q^4)^12/(1+...+q^5)^11 <= (6/7)^12.
    polynomial = [6**12 * x for x in power([1] * 6, 11)]
    subtract = multiply([0, 0, 0, 1, -1], power([1] * 5, 12))
    for index, coefficient in enumerate(subtract):
        polynomial[index] -= 7**12 * coefficient
    assert len(polynomial) - 1 == 55
    for left, right in [(Q(0), Q(1, 2)), (Q(1, 2), Q(1))]:
        coefficients = bernstein(polynomial, left, right)
        assert min(coefficients) >= 6**12
        print(f"root polynomial: 56 positive Bernstein coefficients on [{left}, {right}]")

    # Endpoint charge estimate: x exp(-2 pi x) - rho x^2 < 1/25 for rho >= 37/20.
    quartic = [Q(1, 25), Q(-94, 125), Q(6547, 2500), Q(1147, 100), Q(35557, 1000)]
    for left, right in [(Q(0), Q(1, 20)), (Q(1, 20), Q(1, 10))]:
        assert min(bernstein(quartic, left, right)) > 0
    derivative_at_cut = sum(i * quartic[i] * Q(1, 10) ** (i - 1) for i in range(1, 5))
    assert derivative_at_cut == Q(32261, 125000) > 0
    # All coefficients of the second derivative are positive, hence the derivative increases.
    assert all(i * (i - 1) * quartic[i] > 0 for i in range(2, 5))
    assert Q(28471, 88800) * Q(25, 8) > 1
    print("physical charge endpoint: quartic and large-x derivative certificates passed")

    previous = run_path(Path(__file__).with_name("gauge-charge-continuation.py"))
    p_lo, p_hi, l_lo, l_hi, z_lo, z_hi = previous["constant_interval"]()
    k_lo = (4 * p_lo**2 * l_lo - 6 * z_hi) / 3
    k_hi = (4 * p_hi**2 * l_hi - 6 * z_lo) / 3
    h_lo, h_hi = log_ratio_interval(7, 6)
    L_lo = l_lo - 17 * p_hi**2 / 3000 - 29 * p_hi**4 / 2880000
    L_hi = l_hi - 17 * p_lo**2 / 3000 - 29 * p_lo**4 / 2880000
    T = Q(733, 2500)
    x = Q(37, 20)
    A_lo = L_lo - 3 * k_hi * T / p_lo**2
    delta_lo = x * A_lo + h_lo - 3 * k_hi / p_lo**4
    coefficient_lo = p_lo**4 * (x * L_lo + h_lo) / (3 * (1 + x * p_hi**2 * T))
    coefficient_hi = p_hi**4 * (x * L_hi + h_hi) / (3 * (1 + x * p_lo**2 * T))
    assert A_lo > 0 and delta_lo > Q(16784, 10**6)
    assert L_lo > p_hi**2 * T * h_hi
    assert coefficient_lo > Q(34, 5) > k_hi
    # The earlier n >= 2N theorem has a stronger coefficient.
    old_h_lo, _ = log_ratio_interval(11, 10)
    old_L_lo = l_lo - p_hi**2 / (750 * (1 - p_hi**2 / 800))
    old_coefficient_lo = p_lo**4 * (old_L_lo + old_h_lo / 2) / (3 * (Q(1, 2) + 3 * p_hi**2 / 10))
    assert coefficient_hi < old_coefficient_lo
    # Positive derivative at the monopole unitarity wall a_v <= 20/37 < 11/20.
    assert Q(11, 200) * p_hi**2 / (1 - p_hi**2 / 800) < 1
    print(f"unified coefficient: [{float(coefficient_lo):.12f}, {float(coefficient_hi):.12f}]")
    print(f"unified coefficient minus k_s > {float(coefficient_lo - k_hi):.12f}")
    print(f"new-band rank-squared gap > {float(delta_lo):.12f}")


if __name__ == "__main__":
    main()
