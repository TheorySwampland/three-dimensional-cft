# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Physical axial Hessian for diagonal T[SU(2)] S-fold quotients."""

import argparse
import json

import mpmath as mp


def insertion(x):
    """Vector determinant times the second axial derivative of the kernel."""
    p = mp.pi
    if abs(x) < mp.mpf("1e-5"):
        return (
            x**2 * (4 * p / 3 + 16 * p**3 / 9)
            + x**4 * (-256 * p**5 / 135 - 32 * p**3 / 9)
            + x**6 * (-1216 * p**5 / 135 - 32 * p**3 / 15 + 22528 * p**7 / 14175)
            + x**8 * (-16384 * p**9 / 14175 + 256 * p**5 / 45 + 27136 * p**7 / 2835)
        )
    q = 2 * p * x
    phase = 4 * p * x**2
    return p**2 * mp.sin(phase) / mp.sinh(q)**4 + p * (
        mp.coth(q)**2 - 2 * q * mp.coth(q) / mp.sinh(q)**2
    ) * mp.cos(phase)


def calculate(level):
    p = mp.pi
    w = mp.exp(-1j * p / 4)
    integral = 2 * w * mp.quad(
        lambda t: mp.exp(-2 * p * level * t**2) * insertion(w * t),
        [0, mp.mpf("0.1"), mp.mpf("0.5"), 1, 2, 4, mp.inf],
    )
    denominator = w / (2j * mp.sqrt(2)) * (
        1 / mp.sqrt(level - 2) - 1 / mp.sqrt(level + 2)
    )
    ct = 3 / p**4 * mp.re(integral / denominator)
    sphere = 1 / mp.sqrt(8 * (level - 2)) - 1 / mp.sqrt(8 * (level + 2))
    shift = mp.log(2) if level % 2 == 0 else mp.log(2) / 2
    free_energy = -mp.log(sphere) - shift
    scalar_coefficient = (4 * p**2 * mp.log(2) - 6 * mp.zeta(3)) / 3
    return {
        "level": level,
        "F_quotient": mp.nstr(free_energy, 22),
        "C_T": mp.nstr(ct, 22),
        "gap_quotient": mp.nstr(free_energy - scalar_coefficient * ct, 22),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--precision", type=int, default=45)
    parser.add_argument("--level", type=int, nargs="+", default=[3, 4, 5, 6, 7, 8, 10, 20, 100])
    args = parser.parse_args()
    if min(args.level) < 3:
        parser.error("the convergent interacting contour requires every level >= 3")
    mp.mp.dps = args.precision
    print(json.dumps({
        "precision": args.precision,
        "C_T_limit": mp.nstr(4 / (3 * mp.pi**2) + 1 / mp.pi**4, 22),
        "result": [calculate(k) for k in args.level],
        "qualification": "Exploratory quadrature; no certified interval enclosure.",
    }, indent=2))


if __name__ == "__main__":
    main()
