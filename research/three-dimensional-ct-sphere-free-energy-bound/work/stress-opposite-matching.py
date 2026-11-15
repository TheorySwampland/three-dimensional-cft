"""Finite mixed coefficient and the actual outer-marked matching ledger.

Run with uv run --with numpy --with scipy stress-opposite-matching.py.
This evaluates the stated endpoint finite part and one matched outer sector,
not the complete tetrahedron Hessian or c2.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.special import betaincinv, hyp2f1
from scipy.stats import qmc


def mixed_function(y, y_reference, difference):
    """2 log 2 + I(y) - pi*y_reference**1.5/2 without large-y loss."""
    root = np.sqrt(y)
    correction = y-y*root*np.arctan(1/root)
    mask = y > 16
    inverse = 1/y[mask]
    correction[mask] = (
        1/3-inverse/5+inverse**2/7-inverse**3/9
        +inverse**4/11-inverse**5/13+inverse**6/15
    )
    remainder = 3*root*np.arctan(root)-np.log1p(y)+correction
    power_difference = difference*(y+np.sqrt(y*y_reference)+y_reference)/(
        root+np.sqrt(y_reference)
    )
    return 2*np.log(2)+remainder+np.pi/2*power_difference


def estimate(power, seed):
    random = qmc.Sobol(6, scramble=True, seed=seed).random_base2(power)
    beta_parameter = random[:, 0]**2
    correlation = random[:, 1]
    correlation2 = correlation**2
    weight = 3*correlation*((1-beta_parameter)/(1-correlation2*beta_parameter))**2

    odds = (1+correlation2)/(2*correlation)*np.tan(np.pi*(random[:, 2]-0.5))
    hypotenuse = np.hypot(1, odds)
    small = 0.5/(hypotenuse*(hypotenuse+np.abs(odds)))
    column = np.where(odds < 0, small, 1-small)
    column_complement = np.where(odds >= 0, small, 1-small)
    low_denominator = column_complement+correlation2*column
    high_denominator = correlation2*column_complement+column
    row_low = correlation2*column/low_denominator
    row_low_complement = column_complement/low_denominator
    row_high = column/high_denominator
    row_high_complement = correlation2*column_complement/high_denominator
    row = (1-random[:, 3])*row_low+random[:, 3]*row_high
    row_complement = (
        (1-random[:, 3])*row_low_complement+random[:, 3]*row_high_complement
    )
    column_variance = column*column_complement
    row_variance = row*row_complement
    k = 1-correlation2*beta_parameter
    m = 1-beta_parameter
    b = column_variance*(1-correlation2)*beta_parameter/m
    xi = betaincinv(2, 1.5, random[:, 4])
    row_charge, column_charge = row-0.5, 0.5-column
    slope = np.sqrt(column_variance*k/(m*row_variance))
    transverse = correlation*np.sqrt(m/k)
    at_one = b+beta_parameter*(1-correlation2)*column_charge**2/k
    delta = beta_parameter*(slope*row_charge+transverse*column_charge)**2
    reference = at_one+(1-xi)*delta

    conditional_reference = (at_one+delta)**1.5*hyp2f1(
        -1.5, 2, 3.5, delta/(at_one+delta)
    )
    reference_mean = np.mean(weight*conditional_reference)

    t = random[:, 5]
    t_product = t*(1-t)
    tau = t-0.5
    quadratic = beta_parameter*(1-correlation2+(1-xi)*correlation2*m)/k
    linear = 2*beta_parameter*(1-xi)*correlation*np.sqrt(
        column_variance/row_variance
    )*row_charge
    odd = tau*(2*quadratic*column_charge+linear)
    even = quadratic*tau*tau
    y_reference = reference/t_product
    plus = (reference+odd+even)/t_product
    minus = (reference-odd+even)/t_product
    paired = (
        mixed_function(plus, y_reference, (odd+even)/t_product)
        + mixed_function(minus, y_reference, (-odd+even)/t_product)
    )/2
    t_weight = t_product**1.5*128/(3*np.pi)
    mixed_samples = weight*t_weight*paired
    mixed_mean = np.mean(mixed_samples)

    residue_multiplier = 64/(15*np.pi**4)
    mixed_coefficient = residue_multiplier*mixed_mean
    reference_coefficient = residue_multiplier*64/3*reference_mean
    outer_constant = 2*np.log(2)-3*np.pi**2/8
    outer_shift = 2*residue_multiplier*outer_constant
    known = reference_coefficient+2*mixed_coefficient+outer_shift
    return {
        "power": power,
        "seed": seed,
        "importance_normalization": float(np.mean(weight*t_weight)),
        "mixed_endpoint_finite_part_divided_by_pole_residue": float(mixed_mean),
        "reference_strict_coefficient": float(reference_coefficient),
        "one_mixed_endpoint_strict_coefficient": float(mixed_coefficient),
        "both_mixed_outer_matching_shift_at_M_Q": float(outer_shift),
        "matched_outer_known_finite_partial_sum": float(known),
        "largest_weighted_mixed_sample": float(np.max(mixed_samples)),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--power", type=int, default=18)
    parser.add_argument("--seeds", default="3,5,11")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    residue_multiplier = 64/(15*np.pi**4)
    data = {
        "outer_matching_constant": float(2*np.log(2)-3*np.pi**2/8),
        "outer_sector_log_M_Q_coefficient": float(4*residue_multiplier),
        "rigorous_residual_strict_coefficient_bound": float(
            ((64/5)*(1-np.log(2))+83/105)/np.pi**2
        ),
        "runs": [estimate(args.power, int(seed)) for seed in args.seeds.split(",")],
        "qualification": (
            "Actual outer-opposite first-pair sector only. Inner-W completion, "
            "other metric placements, and common total c2 assembly remain. "
            "Scramble variation is not an interval certificate."
        ),
    }
    rendered = json.dumps(data, indent=2)
    print(rendered)
    if args.output:
        args.output.write_text(rendered+"\n")


if __name__ == "__main__":
    main()
