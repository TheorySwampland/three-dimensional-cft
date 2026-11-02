# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""One-dimensional T[SU(q)] stress recurrence; see tail-stress-kernel.md."""

import argparse
import json

import mpmath as mp


def moment_generating(power, z):
    return mp.sinc(mp.pi * z) ** (-power)


def multiplication_matrix(rank, power, z):
    coefficient = mp.taylor(
        lambda w: moment_generating(power, z + w) / moment_generating(power, w),
        0, rank - 1,
    )
    matrix = mp.matrix(rank)
    for i in range(rank):
        for j in range(rank):
            matrix[i, j] = mp.factorial(i) / mp.factorial(j) * mp.fsum(
                mp.binomial(j, a) * z ** (j - a) * coefficient[i - a]
                for a in range(min(i, j) + 1)
            )
    return matrix, coefficient


def trace(matrix):
    return mp.fsum(matrix[i, i] for i in range(matrix.rows))


def tail_characteristics(flavor_rank, frequency):
    z = mp.j * frequency
    level = {}
    root = []
    for rank in range(1, flavor_rank):
        power = flavor_rank - rank
        plus, coefficient = multiplication_matrix(rank, power, z)
        minus = plus.conjugate()
        level[rank] = plus, minus, coefficient
        root.append(trace(plus) * trace(minus) - trace(plus * minus))

    edge = []
    for rank in range(1, flavor_rank - 1):
        power = flavor_rank - rank - 1
        lower, _, coefficient = level[rank]
        _, upper, _ = level[rank + 1]
        cdf_term = moment_generating(power, -z) * mp.fsum(
            (rank - a) * (-z) ** a * coefficient[a] for a in range(rank)
        )
        finite_term = mp.fsum(
            mp.mpf(b) / a * lower[b - 1, a - 1] * upper[a, b]
            for a in range(1, rank + 1) for b in range(1, rank + 1)
        )
        edge.append(trace(lower) * trace(upper) + cdf_term - finite_term)

    hyper = flavor_rank * trace(level[flavor_rank - 1][0]) + mp.fsum(edge)
    return mp.re(hyper), mp.re(mp.fsum(root))


def insertion_transform(frequency):
    x = mp.pi * frequency
    if abs(x) < mp.mpf("1e-5"):
        hyper = mp.pi**2 * (mp.mpf(4) / 3 - 2 * x**2 / 5 + 17 * x**4 / 210)
        root = mp.pi**2 * (mp.mpf(2) / 3 - 4 * x**2 / 15 + 4 * x**4 / 63)
        return hyper, root
    hyper = 2 * mp.pi**2 / mp.sinh(x) * (mp.coth(x) - x / mp.sinh(x) ** 2)
    root = 2 * mp.pi**2 / mp.sinh(x) ** 2 * (x * mp.coth(x) - 1)
    return hyper, root


def stress_response(flavor_rank, cutoff):
    def integrand(frequency):
        hyper_transform, root_transform = insertion_transform(frequency)
        hyper, root = tail_characteristics(flavor_rank, frequency)
        return (hyper_transform * hyper + root_transform * root) / mp.pi

    intervals = [0, mp.mpf("0.3"), 1, 2, 4, 8, cutoff]
    return flavor_rank * (flavor_rank - 1) / 2 + mp.quad(integrand, intervals)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rank", type=int, default=3, help="Flavor rank q in T[SU(q)]")
    parser.add_argument("--dps", type=int, default=30)
    parser.add_argument("--cutoff", type=int)
    args = parser.parse_args()
    if args.rank < 2:
        parser.error("Require --rank at least 2.")
    mp.mp.dps = args.dps
    cutoff = args.cutoff or max(12, 2 * args.rank)
    if cutoff <= 8:
        parser.error("Require cutoff greater than 8.")
    response = stress_response(args.rank, cutoff)
    ct = 3 * response / mp.pi**4
    energy = args.rank * (args.rank - 1) / 2 * mp.log(2 * mp.pi)
    energy += mp.fsum(mp.loggamma(j + 1) for j in range(1, args.rank))
    result = {
        "q": args.rank,
        "dimensionless_stress_response": response,
        "C_T_target_convention": ct,
        "C_T_extra_4pi_factor_convention": 16 * mp.pi**2 * ct,
        "sphere_free_energy": energy,
    }
    if args.rank == 2:
        exact = mp.mpf(1) / 3 + 4 * mp.pi**2 / 9
        result["difference_from_exact_response"] = response - exact
    elif args.rank == 3:
        exact = mp.mpf(9) / 10 + 11 * mp.pi**2 / 6 - 8 * mp.pi**4 / 225
        result["difference_from_exact_response"] = response - exact
    print(json.dumps({key: value if isinstance(value, int) else mp.nstr(value, 24)
                      for key, value in result.items()}, indent=2))
