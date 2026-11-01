# /// script
# dependencies = ["mpmath>=1.3"]
# ///
"""Elementary squashing insertions; see n2-squashing.md for conventions."""

import json

import mpmath as mp


def chiral_tau(r, sigma):
    """Return -(2/pi**2) times the chiral log-determinant b Hessian."""
    y = 1 - mp.mpc(r)
    w = y + 1j * sigma
    if abs(w) < mp.mpf("0.001"):
        # All quantities are analytic at w=0. Sixteen terms suffice even
        # for the 80-digit checks typically used by the exploration.
        g = 1 - mp.fsum(2 * mp.zeta(2 * n) * w ** (2 * n)
                       for n in range(1, 17))
        t0 = (mp.mpf(4) / 9 + 4 / (3 * mp.pi**2)) * w - mp.fsum(
            8 * (n + 1) / (3 * mp.pi**2)
            * (mp.zeta(2 * n) - mp.zeta(2 * n + 2)) * w ** (2 * n + 1)
            for n in range(1, 17)
        )
        return t0 + 2 / mp.pi**2 * (y - w) * g
    return (2 / (3 * mp.pi) * (3 * y * w - 1) * mp.cot(mp.pi * w)
            + mp.mpf(2) / 3 * w * (1 - w**2) / mp.sin(mp.pi * w)**2)


def chiral_hessian(r, sigma):
    return -mp.pi**2 / 2 * chiral_tau(r, sigma)


def vector_hessian(u):
    """Log-determinant Hessian for one positive root; u=pi*root_mass."""
    u = mp.mpc(u)
    if abs(u) < mp.mpf("0.001"):
        return mp.fsum(4 * n * 2 ** (2 * n) * mp.bernoulli(2 * n)
                       * u ** (2 * n) / mp.factorial(2 * n)
                       for n in range(1, 17))
    return 2 * (u * mp.coth(u) - u**2 / mp.sinh(u)**2)


def vector_tau(u):
    return -2 / mp.pi**2 * vector_hessian(u)


def su2_adjoint_tau(r, x):
    return (chiral_tau(r, 0) + chiral_tau(r, 2 * x)
            + chiral_tau(r, -2 * x) + vector_tau(2 * mp.pi * x))


def source_integral(r, sigma):
    """Direct source integral for formula checks inside |Re(w)|<1."""
    y = 1 - r
    w = y + 1j * sigma
    epsilon = mp.mpf("1e-12")

    def integrand(x):
        return (y / x**2 - y * mp.cosh(2 * x * w) / mp.sinh(x)**2
                + (mp.sinh(2 * x) - 2 * x) * mp.sinh(2 * x * w)
                / (2 * mp.sinh(x)**4))

    # Restore the omitted small interval to O(epsilon**3).
    origin_value = y / 3 - 2 * y * w**2 + 4 * w / 3
    return 2 / mp.pi**2 * (
        epsilon * origin_value
        + mp.quad(integrand, [epsilon, mp.mpf("0.1"), 1, 4, 12, mp.inf])
    )


if __name__ == "__main__":
    mp.mp.dps = 60
    sample = [(mp.mpf(1) / 2, 0), (mp.mpf(2) / 3, 0),
              (mp.mpf(1) / 3, mp.mpf("0.8")),
              (mp.mpf("0.4"), mp.mpc("0.3", "0.2"))]
    result = []
    for r, sigma in sample:
        value = chiral_tau(r, sigma)
        error = abs(value - source_integral(r, sigma))
        assert error < mp.mpf("1e-33")
        result.append({"r": str(r), "sigma": str(sigma),
                       "tau_insertion": mp.nstr(value, 30),
                       "integral_difference": mp.nstr(error, 8)})
    print(json.dumps(result, indent=2))
