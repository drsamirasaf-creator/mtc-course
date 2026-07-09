# %% [markdown]
# # MTC Chapter 15 — Markets and Intermediaries
# Seed 2026-15-01. Same engine as API + webapp; every number reproduces the book.
# The four keepers (Appendix B.6); the advisor converts 3.40 of the 5.5 rent at n* = 4.
# %%
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "engine_lib"))
from engines import mtc_engine_ch15 as e   # noqa: E402
# %%
print("advisor conversion:", e.advisor_conversion())
for k,v in e.keepers().items(): print(f"  {k}: {v['house']}")
# %%
v = e.validation_checks(); v.pop("_values"); print(v); assert v["ALL_PASS"]
print("\nALL_PASS ✓ — matches notebook + workbook + API")
