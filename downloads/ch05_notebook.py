# %% [markdown]
# # MTC Chapter 5 — The Transformation Network & Reachability
# Seed 2026-05-01. The signature network, founded here. Four strata (Table 5.2);
# the viability gap = {Securitized}; Kleene capacities 12 (bottom) / 14 (top).
# %%
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "engine_lib"))
from engines import mtc_engine_ch05 as e   # noqa: E402
# %%
st = e.strata_table()
for s in ("R_M","R_L","R_Vplus","R_Fminus"):
    print(f"{s:>9}:", {k:('✓' if v else '—') for k,v in st[s].items()})
print("viability gap:", e.viability_gap())
kt = e.kleene_transcript()
print(f"bottom: cost {kt['bottom']['cost']} vs cap {kt['bottom']['capacity']} -> {kt['bottom']['affordable']}")
print(f"top:    cost {kt['top']['cost']} vs cap {kt['top']['capacity']} -> {kt['top']['affordable']}")
# %%
v = e.validation_checks(); v.pop("_values"); print(v); assert v["ALL_PASS"]
print("\nALL_PASS ✓ — matches notebook + workbook + API")
