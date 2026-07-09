# %% [markdown]
# # MTC Chapter 6 — The Algebra of Transformations
# Seed 2026-06-01. Example 6.4: list & securitize, both commutation failures.
# Value asymmetry at (7,8): endpoints (8,3) vs (6,3). Domain asymmetry at (5,8).
# %%
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "engine_lib"))
from engines import mtc_engine_ch06 as e   # noqa: E402
# %%
print("at (7,8):", e.commute_at(7, 8))
print("at (5,8):", e.commute_at(5, 8))
# %%
v = e.validation_checks(); v.pop("_values"); print(v); assert v["ALL_PASS"]
print("\nALL_PASS ✓ — matches notebook + workbook + API")
