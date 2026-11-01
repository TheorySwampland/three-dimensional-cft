"""Illustrate the analytic SU(N) SQCD bound with one-dimensional quadrature."""

import mpmath as mp

mp.mp.dps = 40
KS = (4 * mp.pi**2 * mp.log(2) - 6 * mp.zeta(3)) / 3
C_AB = 4 * mp.pi**4 * mp.log(2) / (3 * (mp.pi**2 + 2))


def log_z_u(n, flavors):
    a = mp.mpf(flavors) / 2 - n + 1
    return -n * mp.log(2 * mp.pi) + sum(
        2 * mp.loggamma(a + j)
        + mp.loggamma(j + 1)
        - mp.loggamma(flavors - n + j + 1)
        for j in range(n)
    )


def phi(eta, n, a):
    return mp.exp(
        sum(
            2 * mp.re(mp.loggamma(a + j + 1j * eta))
            - 2 * mp.loggamma(a + j)
            for j in range(n)
        )
    )


def endpoint(n):
    flavors = 2 * n - 1
    density = lambda eta: phi(eta, n, mp.mpf("0.5"))
    p = 2 * mp.quad(density, [0, 1, 3, 8, mp.inf])
    eta2 = 2 * mp.quad(
        lambda eta: eta**2 * density(eta), [0, 1, 3, 8, mp.inf]
    ) / p
    sphere = -log_z_u(n, flavors) - mp.log(p)
    sphere_lower = (2 * n**2 - 2 * n + 1) * mp.log(2)
    bracket = (
        (2 + mp.pi**2 / 4) * n**2
        - mp.pi**2 * n / 4
        - mp.mpf(3) / 2
        + mp.pi**2 / 8
    )
    stress_upper = 3 * bracket / mp.pi**4
    moment = n / mp.mpf(flavors**2 - 1) * (
        flavors * n - 1 - 4 * (flavors - n) * eta2 / flavors
    )
    moment_lower = mp.mpf(2 * n**2 - 1) / (2 * (2 * n - 1))
    return p, sphere, eta2, moment, moment_lower, sphere_lower - C_AB * stress_upper


print("k_s =", mp.nstr(KS, 16), "c_Ab =", mp.nstr(C_AB, 16))
print("N  p(0)  F_SU  E_eta2  tanh2_moment  moment_lower  analytic_F-cAb_CT_lower")
for rank in (2, 3, 4, 6):
    print(rank, *[mp.nstr(value, 12) for value in endpoint(rank)])
