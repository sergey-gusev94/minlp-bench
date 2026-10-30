#!/usr/bin/env python3
"""Render the decision overview from the measured-decision records."""

import argparse
import json
import re
from pathlib import Path


def flips(record):
    full = record["full"]
    borderline = set(full["borderline_flips"])
    gained = set(full["gained"])
    lost = set(full["lost"])
    return (
        len(gained - borderline),
        len(lost - borderline),
        len(gained & borderline),
        len(lost & borderline),
    )


def tex(text):
    return str(text).translate(
        str.maketrans({"&": r"\&", "%": r"\%", "_": r"\_", "#": r"\#"})
    )


def render(records):
    def order(record):
        gain, loss, _, _ = flips(record)
        return (
            -(gain - loss), -gain,
            record["accepted_recommendation"] != "on",
            -record["affected"]["instances"],
            record["feature"],
        )

    header = [
        r"\toprule",
        r"Feature & Solver & \shortstack{Clear\\gain/loss} & "
        r"\shortstack{Borderline\\gain/loss} & \shortstack{Full\\SGM ratio} & "
        r"\shortstack{Affected\\SGM ratio} & Advice \\",
        r"\midrule",
    ]
    lines = [
        "% Generated from data/campaign-decisions/measured-decisions.json.",
        r"\begingroup\small",
        r"\setlength{\tabcolsep}{4pt}",
        r"\begin{longtable}{@{}>{\raggedright\arraybackslash}p{0.28\textwidth}lrrrrl@{}}",
        r"\caption{Measured isolated recommendations, ordered by clear net completion gains, then time-only results.}"
        r"\label{tab:decision-impact}\\",
        *header, r"\endfirsthead", *header, r"\endhead",
        r"\bottomrule", r"\endfoot",
    ]
    for record in sorted(records, key=order):
        gain, loss, border_gain, border_loss = flips(record)
        label = record["chapter_label"]
        if not re.fullmatch(r"[A-Za-z0-9:_.-]+", label):
            raise ValueError("Unsupported chapter label: " + repr(label))
        name = tex(record["display_name"])
        if record.get("slowdown_tradeoff_accepted"):
            name += r"$^\dagger$"
        affected = "--"
        if record.get("affected_aggregate_meaningful"):
            value = record["affected"]["sgm_ratio"]
            if value is not None:
                affected = f"{value:.6f}"
                if record.get("affected_noise_identical"):
                    affected += r"$^*$"
        advice = record["accepted_recommendation"]
        if record.get("recommendation_status", "").startswith("historical"):
            advice = "historical " + advice + r"$^\ddagger$"
        lines.append(
            rf"\hyperref[{label}]{{{name}}} & {tex(record['solver'])} & "
            f"{gain}/{loss} & {border_gain}/{border_loss} & "
            f"{record['full']['sgm_ratio']:.6f} & {affected} & {advice} \\\\"
        )
    lines += [
        r"\end{longtable}",
        r"\noindent Rows are isolated comparisons, not additive gains or a combined-feature result. "
        r"Affected ratios are omitted when their aggregate is not meaningful or merely repeats the full view. Enabling also requires explaining every loss; favorable timing thresholds alone do not clear that gate.",
        r"\par\noindent $^*$The affected timing pattern exactly repeats baseline noise.",
    ]
    if any(record.get("slowdown_tradeoff_accepted") for record in records):
        lines.append(r"\par\noindent $^\dagger$An explained material slowdown is retained in the accepted tradeoff.")
    if any(record.get("recommendation_status", "").startswith("historical")
           for record in records):
        lines.append(
            r"\par\noindent $^\ddagger$The marked recommendation remains historical "
            r"evidence; its corrected-source performance comparison is pending."
        )
    lines += [
        r"\par\noindent Recommendations do not change runtime defaults. Every PR remains unmerged.",
        r"\endgroup",
    ]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", type=Path)
    parser.add_argument("--topic-map", type=Path, required=True)
    parser.add_argument("--document", choices=("main", "heuristics", "engineering"), required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    records = json.loads(args.records.read_text())
    topics = json.loads(args.topic_map.read_text())["topics"]
    # Canonical campaign inputs use the same authority gate as publication.
    # Standalone ad-hoc tables retain their existing generic CLI contract.
    if args.topic_map.resolve().name == "topic-map.json" and args.topic_map.resolve().parent.name == "campaign-execution":
        from measured_extension import load_campaign
        report = args.topic_map.resolve().parents[2]
        if args.records.resolve() != report / "data/campaign-decisions/measured-decisions.json":
            raise ValueError("Canonical campaign map requires its canonical decision matrix")
        campaign = load_campaign(report)
        records, topics = list(campaign["current_decisions"].values()), campaign["mapping"]["topics"]
    known = {feature["id"] for topic in topics for feature in topic["features"]}
    selected = {
        feature["id"] for topic in topics if topic["document"] == args.document
        for feature in topic["features"]
    }
    if any(record["feature"] not in known for record in records):
        raise ValueError("A measured feature is missing from the document map")
    records = list({record["feature"]: record for record in records
                    if record["feature"] in selected}.values())
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(render(records))


if __name__ == "__main__":
    main()
