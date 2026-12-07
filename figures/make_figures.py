"""Generate the SVG figures for The "Pro Enough" Guide to Discrete Math.

Run from the repo root:
  uv run --no-project --with numpy --with matplotlib --with scipy --with sympy python figures/make_figures.py
"""
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch

OUT = Path(__file__).resolve().parent
BLUE, RED, GREEN, INK = "#2563eb", "#dc2626", "#16a34a", "#0f172a"
GRAY = "#94a3b8"

plt.rcParams.update({
    "svg.fonttype": "none",
    "font.size": 11,
    "axes.edgecolor": INK,
    "axes.labelcolor": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "text.color": INK,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def save(fig, name):
    fig.savefig(OUT / f"{name}.svg", bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


# 1. Three-set Venn diagram for inclusion-exclusion
def venn3():
    fig, ax = plt.subplots(figsize=(6.5, 3.6))
    centers = [(-0.6, 0.35), (0.6, 0.35), (0.0, -0.6)]
    colors = [BLUE, RED, GREEN]
    labels = ["A  (divisible by 2)", "B  (divisible by 3)", "C  (divisible by 5)"]
    for (x, y), c in zip(centers, colors):
        ax.add_patch(Circle((x, y), 1.0, facecolor=c, alpha=0.18, edgecolor=c, lw=2))
    ax.text(-1.9, 1.45, labels[0], color=BLUE, ha="left", fontsize=11)
    ax.text(1.9, 1.45, labels[1], color=RED, ha="right", fontsize=11)
    ax.text(0, -1.85, labels[2], color=GREEN, ha="center", fontsize=11)
    # counts for 1..100: regions
    regions = {
        (-1.05, 0.6): "27", (1.05, 0.6): "14", (0, -1.15): "7",
        (0, 0.75): "13", (-0.6, -0.4): "7", (0.6, -0.4): "3", (0, 0.0): "3",
    }
    for (x, y), t in regions.items():
        ax.text(x, y, t, ha="center", va="center", fontsize=13, fontweight="bold")
    ax.text(2.25, -1.2, "Outside all three: 26\nTotal: 100", ha="left", fontsize=10)
    ax.set_xlim(-2.0, 3.6)
    ax.set_ylim(-2.0, 1.7)
    ax.set_aspect("equal")
    ax.axis("off")
    save(fig, "venn3")


# 2. Four-bit two's complement wheel
def twos_wheel():
    fig, ax = plt.subplots(figsize=(5.2, 5.2))
    ax.add_patch(Circle((0, 0), 1.0, fill=False, edgecolor=GRAY, lw=1.5))
    for k in range(16):
        ang = math.pi / 2 - 2 * math.pi * k / 16
        x, y = math.cos(ang), math.sin(ang)
        signed = k if k < 8 else k - 16
        col = BLUE if signed >= 0 else RED
        ax.plot([x], [y], "o", color=col, ms=7)
        ax.text(1.22 * x, 1.22 * y, format(k, "04b"), ha="center", va="center",
                fontsize=10, family="monospace")
        ax.text(0.72 * x, 0.72 * y, str(signed), ha="center", va="center",
                fontsize=12, color=col, fontweight="bold")
    # overflow boundary between 0111 and 1000
    a1 = math.pi / 2 - 2 * math.pi * 7.5 / 16
    ax.plot([0, 1.1 * math.cos(a1)], [0, 1.1 * math.sin(a1)], color=INK, lw=2, ls="--")
    ax.text(0.0, -0.18, "overflow\nhappens here\n7 + 1 = -8", ha="center", va="top", fontsize=9)
    a0 = math.pi / 2 - 2 * math.pi * -0.5 / 16
    ax.plot([0, 1.1 * math.cos(a0)], [0, 1.1 * math.sin(a0)], color=GRAY, lw=1.5, ls=":")
    ax.text(0.0, 0.22, "-1 + 1 = 0\n(wraps, fine)", ha="center", va="bottom", fontsize=9, color="#475569")
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")
    save(fig, "twos_complement_wheel")


# 3. Gap between adjacent doubles vs magnitude
def float_spacing():
    x = np.logspace(-3, 17, 400)
    gaps = np.spacing(x)
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    ax.loglog(x, gaps, color=BLUE, lw=2)
    ax.axhline(1.0, color=RED, lw=1.2, ls="--")
    ax.axvline(2.0**53, color=RED, lw=1.2, ls="--")
    ax.text(2.0**53 / 1.6, 1e-14, r"$2^{53}\approx 9.0\times10^{15}$", ha="right", color=RED, fontsize=10)
    ax.text(2e-3, 2.5, "gap = 1: whole numbers start getting skipped past here", color=RED, fontsize=9)
    ax.set_xlabel("magnitude of the number x")
    ax.set_ylabel("gap to the next double")
    ax.grid(True, which="major", color="#e2e8f0")
    save(fig, "float_spacing")


# 4. Multiplication tables mod 7 and mod 8
def mod_tables():
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.5))
    for ax, n in zip(axes, (7, 8)):
        t = np.array([[(a * b) % n for b in range(n)] for a in range(n)])
        ones = (t == 1).astype(float)
        ax.imshow(ones, cmap=matplotlib.colors.ListedColormap(["white", "#bfdbfe"]), vmin=0, vmax=1)
        for a in range(n):
            for b in range(n):
                ax.text(b, a, str(t[a, b]), ha="center", va="center", fontsize=9,
                        color=BLUE if t[a, b] == 1 else INK,
                        fontweight="bold" if t[a, b] == 1 else "normal")
        ax.set_xticks(range(n))
        ax.set_yticks(range(n))
        ax.tick_params(length=0, labelsize=9)
        ax.xaxis.tick_top()
        ax.set_xlabel(f"a × b mod {n}", labelpad=6)
        for s in ax.spines.values():
            s.set_visible(False)
        ax.set_xticks(np.arange(-0.5, n), minor=True)
        ax.set_yticks(np.arange(-0.5, n), minor=True)
        ax.grid(which="minor", color="#cbd5e1", lw=0.8)
        ax.tick_params(which="minor", length=0)
    fig.tight_layout()
    save(fig, "mod_tables")


# 5. Birthday problem
def birthday():
    def p_collide(n, days=365):
        p = 1.0
        for i in range(n):
            p *= (days - i) / days
        return 1 - p

    ns = np.arange(1, 81)
    ps = [p_collide(n) for n in ns]
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    ax.plot(ns, ps, color=BLUE, lw=2, label="exact")
    approx = 1 - np.exp(-ns * (ns - 1) / (2 * 365))
    ax.plot(ns, approx, color=GREEN, lw=1.5, ls="--", label=r"approx. $1-e^{-n(n-1)/730}$")
    ax.axhline(0.5, color=GRAY, lw=1, ls=":")
    ax.plot([23], [p_collide(23)], "o", color=RED)
    ax.annotate("n = 23: 50.7%", (23, p_collide(23)), xytext=(32, 0.32), color=RED,
                arrowprops=dict(arrowstyle="->", color=RED))
    ax.plot([57], [p_collide(57)], "o", color=RED)
    ax.annotate("n = 57: 99.0%", (57, p_collide(57)), xytext=(58, 0.72), color=RED,
                arrowprops=dict(arrowstyle="->", color=RED))
    ax.set_xlabel("people in the room (n)")
    ax.set_ylabel("P(at least one shared birthday)")
    ax.set_ylim(0, 1.03)
    ax.legend(loc="lower right", frameon=False)
    ax.grid(True, color="#e2e8f0")
    save(fig, "birthday")


# 6. Prime counting function vs x / ln x
def prime_count():
    N = 100_000
    sieve = np.ones(N + 1, dtype=bool)
    sieve[:2] = False
    for p in range(2, int(N**0.5) + 1):
        if sieve[p]:
            sieve[p * p::p] = False
    pi = np.cumsum(sieve)
    x = np.arange(2, N + 1)
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    ax.plot(x, pi[2:], color=BLUE, lw=2, label=r"$\pi(x)$: primes up to x")
    ax.plot(x, x / np.log(x), color=RED, lw=1.5, ls="--", label=r"$x/\ln x$")
    ax.set_xlabel("x")
    ax.set_ylabel("count")
    ax.legend(frameon=False, loc="upper left")
    ax.grid(True, color="#e2e8f0")
    ax.text(N * 0.98, pi[N] * 0.80, f"π(100,000) = {pi[N]:,}\nx/ln x ≈ {N/np.log(N):,.0f}",
            ha="right", fontsize=10)
    save(fig, "prime_count")


# 7. Growth rates
def growth():
    n = np.linspace(1, 64, 400)
    fig, ax = plt.subplots(figsize=(6.5, 3.6))
    curves = [
        (np.log2(n), r"$\log_2 n$", GREEN),
        (n, r"$n$", BLUE),
        (n * np.log2(n), r"$n\log_2 n$", "#7c3aed"),
        (n**2, r"$n^2$", "#ea580c"),
        (2**n, r"$2^n$", RED),
    ]
    for y, lab, c in curves:
        ax.semilogy(n, np.maximum(y, 1e-1), color=c, lw=2, label=lab)
    ax.set_xlabel("input size n")
    ax.set_ylabel("steps (log scale)")
    ax.set_ylim(0.5, 1e12)
    ax.legend(frameon=False, ncol=5, loc="upper center", bbox_to_anchor=(0.5, 1.13))
    ax.grid(True, which="major", color="#e2e8f0")
    save(fig, "growth_rates")


# 8. Campus map: shortest path and minimum spanning tree
POS = {
    "Dorm": (0, 0), "Cafe": (2, 1.4), "Quad": (4, 0), "Library": (6, 1.4),
    "Lab": (8, 0), "Gym": (2, -1.9), "Stadium": (5, -2.2), "Bus": (8, -2),
}
EDGES = [
    ("Dorm", "Cafe", 4), ("Dorm", "Gym", 3), ("Cafe", "Quad", 3), ("Gym", "Quad", 6),
    ("Gym", "Stadium", 7), ("Quad", "Library", 4), ("Quad", "Stadium", 5),
    ("Library", "Lab", 3), ("Stadium", "Bus", 4), ("Lab", "Bus", 6),
    ("Library", "Bus", 9), ("Cafe", "Library", 8),
]


def draw_graph(ax, highlight, title):
    hl = {frozenset(e) for e in highlight}
    for u, v, w in EDGES:
        (x1, y1), (x2, y2) = POS[u], POS[v]
        on = frozenset((u, v)) in hl
        ax.plot([x1, x2], [y1, y2], color=RED if on else GRAY, lw=3.2 if on else 1.4, zorder=1)
        ax.text((x1 + x2) / 2, (y1 + y2) / 2, str(w), ha="center", va="center", fontsize=9,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"), zorder=2)
    for name, (x, y) in POS.items():
        ax.add_patch(Circle((x, y), 0.42, fc="#dbeafe", ec=BLUE, lw=1.5, zorder=3))
        ax.text(x, y, name, ha="center", va="center", fontsize=8, zorder=4)
    ax.set_xlim(-0.6, 8.6)
    ax.set_ylim(-2.8, 2.0)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=10)


def campus():
    fig, ax = plt.subplots(figsize=(6.5, 3.6))
    draw_graph(ax, [], "")
    save(fig, "campus_map")
    path = [("Dorm", "Cafe"), ("Cafe", "Quad"), ("Quad", "Library"), ("Library", "Lab")]
    mst = [("Dorm", "Gym"), ("Cafe", "Quad"), ("Library", "Lab"), ("Dorm", "Cafe"),
           ("Quad", "Library"), ("Stadium", "Bus"), ("Quad", "Stadium")]
    fig, axes = plt.subplots(2, 1, figsize=(6.5, 6.6))
    draw_graph(axes[0], path, "Shortest Dorm → Lab route (Dijkstra): 14 minutes")
    draw_graph(axes[1], mst, "Minimum spanning tree (Kruskal): 26 minutes of path to plow")
    fig.tight_layout()
    save(fig, "campus_paths")


# 9. Round-robin tournament: K6 edge-coloured by round
def tournament():
    n = 6
    teams = ["A", "B", "C", "D", "E", "F"]
    # circle method: fix team 0, rotate the rest
    rounds = []
    others = list(range(1, n))
    for r in range(n - 1):
        lineup = [0] + others
        pairs = [(lineup[i], lineup[n - 1 - i]) for i in range(n // 2)]
        rounds.append(pairs)
        others = others[-1:] + others[:-1]
    palette = [BLUE, RED, GREEN, "#7c3aed", "#ea580c"]
    pos = {i: (math.cos(math.pi / 2 - 2 * math.pi * i / n), math.sin(math.pi / 2 - 2 * math.pi * i / n))
           for i in range(n)}
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    for r, pairs in enumerate(rounds):
        for a, b in pairs:
            (x1, y1), (x2, y2) = pos[a], pos[b]
            ax.plot([x1, x2], [y1, y2], color=palette[r], lw=2.2, zorder=1)
    for i, (x, y) in pos.items():
        ax.add_patch(Circle((x, y), 0.13, fc="white", ec=INK, lw=1.5, zorder=3))
        ax.text(x, y, teams[i], ha="center", va="center", fontsize=11, zorder=4)
    for r, pairs in enumerate(rounds):
        txt = f"Round {r+1}: " + ", ".join(f"{teams[a]}–{teams[b]}" for a, b in pairs)
        ax.text(1.45, 0.8 - 0.4 * r, txt, color=palette[r], fontsize=10, va="center")
    ax.set_xlim(-1.25, 3.9)
    ax.set_ylim(-1.25, 1.25)
    ax.set_aspect("equal")
    ax.axis("off")
    save(fig, "tournament")


if __name__ == "__main__":
    venn3()
    twos_wheel()
    float_spacing()
    mod_tables()
    birthday()
    prime_count()
    growth()
    campus()
    tournament()
