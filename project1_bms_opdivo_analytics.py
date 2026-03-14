"""
BMS Canada – Project 1: Opdivo New Starts and 90-Day Persistence SPC Analytics
XmR: nivolumab new starts/month  |  p-chart: 90-day treatment persistence
seed=120
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os

BLUE   = "#1F4E79"
ORANGE = "#E36C09"
TEAL   = "#00B0A8"
RED    = "#C00000"
LGREY  = "#F2F2F2"

OUT = os.path.join(os.path.dirname(__file__), "chart_p1.png")
np.random.seed(120)
n_pts = 24
months = np.arange(1, n_pts + 1)

# ── XmR: Opdivo new starts/month ──────────────────────────────────────────────
x_bar = 184.2
x_data = x_bar + np.random.normal(0, 28, n_pts)
x_data[4]  = 314.2   # CheckMate-9ER+pCPA ODB listing — above UCL
x_data[13] = 84.2    # COVID oncology clinic suspension — below LCL
x_data[21] = 304.2   # Adjuvant HCC/esophageal/gastric/bladder expansions — above UCL

MR = np.abs(np.diff(x_data))
mr_bar = MR.mean()
sigma_x = mr_bar / 1.128
UCL_x = x_bar + 3 * sigma_x
LCL_x = x_bar - 3 * sigma_x

# ── p-chart: 90-day treatment persistence ─────────────────────────────────────
p_bar = 0.744
n_p   = 500
p_data = p_bar + np.random.normal(0, 0.012, n_pts)
p_data = np.clip(p_data, 0.01, 0.99)
p_data[5]  = 0.614   # COVID infusion centre closure — below LCL
p_data[14] = 0.864   # BMS Patient Connect+nurse navigator — above UCL
p_data[22] = 0.624   # Nivolumab biosimilar uncertainty — below LCL

sigma_p = np.sqrt(p_bar * (1 - p_bar) / n_p)
UCL_p = p_bar + 3 * sigma_p
LCL_p = p_bar - 3 * sigma_p

# ── Plot ──────────────────────────────────────────────────────────────────────
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4), facecolor="white")
fig.suptitle("Bristol Myers Squibb Canada – Opdivo (Nivolumab) Medical Affairs Analytics",
             fontsize=11, fontweight="bold", color=BLUE, y=1.01)

for ax in (ax1, ax2):
    ax.set_facecolor(LGREY)
    ax.grid(True, color="white", linewidth=0.8)
    for spine in ax.spines.values():
        spine.set_edgecolor("#CCCCCC")

# XmR
ooc_x = [i for i in range(n_pts) if x_data[i] > UCL_x or x_data[i] < LCL_x]
ax1.plot(months, x_data, color=BLUE, linewidth=1.5, marker="o", markersize=4, zorder=3)
for i in ooc_x:
    ax1.plot(months[i], x_data[i], "o", color=RED, markersize=8, zorder=4)
ax1.axhline(x_bar, color=TEAL,   linewidth=1.8, linestyle="-",  label=f"Mean={x_bar:.1f}")
ax1.axhline(UCL_x, color=ORANGE, linewidth=1.5, linestyle="--", label=f"UCL={UCL_x:.1f}")
ax1.axhline(LCL_x, color=ORANGE, linewidth=1.5, linestyle="--", label=f"LCL={LCL_x:.1f}")
ax1.set_title("Opdivo New Starts per Month - XmR Chart", fontsize=9.5, fontweight="bold", color=BLUE)
ax1.set_xlabel("Month", fontsize=8.5)
ax1.set_ylabel("New Starts per Month", fontsize=8.5)
ax1.legend(fontsize=7.5, loc="upper right")

# p-chart
ooc_p = [i for i in range(n_pts) if p_data[i] > UCL_p or p_data[i] < LCL_p]
ax2.plot(months, p_data * 100, color=BLUE, linewidth=1.5, marker="s", markersize=4, zorder=3)
for i in ooc_p:
    ax2.plot(months[i], p_data[i] * 100, "s", color=RED, markersize=8, zorder=4)
ax2.axhline(p_bar  * 100, color=TEAL,   linewidth=1.8, linestyle="-",  label=f"p-bar={p_bar*100:.1f}%")
ax2.axhline(UCL_p  * 100, color=ORANGE, linewidth=1.5, linestyle="--", label=f"UCL={UCL_p*100:.1f}%")
ax2.axhline(LCL_p  * 100, color=ORANGE, linewidth=1.5, linestyle="--", label=f"LCL={LCL_p*100:.1f}%")
ax2.set_title("90-Day Treatment Persistence - p-Chart", fontsize=9.5, fontweight="bold", color=BLUE)
ax2.set_xlabel("Month", fontsize=8.5)
ax2.set_ylabel("Persistence Rate (%)", fontsize=8.5)
ax2.legend(fontsize=7.5, loc="upper right")

plt.tight_layout()
plt.savefig(OUT, dpi=150, bbox_inches="tight")
plt.close()
print(f"Saved: {OUT}")
