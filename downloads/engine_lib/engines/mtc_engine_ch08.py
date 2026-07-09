"""
MTC Laboratory — Chapter 8 engine: Valuation on a Fixed Architecture.

Source of truth: MTC §8.4-8.6, Example 8.5, eq (8.4)-(8.5), Fig 8.1, Cor 8.8.
The gated listing problem: two classes [Private],[Listed], one gated edge, closed
form throughout. State k is GBM under Q. beta solves the fundamental quadratic;
at the book parameters beta = sqrt(3); the free boundary k* ~= 94.6.
"""
from __future__ import annotations
import math

# ---- book constants (Example 8.5) ----
MU = 0.02          # risk-neutral drift
SIGMA = 0.2        # volatility
R = 0.06           # discount rate
GAMMA_L = 10.0     # listing monetary cost
PI_P = 0.03        # private payoff flow coefficient
PI_L = 0.04        # listed payoff flow coefficient
# listing gain slope: V_L(k)=0.04k/(r-mu)=k; private perpetuity 0.75k; gain = 0.25k - gamma_L
GAIN_SLOPE = 0.25
PRIVATE_PERP = 0.75


def beta(mu=MU, sigma=SIGMA, r=R) -> float:
    """
    Positive root of (1/2) sigma^2 beta(beta-1) + mu beta - r = 0.
    At book params this is 0.02 beta^2 = 0.06 -> beta = sqrt(3).
    """
    a = 0.5 * sigma ** 2
    b = mu - 0.5 * sigma ** 2
    c = -r
    disc = b * b - 4 * a * c
    return (-b + math.sqrt(disc)) / (2 * a)


def free_boundary(mu=MU, sigma=SIGMA, r=R, gamma_L=GAMMA_L,
                  gain_slope=GAIN_SLOPE) -> float:
    """k* = (beta/(beta-1)) * (gamma_L / gain_slope). Book ~= 94.6."""
    b = beta(mu, sigma, r)
    return (b / (b - 1.0)) * (gamma_L / gain_slope)


def listing_gain(k, gamma_L=GAMMA_L, gain_slope=GAIN_SLOPE) -> float:
    """G(k) = 0.25 k - gamma_L."""
    return gain_slope * k - gamma_L


def private_value(k, mu=MU, sigma=SIGMA, r=R, gamma_L=GAMMA_L,
                  gain_slope=GAIN_SLOPE) -> float:
    """
    V_P(k): private perpetuity plus option value below k*, list-now above.
    V_P(k) = 0.75 k + G(k*) (k/k*)^beta   for k < k*,   else 0.75k + G(k).
    """
    b = beta(mu, sigma, r)
    ks = free_boundary(mu, sigma, r, gamma_L, gain_slope)
    if k < ks:
        return PRIVATE_PERP * k + listing_gain(ks, gamma_L, gain_slope) * (k / ks) ** b
    return PRIVATE_PERP * k + listing_gain(k, gamma_L, gain_slope)


def value_curve(k_min=20.0, k_max=160.0, n=141, **kw) -> dict:
    ks = free_boundary(**{k: v for k, v in kw.items()
                          if k in ('mu', 'sigma', 'r', 'gamma_L', 'gain_slope')})
    xs = [k_min + (k_max - k_min) * i / (n - 1) for i in range(n)]
    return {"k": xs, "V_P": [private_value(x, **kw) for x in xs],
            "private_perp": [PRIVATE_PERP * x for x in xs],
            "list_now": [PRIVATE_PERP * x + listing_gain(x) for x in xs],
            "k_star": ks, "beta": beta(**{k: v for k, v in kw.items()
                                          if k in ('mu', 'sigma', 'r')})}


def gate_pressure(theta, mu=MU, sigma=SIGMA, r=R, **kw) -> float:
    """
    Smooth-pasting defect / gate pressure at a binding gate theta > k*: the
    shortfall in the value's slope where the gate binds. Zero for slack gates.
    """
    ks = free_boundary(mu, sigma, r, **{k: v for k, v in kw.items()
                                        if k in ('gamma_L', 'gain_slope')})
    return max(theta - ks, 0.0)   # positive only when the gate is above k*


def validation_checks() -> dict:
    b = beta()
    ks = free_boundary()
    checks = {
        "V1_beta_sqrt3": abs(b - math.sqrt(3)) < 1e-9,
        "V2_beta_approx_1p732": abs(b - 1.7320508) < 1e-6,
        "V3_k_star_94p6": abs(ks - 94.6) < 0.1,
        "V4_k_star_exact_form": abs(ks - 40 * b / (b - 1)) < 1e-9,
        "V5_gain_zero_at_40": abs(listing_gain(40.0)) < 1e-9,   # 0.25*40-10=0
        "V6_slack_gate_zero_pressure": gate_pressure(50.0) == 0.0,
        "V7_binding_gate_positive_pressure": gate_pressure(120.0) > 0.0,
        "V8_smooth_paste_continuity":
            abs(private_value(ks - 1e-6) - private_value(ks + 1e-6)) < 1e-3,
    }
    checks["ALL_PASS"] = all(checks.values())
    checks["_values"] = {"beta": b, "k_star": ks,
                         "V_P_at_50": private_value(50.0),
                         "V_P_at_100": private_value(100.0)}
    return checks


if __name__ == "__main__":
    import json
    r = validation_checks(); hidden = r.pop("_values")
    print(json.dumps(r, indent=2))
    print(f"beta={hidden['beta']:.6f}  k*={hidden['k_star']:.4f}")
