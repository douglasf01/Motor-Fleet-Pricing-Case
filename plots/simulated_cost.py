"""Distribution of the simulated 2026 claim cost, with the premium levels marked.

The simulation is the one in analysis.py, with the same seed, so the figure
matches the percentiles and the premium table in the report.

Run from the project folder:
    .venv/bin/python plots/simulated_cost.py

Output: plots/simulated_cost.png
"""

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from analysis import (  # noqa: E402
    ALL_YEARS, COMPETITOR_PREMIUM, INFLATION, RECOMMENDED_PREMIUM, SEED, XLSX,
    estimate, read_claims, simulate_2026,
)

PREMIUM = RECOMMENDED_PREMIUM
COMPETITOR = COMPETITOR_PREMIUM
BIN_WIDTH = 10_000
X_MAX = 700_000

BLUE = "#2a78d6"
ORANGE = "#eb6834"
SURFACE = "#fcfcfb"
TEXT = "#0b0b0b"
TEXT_SOFT = "#52514e"
GRID = "#e4e3df"


def main():
    claims = read_claims(ROOT / XLSX)
    base = estimate(claims, ALL_YEARS, INFLATION)
    sim = simulate_2026(base, np.random.default_rng(SEED))

    expected = base["expected_cost"]
    share_above = (sim > PREMIUM).mean()
    share_cut = (sim > X_MAX).mean()

    fig, ax = plt.subplots(figsize=(8, 4.5), facecolor=SURFACE)
    ax.set_facecolor(SURFACE)

    # Two groups of bars: outcomes below the premium and outcomes above it.
    bins = np.arange(0, X_MAX + BIN_WIDTH, BIN_WIDTH)
    weight = 100 / len(sim)  # so that the y axis is in percent of simulations
    below, above = sim[sim <= PREMIUM], sim[sim > PREMIUM]
    counts, _, _ = ax.hist(below, bins=bins, weights=np.full(len(below), weight),
                           color=BLUE, edgecolor=SURFACE, linewidth=0.8)
    ax.hist(above, bins=bins, weights=np.full(len(above), weight),
            color=ORANGE, edgecolor=SURFACE, linewidth=0.8)

    top = counts.max() * 1.45
    ax.set_ylim(0, top)

    # Reference lines, labelled directly.
    ax.axvline(expected, color=TEXT, linewidth=1.5, linestyle="--")
    ax.axvline(PREMIUM, color=TEXT, linewidth=1.5)
    ax.axvline(COMPETITOR, color=TEXT_SOFT, linewidth=1.5, linestyle=":")
    ax.text(expected - 8_000, top * 0.97, f"Expected cost\n{expected:,.0f}",
            ha="right", va="top", color=TEXT, fontsize=10)
    ax.text(PREMIUM - 8_000, top * 0.97, f"Premium\n{PREMIUM:,.0f}",
            ha="right", va="top", color=TEXT, fontsize=10)
    ax.text(COMPETITOR + 8_000, top * 0.97, f"Competitor\n{COMPETITOR:,.0f}",
            ha="left", va="top", color=TEXT_SOFT, fontsize=10)

    # What the two colours mean.
    ax.text(10_000, top * 0.78, f"Claims below the premium\n{1 - share_above:.0%} of outcomes",
            ha="left", va="center", color=TEXT, fontsize=10)
    ax.text(560_000, top * 0.30, f"Claims exceed the premium\n{share_above:.0%} of outcomes",
            ha="center", va="center", color=TEXT, fontsize=10)

    # No title or subtitle in the image: the report gives the figure its caption.
    ax.set_xlabel("Claim cost in 2026 (SEK)", color=TEXT_SOFT)
    ax.set_ylabel("Share of simulations (%)", color=TEXT_SOFT)

    ax.xaxis.set_major_formatter(lambda value, _: f"{value:,.0f}")
    ax.set_xlim(0, X_MAX)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(colors=TEXT_SOFT, length=0)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID)

    fig.tight_layout()
    out = Path(__file__).with_name("simulated_cost.png")
    fig.savefig(out, dpi=200, facecolor=SURFACE)
    print(f"saved {out}")
    print(f"expected {expected:,.0f}, above premium {share_above:.3f}, "
          f"above competitor {(sim > COMPETITOR).mean():.3f}, cut off {share_cut:.4f}")


if __name__ == "__main__":
    main()
