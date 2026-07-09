"""
MTC Laboratory — Chapter 1 engine: The Miniature Capital System.

Source of truth: Mathematical Theory of Capital, Example 1.7, Proposition 1.9,
Example 1.10(iii). Every default reproduces the book's exact numbers; overrides
are OPTIONAL kwargs that DEFAULT to the book constants (module globals are never
mutated). validation_checks() must return ALL_PASS=True.

Book setup (risk-neutral, r=0, equal-prob coin at t=1):
  operate payoffs (t=2):  up=120, down=60
  listing edge:  cost 10 -> payoffs up=150, down=55   (exercise: up only)
  securitization (mintable, kappa=2 at t=0):  cost 5 -> up=100, down=80 (down only)
  expansion edge (2nd pathway, kappa2=3):     cost 12 -> up=160, down=40 (up only)
Targets: V_state=90, V_path=100, premium=5.5, V_B=105.5, kappa*=7.5, joint=6.5.
"""
from __future__ import annotations

# ---- book constants (the Example 1.7 primitives; = engine defaults) ----
P_UP = 0.5            # risk-neutral prob of up
OP_UP, OP_DN = 120.0, 60.0
LIST_COST, LIST_UP, LIST_DN = 10.0, 150.0, 55.0
SEC_KAPPA, SEC_COST, SEC_UP, SEC_DN = 2.0, 5.0, 100.0, 80.0
EXP_KAPPA, EXP_COST, EXP_UP, EXP_DN = 3.0, 12.0, 160.0, 40.0


def _ev(up: float, dn: float, p_up: float) -> float:
    return p_up * up + (1.0 - p_up) * dn


def state_value(op_up=OP_UP, op_dn=OP_DN, p_up=P_UP) -> float:
    """V_state: operate as it stands, no transformations. Book = 90."""
    return _ev(op_up, op_dn, p_up)


def path_value(op_up=OP_UP, op_dn=OP_DN, list_cost=LIST_COST,
               list_up=LIST_UP, list_dn=LIST_DN, p_up=P_UP) -> float:
    """V_path: traverse the frozen architecture (listing edge). Book = 100."""
    up = max(op_up, list_up - list_cost)
    dn = max(op_dn, list_dn - list_cost)
    return _ev(up, dn, p_up)


def architecture_premium(kappa=SEC_KAPPA, op_up=OP_UP, op_dn=OP_DN,
                         list_cost=LIST_COST, list_up=LIST_UP, list_dn=LIST_DN,
                         sec_cost=SEC_COST, sec_up=SEC_UP, sec_dn=SEC_DN,
                         p_up=P_UP) -> float:
    """
    Premium from minting the securitization pathway. Book = 5.5 at kappa=2.
    Improvement over the frozen-architecture best, per state, minus the mint fee.
    """
    best_up = max(op_up, list_up - list_cost)
    best_dn = max(op_dn, list_dn - list_cost)
    imp_up = max(sec_up - sec_cost - best_up, 0.0)
    imp_dn = max(sec_dn - sec_cost - best_dn, 0.0)
    gross = _ev(imp_up, imp_dn, p_up)
    return gross - kappa


def kappa_star(op_up=OP_UP, op_dn=OP_DN, list_cost=LIST_COST,
               list_up=LIST_UP, list_dn=LIST_DN, sec_cost=SEC_COST,
               sec_up=SEC_UP, sec_dn=SEC_DN, p_up=P_UP) -> float:
    """Threshold kappa at which the premium hits zero. Book = 7.5."""
    return architecture_premium(kappa=0.0, op_up=op_up, op_dn=op_dn,
                                list_cost=list_cost, list_up=list_up,
                                list_dn=list_dn, sec_cost=sec_cost,
                                sec_up=sec_up, sec_dn=sec_dn, p_up=p_up)


def system_B_value(**kw) -> float:
    """Full decomposition V_B = state + path-increment + premium. Book = 105.5."""
    return path_value(**{k: v for k, v in kw.items()
                         if k in ('op_up', 'op_dn', 'list_cost',
                                  'list_up', 'list_dn', 'p_up')}) \
        + architecture_premium(**kw)


def joint_premium(kappa=SEC_KAPPA, kappa2=EXP_KAPPA, op_up=OP_UP, op_dn=OP_DN,
                  list_cost=LIST_COST, list_up=LIST_UP, list_dn=LIST_DN,
                  sec_cost=SEC_COST, sec_up=SEC_UP, sec_dn=SEC_DN,
                  exp_cost=EXP_COST, exp_up=EXP_UP, exp_dn=EXP_DN,
                  p_up=P_UP) -> dict:
    """
    Two-pathway additivity, Example 1.10(iii). Book: joint = 6.5 = 5.5 + 1.
    Returns each stand-alone premium, the joint, and whether they add.
    """
    prem_sec = architecture_premium(kappa=kappa, op_up=op_up, op_dn=op_dn,
                                    list_cost=list_cost, list_up=list_up,
                                    list_dn=list_dn, sec_cost=sec_cost,
                                    sec_up=sec_up, sec_dn=sec_dn, p_up=p_up)
    # expansion pathway stand-alone
    best_up = max(op_up, list_up - list_cost)
    best_dn = max(op_dn, list_dn - list_cost)
    exp_up_imp = max(exp_up - exp_cost - best_up, 0.0)
    exp_dn_imp = max(exp_dn - exp_cost - best_dn, 0.0)
    prem_exp = _ev(exp_up_imp, exp_dn_imp, p_up) - kappa2
    # joint: both minted, best across all four exercise choices per state
    up = max(op_up, list_up - list_cost, sec_up - sec_cost, exp_up - exp_cost)
    dn = max(op_dn, list_dn - list_cost, sec_dn - sec_cost, exp_dn - exp_cost)
    v_both = _ev(up, dn, p_up) - kappa - kappa2
    joint = v_both - path_value(op_up=op_up, op_dn=op_dn, list_cost=list_cost,
                                list_up=list_up, list_dn=list_dn, p_up=p_up)
    return {"premium_securitization": prem_sec, "premium_expansion": prem_exp,
            "joint_premium": joint, "V_both_pathways": v_both,
            "additive": abs(joint - (prem_sec + prem_exp)) < 1e-9}


def waterfall(**kw) -> dict:
    """Decomposition waterfall for the app: state, path increment, premium."""
    vs = state_value(**{k: v for k, v in kw.items()
                        if k in ('op_up', 'op_dn', 'p_up')})
    vp = path_value(**{k: v for k, v in kw.items()
                      if k in ('op_up', 'op_dn', 'list_cost',
                               'list_up', 'list_dn', 'p_up')})
    prem = architecture_premium(**kw)
    return {"state_value": vs, "path_increment": vp - vs,
            "architecture_premium": prem, "V_B": vp + prem,
            "V_A": vp}  # System A has zero premium


def validation_checks() -> dict:
    """Flat {V1..Vn: bool, ALL_PASS: bool} + hidden _values for debugging."""
    vs = state_value()
    vp = path_value()
    prem = architecture_premium()
    vb = system_B_value()
    ks = kappa_star()
    jp = joint_premium()
    checks = {
        "V1_state_value_90": abs(vs - 90.0) < 1e-9,
        "V2_path_value_100": abs(vp - 100.0) < 1e-9,
        "V3_premium_5p5": abs(prem - 5.5) < 1e-9,
        "V4_VB_105p5": abs(vb - 105.5) < 1e-9,
        "V5_kappa_star_7p5": abs(ks - 7.5) < 1e-9,
        "V6_joint_6p5": abs(jp["joint_premium"] - 6.5) < 1e-9,
        "V7_additive": jp["additive"],
        "V8_premium_expansion_1": abs(jp["premium_expansion"] - 1.0) < 1e-9,
    }
    checks["ALL_PASS"] = all(checks.values())
    checks["_values"] = {"state": vs, "path": vp, "premium": prem, "V_B": vb,
                         "kappa_star": ks, **jp}
    return checks


if __name__ == "__main__":
    import json
    r = validation_checks()
    hidden = r.pop("_values")
    print(json.dumps(r, indent=2))
    print("\n_values:", json.dumps(hidden, indent=2))
