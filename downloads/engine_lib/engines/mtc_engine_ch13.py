"""
MTC Laboratory — Chapter 13 engine: Crisis (coupled exposure & transformation).

Source of truth: MTC §13, Example 13.7 (three firms, two fates), the Coupled
Clearing Theorem, Appendix B.5 (crisis route book). Firms owe 9, hold cash 2 +
one asset; loaded price P(s)=max(12-5s,1) with s forced sellers; forced when
2+P(s)-9 < 0. From {A}: S- = {A}; from all: S+ = {A,B,C}; gap = {B,C}.
"""
from __future__ import annotations
try:
    from app.signature_params import APPENDIX_B
except ModuleNotFoundError:
    import os, sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from signature_params import APPENDIX_B

DEBT = 9.0
CASH = 2.0
FIRMS = ["A", "B", "C"]


def loaded_price(s: int) -> float:
    """P(s) = max(12 - 5s, 1) for s forced sellers."""
    return max(12.0 - 5.0 * s, 1.0)


def marked_equity(s: int, cash=CASH, debt=DEBT) -> float:
    return cash + loaded_price(s) - debt


def clear(forced_start: set) -> set:
    """
    Iterate the coupled clearing map to a fixed point. A firm is forced if its
    marked equity at the current forced count is negative (or it can't pay).
    Firm A is always forced (cash-destroying shock).
    """
    forced = set(forced_start) | {"A"}
    while True:
        s = len(forced)
        new = {"A"}
        for f in FIRMS:
            if f == "A":
                continue
            if marked_equity(s) < 0 or f in forced:
                # a firm already forced stays; a fundamentally-negative firm joins
                if marked_equity(s) < 0:
                    new.add(f)
        if new == forced:
            return forced
        forced = new


def least_fixed_point() -> set:
    """S-: iterate from {A} only (orderly equilibrium)."""
    return clear(set())


def greatest_fixed_point() -> set:
    """S+: iterate from everybody forced (the spiral)."""
    return clear(set(FIRMS))


def crisis_gap() -> list:
    return sorted(greatest_fixed_point() - least_fixed_point())


def route_book() -> dict:
    """Appendix B.5: proceeds, affordability, tolerated-failure count."""
    return dict(APPENDIX_B["crisis"])


def validation_checks() -> dict:
    sminus = least_fixed_point()
    splus = greatest_fixed_point()
    gap = crisis_gap()
    rb = route_book()
    checks = {
        "V1_P_at_s1_is_7": loaded_price(1) == 7.0,
        "V2_P_at_s3_is_1": loaded_price(3) == 1.0,
        "V3_neighbors_mark_0_at_s1": marked_equity(1) == 0.0,
        "V4_all_forced_at_s3": marked_equity(3) == -6.0,
        "V5_Sminus_is_A": sminus == {"A"},
        "V6_Splus_is_ABC": splus == {"A", "B", "C"},
        "V7_gap_is_BC": gap == ["B", "C"],
        "V8_tolerated_failure_1": rb["tolerated_failure_count"] == 1,
    }
    checks["ALL_PASS"] = all(checks.values())
    checks["_values"] = {"S_minus": sorted(sminus), "S_plus": sorted(splus),
                         "gap": gap, "route_book": rb}
    return checks


if __name__ == "__main__":
    import json
    r = validation_checks(); hidden = r.pop("_values")
    print(json.dumps(r, indent=2)); print(hidden["S_minus"], hidden["S_plus"], hidden["gap"])
