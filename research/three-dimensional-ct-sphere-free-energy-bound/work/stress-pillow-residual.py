"""Exact flat TT Hessian of scalar spectral powers and log squared.

Run: uv run --with mpmath stress-pillow-residual.py
The log-squared term is only one part of the pillow residual.
"""
import json
from pathlib import Path
import mpmath as m

m.mp.dps = 60


def hessian_trace_power(s, momentum=m.mpf(1), scale=m.mpf(1)):
    return (
        m.gamma(-m.mpf("1.5")-s)*m.gamma(m.mpf("2.5")+s)**2
        *m.rgamma(-s)/m.gamma(5+2*s)/(4*m.pi)**m.mpf("1.5")
        *momentum**3*(momentum**2/scale**2)**s
    )


def main():
    first = m.diff(hessian_trace_power, 0)
    second = m.diff(hessian_trace_power, 0, 2)
    kappa = -4/(3*m.pi**2)
    data = {
        "Tr_log_hessian_at_q_mu_1": m.nstr(first, 32),
        "Tr_log_expected": m.nstr(-m.mpf(1)/256, 32),
        "Tr_log_squared_hessian_at_q_mu_1": m.nstr(second, 32),
        "Tr_log_squared_expected": m.nstr((3+4*m.log(2))/256, 32),
        "isolated_pillow_scalar_log_piece_at_q_mu_1":
            m.nstr(-kappa**2*(m.mpf("1.5")+2*m.log(2)), 32),
    }
    print(json.dumps(data, indent=2))
    Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2)+"\n")


if __name__ == "__main__":
    main()
