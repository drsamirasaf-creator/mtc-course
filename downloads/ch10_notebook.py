# %% [markdown]
# # MTC Chapter 10 — Information, Discovery, and the Value of Awareness
# Seed 2026-10-01. Same engine as API + webapp; every number reproduces the book.
# The Actuary's Theorem: portfolio premium converges to pi* (batched Monte-Carlo).
# %%
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "engine_lib"))
from engines import mtc_engine_ch10 as e   # noqa: E402
# %%
print("pi* =", e.pi_star())
port = e.portfolio_premium(n=4000, seed=20261001)
print(f"MC estimate = {port['estimate']:.4f}  SE = {port['std_error']:.4f}  (SE < pi*/10: {port['se_below_tenth']})")
# %%
v = e.validation_checks(); v.pop("_values"); print(v); assert v["ALL_PASS"]
print("\nALL_PASS ✓ — matches notebook + workbook + API")
