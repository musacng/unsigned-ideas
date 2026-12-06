# unsigned-ideas

**A method for generating, judging and improving creative ideas with several AI models, fairly.**

Ask one model for ideas and you get one model's taste. Ask it to judge its own ideas and it likes them. This repo is a tested way around that: ideas come from independent agents in different model families, judges score them **blind**, judges **never score their own family's work**, and scores are **normalized** so a harsh judge and a generous judge count the same. A human owner makes every final choice.

It was built while designing an art-heavy mobile game (new mechanics and visual figures), but nothing in it is game-specific.

## What's inside

| File | What it is |
|---|---|
| [METHOD.md](METHOD.md) | The full method: roles, rounds, brief rules, judging, the improvement loop, hybrids, retrospectives |
| [scripts/blind.py](scripts/blind.py) | Shuffles candidates, gives them anonymous IDs, assigns judges by the cross-family rule, writes one folder per judge and a separate answer key |
| [scripts/combine.py](scripts/combine.py) | Reads the judges' answers, normalizes each judge's scores (z-scores), ranks, sets the median threshold, reports gate fails and judge agreement |
| [templates/](templates/) | Prompt templates: idea brief, judge prompt, card equalizer |
| [examples/](examples/) | A small worked example you can run |

Not included: a demo engine. Every project needs its own (see [From idea to demo](#from-idea-to-demo)).

## The core ideas, in one minute

1. **Briefs hold rules and goals, never example ideas.** Agents copy examples. A brief that quoted past winners made most of 36 ideas look alike. Have another model read each brief for steering before sending it.
2. **Different frames per idea agent** ("what should the user feel?", "what are the physics of this world?") and a diversity check afterwards.
3. **Judge demos, not descriptions.** The best ideas are built into small demos in your project's own style, and judges and owner look at those.
4. **Pass/fail gates are separate from scores.** A gate only removes a clear violation; quality is scored.
5. **Equalize cards before judging.** A model that made none of them rewrites all cards to the same length and format, so judges can't spot the source or reward the longest card.
6. **Cross-family blind panel.** No judge scores its own work or (except a fresh judge) its own family's work. Proof-of-reading questions catch judges that didn't read.
7. **Normalize, then rank.** Show raw rankings too; small rounds make normalization weak.
8. **Improve, then re-enter.** A fixed candidate must beat its old version blind. A hybrid (A's mechanic + B's form) must beat its parents.
9. **The owner decides.** Judges remove the weak; they don't imitate the owner. Taste principles go to everyone; the owner's past reactions go only to builders, with context, never to judges.
10. **The system improves too.** After each round: which judge deviated, which criterion didn't separate, where the owner disagreed with the judges.

## From idea to demo

You don't pick ideas from a list of text. The best ideas are built into **small demos of your own project**, and both the judges and you look at those.

1. **Ideas written for your project.** Every brief starts from your project: its one-sentence goal, what already exists, your taste principles, and the rules it must never break. Idea agents propose things that fit *this* project, not generic ones.
2. **Cards with a rough sketch.** Each idea arrives as a short card plus a rough sketch in a simple data format (e.g. where things sit on screen and in what order they happen), so a script can draw it automatically.
3. **Pre-screen.** Judges score the cards and sketches blind. Only the top few go on (at most 6 in our first rounds), plus any reject you pick on purpose.
4. **Demos in your project's own style.** Builders turn the chosen ideas into short demos using a shared build tool that draws in your project's look: same materials, same camera, same sounds. Image and sound come from one timeline, so they never drift apart.
5. **Automatic checks.** Scripts check each demo against your measurable limits (flashes, loudness, camera speed, clutter) before anyone judges it.
6. **Blind judging of the demos.** Judges that can watch video get the video. The others get a strip of six key frames (before, action, mid, full, after, end).
7. **You watch only the short list.** No reading 36 cards: you see a handful of finished-looking demos side by side, with the judges' notes.

**What you need to bring:** this repo doesn't include a demo engine, because it depends on your project. In ours it was a small Python renderer that turned each idea's data into a short video with sound, in the game's own style. For your project it could be a web page, a small prototype, a code branch or a design file. What matters is that every candidate is built with the same tool, in the same style, so the judges compare ideas, not production quality.

## How an idea gets better

A round is not one vote. Judges don't only score; for every candidate they also write its **strongest part** and its **weakest part**. That turns a ranking into a repair plan.

```mermaid
flowchart TD
    A["Idea agents from different model families,<br/>writing for your project"] --> B["Cards rewritten to the same length and format"]
    B --> Q["Blind pre-screen of cards and sketches"]
    Q --> M["Top ideas built into small demos<br/>in your project's own style"]
    M --> C["Blind, cross-family judging of the demos:<br/>scores + strongest part + weakest part"]
    C --> D{"What do the notes say?"}
    D -->|"strong idea, weak build"| E["Fix only the weak part"]
    D -->|"good parts in different candidates"| F["Hybrid: A's mechanic + B's form"]
    D -->|"both weak"| X["Cut and record the lesson"]
    D -->|"leaders"| P["One polish pass"]
    E --> G{"Beats its own old version?<br/>blind side-by-side"}
    F --> H{"Beats both parents?<br/>blind side-by-side"}
    G -->|"yes"| R["Back in the race"]
    G -->|"no"| K["Old version stays"]
    H -->|"yes"| R
    H -->|"no"| Y["Hybrid dropped"]
    P --> R
    R --> S["Final blind scoring of everything still in the race"]
    K --> S
    S --> O["The owner chooses"]
```

- **Diagnose before fixing.** The judges' notes become a list of at most three concrete flaws. The lead checks each one on the actual frames before anyone fixes anything.
- **Fix the part, keep the idea.** The builder continues with its context and says in a sentence how it will fix the flaw. A fix that changes the idea needs approval.
- **Beat your old self.** The new version must win a blind side-by-side against the old one. If the judges split, the old one stays.
- **Mix strong parts.** Every candidate is made of swappable parts (mechanic, form, animation, layout). A's mechanic with B's form becomes a new candidate, with its lineage written down, and must beat both parents blind. It is judged by a fresh judge and by the families that made neither parent.
- **Limits.** At most two improvements per candidate. The page shows each version's history ("v1 → v2, won with both judges") and each hybrid's lineage.
- **"Good, but something's missing."** Anything the owner says this about enters the loop, whatever its score.

The full rules are in [METHOD.md, section 11](METHOD.md#11-improvement-loop).

## The models we used

The method works with any models. This is the split we used (December 2026). Swap in your own; what matters is that judges come from more than one model family.

| Model | Job | Effort |
|---|---|---|
| Claude Opus 5.5 (lead session) | Writes the briefs, runs the round, integrates, checks the final result itself | — |
| Claude Fable | The hardest design work: idea cards that need deep reasoning | high |
| Claude Opus | Most ideas, building the drafts, the fresh judge that scores every candidate | high |
| GPT-6.2 Astra | Ideas, code review, risk flags, checking briefs for steering, judging | medium–high |
| Gemini 4 Neon | Ideas, visual critique (it watches the draft videos at about one frame per second, with sound), judging | high |
| Claude Sonnet | Rewriting all cards to the same length and format, translation | low–medium |

**The judging panel:** a fresh Claude judge scores every candidate. Astra never scores GPT-made candidates and Neon never scores Gemini-made ones. No agent ever scores something it made itself, and the lead never scores its own ideas.

## Try it

Python 3.8+, standard library only.

```bash
# 1. Prepare a blind round
python3 scripts/blind.py examples/candidates.json examples/judges.json --out demo --template templates/judge-prompt.md

# 2. Give each judge only its own folder (demo/judges/<name>/). Never the admin folder.
#    For the demo, copy in the example answers:
cp examples/answers/fresh-claude.md   demo/judges/fresh-claude/answer.md
cp examples/answers/gpt-judge.md      demo/judges/gpt-judge/answer.md
cp examples/answers/gemini-judge.md   demo/judges/gemini-judge/answer.md

# 3. Combine (criterion "fit" counts double)
python3 scripts/combine.py demo --criteria fit,clarity,original --weights fit=2
```

Output (`demo/admin/result.md`):

```
| # | ID  | Source | Family | Normalized | Raw (judge: total, rank)                                         | Gate fails   | Above threshold |
| 1 | C01 | B1     | gpt    | +0.87      | fresh-claude: 29 (#3); gemini-judge: 33 (#1)                     |              | yes   |
| 2 | C02 | A2     | claude | +0.85      | fresh-claude: 33 (#1); gpt-judge: 27 (#2); gemini-judge: 30 (#2) |              | yes   |
...
| 6 | C04 | L1     | claude | -1.58      | fresh-claude: 18 (#6); gpt-judge: 16 (#4); gemini-judge: 12 (#5) | gemini-judge |       |
```

Run the tests:

```bash
python3 -m unittest discover tests
```

### Input formats

`candidates.json`: each candidate has a unique `source`, a model `family`, the `author` (the agent that made it; required) and either `fields` (shown to judges as a list) or `text`.

`judges.json`: each judge has a unique `name` (letters, digits, `.`, `_`, `-`; it becomes a folder name) and a `family`. Set `"may_judge_own_family": true` for a fresh judge from the same family as some candidates (e.g. a clean session that made none of them). A judge never sees a candidate whose `author` is its own name.

Use a new `--out` folder for every round: `blind.py` refuses a folder that is not empty, so old answers can never be matched to new IDs.

Ranking: a candidate is **above the threshold** when its mean normalized score is strictly above the median and no judge failed it on a gate. A gate fail needs a fix first, whatever the score.

Judge answers: `answer.json` or `answer.md` in the judge's folder, containing a JSON array of `{"id": ..., <criteria>..., "gate": "pass"|"fail", "strongest": ..., "weakest": ...}`. Free text around the array is fine.

## What we measured (small samples, read as hints)

- On 44 videos, three judges from three model families agreed with each other at about 0.72–0.81 on execution and 0.64–0.68 on the idea. That is agreement between judges, not with the owner.
- One check suggested a judge rated its own family about 0.2 standard deviations higher (3 candidates only, not conclusive).
- A model that watches video at about one frame per second got order, direction and growth right, but missed sub-second events. Fine motion stays with the human.

## License

MIT. See [LICENSE](LICENSE). Use it, change it, share what you learn.
