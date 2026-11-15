"""Massless lattice Ward slope using an analytic continuum-pole convolution.

Run with uv run --with numpy --with scipy <this file>.
The remaining mesh dependence is numerical quadrature error, not a mass fit.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.special import erfc, roots_legendre


H0 = 0.0060820792915113219283882469201360064
WATSON = 0.252731009858663482896412947715784


def cc_radial(r, alpha, order=48):
    """C*C and its derivative with respect to r²."""
    x, w = roots_legendre(order)
    theta = (x + 1) * np.pi / 4
    w = w * np.pi / 4
    b = np.sqrt(alpha) * np.cos(theta / 2)
    integral = np.zeros_like(r)
    integral_prime = np.zeros_like(r)
    for bi, wi in zip(b, w):
        integral += wi * erfc(bi * r)
        integral_prime -= wi * 2 * bi / np.sqrt(np.pi) * np.exp(-(bi * r)**2)
    with np.errstate(divide="ignore", invalid="ignore"):
        value = integral / (4 * np.pi * r)
        derivative = (r * integral_prime - integral) / (8 * np.pi * r**3)
    return value, derivative


def pole_arrays(mesh, alpha, images=1):
    theta = 2 * np.pi * np.fft.fftfreq(mesh)
    kx = theta[:, None, None]
    ky = theta[None, :, None]
    kz = theta[None, None, :]
    shape = (mesh,) * 3
    pole = np.zeros(shape)
    vertex = np.zeros(shape)
    bubble = np.zeros(shape)
    bubble_metric = np.zeros(shape)
    for nx in range(-images, images + 1):
        for ny in range(-images, images + 1):
            for nz in range(-images, images + 1):
                x = kx + 2 * np.pi * nx
                y = ky + 2 * np.pi * ny
                z = kz + 2 * np.pi * nz
                r2 = x*x + y*y + z*z
                r = np.sqrt(r2)
                safe = np.where(r2 == 0, 1., r2)
                c = np.exp(-alpha * safe) / safe
                v = 2*x*y*np.exp(-alpha * safe)*(1/safe**2+alpha/safe)
                cc, cc_prime = cc_radial(r, alpha)
                with np.errstate(invalid="ignore"):
                    j = -x*y*cc_prime
                if nx == ny == nz == 0:
                    c[0, 0, 0] = 0.
                    cc[0, 0, 0] = 0.
                    j[0, 0, 0] = 0.
                pole += c
                vertex += v
                bubble += cc / 2
                bubble_metric += j
    # Exact integral of the fully periodized continuum pole.
    mean_pole = 1/(4*np.pi**1.5*np.sqrt(alpha))
    pole[0, 0, 0] += mesh**3*(mean_pole-pole.mean())
    return pole, vertex, bubble, bubble_metric


def calculate(mesh, alpha=.5, radius=1., inner=0., images=1, local_radius=.5):
    theta = 2*np.pi*np.fft.fftfreq(mesh)
    sine, cosine = np.sin(theta), np.cos(theta)
    hat = 2*np.sin(theta/2)
    lam = (hat[:, None, None]**2+hat[None, :, None]**2
           +hat[None, None, :]**2)
    safe = np.where(lam == 0, 1., lam)
    green = 1/safe
    green[0, 0, 0] = 0.
    green[0, 0, 0] = mesh**3*(WATSON-green.mean())
    vertex = 2*sine[:, None, None]*sine[None, :, None]*green**2
    pole, pole_vertex, hcc, jcc = pole_arrays(mesh, alpha, images)
    remainder = green-pole
    remainder_vertex = vertex-pole_vertex
    shape = (mesh,) * 3
    fc = np.fft.rfftn(pole)
    fr = np.fft.rfftn(remainder)
    fs = np.fft.rfftn(remainder_vertex)
    fv = np.fft.rfftn(pole_vertex)
    norm = mesh**-3
    bubble = hcc+norm*np.fft.irfftn(fc*fr+.5*fr*fr, s=shape, axes=(0, 1, 2))
    bubble_metric = jcc+norm*np.fft.irfftn(fc*fs+fr*fv+fr*fs, s=shape, axes=(0, 1, 2))
    bubble[0, 0, 0] = np.inf
    d = 1/bubble
    e = -d*d*bubble_metric
    d1 = d*d*green/(4*np.pi)
    e1 = (d*d*vertex+2*d*green*e)/(4*np.pi)
    del pole, pole_vertex, hcc, jcc, fc, fr, fs, fv, remainder, remainder_vertex
    nu1, nu2 = sine[:, None], sine[None, :]
    c1, c2 = cosine[:, None], cosine[None, :]
    k1, k2 = theta[:, None], theta[None, :]
    kperp2, k12sq = k1*k1+k2*k2, k1*k1*k2*k2
    total = 0.
    bins = [0., .125, .25, .5, 1., 2., 4., 6.]
    shell_sum = np.zeros(len(bins)-1)
    for i, k3 in enumerate(theta):
        g = green[:, :, i]
        a = ((2*c1*c2-c1-c2)*g*g
             +(4*(nu1*nu1+nu2*nu2)-8*(c1*nu2*nu2+c2*nu1*nu1))*g**3
             +48*nu1*nu1*nu2*nu2*g**4)
        b = 8*nu1*nu2*g**3
        raw = -.5*(d1[:, :, i]*a+e1[:, :, i]*b)
        r2 = kperp2+k3*k3
        r = np.sqrt(r2)
        safe_r2 = np.where(r2 == 0, 1., r2)
        safe_r = np.sqrt(safe_r2)
        gc = 1/safe_r2
        dc1 = 64/(np.pi*(1+16*H0*safe_r)**2)
        dc1_prime = -1024*H0/(np.pi*safe_r*(1+16*H0*safe_r)**3)
        reference = (2*dc1*kperp2*gc**3-24*dc1*k12sq*gc**4
                     +8*dc1_prime*k12sq*gc**3)
        transition = np.clip((r-radius/2)/(radius/2), 0., 1.)
        chi = (1-transition**2)**4
        angular_t = kperp2/safe_r2
        angular_p = k12sq/safe_r2**2
        polynomial = (
            432*angular_p**2-432*angular_p*angular_t**2
            +609*angular_p*angular_t-304*angular_p+27*angular_t**3
            -43*angular_t**2+21*angular_t
        )
        local_weight = np.maximum(1-r2/local_radius**2, 0.)**4
        local = 8/(3*np.pi*safe_r2)*polynomial*local_weight
        difference = raw-chi*reference-local
        difference[r < max(inner, 1e-12)] = 0.
        total += difference.sum()
        for j, (lo, hi) in enumerate(zip(bins[:-1], bins[1:])):
            shell_sum[j] += difference[(r >= lo) & (r < hi)].sum()
    x, w = roots_legendre(128)
    r = radius*(x+3)/4
    transition = (r-radius/2)/(radius/2)
    minus_chi_prime = 8*transition/(radius/2)*(1-transition**2)**3
    addback = 128/(15*np.pi**3)*np.dot(
        w*radius/4, minus_chi_prime/(r*(1+16*H0*r)**2))
    local_addback = 16/(105*np.pi**3)*local_radius*128/315
    return {"mesh": mesh, "alpha": alpha, "radius": radius,
            "inner_omission": inner, "images": images,
            "subtracted_sum": float(norm*total), "addback": float(addback),
            "local_radius": local_radius, "local_addback": local_addback,
            "slope_estimate": float(norm*total+addback+local_addback),
            "shell_edge": bins, "shell_sum": (norm*shell_sum).tolist(),
            "minimum_bubble": float(np.min(bubble))}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--meshes", default="32,48,64")
    parser.add_argument("--alpha", type=float, default=.5)
    parser.add_argument("--radius", type=float, default=1.)
    parser.add_argument("--inner", type=float, default=0.)
    parser.add_argument("--images", type=int, default=1)
    parser.add_argument("--local-radius", type=float, default=.5)
    parser.add_argument("--output")
    args = parser.parse_args()
    results = []
    for n in args.meshes.split(","):
        result = calculate(int(n), args.alpha, args.radius, args.inner, args.images,
                           args.local_radius)
        results.append(result)
        print(json.dumps(result), flush=True)
    if args.output:
        Path(args.output).write_text(json.dumps(results, indent=2)+"\n")


if __name__ == "__main__":
    main()
