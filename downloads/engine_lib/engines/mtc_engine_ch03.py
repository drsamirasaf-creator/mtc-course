"""
MTC Laboratory — Chapter 3 engine: Representation and the Impossibility of a Scalar.

Source of truth: MTC §3.6, Lemmas 3.16-3.17 (tie / ladder), Theorem 3.18
(Scalar Impossibility), Proposition 3.24 (license cells). The chapter is
structural: the validating computation is the tie-chain / gate-crossing witness,
not a single scalar.

Worked seed (IM Exercise 3.7b): linear scalar phi = 2 k1 + 3 k2. A tie pair
p ~ p+(s,-delta) requires 2 s - 3 delta = 0, i.e. s/delta = 3/2. Ladder from
p=(1,1) with delta=0.3 (so s=0.45) toward a gate theta=2 on coordinate 1: the
ladder identity p+(0,m*delta) ~ p+(m*s,0) marches the right endpoint across the
gate while the left endpoint stays outside -> the sufficiency premise fails.
"""
from __future__ import annotations

# ---- book/IM seed constants (= engine defaults) ----
PHI_A1, PHI_A2 = 2.0, 3.0     # linear scalar phi = 2 k1 + 3 k2
P0 = (1.0, 1.0)
DELTA = 0.3
THETA = 2.0                   # gate on coordinate 1: dom(S) = {k1 < theta} outside


def phi_linear(k1: float, k2: float, a1=PHI_A1, a2=PHI_A2) -> float:
    return a1 * k1 + a2 * k2


def tie_ratio(a1=PHI_A1, a2=PHI_A2) -> float:
    """
    For phi = a1 k1 + a2 k2, a tie along (s,-delta) needs a1 s = a2 delta,
    so s/delta = a2/a1.  Book: 3/2.
    """
    return a2 / a1


def tie_step(delta=DELTA, a1=PHI_A1, a2=PHI_A2) -> tuple[float, float]:
    """Return the seed tie displacement (s, delta) with s = (a2/a1)*delta."""
    return tie_ratio(a1, a2) * delta, delta


def ladder(p0=P0, delta=DELTA, theta=THETA, a1=PHI_A1, a2=PHI_A2,
           m_max=12) -> dict:
    """
    Tabulate the ladder identity p+(0,m*delta) ~ p+(m*s,0), marking the row where
    the right endpoint's k1 crosses the gate theta while the left stays outside.
    Every row must be a genuine phi-tie (left phi == right phi) — the witness.
    """
    s, d = tie_step(delta, a1, a2)
    rows = []
    crossing = None
    p1, p2 = p0
    for m in range(0, m_max + 1):
        left = (p1, p2 + m * d)          # p + (0, m*delta)
        right = (p1 + m * s, p2)         # p + (m*s, 0)
        phi_l = phi_linear(*left, a1, a2)
        phi_r = phi_linear(*right, a1, a2)
        left_in = left[0] >= theta       # inside the gate on coordinate 1
        right_in = right[0] >= theta
        rows.append({"m": m, "left": left, "right": right,
                     "phi_left": phi_l, "phi_right": phi_r,
                     "tie": abs(phi_l - phi_r) < 1e-12,
                     "left_inside_gate": left_in, "right_inside_gate": right_in})
        if crossing is None and right_in and not left_in:
            crossing = m
    return {"seed": {"s": s, "delta": d, "ratio": tie_ratio(a1, a2)},
            "gate_theta": theta, "crossing_row": crossing, "rows": rows}


def sufficiency_fails(**kw) -> bool:
    """
    The impossibility witness: there exists a ladder row where the two endpoints
    share the scalar (a tie) yet differ in gate membership -> a sufficient scalar
    cannot exist (Theorem 3.18).
    """
    L = ladder(**kw)
    c = L["crossing_row"]
    if c is None:
        return False
    row = L["rows"][c]
    return row["tie"] and row["right_inside_gate"] and not row["left_inside_gate"]


def multiplicative_breaks_tie() -> bool:
    """
    IM Exercise 3.7a: phi = k1^2 k2 does NOT preserve a tie under enrichment.
    Seed a phi-tie, apply a coordinate enrichment (+a on k1), show images diverge.
    """
    # find a tie pair for phi = k1^2 k2: p=(1,4), q=(2,1) -> 1*4=4, 4*1=4 tie
    p, q = (1.0, 4.0), (2.0, 1.0)
    assert abs(p[0] ** 2 * p[1] - q[0] ** 2 * q[1]) < 1e-12
    a = 1.0
    pe = ((p[0] + a) ** 2 * p[1])   # enrich k1 by a
    qe = ((q[0] + a) ** 2 * q[1])
    return abs(pe - qe) > 1e-9      # diverge -> sufficiency (ii) fails


def validation_checks() -> dict:
    L = ladder()
    c = L["crossing_row"]
    checks = {
        "V1_tie_ratio_1p5": abs(tie_ratio() - 1.5) < 1e-9,
        "V2_seed_s_0p45": abs(tie_step()[0] - 0.45) < 1e-9,
        "V3_all_rows_are_ties": all(r["tie"] for r in L["rows"]),
        "V4_crossing_exists": c is not None,
        "V5_crossing_is_witness": sufficiency_fails(),
        "V6_left_stays_outside_at_crossing":
            (c is not None) and (not L["rows"][c]["left_inside_gate"]),
        "V7_multiplicative_breaks_tie": multiplicative_breaks_tie(),
        "V8_phi_seed_value": abs(phi_linear(*P0) - 5.0) < 1e-9,  # 2+3
    }
    checks["ALL_PASS"] = all(checks.values())
    checks["_values"] = {"crossing_row": c, "seed": L["seed"],
                         "crossing": L["rows"][c] if c is not None else None}
    return checks


if __name__ == "__main__":
    import json
    r = validation_checks(); hidden = r.pop("_values")
    print(json.dumps(r, indent=2)); print("_values:", json.dumps(hidden, indent=2, default=str))
