"""Quadratic first-metric-vertex part of the auxiliary spectral response.

This is not the full auxiliary Hessian. The analytic-continuation pole is
retained explicitly and must cancel against the linear second vertex.
Run with uv run --with numpy --with scipy stress-spectral-auxiliary.py.
"""

import argparse
import json

import numpy as np
from scipy.special import beta, betainc, gamma, kv, roots_jacobi, roots_legendre


def soft_coefficient(s):
    a, b = 1.5 + s, 0.5 + s
    c = (
        gamma(3 - s) * gamma(-1.5 - s) / gamma(1.5 - 2 * s)
        * gamma(a + b) / (gamma(a) * gamma(b))
        * gamma(a + 1)**2 / gamma(2 * a + 2)
    )
    return 2**(4 + 2 * s) * (1 - 4 * s)**2 * c / (240 * np.pi**2)


def coefficients(s):
    factor = (1 - 4 * s)**2 / np.pi**2
    return factor / 240, factor * (s*s / 315 + s / 105 - 1 / 60), soft_coefficient(s)


def quadratic_density(u, s, nx, nt, nv):
    x, wx = roots_jacobi(nx, -0.5 + s, 0.5 + s)
    x = (x + 1) / 2
    wx = wx / wx.sum()
    t, wt = roots_legendre(nt)
    t, wt = (t + 1) / 2, wt / 2
    v, wv = roots_legendre(nv)
    r, rp = (u + v) / 2, (u - v) / 2
    c = -(u * v + 1) / (u + v)
    transverse = 1 - c*c
    shift = 1 - t
    a = (
        (r[:, None] + c[:, None] * shift[None, :])**2
        + transverse[:, None] * shift[None, :]**2
    )
    denominator = a[:, None, :] + (t * (1 - t))[None, None, :] / x[None, :, None]
    z = denominator / r[:, None, None]**2
    f = np.einsum("vxt,x,t->v", z**(-1.5 + 2*s), wx, wt, optimize=True)
    density = (
        (u*u - v*v) * (u*u - 1)**2 * (1 - v*v)**2
        / (4096 * np.pi**2 * r**4)
        * (1 - 4*s)**2 * (rp/r)**(1 - 4*s) * f*f
    )
    return float(np.dot(wv, density))


def remainder(s, cutoff, nx, nt, nv, nu):
    a0, a2, a3 = coefficients(s)
    points = [1.0]
    while points[-1] < cutoff:
        points.append(min(2 * points[-1], cutoff))
    z, w = roots_legendre(nu)
    total = 0.0
    for left, right in zip(points[:-1], points[1:]):
        us = (right + left) / 2 + (right - left) / 2 * z
        vals = [
            quadratic_density(u, s, nx, nt, nv)
            - a0*u*u - a2 - a3*u**(-1 - 2*s)
            for u in us
        ]
        total += (right - left) / 2 * np.dot(w, vals)
    return float(total)


def scalar_trace(s, order=256):
    """Tr P_s G_s'' with Q=mu=1, using an endpoint-subtracted beta integral."""
    z, wz = roots_jacobi(order, -s, s)
    z, wz = (z + 1)/2, wz/wz.sum()
    b = beta(2.5, 2.5)
    antiderivative = (
        z*b*betainc(2.5, 2.5, z)
        - beta(3.5, 2.5)*betainc(3.5, 2.5, z)
    )
    expectation = np.dot(wz, b - 2*antiderivative/z**2)
    mixed = -(1-s)**2/(6*np.pi)*(b + s/(1-s)*expectation)
    return (1-s)/256 - mixed


def flat_bubble(s):
    return (
        gamma(0.5+s)**2*gamma(0.5-2*s)
        / (2*(4*np.pi)**1.5*gamma(1-s)**2*gamma(1+2*s))
    )


def selfenergy_coefficient(s):
    return (
        gamma(0.5+s)*gamma(2-2*s)*gamma(s-1)
        / ((4*np.pi)**1.5*flat_bubble(s)*gamma(1-s)
           * gamma(-0.5+2*s)*gamma(2.5-s))
    )


def crossed_constants(s):
    nu = 1.5+s
    g = gamma(0.5+s)/(4**(1-s)*np.pi**1.5*gamma(1-s))
    d = 4**(0.5-2*s)*gamma(2-2*s)/(
        np.pi**1.5*gamma(-0.5+2*s)*flat_bubble(s)
    )
    leading = 4*np.pi/15*d*((1+2*s)*g)**2
    hard_second = -1/(6*(1+2*s))-1/84
    soft = 2**(-2*nu)*gamma(-nu)/gamma(nu)*beta(nu+1, nu+1)
    return leading, hard_second, soft


def crossed_remainder(s, nt=96, nc=64, nr=32, cutoff=64):
    """Subtracted radial crossed diagram; no nonlocal pole is discarded."""
    nu = 1.5+s
    t, wt = roots_legendre(nt)
    t, wt = (t+1)/2, wt/2
    c, wc = roots_legendre(nc)
    wc = wc*(1-c*c)**2
    wc = wc/wc.sum()
    masses = np.sqrt(t*(1-t))
    leading, hard_second, soft = crossed_constants(s)
    bessel_soft = 2**(-2*nu)*gamma(-nu)/gamma(nu)

    def integrand(r):
        z = r*masses
        phase = r*c[:, None]*(t[None, :]-0.5)
        if r < 0.5:
            # Subtract the constant, quadratic, and fractional terms before
            # division by r^4. This avoids catastrophic short-distance loss.
            zz = z*z/4
            hard_term = zz/(1-nu)
            hard_tail = np.zeros_like(z)
            current = hard_term.copy()
            for j in range(2, 11):
                current = current*zz/(j*(j-nu))
                hard_tail += current
            soft_leading = bessel_soft*z**(2*nu)
            soft_tail = np.zeros_like(z)
            current = soft_leading.copy()
            for j in range(1, 11):
                current = current*zz/(j*(j+nu))
                soft_tail += current
            cosm1 = -2*np.sin(phase/2)**2
            cos_residual = np.zeros_like(phase)
            current_phase = phase**4/24
            cos_residual += current_phase
            for j in range(3, 10):
                current_phase *= -phase**2/((2*j)*(2*j-1))
                cos_residual += current_phase
            cosine = 1+cosm1
            residual = np.dot(
                cos_residual
                + hard_term[None, :]*cosm1
                + hard_tail[None, :]*cosine
                + soft_leading[None, :]*cosm1
                + soft_tail[None, :]*cosine,
                wt,
            )
            quadratic = -1/(12*(1+2*s))-c*c/24
            v = quadratic*r*r+soft*r**(2*nu)+residual
            w_residual = np.dot(wc, 2*residual+v*v)
            return leading*w_residual/r**4
        normalized = 2**(1-nu)/gamma(nu)*z**nu*kv(nu, z)
        vertex = np.dot(np.cos(phase)*normalized[None, :], wt)
        value = np.dot(wc, vertex*vertex)
        if r < 1:
            value -= 1+hard_second*r*r+2*soft*r**(2*nu)
        return leading*value/r**4

    edges = [0, 0.5, 1]
    while edges[-1] < cutoff:
        edges.append(min(2*edges[-1], cutoff))
    z, w = roots_legendre(nr)
    total = 0.0
    for left, right in zip(edges[:-1], edges[1:]):
        rs = (left+right)/2+(right-left)/2*z
        total += (right-left)/2*np.dot(w, [integrand(r) for r in rs])
    regular = total-leading/3-leading*hard_second
    pole_numerator = leading*soft
    return float(regular), float(pole_numerator)


def combined(s, args):
    a0, a2, a3 = coefficients(s)
    rn = remainder(s, args.cutoff, args.nx, args.nt, args.nv, args.nu)
    u = args.cutoff
    tail0 = -(4*np.log((u+1)/u)-4/(u+1))/(240*np.pi**2)
    tail1 = -13/(315*np.pi**2*u)+(np.log(u)+34/7)/(60*np.pi**2*u*u)
    norm_tail = tail0+s*tail1
    n = rn-a0/3-a2+a3/(2*s)+norm_tail
    t_regular, t_residue = crossed_remainder(
        s, nt=args.nt, nc=args.nv, nr=args.nu, cutoff=args.cutoff
    )
    t = t_regular+t_residue/s
    scalar = selfenergy_coefficient(s)*scalar_trace(s)
    trace_power = (
        gamma(-1.5-s)*gamma(2.5+s)**2
        / ((4*np.pi)**1.5*gamma(-s)*gamma(5+2*s))
    )
    wavefunction = -2/(3*np.pi**2)*(1/s-7/3)*trace_power
    auxiliary = (scalar+t-n)/2
    return {
        "s": s,
        "selfenergy_trace": scalar,
        "crossed_trace": t,
        "quadratic_norm": n,
        "auxiliary_hessian": auxiliary,
        "norm_asymptotic_tail": norm_tail,
        "crossed_regular": t_regular,
        "local_L_wavefunction_term": wavefunction,
        "auxiliary_hessian_with_local_L_subtraction": auxiliary+wavefunction,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cutoff", type=float, default=16)
    parser.add_argument("--nx", type=int, default=128)
    parser.add_argument("--nt", type=int, default=64)
    parser.add_argument("--nv", type=int, default=32)
    parser.add_argument("--nu", type=int, default=24)
    parser.add_argument("--step", type=float, default=0.001)
    parser.add_argument("--combined", action="store_true")
    args = parser.parse_args()
    if args.combined:
        negative, positive = combined(-args.step, args), combined(args.step, args)
        print(json.dumps({
            "negative": negative,
            "positive": positive,
            "symmetric_zero_estimate": (
                negative["auxiliary_hessian"]+positive["auxiliary_hessian"]
            )/2,
            "known_c1_hessian": 5/(576*np.pi**2),
            "spectral_derivative_estimate": (
                positive["auxiliary_hessian"]-negative["auxiliary_hessian"]
            )/(2*args.step),
            "local_L_subtracted_zero_estimate": (
                negative["auxiliary_hessian_with_local_L_subtraction"]
                + positive["auxiliary_hessian_with_local_L_subtraction"]
            )/2,
            "local_L_subtracted_spectral_derivative": (
                positive["auxiliary_hessian_with_local_L_subtraction"]
                - negative["auxiliary_hessian_with_local_L_subtraction"]
            )/(2*args.step),
            "qualification": "Common meromorphic prescription; matching not assumed."
        }, indent=2))
        return
    kwargs = {k: getattr(args, k) for k in ["cutoff", "nx", "nt", "nv", "nu"]}
    rm = remainder(-args.step, **kwargs)
    r0 = remainder(0, **kwargs)
    rp = remainder(args.step, **kwargs)
    u = args.cutoff
    r0_exact = (
        2 - 4*np.log(2) + 4*np.log((u + 1)/u) - 4/(u + 1)
    ) / (240*np.pi**2)
    derivative = (rp-rm)/(2*args.step)
    pole = 1/(120*np.pi**2)
    finite = -(25/3 + 4*np.log(2))/(240*np.pi**2)
    first = derivative + (29/21 - 4*np.pi**2/3)/(240*np.pi**2)
    tail = (
        -13/(315*np.pi**2*u)
        + (np.log(u) + 34/7)/(60*np.pi**2*u*u)
    )
    print(json.dumps({
        **kwargs,
        "step": args.step,
        "remainder_at_zero": r0,
        "exact_remainder_at_zero_same_cutoff": r0_exact,
        "zero_quadrature_error": r0-r0_exact,
        "truncated_remainder_derivative": derivative,
        "laurent_pole": pole,
        "laurent_finite_exact": finite,
        "laurent_linear_with_truncated_remainder": first,
        "first_two_asymptotic_tail_terms": tail,
        "laurent_linear_with_asymptotic_tail": first + tail,
        "qualification": "First-vertex quadratic term only; tail and quadrature are not certified."
    }, indent=2))


if __name__ == "__main__":
    main()
