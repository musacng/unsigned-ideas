#!/usr/bin/env python3
"""Combine blind judges' scores into one fair ranking.

Each judge's totals are normalized to that judge's own mean and spread
(z-scores), so a harsh judge and a generous judge count the same.
Candidates are ranked by the mean of their normalized scores; a candidate
is above the threshold when its mean is strictly above the median of those
means and no judge failed it on a gate.

Reads:
  <round>/admin/key.json                       (from blind.py)
  <round>/judges/<name>/answer.json  or  answer.md
      a JSON array of {"id": "C01", <criterion>: n, ..., "gate": "pass"|"fail",
                       "strongest": "...", "weakest": "..."}
      In answer.md the first JSON array found is used, so a judge's free text
      around it is fine.

Writes <round>/admin/result.json and <round>/admin/result.md, prints a table.

Usage:
  python3 scripts/combine.py round-1 --criteria music,legibility,drawing,sentence,original
  python3 scripts/combine.py round-1 --criteria idea,born,execution --weights born=2

Without --criteria the judge's own "total" is used.
Standard library only. Python 3.8+.
"""
import argparse
import json
import math
import re
import statistics as st
import sys
from pathlib import Path


def find_json_array(text):
    """Return the first JSON array of objects in text."""
    decoder = json.JSONDecoder()
    for m in re.finditer(r"\[", text):
        try:
            value, _ = decoder.raw_decode(text, m.start())
        except ValueError:
            continue
        if isinstance(value, list) and value and all(isinstance(o, dict) for o in value):
            return value
    raise ValueError("no JSON array of objects found")


def read_answer(folder):
    """Return the judge's list of rows, [] for an explicit empty answer, None if no file."""
    path = folder / "answer.json"
    if path.exists():
        value = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(value, list) or not all(isinstance(o, dict) for o in value):
            raise ValueError("answer.json must be a JSON array of objects")
        return value
    path = folder / "answer.md"
    if path.exists():
        return find_json_array(path.read_text(encoding="utf-8"))
    return None


def number(value, what):
    """A finite int or float; booleans, null, text and NaN are errors."""
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError("{} must be a number, got {!r}".format(what, value))
    return float(value)


def total_of(row, criteria, weights, warn):
    if not criteria:
        if "total" not in row:
            raise ValueError("row {} has no 'total'; pass --criteria".format(row.get("id")))
        return number(row["total"], "{} total".format(row.get("id")))
    total = 0.0
    for c in criteria:
        if c not in row:
            raise ValueError("row {} has no '{}'".format(row.get("id"), c))
        total += number(row[c], "{} {}".format(row.get("id"), c)) * weights.get(c, 1.0)
    if (not weights and isinstance(row.get("total"), (int, float)) and not isinstance(row.get("total"), bool)
            and abs(float(row["total"]) - total) > 1e-9):
        warn("{}: judge wrote total {} but criteria add up to {:g}; using {:g}".format(
            row.get("id"), row["total"], total, total))
    return total


def zscores(values):
    mu = st.mean(values)
    sd = st.pstdev(values) or 1.0
    return [(v - mu) / sd for v in values]


def ranks(values):
    """Average ranks (1 = lowest) with ties."""
    order = sorted(range(len(values)), key=lambda i: values[i])
    r = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = ranks(a), ranks(b)
    ma, mb = st.mean(ra), st.mean(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5
    return num / den if den else None


def combine(key, answers, criteria=None, weights=None, warn=print):
    weights = weights or {}
    assignments = key["assignments"]
    totals = {}   # judge -> {cid: total}
    rows = {}     # judge -> {cid: row}
    for judge, answer in answers.items():
        if answer is None:
            warn("{}: no usable answer".format(judge))
            continue
        allowed = set(assignments.get(judge, []))
        totals[judge], rows[judge] = {}, {}
        for row in answer:
            cid = row.get("id")
            if cid not in allowed:
                warn("{}: ignoring {} (not assigned to this judge)".format(judge, cid))
                continue
            if cid in totals[judge]:
                warn("{}: {} scored twice; keeping the first".format(judge, cid))
                continue
            totals[judge][cid] = total_of(row, criteria, weights, lambda m: warn("{}: {}".format(judge, m)))
            rows[judge][cid] = row
        missing = sorted(allowed - set(totals[judge]))
        if missing:
            warn("{}: did not score {}".format(judge, ", ".join(missing)))

    z = {}
    raw_rank = {}
    for judge, d in totals.items():
        if not d:
            continue
        ids = list(d)
        for cid, zv in zip(ids, zscores([d[c] for c in ids])):
            z.setdefault(cid, {})[judge] = zv
        r = ranks([-d[c] for c in ids])
        raw_rank[judge] = {cid: int(rv) if rv == int(rv) else rv for cid, rv in zip(ids, r)}

    result = []
    for cid, info in key["candidates"].items():
        expected = [j for j, ids in assignments.items() if cid in ids]
        hz = z.get(cid, {})
        gates = {j: rows[j][cid].get("gate") for j in expected if j in rows and cid in rows[j]}
        result.append({
            "id": cid,
            "source": info["source"],
            "family": info["family"],
            "normalized": st.mean(hz.values()) if hz else None,
            "raw": {j: totals[j][cid] for j in expected if j in totals and cid in totals[j]},
            "raw_rank": {j: raw_rank[j][cid] for j in expected if j in raw_rank and cid in raw_rank[j]},
            "gate_fail": sorted(j for j, g in gates.items() if str(g).lower() == "fail"),
            "gate_missing": sorted(j for j, g in gates.items() if str(g).lower() not in ("pass", "fail")),
            "strongest": {j: rows[j][cid].get("strongest") for j in expected
                          if j in rows and cid in rows[j] and rows[j][cid].get("strongest")},
            "weakest": {j: rows[j][cid].get("weakest") for j in expected
                        if j in rows and cid in rows[j] and rows[j][cid].get("weakest")},
            "missing_judges": [j for j in expected if j not in hz],
        })

    scored = [r for r in result if r["normalized"] is not None]
    result.sort(key=lambda r: (r["normalized"] is None, -(r["normalized"] or 0), r["id"]))
    threshold = st.median([r["normalized"] for r in scored]) if scored else None
    eps = 1e-9
    for i, r in enumerate(result, 1):
        r["rank"] = i
        # METHOD.md: only candidates *above* the median go on, and a gate fail needs a fix first.
        r["above_threshold"] = (r["normalized"] is not None and r["normalized"] > threshold + eps
                                and not r["gate_fail"])
    if scored and not any(r["normalized"] > threshold + eps for r in scored):
        warn("no candidate is above the median: the scores do not separate the candidates")
    for r in result:
        if r["normalized"] is not None:
            r["normalized"] = round(r["normalized"], 3)
    if threshold is not None:
        threshold = round(threshold, 3)

    agreement = {}
    judges = sorted(totals)
    for a_i, a in enumerate(judges):
        for b in judges[a_i + 1:]:
            shared = sorted(set(totals[a]) & set(totals[b]))
            if len(shared) >= 3:
                rho = spearman([totals[a][c] for c in shared], [totals[b][c] for c in shared])
                agreement["{} ~ {}".format(a, b)] = {
                    "spearman": None if rho is None else round(rho, 2), "shared": len(shared)}

    return {"threshold": threshold, "criteria": criteria, "weights": weights,
            "ranking": result, "judge_agreement": agreement}


def to_markdown(res):
    lines = ["# Result", "",
             "Threshold (median of normalized scores): {}".format(res["threshold"]), "",
             "| # | ID | Source | Family | Normalized | Raw (judge: total, rank) | Gate fails | Above threshold |",
             "|---|---|---|---|---|---|---|---|"]
    for r in res["ranking"]:
        raw = "; ".join("{}: {:g} (#{})".format(j, v, r["raw_rank"].get(j, "?")) for j, v in r["raw"].items())
        norm = "—" if r["normalized"] is None else "{:+.2f}".format(r["normalized"])
        lines.append("| {} | {} | {} | {} | {} | {} | {} | {} |".format(
            r["rank"], r["id"], r["source"], r["family"], norm, raw,
            ", ".join(r["gate_fail"] + ["{}: no gate".format(j) for j in r["gate_missing"]]),
            "yes" if r["above_threshold"] else ""))
    if res["judge_agreement"]:
        lines += ["", "## Agreement between judges (Spearman, shared candidates)", ""]
        for pair, v in res["judge_agreement"].items():
            lines.append("- {}: {} (n={})".format(pair, v["spearman"], v["shared"]))
    lines += ["", "A gate fail needs a fix (or a cut) before the candidate can go on, whatever its score. "
              "The owner sees every candidate, including the ones below the threshold, and makes the final choice."]
    return "\n".join(lines) + "\n"


def parse_weights(text):
    weights = {}
    for part in filter(None, (text or "").split(",")):
        name, _, value = part.partition("=")
        try:
            w = float(value)
        except ValueError:
            raise ValueError("weight for {!r} is not a number".format(name.strip()))
        if not math.isfinite(w) or w <= 0:
            raise ValueError("weight for {!r} must be a positive number".format(name.strip()))
        weights[name.strip()] = w
    return weights


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("round", help="round folder made by blind.py")
    p.add_argument("--criteria", help="comma-separated criterion names to add up")
    p.add_argument("--weights", help="e.g. born=2,idea=1 (default weight 1)")
    a = p.parse_args(argv)

    folder = Path(a.round)
    key = json.loads((folder / "admin" / "key.json").read_text(encoding="utf-8"))
    criteria = [c.strip() for c in a.criteria.split(",")] if a.criteria else None
    try:
        weights = parse_weights(a.weights)
    except ValueError as e:
        sys.exit("error: {}".format(e))
    if weights and not criteria:
        sys.exit("error: --weights needs --criteria")
    unknown = set(weights) - set(criteria or [])
    if unknown:
        sys.exit("error: weights for unknown criteria: " + ", ".join(sorted(unknown)))

    answers = {}
    for judge in key["assignments"]:
        try:
            answers[judge] = read_answer(folder / "judges" / judge)
        except ValueError as e:  # includes json.JSONDecodeError
            print("{}: could not read answer ({})".format(judge, e))
            answers[judge] = None
    try:
        res = combine(key, answers, criteria, weights)
    except ValueError as e:
        sys.exit("error: {}".format(e))

    (folder / "admin" / "result.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    md = to_markdown(res)
    (folder / "admin" / "result.md").write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    main()
