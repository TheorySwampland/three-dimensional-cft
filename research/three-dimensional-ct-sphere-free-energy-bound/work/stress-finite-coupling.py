"""Flat self-energy submasters in one finite-u local scalar completion.

Run: uv run --with mpmath stress-finite-coupling.py
These are subintegrals, not the full metric response or c2.
"""
import json
from pathlib import Path
import mpmath as m

m.mp.dps = 50


def prism_j(t):
    return (-2*m.polylog(2, -t)-m.log(2+t)*m.log(1+t)
            +m.polylog(2, (1+t)/(2+t))-m.polylog(2, 1/(2+t)))


def prism_subtracted(ratio):
    # p=1, M=ratio; subtract the scalar-coincidence term 2 M/pi^2.
    return ratio**2/m.pi**2*prism_j(1/ratio)-2*ratio/m.pi**2


def tetrahedron_bracket(ratio):
    low = m.quad(lambda t: ratio/(ratio+t)*t*m.asinh(t)/m.sqrt(1+t*t), [0, 1])
    high = m.quad(lambda x: ratio/(x*(1+ratio*x))*
                  (m.asinh(x)/m.sqrt(1+x*x)-x), [0, 1])
    return m.log(1+ratio)+low+high


def pillow_bracket(ratio):
    def low(t):
        return ratio/(ratio+t)*(t*t*m.log((1+t)/(1-t))-2*t)
    def high(x):
        # Avoid endpoint cancellation by a convergent odd-power series.
        if x < m.mpf(".01"):
            remainder = sum(2*x**(2*j-1)/(2*j+1) for j in range(2, 16))
        else:
            remainder = m.log((1+x)/(1-x))/x**2-2/x-2*x/3
        return ratio/(x*(1+ratio*x))*remainder
    return m.mpf(2)/3*m.log(1+ratio)+m.quad(low, [0, 1])+m.quad(high, [0, 1])


def main():
    values = []
    for ratio in map(m.mpf, (1, 10, 100, 1000, 10000)):
        row = {
            "M_over_p": str(ratio),
            "prism_after_mass_term": m.nstr(prism_subtracted(ratio), 24),
            "tetrahedron_log_subtracted_bracket": m.nstr(tetrahedron_bracket(ratio)-m.log(ratio), 24),
            "pillow_log_subtracted_bracket": m.nstr(pillow_bracket(ratio)-m.mpf(2)/3*m.log(ratio), 24),
        }
        values.append(row)
        print(json.dumps(row))
    limits = {"prism": m.nstr(-1/m.pi**2, 24),
              "tetrahedron_bracket": "0",
              "pillow_bracket": m.nstr(m.mpf(2)/9, 24)}
    print("limits", json.dumps(limits))
    Path(__file__).with_suffix(".json").write_text(json.dumps({"data": values, "limits": limits}, indent=2)+"\n")


if __name__ == "__main__":
    main()
