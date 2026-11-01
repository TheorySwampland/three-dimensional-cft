# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Exploratory SU(2) adjoint localization with the full sphere measure.

Examples:
  uv run <this-file> --level 2
  uv run <this-file> --level 3 --optimize
  uv run <this-file> --level 1 --adjoint 2

The finite integration cutoff and precision are numerical settings, not
certified error bounds. See less-supersymmetric-gauge.md for physical scope.
"""

import argparse
import json
from pathlib import Path
import runpy

import mpmath as mp


insertion = runpy.run_path(str(Path(__file__).with_name("n2-squashing.py")))
chiral_tau = insertion["chiral_tau"]
vector_tau = insertion["vector_tau"]

R_CHARGE = {
    (1, 1): "0.25",
    (1, 2): "0.291764755149841538",
    (1, 3): "0.326463324299830311",
    (1, 4): "0.355930148135328872",
    (2, 1): "0.303586652395076895",
    (2, 2): "0.333243260603472286",
    (3, 1): "0.359644381018478693",
}


def ell(z):
    """Jafferis ell on the continuation used by the rotated contour."""
    z = mp.mpc(z)
    if mp.im(z) < 0:
        return -ell(-z)
    exponential = mp.exp(2 * mp.pi * mp.j * z)
    return (
        -z * mp.log1p(-exponential)
        + mp.j / 2 * (mp.pi * z**2 + mp.polylog(2, exponential) / mp.pi)
        - mp.j * mp.pi / 12
    )


def integral(level, r, adjoint=1, observable="partition", cutoff=12):
    rotation = mp.exp(mp.j * mp.pi / 4)
    y = 1 - r

    def integrand(t):
        mass = rotation * t
        base = rotation * mp.sinh(mp.pi * mass) ** 2 * mp.exp(
            mp.j * mp.pi * level * mass**2 / 2
            + adjoint * (ell(y + mp.j * mass) + ell(y - mp.j * mass))
        )
        if observable == "r_derivative":
            arguments = [y, y + mp.j * mass, y - mp.j * mass]
            value = adjoint * mp.fsum(mp.pi * z * mp.cot(mp.pi * z) for z in arguments)
        elif observable == "stress":
            value = adjoint * mp.fsum(chiral_tau(r, s) for s in [0, mass, -mass])
            value += vector_tau(mp.pi * mass)
        else:
            value = 1
        return base * value

    intervals = [0, 1, 2, 4, 8, mp.mpf(cutoff)]
    intervals = sorted(set(x for x in intervals if x <= cutoff))
    return 2 * mp.exp(adjoint * ell(y)) * mp.quad(integrand, intervals)


def compute(level, adjoint, r, optimize=False, cutoff=12):
    if optimize:
        def derivative(charge):
            numerator = integral(level, charge, adjoint, "r_derivative", cutoff)
            denominator = integral(level, charge, adjoint, cutoff=cutoff)
            return mp.re(numerator / denominator)

        r = mp.findroot(derivative, (r - mp.mpf("0.01"), r + mp.mpf("0.01")),
                        tol=mp.mpf("1e-14"))
    partition = integral(level, r, adjoint, cutoff=cutoff)
    stress_numerator = integral(level, r, adjoint, "stress", cutoff)
    tau = mp.re(stress_numerator / partition)
    ct = 3 / (2 * mp.pi**2) * tau
    energy = -mp.log(abs(partition))
    shift = mp.log(2) if level % 2 == 0 else mp.log(2) / 2
    quotient_energy = energy - shift
    k_scalar = (4 * mp.pi**2 * mp.log(2) - 6 * mp.zeta(3)) / 3
    return {
        "adjoint_chiral_count": adjoint,
        "su2_level": level,
        "r": r,
        "F_SU2": energy,
        "F_center_quotient": quotient_energy,
        "tau_RR": tau,
        "C_T": ct,
        "quotient_slack": quotient_energy - k_scalar * ct,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--level", type=int, default=2)
    parser.add_argument("--adjoint", type=int, default=1)
    parser.add_argument("--r", help="Fixed R charge, e.g. 0.5 for a quartic superpotential")
    parser.add_argument("--optimize", action="store_true")
    parser.add_argument("--dps", type=int, default=25)
    parser.add_argument("--cutoff", type=int, default=12)
    args = parser.parse_args()
    if args.level <= 0 or args.adjoint <= 0 or args.cutoff < 8:
        parser.error("Require positive level/adjoint count and cutoff at least 8.")
    mp.mp.dps = args.dps
    r = mp.mpf(args.r or R_CHARGE.get((args.adjoint, args.level), "0.4"))
    result = compute(args.level, args.adjoint, r, args.optimize, args.cutoff)
    print(json.dumps({key: (value if isinstance(value, int) else mp.nstr(value, 18))
                      for key, value in result.items()}, indent=2))
