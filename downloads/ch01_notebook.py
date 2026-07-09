# %% [markdown]
# # MTC Chapter 1 — The Miniature Capital System (Notebook)
# Seed: 2026-01-01.  This notebook imports the *same* engine the API and
# webapp use, so every number agrees by construction with the book:
# state 90, path 100, premium 5.5, V_B 105.5, kappa* 7.5, joint 6.5.

# %%
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "engine_lib"))
from engines import mtc_engine_ch01 as e   # noqa: E402

# %% [markdown]
# ## Experiment (i) — the decomposition waterfall
# %%
w = e.waterfall()
print(f"V_state             = {w['state_value']}")
print(f"path increment      = {w['path_increment']}")
print(f"architecture premium= {w['architecture_premium']}")
print(f"V_B                 = {w['V_B']}   (System A = {w['V_A']})")

# %% [markdown]
# ## Experiment (ii) — raise kappa until the premium dies
# The premium is (7.5 - kappa)+, so kappa* = 7.5.
# %%
for k in [2, 6, 7.5, 8]:
    print(f"kappa={k:>4}  premium={e.architecture_premium(kappa=k):>5}")
print("kappa* =", e.kappa_star())

# %% [markdown]
# ## Experiment (v) — two-pathway additivity: 6.5 = 5.5 + 1
# %%
jp = e.joint_premium()
print(jp)
assert jp["additive"]

# %% [markdown]
# ## Validation — must be ALL_PASS
# %%
v = e.validation_checks(); v.pop("_values")
print(v)
assert v["ALL_PASS"], "validation failed"
print("\nALL_PASS ✓  — matches notebook + workbook + API")
