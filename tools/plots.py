"""The figures of the final comparison of main against the baseline, as vector PDFs in report/generated/.

tools/tables.py calls final_figures for the latest run of each collection <solver>-final. The figures use the
conventions of the report's tables: an instance is finished when it is solved or unverified, and a time is the
wall-clock time including model loading. Time ratios use times raised to at least TIME_FLOOR, because shorter
times are too coarse to compare (tools/metrics.py leaves them out of the fairness check for the same reason).

The affected instances of a solver are the union of the affected lists of the features on in it when the run started
(tables.affected_on); the other instances are the rest.

- final-solved-over-time.pdf: the number of instances finished by each time, per solver and arm;
- final-solved-split.pdf: the same on the affected and the other instances separately;
- final-profile.pdf: the performance profile of the two arms, per solver;
- final-scatter.pdf: the time of main against the time of the baseline, per solver, with the affected instances filled;
- final-dual-gap.pdf: the distribution of the dual gap to the best known value over the instances that both arms
  stop at the limit, per solver and arm.
"""
import bisect
import logging
import math
import statistics

from tools.metrics import both_limit, done, fnum, gap, value

TIME_FLOOR = 1.0  # seconds; shorter times count as this in ratios and in the scatter
FACTOR = 2.0  # the band of the scatter and the speedups the captions count
ARMS = (("base", "Baseline"), ("cand", "Main"))
# Colour-blind safe and apart in grayscale: the baseline orange and dashed, main blue and solid.
# The dashed baseline is drawn over main, so that both stay visible where the curves coincide.
STYLE = {"base": {"color": "#eb6834", "linestyle": (0, (5, 2)), "zorder": 3},
         "cand": {"color": "#2a78d6", "linestyle": "-", "zorder": 2}}
UNFINISHED = 2.5  # the scatter draws an arm that does not finish at this multiple of the time limit
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#d9d8d4"
WIDTH = 6.3  # inches, the text width of the report
FONT_SIZE = 9  # points, a little below the 11 pt body text


def finished_times(rows, arm):
    """The sorted times of the instances that the arm finishes."""
    return sorted(value(r, arm, "time") for r in rows if done(r, arm))


def finished_by(rows, arm, times):
    """The number of instances that the arm finishes within each of the times."""
    finished = finished_times(rows, arm)
    return [bisect.bisect_right(finished, t) for t in times]


def floored(row, arm):
    """The arm's time raised to TIME_FLOOR when it finishes, else infinity."""
    return max(TIME_FLOOR, value(row, arm, "time")) if done(row, arm) else math.inf


def profile_ratios(rows):
    """{arm: sorted ratios of its floored time to the better floored time of the two arms}, over the instances
    that at least one arm finishes; an unfinished arm has the ratio infinity."""
    times = [(floored(r, "base"), floored(r, "cand")) for r in rows if done(r, "base") or done(r, "cand")]
    return {arm: sorted(pair[i] / min(pair) for pair in times) for i, (arm, _) in enumerate(ARMS)}


def dual_gaps(rows):
    """{arm: sorted dual gaps to the best known value} over the instances that both arms stop at the limit and that
    have a best known value, as the harness computes them for its mean dual gap."""
    rows = [r for r in rows if both_limit(r) and fnum(r["ref_primal"]) is not None]
    return {arm: sorted(gap(value(r, arm, "bound"), fnum(r["ref_primal"])) for r in rows) for arm, _ in ARMS}


def figure_counts(rows):
    """The counts that the captions cite, per solver: instances, finished-any (finished by at least one arm), finished-more
    (finished by main minus finished by the baseline), faster:main and faster:base (finished by both, with the
    floored time of that arm less than 1/FACTOR of the other's, so that an instance at exactly FACTOR counts
    as within FACTOR for both arms and as faster for neither), within:base and within:main (finished by the arm
    within FACTOR of the better floored time, the performance profile at FACTOR times finished-any), and
    dual-gap-median:base and dual-gap-median:main (to two decimals, over the instances of dual_gaps)."""
    both = [(floored(r, "base"), floored(r, "cand")) for r in rows if done(r, "base") and done(r, "cand")]
    ratios, gaps = profile_ratios(rows), dual_gaps(rows)
    return {"instances": len(rows), "finished-any": sum(done(r, "base") or done(r, "cand") for r in rows),
            "within:base": sum(x <= FACTOR for x in ratios["base"]), "within:main": sum(x <= FACTOR for x in ratios["cand"]),
            "finished-more": sum(done(r, "cand") for r in rows) - sum(done(r, "base") for r in rows),
            "faster:main": sum(c * FACTOR < b for b, c in both), "faster:base": sum(b * FACTOR < c for b, c in both),
            **{f"dual-gap-median:{key}": f"{statistics.median(gaps[arm]):.2f}" if gaps[arm] else "--"
               for arm, key in (("base", "base"), ("cand", "main"))}}


def split(rows, affected):
    """(the rows of the affected instances, the rows of the others)."""
    return [r for r in rows if r["instance"] in affected], [r for r in rows if r["instance"] not in affected]


def group_counts(rows, affected):
    """The counts that the captions cite for the affected and the other instances, per solver: <group>:instances, and
    <group>:finished-more and <group>:faster:main as figure_counts gives them on the group, for each group affected and
    other."""
    counts = {}
    for group, part in zip(("affected", "other"), split(rows, affected)):
        c = figure_counts(part)
        counts |= {f"{group}:{key}": c[key] for key in ("instances", "finished-more", "faster:main")}
    return counts


def pyplot():
    try:
        import matplotlib
    except ImportError:
        raise SystemExit("tools/plots.py: the report's figures need matplotlib (pip install matplotlib)")
    matplotlib.use("pdf")
    logging.getLogger("fontTools").setLevel(logging.ERROR)  # it warns about the dates in the font's header
    import matplotlib.pyplot as plt
    plt.rcdefaults()
    plt.rcParams.update({
        "font.family": "serif", "font.serif": ["cmr10"], "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True,
        "font.size": FONT_SIZE, "axes.titlesize": FONT_SIZE + 1, "axes.labelsize": FONT_SIZE,
        "legend.fontsize": FONT_SIZE - 1, "xtick.labelsize": FONT_SIZE - 1, "ytick.labelsize": FONT_SIZE - 1,
        "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
        "text.color": INK, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5, "axes.axisbelow": True,
        "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 1.4, "legend.frameon": False,
        "pdf.fonttype": 42})
    return plt


def save(fig, path):
    # No creation date, so that the same data give the same file.
    fig.savefig(path, metadata={"CreationDate": None, "ModDate": None, "Creator": None, "Producer": None})
    fig.clf()


def panels(plt, n, height):
    fig, axes = plt.subplots(1, n, figsize=(WIDTH, height), squeeze=False, layout="constrained")
    return fig, axes[0]


def limit_line(ax, limit, vertical=True):
    (ax.axvline if vertical else ax.axhline)(limit, color=MUTED, linewidth=0.8, linestyle=":", zorder=1)


def plain_ticks(axis):
    from matplotlib.ticker import FuncFormatter
    axis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:g}"))


def finished_panel(ax, title, limit, rows, span):
    """The instances finished by each time on one axis, over the times `span` (start, end), with the legend's counts."""
    start, end = span
    times = {arm: finished_times(rows, arm) for arm, _ in ARMS}
    for arm, label in ARMS:
        xs = [start, *times[arm], end]
        ax.step(xs, finished_by(rows, arm, xs), where="post", label=f"{label} ({len(times[arm])})", **STYLE[arm])
    limit_line(ax, limit)
    ax.text(limit, 0.02, f"{limit:g} s limit ", transform=ax.get_xaxis_transform(), ha="right", va="bottom",
            rotation=90, color=MUTED, fontsize=FONT_SIZE - 2)
    ax.set_xscale("log")
    plain_ticks(ax.xaxis)
    ax.set_xlim(start, end)
    ax.set_ylim(0, 1.15 * max(1, *(len(t) for t in times.values())))
    ax.set_title(title)
    ax.legend(loc="upper left", title=f"Finished of {len(rows)}", title_fontsize=FONT_SIZE - 1, alignment="left")


def time_span(rows, limit):
    """The times a curve covers: from the power of ten at or below the first finish of either arm, and at least
    0.01 s, to a little beyond the limit and the last finish."""
    finished = [t for arm, _ in ARMS for t in finished_times(rows, arm)]
    return 10 ** math.floor(math.log10(max(min(finished, default=1), 0.01))), max([limit, *finished]) * 1.08


def solved_over_time(plt, finals, path):
    fig, axes = panels(plt, len(finals), 2.5)
    for ax, (name, limit, rows, _) in zip(axes, finals):
        finished_panel(ax, name, limit, rows, time_span(rows, limit))
        ax.set_xlabel("Time $t$ (s)")
    axes[0].set_ylabel("Instances finished by time $t$")
    save(fig, path)


def solved_split(plt, finals, path):
    """The instances finished over time with a row of panels for the affected and for the other instances and a
    column for each solver; both panels of a solver share its time axis."""
    fig, axes = plt.subplots(2, len(finals), figsize=(WIDTH, 4.6), squeeze=False, layout="constrained")
    for column, (name, limit, rows, affected) in enumerate(finals):
        span = time_span(rows, limit)
        for ax, group, part in zip(axes[:, column], ("affected", "other"), split(rows, affected)):
            finished_panel(ax, f"{name}, {group} instances", limit, part, span)
        axes[-1, column].set_xlabel("Time $t$ (s)")
    for ax in axes[:, 0]:
        ax.set_ylabel("Instances finished by time $t$")
    save(fig, path)


def profile(plt, finals, path):
    fig, axes = panels(plt, len(finals), 2.5)
    for ax, (name, _, rows, _) in zip(axes, finals):
        ratios = profile_ratios(rows)
        n = max(len(ratios["base"]), 1)
        finite = [x for arm, _ in ARMS for x in ratios[arm] if math.isfinite(x)]
        end = 2 ** math.ceil(math.log2(max([2.0, *finite]) * 1.01))
        for arm, label in ARMS:
            xs = [1.0, *(x for x in ratios[arm] if math.isfinite(x)), end]
            ax.step(xs, [bisect.bisect_right(ratios[arm], x) / n for x in xs], where="post", label=label, **STYLE[arm])
        ax.set_xscale("log", base=2)
        plain_ticks(ax.xaxis)
        ax.set_xlim(1, end)
        ax.set_ylim(0, 1.02)
        ax.set_title(f"{name}, {len(ratios['base'])} instances")
        ax.set_xlabel(r"Factor $\tau$ of the better time")
        ax.legend(loc="lower right")
    axes[0].set_ylabel(r"Fraction within factor $\tau$")
    save(fig, path)


def scatter(plt, finals, path):
    fig, axes = panels(plt, len(finals), 3.6)
    from matplotlib.lines import Line2D
    for ax, (name, limit, rows, affected) in zip(axes, finals):
        # An unfinished arm is drawn beyond every finish, some of which are recorded after the limit.
        unfinished = limit * UNFINISHED
        top = unfinished * 1.3
        shown = lambda r, arm: floored(r, arm) if done(r, arm) else unfinished  # noqa: E731
        # The kinds of point: (rows, marker, colour, size, legend label), first the instances that both arms finish,
        # in neutral circles, then those finished by one arm only, in that arm's colour.
        kinds = [([r for r in rows if done(r, "base") and done(r, "cand")], "o", MUTED, 10, "Both finish")]
        kinds += [([r for r in rows if done(r, arm) and not done(r, other)], marker, STYLE[arm]["color"], 20,
                   f"{label} only") for (arm, label), other, marker in zip(reversed(ARMS), ("base", "cand"), ("^", "s"))]
        # The guides cover the instances that both arms finish, so they stay within the limit on both axes.
        line = [TIME_FLOOR, limit / FACTOR, limit]
        ax.plot(line[::2], line[::2], color=MUTED, linewidth=0.8, zorder=1)
        ax.fill_between(line, [x / FACTOR for x in line], [min(x * FACTOR, limit) for x in line], color=GRID,
                        alpha=0.5, linewidth=0, zorder=0)
        limit_line(ax, limit)
        limit_line(ax, limit, vertical=False)
        for vertical in (True, False):
            (ax.axvline if vertical else ax.axhline)(unfinished, color=MUTED, linewidth=0.5, zorder=1)
        # Filled points are affected instances and hollow points the others. The hollow points are larger and drawn
        # on top, so that both stay visible where an affected and another instance have the same times.
        handles = []
        for rank, (kind, marker, colour, size, label) in enumerate(kinds):
            for group, part in zip(("affected", "other"), split(kind, affected)):
                if part:
                    hollow = group == "other"
                    ax.scatter([shown(r, "base") for r in part], [shown(r, "cand") for r in part],
                               s=size * (2.2 if hollow else 1), marker=marker, facecolors="none" if hollow else colour,
                               edgecolors=colour, linewidths=0.6, alpha=0.6 if hollow and not rank else 0.8,
                               zorder=(4 if hollow else 2) + rank)
            # Half filled, since the kind's points are filled or hollow by group.
            handles += [Line2D([], [], linestyle="none", marker=marker, markersize=4.5, fillstyle="left",
                               markerfacecolor=colour, markerfacecoloralt="none", markeredgecolor=colour,
                               label=f"{label} ({len(kind)})")] if kind else []
        handles += [Line2D([], [], linestyle="none", marker="o", markersize=4.5, markeredgecolor=INK,
                           markerfacecolor=fill, label=f"{group} ({len(part)})")
                    for fill, group, part in zip((INK, "none"), ("Affected", "Other"),
                                                 split([r for r in rows if done(r, "base") or done(r, "cand")], affected))]
        ax.set_xscale("log")
        ax.set_yscale("log")
        for axis in (ax.xaxis, ax.yaxis):
            plain_ticks(axis)
        ax.set_xticks([1, 10, 100, unfinished], ["1", "10", "100", "unfinished"])
        ax.set_yticks([1, 10, 100, unfinished], ["1", "10", "100", "unfinished"])
        ax.set_xlim(TIME_FLOOR * 0.8, top)
        ax.set_ylim(TIME_FLOOR * 0.8, top)
        ax.set_aspect("equal")
        ax.set_title(name)
        ax.set_xlabel("Baseline time (s)")
        ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncols=2, handletextpad=0.2,
                  columnspacing=1.0)
    axes[0].set_ylabel("Main time (s)")
    save(fig, path)


def dual_gap(plt, finals, path):
    fig, axes = panels(plt, len(finals), 2.5)
    for ax, (name, _, rows, _) in zip(axes, finals):
        gaps = dual_gaps(rows)
        n = len(gaps["base"])
        for arm, label in ARMS:
            xs = [0.0, *gaps[arm], 1.05]
            ax.step(xs, [bisect.bisect_right(gaps[arm], x) / max(n, 1) for x in xs], where="post", label=label,
                    **STYLE[arm])
        ax.set_xlim(0, 1.05)
        ax.set_ylim(0, 1.02)
        ax.set_title(f"{name}, {n} instances")
        ax.set_xlabel("Dual gap $g$ to the best known value")
        ax.legend(loc="lower right")
    axes[0].set_ylabel("Fraction with gap at most $g$")
    save(fig, path)


def final_figures(out, finals):
    """Write the five figures into the directory `out` from [(solver name, time limit, rows, affected instance names)]."""
    if not finals:
        return
    plt = pyplot()
    solved_over_time(plt, finals, out / "final-solved-over-time.pdf")
    solved_split(plt, finals, out / "final-solved-split.pdf")
    profile(plt, finals, out / "final-profile.pdf")
    scatter(plt, finals, out / "final-scatter.pdf")
    dual_gap(plt, finals, out / "final-dual-gap.pdf")
    plt.close("all")
