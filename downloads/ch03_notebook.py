# %% [markdown]
# # MTC Chapter 3 — The Impossibility of a Scalar
# Seed 2026-03-01. The tie-chain / gate-crossing witness. Book/IM seed:
# phi = 2 k1 + 3 k2, tie ratio 3/2, p=(1,1), delta=0.3 (s=0.45), gate theta=2.
# %%
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "engine_lib"))
from engines import mtc_engine_ch03 as e   # noqa: E402
# %%
L = e.ladder()
print("tie ratio s/delta =", L["seed"]["ratio"], " s =", round(L["seed"]["s"],3))
print("gate theta =", L["gate_theta"], " crossing row m =", L["crossing_row"])
row = L["rows"][L["crossing_row"]]
print(f"  at crossing: left k1={row['left'][0]} (outside), "
      f"right k1={row['right'][0]:.3f} (inside), phi both = {row['phi_left']:.2f}")
print("sufficiency fails (impossibility witness):", e.sufficiency_fails())
# %%
v = e.validation_checks(); v.pop("_values")
print(v); assert v["ALL_PASS"]
print("\nALL_PASS ✓ — matches notebook + workbook + API")
