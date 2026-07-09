# %% [markdown]
# # MTC Chapter 16 — Equilibrium and the Frontier Registry
# Seed 2026-16-01. Same engine as API + webapp; every number reproduces the book.
# The dynamic frontier: fractal d_f = log 3/log 2 ~= 1.585, chaos, coordination gap.
# %%
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "engine_lib"))
from engines import mtc_engine_ch16 as e   # noqa: E402
# %%
print("fractal dimension d_f =", round(e.fractal_dimension(),4), " (pruned:", e.fractal_after_pruning(), ")")
print("coordination gap ratio (n=4):", e.smallest_gap_ratio(4))
print("Lyapunov r=3.9 (chaos):", round(e.logistic_lyapunov(3.9),3), " r=2.8 (stable):", round(e.logistic_lyapunov(2.8),3))
# %%
v = e.validation_checks(); v.pop("_values"); print(v); assert v["ALL_PASS"]
print("\nALL_PASS ✓ — matches notebook + workbook + API")
