# /// script
# dependencies = ["mpmath>=1.3"]
# ///
"""Matched scalar-QED asymptotic constants; no finite-flavor sign claim."""

import json
import mpmath as mp

mp.mp.dps = 60
fs = mp.log(2) / 8 - 3 * mp.zeta(3) / (16 * mp.pi**2)
cs = 3 / (32 * mp.pi**2)
ks = fs / cs
c1 = mp.mpf(2476) / (45 * mp.pi**2) - 4
c0 = mp.zeta(3) / (8 * mp.pi**2) + 2 * fs * c1
f1 = 22 / mp.pi**2 - 1


def decimal(value):
    return mp.nstr(value, 40)


record = {
    "complex_scalar_flavor_convention": True,
    "stress_relative_c1": decimal(c1),
    "gap_constant_c0": decimal(c0),
    "sphere_f1_using_2606_26623": decimal(f1),
    "formal_truncation_zero": decimal(8 / mp.pi * mp.exp(2 * c0)),
    "unknown_stress_c2_threshold_for_positive_next_gap": decimal(f1 / (2 * fs)),
    "known_gap_table": {
        str(n): decimal(mp.log(mp.pi * n / 8) / 2 - c0)
        for n in (2, 3, 4, 5, 8)
    },
    "candidate_cT_to_required_F": {
        value: decimal(ks * mp.mpf(value) / (16 * mp.pi**2))
        for value in ("6.36", "6.95")
    },
    "qualification": (
        "Sphere f1 is the boundary-interpolation deduction under its stated assumptions. "
        "Stress c2 and finite-N remainders are unknown. "
        "No table entry is a certified physical finite-flavor gap."
    ),
}
print(json.dumps(record, indent=2))
