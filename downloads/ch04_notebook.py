# %% [markdown]
# # MTC Chapter 4 — Evolution vs Transformation
# Seed 2026-04-01. Same engine as API+webapp. The structural Criterion: an
# operation is structural iff it changes the reachable profile (a witness exists).
# %%
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "engine_lib"))
from engines import mtc_engine_ch04 as e   # noqa: E402
# %%
for op in ("dividend", "mint", "amendment"):
    r = e.is_structural(op)
    print(f"{op:>10}: structural={r['structural']}  witnesses={r['witnesses']}")
# %%
v = e.validation_checks(); v.pop("_values"); print(v); assert v["ALL_PASS"]
print("\nALL_PASS ✓ — matches notebook + workbook + API")
