"""Render the RQ3 synthesis figures from core.py outputs using matplotlib and numpy."""
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

HERE = Path(__file__).resolve().parent
PRIMARY = "Maximum architectures"
STRATEGIES = [
    "Citation-based", PRIMARY, "MemOS inclusion", "Minimum benchmarks",
    "Maximum architecture overlap",
]
TYPES = ["L01", "L02", "L03", "L04", "L05", "L06", "E02", "E03", "E04", "E05"]
INK, MUTED, EMPTY, LINE = "#172e39", "#4c6370", "#f0f3f4", "#879aa4"
SEQUENTIAL = LinearSegmentedColormap.from_list(
    "panel_position", ["#ecf5f0", "#addccd", "#5db9a6", "#177e7b", "#17465c"]
)
DIVERGING = LinearSegmentedColormap.from_list(
    "pair_position", ["#944a29", "#edbc9c", "#faf8e9", "#99d4c8", "#17636b"]
)


def read(name):
    with (HERE / name).open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def primary(rows):
    return [r for r in rows if r["strategy"] == PRIMARY]


def groups_for(rows):
    members = defaultdict(set)
    for r in rows:
        members[r["component"]].add(r["architecture"])
    return sorted((sorted(names, key=str.casefold) for names in members.values()),
                  key=lambda names: (-len(names), names))


def heading(fig, title, subtitle):
    fig.text(.028, .973, title, va="top", fontsize=22, weight="bold", color=INK)
    fig.text(.029, .921, subtitle, va="top", fontsize=12, color=MUTED)


def save(fig, filename):
    output = HERE / "figures"
    output.mkdir(exist_ok=True)
    fig.savefig(output / filename, dpi=185, facecolor="white")
    plt.close(fig)


def matrix(title, subtitle, groups, columns, entries, filename, footer, legend,
           palette=SEQUENTIAL, square=False):
    """entries maps (architecture, column) to a numeric fill and a printed annotation."""
    names = [name for group in groups for name in group]
    values = np.full((len(names), len(columns)), np.nan)
    for i, name in enumerate(names):
        for j, column in enumerate(columns):
            if (name, column) in entries:
                values[i, j] = entries[name, column][0]

    fig = plt.figure(figsize=(16.5 if square else 13.8, 10.4 if square else 9.2))
    heading(fig, title, subtitle)
    ax = fig.add_axes([.12 if square else .16, .15, .85 if square else .81, .64 if square else .68])
    palette = palette.copy()
    palette.set_bad(EMPTY)
    img = ax.imshow(values, vmin=0, vmax=1, cmap=palette, aspect="auto", interpolation="nearest")
    ax.set_xticks(range(len(columns)), columns)
    ax.set_yticks(range(len(names)), names)
    ax.xaxis.tick_top()
    plt.setp(ax.get_xticklabels(), rotation=48 if square else 0,
             ha="left" if square else "center", rotation_mode="anchor")
    ax.tick_params(which="both", length=0, pad=5, colors=INK, labelsize=10 if square else 11)
    ax.set_xticks(np.arange(len(columns) + 1) - .5, minor=True)
    ax.set_yticks(np.arange(len(names) + 1) - .5, minor=True)
    ax.grid(which="minor", color="white", lw=1.2)
    for spine in ax.spines.values():
        spine.set_visible(False)
    for boundary in np.cumsum([len(g) for g in groups])[:-1] - .5:
        ax.axhline(boundary, color=LINE, lw=1.4)
        if square:
            ax.axvline(boundary, color=LINE, lw=1.4)
    for i, name in enumerate(names):
        for j, column in enumerate(columns):
            record = entries.get((name, column))
            if record is None:
                continue
            value, annotation = record
            r, g, b, _ = palette(float(value))
            luminance = .2126 * r + .7152 * g + .0722 * b
            ax.text(j, i, annotation, ha="center", va="center", fontsize=10 if square else 11,
                    color="white" if luminance < .53 else INK)
    bar_ax = fig.add_axes([.16, .093, .22, .014])
    bar = fig.colorbar(img, cax=bar_ax, orientation="horizontal", ticks=[0, .5, 1])
    bar.outline.set_visible(False)
    bar.ax.tick_params(length=0, colors=MUTED, labelsize=9)
    fig.text(.406, .099, legend, color=INK, fontsize=11, va="center")
    fig.text(.028, .025, footer, color=MUTED, fontsize=10)
    save(fig, filename)


def network(groups, pair_rows):
    fig = plt.figure(figsize=(16.5, 7.3))
    heading(fig, "Which architectures have a direct comparison?",
            "Maximum architectures strategy   ·   One edge per observed competitor pair")
    grid = fig.add_gridspec(1, len(groups), left=.025, right=.985, bottom=.16, top=.80,
                            wspace=.06, width_ratios=[max(5, len(g)) ** .65 for g in groups])
    for k, members in enumerate(groups):
        ax = fig.add_subplot(grid[k])
        ax.axis("off")
        group_pairs = [r for r in pair_rows if r["a"] in members and r["b"] in members]
        ax.set_title(f"Component {k + 1}   ·   {len(members)} designs", fontsize=14,
                     color=INK, loc="center", pad=12)
        # Split left/right semicircles and evenly space the labels vertically.
        # Edges are undirected. Positions encode membership only.
        pos = {}
        half = (len(members) + 1) // 2
        for sign, side in ((-1, members[:half]), (1, members[half:])):
            span = .65 if len(side) == 2 else .92
            ys = np.linspace(span, -span, len(side)) if len(side) > 1 else [0.]
            for name, y in zip(side, ys):
                pos[name] = (sign * np.sqrt(1 - y * y), y)
        for row in group_pairs:
            a, b = pos[row["a"]], pos[row["b"]]
            ax.plot([a[0], b[0]], [a[1], b[1]], color="#6f929e",
                    alpha=.53, lw=.9, zorder=1)
        for name, (x, y) in pos.items():
            ax.scatter(x, y, s=90, c="#147976", edgecolors="white", linewidths=1.4, zorder=3)
            ax.annotate(name, (x, y), xytext=(7 if x > 0 else -7, 0), textcoords="offset points",
                        ha="right" if x < 0 else "left",
                        va="center", fontsize=10, color=INK)
        ax.set_xlim(-2.2, 2.2)
        ax.set_ylim(-1.22, 1.22)
        pair_label = "pair" if len(group_pairs) == 1 else "pairs"
        ax.text(.5, -.035, f"{len(group_pairs)} directly observed {pair_label}", fontsize=11,
                transform=ax.transAxes, ha="center", color=MUTED)
    fig.text(.028, .045,
             "Shared paths identify indirect links through named design lineages. "
             "Panel-specific configurations, tasks and judges constrain comparisons along a path.",
             color=MUTED, fontsize=11)
    save(fig, "comparison_network.png")


def main():
    obs, rankings, pairs = read("observations.csv"), read("rankings.csv"), read("pairs.csv")
    groups = groups_for(primary(obs))
    names = [x for group in groups for x in group]
    pair_rows = primary(pairs)
    entries = {}
    for row in pair_rows:
        a, b = row["a"], row["b"]
        wins, losses, ties = [int(row[k]) for k in ("wins", "losses", "ties")]
        share = float(row["cohort_balanced_share"])
        entries[a, b] = share, f"{wins}·{losses}·{ties}"
        entries[b, a] = 1 - share, f"{losses}·{wins}·{ties}"
    matrix("Head-to-head results by architecture pair",
           "Maximum architectures strategy   ·   Read each row against its column   ·   Cells give wins · losses · ties",
           groups, names, entries, "pairwise_results.png",
           "Gray marks unobserved pairs and self-comparisons. Rules separate disconnected components. "
           "Type counts can reuse the same study or data.",
           "Cohort-balanced observed win share, with half credit for ties", DIVERGING, square=True)
    network(groups, pair_rows)

    entries = {(r["architecture"], r["type"]): (float(r["score"]), f"{r['rank']}/{r['panel_size']}")
               for r in primary(obs)}
    matrix("Performance on each observed failure type",
           "Maximum architectures strategy   ·   Each cell gives the observed rank / number of architectures in the panel",
           groups, TYPES, entries, "type_profiles.png",
           "Gray marks uncaptured performance. Horizontal rules separate components. "
           "L = long-term memory. E = external integration.",
           "Normalized within-panel position   ·   1 = best   ·   Ties share credit")

    extra = sorted({r["architecture"] for r in rankings} - set(names), key=str.casefold)
    all_groups = groups + ([extra] if extra else [])
    short = ["Citation-based", "Max. designs", "MemOS inclusion", "Min. benchmarks", "Max. overlap"]
    display = dict(zip(STRATEGIES, short))
    entries = {(r["architecture"], display[r["strategy"]]):
               (float(r["score"]), f"{float(r['score']):.2f}  ({r['types']})") for r in rankings}
    matrix("How benchmark selection changes observed performance",
           "Each cell gives the mean normalized position across observed types, with the number of types in parentheses.",
           all_groups, short, entries, "strategy_sensitivity.png",
           "Compare across each row. Gray = absent. Rows follow primary components, then additional architectures. "
           "Scores depend on available types and competitors.",
           "Observed-type mean   ·   1 = first on every included type")


if __name__ == "__main__":
    main()
