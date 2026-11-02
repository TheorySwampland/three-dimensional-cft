"""Direct zero-momentum lattice metric Ward mismatch.

The continuum massive IR reference is subtracted pointwise and its
analytic integral is added back. No finite Ward contact is discarded.
Run: uv run --with numpy --with scipy stress-lattice-ward-direct.py
"""
import argparse
import json
import platform
import resource
from pathlib import Path

import numpy as np
from scipy.special import roots_legendre


def continuum_propagator(radius, mass):
    radius = np.asarray(radius)
    x = radius/(2*mass)
    d = np.empty_like(radius)
    derivative = np.empty_like(radius)
    small = x < 1e-3
    xs = x[small]
    d[small] = 16*np.pi*mass*(
        1+xs*xs/3-4*xs**4/45+44*xs**6/945
    )
    derivative[small] = 4*np.pi/(3*mass)*(
        1-8*xs*xs/15+44*xs**4/105
    )
    large = ~small
    xl = x[large]
    angle = np.arctan(xl)
    d[large] = 8*np.pi*radius[large]/angle
    derivative[large] = (
        4*np.pi*(angle-xl/(1+xl*xl))
        /(radius[large]*angle*angle)
    )
    return d, derivative


def reference_integral(mass, radius, order=192):
    node, weight = roots_legendre(order)
    k = radius*(node+1)/2
    d, _ = continuum_propagator(k, mass)
    boundary = k**5*d/(k*k+mass*mass)**3
    # chi=(1-k^2/radius^2)^4 on its compact support.
    minus_chi_prime = 8*k/radius**2*(1-k*k/radius**2)**3
    return (
        2/(15*np.pi**2)
        *np.sum(weight*radius/2*minus_chi_prime*boundary)
    )


def calculate(mesh, mass, subtraction_radius=1.):
    theta = 2*np.pi*np.fft.fftfreq(mesh)
    sine = np.sin(theta)
    cosine = np.cos(theta)
    hat = 2*np.sin(theta/2)
    shape = (mesh, mesh, mesh)
    volume_weight = mesh**-3
    lam = (
        hat[:, None, None]**2+hat[None, :, None]**2
        +hat[None, None, :]**2+mass*mass
    )
    green = 1/lam
    del lam
    transform = np.fft.rfftn(green)
    bubble = .5*volume_weight*np.fft.irfftn(
        transform*transform, s=shape, axes=(0, 1, 2)
    )
    green_metric = (
        2*sine[:, None, None]*sine[None, :, None]*green*green
    )
    bubble_metric = volume_weight*np.fft.irfftn(
        transform*np.fft.rfftn(green_metric), s=shape, axes=(0, 1, 2)
    )
    del transform, green_metric
    propagator = 1/bubble
    del bubble
    propagator_metric = -propagator*propagator*bubble_metric
    del bubble_metric

    nu1, nu2 = sine[:, None], sine[None, :]
    c1, c2 = cosine[:, None], cosine[None, :]
    p12sq = nu1*nu1*nu2*nu2
    k1, k2 = theta[:, None], theta[None, :]
    kperp2 = k1*k1+k2*k2
    k12sq = k1*k1*k2*k2
    raw_sum = 0.
    reference_sum = 0.
    for index, k3 in enumerate(theta):
        g = green[:, :, index]
        d = propagator[:, :, index]
        dh = propagator_metric[:, :, index]
        # Symmetrize the final G_11 term over 1 and 2.
        differential = (
            (2*c1*c2-c1-c2)*g*g
            +(4*(nu1*nu1+nu2*nu2)
              -8*(c1*nu2*nu2+c2*nu1*nu1))*g**3
            +48*p12sq*g**4
        )
        raw = -.5*(d*differential+dh*8*nu1*nu2*g**3)
        r2 = kperp2+k3*k3
        r = np.sqrt(r2)
        dc, dc_derivative = continuum_propagator(r, mass)
        gc = 1/(r2+mass*mass)
        reference = (
            2*dc*kperp2*gc**3
            -24*dc*k12sq*gc**4
            +8*dc_derivative*k12sq*gc**3
        )
        chi = np.maximum(1-r2/subtraction_radius**2, 0.)**4
        raw_sum += np.sum(raw)
        reference_sum += np.sum(chi*reference)
    raw = volume_weight*raw_sum
    discrete_reference = volume_weight*reference_sum
    analytic_reference = reference_integral(mass, subtraction_radius)
    corrected = raw-discrete_reference+analytic_reference
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if platform.system() != "Darwin":
        peak *= 1024
    return {
        "mesh": mesh,
        "mass_lattice": mass,
        "mass_times_mesh": mass*mesh,
        "subtraction_radius": subtraction_radius,
        "raw_zero_momentum_integral": float(raw),
        "discrete_reference": float(discrete_reference),
        "analytic_reference": float(analytic_reference),
        "ir_subtracted_integral": float(corrected),
        "peak_memory_gib": float(peak/1024**3),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--meshes", default="32,64,128")
    parser.add_argument("--masses", default=".2,.1,.05")
    parser.add_argument("--radius", type=float, default=1.)
    parser.add_argument("--output")
    args = parser.parse_args()
    result = [
        calculate(int(n), float(m), args.radius)
        for n in args.meshes.split(",")
        for m in args.masses.split(",")
    ]
    print(json.dumps(result, indent=2))
    if args.output:
        Path(args.output).write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    main()
