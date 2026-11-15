# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Leading disordered cubic GNY stress master and interval gap certificate.

The certificate concerns the specified leading melonic saddle, not finite-rank
admissibility or a bound on its remainder. See melonic-candidate.md.
"""

import argparse
import json
from pathlib import Path

import mpmath as mp
from mpmath import iv


def kernel_slope(x):
    """d_h kappa(h, J=2) at h=3; x is the fermion dimension."""
    p = (4*x*x - 12*x + 3)/(4*x*(2*x-3))
    r = -3*(24*x**4 - 116*x**3 + 186*x*x - 119*x + 24)/(4*x*(x-1)*(2*x-5)*(2*x-3)**2*(4*x-3))
    return mp.pi/mp.sin(4*mp.pi*x) + p*mp.pi/mp.sin(2*mp.pi*x) + r


def flavor_ratio(x):
    u = x-1
    return (mp.mpf('0.5')-u)*(mp.mpf('1.5')-u)*mp.tan(mp.pi*u)*mp.tan(2*mp.pi*u)/(u*(1+4*u))


def stress_per_dirac(x):
    prefactor = -16*x*(2*x-5)*(2*x-3)**2*(2*x-1)*mp.tan(mp.pi*x)/(15*mp.pi)
    return prefactor*kernel_slope(x)


def interval_hull(lower, upper):
    return iv.mpf([lower.a, upper.b])


def z_endpoint(u):
    return iv.pi if u == 0 else iv.tan(iv.pi*u)/u


def r_endpoint(u):
    if u == 0:
        return iv.mpf(1)
    if u == iv.mpf(1)/4:
        return 1/iv.pi
    v = 1-4*u
    return v/2*(1+1/iv.sin(iv.pi*v/2))


def chi_interval(left, right):
    """Nonsingular interval expression, including either limiting endpoint."""
    u = interval_hull(left, right)
    z = interval_hull(z_endpoint(left), z_endpoint(right))
    rr = interval_hull(r_endpoint(right), r_endpoint(left))
    t = iv.tan(iv.pi*u)
    d0 = -4*(u+1)*(2*u-3)*(2*u-1)**2*(2*u+1)/15
    d1 = -2*(2*u-3)*(2*u-1)*(2*u+1)*(4*u*u-4*u-5)/15
    d2 = 4*(2*u+1)*(24*u**4-20*u**3-18*u*u+u-1)/(5*(4*u+1))
    hh = (2*u-3)*(2*u-1)*(128*u**4+192*u**3+48*u*u-28*u-15)/(30*(4*u+1))
    return d0*(1-t*t)+d1*(1+t*t)+u*z*z*hh*rr+d2*z/iv.pi


def dyadic_decimal_floor(interval, digits=12):
    sign, mantissa, exponent, _ = interval._mpi_[0]
    scaled = (-1 if sign else 1)*mantissa*10**digits
    if exponent >= 0:
        scaled <<= exponent
    else:
        scaled //= 1 << (-exponent)
    prefix = '-' if scaled < 0 else ''
    whole, fraction = divmod(abs(scaled), 10**digits)
    return f'{prefix}{whole}.{fraction:0{digits}d}'


def dyadic_decimal_ceiling(interval, digits=12):
    return '-' + dyadic_decimal_floor(-interval.b, digits) if interval.b < 0 else dyadic_decimal_floor(-interval.b, digits)[1:]


def certificate(cells=512, dps=50):
    iv.dps = dps
    limit = iv.mpf(9)/4
    largest = iv.mpf('-inf')
    largest_cell = None
    for index in range(cells):
        left = iv.mpf(index)/(4*cells)
        right = iv.mpf(index+1)/(4*cells)
        upper = chi_interval(left, right).b
        if not upper < limit.a:
            raise ArithmeticError(f'Cell {index} does not certify chi < 9/4: {upper}')
        if upper > largest:
            largest, largest_cell = upper, index

    pi = iv.pi
    log_two = iv.ln(2)
    # zeta partial sum and integral-test remainder give outward constants.
    terms = 512
    zeta_sum = sum((iv.mpf(1)/k**3 for k in range(1, terms+1)), iv.mpf(0))
    zeta_lower = (zeta_sum + iv.mpf(1)/(2*(terms+1)**2)).a
    zeta_upper = (zeta_sum + iv.mpf(1)/(2*terms**2)).b
    fs_upper = (log_two/8-3*zeta_lower/(16*pi*pi)).b
    dirac_free_lower = (log_two/4+3*zeta_lower/(8*pi*pi)).a
    # Piecewise tangent chords on [0,1/8] and [1/8,1/4].
    chord_integral = -iv.mpf(5723)/245760 + iv.mpf(327)*iv.sqrt(2)/8192
    endpoint_lower = (dirac_free_lower-2*pi*chord_integral/3).a
    gap_lower = (endpoint_lower-limit*fs_upper).a
    if not gap_lower > iv.mpf(59)/10000:
        raise ArithmeticError(f'Uniform gap 0.0059 not certified: {gap_lower}')
    return {
        'certified': True,
        'scope': 'Leading replica-diagonal melonic GNY saddle, all positive M/N',
        'parameter': 'u = Delta_psi - 1, closed interval [0, 1/4]',
        'interval_cells': cells,
        'interval_decimal_precision': dps,
        'chi_upper_bound': '9/4',
        'largest_enclosed_chi_upper': dyadic_decimal_ceiling(largest),
        'largest_cell_index': largest_cell,
        'endpoint_sphere_lower': dyadic_decimal_floor(endpoint_lower),
        'uniform_gap_per_dirac_lower': dyadic_decimal_floor(gap_lower),
        'proven_uniform_gap_per_dirac': '59/10000',
        'finite_rank_remainder_certified': False,
        'mpmath_version': mp.__version__,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cells', type=int, default=512)
    parser.add_argument('--dps', type=int, default=50)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.cells < 128 or args.dps < 30:
        parser.error('Require at least 128 cells and 30 interval decimal digits.')
    result = certificate(args.cells, args.dps)
    rendered = json.dumps(result, indent=2) + '\n'
    if args.output:
        args.output.write_text(rendered)
    print(rendered, end='')
