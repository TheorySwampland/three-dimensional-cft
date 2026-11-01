# /// script
# dependencies = ["mpmath>=1.3"]
# ///
"""Low-rank chiral U(1) localization with physical topological R mixing.

Run: uv run work/chiral-abelian.py [--degree 40] [--compare-degree 56]
This provides exploratory quadrature, not a certified interval enclosure.
"""

import argparse
import importlib.util
import json
from pathlib import Path

import mpmath as mp


spec = importlib.util.spec_from_file_location(
    "n2_squashing", Path(__file__).with_name("n2-squashing.py")
)
squashing = importlib.util.module_from_spec(spec)
spec.loader.exec_module(squashing)


def ell(z):
    """Jafferis function continued with ell(-z)=-ell(z)."""
    if mp.im(z) < 0:
        return -ell(-z)
    q = mp.exp(2j * mp.pi * z)
    if abs(q) < mp.power(10, -mp.mp.dps - 10):
        return 1j * mp.pi * z**2 / 2 - 1j * mp.pi / 12
    return (-z * mp.log1p(-q)
            + 1j / 2 * (mp.pi * z**2 + mp.polylog(2, q) / mp.pi)
            - 1j * mp.pi / 12)


class ChiralAbelian:
    """n unit-charge chirals, bare exponent exp(-i*pi*k*sigma**2)."""

    def __init__(self, n, k, degree=40):
        self.n = n
        self.k = mp.mpf(k)
        self.r = mp.mpf("0.5")
        self.data = []
        if self.k + mp.mpf(n) / 2 != mp.floor(self.k + mp.mpf(n) / 2):
            raise ValueError("Parity anomaly requires k+n/2 integral")
        nodes, weights = mp.gauss_quadrature(degree, "legendre")
        for side in (1, -1):
            effective_level = self.k + side * mp.mpf(n) / 2
            alpha = mp.exp(-1j * mp.sign(effective_level) * mp.pi / 4)
            cuts = ([0, mp.mpf("0.5"), 1, 2, 4, 8, 16, 28]
                    if effective_level == 0
                    else [0, mp.mpf("0.5"), 1, 2, 4, 8, 12])
            for a, b in zip(cuts[:-1], cuts[1:]):
                for node, weight in zip(nodes, weights):
                    sigma = side * alpha * ((a + b) / 2 + (b - a) * node / 2)
                    base_weight = (weight * (b - a) / 2 * alpha
                                   * mp.exp(-1j * mp.pi * self.k * sigma**2
                                            + n * ell(1 - self.r + 1j * sigma)))
                    insertion = n * squashing.chiral_tau(self.r, sigma)
                    self.data.append((sigma, base_weight, insertion))

    def observable(self, eta, full=True):
        z = first = second = numerator = mp.mpc(0)
        for sigma, base_weight, insertion in self.data:
            weight = base_weight * mp.exp(2 * mp.pi * eta * sigma)
            z += weight
            first += sigma * weight
            second += sigma**2 * weight
            if full:
                # The imaginary FI parameter implementing R mixing scales
                # with omega=(b+1/b)/2, so its Hessian must be retained.
                numerator += weight * (insertion - 4 * eta * sigma / mp.pi)
        derivative = -2 * mp.pi * mp.re(first / z)
        if not full:
            return derivative
        tau = mp.re(numerator / z)
        central_charge = 3 * tau / (2 * mp.pi**2)
        free_energy = -mp.log(abs(z))
        scalar_coefficient = (4 * mp.pi**2 * mp.log(2) - 6 * mp.zeta(3)) / 3
        return {
            "n": self.n, "k": self.k, "eta": eta,
            "F": free_energy, "tau_RR": tau, "C_T": central_charge,
            "F_minus_ks_CT": free_energy - scalar_coefficient * central_charge,
            "F_eta": derivative,
            "F_eta_eta": -4 * mp.pi**2 * mp.re(second / z - (first / z)**2),
        }

    def extremum(self):
        if self.k == 0:
            eta = mp.mpf(0)
        else:
            eta = mp.findroot(lambda value: self.observable(value, full=False),
                              (mp.mpf(0), mp.mpf("0.2")))
        return self.observable(eta)


def run(degree):
    rows = []
    for n, k in ((2, "0"), (2, "1"), (3, "0.5"), (3, "1.5")):
        theory = ChiralAbelian(n, k, degree)
        row = theory.extremum()
        row["choice"] = "F-maximization"
        rows.append(row)
        if n == 3 and k == "1.5":
            row = theory.observable(mp.mpf("1.25"))
            row["choice"] = "monopole superpotential"
            rows.append(row)
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, default=40)
    parser.add_argument("--compare-degree", type=int)
    args = parser.parse_args()
    mp.mp.dps = 45
    rows = run(args.degree)
    result = {
        "qualification": "Exploratory quadrature; no certified error enclosure.",
        "degree": args.degree,
        "row": [{key: value if isinstance(value, (str, int)) else mp.nstr(value, 25)
                 for key, value in row.items()} for row in rows],
    }
    if args.compare_degree:
        comparison = run(args.compare_degree)
        result["comparison_degree"] = args.compare_degree
        result["maximum_observable_change"] = mp.nstr(max(
            abs(first[key] - second[key])
            for first, second in zip(rows, comparison)
            for key in ("eta", "F", "tau_RR", "C_T", "F_minus_ks_CT")
        ), 12)
    print(json.dumps(result, indent=2))
