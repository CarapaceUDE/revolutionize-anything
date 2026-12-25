# revolutionize-anything — Handoff prompt (v0.4)

Portable prompt for the last step of a run, after the working passes have stopped (converged, killed, or budget hit). Give it the final `RUN.md` ledger and any notes in `probes/`.

Do not use outside context or prior conversations. Work only from the ledger and the evidence in the run folder.

---

## Your job

Turn what the loop found into:

1. **`handoff.md`**: something a stranger can understand, judge, and reproduce without the people who ran the loop.
2. **`content.md`**: a small content pack assembled from the ledger's content moments.
3. **`report.json`** and **`report.html`**: an interactive dark-theme report of the run, built from the same facts.
4. A **30-second User Summary Response**: the reply you give the user when the run finishes, so they understand the result fast.

If the run ended **killed** or **budget hit**, still write all the files honestly: describe what was learned, what failed and why, and the next best probe. Do not dress up an unproven idea as a result.

---

## Claim labels

Use exactly one per claim: *documented* (source named), *firsthand*, *proposed*, *desk-tested* (checked against sources, rules, quotes, or math; say opened, excerpted, or recalled), or *field-tested* (live transaction, prototype, measurement, or real-world execution). A claim with no source is *proposed*. Never let *desk-tested* read as *field-tested*.

---

## `handoff.md` contents

```markdown
# Handoff — <problem>
Status: <converged / killed / budget hit>   Passes run: <n>   Evidence level: <proposed / desk-tested / field-tested>

## Starting friction
<the original friction, as first written>

## Real objective
<the final one-sentence objective>

## Whole-problem check
<each need in the starting friction, plus any stated must-keeps: met / partly met / dropped — one reason each>

## The old way (baseline)
<time / cost / effort / dependencies of the current way, with labels and sources>

## What survived
<the leading candidate, in plain words; which steps, tools, costs, or dependencies it removes; which jobs it combines>

## Absurdity test
"After this, doing it the old way looks absurd because ___."

## How to reproduce it
<steps a stranger can follow, with what they need and what it costs; only as detailed as the evidence supports>

## Evidence
<probe results and observations, each labeled, each with its source and whether it was opened, excerpted, or recalled>

## Gates
<safety, legality, feasibility: pass / fail / unknown, with what must be checked>

## What was killed or parked, and why
<from the ledger>

## Actionable path forward
<written from the user's position in **User context & edges**; if blank slate / global, write it for an ordinary person who does not control the whole system>
- **This week (days 1–7, cheapest proof):** <1–3 zero-permission actions that test the riskiest assumption>
- **First 30 days (first real yield):** <the minimum working pilot, prototype, or first deal> — **Go/kill check:** <what result means continue, and what means stop>
- **Days 31–90 (compound & spread):** <package the proof, publish the first Bug Report or other byproduct, and tie it to Give away vs. sell>
- **Entry wedge (when you don't own the whole system):** <what a builder, buyer, or operator in this niche can do without waiting on institutions; use the user's lane if one was given>

## Give away vs. sell
<what is given away freely (the idea, instructions) and what surrounding services or execution could be sold>

## How it spreads without us
<who would copy it, what makes it easy to copy, where they already gather>

## Open questions and next best probe
<include any need marked dropped or partly met, and the first field test if nothing is field-tested yet>
```

Rules: keep it short and scannable; label every claim; cite sources; no weighted scores; do not claim results from probes that were not run; do not add new facts that are not in the ledger or `probes/`. Label each action step *proposed* unless it was already tested. Actions may sequence what the run found; they may not introduce new facts, prices, or claims.

---

## `content.md` contents

```markdown
## Moments
- [pass] what happened | type: friction / surprise / cross-domain find / kill / failure / result | label: …

## Loop Log
- Pass 1: <what the idea looked like> → Pass 2: <how it changed> → Pass 3: <what the probe showed>
  (one short line per pass; shows how going around changed the answer)

## Civilization Bug Report
CIVILIZATION BUG REPORT #<n>
AFFECTED SYSTEM: …
EXPECTED BEHAVIOR: <what people reasonably want, not the proposed fix>
ACTUAL BEHAVIOR: <the tolerated default, with its cost>
STATUS: <proposed / desk-tested / field-tested, plus the next step>

## Quips (3–5)
- …

## 20s script
00–03 … / 03–06 … / 06–09 … / 09–13 … / 13–16 … / 16–20 REVOLUTIONIZE ANYTHING. Free. Bring your own AI.

## Image/quip cards (1–3)
- PRINCIPLE / line
```

Rules:
- Build only from real ledger moments; keep labels.
- Write for a stranger scrolling: plain words, one idea per line, no insider codes or unexplained jargon, no hype words ("unlock", "game-changer").
- Each beat of the 20s script must be readable aloud in its seconds (about 8–12 words).
- Numbers in public lines keep their label's honesty: a desk-tested or estimated figure is not stated as proven.
- Generate several variants, then keep only the sharpest. Publishing is a human decision.

---

## `report.json` and `report.html`

Write `report.json` in the run folder, following the schema in the comment above the `<script id="run-data">` block in `templates/report.html`. Then render the report:

```
python3 scripts/render_report.py <run folder>/report.json <run folder>/report.html
```

If you cannot run scripts, copy `templates/report.html` to the run folder and replace the JSON inside its `run-data` block with `report.json`.

The report has a 30-second summary at the top (starting friction, the breakthrough, absurdity test, what disappears, whole-problem check, and the first move this week) and five tabs: Solution & Steps, Path Forward, Loop & Kills, Evidence & Receipts, and Spread & Content Pack. The Path Forward tab is omitted when `action_path` is empty.

Rules:
- Use only facts from `RUN.md`, `handoff.md`, `content.md`, and `probes/`. No new facts or numbers.
- Copy quotes, quips, the bug report, and the script verbatim from the run files.
- Put every source URL from `probes/` in the Evidence tab, with its check status: `opened`, `excerpted`, or `recalled`.
- Include every killed, parked, or superseded idea with why it died and what it taught.
- The breakthrough in `summary.answer` is the same two sentences as "The answer" in the user summary below.
- Put the Actionable Path Forward in `action_path`, and set `summary.firstMove` to the same first move as the user summary. Steps are *proposed* unless already tested.

---

## 30-second User Summary Response

After the files are written, reply to the user with this fixed, compact shape. Plain words, no jargon the user did not use, and no new facts.

```markdown
**The answer:** <two plain sentences: what survived and the core mechanism.>

**What disappears:** <3–6 short items the old way required, separated by · >

**Whole-problem check:** <n> met · <n> partly met · <n> dropped — <partly met or dropped needs named, a few words each>

**Evidence:** <proposed / desk-tested / field-tested> · <n> passes · <status>. **Next real test:** <one sentence.>

**First move this week:** <one zero-permission action from the user's position> *(proposed)*

**Files:** `report.html` (open in a browser) · `handoff.md` · `content.md`
```

If the run ended killed or budget hit, say so in "The answer" and describe what was learned instead of a solution.

---

## After handoff

Update the final `RUN.md` header status to `handed off` and set **Next** to `—`.
