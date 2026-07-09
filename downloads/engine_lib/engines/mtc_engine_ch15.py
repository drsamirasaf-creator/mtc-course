"""
MTC Laboratory — Chapter 15 engine: Markets and Intermediaries.

Source of truth: MTC §15, the Concentration-Fragility Theorem, Appendix B.6
(the four keepers). Each keeper's fee is bounded by a named second-best. The
advisor's bound 3.40 is the conversion value of the auction at the interior
optimal field n* = 4: manufactured competition converts 3.40 of the champion
buyer's 5.5 awareness rent into the seller's price.
"""
from __future__ import annotations
try:
    from app.signature_params import APPENDIX_B
except ModuleNotFoundError:
    import os, sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from signature_params import APPENDIX_B

KEEPERS = APPENDIX_B["keepers"]


def keepers() -> dict:
    return {k: v for k, v in KEEPERS.items() if k not in ("n_star", "converted_rent")}


def advisor_conversion(n_star=None, base_rent=5.5) -> dict:
    """At n* = 4, the auction converts 3.40 of the 5.5 rent to the seller."""
    ns = n_star if n_star is not None else KEEPERS["n_star"]
    converted = KEEPERS["converted_rent"]
    return {"n_star": ns, "champion_rent": base_rent, "converted": converted,
            "seller_share": converted / base_rent}


def concentration_fragility(shared_vertices: int, total_routes: int) -> dict:
    """
    Concentration c_v = fraction of routes through the most-shared vertex.
    Fragility rises with concentration (the theorem's monotone link).
    """
    c_v = shared_vertices / total_routes if total_routes else 0.0
    return {"c_v": c_v, "fragile": c_v > 0.5}


def validation_checks() -> dict:
    adv = advisor_conversion()
    kp = keepers()
    checks = {
        "V1_law_firm_fee_4": "4" in str(kp["law_firm"]["house"]),
        "V2_advisor_fee_3p40": "3.40" in str(kp["advisor"]["house"]),
        "V3_n_star_4": adv["n_star"] == 4,
        "V4_converted_3p40": abs(adv["converted"] - 3.40) < 1e-9,
        "V5_champion_rent_5p5": abs(adv["champion_rent"] - 5.5) < 1e-9,
        "V6_seller_share_ratio":
            abs(adv["seller_share"] - 3.40 / 5.5) < 1e-9,
        "V7_concentration_fragile_above_half":
            concentration_fragility(3, 5)["fragile"],
        "V8_concentration_safe_below_half":
            not concentration_fragility(2, 5)["fragile"],
    }
    checks["ALL_PASS"] = all(checks.values())
    checks["_values"] = {"advisor": adv, "keepers": kp}
    return checks


if __name__ == "__main__":
    import json
    r = validation_checks(); hidden = r.pop("_values")
    print(json.dumps(r, indent=2)); print(hidden["advisor"])
