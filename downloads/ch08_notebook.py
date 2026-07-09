# %% [markdown]
# # MTC Chapter 8 — Valuation on a Fixed Architecture
# Seed 2026-08-01. Same engine as API + webapp; every number reproduces the book.
# The gated listing free-boundary problem. beta = sqrt(3); free boundary k* ~= 94.6.
# %%
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "engine_lib"))
from engines import mtc_engine_ch08 as e   # noqa: E402
# %%
w = e.value_curve()
print(f"beta = {w['beta']:.6f}   k* = {w['k_star']:.4f}")
print("gate pressure (slack theta=50):", e.gate_pressure(50))
print("gate pressure (binding theta=120):", e.gate_pressure(120))
# %%
v = e.validation_checks(); v.pop("_values"); print(v); assert v["ALL_PASS"]
print("\nALL_PASS ✓ — matches notebook + workbook + API")
