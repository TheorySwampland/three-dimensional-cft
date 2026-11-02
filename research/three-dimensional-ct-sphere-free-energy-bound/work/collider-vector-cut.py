"""Four-scalar cut for the leading critical O(N) collider-null coefficient.

The asymptotic large-N derivation awaits review; quadrature is not certified.
"""

import argparse
import json

import numpy as np
from scipy.stats import qmc


def amplitude(samples):
    e = samples[:, 0] / 2
    z = samples[:, 1]
    theta = 2 * np.pi * samples[:, 2]
    psi = 2 * np.pi * samples[:, 3]
    ct, st = np.cos(theta), np.sin(theta)
    cp, sp = np.cos(psi), np.sin(psi)
    mass = np.sqrt(1 - 2 * e)
    a = (1 + z*z + (1-z*z)*cp) / 4
    b = (1-z*z + (1+z*z)*cp) / 4
    c = z*sp/2
    a4 = (1 + z*z - (1-z*z)*cp) / 4
    b4 = (1-z*z - (1+z*z)*cp) / 4
    c4 = -c
    en2 = (1-z*z)*((1-e)-e*ct)/2
    x2 = (1-z*z)*((1-e)*ct-e)/2
    y2 = mass*(1-z*z)*st/2
    en3 = (1-e)*a + e*ct*b + e*st*c
    x3 = -(1-e)*ct*b-(1-e)*st*c-e*a
    y3 = mass*(-st*b+ct*c)
    en4 = (1-e)*a4 + e*ct*b4 + e*st*c4
    x4 = -(1-e)*ct*b4-(1-e)*st*c4-e*a4
    y4 = mass*(-st*b4+ct*c4)
    m12 = np.sqrt(e*(1-z*z)*(1-ct))
    m34 = mass*z
    kx, ky = e+x2, y2
    exterior = m12*(x3*y3/(1-2*en3)+x4*y4/(1-2*en4))
    exterior += m34*x2*y2/(1-2*en2)
    triangle = kx*ky*(2+m12+m34)/(1+m12+m34)**2
    amp = 32*(exterior-triangle)
    residual = np.max(np.abs(np.stack([
        en2*en2-x2*x2-y2*y2,
        en3*en3-x3*x3-y3*y3,
        en4*en4-x4*x4-y4*y4,
        en2+en3+en4+e-1,
        x2+x3+x4+e,
        y2+y3+y4,
    ])))
    return e*amp*amp/(2*np.pi**2), residual, exterior, triangle


parser = argparse.ArgumentParser()
parser.add_argument("--power", type=int, default=18)
parser.add_argument("--seed", type=int, default=1)
args = parser.parse_args()
points = qmc.Sobol(4, scramble=True, seed=args.seed).random_base2(args.power)
values, residual, exterior, triangle = amplitude(points)
result = {
    "b_cut": float(np.mean(values)),
    "sample_standard_deviation": float(np.std(values)),
    "maximum_weight": float(np.max(values)),
    "mass_shell_and_conservation_residual": float(residual),
    "sample_count": len(values),
    "seed": args.seed,
    "external_square": float(np.mean(points[:,0]/2*32**2*exterior**2/(2*np.pi**2))),
    "triangle_square": float(np.mean(points[:,0]/2*32**2*triangle**2/(2*np.pi**2))),
    "interference": float(np.mean(points[:,0]/2*32**2*(-2*triangle*exterior)/(2*np.pi**2))),
}
print(json.dumps(result, indent=2))
