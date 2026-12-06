# The round system

A method for finding, building and choosing new creative ideas with several AI models working together: idea agents from different model families, blind cross-family judges, and one human owner who makes every final call.

It was built for a small art-heavy mobile game, where the job was to invent new mechanics and visual figures. Nothing in it depends on games: it works for any project where you want many independent ideas, a fair way to compare them, and a loop that makes the good ones better (visual design, product features, writing, UI, sound).

Türkçesi: [YONTEM.md](YONTEM.md).

---

## 0. Roles

- **Owner:** the human. Owns look and feel, taste, every final choice, and every rule that protects users (safety, accessibility, children, privacy). No model may loosen those rules on its own.
- **Lead:** the main AI session. Writes the briefs, runs the round, integrates, and verifies the final result itself.
- **Idea agents:** independent agents, ideally from more than one model family, each with its own frame.
- **Builders:** agents that turn chosen ideas into drafts.
- **Judges:** a blind panel from several model families.
- **Scripts:** shuffle candidates, keep the answer key, normalize scores, run automatic checks.

## 1. What you are looking for

Write the project's **one sentence**: what the user does and why it matters. Every idea must connect to it.

Then write down what the owner rejected before and *why*, in the owner's own words where possible. In the original project the owner disliked generated images because the figure moved as one flat piece, was not born from the user's own actions, and looked like a picture rather than part of the game. That turned into design principles (figures are built from the user's own actions; they come alive through their parts), not into a list of banned words.

Leave open the questions you have not decided. Deciding them up front narrows the ideas. In the original project two "decision rounds" were removed for exactly this reason; each idea proposes its own answer and the decision is made at integration.

## 2. Gates: pass/fail rules

Gates are not points. A gate removes only a **clear** violation; how well something does is measured by the score. No model loosens a gate on its own.

Split gates in two:
- **Discovery gates** apply from the first idea on: the shared material or style, "one strong moment at a time" (no clutter), audience fit (e.g. child-friendly), tied to the one sentence, no resemblance to famous existing works.
- **Production gates** are checked on drafts and final output, not on ideas: measurable limits such as flashes per second, loudness or pitch ranges, camera speed, accessibility settings like Reduce Motion. Give them numeric definitions and get the owner's sign-off on the numbers.

## 3. Round types and order

| | Ingredient round | Candidate round | Integration round |
|---|---|---|---|
| Purpose | Find the building blocks (mechanics, tools, techniques) | Find things made from those blocks | Fit the chosen ones into the project and into each other |
| Output | Ingredient cards and a pairing table | Idea cards with a rough sketch | Placed, adapted pieces |
| Pre-screen | Yes, with risk flags | Yes, with risk flags | No |
| Who looks first | Owner and judges | Judges screen, then the owner (who also sees the rejects) | Owner |
| End | Chosen ingredients | Chosen candidates | The plan of what ships where |

Start with an **inventory** of what the project already has, so agents do not re-invent it. It goes into briefs as "already exists", never as an example.

**Start small.** The first round in the original project was 12 ingredient cards with at most 6 drafts, then about 18 candidate ideas with at most 6 builds. Grow only if the system works. A reject the owner picks does not count against the cap. If the owner likes none, run the retrospective (section 12), change the brief and explore again.

Order: preparation (shared tools, data formats, measured limits) → ingredient round → extend the tools if needed → an early real-context test → candidate round (can run in parallel with the test if files do not overlap) → integration round → full real-context test.

**Preparation exit check:** before the first round, the shared drawing/build tool must render a few existing features from data alone. If it can't, builders write code per candidate instead, and you write that down.

## 4. The skeleton of every round

1. **Question and goal.** What will this round decide, and when is it done? Tell the owner the estimated time and cost; the owner approves.
2. **Shared brief.** Derived from this document: the goal, the discovery gates, the taste principles (section 9a), the card fields, "what not to do" lessons, a list of what already exists. Builders also get the production gates and past reactions (9b).
3. **Discovery.**
   - Independent agents, each with a different frame (section 5).
   - Only discovery gates apply. Do not demand feasibility, fit to a specific piece of content, or the current layout yet. An idea may propose a bigger change; it just has to say so.
   - Each agent over-produces and picks its best with reasons.
   - Merge near-duplicates before the pre-screen.
4. **Pre-screen.** Judges look at cards and auto-drawn rough sketches (section 8).
   - At most the round's cap goes on to production, and only candidates above the threshold (strictly above the median of normalized scores, with no gate fail). In small rounds the cap binds first.
   - Each card gets **risk flags** (usability risk, fit risk, needs a bigger change). They are information, never a reason to cut.
   - The owner sees the rejected cards on the same page and may pick one on purpose.
5. **Production.** Drafts are made with the shared tool, in the project's own style. Production gates and automatic checks apply (section 7).
6. **Review.** Drafts side by side; judges score blind. The owner only looks at the short list.
7. **Improve and merge.** Improved or hybrid candidates re-enter the race (section 11).
8. **Decide and record.** The owner chooses. Decisions and lessons go into this document and the briefs. Finish with a short retrospective (section 12).

## 5. Brief rules (against steering)

Agents cling to examples, words and the order of options in a brief. In the original project a brief that quoted earlier winners ("translucent veils, thin threads") produced a round where most of 36 ideas were veiled, cocooned, single-piece objects.

1. **A brief holds only rules and goals, never example ideas.** Examples in your notes (material names, sample objects, sample mechanics, past reactions) do not go to idea agents. Facts about the project are not examples: existing and already-chosen features go in as "exists" or "chosen". Past lessons go in only as "what to avoid".
2. **Another model reads the brief before it is sent:** "Which way does this text push the results? Are there steering words or examples?"
3. **Different frames per agent:** "What should the user feel?", "Which element of the content?", "What are the physics of this world?", "What if the camera were an instrument?"
4. **Measure diversity.** Cluster the ideas. If half pile onto one motif, tell the owner and fix the next brief.
5. **Briefs are visible to the owner** before big rounds. Taste rules are written in the owner's own words where possible.
6. **Experiment discipline.** Change one thing in the brief per round when you can. Record every change so you can find the cause when results shift.
7. **The lead's own ideas** never go into the brief. They enter blind as a separate source. Against conflict of interest:
   - a different model rewrites *all* cards to the same length and format (see `templates/equalize-prompt.md`);
   - a script makes the answer key (`scripts/blind.py`);
   - a different model diagnoses the flaws of the lead's own candidates.
8. **One language for models.** All prompts and agent outputs in one language (English worked best); everything the owner sees in the owner's language. Keep a glossary so project terms are translated the same way every round. Translate the owner's words faithfully and keep the original in brackets where meaning is subtle. Old briefs are not translated: they are the record of what was sent. Switching language is itself an experiment change (rule 6).

## 6. Card formats

**Ingredient card** (e.g. a mechanic)
- What it corresponds to in the content (e.g. in the music).
- The action: one-handed, understood at first glance?
- What it creates.
- What it attaches to (the idea's own proposal).
- Where it belongs: an existing moment or a new section. Both are legitimate.
- Optional dimensions, at most two (below), and what each adds.
- **Three quick sketches** of things it could make. This tests its strength: if it can make only one beautiful thing, it is weak.
- Any bigger change it needs, said plainly.
- Its risk.

**Candidate card**
- Where it belongs.
- The user's action, and which action creates which part.
- Which ingredient leads, which support.
- Layout (the idea's own proposal).
- How it comes alive through its parts.
- How it ends.
- What happens on a mistake and on a perfect run (no punishment).
- Optional dimensions, at most two, and why.
- Any bigger change it needs.
- Why this one: what it means for the whole.
- **A rough sketch (required)** in a simple data format the tool can draw automatically, in the project's own coordinates.

**Pairing table** (ingredient round): rows are ingredients, columns are part types (curve, fan, membrane, symmetry, repetition, vibration, unfolding, pulse…). Work both ways: "which part does this ingredient draw?" and "break liked candidates into parts; a part with no ingredient is a new ingredient to look for."

Composition rule: in each candidate one ingredient leads and draws its identity; earlier ingredients support; the finale uses all.

Signs of a good pairing: the ingredient draws the candidate's identity; sound and image say the same thing; it fits its world and moment; a user who does the action right sees the beauty as the reward.

### Optional dimensions (toolbox)

Camera, haptics, time, sound layer, light and darkness, the world's objects. A card picks **at most two** and says why; picking none is fine. Judges never reward the number of dimensions used and never punish unused ones. No example ideas for these go into briefs. Each dimension has its own limits and its own evaluator (e.g. haptics cannot be judged without a device: mark it "not verified").

### Parameter scope

Not every parameter belongs to one idea:

| Scope | Examples | Decided where |
|---|---|---|
| **Per idea** | ingredient, form, animation, layout, optional dimensions | Proposed in discovery; swappable when merging (section 11) |
| **Per place** | which content, where in the journey, the scene | Integration (section 10) |
| **Global** | material family, color, typography, timing rules | Once for the whole project, by the owner |

An idea may propose a change to a global parameter; it says so, and the decision is made for the whole project by the owner.

## 7. Production and automatic checks

- **The project's current state is the approved baseline.** New ideas build on it, not replace it.
- **One shared tool and one timeline.** Scenario data states every event once; image and sound are generated from the same list so they cannot drift.
- **Draft sounds and new elements are marked** as drafts and go to the owner for approval before they ship.
- **Automatic checks (scripts):** flash limits, objects leaving the frame, parts visible before the action that creates them, element counts (clutter), audio range and timing, camera speed and jumps (large-move counts are a warning only), usability (report only).
- **Reference images or videos** from generative tools may guide a build, but they are only guides: they never appear in the product and are **never shown to judges**. Use them only after the pre-screen, for candidates going to production.
- **Key-moment strips:** pick six frames per video (before, action, mid-birth, full, after, end) from the video's own brightness curve. Judges who cannot watch video judge from the strip.
- **Concurrency:** limit parallel renders; one simulator/build at a time.

## 8. Review and judging

- **Cross-family panel.** In the original project there were three families. A fresh judge from the lead's family looked at every candidate; the judges from the other two families **never scored candidates made by their own family**. No agent ever scores a candidate it made itself, and the lead never scores its own candidates. `scripts/blind.py` builds these assignments.
- **Normalization.** Each judge's scores are scaled to that judge's own mean and spread (z-scores). Ranking and threshold use normalized scores. Show each judge's raw ranking too, because with few candidates per judge normalization is weak. `scripts/combine.py` does this.
- **Blind.** Candidates are anonymous and shuffled with a fixed seed.
- **What judges see:** the key-moment strip and card text equalized to the same length and format. A judge that can watch video at about one frame per second gets the video too. Fine motion and exact sync are left to automatic checks and the owner.
- **Proof of reading.** Each judge describes what it sees in three random candidates. If wrong, rerun that judge; wrong twice → tell the owner and drop that judge's scores.
- **Part notes.** For each candidate, two short lines: "strongest part" and "weakest part". These feed merging (section 11).
- **Criteria with weights** (example used for candidates, total 100):
  - **Idea** (40): meaning in the whole, belonging to the world, first-glance clarity, originality.
  - **Born from the ingredient** (20, double weight): is it made from the user's own actions? Does the ingredient draw its essential part?
  - **Execution** (40): material, elegance (one strong moment), formation, liveliness. At pre-screen (cards only) execution is not scored.
  - Ingredient cards used five criteria, 1–10 each: tie to the content, legibility, drawing power (how many of the three sketches are beautiful), tie to the one sentence, originality. Usability and feasibility are risk flags, not points.
- **Risk flags are not points** and never lower a score.
- **Scale and anchors.** Judges use the whole 1–10 range; no forced average. Put the same 3–4 anchor candidates into every round so the scale does not drift between rounds.
- **Pairwise for old vs new.** For old-vs-new and hybrid-vs-parent, ask "which is better?" instead of scoring.
- **Judges get only the taste principles (9a)**, never the owner's past reactions (9b).

What the original project measured (small samples, read as hints): on 44 videos the three judge families agreed with each other at about 0.72–0.81 on execution and 0.64–0.68 on idea (this is agreement *between judges*, not with the owner). One check suggested a judge rated its own family about 0.2 standard deviations higher (3 candidates only). A judge seeing one frame per second got order, direction and growth right, but missed sub-second events.

## 9. The owner's taste

Two layers. Keep the list short on purpose: it is a strong anchor, and more of it narrows new ideas. The judges' job is not to imitate the owner but to remove the weak; the owner has the last word.

### 9a. Principles (go to everyone: idea agents, builders, judges)

Three to five lines, in the owner's own words. For example: elegant and premium; everything made of the same material; one strong moment at a time; hints stay subtle; beauty first: don't rush, look closely, fix what looks ugly.

### 9b. Past reactions, with context (go only to builders and fixers, never to judges; not bans)

A table: date, what it was about, the owner's words, the reason. Each was said at one moment about one specific thing. Give it to agents as "this was tried in this context, this happened". If the owner gave no reason, write that; **never invent one**. When it becomes relevant, ask the owner again; never let a reaction silently harden into a permanent rule.

## 10. Integration round

After the candidate round, the chosen ingredients and candidates are fitted into the project and into each other. Every question deferred during discovery is answered here:
- **Pairing:** which candidate goes with which content and which place; where each ingredient is taught. Per-place parameters are set here, and may be tried in other places.
- **Layout and attachment:** what each candidate's layout and attachment point will be.
- **Fitting to content:** adjust the candidate to the content (counts, timings), or, with the owner's consent, adjust the content.
- **Usability check and adaptation**, for adapting, not cutting: reach and spacing, overlaps with UI, speed. Ways to adapt: scale, change counts, pick another piece of content, change the scene.
- **Big changes are the owner's call.**
- **Porting check:** if drafts are made in a different tool than the product, compare the product version frame by frame and measure performance on the weakest target device.

## 11. Improvement loop

1. **Sort each candidate when scores arrive:**

   | State | Action |
   |---|---|
   | Strong idea, weak build | Improve the build, keep the idea. The most valuable group. |
   | Weak idea, good build | One idea fix if it can be tied back to the whole; otherwise cut. |
   | Both weak | Cut; record the lesson. |
   | Failed a gate | Mandatory fix; cut if it doesn't pass. |
   | Leaders | One polish pass. |

   Anything the owner calls "good but something's missing" enters the loop whatever its score.
2. **Diagnosis:** judges' notes become a concrete list of at most three flaws. The lead checks each flaw on the frames itself (a different model checks the lead's own candidates).
3. **Fix:** the builder continues from where it stopped, keeping its context. It first says in a sentence or two how it will fix; fixes that change the idea need the lead's approval. Then automatic checks.
4. **Beat your old self first:** the candidate's panel sees old and new side by side, blind. If all judges pick the new one it replaces the old; if they split, the old stays (the owner may pick the new). No re-scoring after each fix; the surviving version is scored once with the others at the end.
5. **Limit:** at most two improvements per candidate, at most three versions in the race.
6. **Show version history** on the page: "v1 → v2 (won pairwise with both judges)".
7. **Record lessons:** which fix solved what.

### Merging and swapping parts

If candidates are data for a shared tool, merging two candidates or swapping a part is mostly editing data.

- **Parts:** ingredient, form and sketch, animation, layout, optional dimensions.
- **Parts pool:** take the strong parts from judges' part notes and scores.
- **Merge proposal:** e.g. A's ingredient with B's form. The lead, an agent or the owner proposes. Check on paper against the pairing rule first.
- **Swap:** keep the strong parts, replace the weak one with another candidate's strong part or a new one from a small, targeted discovery (brief rules still apply).
- **A hybrid is a new candidate**, with its parents written down. It goes through production and checks.
- **It must beat its parents** in a blind pairwise comparison, judged by a fresh judge and by families that made neither parent. Otherwise it does not enter the race.
- **No count limit, but filters:** paper check, a time/cost estimate to the owner before building, and the must-beat-parents rule.
- **Show lineage** on the page: "A's ingredient + B's form".

## 12. End-of-round retrospective (the system improves too)

- Which judge deviated most from the others?
- Which criterion failed to separate candidates? (In the original project "smoothness" didn't, and became a gate.)
- Where did the owner's choices differ from the judges'? That measures how well judges predict the owner.
- Did the briefs steer? Check the diversity measurement.
- How much work did the deferred questions take at integration? Were the risk flags right?
- Did the process feel heavy? The owner wants to build the project together, not run audits. Ask again as rounds grow.

Adjust the next round's brief and criteria from the findings, and write them into this document.

## 13. Models and effort

- **Give each job to whichever model is best at it**, even if that isn't your main model. Pick the reasoning effort per job: the lowest that reliably gets it done.
- Example split from the original project: hardest design reasoning to the strongest (and most expensive) model; most creative work, building and judging to a strong general model; code review and geometry to a model good at code; visual and motion critique to a model that can actually look at images and video; formatting, translation and summaries to a cheap model.
- A visual critique counts only if the model confirms it actually opened the images. If it could only read text, treat the answer as a guess.
- Tell the owner which model and effort each agent got. Revisit the split before each round; if one model consistently does better at a job, give it that job.

## 14. Working rules

- **One writer per file at a time.** Before starting an agent, write down which files it owns.
- **Separate folders.** Each idea source and each judge works in its own folder and cannot see the others' files. The key, scripts and check outputs live outside the agents' folders (e.g. `<round>-admin/`). In the original project's first round the sources wrote to one shared folder, and it could not be verified whether one agent had read the others' cards.
- **Review by risk.** Shipping code and final visuals get an independent review; ideas and drafts don't.
- **The lead verifies the final result itself:** frames, sound, diff. It says plainly what it did not verify.
- **Other models' output is a second opinion,** not instructions. Check claims in the code or the images. Tell the owner which view came from which model. On a technical disagreement the lead decides and says why in one line.
- **Look and feel are the owner's call,** and so is every rule that protects users.
- **Concurrency limits:** cap parallel agents; give rate-limited models one batch per stage (all candidates together) so they don't become the bottleneck.
