# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Outward-interval proof of the rank-two physical tilted-link 4/3 majorant.

Floating-point arithmetic selects bisection directions only. Every accepted box
is checked with mpmath.iv, and each closed unit cube must be fully covered.
See tilted-link-majorant.md for the ordering sectors and analytic reductions.
"""

import argparse
from fractions import Fraction
import json
import math
from pathlib import Path

from mpmath import iv


ALPHA_FLOAT = 0.207
PI_SQUARED_FLOAT = 9.87
SECTOR_NAME = ("XXYY", "XYXY", "XYYX")


def decimal_endpoint(interval, *, upper=False, digits=12):
    """Round the chosen exact dyadic endpoint outward using integer arithmetic."""
    sign, mantissa, exponent, _ = interval._mpi_[int(upper)]
    numerator = (-1 if sign else 1) * mantissa * 10**digits
    denominator = 1
    if exponent >= 0:
        numerator <<= exponent
    else:
        denominator <<= -exponent
    scaled = -((-numerator) // denominator) if upper else numerator // denominator
    prefix = "-" if scaled < 0 else ""
    whole, fraction = divmod(abs(scaled), 10**digits)
    return f"{prefix}{whole}.{fraction:0{digits}d}"


def float_a(t):
    if t == 0:
        return 0.0
    logarithm = math.log(t)
    return (PI_SQUARED_FLOAT + logarithm**2) * t / (1 + t)**2


def float_b(t):
    if t == 0:
        return 0.0
    if t == 1:
        return 1.0
    logarithm = math.log(t)
    return logarithm**2 * t / (1 - t)**2


def interval_a(t):
    t = t.b  # a(t) increases on [0,1].
    if t == 0:
        return iv.mpf(0)
    return ((iv.mpf(987) / 100 + iv.ln(t)**2) * t / (1 + t)**2).b


def interval_b(t):
    t = t.b  # b(t) increases on [0,1].
    if t == 0:
        return iv.mpf(0)
    if t == 1:
        return iv.mpf(1)
    return (iv.ln(t)**2 * t / (1 - t)**2).b


def components(box, sector, *, intervals):
    convert = iv.mpf if intervals else float
    pl, pu, ql, qu, rl, ru = map(convert, box)
    a = interval_a if intervals else float_a
    b = interval_b if intervals else float_b

    # eta = Q/P increases in p,r. It decreases in q in XXYY and
    # increases in q in the other sectors. These are its exact corner minima.
    if sector == 0:
        denominator = (1 + pl * qu * rl) * (1 + qu)
        eta = (1 + pl * qu) * (1 + qu * rl) / denominator
        complement = qu * (1 - pl) * (1 - rl) / denominator
        aa = a(pu * qu) + a(qu * ru)
        bb = a(pu * qu * ru) + a(qu)
        ss = b(pu) + b(ru)
    elif sector == 1:
        denominator = (1 + pl * ql * rl) * (1 + ql)
        eta = ql * (1 + pl) * (1 + rl) / denominator
        complement = (1 - pl * ql) * (1 - ql * rl) / denominator
        aa = a(pu) + a(ru)
        bb = a(pu * qu * ru) + a(qu)
        ss = b(pu * qu) + b(qu * ru)
    else:
        denominator = (1 + pl * ql) * (1 + ql * rl)
        eta = ql * (1 + pl) * (1 + rl) / denominator
        complement = (1 - ql) * (1 - pl * ql * rl) / denominator
        aa = a(pu) + a(ru)
        bb = a(pu * qu) + a(qu * ru)
        ss = b(pu * qu * ru) + b(qu)

    if intervals:
        return eta.a, complement.b, aa.b, bb.b, ss.b
    return eta, complement, aa, bb, ss


def box_bound(box, sector, *, intervals):
    eta, complement, aa, bb, ss = components(box, sector, intervals=intervals)
    if intervals:
        alpha = iv.mpf(207) / 1000
        result = complement * iv.exp(alpha * ss) / (
            iv.exp(-alpha * bb) + eta * iv.exp(-alpha * aa)
        )
        return result.b
    return complement * math.exp(ALPHA_FLOAT * ss) / (
        math.exp(-ALPHA_FLOAT * bb) + eta * math.exp(-ALPHA_FLOAT * aa)
    )


def children(box, axis):
    middle = (box[2 * axis] + box[2 * axis + 1]) / 2
    if middle == box[2 * axis] or middle == box[2 * axis + 1]:
        raise ArithmeticError("Bisection exhausted exact floating-point endpoints.")
    left, right = list(box), list(box)
    left[2 * axis + 1] = middle
    right[2 * axis] = middle
    return tuple(left), tuple(right)


def choose_children(box, sector):
    # This heuristic never accepts a box or establishes an inequality.
    choice = []
    for axis in range(3):
        left, right = children(box, axis)
        lb = box_bound(left, sector, intervals=False)
        rb = box_bound(right, sector, intervals=False)
        score = max(lb, rb) + 0.1 * (lb + rb)
        choice.append((score, axis, left, right))
    _, _, left, right = min(choice)
    return left, right


def certify_sector(sector, maximum_boxes):
    threshold = iv.mpf(4) / 3
    pending = [((0.0, 1.0, 0.0, 1.0, 0.0, 1.0), 0)]
    visited = leaves = maximum_depth = 0
    volume = Fraction(0)
    largest_upper = iv.mpf(0)
    smallest_margin = threshold.a

    while pending:
        box, depth = pending.pop()
        visited += 1
        if visited > maximum_boxes:
            raise ArithmeticError(f"Unresolved {SECTOR_NAME[sector]} cube: box limit reached.")
        if depth > 60:
            raise ArithmeticError(f"Unresolved {SECTOR_NAME[sector]} cube: depth limit reached.")
        upper = box_bound(box, sector, intervals=True)
        margin = (threshold - upper).a
        if margin > 0:
            leaves += 1
            maximum_depth = max(maximum_depth, depth)
            cell_volume = Fraction(1)
            for axis in range(3):
                cell_volume *= Fraction(box[2 * axis + 1]) - Fraction(box[2 * axis])
            volume += cell_volume
            if upper > largest_upper:
                largest_upper = upper
            if margin < smallest_margin:
                smallest_margin = margin
            continue
        left, right = choose_children(box, sector)
        pending.append((left, depth + 1))
        pending.append((right, depth + 1))

    if volume != 1:
        raise ArithmeticError(f"Incomplete {SECTOR_NAME[sector]} cube: certified volume {volume}.")
    return {
        "sector": SECTOR_NAME[sector],
        "visited_box_count": visited,
        "certified_leaf_count": leaves,
        "maximum_bisection_depth": maximum_depth,
        "exact_certified_volume": str(volume),
        "largest_leaf_upper_bound": decimal_endpoint(largest_upper, upper=True),
        "smallest_leaf_margin_below_4_over_3": decimal_endpoint(smallest_margin),
    }


def certificate(dps, maximum_boxes):
    iv.dps = dps
    alpha = iv.mpf(207) / 1000
    pi_squared_upper = iv.mpf(987) / 100
    partial_zeta = sum((iv.mpf(1) / k**3 for k in range(1, 33)), iv.mpf(0))
    physical_alpha_upper = (
        (4 * iv.pi**2 * iv.ln(2) - 6 * partial_zeta) / iv.pi**4
    ).b
    if not physical_alpha_upper < alpha.a:
        raise ArithmeticError("The rational alpha upper bound failed.")
    if not (iv.pi**2).b < pi_squared_upper.a:
        raise ArithmeticError("The rational pi-squared upper bound failed.")

    sectors = [certify_sector(sector, maximum_boxes) for sector in range(3)]
    a_zero = pi_squared_upper / 4
    single_row_upper = (
        iv.exp(alpha) / 2
        * (1 + (iv.exp(alpha * a_zero) - 1) * (a_zero - 1) / a_zero)
    ).b
    rank_two_row_upper = (iv.mpf(4) / 3 * single_row_upper**2).b
    contraction_margin = (1 - rank_two_row_upper).a
    if not contraction_margin > 0:
        raise ArithmeticError("The resulting rank-two row bound is not a contraction.")
    return {
        "certified": True,
        "interval_decimal_precision": dps,
        "alpha_upper": "207/1000",
        "pi_squared_upper": "987/100",
        "pointwise_majorant": "4/3 times the permanent of the one-particle tilted kernel",
        "sector_certificate": sectors,
        "single_particle_row_upper_bound": decimal_endpoint(single_row_upper, upper=True),
        "rank_two_row_upper_bound": decimal_endpoint(rank_two_row_upper, upper=True),
        "rank_two_contraction_margin_lower_bound": decimal_endpoint(contraction_margin),
        "rounding": "Displayed upper bounds round upward and margins downward to 12 decimal places.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dps", type=int, default=50)
    parser.add_argument("--maximum-boxes", type=int, default=200000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.dps < 30:
        parser.error("Require at least 30 interval decimal digits.")
    if args.maximum_boxes < 1:
        parser.error("Require a positive box limit.")
    result = certificate(args.dps, args.maximum_boxes)
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered)
    print(rendered, end="")
