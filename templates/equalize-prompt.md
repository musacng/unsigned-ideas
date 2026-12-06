<!--
Give this to a model that made none of the candidates (a cheap model is fine).
It removes style fingerprints so judges cannot guess the source, and stops long,
decorated cards from looking better than short ones. See METHOD.md, section 5, rule 7.
-->
The folder contains candidate cards from several sources: [files]. Judges will score them blind. Rewrite **all** cards to **the same format and roughly the same length**, so a judge cannot guess a card's source from its style, and a long, decorated card does not look better than a short one.

Rules:
- **Content does not change.** Keep every idea, mechanism, number and detail. Do not add, improve, judge or correct anything. If something is unclear, leave it as it is.
- Same field order for every card: [field list]. A missing field stays empty; do not invent it.
- Plain, short sentences. Remove praise words a card uses about itself ("stunning", "magical", "elegant"); keep adjectives that describe something. Remove formatting traces that reveal the source (heading decorations, arrows, unusual bullets or punctuation).
- Length: about [180–240] words per card in total; [main fields] at most three sentences each, other fields at most two. Do not lengthen short cards; only shorten long ones.
- If shortening forces you to drop a detail, list it under `dropped`.

Output: one JSON object in `[output path]`:
{"candidates": [{"source": "A1", ...fields...}, ...], "dropped": [{"source": "A1", "what": "..."}]}

`source` is the file letter plus the card's position (A1, A2, B1 …). Do not write or change any other file.
