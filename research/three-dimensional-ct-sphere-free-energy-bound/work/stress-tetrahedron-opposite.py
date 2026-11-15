"""Finite opposite-edge remainder and an analytic weighted-Cauchy bound.

Run: uv run --with numpy --with scipy stress-tetrahedron-opposite.py.
The original un-subtracted tetrahedron is not evaluated by this program.
"""

import argparse
import json

import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre


def single_norm(mass, frequency):
    if mass == 0:
        return np.pi*abs(frequency)**3/6
    ratio = frequency/mass
    return (
        mass**3/3*(2-2*np.log(2)+0.5*np.log1p(ratio*ratio))
        + mass*frequency*frequency/3
        + frequency**3*np.arctan(ratio)/3
    )


def remainder_norm(order, cutoff):
    t, wt = roots_legendre(order)
    t, wt = (t+1)/2, wt/2
    c, wc = roots_legendre(order)
    wc = wc*(1-c*c)**2
    masses = np.sqrt(t*(1-t))
    z, w = roots_legendre(order)
    edges = [0, 1]
    while edges[-1] < cutoff:
        edges.append(min(2*edges[-1], cutoff))
    total = 0.0
    for left, right in zip(edges[:-1], edges[1:]):
        radii = (left+right)/2+(right-left)/2*z
        values = []
        for radius in radii:
            phase = radius*c[:, None]*(t[None, :]-0.5)
            x = radius*masses
            fm1 = np.expm1(-x)+x*np.exp(-x)
            cosm1 = -2*np.sin(phase/2)**2
            vm1 = np.dot(fm1[None, :]*(1+cosm1)+cosm1, wt)
            values.append(np.dot(wc, vm1*vm1)/radius**4)
        total += (right-left)/2*np.dot(w, values)
    # V tends to zero. The error of replacing (V-1)^2 by 1 is bounded
    # using |V(r,c)| <= 24/r^2, uniformly in c.
    total += 16/(45*cutoff**3)
    tail_error = 16/15*(48/(5*cutoff**5)+576/(7*cutoff**7))
    return total, tail_error


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--orders", default="32,64,128")
    parser.add_argument("--cutoff", type=float, default=64)
    args = parser.parse_args()
    bracket = (1-np.log(2))/60+1/1680+1/2304
    norm_bound = np.pi*bracket
    i_bound = bracket/(2**30*np.pi**4)
    strict_multiplier = 3*2**38*np.pi**2
    result = {
        "analytic_norm_bound": norm_bound,
        "analytic_I_remainder_bound_at_Q_1": i_bound,
        "strict_tetra_coefficient_times_bound": strict_multiplier*i_bound,
        "quadrature": [],
        "qualification": "Only the explicitly subtracted opposite-edge remainder; full I_opp still needs reference and cross terms."
    }
    for order in map(int, args.orders.split(",")):
        value, tail = remainder_norm(order, args.cutoff)
        result["quadrature"].append({
            "order": order,
            "cutoff": args.cutoff,
            "norm": value,
            "analytic_tail_error_only": tail,
            "I_remainder_Cauchy_bound_from_quadrature": value/(2**30*np.pi**5),
            "strict_coefficient_times_quadrature_bound": 768/np.pi**3*value,
        })
    mass, frequency = 0.4, 0.3
    def integrand(radius):
        x = mass*radius
        f = np.expm1(-x)+x*np.exp(-x)
        cosine_minus_one = -2*np.sin(frequency*radius/2)**2
        difference = f*(1+cosine_minus_one)+cosine_minus_one
        return difference*difference/radius**4
    direct = quad(integrand, 0, 1, epsabs=1e-12)[0]+quad(integrand, 1, np.inf, epsabs=1e-12)[0]
    result["single_norm_formula_check"] = {
        "direct": direct,
        "formula": single_norm(mass, frequency),
        "absolute_difference": abs(direct-single_norm(mass, frequency)),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
