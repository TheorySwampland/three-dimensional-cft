"""Fixed-vertex scalar logarithmic trace in the tetrahedron reduction.

Run with uv run --with numpy --with scipy stress-tetrahedron-scalar-trace.py.
This is a specified symmetric Mellin finite part, not a complete stress term.
"""

import argparse
import json

import numpy as np
from scipy.special import roots_jacobi, roots_legendre


def vertex_j(r, c, order):
    t, wt = roots_legendre(order)
    t, wt = (t + 1)/2, wt/2
    n = t*(1-t)
    shift = 1-t
    a = (r[:, None]+c[:, None]*shift)**2+(1-c[:, None]**2)*shift**2
    y = n/a
    ordinary = y <= 4
    g = np.empty_like(y)
    z = y[ordinary]
    g[ordinary] = 1-3*z+3*z**1.5*np.arctan(1/np.sqrt(z))
    z = 1/y[~ordinary]
    g[~ordinary] = sum(3*(-1)**j*z**(j+1)/(2*j+5) for j in range(32))
    return np.dot(g/a, wt)


def vertex_j_symmetric(u, v, order):
    t, wt = roots_jacobi(order, 1.5, 0)
    t, wt = (t+1)/2, wt/wt.sum()
    a = t[None, :]+v[:, None]**2*(1-t[None, :])
    b = t[None, :]+u*u*(1-t[None, :])
    k = np.sqrt(a/b)
    ratio = np.arctanh(k)/k
    ratio = np.where(k < 1e-7, 1+k*k/3, ratio)
    return 12/5*np.dot(ratio/b, wt)


def density(u, nt, nv, vertex):
    v, wv = roots_legendre(nv)
    r, rp = (u+v)/2, (u-v)/2
    c = -(u*v+1)/(u+v)
    j = vertex_j(r, c, nt) if vertex == "atan" else vertex_j_symmetric(u, v, nt)
    kernel = (
        (u*u-v*v)*(u*u-1)**2*(1-v*v)**2
        /(4096*np.pi**2)*(j/(16*np.pi**2))**2
    )
    return float(np.dot(wv, kernel)), float(np.dot(wv, -np.log1p(-v*v/u**2)*kernel))


def calculate(cutoff, nt, nv, nu, vertex):
    scale = 1/(256*np.pi**6)
    a0 = scale/240
    a2 = -11*scale/560
    a3 = a0*9*np.pi**2/16
    a4 = -11*scale/11340
    a5 = -9*a3/7
    l2 = -83*scale/30240
    bounds = [1.0]
    while bounds[-1] < cutoff:
        bounds.append(min(2*bounds[-1], cutoff))
    z, w = roots_legendre(nu)
    r0, r1 = 0.0, 0.0
    for lo, hi in zip(bounds[:-1], bounds[1:]):
        us = (hi+lo)/2+(hi-lo)/2*z
        vals0, vals1 = [], []
        for u in us:
            i0, logarithm = density(u, nt, nv, vertex)
            rem = i0-a0*u*u-a2-a3/u
            vals0.append(rem)
            vals1.append(-2*np.log(u)*rem+logarithm-a0/7)
        r0 += (hi-lo)/2*np.dot(w, vals0)
        r1 += (hi-lo)/2*np.dot(w, vals1)
    r0_tail = a4/cutoff+a5/(2*cutoff**2)
    r1_tail = (
        (-2*a4*(np.log(cutoff)+1)+l2)/cutoff
        + (-a5*(np.log(cutoff)+0.5)+a3/14)/cutoff**2
    )
    log4 = np.log(4)
    c0 = r0+r0_tail-a0/3-a2
    c1 = r1+r1_tail-2*a0/9-2*a2-a0/7
    residue = a3/2
    finite = c0+log4*residue
    linear = c1+log4*c0+log4**2*residue/2
    return {
        "cutoff": cutoff, "nt": nt, "nv": nv, "nu": nu, "vertex": vertex,
        "remainder_zero_truncated": float(r0),
        "remainder_linear_truncated": float(r1),
        "remainder_zero_tail": float(r0_tail),
        "remainder_linear_tail": float(r1_tail),
        "norm_residue": float(residue),
        "norm_finite": float(finite),
        "norm_linear": float(linear),
        "P_S_symmetric_mellin_finite_part": float(linear/(32*np.pi**2)),
        "P_S_plus_two_contact_finite_part": float((linear+2*finite)/(32*np.pi**2)),
        "plus_two_contact_shift": float(finite/(16*np.pi**2)),
        "plus_two_contact_simple_pole": float(residue/(16*np.pi**2)),
        "qualification": "Fixed contact and symmetric Mellin prescription; asymptotic tail, not a certified enclosure.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cutoff", type=float, default=32)
    parser.add_argument("--nt", type=int, default=128)
    parser.add_argument("--nv", type=int, default=64)
    parser.add_argument("--nu", type=int, default=32)
    parser.add_argument("--vertex", choices=["atan", "symmetric"], default="atan")
    args = parser.parse_args()
    print(json.dumps(calculate(args.cutoff, args.nt, args.nv, args.nu, args.vertex), indent=2))


if __name__ == "__main__":
    main()
