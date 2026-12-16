# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.13", "duckdb>=1.1"]
# ///
# %% [markdown]
# # Lab 1.4 · Power by simulation for the search test
#
# Day 1 · Session 4 (Sizing tests on heavy-tailed metrics) · 25 min.
#
# How many triggered customers does T-101 need to detect a 2% lift in revenue per customer? You start from the
# two-sample formula, write it for a relative lift, where the coefficient of variation decides, and check
# it by simulating the test on the revenue history of the food-delivery marketplace (the case organisation), heavy tail included. Then you measure how far a size
# computed from a small sample can mislead, and turn customers into weeks of traffic for two candidate metrics.
#
# **AI policy: AI-off for the first attempt.** Compute the sample size yourself first; an assistant may review
# your code afterwards.
#
# **Reference state.** The 28 pre-period days of the T-101 stream, for the customers who search (the population
# T-101 triggers). Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Revenue per triggered customer: mean, spread, tail (4')
# - [ ] 2 · The size from the coefficient of variation, for a 2% lift (5')
# - [ ] 3 · Power by simulation at that size (7')
# - [ ] 4 · A power curve, and the size a small sample would give (5')
# - [ ] 5 · Weeks of traffic needed, and the same for orders per customer (4')
# - [ ] ✱ Stretch · Size on all customers instead of the triggered ones, and compare

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-302.git"
    if not Path("/content/online-experiments").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/online-experiments"], check=True)
    os.chdir("/content/online-experiments/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("marketplace.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import numpy as np
import pandas as pd
from scipy import stats
import marketplace as U

plt = U.style()
pc = U.per_customer()
hist = pc.loc[pc.triggered, ["revenue_pre", "orders_pre"]]
print(len(hist), "customers who search; their revenue over the 28 pre-period days is the history")

# %% [markdown]
# ## 1 · The metric's shape (4')

# %%
r = hist.revenue_pre
top = r.sort_values(ascending=False)
print(f"mean {r.mean():.1f} SAR, sd {r.std():.1f}, median {r.median():.1f}, max {r.max():,.0f}")
print(f"share of revenue from the top 1% of customers: {top.head(len(r) // 100).sum() / r.sum():.1%}")

# %% [markdown]
# ## 2 · The size from the coefficient of variation (5')
#
# The two-sample formula for an absolute difference delta is n = 2 (z_{1-alpha/2} + z_{1-beta})^2 sigma^2 / delta^2 per
# arm. A lift is usually relative: delta = lift x mean. Dividing through by the mean leaves
# n = 2 (z_{1-alpha/2} + z_{1-beta})^2 cv^2 / lift^2, where cv = sigma / mean is the coefficient of variation.
# For a relative lift, the metric's cv is all that matters: its units and its level drop out.
#
# ✏️ **Exercise** · Write `n_relative(cv, lift, alpha=0.05, power=0.8)`.

# %%
def n_relative(cv: float, lift: float, alpha: float = 0.05, power: float = 0.8) -> int:
    # BEGIN SOLUTION
    z = stats.norm.ppf(1 - alpha / 2) + stats.norm.ppf(power)
    return int(np.ceil(2 * z ** 2 * cv ** 2 / lift ** 2))
    # END SOLUTION


# %%
LIFT = 0.02
delta = LIFT * r.mean()
cv_rev = r.std() / r.mean()
print(f"coefficient of variation of revenue: {cv_rev:.2f} (cv squared {cv_rev ** 2:.2f})")
try:
    n_star = n_relative(cv_rev, LIFT)
except NotImplementedError:
    n_star = U.reference("d1_4_n_star")
U.keep("d1_4_n_star", n_star)
print(f"formula: {n_star:,} customers per arm to detect +{LIFT:.0%} ({delta:.2f} SAR)")
U.check(50_000 < n_star < 200_000, "tens of thousands per arm, as expected for a 2% lift in revenue")

# %% [markdown]
# ## 3 · Power by simulation (7')
#
# Simulate the test many times: draw two arms of n customers from the history (with replacement), multiply
# the treatment arm by 1.02, run a Welch test, and count how often p < 0.05. This keeps the real tail.
#
# ✏️ **Exercise** · Write `sim_power(values, n, lift, sims, rng)`.

# %%
SIMS = U.pick(400, 150)
rng = np.random.default_rng(14)


def sim_power(values: np.ndarray, n: int, lift: float, sims: int, rng) -> float:
    # BEGIN SOLUTION
    hits = 0
    for _ in range(sims):
        c = rng.choice(values, n)
        t = rng.choice(values, n) * (1 + lift)
        hits += stats.ttest_ind(t, c, equal_var=False).pvalue < 0.05
    return hits / sims
    # END SOLUTION


# %%
values = r.to_numpy()
try:
    p_star = sim_power(values, n_star, LIFT, SIMS, rng)
except NotImplementedError:
    p_star = U.reference("d1_4_p_star")
U.keep("d1_4_p_star", p_star)
print(f"simulated power at n = {n_star:,}: {p_star:.2f} (formula promises 0.80; {SIMS} simulations)")
U.check(0.65 < p_star < 0.92, "simulation and formula agree within simulation error at this size")

# %% [markdown]
# ## 4 · A power curve (5')

# %%
grid = [int(n_star * f) for f in (0.25, 0.5, 0.75, 1.0, 1.25)]
try:
    curve = [sim_power(values, n, LIFT, SIMS // 2, rng) for n in grid]
except NotImplementedError:
    curve = U.reference("d1_4_curve")
U.keep("d1_4_curve", curve)
formula_curve = [stats.norm.cdf(delta / (r.std() * np.sqrt(2 / n)) - 1.96) for n in grid]
print(pd.DataFrame({"n per arm": grid, "simulated": curve, "formula": np.round(formula_curve, 3)}))
fig, ax = plt.subplots()
ax.plot(grid, curve, "o-", label="simulation")
ax.plot(grid, formula_curve, "--", label="formula")
ax.axhline(0.8, color="grey", lw=0.8)
ax.set_xlabel("customers per arm"); ax.set_ylabel("power"); ax.legend()
plt.show()
U.check(curve[-1] > curve[0], "power rises with n")

# %% [markdown]
# At these sizes the mean of 50,000 heavy-tailed values is close to normal, so the formula holds. What it hides is
# that its sigma came from one sample. Teams often size a test from a small extract. Draw 2,000 customers from the
# history many times, size the test from each draw's cv, and look at the spread of the answers.

# %%
DRAWS, SUB = U.pick(200, 100), U.pick(2_000, 500)   # quick mode has a smaller history, so a smaller extract
rng_sub = np.random.default_rng(144)
sub_n = []
for _ in range(DRAWS):
    s_ = rng_sub.choice(values, SUB, replace=False)
    cv_s = s_.std(ddof=1) / s_.mean()
    try:
        sub_n.append(n_relative(cv_s, LIFT))
    except NotImplementedError:
        sub_n = U.reference("d1_4_subsample")
        break
sub_n = [int(x) for x in sub_n]
U.keep("d1_4_subsample", sub_n)
p10, p50, p90 = np.percentile(sub_n, [10, 50, 90])
short = np.mean(np.array(sub_n) < 0.8 * n_star)
print(f"size from {SUB:,} customers: 10th percentile {p10:,.0f}, median {p50:,.0f}, 90th {p90:,.0f} per arm")
print(f"{short:.0%} of the draws give a size below 80% of the full-history {n_star:,}")
U.check(p50 < n_star, "the typical small sample misses the giant orders, so it gives a size that is too small")
U.check(p90 / p10 > 1.3, "one small sample can give a size that is far too small or far too large")

# %% [markdown]
# 🔍 **Look at** the median: below the full-history size, because most small samples miss the few giant group
# orders that carry the variance. Size heavy-tailed metrics on the longest history you have, and check by simulation.
#
# ## 5 · Weeks of traffic (4')
#
# ✏️ **Exercise** · Write `days_needed(n_per_arm, triggered_per_day)` and use it for revenue and for orders
# per customer.

# %%
def days_needed(n_per_arm: int, triggered_per_day: float) -> float:
    # BEGIN SOLUTION
    return 2 * n_per_arm / triggered_per_day
    # END SOLUTION


# %%
per_day = pc.triggered.sum() / U.DAYS          # new triggered customers per day, roughly
o = hist.orders_pre
print(f"coefficient of variation of orders: {o.std() / o.mean():.2f}")
try:
    n_orders = n_relative(o.std() / o.mean(), LIFT)
    d_rev, d_ord = days_needed(n_star, per_day), days_needed(n_orders, per_day)
except NotImplementedError:
    n_orders, d_rev, d_ord = U.reference("d1_4_days")
U.keep("d1_4_days", [n_orders, d_rev, d_ord])
print(f"revenue per customer: {n_star:,} per arm, about {d_rev:.0f} days of triggered traffic")
print(f"orders per customer:  {n_orders:,} per arm, about {d_ord:.0f} days")
U.check(d_ord < d_rev, "orders per customer needs far less traffic than revenue per customer")

# %% [markdown]
# Triggered customers do not arrive at a constant rate: most of the people who will ever search do so in the
# first days, then the rate falls. Use the day count as a lower bound, and plan whole weeks.
#
# ## ✱ Stretch · All customers instead of the triggered ones
#
# Repeat steps 1, 2 and 5 on `pc.revenue_pre` for every customer, searchers or not. Compare the coefficient of
# variation, the size and the days. Which population should the plan be sized on, given that T-101 analyses
# triggered customers only?

# %% [markdown]
# ## Checkpoint
#
# 1. Revenue has a coefficient of variation of 1.46, orders 1.03. For the same relative lift, how many times
#    more customers does revenue need? <details><summary>Answer</summary>(1.46 / 1.03) squared, about 2.0: the
#    size grows with the square of the coefficient of variation.</details>
# 2. Why simulate when the formula exists? <details><summary>Answer</summary>The simulation uses the metric's real
#    distribution and the real analysis (limits on large orders, triggering, daily looks), where the formula's assumptions
#    may not hold.</details>
# 3. You size on all customers but analyse triggered ones. What goes wrong? <details><summary>Answer</summary>The
#    sigma, the mean and the traffic all differ; the test can be badly over- or under-powered.</details>
#
# **Carry forward.** Day 2 narrows the same interval by limiting large orders, with pre-period data and with groups of similar customers.
