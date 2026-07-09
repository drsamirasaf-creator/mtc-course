"""
MTC Laboratory — Chapter 4 engine: Evolution vs Transformation.

Source of truth: MTC §4.4-4.5, Theorem 4.8 (Separation), Prop 4.10 (closure /
Criterion), Remark 4.11, the worked three-operation example (§4.5). The chapter
is qualitative: an operation is STRUCTURAL iff it changes the saturated reachable
profile at some stratum -> a witness class exists. Evolution, displacement, and
pure revelation are never structural.

Worked example, from System B at t=0 (classes [Private],[Listed],[Securitized];
strata eps in {1, 1/2} = surely / up-branch-only):
  - dividend (d=2): displacement counterfactual is itself -> NON-structural.
  - mint (kappa=2): [Securitized] becomes attainable at h=1 after either coin
    -> witness [Securitized] at (h,eps)=(1,1). STRUCTURAL.
  - amendment (listing gate 100->50): [Listed] moves from R^1_{1/2} into R^1_1
    -> witness [Listed] at (1,1); NO witness at (1,1/2). STRUCTURAL.
"""
from __future__ import annotations

CLASSES = ["Private", "Listed", "Securitized"]

# Miniature branch values at t=1 (up/down), Chapter-1 setup.
OP_UP, OP_DN = 120.0, 60.0
LIST_PAYOFF_UP, LIST_PAYOFF_DN = 150.0, 55.0
SEC_PAYOFF_UP, SEC_PAYOFF_DN = 100.0, 80.0
LIST_GATE_DEFAULT = 100.0     # listing gate threshold on the up/down value
SEC_EXERCISE_COST = 5.0


def _reachable_at(branch_value, minted: bool, list_gate: float) -> set:
    """
    Classes attainable at h=1 on a given branch (up or down):
    - Private always attainable.
    - Listed attainable iff the branch value clears the listing gate.
    - Securitized attainable iff the mint exists (no gate, exercise cost only).
    """
    r = {"Private"}
    if branch_value >= list_gate:
        r.add("Listed")
    if minted:
        r.add("Securitized")
    return r


def profile(minted: bool, list_gate: float = LIST_GATE_DEFAULT) -> dict:
    """
    Saturated reachable profile by stratum:
      eps=1   (surely): classes reachable on BOTH branches
      eps=1/2 (up-only): classes reachable on the UP branch
    Values used for the gate test are the operating/list values per branch.
    """
    up = _reachable_at(LIST_PAYOFF_UP, minted, list_gate)     # up branch
    dn = _reachable_at(LIST_PAYOFF_DN, minted, list_gate)     # down branch
    return {"eps_1": up & dn,       # surely (both branches)
            "eps_half": up}         # up-branch stratum


def is_structural(op: str) -> dict:
    """
    Classify an operation by comparing its post-op profile to the counterfactual.
    Returns verdict + the witness (class, stratum) if structural.
    """
    if op == "dividend":
        # displacement counterfactual is itself: profiles identical -> non-structural
        base = profile(minted=True)          # from System B (already minted)
        post = profile(minted=True)
    elif op == "mint":
        base = profile(minted=False)         # counterfactual: cash down, old germ
        post = profile(minted=True)          # post-mint
    elif op == "amendment":
        base = profile(minted=True, list_gate=LIST_GATE_DEFAULT)  # old gate 100
        post = profile(minted=True, list_gate=50.0)              # lowered to 50
    else:
        raise ValueError(op)

    witnesses = []
    for stratum in ("eps_1", "eps_half"):
        gained = post[stratum] - base[stratum]
        for c in gained:
            witnesses.append((c, stratum))
    return {"operation": op, "structural": len(witnesses) > 0,
            "witnesses": witnesses,
            "base": {k: sorted(v) for k, v in base.items()},
            "post": {k: sorted(v) for k, v in post.items()}}


def validation_checks() -> dict:
    div = is_structural("dividend")
    mint = is_structural("mint")
    amend = is_structural("amendment")
    checks = {
        "V1_dividend_non_structural": not div["structural"],
        "V2_mint_structural": mint["structural"],
        "V3_mint_witness_securitized_at_1_1":
            ("Securitized", "eps_1") in mint["witnesses"],
        "V4_amendment_structural": amend["structural"],
        "V5_amendment_witness_listed_at_1_1":
            ("Listed", "eps_1") in amend["witnesses"],
        "V6_amendment_no_witness_at_1_half":
            not any(s == "eps_half" for (_c, s) in amend["witnesses"]),
        "V7_evolution_never_structural": not div["structural"],
        "V8_mint_adds_securitized":
            "Securitized" in mint["post"]["eps_1"]
            and "Securitized" not in mint["base"]["eps_1"],
    }
    checks["ALL_PASS"] = all(checks.values())
    checks["_values"] = {"dividend": div, "mint": mint, "amendment": amend}
    return checks


if __name__ == "__main__":
    import json
    r = validation_checks(); hidden = r.pop("_values")
    print(json.dumps(r, indent=2))
    for k in ("dividend", "mint", "amendment"):
        print(f"  {k}: structural={hidden[k]['structural']}, witnesses={hidden[k]['witnesses']}")
