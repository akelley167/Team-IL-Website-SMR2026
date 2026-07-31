import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch

# ── Device data ────────────────────────────────────────────────────────────────
DEVICE = "BATDOK"
ATTACKS = [
    {"name": "GPS disruption",                   "L": 5, "I": 3},
    {"name": "Jamming / DoS",                    "L": 5, "I": 4},
    {"name": "Captured device\nexploitation",    "L": 3, "I": 5},
    {"name": "Falsified records",                "L": 3, "I": 4},
    {"name": "Malicious ATAK\nplugin (fleet)",   "L": 3, "I": 4},
    {"name": "Spoofed\ncommunications",          "L": 3, "I": 3},
    {"name": "Compromised device",               "L": 3, "I": 3},
    {"name": "JOMIS sync\ninterception (PHI)",   "L": 3, "I": 2},
    {"name": "Casualty-position\ndisclosure",    "L": 3, "I": 3},
    {"name": "Sensor spoofing",                  "L": 4, "I": 3},
    {"name": "Compromised software\nupdate",     "L": 2, "I": 4},
    {"name": "Android / Knox\nexploit",          "L": 2, "I": 3},
    {"name": "Compromised\ncharging station",    "L": 2, "I": 3},
]

# ── Risk matrix logic ──────────────────────────────────────────────────────────
RISK_MAP = {
    (5,5):"High",    (5,4):"High",    (5,3):"Serious", (5,2):"Medium", (5,1):"Low",
    (4,5):"High",    (4,4):"High",    (4,3):"Serious", (4,2):"Medium", (4,1):"Low",
    (3,5):"High",    (3,4):"Serious", (3,3):"Medium",  (3,2):"Low",    (3,1):"Low",
    (2,5):"Serious", (2,4):"Medium",  (2,3):"Medium",  (2,2):"Low",    (2,1):"Low",
    (1,5):"Medium",  (1,4):"Medium",  (1,3):"Low",     (1,2):"Low",    (1,1):"Low",
}
COLORS = {
    "High":    "#8B0000",
    "Serious": "#B85C00",
    "Medium":  "#C9A800",
    "Low":     "#276221",
}
TEXT_COLORS = {
    "High":    "white",
    "Serious": "white",
    "Medium":  "#1a1200",
    "Low":     "white",
}

PROB_LABELS = ["Improbable\n(E)", "Remote\n(D)", "Occasional\n(C)", "Probable\n(B)", "Frequent\n(A)"]
SEV_LABELS  = ["Catastrophic\n(5)", "Critical\n(4)", "Marginal\n(3)", "Negligible\n(2)", "No Effect\n(1)"]

# ── Build cell → attack list mapping ──────────────────────────────────────────
cell_attacks = {}
for a in ATTACKS:
    key = (a["L"], a["I"])
    cell_attacks.setdefault(key, []).append(a["name"])

# ── Plot ───────────────────────────────────────────────────────────────────────
N = 5
fig, ax = plt.subplots(figsize=(14, 9))
ax.set_xlim(0, N)
ax.set_ylim(0, N)
ax.set_aspect("equal")
ax.axis("off")

fig.patch.set_facecolor("#f2f0eb")
ax.set_facecolor("#f2f0eb")

for row in range(N):
    for col in range(N):
        l = row + 1
        i = N - col
        level = RISK_MAP[(l, i)]
        fc = COLORS[level]
        tc = TEXT_COLORS[level]

        rect = plt.Rectangle([col, row], 1, 1, facecolor=fc, edgecolor="#3a3a3a", linewidth=1.4)
        ax.add_patch(rect)

        ax.text(col + 0.05, row + 0.95, level.upper(),
                ha="left", va="top", fontsize=6.5, fontweight="bold",
                color=tc, alpha=0.55, family="sans-serif")

        names = cell_attacks.get((l, i), [])
        if names:
            chip_h = 0.18
            gap    = 0.04
            start_y = row + 0.88 - 0.10
            for k, name in enumerate(names):
                cy = start_y - k * (chip_h + gap)
                if cy < row + 0.04:
                    break
                chip_rect = FancyBboxPatch(
                    (col + 0.06, cy - chip_h),
                    0.88, chip_h,
                    boxstyle="round,pad=0.01",
                    facecolor=(1,1,1,0.20) if level in ("High","Serious","Low") else (0,0,0,0.10),
                    edgecolor=(1,1,1,0.30) if level in ("High","Serious","Low") else (0,0,0,0.15),
                    linewidth=0.6,
                    clip_on=True,
                )
                ax.add_patch(chip_rect)
                ax.text(col + 0.50, cy - chip_h / 2, name,
                        ha="center", va="center",
                        fontsize=6.2, fontweight="600",
                        color=tc, wrap=False,
                        clip_on=True)

# ── Column headers ─────────────────────────────────────────────────────────────
header_bg = "#d9d5cc"
for col, label in enumerate(SEV_LABELS):
    rect = plt.Rectangle([col, N], 1, 0.7, facecolor=header_bg,
                         edgecolor="#3a3a3a", linewidth=1.4, clip_on=False)
    ax.add_patch(rect)
    ax.text(col + 0.5, N + 0.35, label,
            ha="center", va="center", fontsize=8, fontweight="bold",
            color="#1a1a1a", multialignment="center")

# ── Row headers ────────────────────────────────────────────────────────────────
for row, label in enumerate(PROB_LABELS):
    rect = plt.Rectangle([-1, row], 1, 1, facecolor=header_bg,
                         edgecolor="#3a3a3a", linewidth=1.4, clip_on=False)
    ax.add_patch(rect)
    ax.text(-0.5, row + 0.5, label,
            ha="center", va="center", fontsize=8, fontweight="bold",
            color="#1a1a1a", multialignment="center")

# ── Corner ─────────────────────────────────────────────────────────────────────
rect = plt.Rectangle([-1, N], 1, 0.7, facecolor="#c5c1b8",
                     edgecolor="#3a3a3a", linewidth=1.4, clip_on=False)
ax.add_patch(rect)
ax.text(-0.5, N + 0.35, "Probability /\nSeverity",
        ha="center", va="center", fontsize=7, fontweight="bold",
        color="#1a1a1a", multialignment="center")

# ── Axis labels ────────────────────────────────────────────────────────────────
ax.text(2.5, N + 1.15, "← SEVERITY (PATIENT IMPACT) →",
        ha="center", va="bottom", fontsize=9, fontweight="bold",
        color="#444", clip_on=False)
ax.text(-1.75, 2.5, "← PROBABILITY (LIKELIHOOD) →",
        ha="center", va="center", fontsize=9, fontweight="bold",
        color="#444", rotation=90, clip_on=False)

# ── Legend ─────────────────────────────────────────────────────────────────────
legend_patches = [
    mpatches.Patch(facecolor=COLORS[l], edgecolor="#3a3a3a", linewidth=0.8, label=l)
    for l in ["High", "Serious", "Medium", "Low"]
]
ax.legend(handles=legend_patches, loc="lower right",
          bbox_to_anchor=(5.0, -0.18),
          ncol=4, fontsize=9, frameon=True,
          framealpha=0.9, edgecolor="#aaa",
          title="Risk Level", title_fontsize=8)

# ── Title ──────────────────────────────────────────────────────────────────────
fig.suptitle(f"{DEVICE} — Risk Assessment Matrix",
             fontsize=15, fontweight="bold", y=1.01,
             color="#1a1a1a", family="sans-serif")

plt.tight_layout(pad=0.5)
plt.savefig(f"{DEVICE.lower()}_risk_matrix.png", dpi=200,
            bbox_inches="tight", facecolor=fig.get_facecolor())
print(f"Saved: {DEVICE.lower()}_risk_matrix.png")
plt.show()