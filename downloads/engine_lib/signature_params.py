"""
Signature-network primitives — the single source of truth for engine defaults.

Manuscript Appendix B ("The Signature Network: A Worked Data Appendix", V3) is
the authoritative fixed record of the signature-network parameters. This module
transcribes it so every engine's defaults are provably identical across notebook,
workbook, and API. Reconciled against Appendix B (V3): classes, gates, mint cost,
distances, and the Chapter-1 miniature all agree. Appendix B uses the shorthand
[Sponsor] for [Sponsor-owned] and omits the terminal [Wound-down] from its class
summary; the working chapters (Ch 5-7 bodies) use the six-class naming below,
which is what the computations run on.
"""

# --- Chapter 1: the miniature capital system (Example 1.7 / Prop 1.9) ---
CH1 = {
    "p_up": 0.5,
    "op_up": 120.0, "op_dn": 60.0,
    "list_cost": 10.0, "list_up": 150.0, "list_dn": 55.0,
    "sec_kappa": 2.0, "sec_cost": 5.0, "sec_up": 100.0, "sec_dn": 80.0,
    "exp_kappa": 3.0, "exp_cost": 12.0, "exp_up": 160.0, "exp_dn": 40.0,
    # published validation targets:
    "targets": {"state": 90.0, "path": 100.0, "premium": 5.5,
                "V_B": 105.5, "kappa_star": 7.5, "joint": 6.5},
}

# Chapters 5-16 primitives (signature network as founded in Ch5) will be added
# here as each engine is built, keeping one authoritative table.


# --- The signature network (founded in Ch5, Fig 5.1 / Example 5.2) ---
# Six capital-state classes; edges carry (monetary, time-in-quarters) costs and
# gates. Solid edges exist; the securitization edge is mintable at kappa=8.
# Ledger: firm in [Private], liquidity ell=3, pledge fraction lambda=1/2.
SIGNATURE_NETWORK = {
    "classes": ["Private", "Sponsor-owned", "Listed", "Securitized", "JV",
                "Wound-down"],
    "ell": 3.0,            # liquidity
    "lambda": 0.5,         # pledge fraction
    "mint_kappa": 8.0,     # securitization mint cost
    # standalone class values (Ch1-sense state+frozen-path value)
    "v": {"Private": 40.0, "Sponsor-owned": 44.0, "Listed": 52.0,
          "Securitized": 18.0, "Wound-down": 12.0},
    "v_program_securitized": 22.0,   # program-inclusive continuation
    # edges: (src, dst, monetary, time_q, gate). gate=None means ungated.
    "edges": [
        ("Sponsor-owned", "Listed", 12.0, 4, "prep_complete"),   # sponsor IPO
        ("Private", "Listed", 10.0, 2, "k1_ge_thetaL"),          # list
        ("Private", "Sponsor-owned", 6.0, 3, None),              # take-private
        ("Sponsor-owned", "Private", 0.0, 2, None),              # sponsor sale
        ("Private", "JV", 4.0, 1, "secured_partner"),            # form JV
        ("Listed", "Wound-down", 5.0, 3, None),                  # delist & wind
        ("JV", "Private", 2.0, 1, None),                         # unwind
        ("Private", "Wound-down", 3.0, 2, None),                 # wind down
        ("Securitized", "Private", 0.0, 4, None),                # amortize
        ("Private", "Securitized", 5.0, 1, "eligible_assets"),   # securitize (mintable)
    ],
    "mintable_edges": [("Private", "Securitized")],
    # gate satisfiability at the ledger parameters (Table 5.2 basis)
    "gate_satisfiable": {
        "prep_complete": True,      # after one quarter sponsor ownership
        "k1_ge_thetaL": True,       # listing gate currently... (see strata)
        "secured_partner": False,   # JV partner unavailable -> JV unreachable
        "eligible_assets": True,    # receivables satisfy
    },
    # Table 5.2 strata reachability from [Private] (the validation target)
    "strata_table": {
        "R_M":  {"Private": True, "Sponsor-owned": True, "Listed": True,
                 "Securitized": True, "JV": True, "Wound-down": True},
        "R_L":  {"Private": True, "Sponsor-owned": True, "Listed": True,
                 "Securitized": True, "JV": False, "Wound-down": True},
        "R_Vplus": {"Private": True, "Sponsor-owned": True, "Listed": True,
                    "Securitized": True, "JV": False, "Wound-down": True},
        "R_Fminus": {"Private": True, "Sponsor-owned": True, "Listed": True,
                     "Securitized": False, "JV": False, "Wound-down": True},
    },
    # Kleene iteration ledger for the viability fixed point (Table 5.3)
    "pledged_standalone": 18.0,      # securitization collateral, bottom assign
    "pledged_program": 22.0,         # securitization collateral, top assign
    "sec_step_cost": 13.0,           # mint+exercise monetary total
}


# --- Appendix B forward data (fixed once; consumed by Part IV-V engines) ---
APPENDIX_B = {
    # B.2 founding ledger (Ch 11)
    "founding": {
        "jurisdiction_A": {"formation_depth": 30, "queue_time": "short",
                           "discretionary_approvals": 0},
        "jurisdiction_B": {"formation_depth": 90, "queue_time": 34,
                           "discretionary_approvals": 2},
        "gauged_founding_value": 45,
    },
    # B.4 degeneration script (Ch 12): coverage stays ~2.1 then cliffs to 0.8
    "degeneration": [
        {"qtr": 1, "channel": "M", "event": "structuring lead departs", "coverage": 2.2},
        {"qtr": 2, "channel": "A", "event": "sponsor exits; prep gate unreachable", "coverage": 2.2},
        {"qtr": 3, "channel": "I", "event": "documentation ages off template", "coverage": 2.1},
        {"qtr": 4, "channel": "I", "event": "ratings lapse; diligence stale", "coverage": 2.1},
        {"qtr": 5, "channel": "-", "event": "reachable set collapses to continuation", "coverage": 2.1},
        {"qtr": "shock", "channel": "-", "event": "refi needs route outside continuation", "coverage": 0.8},
    ],
    # B.5 crisis route book (Ch 13): shortfall 7, tolerated-failure count 1
    "crisis": {
        "shortfall": 7,
        "routes": [
            {"route": "securitization program", "proceeds": 9, "affordable": True, "counterparty": "arranger X"},
            {"route": "sponsor sale", "proceeds": 8, "affordable": True, "counterparty": "sponsor Y"},
            {"route": "open-market sale", "proceeds": 5, "affordable": False, "counterparty": "venue Z / crowd"},
        ],
        "tolerated_failure_count": 1,   # not 2: route (2)'s sponsor is inside the forced set
    },
    # B.6 keepers (Ch 15): each fee bounded by a named second-best
    "keepers": {
        "law_firm": {"product": "menu (SPV suite)", "house": "fee <= 4", "bound": "laminarized menu -> 0"},
        "arranger": {"product": "route (program)", "house": "moat 0.4-0.6", "bound": "sponsor-sale distance"},
        "dealer_amm": {"product": "standing", "house": "0.15 / 0.30", "bound": "each other, state by state"},
        "advisor": {"product": "awareness", "house": "fee <= 3.40", "bound": "seller's next-best process"},
        "n_star": 4,          # interior optimal field
        "converted_rent": 3.40,  # of the champion buyer's 5.5 awareness rent
    },
    # B.3 gauges: ordinary (peacetime Ch7-9), crisis (deadline-weighted Ch13-14), unit (Ch5)
    "gauges": ["ordinary", "crisis", "unit"],
}
