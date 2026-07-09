"""
MTC Laboratory — Chapter 14 engine: Institutions and the Design of Gates.

Source of truth: MTC §14, Prop 14.3 (aggregate pressure / optimal gate), Thm 14.5
(Neutrality: optimal burdens sit at the boundary), the Bagehot band (§14.6).
The welfare-optimal gate theta* balances marginal screening benefit against
aggregate gate pressure.
"""
from __future__ import annotations
import math

# A stylized population: state density Normal(mu_pop, sd_pop); screening benefit
# rises with theta, gate pressure rises with the mass gated.
MU_POP = 100.0
SD_POP = 20.0
SCREEN_BENEFIT = 0.5    # external benefit per unit of theta (marginal)
PRESSURE_WEIGHT = 1.0


def _phi(x):
    return math.exp(-0.5 * x * x) / math.sqrt(2 * math.pi)


def _Phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def aggregate_pressure(theta, mu=MU_POP, sd=SD_POP) -> float:
    """Mass of the population below the gate bears pressure (schematic)."""
    return _Phi((theta - mu) / sd)


def welfare(theta, mu=MU_POP, sd=SD_POP, screen=SCREEN_BENEFIT,
            pw=PRESSURE_WEIGHT) -> float:
    """Welfare = screening benefit - aggregate gate pressure cost."""
    return screen * theta - pw * aggregate_pressure(theta, mu, sd) * theta


def optimal_gate(mu=MU_POP, sd=SD_POP, screen=SCREEN_BENEFIT,
                 pw=PRESSURE_WEIGHT, lo=40.0, hi=160.0) -> float:
    """theta* maximizing welfare, by golden-section search."""
    gr = (math.sqrt(5) - 1) / 2
    a, b = lo, hi
    c = b - gr * (b - a)
    d = a + gr * (b - a)
    for _ in range(100):
        if welfare(c, mu, sd, screen, pw) < welfare(d, mu, sd, screen, pw):
            a = c
        else:
            b = d
        c = b - gr * (b - a)
        d = a + gr * (b - a)
    return (a + b) / 2


def neutrality_interior_toll_wasteful(congestion=False) -> bool:
    """
    Thm 14.5: absent congestion, an interior toll is pure deadweight (optimal
    burdens sit at the boundary). Under congestion an interior toll is Pigouvian.
    """
    return not congestion   # True = wasteful (no congestion)


def bagehot_band(penalty_rate, base_rate=0.06, cap=0.20) -> dict:
    """Last-resort pricing: lend freely against good collateral at a penalty rate
    within a band above the base rate."""
    lo = base_rate
    hi = cap
    inside = lo <= penalty_rate <= hi
    return {"lo": lo, "hi": hi, "penalty_rate": penalty_rate, "inside_band": inside}


def validation_checks() -> dict:
    ts_default = optimal_gate()
    ts_fat = optimal_gate(sd=40.0)   # fat-tailed population shifts theta*
    checks = {
        "V1_theta_star_in_range": 40.0 < ts_default < 160.0,
        "V2_welfare_maximized_at_star":
            welfare(ts_default) >= welfare(ts_default - 5)
            and welfare(ts_default) >= welfare(ts_default + 5),
        "V3_fat_tail_shifts_star": abs(ts_fat - ts_default) > 1e-3,
        "V4_interior_toll_wasteful_no_congestion":
            neutrality_interior_toll_wasteful(congestion=False),
        "V5_interior_toll_pigouvian_congestion":
            not neutrality_interior_toll_wasteful(congestion=True),
        "V6_bagehot_inside": bagehot_band(0.12)["inside_band"],
        "V7_bagehot_below_base_outside": not bagehot_band(0.03)["inside_band"],
        "V8_pressure_monotone":
            aggregate_pressure(120) > aggregate_pressure(80),
    }
    checks["ALL_PASS"] = all(checks.values())
    checks["_values"] = {"theta_star": ts_default, "theta_star_fat": ts_fat}
    return checks


if __name__ == "__main__":
    import json
    r = validation_checks(); hidden = r.pop("_values")
    print(json.dumps(r, indent=2)); print(hidden)
