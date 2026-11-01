"""Massless three-dimensional TT vertices for the critical-vector prism.

All loop measures are d^3 k/(2 pi)^3.  The metric source is g12=g21=h,
with external source momentum q=(0,0,qz).  This script computes finite
subvertices, not a renormalized c2 value.
Run: uv run --with mpmath stress-prism-momentum.py
"""
from itertools import combinations
import mpmath as m

m.mp.dps = 60


def vec(v):
    return m.matrix([m.mpf(x) for x in v])


def dot(a, b):
    return (a.T * b)[0]


def norm(a):
    return m.sqrt(dot(a, a))


def bubble(a, b):
    return 1 / (8 * norm(a-b))


def triangle(points):
    a, b, c = points
    return 1 / (8 * norm(a-b) * norm(b-c) * norm(c-a))


def triangle_vector(points):
    """Integral of loop momentum over the three denominators."""
    a, b, c = points
    r = [b-a, c-a]
    gram = m.matrix([[dot(x, y) for y in r] for x in r])
    i3 = triangle(points)
    rhs = m.matrix([
        (bubble(a, c)-bubble(b, c)-dot(r[0], r[0])*i3)/2,
        (bubble(a, b)-bubble(b, c)-dot(r[1], r[1])*i3)/2,
    ])
    coeff = m.lu_solve(gram, rhs)
    return coeff[0]*r[0] + coeff[1]*r[1] - a*i3


def box_tt(points):
    """Integral l1*l2 / product_i (l+Qi)^2, using d=3 box reduction."""
    assert norm(points[0]) == 0
    smat = m.matrix([[dot(a-b, a-b) for b in points] for a in points])
    weights = m.lu_solve(smat, m.matrix([1]*4))
    triangles = [
        triangle([points[j] for j in range(4) if j != i]) for i in range(4)
    ]
    i4 = sum(weights[i]*triangles[i] for i in range(4))
    qmat = m.matrix([[points[i][j] for j in range(3)] for i in range(1, 4)])
    inv = qmat**-1
    coeff = []
    constant = []
    for component in (0, 1):
        row = [inv[component, j]/2 for j in range(3)]
        coeff.append([-sum(row)] + row)
        constant.append(-sum(row[j]*dot(points[j+1], points[j+1]) for j in range(3)))
    di_dj = m.matrix(4)
    for i in range(4):
        face = [points[j] for j in range(4) if j != i]
        tri_vec = triangle_vector(face)
        a, b, c = face
        # Integral (l+Qi)^2 over the remaining triangle.
        integral_l2 = bubble(b, c) - 2*dot(a, tri_vec) - dot(a, a)*triangles[i]
        di_dj[i, i] = integral_l2 + 2*dot(points[i], tri_vec) + dot(points[i], points[i])*triangles[i]
        for j in range(i):
            remaining = [points[k] for k in range(4) if k not in (i, j)]
            di_dj[i, j] = di_dj[j, i] = bubble(*remaining)
    answer = constant[0]*constant[1]*i4
    answer += sum((constant[0]*coeff[1][i]+constant[1]*coeff[0][i])*triangles[i] for i in range(4))
    answer += sum(coeff[0][i]*coeff[1][j]*di_dj[i, j] for i in range(4) for j in range(4))
    return answer


def h_vertex(q, k):
    """First TT metric derivative of H=G^2/2."""
    qnorm, a, b = norm(q), norm(k), norm(q+k)
    return k[0]*k[1]*(2*qnorm+a+b)/(8*a*b*(qnorm+a+b)**2)


def v_vertex(q, momenta):
    """First TT metric derivative of V=G12 G23 G31."""
    zero = vec([0, 0, 0])
    total = m.mpf(0)
    for i in range(3):
        a = momenta[i]
        c = momenta[(i+2) % 3]
        total += 2*box_tt([zero, q, q+a, -c])
    return total


def r_vertex(q, momenta):
    """Derivative of R=V-512 H^tensor3 delta."""
    subtraction = m.mpf(0)
    for i in range(3):
        remaining = [momenta[j] for j in range(3) if j != i]
        subtraction += 2*h_vertex(q, momenta[i]) / (norm(remaining[0])*norm(remaining[1]))
    return v_vertex(q, momenta) - subtraction


def print_asymptotic():
    q = vec([0, 0, 1])
    a = vec(["0.7", "1.1", "0.3"])
    b = vec(["-0.6", "0.2", "0.8"])
    soft = vec(["0.3", "-0.7", "0.4"])
    print("L, all-hard R, L^5 R, pair-hard R, L^3 R")
    for exponent in (0, 1, 2, 3, 4):
        scale = m.mpf(10)**exponent
        hard = [scale*a, scale*b, -q-scale*a-scale*b]
        pair = [scale*a, -q-scale*a-soft, soft]
        ra, rp = r_vertex(q, hard), r_vertex(q, pair)
        print(scale, *(m.nstr(x, 18) for x in (ra, scale**5*ra, rp, scale**3*rp)))
    momenta = [a, b, -q-a-b]
    print("generic H' =", m.nstr(h_vertex(q, a), 24))
    print("generic V' =", m.nstr(v_vertex(q, momenta), 24))
    print("generic R' =", m.nstr(r_vertex(q, momenta), 24))


if __name__ == "__main__":
    print_asymptotic()
