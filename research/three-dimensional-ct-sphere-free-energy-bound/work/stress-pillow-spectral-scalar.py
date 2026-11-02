"""Scalar spectral part of the pillow Hessian on a Berger sphere.

Run with:
    uv run --with mpmath stress-pillow-spectral-scalar.py
"""

import argparse
import json

import mpmath as mp


def evaluate(terms: int, precision: int) -> dict:
    mp.mp.dps = precision
    q = mp.mpf(1) / 4
    scalar_f = mp.log(2) / 8 - 3 * mp.zeta(3) / (16 * mp.pi**2)
    logarithmic_sum_1 = mp.mpf(0)
    logarithmic_sum_2 = mp.mpf(0)
    harmonic = mp.mpf(0)
    for k in range(terms):
        if k:
            harmonic += mp.mpf(1) / k
        logarithmic_sum_1 += q**k * (
            -2 * mp.diff(mp.zeta, 2 * k + 2)
            - harmonic * mp.zeta(2 * k + 2)
        )
        logarithmic_sum_2 += q**k * (
            -2 * (k + 1) * mp.diff(mp.zeta, 2 * k + 4)
            - ((k + 1) * harmonic - k) * mp.zeta(2 * k + 4)
        )

    zeta_prime_0 = -2 * scalar_f
    zeta_prime_1 = -mp.log(4) - q * logarithmic_sum_1
    zeta_prime_2 = -logarithmic_sum_1 - q * logarithmic_sum_2
    hessian = (
        mp.pi**2 / 8
        - mp.mpf(14) / 15 * zeta_prime_0
        + zeta_prime_1 / 5
        + zeta_prime_2 / 2
    )

    # Bounds use H_k <= k, zeta(2k+a) <= zeta(2), and
    # |zeta'(2k+a)| <= |zeta'(2)| for a >= 2.
    tail_0 = q**terms / (1 - q)
    tail_1 = q**terms * (terms / (1 - q) + q / (1 - q) ** 2)
    tail_2 = q**terms * (
        terms**2 / (1 - q)
        + 2 * terms * q / (1 - q) ** 2
        + q * (1 + q) / (1 - q) ** 3
    )
    bound_1 = 2 * abs(mp.diff(mp.zeta, 2)) * tail_0 + mp.zeta(2) * tail_1
    bound_2 = (
        2 * abs(mp.diff(mp.zeta, 2)) * (tail_1 + tail_0)
        + mp.zeta(2) * tail_2
    )
    hessian_tail_bound = mp.mpf(11) / 20 * bound_1 + bound_2 / 8
    result = {
        "terms": terms,
        "precision_decimal": precision,
        "mu_times_radius": 1,
        "free_scalar_F_second_metric_derivative": -mp.pi**2 / 32,
        "spectral_zeta_prime_0": zeta_prime_0,
        "spectral_zeta_prime_1": zeta_prime_1,
        "spectral_zeta_prime_2": zeta_prime_2,
        "logarithmic_sum_1": logarithmic_sum_1,
        "logarithmic_sum_2": logarithmic_sum_2,
        "trace_log_squared_second_metric_derivative": hessian,
        "series_truncation_bound": hessian_tail_bound,
        "scale_log_mu_squared_R_squared_coefficient": mp.pi**2 / 8,
        "qualification": (
            "The tail bound covers series truncation, not floating-point rounding. "
            "This is a Berger-sphere spectral Hessian, not a flat-space C_T contribution. "
            "The flat pillow square completion does not apply unchanged on the round sphere."
        ),
    }
    return {
        key: mp.nstr(value, precision - 10) if isinstance(value, mp.mpf) else value
        for key, value in result.items()
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--terms", type=int, default=120)
    parser.add_argument("--precision", type=int, default=90)
    args = parser.parse_args()
    print(json.dumps(evaluate(args.terms, args.precision), indent=2))
