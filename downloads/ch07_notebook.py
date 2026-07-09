# %% [markdown]
# # MTC Chapter 7 — The Geometry of Transformation
# Seed 2026-07-01. The directed distance quasi-metric (Table 7.2). Priv->List=18
# (frozen gate forces the sponsor detour); Spon->Priv=25 (the ownership ratchet).
# %%
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "engine_lib"))
from engines import mtc_engine_ch07 as e   # noqa: E402
# %%
d = e.distance_matrix()
print("distances from [Private]:")
for c,v in d["Private"].items(): print(f"    -> {c:14} {v}")
print("accessibility spectrum:", e.accessibility_spectrum("Private"))
print("covenant pruning:", e.covenant_prunes_mint())
# %%
v = e.validation_checks(); v.pop("_values"); print(v); assert v["ALL_PASS"]
print("\nALL_PASS ✓ — matches notebook + workbook + API")
