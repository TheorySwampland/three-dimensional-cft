# /// script
# requires-python = ">=3.11"
# dependencies = ["scipy>=1.14"]
# ///
"""Representative rank-two physical tilted-link row integrals; not a certificate."""

import json
import math

from scipy.integrate import quad


PI = math.pi
ALPHA = (4 * PI**2 * math.log(2) - 6 * 1.202056903159594) / PI**4


def hyper_insertion(x):
    exponential = math.exp(-2 * PI * abs(x))
    return PI**2 * (1 + 4 * x**2) * exponential / (1 + exponential)**2


def root_insertion(x):
    u = PI * abs(x)
    if u < 1e-5:
        return 1 - u**2 / 3 + u**4 / 15
    exponential = math.exp(-2 * u)
    return 4 * u**2 * exponential / (1 - exponential)**2


def log_sinh_positive(u):
    return u + math.log(-math.expm1(-2 * u)) - math.log(2)


def log_two_cosh(u):
    return abs(u) + math.log1p(math.exp(-2 * abs(u)))


def row_integral(separation):
    def integrate_center(gap):
        if gap == 0:
            return 0.0

        def integrand(center):
            argument = (
                center - gap / 2 + separation / 2,
                center - gap / 2 - separation / 2,
                center + gap / 2 + separation / 2,
                center + gap / 2 - separation / 2,
            )
            log_determinant = (
                math.log(4)
                + log_sinh_positive(PI * gap)
                + log_sinh_positive(PI * separation)
                - sum(log_two_cosh(PI * x) for x in argument)
            )
            tilt = ALPHA * (
                2 + root_insertion(gap) + root_insertion(separation)
                + sum(hyper_insertion(x) for x in argument)
            )
            return 2 * math.exp(log_determinant + tilt)

        return quad(integrand, 0, math.inf, epsabs=2e-10, epsrel=2e-9, limit=150)[0]

    value, estimated_error = quad(
        integrate_center, 0, math.inf, epsabs=2e-9, epsrel=2e-8, limit=150,
    )
    return {"separation": separation, "row_integral": value,
            "outer_quadrature_error_estimate": estimated_error}


if __name__ == "__main__":
    single = math.exp(ALPHA) * quad(
        lambda x: math.exp(-log_two_cosh(PI * x) + ALPHA * hyper_insertion(x)),
        -math.inf, math.inf, epsabs=1e-12,
    )[0]
    print(json.dumps({
        "status": "floating-point exploration; no rigorous error enclosure",
        "alpha": ALPHA,
        "single_particle_row": single,
        "separated_particle_limit": single**2,
        "rank_two_row": [row_integral(d) for d in (0.5, 1.0, 2.0)],
    }, indent=2))
