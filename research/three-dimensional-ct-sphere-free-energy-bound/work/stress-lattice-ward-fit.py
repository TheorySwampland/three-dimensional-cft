"""Extrapolation diagnostics for the direct metric Ward mismatch.

No fit is calibrated against a known CT value and no interval is certified.
Run: uv run --with numpy stress-lattice-ward-fit.py
"""
import json
from pathlib import Path

import numpy as np


def main():
    directory = Path(__file__).parent
    data256 = json.loads((directory/"stress-lattice-ward-direct-256.json").read_text())
    data384 = json.loads((directory/"stress-lattice-ward-direct-384.json").read_text())
    data = data256[:2]+data384
    mass = np.array([row["mass_lattice"] for row in data])
    value = np.array([row["ir_subtracted_integral"] for row in data])
    candidates = [
        ("linear", [np.ones_like(mass), mass]),
        ("quadratic", [np.ones_like(mass), mass**2]),
        ("linear_plus_quadratic", [np.ones_like(mass), mass, mass**2]),
        ("quadratic_plus_quadratic_log",
         [np.ones_like(mass), mass**2, mass**2*np.log(mass)]),
        ("linear_plus_quadratic_log",
         [np.ones_like(mass), mass, mass**2*np.log(mass)]),
        ("quadratic_plus_cubic", [np.ones_like(mass), mass**2, mass**3]),
    ]
    fits = []
    for maximum_mass in (.1, .075, .05):
        selection = mass <= maximum_mass+1e-12
        for name, columns in candidates:
            matrix = np.stack(columns, axis=1)[selection]
            coefficient = np.linalg.lstsq(matrix, value[selection], rcond=None)[0]
            fits.append({
                "maximum_mass": maximum_mass,
                "ansatz": name,
                "number_of_points": int(selection.sum()),
                "number_of_parameters": len(columns),
                "massless_intercept": float(coefficient[0]),
                "maximum_residual": float(
                    np.max(np.abs(matrix@coefficient-value[selection]))
                ),
            })
    result = {"selected_data": data, "fits": fits, "certified_interval": False}
    path = directory/"stress-lattice-ward-fit.json"
    path.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(fits, indent=2))


if __name__ == "__main__":
    main()
