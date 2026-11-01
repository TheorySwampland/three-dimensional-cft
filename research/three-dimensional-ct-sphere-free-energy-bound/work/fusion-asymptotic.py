# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath==1.3.0"]
# ///
"""Evaluate the analytic EMI endcap integral for the four-puncture SSA limit.

This is a model calculation, not a computation in an admissible 3d CFT.
The derivation and the CFT-specific limitations are in fusion-asymptotic.md.
"""

import mpmath as mp


def endcap_integrand(angle):
    endpoint = mp.pi / 2
    if abs(angle) < mp.mpf("1e-15"):
        return (
            endpoint / 3
            - 2 * angle / 3
            + 2 * endpoint * angle**2 / 15
            - 2 * angle**3 / 45
            + 2 * endpoint * angle**4 / 63
        )
    return (
        (endpoint - angle) / mp.sin(angle) ** 2 - 1 / mp.tan(angle)
    ) * (1 - angle / mp.tan(angle))


def main():
    mp.mp.dps = 65
    integral = mp.quad(endcap_integrand, [0, mp.mpf("0.1"), mp.pi / 2])
    exact = mp.mpf(3) / 2 - mp.pi**2 / 8
    print("Endcap volume integral:", mp.nstr(integral, 55))
    print("3/2 - pi^2/8:", mp.nstr(exact, 55))
    print("Absolute quadrature residual:", mp.nstr(abs(integral - exact), 5))
    print("I_end / lambda:", mp.nstr(12 - mp.pi**2, 30))
    print("b_cap / lambda:", mp.nstr(3 * mp.pi**2 - 12, 30))
    print("b_cap / F:", mp.nstr((3 * mp.pi**2 - 12) / (2 * mp.pi**2), 30))
    print("b_cap / C_T,EMI:", mp.nstr(mp.pi**2 * (3 * mp.pi**2 - 12) / 16, 30))
    print("Dual small-separation parameter:")
    for value in ["0.25", "0.01", "0.0001"]:
        ratio = mp.mpf(value)
        dual = ((1 - mp.sqrt(ratio)) / (1 + mp.sqrt(ratio))) ** 2
        aspect = mp.pi * (1 + ratio) / (4 * mp.sqrt(ratio))
        print(f"t={value}, t_dual={mp.nstr(dual, 18)}, L_dual/w_dual={mp.nstr(aspect, 18)}")


if __name__ == "__main__":
    main()
