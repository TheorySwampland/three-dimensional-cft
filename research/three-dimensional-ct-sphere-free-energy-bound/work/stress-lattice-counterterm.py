"""Fixed-spacing lattice auxiliary linear counterterm mesh experiment.

Uses the same smooth kinetic symbol and FFT convolution as the flat
determinant probe. It estimates an infinite-volume subtraction, not CT.
Run: uv run --with numpy --with scipy stress-lattice-counterterm.py
"""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np


def load_grid():
    path = Path(__file__).with_name("stress-auxiliary-flat-grid.py")
    spec = importlib.util.spec_from_file_location("stress_flat_grid", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def counterterm(size, ward=False):
    grid = load_grid()
    mass = grid.critical_gap_mass(size)
    lam, vertex, _, _ = grid.kernel(size, mass)
    green = 1/lam
    green_prime = -vertex/lam**2 if ward else None
    measure = (2*np.pi)**-3
    fgreen = np.fft.fftn(green)
    bubble = .5*measure*np.fft.ifftn(fgreen*fgreen).real
    del lam
    fpropagator = np.fft.fftn(1/bubble)
    self_energy = measure*np.fft.ifftn(fgreen*fpropagator).real
    del fgreen, fpropagator
    mass_piece = self_energy[0, 0, 0]
    denominator = measure*np.sum(green*green)
    rho = measure*np.sum((self_energy-mass_piece)*green*green)
    spacing = 2*np.pi/size
    result = {
        "mesh": size,
        "physical_gap_mass": float(mass),
        "lattice_gap_mass": float(mass*spacing),
        "rho1_physical": float(rho),
        "rho1_fixed_spacing": float(rho*spacing),
        "scalar_mass_piece_fixed_spacing": float(mass_piece*spacing**2),
        "green_squared_density": float(denominator),
        "saddle_minus_mass_piece": float(rho/denominator),
    }
    if ward:
        def convolution(left, right):
            return measure*np.fft.ifftn(
                np.fft.fftn(left)*np.fft.fftn(right)
            ).real
        propagator = 1/bubble
        bubble_prime = convolution(green, green_prime)
        propagator_prime = -propagator**2*bubble_prime
        self_energy_prime = (
            convolution(green_prime, propagator)
            +convolution(green, propagator_prime)
        )
        result["ward_rows"] = [
            {
                "n": index,
                "p2": 2*index**2,
                "Kdiff_over_p2": float(
                    (self_energy[index, index, 0]-mass_piece)/(2*index**2)
                ),
                "Kprime_over_vertex": float(
                    self_energy_prime[index, index, 0]/(-2*index**2)
                ),
            }
            for index in range(2, min(17, size//4))
        ]
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--meshes", default="32,64,128")
    parser.add_argument("--output")
    parser.add_argument("--ward", action="store_true")
    args = parser.parse_args()
    result = [counterterm(int(size), args.ward) for size in args.meshes.split(",")]
    print(json.dumps(result, indent=2))
    if args.output:
        Path(args.output).write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    main()
