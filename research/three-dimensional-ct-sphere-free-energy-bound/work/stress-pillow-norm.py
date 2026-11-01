"""Finite first-variation norm isolated from the pillow stress functional.

Run: uv run --with numpy --with scipy stress-pillow-norm.py
This computes one positive term, not the full pillow or c2.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.special import roots_legendre


def shape_from_square(w):
    """f(sqrt(w)); the inverse-power branch avoids large-w cancellation."""
    w = np.asarray(w)
    value = np.empty_like(w)
    small = w <= 4
    a = w[small]
    v = np.sqrt(a)
    value[small] = (
        16*a/15 + 4*a*a/5
        - (4*a*v/3 + 4*a*a*v/5)*np.arctan2(1., v)
    )
    b = w[~small]
    inverse = 1/b
    power = np.ones_like(b)
    total = np.zeros_like(b)
    for index in range(40):
        coefficient = (
            16*((-1)**index)*(index+4)
            / (15*(2*index+3)*(2*index+5))
        )
        total += coefficient*power
        power *= inverse
    value[~small] = total
    return value


def evaluate(order, parameter_order):
    node, weight = roots_legendre(order)
    tnode, tweight = roots_legendre(parameter_order)
    t = (tnode+1)/2
    tw = tweight/2
    x = (node+1)/2
    xw = weight/2
    radius = x/(1-x)
    jacobian = 1/(1-x)**2
    cosine = node
    total = 0.
    for r, wr, jr in zip(radius, xw, jacobian):
        s2 = r*r+1+2*r*cosine
        aa = t[:, None]*r*r + (1-t[:, None])*s2[None, :] - (
            t*(1-t)
        )[:, None]
        w = (t*(1-t))[:, None]/aa
        jf = np.sum(tw[:, None]*shape_from_square(w), axis=0)
        angular = r**4*(1-cosine*cosine)**2/s2*jf*jf
        total += wr*jr*np.sum(weight*angular)
    trace_norm = 25*total/(8*np.pi**6)
    c2_piece = 256*trace_norm
    return {
        "radial_angular_order": order,
        "parameter_order": parameter_order,
        "dimensionless_integral": float(total),
        "trace_Eprime_squared": float(trace_norm),
        "c2_pillow_norm_piece": float(c2_piece),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--order", type=int, default=128)
    parser.add_argument("--parameter-order", type=int, default=128)
    parser.add_argument("--output")
    args = parser.parse_args()
    result = evaluate(args.order, args.parameter_order)
    print(json.dumps(result, indent=2))
    if args.output:
        Path(args.output).write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    main()
