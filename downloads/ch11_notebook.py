# %% [markdown]
# # MTC Chapter 11 — Capital Formation
# Seed 2026-11-01. Same engine as API + webapp; every number reproduces the book.
# Founding ledger (Appendix B.2): jurisdiction A depth 30, B depth 90; founding value 45.
# %%
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "engine_lib"))
from engines import mtc_engine_ch11 as e   # noqa: E402
# %%
print("A:", e.formation_profile("A"))
print("B:", e.formation_profile("B"))
print("founding value:", e.founding_value(), " greedy gap:", e.greedy_gap())
# %%
v = e.validation_checks(); v.pop("_values"); print(v); assert v["ALL_PASS"]
print("\nALL_PASS ✓ — matches notebook + workbook + API")
