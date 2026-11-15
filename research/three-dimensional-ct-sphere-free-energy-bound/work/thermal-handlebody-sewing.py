# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Illustrate the convergent free-scalar thermal-handlebody overlap.

The lattice truncation and optional leading-tail estimate are not interval
certificates. The analytic formula and convergence proof are in the companion
Markdown note.
"""

import argparse
import math

import numpy as np
from scipy.special import loggamma


def thermal_log_partition(beta: float) -> float:
    cutoff = max(32, math.ceil(60 / beta))
    if cutoff > 2_000_000:
        raise ValueError("Thermal series requires an excessively small beta")
    ell = np.arange(cutoff + 1, dtype=float)
    return float(
        -np.sum((2 * ell + 1) * np.log1p(-np.exp(-beta * (ell + 0.5))))
    )


def overlap_cost(cutoff: int, radius_ratio: float) -> float:
    # Set a=1 and b=radius_ratio. Only A/B enters the answer.
    m = np.arange(cutoff + 1, dtype=float)[:, None]
    n = np.arange(cutoff + 1, dtype=float)[None, :]
    za = m / 2 + 1j * n / (2 * radius_ratio)
    zb = n / 2 + 1j * radius_ratio * m / 2
    log_a = math.log(2) + 2 * (loggamma(za + 0.75) - loggamma(za + 0.25)).real
    log_b = math.log(2 / radius_ratio) + 2 * (
        loggamma(zb + 0.75) - loggamma(zb + 0.25)
    ).real
    delta = (log_a - log_b) / 2
    term = 0.5 * (np.logaddexp(delta, -delta) - math.log(2))
    weights = np.ones(cutoff + 1)
    weights[1:] = 2
    return float(np.einsum("i,ij,j->", weights, term, weights))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ratio", type=float, default=1.0, help="b/a")
    parser.add_argument("--cutoff", type=int, nargs="+", default=[16, 32, 64, 128, 256, 512])
    args = parser.parse_args()
    if args.ratio <= 0 or any(c < 1 for c in args.cutoff):
        parser.error("The radius ratio and cutoffs must be positive")

    beta = 2 * math.pi * args.ratio
    dual_beta = 2 * math.pi / args.ratio
    mean_log_z = 0.5 * (
        thermal_log_partition(beta) + thermal_log_partition(dual_beta)
    )
    print(f"b/a = {args.ratio:.12g}")
    print(f"beta = {beta:.12g}, dual beta = {dual_beta:.12g}")
    print(f"mean thermal log Z = {mean_log_z:.14g}")
    print("cutoff, overlap cost, sphere free-energy estimate, leading-tail estimate")
    for cutoff in args.cutoff:
        value = overlap_cost(cutoff, args.ratio)
        tail_estimate = math.nan
        if args.ratio == 1:
            tail_estimate = value + (math.pi / 2 + 4 / 3) / (
                512 * (cutoff + 0.5) ** 2
            )
        print(
            f"{cutoff}, {value:.14g}, {value - mean_log_z:.14g}, "
            f"{tail_estimate:.14g}"
        )


if __name__ == "__main__":
    main()
