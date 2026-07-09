"""
MTC Laboratory — Chapter 7 engine: The Geometry of Transformation.

Source of truth: MTC §7, Def 7.1 (cost gauge / transformation distance), the
network Hopf-Lax theorem (§7.4), Tables 7.1-7.2 (geodesic ledger), Example 7.5
(covenant pruning), Cor 7.9. Distance is a directed quasi-metric: forward and
backward distances differ (ownership is a ratchet).

Default gauge: money weight 1, time weight 1 (per quarter). The direct listing
gate is frozen shut, so Priv->List routes via the sponsor detour (2 + 16 = 18).
"""
from __future__ import annotations
import heapq

try:
    from app.signature_params import SIGNATURE_NETWORK as SN
except ModuleNotFoundError:
    import os, sys
    _here = os.path.dirname(os.path.abspath(__file__))
    # try engine_lib layout (signature_params one dir up), then app layout
    for _p in (os.path.dirname(_here), os.path.dirname(os.path.dirname(os.path.dirname(_here)))):
        if _p not in sys.path:
            sys.path.insert(0, _p)
    try:
        from signature_params import SIGNATURE_NETWORK as SN
    except ModuleNotFoundError:
        from app.signature_params import SIGNATURE_NETWORK as SN

CLASSES = SN["classes"]

# Geodesic ledger edge set (Table 7.2 / Example 7.6): (src, dst, money, time).
# The direct Priv->List gate is frozen, so it is NOT a usable edge; listing is
# reached via the sponsor IPO leg. Distances below reproduce Table 7.2.
LEDGER_EDGES = [
    ("Private", "Sponsor-owned", 0.0, 2),       # sponsor sale
    ("Private", "Wound-down", 1.0, 4),          # wind-down  -> dT 5
    ("Private", "Securitized", 13.0, 1),        # mint(8)+exercise(5)=13, 1q -> 14
    ("Sponsor-owned", "Listed", 6.0, 10),       # sponsor IPO: 6 fees, 10 quarters -> 16; +sale 2 = 18
    ("Sponsor-owned", "Private", 10.0, 15),     # IPO+take-private -> 25
    ("Securitized", "Private", 2.0, 2),         # unwind -> 4
    ("Listed", "Private", 4.0, 5),              # take-private -> 9
    ("JV", "Private", 1.0, 2),                  # dissolution -> 3
    ("Listed", "Wound-down", 5.0, 3),           # delist & wind
]
# JV forward is unreachable (partner gate) -> no outgoing-to-JV usable edge.


def _edge_cost(money, time, w_money=1.0, w_time=1.0) -> float:
    return w_money * money + w_time * time


def distance_matrix(w_money=1.0, w_time=1.0, extra_edges=None,
                    removed_edges=None, pruned=None) -> dict:
    """
    All-pairs directed shortest 'distance' (Hopf-Lax value) under a gauge.
    pruned: set of (src,dst) edges forbidden (covenant). extra_edges: added
    (e.g. a gate change opening the direct listing road).
    """
    edges = [e for e in LEDGER_EDGES]
    if extra_edges:
        edges += list(extra_edges)
    forbid = set(removed_edges or []) | set(pruned or [])
    adj = {c: [] for c in CLASSES}
    for src, dst, money, time in edges:
        if (src, dst) in forbid:
            continue
        adj[src].append((dst, _edge_cost(money, time, w_money, w_time)))
    dist = {}
    for s in CLASSES:
        d = {c: float("inf") for c in CLASSES}
        d[s] = 0.0
        pq = [(0.0, s)]
        while pq:
            du, u = heapq.heappop(pq)
            if du > d[u]:
                continue
            for v, w in adj[u]:
                if du + w < d[v]:
                    d[v] = du + w
                    heapq.heappush(pq, (d[v], v))
        dist[s] = d
    return dist


def forward_distance(src, dst, **kw) -> float:
    return distance_matrix(**kw)[src][dst]


def accessibility_spectrum(src="Private", **kw) -> list:
    """Sorted finite forward distances from src (the accessibility profile)."""
    d = distance_matrix(**kw)[src]
    return sorted({round(v, 6) for v in d.values() if v != float("inf")})


def covenant_prunes_mint() -> dict:
    """Example 7.5: forbidding the securitization drops [Securitized] from the
    profile; spectrum {0,2,5,14,18} -> {0,2,5,18}."""
    full = accessibility_spectrum("Private")
    pruned = accessibility_spectrum("Private", pruned={("Private", "Securitized")})
    return {"full_spectrum": full, "pruned_spectrum": pruned,
            "dropped": [x for x in full if x not in pruned]}


def validation_checks() -> dict:
    d = distance_matrix()
    spec = accessibility_spectrum("Private")
    cov = covenant_prunes_mint()
    checks = {
        "V1_priv_spon_2": abs(d["Private"]["Sponsor-owned"] - 2) < 1e-9,
        "V2_priv_wd_5": abs(d["Private"]["Wound-down"] - 5) < 1e-9,
        "V3_priv_sec_14": abs(d["Private"]["Securitized"] - 14) < 1e-9,
        "V4_priv_list_18": abs(d["Private"]["Listed"] - 18) < 1e-9,
        "V5_spon_priv_25": abs(d["Sponsor-owned"]["Private"] - 25) < 1e-9,
        "V6_ratchet_asymmetry":
            d["Private"]["Sponsor-owned"] < d["Sponsor-owned"]["Private"],
        "V7_full_spectrum": spec == [0, 2, 5, 14, 18],
        "V8_covenant_drops_securitized": cov["dropped"] == [14],
    }
    checks["ALL_PASS"] = all(checks.values())
    checks["_values"] = {"priv_row": d["Private"], "spectrum": spec, "covenant": cov}
    return checks


if __name__ == "__main__":
    import json
    r = validation_checks(); hidden = r.pop("_values")
    print(json.dumps(r, indent=2))
    print("Private distances:", {k: v for k, v in hidden["priv_row"].items()})
    print("covenant:", hidden["covenant"])
