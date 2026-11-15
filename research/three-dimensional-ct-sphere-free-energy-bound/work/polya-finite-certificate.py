# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Outward-interval certificate for T[SU(q)], 5 <= q <= 511.

Implements equations (4), (8), and (10)--(13) of polya-finite-norm.md.
It bounds the stress response; it does not numerically integrate that response.
"""

import argparse
import json
from pathlib import Path

from mpmath import iv


def decimal_floor(interval, digits=12):
    """Print its lower dyadic endpoint, rounded down using integer arithmetic."""
    sign, mantissa, exponent, _ = interval._mpi_[0]
    scaled = (-1 if sign else 1) * mantissa * 10**digits
    if exponent >= 0:
        scaled <<= exponent
    else:
        scaled //= 1 << (-exponent)
    prefix = "-" if scaled < 0 else ""
    whole, fraction = divmod(abs(scaled), 10**digits)
    return f"{prefix}{whole}.{fraction:0{digits}d}"


def minimum_endpoint(candidates):
    """Choose the least outward upper endpoint by comparing interval points."""
    answer = candidates[0].b
    for value in candidates[1:]:
        if value.b < answer:
            answer = value.b
    return answer


def certificate(first, last, dps):
    iv.dps = dps
    one = iv.mpf(1)
    pi = iv.pi
    log_two = iv.ln(2)
    alpha_upper = iv.mpf(207) / 1000

    # A positive finite zeta sum is a rigorous lower bound on zeta(3).
    zeta_lower = sum((one / k**3 for k in range(1, 33)), iv.mpf(0))
    alpha_enclosure = (4 * pi**2 * log_two - 6 * zeta_lower) / pi**4
    if not alpha_enclosure.b < alpha_upper.a:
        raise ArithmeticError("The claimed rational upper bound on alpha failed.")

    a_zero = pi**2 / 4
    a_l1 = 4 * pi**2 / 3
    b_l1 = 2 * pi**2 / 3
    a_l2_squared = 16 * pi**4 / 45 - 4 * pi**2 / 3
    if not a_l2_squared.a > 0:
        raise ArithmeticError("The top-insertion norm is not positive.")

    # Lower endpoints preserve the lower-bound direction in (9).
    lower_a = {}
    lower_b = {}
    for p in range(1, last):
        factor = iv.sqrt(3 * pi) / (2 * iv.sqrt(p))
        lower_a[p] = (factor * (iv.mpf(4) / 3 - iv.mpf(3) / (5 * p))).a
        lower_b[p] = (factor * (iv.mpf(2) / 3 - iv.mpf(2) / (5 * p))).a

    log_factorial = iv.mpf(0)
    sphere = iv.mpf(0)
    log_two_pi = iv.ln(2 * pi)
    worst = {}
    contour_numerator = (2, 3, 4, 5, 6)

    for q in range(2, last + 1):
        log_factorial += iv.ln(q - 1)
        sphere += (q - 1) * log_two_pi + log_factorial
        if q < first:
            continue

        # h = numerator / (2 q), so all contour choices are specified rationally.
        contours = []
        for numerator in contour_numerator:
            h = iv.mpf(numerator) / (2 * q)
            s = iv.exp(-h)
            delta = 1 - s
            angle = iv.atan2(iv.sqrt(delta), iv.sqrt(s))
            angular_b = 1 - (2 * iv.sqrt(s * delta) - 2 * s * angle) / (pi * delta)
            angular_a = 2 / delta - angular_b
            prefactor_large_rank = iv.exp(h * q - 1) / h
            contours.append((numerator, h, angular_a, angular_b, prefactor_large_rank))

        density_upper = {}
        for r in range(1, q):
            p = q - r
            choices = []
            for numerator, h, angular_a, angular_b, prefactor_large_rank in contours:
                # This branch uses the exact rational test h*r <= 1.
                if numerator * r <= 2 * q:
                    prefactor = r * iv.exp(h * p)
                else:
                    prefactor = prefactor_large_rank
                choices.append(prefactor / pi**2 * (angular_a / (2 * p) + log_two * angular_b))
            density_upper[r] = minimum_endpoint(choices)

        response = iv.mpf(q * (q - 1)) / 2
        for r in range(1, q):
            p = q - r
            refined_root = b_l1 * density_upper[r] - r * lower_b[p]
            root_upper = minimum_endpoint([iv.mpf(r * (r - 1)), refined_root])
            if root_upper < 0:
                raise ArithmeticError(f"Negative upper bound for root term at q={q}, r={r}.")
            response += root_upper

        for r in range(1, q - 1):
            p = q - r
            covariance_upper = a_zero - (lower_a[p] + lower_a[p - 1]) / 2
            if not covariance_upper.a >= 0:
                raise ArithmeticError(f"Unresolved covariance sign at q={q}, r={r}.")
            refined_edge = (
                a_l1 * iv.sqrt(density_upper[r] * density_upper[r + 1])
                + iv.sqrt(r * (r + 1)) * covariance_upper
            )
            response += minimum_endpoint([a_zero * r * (r + 1), refined_edge])

        response += q * minimum_endpoint([
            a_zero * (q - 1),
            iv.sqrt(a_l2_squared * density_upper[q - 1]),
        ])
        response_upper = response.b
        gap = (sphere - alpha_upper * response_upper).a
        if not gap > 0:
            raise ArithmeticError(f"Rank q={q} is not certified: gap lower endpoint {gap}.")

        metrics = {
            "absolute_gap": gap,
            "gap_divided_by_q_squared": (gap / q**2).a,
            "gap_divided_by_sphere_energy": (gap / sphere.b).a,
        }
        for name, value in metrics.items():
            if name not in worst or value < worst[name][1]:
                worst[name] = (q, value)

    return {
        "certified": True,
        "first_rank": first,
        "last_rank": last,
        "rank_count": last - first + 1,
        "interval_decimal_precision": dps,
        "alpha_upper_bound": "207/1000",
        "contour_h_times_q": ["1", "3/2", "2", "5/2", "3"],
        "display_rule": "Every displayed gap lower bound is rounded down to 12 decimal places.",
        "worst_lower_bound": {
            name: {"rank": rank, "lower_bound": decimal_floor(value)}
            for name, (rank, value) in worst.items()
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, default=5)
    parser.add_argument("--last", type=int, default=511)
    parser.add_argument("--dps", type=int, default=50)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not 5 <= args.first <= args.last <= 511:
        parser.error("Require 5 <= first <= last <= 511.")
    if args.dps < 30:
        parser.error("Require at least 30 interval decimal digits.")
    result = certificate(args.first, args.last, args.dps)
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered)
    print(rendered, end="")
