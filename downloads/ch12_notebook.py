# %% [markdown]
# # MTC Chapter 12 — Measurement and Degeneration
# Seed 2026-12-01. Same engine as API + webapp; every number reproduces the book.
# The degeneration script (Appendix B.4): coverage holds ~2.1, cliffs to 0.8. Map dies before money.
# %%
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "engine_lib"))
from engines import mtc_engine_ch12 as e   # noqa: E402
# %%
for row in e.degeneration_script(): print(f"  Q{row['qtr']}: {row['channel']} coverage={row['coverage']}")
print("map dies before money:", e.map_dies_before_money())
# %%
v = e.validation_checks(); v.pop("_values"); print(v); assert v["ALL_PASS"]
print("\nALL_PASS ✓ — matches notebook + workbook + API")
