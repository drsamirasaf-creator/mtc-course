"""
MTC Laboratory — Chapter 2 engine: The Aggregation Problem (reswitching).

Source of truth: MTC §2.6, equations (2.2)-(2.3), Table 2.2. Two techniques
produce one unit of output at date 0 using dated labor at wage 1; with x = 1+r,
    c_A(r) = 7 x^2
    c_B(r) = 2 x^3 + 6 x
They exchange places where c_A = c_B, i.e. 2x^2 - 7x + 6 = 0  ->  x in {3/2, 2},
so the switches occur at r = 50% and r = 100%. Technique A is cost-minimizing at
r=20%, loses to B at r=75%, returns at r=150%: choice is NOT monotone in r.
"""
from __future__ import annotations

# ---- book constants (the reswitching primitives; = engine defaults) ----
A_C2, A_P2 = 7.0, 2          # c_A = 7 * x^2
B_C3, B_P3, B_C1, B_P1 = 2.0, 3, 6.0, 1   # c_B = 2 x^3 + 6 x


def cost_A(r: float, a_c2=A_C2, a_p2=A_P2) -> float:
    x = 1.0 + r
    return a_c2 * x ** a_p2


def cost_B(r: float, b_c3=B_C3, b_p3=B_P3, b_c1=B_C1, b_p1=B_P1) -> float:
    x = 1.0 + r
    return b_c3 * x ** b_p3 + b_c1 * x ** b_p1


def cheaper_technique(r: float, **kw) -> str:
    ca, cb = cost_A(r, **{k: v for k, v in kw.items() if k in ('a_c2', 'a_p2')}), \
             cost_B(r, **{k: v for k, v in kw.items()
                          if k in ('b_c3', 'b_p3', 'b_c1', 'b_p1')})
    if abs(ca - cb) < 1e-12:
        return "tie"
    return "A" if ca < cb else "B"


def switch_points(a_c2=A_C2, b_c3=B_C3, b_c1=B_C1) -> list[float]:
    """
    Roots of c_A = c_B in r. For the book defaults this reduces (divide by x) to
    2 x^2 - 7 x + 6 = 0 -> x in {3/2, 2} -> r in {0.5, 1.0}. Solved generally as a
    quadratic in x from a*x^2 = c3*x^3 + c1*x  ->  c3 x^2 - a x + c1 = 0 ... but
    the book's form is a x^2 = c3 x^3 + c1 x -> divide by x: c3 x^2 - a x + c1 = 0.
    """
    # c3 x^2 - a x + c1 = 0   (after dividing c_A = c_B by x)
    A_, B_, C_ = b_c3, -a_c2, b_c1
    disc = B_ * B_ - 4 * A_ * C_
    if disc < 0:
        return []
    import math
    xs = [(-B_ + math.sqrt(disc)) / (2 * A_),
          (-B_ - math.sqrt(disc)) / (2 * A_)]
    rs = sorted(x - 1.0 for x in xs if x > 0)  # r = x - 1
    return rs


def cost_curves(r_min=0.0, r_max=1.6, n=161, **kw) -> dict:
    """Sampled curves for the reswitching explorer plot."""
    rs = [r_min + (r_max - r_min) * i / (n - 1) for i in range(n)]
    return {"r": rs,
            "c_A": [cost_A(r) for r in rs],
            "c_B": [cost_B(r) for r in rs],
            "switch_points": switch_points(**kw)}


def validation_checks() -> dict:
    sp = switch_points()
    checks = {
        "V1_switch_r_0p5": any(abs(r - 0.5) < 1e-9 for r in sp),
        "V2_switch_r_1p0": any(abs(r - 1.0) < 1e-9 for r in sp),
        "V3_two_switches": len(sp) == 2,
        "V4_A_at_r20": cheaper_technique(0.20) == "A",
        "V5_B_at_r75": cheaper_technique(0.75) == "B",
        "V6_A_at_r150": cheaper_technique(1.50) == "A",
        "V7_cA_r20_10p08": abs(cost_A(0.20) - 10.08) < 1e-9,
        "V8_cB_r20_10p656": abs(cost_B(0.20) - 10.656) < 1e-9,
    }
    checks["ALL_PASS"] = all(checks.values())
    checks["_values"] = {"switch_points": sp,
                         "cA_20_75_150": [cost_A(0.2), cost_A(0.75), cost_A(1.5)],
                         "cB_20_75_150": [cost_B(0.2), cost_B(0.75), cost_B(1.5)]}
    return checks


if __name__ == "__main__":
    import json
    r = validation_checks(); hidden = r.pop("_values")
    print(json.dumps(r, indent=2)); print("_values:", json.dumps(hidden, indent=2))
