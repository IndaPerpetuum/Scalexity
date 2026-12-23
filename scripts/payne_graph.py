"""Plot the Dryad observations in their own units. No curve is fitted."""
import csv
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, LogFormatterMathtext

root = Path(__file__).resolve().parents[1]
out = root / "build"
out.mkdir(exist_ok=True)
with (root / "data/payne-2009.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 93
ages = [float(r["midpoint_Ma"]) for r in rows]
volumes = [float(r["volume_mm3"]) for r in rows]
flagged = [r["source_row"] for r, v in zip(rows, volumes)
           if round(math.log10(v), 2) != round(float(r["reported_log10_mm3"]), 2)]
print("Source rows with differing logs at 2 decimals:", ", ".join(flagged))
assert len(flagged) == 7
peak = {}
for t, v in zip(ages, volumes):
    peak[t] = max(v, peak.get(t, 0))
assert len(peak) == 23

plt.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans",
                     "text.color": "#122f4a", "axes.labelcolor": "#244256",
                     "xtick.color": "#375466", "ytick.color": "#375466"})
fig, ax = plt.subplots(figsize=(11.2, 5.8))
fig.subplots_adjust(left=.097, right=.97, top=.79, bottom=.22)
fig.text(.032,.93,"How large were the largest organisms in each period?",weight="bold",size=17)
fig.text(.032,.869,"Payne et al. (2009)     93 observations across 23 period midpoints     No fitted curve",size=11)
ax.set_yscale("log")
ax.set_xlim(3500, -85)
ax.set_ylim(1e-7, 2e14)
ax.set_xticks([3400,3000,2500,2000,1500,1000,500,0])
ax.yaxis.set_major_locator(FixedLocator([10.0**i for i in range(-6,13,3)]))
ax.yaxis.set_major_formatter(LogFormatterMathtext())
ax.set_axisbelow(True)
ax.grid(which="major",color="#dce6e9",linewidth=.75)
ax.spines[:].set_visible(False)
ax.tick_params(length=0,pad=7,labelsize=10)
ax.set_xlabel("Period midpoint (million years ago, linear scale)     Older to younger →",labelpad=10,fontsize=11)
ax.set_ylabel("Biovolume (mm³, log₁₀ scale)",labelpad=8,fontsize=11)
other = [(t,v) for t,v in zip(ages,volumes) if v != peak[t]]
ax.scatter(*zip(*other),s=29,c="#8095a7",edgecolors="white",linewidths=.55,label="Other observations")
ax.scatter(list(peak),list(peak.values()),s=48,marker="D",c="#007a78",edgecolors="white",
           linewidths=.7,label="Largest reported volume at each midpoint")
for row, label, offset in [(40,"Primaevifilum",(12,9)),(93,"Grypania",(12,-25)),
                           (94,"Dickinsonia",( -108,7)),(41,"Giant sequoia",(-123,4))]:
    i = row - 2
    ax.annotate(label,(ages[i],volumes[i]),xytext=offset,textcoords="offset points",
                fontsize=10,weight="bold",bbox=dict(facecolor="white",edgecolor="none",alpha=.92,pad=1.5),
                arrowprops=dict(arrowstyle="-",color="#829eac",lw=.8))
ax.legend(loc="lower center",bbox_to_anchor=(.5,-.4),ncol=2,frameon=False,fontsize=10)
for suffix in ("png","svg"):
    fig.savefig(out / ("payne-2009."+suffix),dpi=185,facecolor="white")
plt.close(fig)
