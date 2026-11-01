# /// script
# dependencies = ["mpmath>=1.3"]
# ///
"""Evaluate the analytic one-chiral Wess--Zumino inequality.

Run with: uv run work/wess-zumino.py
The proof is in work/wess-zumino.md; this is a numerical illustration.
"""

import json

import mpmath as mp


mp.mp.dps = 80
TERM_COUNT = 140
scalar_coefficient = (4 * mp.pi**2 * mp.log(2) - 6 * mp.zeta(3)) / 3
linear_tau_coefficient = mp.mpf(4) / 9 + 4 / (3 * mp.pi**2)


def contribution(charge):
    y = 1 - charge
    free_energy = y - mp.fsum(
        2 * mp.zeta(2 * n) * y ** (2 * n + 1) / (2 * n + 1)
        for n in range(1, TERM_COUNT + 1)
    )
    tau = linear_tau_coefficient * y - mp.fsum(
        8 * (n + 1) / (3 * mp.pi**2)
        * (mp.zeta(2 * n) - mp.zeta(2 * n + 2))
        * y ** (2 * n + 1)
        for n in range(1, TERM_COUNT + 1)
    )
    central_charge = 3 * tau / (2 * mp.pi**2)
    result = {
        "r": charge,
        "F": free_energy,
        "tau_RR": tau,
        "C_T": central_charge,
        "F_minus_log4_tau": free_energy - mp.log(4) * tau,
        "F_minus_ks_CT": free_energy - scalar_coefficient * central_charge,
    }
    return {key: mp.nstr(value, 30) for key, value in result.items()}


charges = [mp.mpf(1) / 2, mp.mpf(2) / 3, mp.mpf(3) / 4, mp.mpf(9) / 10, mp.mpf(1)]
print(json.dumps({"term_count": TERM_COUNT, "sample": [contribution(r) for r in charges]}, indent=2))
