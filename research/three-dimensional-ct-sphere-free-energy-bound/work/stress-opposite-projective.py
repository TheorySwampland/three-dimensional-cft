"""Exact pole-weight moments and conditional projective quadrature.

Run: uv run --with numpy --with scipy stress-opposite-projective.py.
This does not identify a dimensionless finite part with the physical graph.
"""

import json

import numpy as np
from scipy.integrate import quad
from scipy.special import beta, hyp2f1, roots_jacobi


def endpoint_finite(y):
    y = np.asarray(y)
    root = np.sqrt(y)
    return y-np.log1p(y)+(3*root+y*root)*np.arctan(root)


def conditional_bracket(order, y_at_zero, y_at_one):
    """Gauss lower / Lobatto upper for I(y(ξ)), ξ~Beta(2,3/2)."""
    x, w = roots_jacobi(order, 0.5, 1)
    xi, w = (x+1)/2, w/w.sum()
    lower = np.dot(w, endpoint_finite(y_at_zero+(y_at_one-y_at_zero)*xi))

    x, w = roots_jacobi(order, 1.5, 2)
    xi = (x+1)/2
    w = w/w.sum()*beta(3, 2.5)/beta(2, 1.5)
    interior = w/(xi*(1-xi))
    right = 4/7-np.dot(interior, xi)
    left = 1-interior.sum()-right
    upper = (
        np.dot(interior, endpoint_finite(y_at_zero+(y_at_one-y_at_zero)*xi))
        + left*endpoint_finite(y_at_zero)+right*endpoint_finite(y_at_one)
    )
    return float(lower), float(upper)


def main():
    pi, log2 = np.pi, np.log(2)
    density = lambda r: 8/5*r*hyp2f1(2, 0.5, 3.5, r*r)
    moments = {}
    for name, function, exact in [
        ("log_rho", lambda r: np.log(r), 7/3-4*log2),
        ("log_one_plus_rho", lambda r: np.log1p(r), 3/4+3*pi*pi/16-3*log2),
        ("log_one_minus_rho_squared", lambda r: np.log1p(-r*r), 3-6*log2),
    ]:
        numerical = quad(lambda r: density(r)*function(r), 0, 1, epsabs=2e-12)[0]
        moments[name] = {
            "quadrature": numerical,
            "exact_formula": exact,
            "absolute_difference": abs(numerical-exact),
        }
    log_b = 11/3-4*log2-3*pi*pi/4
    log_a = -2-2*log2
    log_cross = 11/6-2*log2-3*pi*pi/8
    log_source_mass = 3*pi*pi/4-5/2
    euler = float(np.euler_gamma)
    scale_shift = 31/6-euler-3*pi*pi/4
    brackets = []
    for order in [2, 4, 8, 16]:
        lower, upper = conditional_bracket(order, 30.0, 0.2)
        brackets.append({"order": order, "lower": lower, "upper": upper, "width": upper-lower})
    print(json.dumps({
        "pole_measure_moments": moments,
        "log_b_exact_formula": log_b,
        "log_a_exact_formula": log_a,
        "log_cross_edge_exact_formula": log_cross,
        "six_edge_log_ledger": 4*log_cross+log_a+log_b,
        "weighted_profile_ledger": -1-log2/3-log_source_mass-(4*log_cross+log_a+log_b)/6,
        "log_B_t_exact_formula": log_source_mass,
        "scale_minus_endpoint_finite_part_over_residue_at_Q_mu_1": scale_shift,
        "strict_tetra_multiplier_times_scheme_shift": 64/(15*pi**4)*scale_shift,
        "conditional_brackets_y0_30_y1_point2": brackets,
        "qualification": "Conditional brackets cover ξ only; the scheme shift is not yet the physical finite-coupling matching."
    }, indent=2))


if __name__ == "__main__":
    main()
