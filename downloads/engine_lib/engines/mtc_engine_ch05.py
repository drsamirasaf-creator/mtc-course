"""
MTC Laboratory — Chapter 5 engine: The Transformation Network & Reachability.

Source of truth: MTC §5.2-5.4, Fig 5.1, Example 5.2, Tables 5.2-5.3, Cor 5.8.
Computes the four reachability strata on the signature network and the two
Kleene iterations whose gap (R_Vplus \\ R_Fminus) = {Securitized}.
"""
from __future__ import annotations
try:
    from app.signature_params import SIGNATURE_NETWORK as SN
except ModuleNotFoundError:
    import os, sys
    _here = os.path.dirname(os.path.abspath(__file__))
    for _p in (os.path.dirname(_here),
               os.path.dirname(os.path.dirname(os.path.dirname(_here)))):
        if _p not in sys.path:
            sys.path.insert(0, _p)
    try:
        from signature_params import SIGNATURE_NETWORK as SN
    except ModuleNotFoundError:
        from app.signature_params import SIGNATURE_NETWORK as SN

CLASSES = SN["classes"]
START = "Private"


def _adj(include_mintable: bool, gates: dict):
    """Adjacency respecting gate satisfiability; optionally include mintable edges."""
    adj = {c: [] for c in CLASSES}
    for src, dst, mon, tq, gate in SN["edges"]:
        is_mint = (src, dst) in SN["mintable_edges"]
        if is_mint and not include_mintable:
            continue
        if gate is not None and not gates.get(gate, False):
            continue
        adj[src].append((dst, mon, tq))
    return adj


def _reach(adj, start=START) -> set:
    seen, stack = {start}, [start]
    while stack:
        u = stack.pop()
        for (v, _m, _t) in adj[u]:
            if v not in seen:
                seen.add(v); stack.append(v)
    return seen


def stratum_mechanical() -> dict:
    """R_M: any route ignoring gates and financing (all edges live)."""
    adj = _adj(include_mintable=True, gates={g: True for g in SN["gate_satisfiable"]})
    r = _reach(adj)
    return {c: c in r for c in CLASSES}


def stratum_legal() -> dict:
    """R_L: gates must be satisfiable (JV partner unavailable -> JV out)."""
    adj = _adj(include_mintable=True, gates=SN["gate_satisfiable"])
    r = _reach(adj)
    return {c: c in r for c in CLASSES}


def _viability(pledged_value: float) -> set:
    """
    Kleene closure under value-coupled financing: the securitization step is
    affordable iff its cost <= ell + lambda * pledged_value. Other gated/legal
    edges follow the legal stratum.
    """
    ell, lam = SN["ell"], SN["lambda"]
    affordable_sec = SN["sec_step_cost"] <= ell + lam * pledged_value
    gates = dict(SN["gate_satisfiable"])
    if not affordable_sec:
        gates["eligible_assets"] = False  # sec route blocked by financing
    adj = _adj(include_mintable=True, gates=gates)
    return _reach(adj)


def stratum_Vplus() -> dict:
    """Optimistic (greatest) fixed point: pledge the program-inclusive value."""
    r = _viability(SN["pledged_program"])      # 22 -> sec affordable
    return {c: c in r for c in CLASSES}


def stratum_Fminus() -> dict:
    """Grounded (least) fixed point: pledge only standalone value."""
    r = _viability(SN["pledged_standalone"])   # 18 -> sec unaffordable
    return {c: c in r for c in CLASSES}


def viability_gap() -> list:
    vp, fm = stratum_Vplus(), stratum_Fminus()
    return [c for c in CLASSES if vp[c] and not fm[c]]


def kleene_transcript() -> dict:
    """Table 5.3: the two iterations with pledged value + affordability."""
    ell, lam = SN["ell"], SN["lambda"]
    cap_bottom = ell + lam * SN["pledged_standalone"]   # 3 + 0.5*18 = 12
    cap_top = ell + lam * SN["pledged_program"]         # 3 + 0.5*22 = 14
    cost = SN["sec_step_cost"]                          # 13
    return {
        "bottom": {"pledged": SN["pledged_standalone"], "capacity": cap_bottom,
                   "cost": cost, "affordable": cost <= cap_bottom,
                   "fixed_point": [c for c, v in stratum_Fminus().items() if v]},
        "top": {"pledged": SN["pledged_program"], "capacity": cap_top,
                "cost": cost, "affordable": cost <= cap_top,
                "fixed_point": [c for c, v in stratum_Vplus().items() if v]},
        "gap": viability_gap(),
    }


def strata_table() -> dict:
    return {"R_M": stratum_mechanical(), "R_L": stratum_legal(),
            "R_Vplus": stratum_Vplus(), "R_Fminus": stratum_Fminus()}


def validation_checks() -> dict:
    st = strata_table()
    exp = SN["strata_table"]
    kt = kleene_transcript()
    checks = {
        "V1_R_M_matches": st["R_M"] == exp["R_M"],
        "V2_R_L_matches": st["R_L"] == exp["R_L"],
        "V3_R_Vplus_matches": st["R_Vplus"] == exp["R_Vplus"],
        "V4_R_Fminus_matches": st["R_Fminus"] == exp["R_Fminus"],
        "V5_gap_is_securitized": viability_gap() == ["Securitized"],
        "V6_JV_legally_unreachable": not st["R_L"]["JV"],
        "V7_bottom_sec_unaffordable": not kt["bottom"]["affordable"],
        "V8_top_sec_affordable": kt["top"]["affordable"],
    }
    checks["ALL_PASS"] = all(checks.values())
    checks["_values"] = {"strata": st, "kleene": kt}
    return checks


if __name__ == "__main__":
    import json
    r = validation_checks(); hidden = r.pop("_values")
    print(json.dumps(r, indent=2))
    print("gap:", hidden["kleene"]["gap"],
          "| bottom cap:", hidden["kleene"]["bottom"]["capacity"],
          "| top cap:", hidden["kleene"]["top"]["capacity"])
