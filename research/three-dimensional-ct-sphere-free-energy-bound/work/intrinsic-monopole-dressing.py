"""Exact finite-character check for the charge-five monopole dressing.

Weights are doubled SU(2) weights for the two residual gauge factors and
spatial rotations. The SU(6) epsilon contraction is imposed by exterior powers.
"""

from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def representation(a=0, b=0, spin=0):
    return list(product(range(-a, a + 1, 2), range(-b, b + 1, 2), range(-spin, spin + 1, 2)))


def plethysm(weights, number, symmetric=False):
    choose = combinations_with_replacement if symmetric else combinations
    character = Counter()
    for indices in choose(range(len(weights)), number):
        weight = tuple(sum(weights[index][axis] for index in indices) for axis in range(3))
        character[weight] += 1
    return character


def multiply(left, right):
    result = Counter()
    for x, multiplicity_x in left.items():
        for y, multiplicity_y in right.items():
            result[tuple(a + b for a, b in zip(x, y))] += multiplicity_x * multiplicity_y
    return result


def main():
    # Occupations: 2 AC(j=1/2), 3 BC(j=1/2), 1 BC(j=3/2),
    # 1 BB(j=1), and 2 conjugate AA(j=1).
    factors = [
        plethysm(representation(a=1, spin=1), 2),
        plethysm(representation(b=1, spin=1), 3),
        Counter(representation(b=1, spin=3)),
        Counter(representation(b=2, spin=2)),
        plethysm(representation(a=2, spin=2), 2, symmetric=True),
    ]
    character = Counter({(0, 0, 0): 1})
    for factor in factors:
        character = multiply(character, factor)

    highest_spin_weight = max(weight[2] for weight in character)
    gauge_singlet = Counter()
    for spin_weight in range(-highest_spin_weight, highest_spin_weight + 1):
        gauge_singlet[spin_weight] = (
            character[0, 0, spin_weight]
            - character[2, 0, spin_weight]
            - character[0, 2, spin_weight]
            + character[2, 2, spin_weight]
        )
    multiplicities = {
        doubled_spin // 2: gauge_singlet[doubled_spin] - gauge_singlet[doubled_spin + 2]
        for doubled_spin in range(0, highest_spin_weight + 1, 2)
        if gauge_singlet[doubled_spin] - gauge_singlet[doubled_spin + 2]
    }
    assert multiplicities == {0: 9, 1: 23, 2: 26, 3: 20, 4: 11, 5: 4, 6: 1}
    assert all(value >= 0 for value in gauge_singlet.values())

    flux = [1, 1, -1, -1] + [0] * 6
    dressing_index_counts = [-1, -1, 3, 3] + [1] * 6
    assert sum(flux) == 0
    assert dressing_index_counts == [1 - 2 * value for value in flux]
    assert sum(dressing_index_counts) == 2 * 5
    # Bare and dressing determinant exponents add to the overall determinant,
    # which is one on S(U(2) x U(2) x U(6)).
    assert tuple(x + y for x, y in zip((2, -2, 0), (-1, 3, 1))) == (1, 1, 1)

    print("Integer GNO flux:", flux)
    print("Matter count: p=7, q=2, phase charge=5")
    print("Residual gauge-singlet rotation multiplicities:", multiplicities)
    print("Rotation scalars in this occupation sector:", multiplicities[0])
    print("Maximum scalar harmonic j=3/2; one occupied mode is above its lowest j")
    print("This is a quantum-number certificate, not an infrared dimension calculation.")


if __name__ == "__main__":
    main()
