# %% [markdown]
# # MTC Chapter 14 — Institutions and the Design of Gates
# Seed 2026-14-01. Same engine as API + webapp; every number reproduces the book.
# The optimal gate theta*, the neutrality theorem, and the Bagehot band.
# %%
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "engine_lib"))
from engines import mtc_engine_ch14 as e   # noqa: E402
# %%
print("theta* (default) =", round(e.optimal_gate(),2))
print("theta* (fat-tailed) =", round(e.optimal_gate(sd=40),2))
print("Bagehot band at 0.12:", e.bagehot_band(0.12))
# %%
v = e.validation_checks(); v.pop("_values"); print(v); assert v["ALL_PASS"]
print("\nALL_PASS ✓ — matches notebook + workbook + API")
