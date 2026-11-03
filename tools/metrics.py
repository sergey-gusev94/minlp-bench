"""Metrics and the recommendation for comparing the two arms of a run.

bench.py (report), tools/decide.py, tools/noise.py, tools/recount.py and
tools/tables.py all compute through this module, which uses only the standard
library. A row is one instances.csv row, as a dict of columns. Old files lack
some columns; a missing column reads as None, which means unknown.

Metrics are computed per time limit and never mixed. An instance of the affected
set A is judged at the longest limit it ran.
"""
import csv
import io
import json
import math
import re
from pathlib import Path

ATOL, RTOL = 1e-6, 1e-4  # the check tolerance for objective values and bounds
FINISHED = ("solved", "unverified")
CLEAR_FRACTION = 11 / 12  # of the time limit
MIN_BAND = 0.01
MATERIAL_GAP = 0.005

# Judgement calls of the recommendation, kept here and nowhere else.
# Small cost: total gate seconds as a share of total solve time outside A, and on any one
# instance outside A the larger of a share of its solve time and a number of seconds.
GATE_FRACTION, GATE_INSTANCE_SHARE, GATE_SECONDS = 0.001, 0.05, 0.1
# Speed benefit: total seconds saved on instances both arms finish, up to 60 s and above.
SECONDS_SAVED_GOAL, SECONDS_SAVED_GOAL_LONG = 1.0, 10.0
PDI_GOAL = 0.95  # progress benefit: largest primal-dual integral ratio
OUTSIDE_SLOWDOWN_LIMIT = 1.05  # above the small-cost limits: largest outside slowdown for `on`
# Close calls: outside slowdown in this range, cost within this factor of a small-cost limit.
OUTSIDE_SLOWDOWN_CLOSE = (1.04, 1.06)
CLOSE_FACTOR = 1.5
NODE_RATIO_SIGNAL = 0.8  # a node or LP-iteration ratio this low, with no time benefit, is worth a look
NEAR_LIMIT_FRACTION = 5 / 6  # a clear loss whose base time is above this share of the limit could be noise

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


def latest_decisions(ledger_text, outcomes):
    """The latest ledger row per (solver, feature), kept if its outcome is in `outcomes`.

    A later row replaces the earlier decision whatever it says, so a feature whose latest
    row is, for example, not-merged has no current decision.
    """
    latest = {}
    for row in csv.DictReader(io.StringIO(ledger_text)):
        if row["kind"] == "feature":
            latest[row["solver"], row["name"]] = row
    return [row for row in latest.values() if row["outcome"] in outcomes]


def read_list(text):
    """Instance names from a list file: one per line, # starts a comment."""
    names = (line.split("#")[0].strip() for line in text.splitlines())
    return [n for n in names if n]


def value(row, arm, key):
    return fnum(row.get(f"{arm}_{key}"))


def is_paired(row):
    return all(row.get(f"{arm}_class") not in (None, "", "missing") for arm in ("base", "cand"))


def done(row, arm):
    return row.get(f"{arm}_class") in FINISHED


def clear(row, arm, time_limit):
    return done(row, arm) and value(row, arm, "time") <= CLEAR_FRACTION * time_limit


def late(row, arm, time_limit):
    return done(row, arm) and value(row, arm, "time") > CLEAR_FRACTION * time_limit


def both_limit(row):
    return row["base_class"] == "limit" and row["cand_class"] == "limit"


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
    """The noise values of one time limit. Without them: s None, r 0, empty lists."""
    entry = ((noise or {}).get("limits") or {}).get(f"{time_limit:g}") or {}
    return {"known": bool(entry), "s": entry.get("s"), "r": entry.get("r") or 0.0,
            "flaky": set(entry.get("flaky") or ()),
            "nondeterministic": set(entry.get("nondeterministic") or ())}


def band(s, size):
    """band(S) = max(0.01, 2s / sqrt(|S|)); the floor when s is unknown or S is empty."""
    return MIN_BAND if s is None or not size else max(MIN_BAND, 2 * s / math.sqrt(size))


def load_noise(path):
    return json.loads(Path(path).read_text()) if path and Path(path).exists() else None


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
    gained = [r for r in rows if clear(r, "cand", time_limit) and not done(r, "base")]
    gains = split_gains(gained, flaky)
    return {
        "time_limit": time_limit, "shift": shift, "instances": len(rows),
        "finished_by_both": len(both), "unfinished": len(unfinished),
        "clear_gains": gains,
        "gains_by_family": by_family(gains["counted"]),
        # The base was stopped at the limit, so each counted gain saved at least this much.
        "gains_min_seconds": sum(time_limit - value(r, "cand", "time") for r in gained if r["instance"] in gains["counted"]),
        "clear_losses": split_losses([r for r in rows if clear(r, "base", time_limit) and not done(r, "cand")], flaky),
        "borderline_gains": names_of(r for r in rows if late(r, "cand", time_limit) and not done(r, "base")),
        "borderline_losses": names_of(r for r in rows if late(r, "base", time_limit) and not done(r, "cand")),
        "late": names_of(r for r in rows if late(r, "base", time_limit) or late(r, "cand", time_limit)),
        "noisy_losses": losses_that_could_be_noise(rows, flaky, time_limit),
        "sgm_finished": sgm_ratio(times, shift), "band_finished": band(s, len(times)),
        "seconds_saved": sum(b - c for b, c in times),
        "node_ratio": sgm_ratio(pairs_of(both, "nodes"), 1.0),
        "lp_ratio": sgm_ratio(pairs_of(both, "lp_iterations"), 1.0),
        "slowdowns": names_of(r for r in both if value(r, "cand", "time") > 2 * value(r, "base", "time")
                              and value(r, "cand", "time") - value(r, "base", "time") > time_limit / 12),
        "better": sorted(n for n, c in changes.items() if c > 0),
        "worse": sorted(n for n, c in changes.items() if c < 0),
        "better_active": names_of(r for r in unfinished if changes[r["instance"]] > 0 and acted(r) is not False),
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
    # How close the gate is to the small-cost limits, as a multiple of the tighter one.
    instance_use = max((v / max(GATE_INSTANCE_SHARE * t, GATE_SECONDS) for v, t in gate), default=None)
    cost_use = None if instance_use is None else max(instance_use, (fraction or 0.0) / GATE_FRACTION)
    return {
        "time_limit": time_limit, "instances": len(rows), "finished_by_both": len(both),
        "identity_compared": len(pairs_of(identity, "nodes")),
        "identity_basis": "nodes and LP iterations" if pairs_of(identity, "lp_iterations") else "nodes",
        "identity_differs": sorted(n for n in differs if n not in exempt),
        "identity_exempt": sorted(n for n in differs if n in exempt),
        "sgm_all": sgm_ratio(all_times, shift), "sgm_finished": sgm_ratio(times, shift),
        "band_finished": band(noise_values["s"], len(times)),
        "clear_gains": split_gains([r for r in rows if clear(r, "cand", time_limit) and not done(r, "base")],
                                   noise_values["flaky"])["counted"],
        "clear_losses": names_of(r for r in rows if clear(r, "base", time_limit) and not done(r, "cand")
                                 and r["instance"] not in noise_values["flaky"]),
        "better": sorted(n for n, c in changes if c > 0), "worse": sorted(n for n, c in changes if c < 0),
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


def next_action(triggers, long_on_a, long_outside):
    """"decide now", "investigate: <reasons> -> step N | ..." or "decide with reconsider note".

    `triggers` holds (reason, step). A step whose question already has a 600 s run is not
    suggested again, and with nothing left to run the data stay mixed for good.
    """
    if not triggers:
        return "decide now"
    used = {2} if long_on_a else set()
    used |= {3} if long_outside else set()
    by_step = {}
    for reason, step in triggers:
        if step not in used:
            by_step.setdefault(step, []).append(reason)
    if not by_step:
        return "decide with reconsider note"
    return "investigate: " + " | ".join(f"{'; '.join(reasons)} -> step {step}" for step, reasons in sorted(by_step.items()))


def listed(names, limit=5):
    """Names for a one-line reason: the first few and how many more."""
    names = list(names)
    return ", ".join(names[:limit]) + (f" and {len(names) - limit} more" if len(names) > limit else "")


def recommend(runs, affected, feature_class, noise=None, deterministic=False, reference_rows=None, feature=None):
    """The recommended outcome and next action from one or more runs of one feature.

    An agent reads this and makes the decision. `runs` is a list of (rows, time_limit) with
    distinct limits. For each limit the outside-A and correctness metrics come from its own
    rows, and an A instance counts only at the longest limit it ran. Cost comes from the run
    with the most instances, the `full` run. A harm or safety condition on an empty or
    unknown population passes, with a note; a benefit condition on one fails. `feature` is
    the name the runs declared for the feature's markers or plugin.
    """
    runs = sorted(runs, key=lambda run: run[1])
    paired = {tl: [r for r in rows if is_paired(r)] for rows, tl in runs}
    unpaired = sorted({r["instance"] for rows, _ in runs for r in rows if not is_paired(r)})
    all_names = {r["instance"] for rows in paired.values() for r in rows}
    names = all_names if feature_class == "B" else set(affected)
    judged, remaining = {}, set(names)
    for tl in sorted(paired, reverse=True):
        judged[tl] = [r for r in paired[tl] if r["instance"] in remaining]
        remaining -= {r["instance"] for r in judged[tl]}
    noise_by_limit = {tl: noise_at(noise, tl) for tl in paired}
    A = {tl: affected_metrics(judged[tl], tl, noise_by_limit[tl]) for tl in paired if judged[tl]}
    outside = {tl: outside_metrics([r for r in paired[tl] if r["instance"] not in names], tl, noise_by_limit[tl],
                                   [r for r in paired[tl] if r["instance"] in names and acted(r) is False])
               for tl in paired}
    full = {tl: outside_metrics(paired[tl], tl, noise_by_limit[tl]) for tl in paired}
    # On all rows, not only the paired ones: a wrong result stays known when the other arm is missing.
    checks = [correctness(rows) for rows, _ in runs]
    problems = {key: sorted({n for check in checks for n in check[key]})
                for key in ("new_wrong", "new_errors", "disagreements", "wrong_either")}
    problems["errors"] = [sum(check["errors"][i] for check in checks) for i in (0, 1)]

    reasons, notes, flags = [], [], []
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
    allowance = sum(m["worse_allowance"] for m in A.values())
    cost_limit = max(paired, key=lambda tl: (len(paired[tl]), tl))
    cost = {"limit": cost_limit,
            "small": outside[cost_limit]["small_cost"], "use": outside[cost_limit]["cost_use"],
            "outside_slowdown": outside[cost_limit]["sgm_all"], "full_ratio": full[cost_limit]["sgm_all"]}

    def result(recommended, safe=None, no_harm=None, benefit=None, met=(), action="decide now", close=False):
        triage_runs = {f"{tl:g}": triage([r for r in paired[tl] if r["instance"] in names], tl, reference_rows)
                       for tl in paired if tl <= 60}
        return {"recommended": recommended, "next_action": action, "close_call": close, "class": feature_class,
                "safe": safe, "no_harm": no_harm, "benefit": benefit, "benefit_routes": list(met),
                "reasons": reasons, "notes": notes, "flags": flags,
                "correctness": problems, "unpaired": unpaired, "cost": cost,
                "totals": {"clear_gains": gains, "clear_losses": losses, "better": better, "worse": worse},
                "affected": {f"{tl:g}": m for tl, m in A.items()},
                "outside": {f"{tl:g}": m for tl, m in outside.items()},
                "full": {f"{tl:g}": m for tl, m in full.items()},
                "triage": triage_runs}

    if problems["wrong_either"]:
        notes.append(f"wrong results in either arm, to investigate: {', '.join(problems['wrong_either'])}")
    for key, label in (("new_wrong", "new wrong results"), ("new_errors", "new errors"),
                       ("disagreements", "arms finish with different objectives")):
        if problems[key]:
            reasons.append(f"{label}: {', '.join(problems[key])}")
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
            elif m["identity_compared"]:
                notes.append(f"identity {at} checked on {m['identity_basis']}")
            else:
                notes.append(f"identity {at} has no instance to compare: it passes")
        if m["clear_losses"]:
            safe = False
            reasons.append(f"clear loss outside A {at}: {', '.join(m['clear_losses'])}")
    measured = any(value(r, arm, "feat_seconds") is not None for rows, _ in runs for r in rows for arm in ("base", "cand"))
    if feature and not measured:
        message = f"no solve matched the feature name {feature!r}, so the gate and activity are unmeasured"
        if feature_class == "G":
            safe = False
            reasons.append(f"{message}; name its SCIP plugin or marker")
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
        if m["slowdowns"]:
            notes.append(f"slowdown over 2x costing more than {tl / 12:g} s {at}, to explain: {', '.join(m['slowdowns'])}")
    if feature_class == "B":
        if losses > gains / 3:
            no_harm = False
            reasons.append(f"{losses} clear losses against {gains} clear gains")
    elif losses:
        no_harm = False
        names_lost = sorted(n for m in A.values() for n in m["clear_losses"]["counted"])
        reasons.append(f"clear losses on A: {', '.join(names_lost)}")

    # A benefit on any route, with no hidden harm
    def saved_goal(tl):
        return SECONDS_SAVED_GOAL if tl <= 60 else SECONDS_SAVED_GOAL_LONG

    speed = any(m["sgm_finished"] is not None and m["sgm_finished"] <= 1 - m["band_finished"]
                and m["seconds_saved"] >= saved_goal(tl) for tl, m in A.items())
    pdi_known = [m["pdi_ratio"] for m in A.values() if m["pdi_ratio"] is not None]
    if not pdi_known and better >= 3:
        notes.append("primal-dual integral unknown: the progress route uses the material counts only")
    expected = sum(math.ceil(noise_by_limit[tl]["r"] * m["unfinished"]) for tl, m in A.items())
    if better >= 3 and better <= expected:
        notes.append(f"the {better} materially better instances are within noise: self-comparisons give "
                     f"about {expected} material changes among this many unfinished instances")
    routes = {"clear gains": gains - losses >= 3 if feature_class == "B" else gains >= 1, "speed": speed,
              "progress": better >= 3 and better > expected and all(p <= PDI_GOAL for p in pdi_known)}
    route_met = any(routes.values())
    harm_check = worse <= max(better / 3, allowance)
    if not harm_check:
        reasons.append(f"{worse} materially worse unfinished instances against {better} better (noise allows {allowance})")
    for tl, m in A.items():
        if m["pdi_ratio"] is not None and m["pdi_ratio"] > 1 + m["pdi_band"]:
            harm_check = False
            reasons.append(f"primal-dual integral ratio on A at {tl:g} s is {m['pdi_ratio']:.3f}, above 1 + {m['pdi_band']:.3f}")
    benefit = route_met and harm_check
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
        if outside[cost_limit]["instances"]:
            notes.append(f"gate seconds outside A are unknown: cost is judged by the outside slowdown {slowdown_text}")
    elif small:
        cost_ok = True
    else:
        cost_ok = full_ratio is not None and full_ratio < 1 and slowdown_ok
    if not cost_ok:
        reasons.append(f"cost: small cost {'no' if small is False else 'unknown'}, outside slowdown {slowdown_text}, "
                       f"full ratio {full_text}")

    # The recommended outcome
    if not benefit:
        recommended = "not-merged"
    elif safe and no_harm and cost_ok:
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
    for tl, m in A.items():
        at = f"at {tl:g} s"
        sgm = m["sgm_finished"]
        if not benefit and sgm is not None and 1 - m["band_finished"] < sgm < 1 \
                and m["seconds_saved"] >= saved_goal(tl) / CLOSE_FACTOR:
            close.append((f"speed SGM {sgm:.3f} is within the band of its limit {1 - m['band_finished']:.3f} {at}", 2))
        if m["slowdowns"] and benefit:
            close.append((f"slowdown over 2x {at}: {listed(m['slowdowns'])}", 4 if deterministic else 2))
        if m["better_active"] and recommended != "on":
            other.append((f"materially better where it acted {at}: {listed(m['better_active'])}", 2))
        low = [ratio for ratio in (m["node_ratio"], m["lp_ratio"]) if ratio is not None and ratio <= NODE_RATIO_SIGNAL]
        if low and not time_benefit:
            other.append((f"node or LP-iteration ratio {min(low):.3f} with no time benefit {at}", 2))
        if m["late"] and recommended != "on":
            other.append((f"finished after 11/12 of the limit {at}: {listed(m['late'])}", 2))
    if better == max(3, expected + 1) and not time_benefit:
        close.append((f"{better} materially better instances, exactly the number the progress route needs", 2))
    if benefit:
        use = cost["use"]
        if use is not None and 1 / CLOSE_FACTOR <= use <= CLOSE_FACTOR:
            close.append((f"gate cost at {use:.2f} times a small-cost limit", 1))
        # With a small gate cost, a slowdown this large is unexplained at any size: a gate leak would look like this.
        if slowdown is not None and OUTSIDE_SLOWDOWN_CLOSE[0] <= slowdown and (small or slowdown <= OUTSIDE_SLOWDOWN_CLOSE[1]):
            close.append((f"outside slowdown {slowdown:.3f} against its limit {OUTSIDE_SLOWDOWN_LIMIT}", 3))
        if routes["clear gains"] and small is False:
            other.append(("clear gains, but the cost is above the small limits", 1))
        for tl in paired:
            at = f"at {tl:g} s"
            if tl in A and A[tl]["noisy_losses"]:
                other.append((f"losses on A that could be noise {at}: {listed(A[tl]['noisy_losses'])}", 4 if deterministic else 2))
            if outside[tl]["noisy_losses"]:
                other.append((f"losses outside A that could be noise {at}: {listed(outside[tl]['noisy_losses'])}",
                              4 if deterministic else 3))
    long_on_a = any(tl > 60 and judged[tl] for tl in paired)
    long_outside = any(tl > 60 and outside[tl]["instances"] for tl in paired)
    action = next_action(close + other, long_on_a, long_outside)
    return result(recommended, safe, no_harm, benefit, [k for k, v in routes.items() if v], action, bool(close))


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
        f"- Finished after 11/12 of the limit, not counted: gains {', '.join(m['borderline_gains']) or 'none'}; "
        f"losses {', '.join(m['borderline_losses']) or 'none'}",
        f"- Finished by both: SGM ratio {ratio_text(m['sgm_finished'])} (band {m['band_finished']:.3f}), "
        f"nodes {ratio_text(m['node_ratio'])}, LP iterations {ratio_text(m['lp_ratio'])}, "
        f"seconds saved {m['seconds_saved']:.1f}",
        f"- Slowdowns over 2x costing more than {m['time_limit'] / 12:g} s: {', '.join(m['slowdowns']) or 'none'}",
        f"- Unfinished by both: materially better {len(m['better'])} ({', '.join(m['better']) or 'none'}), "
        f"materially worse {len(m['worse'])} ({', '.join(m['worse']) or 'none'})",
        f"- Primal-dual integral ratio: {ratio_text(m['pdi_ratio'])} on {m['pdi_instances']} instances",
    ]


def outside_lines(m, deterministic):
    gate = "unknown" if m["gate_max_seconds"] is None else (
        f"at most {m['gate_max_seconds']:.3f} s on an instance, {m['gate_total_seconds']:.3f} s in total, "
        f"{share_text(m['gate_fraction'])} of solve time; small cost: {'yes' if m['small_cost'] else 'no'}")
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
