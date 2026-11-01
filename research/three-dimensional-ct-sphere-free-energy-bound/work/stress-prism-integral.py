"""Numerical integration of the finite R'_h D^3 R'_h prism subfunctional.

This does not include the geometric-saddle evanescent completion or the
other CT masters.  The angular endpoint cut is a numerical conditioning
parameter, not a QFT regulator.

Run:
uv run --with numpy --with scipy stress-prism-integral.py --power 16
"""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.stats import qmc

PI = np.pi
MP_COUNT = 0
MP_MODULE = None


def precise_null(q, momenta):
    """Use the independent 60-digit implementation in ill-conditioned sectors."""
    global MP_COUNT, MP_MODULE
    if MP_MODULE is None:
        spec = importlib.util.spec_from_file_location(
            "prism_precise", Path(__file__).with_name("stress-prism-momentum.py"))
        MP_MODULE = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(MP_MODULE)
    p = MP_MODULE
    m = p.m
    rotation = m.matrix([[m.sqrt(m.mpf('.5')), -m.sqrt(m.mpf('.5')), 0],
                         [m.sqrt(m.mpf('.5')), m.sqrt(m.mpf('.5')), 0],
                         [0, 0, 1]])
    qmp = p.vec(q)
    vectors = [p.vec(v) for v in momenta]
    im = p.r_vertex(qmp, vectors)
    re = p.r_vertex(qmp, [rotation*v for v in vectors])
    MP_COUNT += 1
    return complex(float(re), float(im))


def dot(a, b):
    return np.sum(a*b, axis=-1)


def norm(a):
    return np.sqrt(dot(a, a))


def bubble(a, b):
    return 1/(8*norm(a-b))


def tri(points):
    a, b, c = np.moveaxis(points, 1, 0)
    return 1/(8*norm(a-b)*norm(b-c)*norm(c-a))


def tri_vector(points):
    a, b, c = np.moveaxis(points, 1, 0)
    r, s = b-a, c-a
    rr, rs, ss = dot(r, r), dot(r, s), dot(s, s)
    i3 = tri(points)
    rhs_r = (bubble(a, c)-bubble(b, c)-rr*i3)/2
    rhs_s = (bubble(a, b)-bubble(b, c)-ss*i3)/2
    det = rr*ss-rs*rs
    cr = (ss*rhs_r-rs*rhs_s)/det
    cs = (rr*rhs_s-rs*rhs_r)/det
    return cr[:, None]*r + cs[:, None]*s - a*i3[:, None]


def box_null(points):
    """Integral (lx+i ly)^2 / product (l+Qi)^2."""
    count = len(points)
    delta = points[:, :, None, :] - points[:, None, :, :]
    smat = np.sum(delta**2, axis=-1)
    weights = np.linalg.solve(smat, np.ones((count, 4, 1))).squeeze(-1)
    faces = [[j for j in range(4) if j != i] for i in range(4)]
    triangles = np.stack([tri(points[:, face]) for face in faces], axis=1)
    i4 = np.sum(weights*triangles, axis=1)
    inv = np.linalg.inv(points[:, 1:, :])
    row = (inv[:, 0, :]+1j*inv[:, 1, :])/2
    coeff = np.concatenate([-np.sum(row, axis=1, keepdims=True), row], axis=1)
    constant = -np.sum(row*np.sum(points[:, 1:, :]**2, axis=2), axis=1)
    result = constant**2*i4 + 2*constant*np.sum(coeff*triangles, axis=1)
    for i in range(4):
        face = points[:, faces[i]]
        tv = tri_vector(face)
        a, b, c = np.moveaxis(face, 1, 0)
        l2 = bubble(b, c)-2*dot(a, tv)-dot(a, a)*triangles[:, i]
        di2 = l2+2*dot(points[:, i], tv)+dot(points[:, i], points[:, i])*triangles[:, i]
        result += coeff[:, i]**2*di2
        for j in range(i):
            other = [k for k in range(4) if k not in (i, j)]
            dij = bubble(points[:, other[0]], points[:, other[1]])
            result += 2*coeff[:, i]*coeff[:, j]*dij
    return result


def h_null(q, k):
    a, b, qn = norm(k), norm(q+k), norm(q)
    return (k[:, 0]+1j*k[:, 1])**2*(2*qn+a+b)/(16*a*b*(qn+a+b)**2)


def r_null(q, momenta):
    result = np.zeros(len(q), dtype=complex)
    zero = np.zeros_like(q)
    for i in range(3):
        a, c = momenta[i], momenta[(i+2) % 3]
        result += box_null(np.stack([zero, q, q+a, -c], axis=1))
        others = [momenta[j] for j in range(3) if j != i]
        result -= 2*h_null(q, a)/(norm(others[0])*norm(others[1]))
    return result


def sample_integrand(unit, cutoff, angle_cut, partition=False, mp_fallback=False):
    # r=x/(1-x), with finite upper endpoint r=cutoff.
    end = cutoff/(1+cutoff)
    x, y = unit[:, 0]*end, unit[:, 1]*end
    r, s = x/(1-x), y/(1-y)
    dr, ds = end/(1-x)**2, end/(1-y)**2
    ca = (2*unit[:, 2]-1)*(1-angle_cut)
    cb = (2*unit[:, 3]-1)*(1-angle_cut)
    # Two half-circles avoid Gram-degenerate phi=0,pi,2pi.
    half = (unit[:, 4] >= .5)
    phi = angle_cut + (PI-2*angle_cut)*(2*unit[:, 4]-half)
    phi += PI*half
    a = np.stack([r*np.sqrt(1-ca*ca), np.zeros_like(r), r*ca], axis=1)
    b = np.stack([s*np.sqrt(1-cb*cb)*np.cos(phi),
                  s*np.sqrt(1-cb*cb)*np.sin(phi), s*cb], axis=1)
    q = np.zeros_like(a)
    q[:, 2] = 1
    c = -q-a-b
    cn = norm(c)
    valid = (r <= s) & (r <= cn) & (cn <= cutoff) if partition else np.ones(len(r), dtype=bool)
    rv = np.zeros(len(r), dtype=complex)
    rv[valid] = r_null(q[valid], [a[valid], b[valid], c[valid]])
    if mp_fallback:
        small = np.minimum(np.minimum(r, s), cn)
        large = np.maximum(np.maximum(r, s), cn)
        difficult = valid & ((small < .001) | (large > 300*small))
        for i in np.flatnonzero(difficult):
            rv[i] = precise_null(q[i], [a[i], b[i], c[i]])
    # Average of the real h12 response squared under common azimuth = |R_ee|^2/2.
    angular_average = np.abs(rv)**2/2
    jac = 2*PI*r*r*s*s*dr*ds*(2*(1-angle_cut))**2*(2*(PI-2*angle_cut))
    raw = jac*r*s*norm(c)*angular_average
    if partition:
        # Permutation symmetry gives three copies of the region where a is
        # the softest leg. The cutoff is symmetric in all three legs.
        raw = np.where((r <= s) & (r <= cn) & (cn <= cutoff), 3*raw, 0.)
    return raw


def integrate(power, cutoff, angle_cut, seed, batch, partition=False, mp_fallback=False):
    engine = qmc.Sobol(5, scramble=True, seed=seed)
    count = 1 << power
    total = 0.
    maximum = 0.
    maximum_unit = None
    for begin in range(0, count, batch):
        unit = engine.random(min(batch, count-begin))
        values = sample_integrand(unit, cutoff, angle_cut, partition, mp_fallback)
        if not np.all(np.isfinite(values)):
            raise ValueError("Nonfinite vertex value.")
        total += values.sum()
        if float(values.max()) > maximum:
            maximum = float(values.max())
            maximum_unit = unit[values.argmax()].tolist()
    integral = total/count
    coefficient = -16384/(3*PI**6)*integral
    return {"power": power, "cutoff": cutoff, "angle_cut": angle_cut,
            "seed": seed, "partition": partition, "integral": integral, "c2_R": coefficient,
            "max_integrand": maximum, "max_unit": maximum_unit,
            "mp_fallback": mp_fallback, "mp_count": MP_COUNT}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--power", type=int, default=16)
    parser.add_argument("--cutoff", type=float, default=30.)
    parser.add_argument("--angle-cut", type=float, default=.01)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--batch", type=int, default=4096)
    parser.add_argument("--output")
    parser.add_argument("--partition", action="store_true")
    parser.add_argument("--mp-fallback", action="store_true")
    args = parser.parse_args()
    value = integrate(args.power, args.cutoff, args.angle_cut, args.seed, args.batch,
                      args.partition, args.mp_fallback)
    print(json.dumps(value))
    if args.output:
        Path(args.output).write_text(json.dumps(value, indent=2)+"\n")


if __name__ == "__main__":
    main()
