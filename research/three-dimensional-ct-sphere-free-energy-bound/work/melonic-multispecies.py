# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Constant certificate and asymmetric five-component Yukawa stress example.

The graph-wide leading theorem is analytic; this program does not scan graphs
or certify a finite-rank remainder. See melonic-multispecies.md.
"""

import argparse
import json
from pathlib import Path

import mpmath as mp
from mpmath import iv


def fourier_constant(a, spin=0):
    return 2**(3-2*a+spin)*mp.pi**mp.mpf('1.5')*mp.gamma(mp.mpf('1.5')-a+spin)/mp.gamma(a)


def spinor_constant(x):
    return 2**(3-2*x)*mp.pi**mp.mpf('1.5')*mp.gamma(2-x)/mp.gamma(x+mp.mpf('.5'))


def transform_matrix(a):
    return fourier_constant(a, 2)*mp.matrix([[7-2*a, 0], [-2, -2*(a-1)]])


def fermion_block(x, h):
    a = x+(3-h)/2
    sandwich = mp.matrix([[1, 2], [0, -1]])
    return -spinor_constant(x)/spinor_constant(3-x)*(transform_matrix(a)**-1)*sandwich*transform_matrix(a+3-2*x)


def scalar_block(eta, h):
    tau = h-2
    return -fourier_constant(eta)/fourier_constant(3-eta)*fourier_constant(3-eta-tau/2, 2)/fourier_constant(eta-tau/2, 2)


def mixed_kernel(x, y, h):
    eta = 3-x-y
    ax, ay = fermion_block(x, h), fermion_block(y, h)
    b = scalar_block(eta, h)
    matrix = mp.matrix(5)
    for i in range(2):
        for j in range(2):
            matrix[i, j+2] = ax[i, j]
            matrix[i+2, j] = ay[i, j]
        matrix[i, 4] = ax[i, 0]
        matrix[i+2, 4] = ay[i, 0]
    for j in range(4):
        matrix[4, j] = b
    return matrix


def mixed_kappa(x, y, h):
    kernel = mixed_kernel(x, y, h)
    return (kernel[4:5, 0:4]*(mp.eye(4)-kernel[0:4, 0:4])**-1*kernel[0:4, 4:5])[0]


def scalar_density(eta):
    return 45*mp.pi/64*mp.gamma(mp.mpf('1.5')-eta)**2*mp.gamma(eta-mp.mpf('.5'))*mp.gamma(eta+1)/(mp.gamma(eta)**2*mp.gamma(mp.mpf('2.5')-eta)*mp.gamma(4-eta))


def scalar_derivative(eta):
    return mp.pi/6*mp.gamma(eta)*mp.gamma(3-eta)*mp.rgamma(mp.mpf('1.5')-eta)*mp.rgamma(eta-mp.mpf('1.5'))


def dirac_derivative(x):
    return -2*mp.pi/3*mp.gamma(x+mp.mpf('.5'))*mp.gamma(mp.mpf('3.5')-x)*mp.rgamma(2-x)*mp.rgamma(x-1)


def p_function(x):
    return (mp.digamma(x+mp.mpf('.5'))+mp.digamma(3-x)-mp.digamma(mp.mpf('3.5')-x)-mp.digamma(x))/2


def q_function(eta):
    return (mp.digamma(1+eta)+mp.digamma(mp.mpf('2.5')-eta)-mp.digamma(4-eta)-mp.digamma(eta-mp.mpf('.5')))/2


def scalar_response(eta):
    return -64*eta*scalar_derivative(eta)/(5*mp.pi**2)*((3-eta)*q_function(eta)+1)


def dirac_response(x):
    return dirac_derivative(x)*(16*(4*x*x-12*x+3)*p_function(x)/(5*mp.pi**2)-8/mp.pi**2*(1/(x-1)+1/(x-2)))


def decimal_floor(interval, digits=12):
    sign, mantissa, exponent, _ = interval._mpi_[0]
    scaled = (-1 if sign else 1)*mantissa*10**digits
    if exponent >= 0:
        scaled <<= exponent
    else:
        scaled //= 1 << (-exponent)
    prefix = '-' if scaled < 0 else ''
    whole, fraction = divmod(abs(scaled), 10**digits)
    return f'{prefix}{whole}.{fraction:0{digits}d}'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    iv.dps = 50
    terms = 512
    zeta_sum = sum((iv.mpf(1)/k**3 for k in range(1, terms+1)), iv.mpf(0))
    zeta_lower = (zeta_sum+iv.mpf(1)/(2*(terms+1)**2)).a
    pi = iv.pi
    fs_upper = (iv.ln(2)/8-3*zeta_lower/(16*pi*pi)).b
    dirac_free_lower = (iv.ln(2)/4+3*zeta_lower/(8*pi*pi)).a
    chord_integral = -iv.mpf(5723)/245760+iv.mpf(327)*iv.sqrt(2)/8192
    endpoint_lower = (dirac_free_lower-2*pi*chord_integral/3).a
    gap_lower = (endpoint_lower-2*fs_upper).a
    if not gap_lower > iv.mpf(21)/1000:
        raise ArithmeticError('The claimed positive constant was not certified.')

    mp.mp.dps = 60
    x, y = mp.mpf(11)/10, mp.mpf(13)/10
    eta = 3-x-y
    ratios = [scalar_derivative(eta)/dirac_derivative(x), scalar_derivative(eta)/dirac_derivative(y)]
    kappa = mixed_kappa(x, y, mp.mpf(3))
    kappa_prime = mp.diff(lambda h: mixed_kappa(x, y, h), mp.mpf(3))
    from_residue = 3*eta**2*kappa_prime/(2*scalar_density(eta))
    from_additivity = scalar_response(eta)+ratios[0]*dirac_response(x)+ratios[1]*dirac_response(y)
    if abs(kappa-1) > mp.mpf('1e-50') or abs(from_residue-from_additivity) > mp.mpf('1e-50'):
        raise ArithmeticError('Asymmetric kernel diagnostic failed.')

    result = {
        'constant_certified': True,
        'analytic_theorem': 'Positive cubic melonic Yukawa networks, leading conformal saddle',
        'rigorous_gap_per_dirac_lower': decimal_floor(gap_lower),
        'proven_rational_gap_per_dirac': '21/1000',
        'finite_rank_remainder_certified': False,
        'asymmetric_kernel_diagnostic': {
            'dimensions_eta_x_y': ['3/5', '11/10', '13/10'],
            'fermion_to_scalar_ratios': [mp.nstr(r, 30) for r in ratios],
            'stress_ward_root_error': mp.nstr(abs(kappa-1), 6),
            'stress_per_scalar_in_free_scalar_units': mp.nstr(from_residue, 30),
            'additive_identity_error': mp.nstr(abs(from_residue-from_additivity), 6),
        },
        'mpmath_version': mp.__version__,
    }
    rendered = json.dumps(result, indent=2)+'\n'
    if args.output:
        args.output.write_text(rendered)
    print(rendered, end='')


if __name__ == '__main__':
    main()
