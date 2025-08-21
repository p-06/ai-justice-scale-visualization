# Symbolic artwork: Scales of justice + circuit board (Ethics + AI)
# Generates high quality PNG and SVG
# Dependencies: matplotlib (no external images, no seaborn)

import math
import random
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, FancyArrow, Arc
from matplotlib.collections import LineCollection

# -----------------------------
# Palette and layout controls
# -----------------------------
BG = (0.98, 0.99, 1.0)            # near white with a cool tint
CIRCUIT_LINE = (0.20, 0.55, 0.55) # teal lines
CIRCUIT_NODE = (0.12, 0.40, 0.40) # darker teal nodes
SCALES_ACCENT = (0.18, 0.22, 0.45) # deep slate blue for metal
GOLD = (0.85, 0.70, 0.20)         # warm accent for pans
TITLE = (0.10, 0.12, 0.18)        # dark neutral

W, H = 10, 6                      # figure size in inches
DPI = 300

random.seed(7)

# -----------------------------
# Helpers
# -----------------------------
def draw_circuit_background(ax, margin=0.05, grid_x=16, grid_y=10, jitter=0.06):
    """
    Draws a layered circuit board pattern with lines and nodes.
    """
    x0, x1 = margin, 1 - margin
    y0, y1 = margin, 1 - margin

    # Grid points with small jitter
    xs = [x0 + i*(x1-x0)/grid_x for i in range(grid_x + 1)]
    ys = [y0 + j*(y1-y0)/grid_y for j in range(grid_y + 1)]

    points = []
    for x in xs:
        for y in ys:
            jx = (random.random() - 0.5) * jitter
            jy = (random.random() - 0.5) * jitter
            points.append((x + jx, y + jy))

    # Connect points in varied motifs
    segs = []
    for (x, y) in points:
        # horizontal and vertical short traces
        if random.random() < 0.6:
            dx = (0.02 + random.random()*0.05) * (1 if random.random() < 0.5 else -1)
            segs.append([(x, y), (x + dx, y)])
        if random.random() < 0.6:
            dy = (0.02 + random.random()*0.05) * (1 if random.random() < 0.5 else -1)
            segs.append([(x, y), (x, y + dy)])
        # diagonal occasional
        if random.random() < 0.25:
            dx = (0.02 + random.random()*0.05) * (1 if random.random() < 0.5 else -1)
            dy = (0.02 + random.random()*0.05) * (1 if random.random() < 0.5 else -1)
            segs.append([(x, y), (x + dx, y + dy)])

    lc = LineCollection(segs, colors=[CIRCUIT_LINE], linewidths=1.2, alpha=0.35, zorder=1)
    ax.add_collection(lc)

    # Nodes
    for (x, y) in points:
        r = 0.004 + random.random()*0.004
        circ = Circle((x, y), r, facecolor=CIRCUIT_NODE, edgecolor="none", alpha=0.55, zorder=2)
        ax.add_patch(circ)

def draw_scales(ax):
    """
    Draws stylized scales of justice centered in the canvas.
    Uses normalized 0..1 coordinates.
    """
    # Base
    ax.add_patch(FancyBboxPatch(
        (0.44, 0.14), 0.12, 0.03,
        boxstyle="round,pad=0.01,rounding_size=0.01",
        facecolor=SCALES_ACCENT, edgecolor=SCALES_ACCENT, lw=2.0, zorder=5))

    # Pedestal
    ax.add_patch(FancyBboxPatch(
        (0.47, 0.17), 0.06, 0.22,
        boxstyle="round,pad=0.02,rounding_size=0.02",
        facecolor="white", edgecolor=SCALES_ACCENT, lw=2.5, zorder=6))

    # Cap
    ax.add_patch(FancyBboxPatch(
        (0.455, 0.39), 0.11, 0.02,
        boxstyle="round,pad=0.01,rounding_size=0.01",
        facecolor=SCALES_ACCENT, edgecolor=SCALES_ACCENT, lw=2.0, zorder=6))

    # Central finial
    ax.add_patch(Circle((0.51, 0.415), 0.012, facecolor=SCALES_ACCENT, edgecolor="none", zorder=7))

    # Crossbeam
    ax.add_patch(Rectangle((0.27, 0.43), 0.48, 0.012, facecolor=SCALES_ACCENT, edgecolor="none", zorder=6))

    # Support arcs under beam for elegance
    ax.add_patch(Arc((0.51, 0.43), 0.50, 0.22, theta1=200, theta2=340,
                     edgecolor=SCALES_ACCENT, lw=1.6, zorder=6, alpha=0.6))

    # Hangers and pans
    def pan(cx, cy, side="left"):
        # Ring point on beam
        ax.add_patch(Circle((cx, 0.436), 0.006, facecolor="white", edgecolor=SCALES_ACCENT, lw=1.5, zorder=7))

        # Chains
        drop = 0.135
        dx = 0.022
        ax.plot([cx, cx - dx], [0.436, 0.436 - drop], color=SCALES_ACCENT, lw=1.6, zorder=7)
        ax.plot([cx, cx + dx], [0.436, 0.436 - drop], color=SCALES_ACCENT, lw=1.6, zorder=7)

        # Pan
        pan_w = 0.12
        pan_h = 0.02
        px = cx - pan_w/2
        py = 0.436 - drop - pan_h
        ax.add_patch(FancyBboxPatch(
            (px, py), pan_w, pan_h,
            boxstyle="round,pad=0.02,rounding_size=0.02",
            facecolor=GOLD, edgecolor=SCALES_ACCENT, lw=2.0, zorder=7))
        # Highlight lip
        ax.add_patch(Rectangle((px, py + pan_h - 0.004), pan_w, 0.004, facecolor="white", alpha=0.35, zorder=8))

    # Left and right pans
    pan(0.34, 0.30, "left")
    pan(0.68, 0.30, "right")

def add_labels(ax):
    # Title and subtitle
    ax.text(0.5, 0.90, "Ethics and AI", ha="center", va="center",
            fontsize=22, color=TITLE, weight="bold", zorder=10)
    ax.text(0.5, 0.855, "Scales of justice meets circuit logic", ha="center", va="center",
            fontsize=11.5, color=TITLE, alpha=0.8, zorder=10)

    # Side captions
    ax.text(0.20, 0.73, "Human values\nfairness\naccountability", ha="center", va="center",
            fontsize=11.5, color=SCALES_ACCENT, zorder=10)
    ax.text(0.82, 0.73, "Algorithms\noptimization\ncontrol", ha="center", va="center",
            fontsize=11.5, color=CIRCUIT_NODE, zorder=10)

# -----------------------------
# Compose the artwork
# -----------------------------
fig, ax = plt.subplots(figsize=(W, H), dpi=DPI)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_aspect("equal")
ax.axis("off")

# Background
ax.add_patch(Rectangle((0, 0), 1, 1, facecolor=BG, edgecolor="none", zorder=0))

# Circuit layer
draw_circuit_background(ax, margin=0.06, grid_x=18, grid_y=12, jitter=0.05)

# Scales
draw_scales(ax)

# Labels
add_labels(ax)

# Save outputs
plt.tight_layout(pad=0.5)
plt.savefig("ethics_ai_scales_circuit.png", dpi=DPI)
plt.savefig("ethics_ai_scales_circuit.svg")
plt.show()

print("Saved: ethics_ai_scales_circuit.png and ethics_ai_scales_circuit.svg")
