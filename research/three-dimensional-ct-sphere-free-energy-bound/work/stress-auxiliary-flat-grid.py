"""Exploratory finite-lattice auxiliary determinant Hessian.

This is a numerical implementation probe, not a continuum CT result.
The kinetic symbol is smooth and periodic; local metric terms and the
critical mass/curvature subtraction still require matching.
Run: uv run --with numpy stress-auxiliary-flat-grid.py --size 64
"""
import argparse
import json
from pathlib import Path

import numpy as np


def divided_first(x, y, exponent):
    difference = y-x
    ratio = difference/x
    with np.errstate(divide="ignore", invalid="ignore"):
        value = x**exponent*np.expm1(exponent*np.log1p(ratio))/difference
    return np.where(
        np.abs(ratio) < 1e-12,
        exponent*x**(exponent-1),
        value,
    )


def divided_second(x, y, exponent):
    difference = y-x
    ratio = difference/x
    with np.errstate(divide="ignore", invalid="ignore"):
        value = x**exponent*(
            np.expm1(exponent*np.log1p(ratio))-exponent*ratio
        )/difference**2
    series = exponent*(exponent-1)*x**(exponent-2)/2
    series *= (
        1+(exponent-2)*ratio/3
        +(exponent-2)*(exponent-3)*ratio**2/12
    )
    return np.where(np.abs(ratio) < 1e-4, series, value)


def kernel(size, mass):
    momentum = np.fft.fftfreq(size)*size
    theta = 2*np.pi*momentum/size
    lattice_scale = size/(2*np.pi)
    hat = 2*lattice_scale*np.sin(theta/2)
    transverse = lattice_scale*np.sin(theta)
    lam = (
        hat[:, None, None]**2+hat[None, :, None]**2
        +hat[None, None, :]**2+mass**2
    )
    vertex = -2*transverse[:, None, None]*transverse[None, :, None]
    xyhat = hat[:, None, None]**2+hat[None, :, None]**2
    return lam, vertex, xyhat, lattice_scale


def critical_gap_mass(size):
    from scipy.optimize import brentq
    lam, _, _, _ = kernel(size, 0.)
    watson = 0.2527310098586635
    ultraviolet_coincidence = 4*np.pi**2*size*watson
    return brentq(
        lambda mass: np.sum(1/(lam+mass*mass))-ultraviolet_coincidence,
        .001, 1.,
        xtol=1e-13,
    )


def hessian(size, mass, momenta, deformation, free_only=False):
    lam, vertex, xyhat, lattice_scale = kernel(size, mass)
    measure = (2*np.pi)**-3
    free_rows = []
    for momentum in momenta:
        plus = np.roll(lam, -momentum, axis=2)
        phat = 2*lattice_scale*np.sin(np.pi*momentum/size)
        seagull = 2*xyhat-phat**2/8
        free_density = .5*measure*np.sum(
            seagull/lam-vertex**2/(lam*plus)
        )
        free_rows.append(float(free_density))
    if free_only:
        return [
            {"momentum": p, "free_scalar_hessian": f}
            for p, f in zip(momenta, free_rows)
        ]
    exponent = -1+deformation
    green = lam**exponent
    fgreen = np.fft.fftn(green)

    def convolution(left, right):
        return np.fft.ifftn(np.fft.fftn(left)*np.fft.fftn(right)).real*measure

    hzero = np.fft.ifftn(fgreen*fgreen).real*measure/2
    mass_counterterm = measure*np.sum(green/hzero)
    self_energy = convolution(green, 1/hzero)
    gap_weight = lam**(exponent-1)
    saddle_coefficient = np.sum(self_energy*gap_weight)/np.sum(gap_weight)
    rows = []
    for momentum, free_density in zip(momenta, free_rows):
        plus = np.roll(lam, -momentum, axis=2)
        minus = np.roll(lam, momentum, axis=2)
        vplus = vertex*divided_first(lam, plus, exponent)
        vminus = np.roll(vplus, momentum, axis=2)
        phat = 2*lattice_scale*np.sin(np.pi*momentum/size)
        seagull = 2*xyhat-phat**2/8
        green_second = exponent*lam**(exponent-1)*seagull
        green_second += vertex**2*(
            divided_second(lam, plus, exponent)
            +divided_second(lam, minus, exponent)
        )
        hfirst = np.fft.ifftn(fgreen*np.fft.fftn(vplus)).real*measure
        hsecond = (
            convolution(green, green_second)
            +convolution(vplus, vminus)+hzero
        )
        density = .5*measure*np.sum(
            hsecond/hzero
            -hfirst*hfirst/(hzero*np.roll(hzero, -momentum, axis=2))
        )
        scalar_second = measure*np.sum(green_second)
        critical_density = density-.5*mass_counterterm*scalar_second
        saddle_density = density-.5*saddle_coefficient*scalar_second
        rows.append({
            "momentum": momentum,
            "hessian_density": float(density),
            "mass_subtracted_density": float(critical_density),
            "saddle_subtracted_density": float(saddle_density),
            "mass_counterterm": float(mass_counterterm),
            "saddle_coefficient": float(saddle_coefficient),
            "scalar_green_second": float(scalar_second),
            "free_scalar_hessian": free_density,
        })
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--size", type=int, default=64)
    parser.add_argument("--mass", type=float, default=.5)
    parser.add_argument("--momenta", default="2,3,4,5,6,7,8")
    parser.add_argument("--deformation", type=float, default=0.)
    parser.add_argument("--free-only", action="store_true")
    parser.add_argument("--critical-gap", action="store_true")
    parser.add_argument("--output")
    args = parser.parse_args()
    if args.critical_gap:
        args.mass = critical_gap_mass(args.size)
    result = {
        "size": args.size, "mass": args.mass,
        "deformation": args.deformation,
        "rows": hessian(args.size, args.mass,
                        [int(x) for x in args.momenta.split(",")],
                        args.deformation, args.free_only),
    }
    print(json.dumps(result, indent=2))
    if args.output:
        Path(args.output).write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    main()
