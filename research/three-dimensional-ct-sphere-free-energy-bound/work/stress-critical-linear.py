"""Check the finite-u linear counterterm Mellin constant.

Run: uv run --with mpmath stress-critical-linear.py
"""
import mpmath as m

m.mp.dps = 60


def logarithmic_integrand(t):
    # Both original integration ranges mapped to (0,1).
    logarithm = 2*m.atanh(t)
    low = t*logarithm-2
    if t < m.mpf("1e-8"):
        high_divided_by_t2 = sum(
            2*t**(2*j)/(2*j+3) for j in range(6)
        )
    else:
        high_divided_by_t2 = (logarithm/t-2)/t**2
    return m.log(t)*(low-high_divided_by_t2)


def rho_power(s, coupling=m.mpf(8), scale=m.mpf(".7")):
    if not s:
        return coupling/(16*m.pi**2)
    h = (
        m.gamma(m.mpf(".5")+s)**2*m.gamma(m.mpf(".5")-2*s)
        / (2*(4*m.pi)**m.mpf("1.5")
           *m.gamma(1-s)**2*m.gamma(1+2*s))
    )
    reduced_c = (
        m.gamma(-m.mpf(".5")+2*s)*m.gamma(m.mpf(".5")+s)
        *m.gamma(m.mpf("1.5")-3*s)
        / ((4*m.pi)**m.mpf("1.5")
           *m.gamma(2-2*s)*m.gamma(1-s)*m.gamma(1+3*s))
    )
    a = 1-4*s
    effective_mass = (2*coupling*scale**(-4*s)*h)**(1/a)
    return (
        -coupling/(2*m.pi**2)*reduced_c
        *(effective_mass/scale)**(6*s)/m.sinc(6*m.pi*s/a)
    )


def main():
    integral = m.quad(logarithmic_integrand, [0, m.mpf(".25"), m.mpf(".75"), 1])
    expected = m.pi**2/4
    print("Mellin logarithmic moment:", m.nstr(integral, 40))
    print("Expected pi^2/4:", m.nstr(expected, 40))
    print("Absolute discrepancy:", m.nstr(abs(integral-expected), 8))
    print("rho1 / M:", m.nstr(2*integral/m.pi**4, 40))
    derivative = m.diff(rho_power, m.mpf(0))
    expected_derivative = 3*8/(8*m.pi**2)*m.log(1/m.mpf(".7"))
    print("Spectral-power derivative:", m.nstr(derivative, 40))
    print("Expected derivative:", m.nstr(expected_derivative, 40))


if __name__ == "__main__":
    main()
