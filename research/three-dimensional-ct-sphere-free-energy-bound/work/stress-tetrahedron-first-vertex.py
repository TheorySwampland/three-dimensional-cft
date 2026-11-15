"""Two logarithmically weighted tetrahedron first-vertex masters.

The crossed master uses elementary radial Laurent coefficients, with no
Bessel-order derivative or radial cutoff. The momentum and position
normalizations are reported separately.

Run: uv run --with numpy --with scipy <this file> [--orders 32,64,96]
"""

import argparse
import json
from math import pi

import numpy as np
from scipy.special import roots_legendre


def crossed_master(order):
    node, weight = roots_legendre(order)
    theta = (node + 1) * pi / 2
    theta_weight = weight * pi / 4 * np.sin(theta)
    parameter = (1 - np.cos(theta)) / 2
    mass = np.sin(theta) / 2
    cosine, cosine_weight = roots_legendre(order)
    cosine_weight *= (1 - cosine*cosine)**2
    v, b = parameter[:, None], mass[:, None]
    cosine = cosine[None, :]
    gamma_e = np.euler_gamma
    zeta2 = pi*pi/6
    finite = linear = pole = 0.
    for t, a, wt in zip(parameter, mass, theta_weight):
        total_mass = a+b
        z = total_mass-1j*(t-v)*cosine
        logarithm = np.log(z)
        finite_kernel = np.zeros_like(z, dtype=complex)
        linear_kernel = np.zeros_like(z, dtype=complex)
        pole_kernel = np.zeros_like(z, dtype=complex)
        # Tuple: n, coefficient (-1)^n/n! times 1,A,ab, H_n, H_n^(2).
        terms = (
            (3, -np.ones_like(total_mass)/6, 11/6, 49/36),
            (2, total_mass/2, 3/2, 5/4),
            (1, -a*b, 1., 1.),
        )
        for n, coefficient, harmonic, harmonic2 in terms:
            polynomial = coefficient*z**n
            shifted_log = harmonic-gamma_e-logarithm
            finite_kernel += polynomial*shifted_log
            linear_kernel += polynomial*(shifted_log**2+zeta2+harmonic2)
            pole_kernel += polynomial/2
        finite += wt*np.dot(theta_weight, finite_kernel.real@cosine_weight)
        linear += wt*np.dot(theta_weight, linear_kernel.real@cosine_weight)
        pole += wt*np.dot(theta_weight, pole_kernel.real@cosine_weight)
    prefactor = -1/(4*pi**3)
    finite *= prefactor
    linear *= prefactor
    pole *= prefactor
    position_insertion = 2*linear+(4*gamma_e-6)*finite
    normalization_residue = ((2*gamma_e-3)**2-5-pi*pi/3)*pole
    return {
        "order": order,
        "position_pole": float(pole),
        "exact_pole": -1/(480*pi*pi),
        "position_finite": float(finite),
        "position_linear": float(linear),
        "Td_position_insertion": float(position_insertion),
        "Fourier_normalization_residue": float(normalization_residue),
        "Td_momentum_derivative": float(position_insertion+normalization_residue),
        "T_momentum_finite": float(finite+(2*gamma_e-3)*pole),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--orders", default="32,64,96")
    args = parser.parse_args()
    result = {
        "Q": 1,
        "mu": 1,
        "fixed_vertex_norm_linear_exact": "1/90 + 253/(27000*pi^2)",
        "fixed_vertex_norm_linear": 1/90+253/(27000*pi*pi),
        "crossed": [crossed_master(int(n)) for n in args.orders.split(",")],
        "qualification": (
            "Meromorphic first-vertex masters in explicit prescriptions; "
            "not the complete tetrahedron or a common finite-u coefficient."
        ),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
