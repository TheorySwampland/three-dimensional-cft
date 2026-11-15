# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""One compact rank-three zero-momentum tilted-link variational diagnostic.

This is floating-point quadrature, not an interval certificate or norm bound.
"""

import argparse
import json

import numpy as np
from scipy.linalg import eigh
from scipy.special import roots_legendre


PI = np.pi
ALPHA = (4 * PI**2 * np.log(2) - 6 * 1.202056903159594) / PI**4


def hyper_insertion(x):
    exponential = np.exp(-2 * PI * np.abs(x))
    return PI**2 * (1 + 4 * x**2) * exponential / (1 + exponential)**2


def root_insertion(x):
    u = PI * np.abs(x)
    return 4 * u**2 * np.exp(-2 * u) / (-np.expm1(-2 * u))**2


def diagnostic(gap_nodes, center_nodes, gap_limit, center_limit):
    node, weight = roots_legendre(gap_nodes)
    gap = (node + 1) * gap_limit / 2
    gap_weight = weight * gap_limit / 2
    u, v = np.meshgrid(gap, gap, indexing="ij")
    u, v = u.ravel(), v.ravel()
    weight = np.outer(gap_weight, gap_weight).ravel()
    position = np.stack((-(2 * u + v) / 3, (u - v) / 3, (u + 2 * v) / 3), axis=1)
    pair_gap = np.stack((u, v, u + v), axis=1)
    log_vandermonde = np.sum(
        PI * pair_gap + np.log(-np.expm1(-2 * PI * pair_gap)), axis=1,
    )
    root_sum = np.sum(root_insertion(pair_gap), axis=1)
    center, center_weight = roots_legendre(center_nodes)
    center, center_weight = center * center_limit, center_weight * center_limit
    matrix = np.zeros((len(u), len(u)))

    for row in range(len(u)):
        difference = (
            position[row, None, None, :, None] - position[:, None, None, :]
            + center[None, :, None, None]
        )
        absolute = PI * np.abs(difference)
        log_denominator = np.sum(
            absolute + np.log1p(np.exp(-2 * absolute)), axis=(-1, -2),
        )
        hyper_sum = np.sum(hyper_insertion(difference), axis=(-1, -2))
        log_kernel = (
            log_vandermonde[row] + log_vandermonde[:, None] - log_denominator
            + ALPHA * (3 + root_sum[row] + root_sum[:, None] + hyper_sum)
        )
        matrix[row] = np.exp(log_kernel) @ center_weight

    matrix = (matrix + matrix.T) / 2
    weighted = matrix * np.sqrt(weight[:, None] * weight[None, :])
    trial = u * v * (u + v) * np.exp(-3 * (u**2 + u * v + v**2))
    vector = np.sqrt(weight) * trial
    rayleigh = vector @ weighted @ vector / (vector @ vector)
    top = eigh(weighted, subset_by_index=(len(weight) - 1, len(weight) - 1))[0][0]
    return {
        "status": "floating-point diagnostic; no rigorous quadrature enclosure",
        "rank": 3,
        "gap_nodes_per_axis": gap_nodes,
        "center_nodes": center_nodes,
        "gap_cutoff": gap_limit,
        "center_cutoff": center_limit,
        "Gaussian_Slater_Rayleigh_quotient": float(rayleigh),
        "compact_Nystrom_top_eigenvalue": float(top),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gap-nodes", type=int, default=20)
    parser.add_argument("--center-nodes", type=int, default=192)
    args = parser.parse_args()
    if min(args.gap_nodes, args.center_nodes) < 2:
        parser.error("Both quadrature orders must be at least two.")
    print(json.dumps(diagnostic(args.gap_nodes, args.center_nodes, 2.0, 6.0), indent=2))
