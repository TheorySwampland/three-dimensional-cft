"""Check the two analytically reduced auxiliary self-energy subintegrals.

Run: uv run --with mpmath stress-selfenergy.py
This script does not evaluate the full stress response.
"""
import mpmath as m

m.mp.dps = 60


def prism(delta, momentum=m.mpf(1), scale=m.mpf(1)):
    return (
        scale ** (4 * delta) * momentum ** (-1 - 4 * delta)
        / (2 * m.pi ** m.mpf("1.5"))
        * m.gamma(1 - delta) ** 2
        * m.gamma(-m.mpf(".5") + 2 * delta)
        / (m.gamma(m.mpf(".5") + delta) ** 2 * m.gamma(2 - 2 * delta))
    )


def tetrahedron_ratio(delta, distance=m.mpf(1), scale=m.mpf(1)):
    return (
        4 / m.pi ** m.mpf("1.5")
        * m.gamma(delta) ** 2
        * m.gamma(m.mpf("1.5") - 2 * delta)
        / (
            (1 - 2 * delta) * (1 - delta)
            * m.gamma(m.mpf("1.5") - delta) ** 2
            * m.gamma(2 * delta)
        )
        * (scale * distance) ** (2 * delta)
    )


def main():
    print("Prism finite value:", m.nstr(prism(m.mpf(0)), 30))
    print("Prism expected:", m.nstr(-1 / m.pi ** 2, 30))
    print("Prism relative first derivative:",
          m.nstr(m.diff(prism, m.mpf(0)) / prism(m.mpf(0)), 30))
    print("Tetrahedron pole coefficient:", m.nstr(16 / m.pi ** 2, 30))
    for delta in map(m.mpf, ("1e-3", "1e-5", "1e-7")):
        finite = tetrahedron_ratio(delta) - 16 / (m.pi ** 2 * delta)
        print("delta =", delta, "subtracted finite =", m.nstr(finite, 30))
    print("Tetrahedron expected finite:", m.nstr(48 / m.pi ** 2, 30))


if __name__ == "__main__":
    main()
