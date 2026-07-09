# %% [markdown]
# # MTC Chapter 13 — Crisis: Coupled Exposure and Transformation Networks
# Seed 2026-13-01. Same engine as API + webapp; every number reproduces the book.
# Example 13.7: three firms, two fates. S- = {A}, S+ = {A,B,C}, gap = {B,C}.
# %%
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "engine_lib"))
from engines import mtc_engine_ch13 as e   # noqa: E402
# %%
print("P(1) =", e.loaded_price(1), " P(3) =", e.loaded_price(3))
print("S- =", sorted(e.least_fixed_point()), " S+ =", sorted(e.greatest_fixed_point()))
print("crisis gap =", e.crisis_gap(), " tolerated-failure count =", e.route_book()['tolerated_failure_count'])
# %%
v = e.validation_checks(); v.pop("_values"); print(v); assert v["ALL_PASS"]
print("\nALL_PASS ✓ — matches notebook + workbook + API")
