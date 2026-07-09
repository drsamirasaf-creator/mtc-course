"""
MTC Laboratory — Chapter 6 engine: The Algebra of Transformations.

Source of truth: MTC §6, eq (6.1), Example 6.4 (list & securitize, both
commutation failures), Prop 6.5, Prop 6.14. Operations are partial maps on a
two-attribute state (k1 = liquidity, k2 = eligible receivables); composition
shrinks the domain, order changes endpoints (value asymmetry) and can change
the domain itself (domain asymmetry).
"""
from __future__ import annotations
from typing import Optional

# ---- book constants (Example 6.4 primitives) ----
L_GATE_K1 = 6.0          # list: gate k1 >= 6
L_DK1 = -4.0             # list effect: k1 -> k1 - 4
S_GATE_K2 = 5.0          # securitize: gate k2 >= 5
S_DK2 = -5.0             # securitize effect: k2 -> k2 - 5
S_CASH_PRIVATE = 3.0     # cash if executed while private
S_CASH_LISTED = 5.0      # cash if executed while listed (rated-issuer pricing)


class State:
    __slots__ = ("k1", "k2", "listed", "cash")

    def __init__(self, k1, k2, listed=False, cash=0.0):
        self.k1, self.k2, self.listed, self.cash = k1, k2, listed, cash

    def as_tuple(self):
        return (self.k1, self.k2)

    def __repr__(self):
        return f"({self.k1:g},{self.k2:g})"


def op_L(s: Optional[State], gate=L_GATE_K1, dk1=L_DK1) -> Optional[State]:
    """List. Gated on k1 >= gate; effect k1 -> k1 + dk1; becomes listed."""
    if s is None or s.k1 < gate:
        return None
    return State(s.k1 + dk1, s.k2, listed=True, cash=s.cash)


def op_S(s: Optional[State], gate=S_GATE_K2, dk2=S_DK2,
         cash_priv=S_CASH_PRIVATE, cash_list=S_CASH_LISTED) -> Optional[State]:
    """Securitize. Gated on k2 >= gate; monetizes receivables; cash depends on
    whether the firm is listed (rated-issuer pricing)."""
    if s is None or s.k2 < gate:
        return None
    raised = cash_list if s.listed else cash_priv
    return State(s.k1 + raised, s.k2 + dk2, listed=s.listed, cash=s.cash + raised)


def compose(ops, s0: State):
    """Apply ops left-to-right (ops[0] first). Returns final State or None."""
    s = s0
    for f in ops:
        s = f(s)
        if s is None:
            return None
    return s


def commute_at(k1, k2, **kw):
    """Compare L-then-S vs S-then-L from a start state. Returns both outcomes."""
    lk = {k: v for k, v in kw.items() if k in ("gate", "dk1")}
    sk = {k: v for k, v in kw.items()
          if k in ("dk2", "cash_priv", "cash_list")}
    L = lambda s: op_L(s, **({"gate": kw["l_gate"]} if "l_gate" in kw else {}))
    S = lambda s: op_S(s, **({"gate": kw["s_gate"]} if "s_gate" in kw else {}))
    LthenS = compose([L, S], State(k1, k2))   # L first, then S
    SthenL = compose([S, L], State(k1, k2))   # S first, then L
    return {
        "start": (k1, k2),
        "L_then_S": None if LthenS is None else LthenS.as_tuple(),
        "S_then_L": None if SthenL is None else SthenL.as_tuple(),
        "value_asymmetry": (LthenS is not None and SthenL is not None
                            and LthenS.as_tuple() != SthenL.as_tuple()),
        "domain_asymmetry": (LthenS is None) != (SthenL is None),
    }


def validation_checks() -> dict:
    # Value asymmetry at (7,8): L then S -> (8,3); S then L -> (6,3)
    va = commute_at(7, 8)
    # Domain asymmetry at (5,8): S-first completes at (4,3); L-first fails
    da = commute_at(5, 8)
    checks = {
        "V1_LthenS_at_7_8_is_8_3": va["L_then_S"] == (8.0, 3.0),
        "V2_SthenL_at_7_8_is_6_3": va["S_then_L"] == (6.0, 3.0),
        "V3_value_asymmetry_7_8": va["value_asymmetry"],
        "V4_Sfirst_at_5_8_completes_4_3": da["S_then_L"] == (4.0, 3.0),
        "V5_Lfirst_at_5_8_fails": da["L_then_S"] is None,
        "V6_domain_asymmetry_5_8": da["domain_asymmetry"],
        # listing premium earned only when securitizing after listing (+5 vs +3)
        "V7_listing_premium_order_contingent":
            va["L_then_S"][0] - va["S_then_L"][0] == 2.0,   # 8 vs 6 = +2 (5 vs 3)
        "V8_compose_shrinks_domain": da["L_then_S"] is None and da["S_then_L"] is not None,
    }
    checks["ALL_PASS"] = all(checks.values())
    checks["_values"] = {"at_7_8": va, "at_5_8": da}
    return checks


if __name__ == "__main__":
    import json
    r = validation_checks(); hidden = r.pop("_values")
    print(json.dumps(r, indent=2))
    print("at (7,8):", hidden["at_7_8"])
    print("at (5,8):", hidden["at_5_8"])
