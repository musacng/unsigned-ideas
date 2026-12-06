#!/usr/bin/env python3
"""Prepare a blind judging round.

Shuffles candidates with a fixed seed, gives each one an anonymous ID,
decides which judge sees which candidate (cross-family rule), and writes:

  <out>/admin/key.json            answer key + assignments  (keep away from judges!)
  <out>/admin/all-candidates.md   every candidate, blind     (e.g. for risk flags)
  <out>/judges/<name>/candidates.md
  <out>/judges/<name>/control.json   IDs for the proof-of-reading questions
  <out>/judges/<name>/task.md        only if --template is given

Assignment rules:
  * a judge never sees a candidate whose "author" is the judge itself;
  * a judge never sees a candidate from its own "family",
    unless the judge has "may_judge_own_family": true.
Every candidate needs "source", "family" and "author"; every judge needs
"name" (used as a folder name) and "family". The output folder must be new.

Usage:
  python3 scripts/blind.py candidates.json judges.json --out round-1 [--seed 20261205] [--template templates/judge-prompt.md]

Standard library only. Python 3.8+.
"""
import argparse
import json
import random
import re
import sys
from pathlib import Path

PREFIX = "C"


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def render_value(value):
    if isinstance(value, list):
        return " / ".join("({}) {}".format(i, render_value(v)) for i, v in enumerate(value, 1))
    if isinstance(value, dict):
        return "; ".join("{}: {}".format(k, render_value(v)) for k, v in value.items())
    return str(value)


def render(candidate, cid):
    lines = ["## " + cid]
    fields = candidate.get("fields")
    if fields:
        for name, value in fields.items():
            if value in (None, "", [], {}):
                continue
            lines.append("- **{}:** {}".format(name, render_value(value)))
    if candidate.get("text"):
        lines.append(str(candidate["text"]).strip())
    return "\n".join(lines)


SAFE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


def can_judge(judge, candidate):
    if candidate["author"] == judge["name"]:
        return False
    if candidate["family"] == judge["family"] and judge.get("may_judge_own_family") is not True:
        return False
    return True


def prepare(candidates, judges, seed):
    """Return (key, blind) where blind maps anonymous ID -> candidate."""
    sources = [c["source"] for c in candidates]
    if len(set(sources)) != len(sources):
        raise ValueError("every candidate needs a unique 'source'")
    names = [j.get("name") for j in judges]
    for n in names:
        if not isinstance(n, str) or not SAFE_NAME.match(n):
            raise ValueError("judge name {!r} must be letters, digits, '.', '_' or '-' "
                             "(it becomes a folder name)".format(n))
    if len({n.lower() for n in names}) != len(names):
        raise ValueError("every judge needs a unique 'name' (case-insensitive)")
    for j in judges:
        if not j.get("family"):
            raise ValueError("judge {} has no 'family'".format(j["name"]))
        if "may_judge_own_family" in j and not isinstance(j["may_judge_own_family"], bool):
            raise ValueError("judge {}: 'may_judge_own_family' must be true or false".format(j["name"]))
    for c in candidates:
        for field in ("family", "author"):
            if not c.get(field):
                raise ValueError("candidate {} has no '{}'".format(c["source"], field))

    order = list(candidates)
    random.Random(seed).shuffle(order)
    width = max(2, len(str(len(order))))
    blind = {}
    for i, c in enumerate(order, 1):
        blind["{}{:0{}d}".format(PREFIX, i, width)] = c

    assignments = {j["name"]: [cid for cid, c in blind.items() if can_judge(j, c)] for j in judges}
    unjudged = [cid for cid in blind if not any(cid in ids for ids in assignments.values())]
    if unjudged:
        raise ValueError("no judge may see: " + ", ".join(
            "{} ({})".format(cid, blind[cid]["source"]) for cid in unjudged))

    key = {
        "seed": seed,
        "candidates": {cid: {"source": c["source"], "family": c["family"], "author": c.get("author")}
                       for cid, c in blind.items()},
        "judges": {j["name"]: {"family": j["family"]} for j in judges},
        "assignments": assignments,
    }
    return key, blind


def control_ids(ids, judge_name, seed, k=3):
    rng = random.Random("{}:{}".format(seed, judge_name))
    return sorted(rng.sample(ids, min(k, len(ids))))


def write_round(out, key, blind, template=None):
    out = Path(out)
    if out.exists() and any(out.iterdir()):
        raise ValueError("{} is not empty; use a new folder for each round, so old answers "
                         "can never be matched to new IDs".format(out))
    admin = out / "admin"
    admin.mkdir(parents=True, exist_ok=True)
    (admin / "key.json").write_text(json.dumps(key, ensure_ascii=False, indent=1), encoding="utf-8")
    everything = "\n\n".join(render(c, cid) for cid, c in blind.items())
    (admin / "all-candidates.md").write_text(
        "# Candidates ({})\n\n{}\n".format(len(blind), everything), encoding="utf-8")

    for name, ids in key["assignments"].items():
        folder = out / "judges" / name
        folder.mkdir(parents=True, exist_ok=True)
        body = "\n\n".join(render(blind[cid], cid) for cid in ids)
        (folder / "candidates.md").write_text(
            "# Candidates ({})\n\n{}\n".format(len(ids), body), encoding="utf-8")
        control = control_ids(ids, name, key["seed"])
        (folder / "control.json").write_text(json.dumps(control), encoding="utf-8")
        if template is not None:
            task = (template.replace("{CANDIDATE_FILE}", "candidates.md")
                            .replace("{CONTROL}", ", ".join(control))
                            .replace("{COUNT}", str(len(ids))))
            (folder / "task.md").write_text(task, encoding="utf-8")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("candidates", help="JSON file: {\"candidates\": [...]} or a plain list")
    p.add_argument("judges", help="JSON file: {\"judges\": [...]} or a plain list")
    p.add_argument("--out", required=True, help="output folder for the round")
    p.add_argument("--seed", type=int, default=20261205, help="shuffle seed (write it down)")
    p.add_argument("--template", help="judge prompt with {CANDIDATE_FILE}, {CONTROL}, {COUNT}")
    a = p.parse_args(argv)

    cands = load(a.candidates)
    cands = cands["candidates"] if isinstance(cands, dict) else cands
    judges = load(a.judges)
    judges = judges["judges"] if isinstance(judges, dict) else judges
    template = None
    if a.template:
        # Drop a leading <!-- note for the lead --> so judges never see it.
        template = re.sub(r"^\s*<!--.*?-->\s*", "", Path(a.template).read_text(encoding="utf-8"), flags=re.S)
    try:
        key, blind = prepare(cands, judges, a.seed)
        write_round(a.out, key, blind, template)
    except ValueError as e:
        sys.exit("error: {}".format(e))

    for name, ids in key["assignments"].items():
        print("{:<16} {:>3} candidates".format(name, len(ids)))
    print("key: {}  (never put this in a judge's folder)".format(Path(a.out) / "admin" / "key.json"))


if __name__ == "__main__":
    main()
