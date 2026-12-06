"""Metrics and the recommendation for comparing the two arms of a run.

bench.py (report), tools/decide.py, tools/noise.py, tools/recount.py and
tools/tables.py all compute through this module, which uses only the standard
library. A row is one instances.csv row, as a dict of columns. Old files lack
some columns; a missing column reads as None, which means unknown.

An instance of the affected set A is judged at the longest limit it ran. Metrics
stay separate by limit except for the PDI ratio, which covers all judged A rows.
"""
import csv
import io
import json
import math
import re
import statistics
from pathlib import Path

ATOL, RTOL = 1e-6, 1e-4  # the check tolerance for objective values and bounds
FINISHED = ("solved", "unverified")
CLEAR_FRACTION = 11 / 12  # of the time limit
SPEEDUP = 2.0  # a clear gain is at least this many times faster, a clear slowdown this many times slower
CLEAR_SHIFT = 1.0  # seconds added to both times in that comparison, at every time limit
CLEAR_SECONDS = 5.0  # the least time a clear gain saves or a clear slowdown costs, at every time limit
MIN_BAND = 0.01
MATERIAL_GAP = 0.005

# Judgement calls of the recommendation, kept here and nowhere else.
# Small cost: total gate seconds as a share of total solve time outside A, and on any one
# instance outside A the larger of a share of its solve time and a number of seconds.
GATE_FRACTION, GATE_INSTANCE_SHARE, GATE_SECONDS = 0.001, 0.05, 0.1
# Speed benefit: total seconds saved on instances both arms finish, up to 60 s and above.
SECONDS_SAVED_GOAL, SECONDS_SAVED_GOAL_LONG = 1.0, 10.0
PDI_GOAL = 0.95  # progress benefit: largest primal-dual integral ratio
OUTSIDE_SLOWDOWN_LIMIT = 1.05  # largest outside slowdown for `on`, unless the gate cost is measured and small
# Close calls: outside slowdown in this range, cost within this factor of a small-cost limit. Above
# the range a benefit gives `off` whatever the gate seconds say.
OUTSIDE_SLOWDOWN_CLOSE = (1.04, 1.06)
CLOSE_FACTOR = 1.5
NODE_RATIO_SIGNAL = 0.8  # a node or LP-iteration ratio this low, with no time benefit, is worth a look
NEAR_LIMIT_FRACTION = 5 / 6  # a clear loss whose base time is above this share of the limit could be noise
# Gate seconds may be missing on this many rows outside A, the larger of a share and a number,
# as on solves that were killed. With more missing, the gate cost is unknown.
GATE_MISSING_SHARE, GATE_MISSING_ROWS = 0.02, 15
LARGE_AFFECTED = 100  # with an A this large, one clear gain of unknown activity could be chance
SLOWED_INSTANCES = 20  # how many of the most slowed instances outside A step 3 runs
# Run fairness. Where both arms ran the same search, candidate time over base time should be 1.
FAIRNESS_MIN_INSTANCES = 50  # with fewer identical-search instances, fairness is unknown and blocks nothing
FAIRNESS_MIN_SECONDS = 1.0  # shorter base times are left out: their ratios are too coarse
FAIRNESS_MEDIAN = (0.98, 1.02)  # the range the median ratio must lie in
FAIRNESS_MARGIN = 0.03  # how far p10 or p90 may lie beyond the widest of the self-comparisons

STEPS = {
    1: "Reduce the cost: time budget or deferred detection, then repeat `full` at 60 s.",
    2: "Whole affected family at 600 s, side by side.",
    3: "The slowed instances outside A at 600 s.",
    4: "Repeat with a different random seed (SCIP) on the instances in question.",
}


# ---------------------------------------------------------------- values

def fnum(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def tol(v):
    return ATOL + RTOL * max(1.0, abs(v))


def gap(a, b):
    """Relative gap |a - b| / max(|a|, |b|), in [0, 1].

    0 if the values agree within the tolerance of `b` (as in `compare`); else 1
    if either is missing or their signs differ. The gap does not depend on the
    objective sense.
    """
    if a is None or b is None:
        return 1.0
    if abs(a - b) <= tol(b):
        return 0.0
    return 1.0 if a * b < 0 else abs(a - b) / max(abs(a), abs(b))


def compare(base, cand):
    """1 if `cand` is lower than `base` beyond the tolerance, -1 if higher, else 0.

    A missing value counts as higher than any value.
    """
    if base is None or cand is None:
        return (base is None) - (cand is None)
    return 1 if cand < base - tol(base) else -1 if cand > base + tol(base) else 0


def shift_for(time_limit):
    """The SGM shift in seconds: 1 s up to a 60 s limit, else 10 s."""
    return 1.0 if time_limit <= 60 else 10.0


def sgm(values, shift):
    return math.exp(sum(math.log(v + shift) for v in values) / len(values)) - shift if values else float("nan")


def sgm_ratio(pairs, shift):
    """The ratio of the shifted geometric means of (base, cand) pairs; None for no pairs.

    It is exp(mean log((cand + shift) / (base + shift))), the statistic the noise
    band is derived for. Unlike a ratio of means with the shift subtracted back,
    it stays defined and stable when all values are near zero.
    """
    if not pairs:
        return None
    return math.exp(sum(math.log((c + shift) / (b + shift)) for b, c in pairs) / len(pairs))


def read_rows(text):
    return list(csv.DictReader(io.StringIO(text)))


def latest_decisions(ledger_text, outcomes, until=None):
    """The latest ledger row per (solver, feature), kept if its outcome is in `outcomes`.

    A later row replaces the earlier decision whatever it says, so a feature whose latest
    row is, for example, not-merged has no current decision. With `until`, an ISO date, only
    rows dated on or before it count.
    """
    latest = {}
    for row in csv.DictReader(io.StringIO(ledger_text)):
        if row["kind"] == "feature" and (until is None or row["date"] <= until):
            latest[row["solver"], row["name"]] = row
    return [row for row in latest.values() if row["outcome"] in outcomes]


def read_list(text):
    """Instance names from a list file: one per line, # starts a comment."""
    names = (line.split("#")[0].strip() for line in text.splitlines())
    return [n for n in names if n]


def value(row, arm, key):
    return fnum(row.get(f"{arm}_{key}"))


def has_result(row, arm):
    return row.get(f"{arm}_class") not in (None, "", "missing")


def is_paired(row):
    return has_result(row, "base") and has_result(row, "cand")


def done(row, arm):
    return row.get(f"{arm}_class") in FINISHED


def clear(row, arm, time_limit):
    return done(row, arm) and value(row, arm, "time") <= CLEAR_FRACTION * time_limit


def late(row, arm, time_limit):
    return done(row, arm) and value(row, arm, "time") > CLEAR_FRACTION * time_limit


def both_limit(row):
    return row["base_class"] == "limit" and row["cand_class"] == "limit"


def wrong_in_both(row):
    return row.get("base_class") == "wrong" and row.get("cand_class") == "wrong"


def gained(row):
    """The base was stopped by a limit and the candidate finished. A base error is no gain."""
    return row["base_class"] == "limit" and done(row, "cand")


def twice_as_fast(slow, fast):
    """Whether time `fast` is at least SPEEDUP times faster than time `slow` and saves CLEAR_SECONDS."""
    return slow + CLEAR_SHIFT >= SPEEDUP * (fast + CLEAR_SHIFT) and slow - fast >= CLEAR_SECONDS


def clear_gain(row, time_limit):
    """The candidate finishes at least SPEEDUP times faster than the base, saving CLEAR_SECONDS.

    A base stopped by a limit did not finish within it, so it counts at the limit, even when it
    stopped early (Discopt has wall-clock sub-budgets). A base error or wrong result is no gain.
    The rule is the same at every time limit.
    """
    if not done(row, "cand") or not (done(row, "base") or row["base_class"] == "limit"):
        return False
    base = value(row, "base", "time") if done(row, "base") else time_limit
    return twice_as_fast(base, value(row, "cand", "time"))


def clear_loss(row, time_limit):
    """A lost completion, where the base finishes within 11/12 of the limit and the candidate does
    not finish, or a clear slowdown, where both finish and the base is SPEEDUP times faster."""
    if clear(row, "base", time_limit) and not done(row, "cand"):
        return True
    return done(row, "base") and done(row, "cand") and twice_as_fast(value(row, "cand", "time"), value(row, "base", "time"))


def time_at_least(row, arm, time_limit):
    """A lower bound on the time an arm stopped by a limit would need.

    The observed time, capped at the nominal limit: some solves stop well before the limit,
    even with the status time_limit, so only reaching the limit confirms a limit stop.
    """
    observed = value(row, arm, "time")
    return time_limit if observed is None else min(time_limit, observed)


def acted(row):
    """Whether the feature acted in the candidate; None when unknown."""
    v = value(row, "cand", "feat_acted")
    return None if v is None else v > 0


def pairs_of(rows, key):
    pairs = ((value(r, "base", key), value(r, "cand", key)) for r in rows)
    return [(b, c) for b, c in pairs if b is not None and c is not None]


def names_of(rows):
    return sorted(r["instance"] for r in rows)


def family(name):
    """The instance name up to the first digit, `_` or `-`; the whole name if it starts with one."""
    return re.match(r"[^\d_-]*", name).group() or name


def by_family(names):
    """{family: number of instances}, in family order."""
    counts = {}
    for name in names:
        counts[family(name)] = counts.get(family(name), 0) + 1
    return dict(sorted(counts.items()))


def family_text(counts):
    return ", ".join(f"{name} {count}" for name, count in counts.items()) or "none"


def losses_that_could_be_noise(rows, flaky, time_limit):
    """Lost completions on the flaky list or whose base time was near the limit."""
    return names_of(r for r in rows if done(r, "base") and not done(r, "cand")
                    and (r["instance"] in flaky or value(r, "base", "time") > NEAR_LIMIT_FRACTION * time_limit))


# ---------------------------------------------------------------- noise

def noise_at(noise, time_limit):
    """The noise values of one time limit. Without them: s None, r 0, empty lists, no spread.

    `spread` is the widest (p10, p90) of the time ratios on identical-search instances over
    the self-comparisons that have enough such instances; None without one.
    """
    entry = ((noise or {}).get("limits") or {}).get(f"{time_limit:g}") or {}
    spreads = [f for f in (entry.get("fairness") or {}).values() if f["instances"] >= FAIRNESS_MIN_INSTANCES]
    return {"known": bool(entry), "s": entry.get("s"), "r": entry.get("r") or 0.0,
            "flaky": set(entry.get("flaky") or ()),
            "nondeterministic": set(entry.get("nondeterministic") or ()),
            "known_wrong": set(entry.get("known_wrong") or ()),
            "spread": (min(f["p10"] for f in spreads), max(f["p90"] for f in spreads)) if spreads else None}


def band(s, size):
    """band(S) = max(0.01, 2s / sqrt(|S|)); the floor when s is unknown or S is empty."""
    return MIN_BAND if s is None or not size else max(MIN_BAND, 2 * s / math.sqrt(size))


def load_noise(path):
    return json.loads(Path(path).read_text()) if path and Path(path).exists() else None


# ---------------------------------------------------------------- run fairness

def identical_search(rows):
    """Rows where both arms ran the same search: both finished with equal nodes, equal LP
    iterations when both are known, and a base time of at least FAIRNESS_MIN_SECONDS."""
    def same(r):
        nodes, times = pairs_of([r], "nodes"), pairs_of([r], "time")
        return (done(r, "base") and done(r, "cand") and bool(nodes) and bool(times)
                and all(b == c for b, c in nodes + pairs_of([r], "lp_iterations"))
                and times[0][0] >= FAIRNESS_MIN_SECONDS)
    return [r for r in rows if same(r)]


def fairness_controls(rows, affected):
    """The rows a feature cannot have changed, which are the controls of the fairness check.

    They are the rows where the feature is known not to have acted, and the rows outside A where its
    activity is unknown and its gate seconds are zero or unknown. Known gate seconds are taken off the
    candidate time. A self-comparison has no feature: all its rows are controls, so it skips this.
    """
    controls = []
    for r in rows:
        seconds = value(r, "cand", "feat_seconds")
        if acted(r) is False or (acted(r) is None and r["instance"] not in affected and not seconds):
            if seconds and value(r, "cand", "time") is not None:
                r = {**r, "cand_time": value(r, "cand", "time") - seconds}
            controls.append(r)
    return controls


def run_options(run):
    """The options of a run's two arms, from its run.json. A fairness repeat has the same ones."""
    arms = run.get("arms") or {}
    return tuple((arms.get(arm) or {}).get("opts") or {} for arm in ("base", "cand"))


def fairness_numbers(rows):
    """The count of identical-search rows and the median, 10th and 90th percentiles of their
    candidate time over base time. The percentiles are None for fewer than two rows."""
    ratios = sorted(c / b for b, c in pairs_of(identical_search(rows), "time"))
    if len(ratios) < 2:
        return {"instances": len(ratios), "median": None, "p10": None, "p90": None}
    deciles = statistics.quantiles(ratios, n=10, method="inclusive")
    return {"instances": len(ratios), "median": statistics.median(ratios), "p10": deciles[0], "p90": deciles[8]}


def fairness(rows, time_limit, noise=None):
    """Whether the two arms of a run were timed under the same conditions.

    On identical-search instances the time ratio should be 1. The run is disturbed when the
    median lies outside FAIRNESS_MEDIAN, or when p10 or p90 lies more than FAIRNESS_MARGIN
    beyond the widest spread of the self-comparisons at this limit; without that spread only
    the median is tested. With fewer than FAIRNESS_MIN_INSTANCES instances, `disturbed` is None.
    """
    numbers = fairness_numbers(rows)
    spread = noise_at(noise, time_limit)["spread"]
    disturbed = None
    if numbers["instances"] >= FAIRNESS_MIN_INSTANCES:
        disturbed = not FAIRNESS_MEDIAN[0] <= numbers["median"] <= FAIRNESS_MEDIAN[1] or (
            spread is not None and (numbers["p10"] < spread[0] - FAIRNESS_MARGIN or numbers["p90"] > spread[1] + FAIRNESS_MARGIN))
    return {"time_limit": time_limit, **numbers, "spread": spread, "disturbed": disturbed}


def fairness_numbers_text(f):
    return f"median {f['median']:.3f}, p10 {f['p10']:.3f}, p90 {f['p90']:.3f}"


def fairness_text(f):
    """One line on a run's fairness, for the reader."""
    verdict = {True: "disturbed", False: "passes", None: "unknown"}[f["disturbed"]]
    if f["median"] is None:
        return f"{verdict}: {f['instances']} instances with an identical search, fewer than {FAIRNESS_MIN_INSTANCES}"
    if f["disturbed"] is None:
        allowed = f"fewer than {FAIRNESS_MIN_INSTANCES} instances, so nothing is blocked"
    elif f["spread"]:
        allowed = (f"median allowed {FAIRNESS_MEDIAN[0]}–{FAIRNESS_MEDIAN[1]}, p10 at least "
                   f"{f['spread'][0] - FAIRNESS_MARGIN:.3f}, p90 at most {f['spread'][1] + FAIRNESS_MARGIN:.3f}")
    else:
        allowed = (f"median allowed {FAIRNESS_MEDIAN[0]}–{FAIRNESS_MEDIAN[1]}; no self-comparison spread at this limit, "
                   "so only the median is tested")
    return (f"{verdict}: candidate over base time on {f['instances']} instances with an identical search, "
            f"{fairness_numbers_text(f)} ({allowed})")


def load_text(load):
    """The server load a run recorded in run.json, for the reader."""
    if not load or not load.get("samples"):
        return "not recorded"
    runnable = load.get("runnable") or {}
    text = (f"1-minute load average min {load['min']:.1f}, median {load['median']:.1f}, max {load['max']:.1f} "
            f"on {load['cpus']} CPUs, from {load['samples']} samples")
    if runnable:
        text += f"; runnable processes min {runnable['min']}, median {runnable['median']:g}, max {runnable['max']}"
    return text


# ---------------------------------------------------------------- progress on unfinished instances

def higher_bound_is_better(row):
    """True for minimization, False for maximization, None when unknown.

    From the objsense column, else from an incumbent on either side of a bound.
    """
    sense = row.get("objsense")
    if sense in ("min", "max"):
        return sense == "min"
    for arm in ("base", "cand"):
        obj, bnd = value(row, arm, "objective"), value(row, arm, "bound")
        if obj is not None and bnd is not None and obj != bnd:
            return obj > bnd
    return None


def material_change(row):
    """1 if the candidate's dual side is materially better, -1 worse, else 0.

    For an instance neither arm finishes, by the dual gap to the reference primal:
    material means at least 10% of the base gap and at least 0.005. The gap says
    nothing when the reference is zero or a bound has the opposite sign; material
    then means an absolute bound change of at least 0.005 max(1, |ref|). Without
    a reference, it means a bound change of at least 0.005 relative to
    max(1, |base bound|), with the direction from the objective sense. Gaining a
    bound where these rules compare bounds directly is better, losing one worse.
    """
    base, cand = value(row, "base", "bound"), value(row, "cand", "bound")
    if base == cand:
        return 0
    ref = fnum(row.get("ref_primal"))
    known = base is not None and cand is not None
    if ref is None:
        if not known:
            return 1 if base is None else -1
        if abs(cand - base) < MATERIAL_GAP * max(1.0, abs(base)):
            return 0
        higher = higher_bound_is_better(row)
        if higher is None:
            return 0
        return 1 if (cand > base) == higher else -1
    if abs(ref) <= tol(ref) or (known and (base * ref < 0 or cand * ref < 0)):
        if not known:
            return 1 if base is None else -1
        if abs(cand - base) < MATERIAL_GAP * max(1.0, abs(ref)):
            return 0
        return 1 if abs(cand - ref) < abs(base - ref) else -1
    base_gap, cand_gap = gap(base, ref), gap(cand, ref)
    if abs(cand_gap - base_gap) < max(0.1 * base_gap, MATERIAL_GAP):
        return 0
    return 1 if cand_gap < base_gap else -1


# ---------------------------------------------------------------- metrics of a population

def correctness(rows):
    """Correctness over all rows, on the arms each row has.

    A wrong result or error counts even when the other arm is missing, and it counts as
    new then, since nothing shows the base shares it. Two finished arms with objectives
    that differ beyond the tolerance cannot both be right, even when both pass `classify`
    or MINLPLib has no reference. A wrong result in either arm is listed for investigation.
    """
    cls = lambda r, arm: r.get(f"{arm}_class")
    return {
        "wrong_either": names_of(r for r in rows if "wrong" in (cls(r, "base"), cls(r, "cand"))),
        "errors": [sum(cls(r, arm) == "error" for r in rows) for arm in ("base", "cand")],
        "new_wrong": names_of(r for r in rows if cls(r, "cand") == "wrong" and cls(r, "base") != "wrong"),
        "new_errors": names_of(r for r in rows if cls(r, "cand") == "error" and cls(r, "base") != "error"),
        "disagreements": names_of(r for r in rows if done(r, "base") and done(r, "cand")
                                  and compare(value(r, "base", "objective"), value(r, "cand", "objective")) != 0),
    }


def split_gains(rows, flaky):
    """Clear gains: those that count, those on the flaky list, those where the feature is
    known not to have acted in the candidate, which it cannot take credit for."""
    names = {"counted": [], "flaky": [], "inactive": []}
    for r in rows:
        key = "flaky" if r["instance"] in flaky else "inactive" if acted(r) is False else "counted"
        names[key].append(r["instance"])
    return {k: sorted(v) for k, v in names.items()}


def split_losses(rows, flaky):
    """Clear losses: those that count and those on the flaky list. A loss counts whether or
    not the feature acted: a completion lost where it did nothing is still lost."""
    names = {"counted": [], "flaky": []}
    for r in rows:
        names["flaky" if r["instance"] in flaky else "counted"].append(r["instance"])
    return {k: sorted(v) for k, v in names.items()}


def affected_metrics(rows, time_limit, noise_values):
    """Metrics of the paired rows of A judged at this time limit."""
    shift = shift_for(time_limit)
    flaky, s = noise_values["flaky"], noise_values["s"]
    both = [r for r in rows if done(r, "base") and done(r, "cand")]
    unfinished = [r for r in rows if both_limit(r)]
    times = pairs_of(both, "time")
    pdi = pairs_of(rows, "pdi")
    changes = {r["instance"]: material_change(r) for r in unfinished}
    clear_gains = [r for r in rows if clear_gain(r, time_limit)]
    gains = split_gains(clear_gains, flaky)
    return {
        "time_limit": time_limit, "shift": shift, "instances": len(rows),
        "finished_by_both": len(both), "unfinished": len(unfinished),
        "clear_gains": gains,
        "gains_by_family": by_family(gains["counted"]),
        "gains_unknown_activity": names_of(r for r in clear_gains if r["instance"] in gains["counted"] and acted(r) is None),
        # A base stopped by a limit counts at its lower bound, so each counted gain saved at least this much.
        "gains_min_seconds": sum(max(0.0, time_at_least(r, "base", time_limit) - value(r, "cand", "time"))
                                 for r in clear_gains if r["instance"] in gains["counted"]),
        "clear_losses": split_losses([r for r in rows if clear_loss(r, time_limit)], flaky),
        # The candidate finishes where the base stopped at a limit, but not SPEEDUP times faster than
        # the limit: a longer run could show the gain.
        "unproven_gains": names_of(r for r in rows if gained(r) and not clear_gain(r, time_limit)),
        "borderline_losses": names_of(r for r in rows if late(r, "base", time_limit) and not done(r, "cand")),
        "late": names_of(r for r in rows if late(r, "base", time_limit) or late(r, "cand", time_limit)),
        "noisy_losses": losses_that_could_be_noise(rows, flaky, time_limit),
        "names": names_of(rows), "finished_names": names_of(both),
        "sgm_finished": sgm_ratio(times, shift), "band_finished": band(s, len(times)),
        "seconds_saved": sum(b - c for b, c in times),
        "node_ratio": sgm_ratio(pairs_of(both, "nodes"), 1.0),
        "lp_ratio": sgm_ratio(pairs_of(both, "lp_iterations"), 1.0),
        # As with clear gains, the better side counts only where the feature acted or may have.
        "better": names_of(r for r in unfinished if changes[r["instance"]] > 0 and acted(r) is not False),
        "better_inactive": names_of(r for r in unfinished if changes[r["instance"]] > 0 and acted(r) is False),
        "worse": sorted(n for n, c in changes.items() if c < 0),
        "worse_allowance": math.ceil(noise_values["r"] * len(unfinished)),
        "pdi_ratio": sgm_ratio(pdi, 1.0), "pdi_instances": len(pdi), "pdi_band": band(s, len(pdi)),
    }


def outside_metrics(rows, time_limit, noise_values, idle=()):
    """Metrics of the paired rows outside A at this time limit.

    `idle` holds the A rows where the feature is known not to have acted. They must be
    identical too, so they join the identity check and nothing else.
    """
    shift = shift_for(time_limit)
    both = [r for r in rows if done(r, "base") and done(r, "cand")]
    times = pairs_of(both, "time")
    identity = both + [r for r in idle if done(r, "base") and done(r, "cand")]
    all_times = [tuple(value(r, arm, "time") if done(r, arm) else time_limit for arm in ("base", "cand")) for r in rows]
    differs = [r["instance"] for r in identity
               if any(b != c for b, c in (pairs_of([r], "nodes") + pairs_of([r], "lp_iterations")))]
    exempt = noise_values["nondeterministic"]
    changes = [(r["instance"], material_change(r)) for r in rows if both_limit(r)]
    gate = [(value(r, "cand", "feat_seconds"), value(r, "cand", "time") or 0.0) for r in rows
            if value(r, "cand", "feat_seconds") is not None]
    seconds = [v for v, _ in gate]
    total = sum(v for v in (value(r, "cand", "time") for r in rows) if v is not None)
    fraction = sum(seconds) / total if seconds and total else None
    covered = bool(gate) and len(rows) - len(gate) <= max(GATE_MISSING_SHARE * len(rows), GATE_MISSING_ROWS)
    # How close the gate is to the small-cost limits, as a multiple of the tighter one.
    instance_use = max((v / max(GATE_INSTANCE_SHARE * t, GATE_SECONDS) for v, t in gate), default=None)
    cost_use = max(instance_use, (fraction or 0.0) / GATE_FRACTION) if covered else None
    ratios = {r["instance"]: (c + shift) / (b + shift) for r, (b, c) in zip(rows, all_times)}
    slowed = sorted((n for n, ratio in ratios.items() if ratio > 1), key=lambda n: (-ratios[n], n))[:SLOWED_INSTANCES]
    return {
        "time_limit": time_limit, "instances": len(rows), "finished_by_both": len(both),
        "identity_compared": len(pairs_of(identity, "nodes")),
        "identity_basis": "nodes and LP iterations" if pairs_of(identity, "lp_iterations") else "nodes",
        "identity_differs": sorted(n for n in differs if n not in exempt),
        "identity_exempt": sorted(n for n in differs if n in exempt),
        "sgm_all": sgm_ratio(all_times, shift), "sgm_finished": sgm_ratio(times, shift),
        "band_finished": band(noise_values["s"], len(times)),
        "clear_gains": split_gains([r for r in rows if clear_gain(r, time_limit)], noise_values["flaky"])["counted"],
        "clear_losses": names_of(r for r in rows if clear_loss(r, time_limit) and r["instance"] not in noise_values["flaky"]),
        "better": sorted(n for n, c in changes if c > 0), "worse": sorted(n for n, c in changes if c < 0),
        "worse_allowance": math.ceil(noise_values["r"] * len(changes)), "slowed": slowed,
        "gate_rows": len(gate),
        "gate_max_seconds": max(seconds) if seconds else None,
        "gate_total_seconds": sum(seconds) if seconds else None,
        "gate_fraction": fraction, "cost_use": cost_use,
        "small_cost": None if cost_use is None else cost_use <= 1,
        "noisy_losses": losses_that_could_be_noise(rows, noise_values["flaky"], time_limit),
    }


# ---------------------------------------------------------------- triage of a 60 s run

def triage(rows, time_limit, reference_rows=None):
    """Class each A instance, for the reader. The next action says what to run.

    promising: an arm finished after 11/12 of the limit; or both arms time out, the
    feature acted or its activity is unknown, and the dual side improved materially.
    final: other instances with a finished or failed arm. never-acted: both time out
    and the feature is known not to have acted. no-movement: the other cases.
    `reference_rows` is a 600 s self-comparison of the baseline.
    """
    def class_of(r):
        if late(r, "base", time_limit) or late(r, "cand", time_limit):
            return "promising"
        if not both_limit(r):
            return "final"
        if acted(r) is False:
            return "never-acted"
        return "promising" if material_change(r) > 0 else "no-movement"

    classes = {r["instance"]: class_of(r) for r in rows}
    solved_by_reference = {r["instance"] for r in reference_rows or () if is_paired(r) and done(r, "base")}
    reference_reach = names_of(r for r in rows if both_limit(r) and acted(r) and r["instance"] in solved_by_reference)
    return {"classes": dict(sorted(classes.items())), "reference_reach": reference_reach}


# ---------------------------------------------------------------- the recommendation

def within(ratio, limit):
    return ratio is None or ratio <= limit


def next_action(must, triggers, long_names, repeat_names):
    """"decide now", "investigate: <reasons> [-> step N] | ..." or "decide with reconsider note".

    `must` holds reasons that always need investigating. `triggers` holds (reason, step,
    instances). Step 2 or 3 is done when all its instances have a run above 60 s, step 4
    when they all have a repeat run. With nothing left to run, the data stay mixed for good.
    Returns the action and {step: the instances to run}.
    """
    finished = {2: long_names, 3: long_names, 4: repeat_names}
    reasons_of, instances_of = {}, {}
    for reason, step, instances in triggers:
        if step in finished and set(instances) <= finished[step]:
            continue
        reasons_of.setdefault(step, []).append(reason)
        instances_of.setdefault(step, set()).update(instances)
    parts = list(must) + [f"{'; '.join(reasons_of[step])} -> step {step}" for step in sorted(reasons_of)]
    steps = {step: sorted(names) for step, names in sorted(instances_of.items())}
    if parts:
        return "investigate: " + " | ".join(parts), steps
    return ("decide with reconsider note" if triggers else "decide now"), steps


def listed(names, limit=5):
    """Names for a one-line reason: the first few and how many more."""
    names = list(names)
    return ", ".join(names[:limit]) + (f" and {len(names) - limit} more" if len(names) > limit else "")


def split_same_limit(rows_of_runs):
    """Which runs at one time limit form the measurement and which are repeats, as two lists of indices.

    The largest run comes first, so a smaller run never replaces `full`. A later run joins the
    measurement when it shares no instance with it, as steps 2 and 3 do; otherwise it is a repeat.
    """
    merged, repeats, seen = [], [], set()
    for i in sorted(range(len(rows_of_runs)), key=lambda i: -len(rows_of_runs[i])):
        names = {r["instance"] for r in rows_of_runs[i]}
        if names & seen:
            repeats.append(i)
        else:
            merged.append(i)
            seen |= names
    return merged, repeats


def choose_measurement(runs, options, affected, noise):
    """The fairness of every run, and which runs form the measurement at each limit.

    `runs` is a list of (rows, time_limit), `options` the options of each run, and `affected` the
    instance names of A. Runs at one limit combine as `split_same_limit` says. A repeat with the same
    instances and the same options as a measured run, so the same seed, is a fairness repeat. When the
    measured run is disturbed, its first fairness repeat that is not disturbed takes its place.

    Returns the fairness entries, one per run with its index `run`, `measured` and `kind`
    ("measurement", "fairness repeat" or "repeat"), and the entries of measured runs that are
    disturbed with a fairness repeat that is disturbed too.
    """
    fair = [{"run": i, **fairness(fairness_controls(rows, affected), tl, noise)} for i, (rows, tl) in enumerate(runs)]
    kinds, both = ["repeat"] * len(runs), []
    for tl in sorted({tl for _, tl in runs}):
        indices = [i for i, (_, limit) in enumerate(runs) if limit == tl]
        merged, repeats = split_same_limit([runs[i][0] for i in indices])
        instances = {i: {r["instance"] for r in runs[i][0]} for i in indices}
        for original in (indices[j] for j in merged):
            twins = [indices[k] for k in repeats
                     if instances[indices[k]] == instances[original] and options[indices[k]] == options[original]]
            group = [original] + twins
            # Replace a disturbed original only by a repeat known to pass; an unknown one proves nothing.
            chosen = original if fair[original]["disturbed"] is not True else \
                next((i for i in twins if fair[i]["disturbed"] is False), original)
            for i in group:
                kinds[i] = "measurement" if i == chosen else "fairness repeat"
            if twins and all(fair[i]["disturbed"] for i in group):
                both.append(fair[original])
    for f in fair:
        f["kind"], f["measured"] = kinds[f["run"]], kinds[f["run"]] == "measurement"
    return fair, both


def repeat_summary(rows, measured, time_limit, noise_values):
    """A repeat run, reported apart from the measurement: its own numbers and where its classes differ."""
    rows = [r for r in rows if is_paired(r)]
    first = {r["instance"]: r for r in measured}
    m = affected_metrics(rows, time_limit, noise_values)
    changed = names_of(r for r in rows if r["instance"] in first
                       and any(r[f"{arm}_class"] != first[r["instance"]][f"{arm}_class"] for arm in ("base", "cand")))
    return {"time_limit": time_limit, "instances": len(rows), "class_changes": changed,
            "clear_gains": m["clear_gains"]["counted"], "clear_losses": m["clear_losses"]["counted"],
            "sgm_finished": m["sgm_finished"], "seconds_saved": m["seconds_saved"]}


def recommend(runs, affected, feature_class, noise=None, deterministic=False, reference_rows=None, feature=None):
    """The recommended outcome and next action from one or more runs of one feature.

    An agent reads this and makes the decision. `runs` is a list of (rows, time_limit) or
    (rows, time_limit, options), where options are those of `run_options`. Runs at one limit combine
    as `choose_measurement` says. For each limit the outside-A metrics come
    from its own rows, an A instance counts only at the longest limit it ran, and correctness
    covers every run, repeats too. Cost comes from the limit with the most instances, the
    `full` run. A harm or safety condition on an empty or unknown population passes, with a
    note; a benefit condition on one fails. `feature` is the name the runs declared for the
    feature's markers or plugin.
    """
    options = [run[2] if len(run) > 2 else None for run in runs]
    runs = [(run[0], run[1]) for run in runs]
    in_a = ({r["instance"] for rows, _ in runs for r in rows} if feature_class == "B" else set(affected))
    fair, both_disturbed = choose_measurement(runs, options, in_a, noise)
    measurements, repeat_runs = {}, []
    for f in fair:
        rows, tl = runs[f["run"]]
        if f["measured"]:
            measurements.setdefault(tl, []).extend(rows)
        else:
            repeat_runs.append((rows, tl, f["kind"]))
    measurements = dict(sorted(measurements.items()))
    measured_fair = [f for f in fair if f["measured"]]
    # A disturbed measured run with a disturbed fairness repeat stays; without a repeat it must be repeated.
    disturbed = [f for f in measured_fair if f["disturbed"] and f not in both_disturbed]
    paired = {tl: [r for r in rows if is_paired(r)] for tl, rows in measurements.items()}
    unpaired = sorted({r["instance"] for rows in measurements.values() for r in rows if not is_paired(r)})
    long_names = {r["instance"] for tl, rows in paired.items() if tl > 60 for r in rows}
    # Only repeats with other options, such as another seed, end step 4.
    repeat_names = {r["instance"] for rows, _, kind in repeat_runs if kind == "repeat" for r in rows if is_paired(r)}
    all_names = {r["instance"] for rows in paired.values() for r in rows}
    names = all_names if feature_class == "B" else set(affected)
    judged, remaining = {}, set(names)
    for tl in sorted(paired, reverse=True):
        judged[tl] = [r for r in paired[tl] if r["instance"] in remaining]
        remaining -= {r["instance"] for r in judged[tl]}
    noise_by_limit = {tl: noise_at(noise, tl) for tl in paired}
    A = {tl: affected_metrics(judged[tl], tl, noise_by_limit[tl]) for tl in paired if judged[tl]}
    pdi_pairs = pairs_of([r for rows in judged.values() for r in rows], "pdi")
    # The mean shifted log ratio has variance sum(n_t * s_t**2) / N**2.
    # Unknown s contributes zero, as in band(); apply the 1% floor once overall.
    pdi_variance = sum(m["pdi_instances"] * (noise_by_limit[tl]["s"] or 0.0) ** 2 for tl, m in A.items())
    pdi = {"ratio": sgm_ratio(pdi_pairs, 1.0), "instances": len(pdi_pairs),
           "band": max(MIN_BAND, 2 * math.sqrt(pdi_variance) / len(pdi_pairs)) if pdi_pairs else MIN_BAND}
    outside = {tl: outside_metrics([r for r in paired[tl] if r["instance"] not in names], tl, noise_by_limit[tl],
                                   [r for r in paired[tl] if r["instance"] in names and acted(r) is False])
               for tl in paired}
    full = {tl: outside_metrics(paired[tl], tl, noise_by_limit[tl]) for tl in paired}
    # On all rows, not only the paired ones: a wrong result stays known when the other arm is missing.
    checks = [correctness(rows) for rows, _ in runs]
    problems = {key: sorted({n for check in checks for n in check[key]})
                for key in ("new_wrong", "new_errors", "disagreements", "wrong_either")}
    problems["errors"] = [sum(check["errors"][i] for check in checks) for i in (0, 1)]
    # A wrong result in both arms on an instance the baseline's self-comparison also gets wrong belongs
    # to the baseline, if the arms agree on it. Noise values apply only at their own limit.
    def arms_agree(r):
        return all(compare(value(r, "base", key), value(r, "cand", key)) == 0 for key in ("objective", "bound"))

    def primal_fail_exempt(r):
        return r.get("cand_primal_tier") != "fail" or r.get("base_primal_tier") == "fail"

    unexplained = {r["instance"] for rows, tl in runs for r in rows if "wrong" in (r.get("base_class"), r.get("cand_class"))
                   and not (wrong_in_both(r) and arms_agree(r) and primal_fail_exempt(r)
                            and r["instance"] in noise_at(noise, tl)["known_wrong"])}
    problems["wrong_known"] = sorted(set(problems["wrong_either"]) - unexplained)
    problems["wrong_unexplained"] = sorted(unexplained)

    reasons, notes, flags = [], [], []
    if disturbed:
        flags.append("the recommendation rests on a disturbed run: repeat it before deciding")
    if both_disturbed:
        flags.append("a run and its fairness repeat are both disturbed: decide using both, with a reconsider note")
    for f in measured_fair:
        if f["disturbed"] is None:
            notes.append(f"run fairness at {f['time_limit']:g} s is unknown: {f['instances']} instances with an "
                         f"identical search, fewer than {FAIRNESS_MIN_INSTANCES}")
    if unpaired:
        notes.append(f"{len(unpaired)} unpaired instances are left out of every metric: {', '.join(unpaired)}")
    if remaining:
        notes.append(f"{len(remaining)} instances of A have no paired result in these runs: {', '.join(sorted(remaining))}")
    for tl in paired:
        if not noise_by_limit[tl]["known"]:
            notes.append(f"no noise data at {tl:g} s: band floor {MIN_BAND}, no flaky list, no identity exemptions")

    total = lambda key, sub: sum(len(m[key][sub]) for m in A.values())
    gains, losses = total("clear_gains", "counted"), total("clear_losses", "counted")
    better = sum(len(m["better"]) for m in A.values())
    worse = sum(len(m["worse"]) for m in A.values())
    repeats = [{"kind": kind, **repeat_summary(rows, paired[tl], tl, noise_by_limit[tl])} for rows, tl, kind in repeat_runs]
    allowance = sum(m["worse_allowance"] for m in A.values())
    cost_limit = max(paired, key=lambda tl: (len(paired[tl]), tl))
    cost = {"limit": cost_limit,
            "small": outside[cost_limit]["small_cost"], "use": outside[cost_limit]["cost_use"],
            "gate_rows": outside[cost_limit]["gate_rows"], "outside_rows": outside[cost_limit]["instances"],
            "outside_slowdown": outside[cost_limit]["sgm_all"], "full_ratio": full[cost_limit]["sgm_all"]}

    wrong = []  # correctness reasons, which come before everything, a disturbed run too
    must = []  # other reasons that need investigating whatever else the data say
    no_result = sorted({r["instance"] for rows, _ in runs for r in rows if done(r, "base") and not has_result(r, "cand")})
    if no_result:
        must.append(f"the base finished and the candidate has no result: {listed(no_result)}")

    def result(recommended, safe=None, no_harm=None, benefit=None, met=(), hidden_harm=None, triggers=(), close=False):
        action, steps = next_action(wrong + must, triggers, long_names, repeat_names)
        if disturbed:
            several = len(disturbed) > 1
            repeat = "repeat the run: disturbed (" + "; ".join(
                (f"{f['time_limit']:g} s run: " if several else "") + fairness_numbers_text(f) for f in disturbed) + ")"
            action, steps = (f"investigate: {' | '.join(wrong)}, then {repeat}" if wrong else repeat), {}
        elif both_disturbed:
            reconsider = "decide with reconsider note (both runs disturbed)"
            action, steps = (f"investigate: {' | '.join(wrong)}, then {reconsider}" if wrong else reconsider), {}
        triage_runs = {f"{tl:g}": triage([r for r in paired[tl] if r["instance"] in names], tl, reference_rows)
                       for tl in paired if tl <= 60}
        return {"recommended": recommended, "next_action": action, "close_call": close, "class": feature_class,
                "safe": safe, "no_harm": no_harm, "benefit": benefit, "benefit_routes": list(met),
                "hidden_harm": hidden_harm, "pdi": pdi, "step_instances": steps, "repeats": repeats,
                "reasons": reasons, "notes": notes, "flags": flags,
                "correctness": problems, "unpaired": unpaired, "cost": cost,
                "totals": {"clear_gains": gains, "clear_losses": losses, "better": better, "worse": worse},
                "affected": {f"{tl:g}": m for tl, m in A.items()},
                "outside": {f"{tl:g}": m for tl, m in outside.items()},
                "full": {f"{tl:g}": m for tl, m in full.items()},
                "triage": triage_runs, "fairness": fair}

    if problems["wrong_known"]:
        notes.append(f"wrong in both arms, as in the baseline's self-comparison: {', '.join(problems['wrong_known'])}")
    if problems["wrong_unexplained"]:
        notes.append(f"wrong results in either arm, to investigate: {', '.join(problems['wrong_unexplained'])}")
        wrong.append(f"wrong results in either arm: {listed(problems['wrong_unexplained'])}")
    for key, label in (("new_wrong", "new wrong results"), ("new_errors", "new errors"),
                       ("disagreements", "arms finish with different objectives")):
        if problems[key]:
            reasons.append(f"{label}: {', '.join(problems[key])}")
            wrong.append(f"{label}: {listed(problems[key])}")
    if reasons:
        return result("fail-correctness")

    if not names:
        notes.append("no run needed: A is empty, so fix the gate or A")
        return result("not-merged")
    activity = [acted(r) for rows in judged.values() for r in rows]
    if activity and all(a is False for a in activity):
        notes.append("fix the gate or A: the feature acted on no A instance")
        return result("not-merged")
    if any(a is None for a in activity):
        notes.append("activity is unknown on some A instances: their gains count, but identity "
                     "is not checked on them, so a gate leak there would go unseen")

    # Safe
    safe = True
    for tl, m in outside.items():
        at = f"at {tl:g} s"
        if not m["instances"]:
            notes.append(f"no instances outside A {at}: the outside-A conditions on them pass")
        if deterministic:
            if m["identity_differs"]:
                safe = False
                reasons.append(f"identity fails {at} on {m['identity_basis']}, outside A or where the feature did not "
                               f"act: {', '.join(m['identity_differs'])}")
                must.append(f"Safe failed, identity {at}: {listed(m['identity_differs'])}")
            elif m["identity_compared"]:
                notes.append(f"identity {at} checked on {m['identity_basis']}")
            else:
                notes.append(f"identity {at} has no instance to compare: it passes")
        if m["clear_losses"]:
            safe = False
            reasons.append(f"clear loss outside A {at}: {', '.join(m['clear_losses'])}")
            must.append(f"Safe failed, clear loss outside A {at}: {listed(m['clear_losses'])}")
    measured = any(value(r, arm, "feat_seconds") is not None for rows, _ in runs for r in rows for arm in ("base", "cand"))
    if feature and not measured:
        message = f"no solve matched the feature name {feature!r}, so the gate and activity are unmeasured"
        if feature_class == "G":
            safe = False
            reasons.append(f"{message}; name its SCIP plugin or marker")
            must.append(f"Safe failed: {message}")
        else:
            notes.append(message)

    # No harm on A
    no_harm = True
    if not A:
        notes.append("no judged A instance: the harm conditions pass and no benefit is possible")
    for tl, m in A.items():
        at = f"at {tl:g} s"
        if m["sgm_finished"] is None:
            notes.append(f"no finished-by-both A instance {at}: the SGM harm condition passes")
        elif m["sgm_finished"] > 1 + m["band_finished"]:
            no_harm = False
            reasons.append(f"finished-by-both SGM on A {at} is {m['sgm_finished']:.3f}, above 1 + {m['band_finished']:.3f}")
    if feature_class == "B":
        if losses > gains / 3:
            no_harm = False
            reasons.append(f"{losses} clear losses against {gains} clear gains")
    elif losses:
        no_harm = False
        names_lost = sorted(n for m in A.values() for n in m["clear_losses"]["counted"])
        reasons.append(f"clear losses on A: {', '.join(names_lost)}")

    # A benefit on any route. Hidden harm rules out `on`, not the benefit.
    def saved_goal(tl):
        return SECONDS_SAVED_GOAL if tl <= 60 else SECONDS_SAVED_GOAL_LONG

    speed = any(m["sgm_finished"] is not None and m["sgm_finished"] <= 1 - m["band_finished"]
                and m["seconds_saved"] >= saved_goal(tl) for tl, m in A.items())
    if pdi["ratio"] is None and better >= 3:
        notes.append("primal-dual integral unknown: the progress route uses the material counts only")
    expected = sum(math.ceil(noise_by_limit[tl]["r"] * m["unfinished"]) for tl, m in A.items())
    if better >= 3 and better <= expected:
        notes.append(f"the {better} materially better instances are within noise: self-comparisons give "
                     f"about {expected} material changes among this many unfinished instances")
    routes = {"clear gains": gains - losses >= 3 if feature_class == "B" else gains >= 1, "speed": speed,
              "progress": better >= 3 and better > expected and within(pdi["ratio"], PDI_GOAL)}
    route_met = any(routes.values())
    hidden_harm = worse > max(better / 3, allowance)
    harmed = sorted(n for m in A.values() for n in m["worse"])
    if hidden_harm:
        reasons.append(f"{worse} materially worse unfinished instances against {better} better (noise allows {allowance})")
    if not within(pdi["ratio"], 1 + pdi["band"]):
        hidden_harm = True
        harmed = sorted(set(harmed) | {n for m in A.values() for n in m["names"]})
        reasons.append(f"primal-dual integral ratio on all of A is {pdi['ratio']:.3f}, above 1 + {pdi['band']:.3f}")
    benefit = route_met
    if route_met:
        notes.append("benefit routes met: " + ", ".join(k for k, v in routes.items() if v))
    else:
        reasons.append("no benefit route met")

    # Cost
    small, slowdown, full_ratio = cost["small"], cost["outside_slowdown"], cost["full_ratio"]
    slowdown_text = "unknown" if slowdown is None else f"{slowdown:.3f}"
    full_text = "unknown" if full_ratio is None else f"{full_ratio:.3f}"
    slowdown_ok = within(slowdown, OUTSIDE_SLOWDOWN_LIMIT)
    if small is None:
        cost_ok = slowdown_ok  # gate seconds unknown: the slowdown stands in for them
        if cost["outside_rows"]:
            notes.append(f"gate seconds outside A are known on {cost['gate_rows']} of {cost['outside_rows']} instances, too few: "
                         f"cost is judged by the outside slowdown {slowdown_text}")
    elif small:
        cost_ok = within(slowdown, OUTSIDE_SLOWDOWN_CLOSE[1])  # a cheap gate does not explain a large slowdown
    else:
        cost_ok = full_ratio is not None and full_ratio < 1 and slowdown_ok
    if not cost_ok:
        reasons.append(f"cost: small cost {'no' if small is False else 'unknown'}, outside slowdown {slowdown_text}, "
                       f"full ratio {full_text}")

    # The recommended outcome
    if not benefit:
        recommended = "not-merged"
    elif safe and no_harm and not hidden_harm and cost_ok:
        recommended = "on"
        if small is False:
            notes.append(f"on with cost: gate {share_text(outside[cost_limit]['gate_fraction'])} of solve time outside A, "
                         f"at most {outside[cost_limit]['gate_max_seconds']:.3f} s on an instance, "
                         f"outside slowdown {slowdown_text}, full ratio {full_text}")
    else:
        recommended = "off"
    if benefit and not safe:
        flags.append("the safety failure must be investigated before merging: "
                     + "; ".join(r for r in reasons if r.startswith(("identity", "clear loss outside", "no solve matched"))))

    # The next action. Each trigger's answer could change the recommendation.
    close, other = [], []
    time_benefit = routes["clear gains"] or speed
    noise_step = 4 if deterministic else 2
    for tl, m in A.items():
        at = f"at {tl:g} s"
        sgm = m["sgm_finished"]
        if not benefit and sgm is not None and 1 - m["band_finished"] < sgm < 1 \
                and m["seconds_saved"] >= saved_goal(tl) / CLOSE_FACTOR:
            close.append((f"speed SGM {sgm:.3f} is within the band of its limit {1 - m['band_finished']:.3f} {at}",
                           2, m["finished_names"]))
        if m["better"] and recommended != "on":
            other.append((f"materially better where it acted {at}: {listed(m['better'])}", 2, m["better"]))
        low = [ratio for ratio in (m["node_ratio"], m["lp_ratio"]) if ratio is not None and ratio <= NODE_RATIO_SIGNAL]
        if low and not time_benefit:
            other.append((f"node or LP-iteration ratio {min(low):.3f} with no time benefit {at}", 2, m["finished_names"]))
        if m["late"] and recommended != "on":
            other.append((f"finished after 11/12 of the limit {at}: {listed(m['late'])}", 2, m["late"]))
        if m["unproven_gains"] and recommended != "on":
            other.append((f"finished where the base stopped at the limit, but not a clear gain {at}: "
                          f"{listed(m['unproven_gains'])}", 2, m["unproven_gains"]))
    if better == max(3, expected + 1) and not time_benefit:
        close.append((f"{better} materially better instances, exactly the number the progress route needs", 2,
                      sorted(n for m in A.values() for n in m["better"])))
    if benefit:
        out = outside[cost_limit]
        use = cost["use"]
        if hidden_harm:
            close.append((f"hidden harm rules out on: {listed(harmed)}", 2, harmed))
        if use is not None and 1 / CLOSE_FACTOR <= use <= CLOSE_FACTOR:
            close.append((f"gate cost at {use:.2f} times a small-cost limit", 1, ()))
        if slowdown is not None and OUTSIDE_SLOWDOWN_CLOSE[0] <= slowdown and (slowdown <= OUTSIDE_SLOWDOWN_CLOSE[1] or not cost_ok):
            close.append((f"outside slowdown {slowdown:.3f} against its limit {OUTSIDE_SLOWDOWN_LIMIT}", 3, out["slowed"]))
        if small is False and not cost_ok:
            close.append((f"cost above the small limits rules out on: full ratio {full_text}", 1, ()))
        elif small is False and routes["clear gains"]:
            other.append(("clear gains, but the cost is above the small limits", 1, ()))
        if len(out["worse"]) > out["worse_allowance"]:
            close.append((f"{len(out['worse'])} materially worse outside A, noise allows {out['worse_allowance']}: "
                          f"{listed(out['worse'])}", 3, out["worse"]))
        unknown = sorted(n for m in A.values() for n in m["gains_unknown_activity"])
        if routes["clear gains"] and gains == 1 and unknown and len(names) >= LARGE_AFFECTED:
            close.append((f"one clear gain of unknown activity on {len(names)} instances: {unknown[0]}", noise_step, unknown))
        for tl in paired:
            at = f"at {tl:g} s"
            if tl in A and A[tl]["noisy_losses"]:
                other.append((f"losses on A that could be noise {at}: {listed(A[tl]['noisy_losses'])}",
                              noise_step, A[tl]["noisy_losses"]))
            if outside[tl]["noisy_losses"]:
                other.append((f"losses outside A that could be noise {at}: {listed(outside[tl]['noisy_losses'])}",
                              4 if deterministic else 3, outside[tl]["noisy_losses"]))
    return result(recommended, safe, no_harm, benefit, [k for k, v in routes.items() if v], hidden_harm, close + other, bool(close))


# ---------------------------------------------------------------- report sections

def ratio_text(v):
    return "unknown" if v is None else f"{v:.3f}"


def share_text(v):
    return "unknown" if v is None else f"{v:.4%}"


def completions_text(c):
    return f"{len(c['counted'])} ({', '.join(c['counted']) or 'none'})" + "".join(
        f"; {label}: {', '.join(c[key])}" for key, label in (("flaky", "flaky, not counted"), ("inactive", "feature did not act, not counted"))
        if c.get(key))


def affected_lines(m):
    return [
        f"- {m['instances']} instances at {m['time_limit']:g} s (shift {m['shift']:g} s): {m['finished_by_both']} finished by both, "
        f"{m['unfinished']} unfinished by both",
        f"- Clear gains: {completions_text(m['clear_gains'])}",
        f"- Clear gains by family: {family_text(m['gains_by_family'])}; seconds saved on them: at least {m['gains_min_seconds']:.1f}",
        f"- Clear losses: {completions_text(m['clear_losses'])}",
        f"- Finished by the candidate where the base stopped at the limit, not a clear gain: "
        f"{', '.join(m['unproven_gains']) or 'none'}",
        f"- Lost after the base finished after 11/12 of the limit, not counted: {', '.join(m['borderline_losses']) or 'none'}",
        f"- Finished by both: SGM ratio {ratio_text(m['sgm_finished'])} (band {m['band_finished']:.3f}), "
        f"nodes {ratio_text(m['node_ratio'])}, LP iterations {ratio_text(m['lp_ratio'])}, "
        f"seconds saved {m['seconds_saved']:.1f}",
        f"- Unfinished by both: materially better {len(m['better'])} ({', '.join(m['better']) or 'none'}), "
        f"materially worse {len(m['worse'])} ({', '.join(m['worse']) or 'none'}); "
        f"better where the feature did not act, not counted: {', '.join(m['better_inactive']) or 'none'}",
        f"- Primal-dual integral ratio: {ratio_text(m['pdi_ratio'])} on {m['pdi_instances']} instances",
    ]


def outside_lines(m, deterministic):
    gate = "unknown" if m["gate_max_seconds"] is None else (
        f"at most {m['gate_max_seconds']:.3f} s on an instance, {m['gate_total_seconds']:.3f} s in total, "
        f"{share_text(m['gate_fraction'])} of solve time; known on {m['gate_rows']} of {m['instances']} instances; "
        f"small cost: {'unknown' if m['small_cost'] is None else 'yes' if m['small_cost'] else 'no'}")
    use = "" if deterministic else " (reported only: this solver's runs are not deterministic)"
    return [
        f"- {m['instances']} instances at {m['time_limit']:g} s, {m['finished_by_both']} finished by both",
        f"- Identity on {m['identity_basis']}{use}: {len(m['identity_differs'])} of {m['identity_compared']} differ"
        f" ({', '.join(m['identity_differs'][:20]) or 'none'}); exempt as nondeterministic {len(m['identity_exempt'])}",
        f"- Outside slowdown (SGM ratio on all instances, unfinished at the limit): {ratio_text(m['sgm_all'])}; "
        f"finished by both {ratio_text(m['sgm_finished'])} "
        f"(band {m['band_finished']:.3f})",
        f"- Clear losses: {', '.join(m['clear_losses']) or 'none'}",
        f"- Gate overhead: {gate}",
    ]


def affected_sections(rows, affected, time_limit, solver, noise=None):
    """The "Affected set A" and "Outside A" sections of a run's report."""
    paired = [r for r in rows if is_paired(r)]
    names = set(affected)
    values = noise_at(noise, time_limit)
    lines = ["### Affected set A\n"]
    lines += affected_lines(affected_metrics([r for r in paired if r["instance"] in names], time_limit, values))
    absent = sorted(names - {r["instance"] for r in paired})
    if absent:
        lines.append(f"- Without a paired result in this run: {', '.join(absent)}")
    lines.append("\n### Outside A\n")
    lines += outside_lines(outside_metrics([r for r in paired if r["instance"] not in names], time_limit, values,
                                           [r for r in paired if r["instance"] in names and acted(r) is False]),
                           solver == "scip")
    return lines
