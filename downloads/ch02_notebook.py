# %% [markdown]
# # MTC Chapter 2 — The Aggregation Problem (Reswitching)
# Seed 2026-02-01. Same engine as API + webapp. Book: switch points at
# r = 50% and r = 100%; A/B/A ordering at r = 20/75/150%.
# %%
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "engine_lib"))
from engines import mtc_engine_ch02 as e   # noqa: E402
# %%
print("switch points:", e.switch_points())          # [0.5, 1.0]
for r in (0.20, 0.75, 1.50):
    print(f"  r={r:>4.0%}  cheaper = {e.cheaper_technique(r)}  "
          f"(c_A={e.cost_A(r):.4f}, c_B={e.cost_B(r):.4f})")
# %%
v = e.validation_checks(); v.pop("_values")
print(v); assert v["ALL_PASS"]
print("\nALL_PASS ✓ — matches notebook + workbook + API")
