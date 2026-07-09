"""
MTC Laboratory — Chapter 12 engine: Measurement and Degeneration.

Source of truth: MTC §12, Appendix B.4 (degeneration script). Six quarters of
structural decay under a coverage ratio that holds ~2.1 and cliffs to 0.8 only at
the shock -- the clinical demonstration that the map dies before the money.
Channels: M = meta, A = architectural, I = informational.
"""
from __future__ import annotations
try:
    from app.signature_params import APPENDIX_B
except ModuleNotFoundError:
    import os, sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from signature_params import APPENDIX_B

SCRIPT = APPENDIX_B["degeneration"]


def degeneration_script() -> list:
    return [dict(r) for r in SCRIPT]


def coverage_trajectory() -> list:
    return [r["coverage"] for r in SCRIPT]


def map_dies_before_money() -> dict:
    """Coverage stays green (~2.1) through structural collapse, then cliffs."""
    cov = coverage_trajectory()
    pre_shock = cov[:-1]
    shock = cov[-1]
    return {"pre_shock_min": min(pre_shock), "shock": shock,
            "green_until_shock": min(pre_shock) >= 2.0 and shock < 1.0,
            "detection_lead_quarters": len(pre_shock)}


def bias_from_misclassification(eta: float, pi_star=10.0) -> float:
    """Discovery misclassification at rate eta biases the estimated premium down."""
    return pi_star * (1.0 - eta)


def validation_checks() -> dict:
    sc = degeneration_script()
    md = map_dies_before_money()
    checks = {
        "V1_six_rows": len(sc) == 6,
        "V2_starts_2p2": sc[0]["coverage"] == 2.2,
        "V3_holds_2p1": sc[4]["coverage"] == 2.1,
        "V4_cliffs_to_0p8": sc[5]["coverage"] == 0.8,
        "V5_green_until_shock": md["green_until_shock"],
        "V6_five_quarter_lead": md["detection_lead_quarters"] == 5,
        "V7_channels_MAI": {r["channel"] for r in sc[:4]} == {"M", "A", "I"},
        "V8_bias_tracks_eta":
            abs(bias_from_misclassification(0.3) - 7.0) < 1e-9,
    }
    checks["ALL_PASS"] = all(checks.values())
    checks["_values"] = {"script": sc, "map_dies": md}
    return checks


if __name__ == "__main__":
    import json
    r = validation_checks(); r.pop("_values"); print(json.dumps(r, indent=2))
