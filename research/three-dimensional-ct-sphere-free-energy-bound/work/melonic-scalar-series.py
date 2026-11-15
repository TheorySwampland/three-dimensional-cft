# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Controlled series certificate for the scalar-cubic melonic gap function.

Proves d E(3/2-t)/dt > 0 on 0 <= t <= 1 using analytic tail bounds.
This is a leading saddle statement, not finite-rank admissibility.
"""

import argparse
from fractions import Fraction
from math import comb, factorial
import json
from pathlib import Path

import mpmath as mp
from mpmath import iv


def exact(value):
    value = Fraction(value)
    return iv.mpf(value.numerator)/value.denominator


def bernoulli_list(limit):
    values = [Fraction(1)]
    for degree in range(1, limit+1):
        values.append(-sum(Fraction(comb(degree+1, k))*values[k] for k in range(degree))/(degree+1))
    return values


def poly_value(coefficients, value):
    result = iv.mpf(0)
    for coefficient in reversed(coefficients):
        result = result*value+coefficient
    return result


def widen(value, below, above):
    return iv.mpf([(value-below).a, (value+above).b])


def floor_decimal(value, digits=12):
    sign, mantissa, exponent, _ = value._mpi_[0]
    scaled = (-1 if sign else 1)*mantissa*10**digits
    if exponent >= 0:
        scaled <<= exponent
    else:
        scaled //= 1 << (-exponent)
    prefix = '-' if scaled < 0 else ''
    whole, fraction = divmod(abs(scaled), 10**digits)
    return f'{prefix}{whole}.{fraction:0{digits}d}'


def certificate(order, cells, dps):
    iv.dps = dps
    pi = iv.pi
    bernoulli = bernoulli_list(2*order+2)
    zeta_even = {}
    for n in range(1, order+2):
        coefficient = Fraction((-1)**(n+1), 2*factorial(2*n))*bernoulli[2*n]
        zeta_even[n] = exact(coefficient)*(2*pi)**(2*n)
    terms = 512
    zeta_sum = sum((iv.mpf(1)/k**3 for k in range(1, terms+1)), iv.mpf(0))
    zeta_three = iv.mpf([
        (zeta_sum+iv.mpf(1)/(2*(terms+1)**2)).a,
        (zeta_sum+iv.mpf(1)/(2*terms**2)).b,
    ])
    free_sphere = iv.ln(2)/8-3*zeta_three/(16*pi*pi)
    aa = 64*free_sphere/(5*pi*pi)

    h = [zeta_even[1]/4]
    for k in range(1, order+1):
        beta = (4**(k+1)-1)*zeta_even[k+1]/12-(4**k-1)*zeta_even[k]/3
        h.append(h[-1]+beta)
    rr = []
    for k in range(order+1):
        power = 2*k+2
        rr.append((2-2**power)*zeta_even[k+1]+2**power+exact(Fraction(2, 3))**power-1)
    if any(not coefficient.a > 0 for coefficient in h+rr):
        raise ArithmeticError('A positive analytic coefficient was not enclosed positively.')

    # U(s)=J(s)-a(9/4-s)h(s), with U(1)=0 exactly.
    # N(s)=U(s)/(1-s)=-sum_{k>=1}u_k(1+s+...+s^(k-1)).
    uu = [None]
    for k in range(1, order+1):
        uu.append((h[k]-h[k-1])/(2*k+3)-aa*(exact(Fraction(9, 4))*h[k]-h[k-1]))
    nn = [-sum(uu[j+1:], iv.mpf(0)) for j in range(order)]

    hp = [k*h[k] for k in range(1, order+1)]
    rp = [k*rr[k] for k in range(1, order+1)]
    np = [k*nn[k] for k in range(1, order)]

    radius = exact(Fraction(4, 9))
    h0 = h[0].b
    # h_k <= h_0 (4/9)^k from the positive partial-fraction representation.
    h_tail = (h0*radius**(order+1)/(1-radius)).b
    hp_tail = (h0*radius**order*((order+1)-order*radius)/(1-radius)**2).b
    constant = ((1+radius)/(2*order+5)+2*aa).b
    n_tail = (h0*constant*radius**order*((order+1)-order*radius)/(1-radius)**2).b
    np_tail = (h0*constant/2*(
        order*(order+1)*radius**order/(1-radius)
        +2*(order+1)*radius**(order+1)/(1-radius)**2
        +2*radius**(order+2)/(1-radius)**3
    )).b
    quarter = exact(Fraction(1, 4))
    rz = (zeta_even[1]-1).b
    r_tail = (rz*quarter**(order+1)/(1-quarter)).b
    rp_tail = (rz*quarter**order*((order+1)-order*quarter)/(1-quarter)**2).b

    minimum = iv.mpf('inf')
    minimum_cell = None
    for index in range(cells):
        s = iv.mpf([exact(Fraction(index, cells)).a, exact(Fraction(index+1, cells)).b])
        hv = widen(poly_value(h, s), 0, h_tail)
        hd = widen(poly_value(hp, s), 0, hp_tail)
        rv = widen(poly_value(rr, s), 0, r_tail)
        rd = widen(poly_value(rp, s), 0, rp_tail)
        nv = widen(poly_value(nn, s), n_tail, n_tail)
        nd = widen(poly_value(np, s), np_tail, np_tail)
        if not hv.a > 0:
            raise ArithmeticError('The regular scalar denominator is not certified positive.')
        w = nv/hv-aa*(exact(Fraction(9, 4))-s)*rv
        wd = nd/hv-nv*hd/(hv*hv)-aa*((exact(Fraction(9, 4))-s)*rd-rv)
        derivative = (w+2*s*wd).a
        if not derivative > 0:
            raise ArithmeticError(f'Cell {index} is not certified: {derivative}')
        if derivative < minimum:
            minimum, minimum_cell = derivative, index

    e_one = 3*zeta_three/(2*pi*pi)-96*free_sphere/(5*pi*pi)
    if not e_one.a > exact(Fraction(117, 2000)).b:
        raise ArithmeticError('The vertex constant 0.0585 is not certified.')
    return {
        'certified': True,
        'statement': 'E(3/2-t) has strictly positive t derivative on the closed interval [0,1]',
        'series_order': order,
        'interval_cells_in_t_squared': cells,
        'interval_decimal_precision': dps,
        'derivative_lower_bound': floor_decimal(minimum),
        'weakest_cell_index': minimum_cell,
        'E_at_dimension_one_lower_bound': floor_decimal(e_one.a),
        'proven_vertex_gap_per_weight': '117/2000',
        'scope': 'Leading positive scalar-cubic melonic saddle; no finite-rank remainder',
        'mpmath_version': mp.__version__,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--order', type=int, default=40)
    parser.add_argument('--cells', type=int, default=512)
    parser.add_argument('--dps', type=int, default=100)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.order < 30 or args.cells < 128 or args.dps < 80:
        parser.error('Require order >=30, cells >=128, and dps >=80.')
    result = certificate(args.order, args.cells, args.dps)
    rendered = json.dumps(result, indent=2)+'\n'
    if args.output:
        args.output.write_text(rendered)
    print(rendered, end='')
