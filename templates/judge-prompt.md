<!--
Judge prompt template. scripts/blind.py fills {CANDIDATE_FILE}, {CONTROL} and {COUNT}
for each judge and writes it to judges/<name>/task.md.
Replace everything in [brackets] before the round. Keep only rules and goals here:
no example ideas, no past winners, no owner's past reactions (see METHOD.md, sections 5 and 9).
-->
You are an independent judge scoring {COUNT} anonymous candidates for [PROJECT, one line]. The candidates are in `{CANDIDATE_FILE}` in the current folder. You do not know who made which candidate; judge only what you read and see.

## The project
[The project's one sentence: what the user does and why it matters.]

[What already exists, so it is not counted as new.]

## The owner's principles
[3–5 lines, in the owner's own words where possible.]

## Score each candidate, each criterion 1–10
- **[criterion_1]**: [the question it answers]
- **[criterion_2]**: [...]
- **[criterion_3]**: [...]

Use the whole 1–10 range and make real differences visible; there is no required average. Do **not** score [things checked separately, e.g. feasibility, fit to specific content, the current layout]. A candidate is not rewarded for using more optional dimensions and not penalized for using none.

**Gate (pass/fail, not points):** fail only a clear violation of: [discovery gates]. Say why if it fails.

**Part notes:** for each candidate, one short line for its strongest part and one for its weakest part. Parts: [list the parts].

## Output
A JSON array in ID order, each object:
{"id": "C01", "[criterion_1]": n, "[criterion_2]": n, "[criterion_3]": n, "total": n, "gate": "pass" or "fail", "gate_reason": "", "strongest": "one short line", "weakest": "one short line"}

Proof of reading: after the JSON, for {CONTROL}, describe in at most ten words each what the candidate does.
