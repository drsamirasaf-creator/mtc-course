# %% [markdown]
# # MTC Chapter 9 — Architecture Value and Separation
# Seed 2026-09-01. Same engine as API + webapp; every number reproduces the book.
# Premium 5.5 on the unrolled architecture; 2^n meta-states (Lemma 9.3).
# %%
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "engine_lib"))
from engines import mtc_engine_ch09 as e   # noqa: E402
# %%
print("premium:", e.premium_unrolled(), " kappa*:", e.kappa_star())
for n in (1,2,3,4): print(f"  {n} pathways -> {e.meta_states(n)} meta-states")
# %%
v = e.validation_checks(); v.pop("_values"); print(v); assert v["ALL_PASS"]
print("\nALL_PASS ✓ — matches notebook + workbook + API")
