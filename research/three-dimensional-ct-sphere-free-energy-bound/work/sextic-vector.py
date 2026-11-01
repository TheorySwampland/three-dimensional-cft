# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Print asymptotic coefficients derived in sextic-vector.md, not error bars."""

import mpmath as mp


mp.mp.dps = 40
k_scalar = (4 * mp.pi**2 * mp.log(2) - 6 * mp.zeta(3)) / 3
coefficient = {
    "positive gamma_phi coefficient at N^-2": 96 / mp.pi**4,
    "negative relative C_T coefficient at N^-2": 1024 / (5 * mp.pi**4),
    "negative absolute C_T coefficient at N^-1": 96 / (5 * mp.pi**6),
    "positive scalar-bound slack coefficient at N^-1": 96 * k_scalar / (5 * mp.pi**6),
    "I_2(3-delta) coefficient at delta": mp.pi**4 / 3,
}
for name, value in coefficient.items():
    print(f"{name}: {mp.nstr(value, 30)}")
