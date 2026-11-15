# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Outward interval certificate for the compact ADHM kernel inequality.

The analytic portions t <= 1 and t >= 4 are in fermi-gas-bound.md.
This program proves the remaining t interval and the seven low-rank gaps.
It evaluates no matrix-model integral.
"""

import argparse
import json
from pathlib import Path

from mpmath import iv


def lower_decimal(value, digits=12):
    """Round the lower dyadic endpoint down by exact integer arithmetic."""
    sign, mantissa, exponent, _ = value._mpi_[0]
    scaled = (-1 if sign else 1) * mantissa * 10**digits
    if exponent >= 0:
        scaled <<= exponent
    else:
        scaled //= 1 << (-exponent)
    prefix = "-" if scaled < 0 else ""
    whole, fractional = divmod(abs(scaled), 10**digits)
    return f"{prefix}{whole}.{fractional:0{digits}d}"


def certify(dps):
    iv.dps = dps
    pi = iv.pi
    log_two = iv.ln(2)
    alpha_upper = iv.mpf(207) / 1000
    zeta_lower = sum((iv.mpf(1) / n**3 for n in range(1, 33)), iv.mpf(0))
    alpha_enclosure = (4 * pi**2 * log_two - 6 * zeta_lower) / pi**4
    if not alpha_enclosure.b < alpha_upper.a:
        raise ArithmeticError("Failed to certify alpha < 207/1000.")

    # Exact rational boxes cover [1,4] without a gap. Endpoint division is
    # outward; iv.mpf([left.a,right.b]) encloses each whole rational box.
    denominator = 1000
    weakest_kernel = None
    weakest_box = None
    for numerator in range(denominator, 4 * denominator):
        left = iv.mpf(numerator) / denominator
        right = iv.mpf(numerator + 1) / denominator
        t = iv.mpf([left.a, right.b])
        y = iv.exp(-t)
        kernel_a = (pi**2 + t**2) * y / (1 + y) ** 2
        kernel_b = t**2 * y / (1 - y) ** 2
        margin = 1 + iv.mpf(48) / 5 * y - kernel_a - kernel_b
        lower = margin.a
        if not lower > 0:
            raise ArithmeticError(f"Uncertified kernel box {numerator}/{denominator}.")
        if weakest_kernel is None or lower < weakest_kernel:
            weakest_kernel = lower
            weakest_box = numerator

    # For M >= 1 the gap is weakest at M=1 because this slope is positive.
    slope_lower = (log_two - alpha_upper * pi**2 / 4).a
    if not slope_lower > 0:
        raise ArithmeticError("Uncertified fundamental-flavor slope.")
    if not (iv.mpf(24) / 5 * alpha_upper).b < 1:
        raise ArithmeticError("Pair-potential coefficient is too large.")

    log_factorial = iv.mpf(0)
    gap_record = {}
    for rank in range(1, 8):
        log_factorial += iv.ln(rank)
        gap_lower = (log_factorial + rank * (2 * slope_lower - alpha_upper * rank)).a
        if not gap_lower > 0:
            raise ArithmeticError(f"Uncertified low rank {rank}.")
        gap_record[str(rank)] = lower_decimal(gap_lower)

    return {
        "certified": True,
        "interval_decimal_precision": dps,
        "kernel_interval": [1, 4],
        "kernel_box_count": 3 * denominator,
        "kernel_box_width": "1/1000",
        "kernel_weakest_box": [f"{weakest_box}/1000", f"{weakest_box + 1}/1000"],
        "kernel_margin_lower_bound": lower_decimal(weakest_kernel),
        "alpha_upper_bound": "207/1000",
        "low_rank_gap_lower_bound": gap_record,
        "display_rule": "Every displayed lower bound is rounded down to 12 decimal places.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dps", type=int, default=50)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.dps < 30:
        parser.error("Require at least 30 interval decimal digits.")
    rendered = json.dumps(certify(args.dps), indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered)
    print(rendered, end="")
