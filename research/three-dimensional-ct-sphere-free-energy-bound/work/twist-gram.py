# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact six-endpoint replica-twist Gram calculation.

The variable d is the weight per closed loop. For the canonically sewn
toric-code TQFT replica amplitude, d = 2**(n - 1). This program verifies
polynomial identities, not reflection positivity at noninteger replica n.
"""

from itertools import product

import sympy as sp


def noncrossing_pairing(point):
    """Generate noncrossing perfect matchings in their planar order."""
    if not point:
        yield ()
        return
    for partner in range(1, len(point), 2):
        inside = tuple(noncrossing_pairing(point[1:partner]))
        outside = tuple(noncrossing_pairing(point[partner + 1 :]))
        for inner, outer in product(inside, outside):
            yield ((point[0], point[partner]),) + inner + outer


def loop_count(first, second, endpoint_count):
    """Count connected loops after reflecting and sewing two matchings."""
    parent = list(range(endpoint_count))

    def root(point):
        while parent[point] != point:
            parent[point] = parent[parent[point]]
            point = parent[point]
        return point

    for left, right in first + second:
        parent[root(left)] = root(right)
    return len({root(point) for point in range(endpoint_count)})


def main():
    endpoint_count = 6
    pairing = tuple(noncrossing_pairing(tuple(range(endpoint_count))))
    count = sp.Matrix(
        [
            [loop_count(first, second, endpoint_count) for second in pairing]
            for first in pairing
        ]
    )
    d = sp.Symbol("d", positive=True)
    gram = count.applyfunc(lambda loops: d**loops)
    # This order is A=12|34|56, B=12|36|45, C=14|23|56,
    # D=16|23|45, E=16|25|34.
    vector = sp.Matrix([3, -2, -2, 3, -2])
    for label, matching in zip("ABCDE", pairing):
        pair_text = "|".join(f"{left + 1}{right + 1}" for left, right in matching)
        print(f"{label}: {pair_text}")
    print("Loop count:")
    sp.pprint(count)
    print("Gram matrix:")
    sp.pprint(gram)
    print("det(G) =", sp.factor(gram.det()))
    print("v^T G v =", sp.factor((vector.T * gram * vector)[0]))
    print("sum(v) =", sum(vector))
    print("v^T G'(1) v =", (vector.T * gram.diff(d).subs(d, 1) * vector)[0])


if __name__ == "__main__":
    main()
