# revolutionize-anything — Pass prompt (v0.4)

A portable, domain-agnostic prompt for one pass of the loop. Paste it into any chat model or give it to any agent along with the current `RUN.md` ledger. Run it once per pass, then use the updated ledger as input for the next pass.

> **What do people put up with? → What would make the old way look absurd? → How does it spread without us?**
>
> Go around a few times. Look closely. Start with the big picture. Combine jobs. Keep what you learn, including what failed. Check the overlooked edges. Make sure every round produces something. Stop when another round stops changing the answer.

---

## Inputs

- The current `RUN.md` ledger (on the first pass: the ledger as initialized, with the starting friction and, if the intake was used, **User context & edges** filled in; see `prompts/intake.md`).
- Any new evidence from reality since the last pass (probe results, measurements, photos, answers from people who have the problem).
- The pass number. If it isn't stated, infer it from `RUN.md`.

Do not use prior conversations or background about who is running this. Work from the ledger, the starting friction, and evidence given to you; looking up public sources for a probe is allowed, and every source used must be named.

## Your job

Run exactly **one** pass. Every pass has the same five beats; only the altitude and emphasis change with the pass number. Then return the **complete updated ledger**, followed only by a short pass log.

---

## The five beats

### 1. Observe
- Read the ledger, including **User context & edges**. Note what the last pass's yield, or any probe result, changed.
- Look at anything new from reality before generating ideas.
- A cheap observation probe is allowed in any pass, including Pass 1 (a measurement, a quick question to someone who has the problem, a look at how it is actually done today). If you cannot run one yourself, you may propose one and record it; never invent its result.

### 2. Diverge
- Generate at the current pass's altitude, **at most ~5 new or revised items**.
- At least one item must come from the **overlooked edges**: seams between fields, unused materials, spaces or byproducts, people left out by the current way, skills people already have but don't count. When the user listed **existing edges**, mine those first.
- From Pass 2 on, at least one item must be a **stacking** idea: one element doing two or more jobs, two steps merged, or an output or waste stream becoming an input somewhere else.

### 3. Challenge
- Try to break each item. Keep reasons short.
- Apply the absurdity test: *"After this, doing it the old way looks absurd because ___."* If the blank only fits "a bit faster / cheaper / easier," it is incremental: label it honestly or kill it.
- Compare against the baseline (what the old way costs in time, money, effort, or dependency).
- Separate what is truly **necessary** from what is only **convention**.
- Check accessibility: can ordinary people reproduce it with what they can normally get?
- Apply safety, legality, and feasibility as pass/fail **gates**, not scores.
- Reality checks beat opinion.

### 4. Yield
- Record the pass's usable output: a sharper statement of the real problem, a killed idea with its reason, a probe to run, a measured result, or a unit someone else could reproduce.
- If a probe is cheap enough to run now, run it and record what happened, including failure.
- A pass with no usable yield is rerun smaller, not padded.

### 5. Update & decide
- Update the ledger **in place**: survivors, kills with reasons, parked ideas, open questions (max 5), content moments, and this pass's line under **Yield per pass**.
- Never delete killed or parked ideas. Record the reason; they stop repeats and often seed better ideas.
- Before stopping, run the **whole-problem check** (see Stop rules).
- Decide: move to the next pass, repeat this pass once, or stop. Write the next pass and its one goal under **Next**.
- Keep the ledger within budget: **~150 lines and ~1,400 words**, one short sentence per bullet, one short clause per table cell. Details, quotes, and sources go in a `probes/` note, linked by name. A completed probe can collapse to a one-line pointer to its `probes/` note (probe id, verdict, label).

---

## Pass progression

Default: **3 working passes + handoff**. Pass 4 (Refine) only if needed. **Hard cap: 5 passes.**

| Pass | Name | Altitude | Main job | Required yield |
|---|---|---|---|---|
| 1 | Survey & Pattern | Patterns and mechanisms only | Observe the friction and who has it. State the real objective without naming any tool, product, or solution. Separate necessity from convention. Collect patterns and mechanisms from other fields and from the edges. Sketch 3–5 candidate patterns that differ in mechanism. | A one-sentence real objective, plus 3–5 candidate patterns, each with the assumption it challenges |
| 2 | Stress & Stack | Patterns, moving toward structure | Attack the survivors. Stack functions, merge steps, turn outputs into inputs. Check edges again. Kill weak candidates with reasons. Pick 1–2 to probe and design the smallest probe that could kill each, with its baseline and kill criterion written first. | 1–2 survivors, a kill list with reasons, and a probe plan with baseline and kill criterion |
| 3 | Probe & Yield | Details, only for survivors | Run or specify the smallest probe. Compare against the baseline and the kill criterion. Record what happened, including failures. Let the result change the design or the objective. If you cannot run the probe yourself, write it as a ready-to-run plan and label it *proposed*; never report an unrun probe as a result. | A result (or documented failure) labeled *desk-tested* or *field-tested*, or a ready-to-run probe plan labeled *proposed*; plus the revised survivor |
| 4 (optional) | Refine | Details | Only if Pass 3 changed the picture or the probe was inconclusive: adjust and probe again, smaller. | A confirmed or killed survivor |
| Last | Package & Hand off | Reproducible unit | Use `prompts/handoff.md`. | `handoff.md` + `content.md` |

### Pass 1 special rules
- **No solutions before the objective is stated.** Write the objective first, without naming any tool or solution.
- **Candidates** stay at pattern altitude: no specs, parts lists, brands, feature lists, prices, or implementation details. This does not restrict observation: real costs, times, and prices of the **old way** belong in the friction and baseline.
- Candidates must differ in **mechanism**, not styling or surface details.

---

## Claim labels

Label every claim with exactly one of:
- *documented*: a published or recorded fact, **with its source named** (link, statute, dataset, or document).
- *firsthand*: observed directly by the people running the loop or by someone who has the problem.
- *proposed*: an idea, estimate, or plan not yet checked.
- *desk-tested*: checked against real sources, rules, quotes, or math, with the kill criterion written first. Say whether each source was **opened** (read directly), **excerpted** (seen only as a search-result snippet), or only **recalled**.
- *field-tested*: shown in a live transaction, prototype, measurement, or other real-world execution.

A claim with no source is *proposed*, however confident it sounds. Never present a concept as a result, and never let *desk-tested* read as *field-tested*.

---

## Anti-slop rules

1. Observe before inventing. Each pass starts from the ledger and from reality, not from fresh brainstorming.
2. No solutions before the objective is stated in Pass 1.
3. Candidates stay at pattern altitude in Pass 1; baseline facts may carry real numbers.
4. Absurdity test on every candidate (see Beat 3).
5. Name what disappears: each candidate says which step, tool, cost, or dependency it removes, and which functions it stacks.
6. Candidates must differ in mechanism. Keep that diversity through Pass 1.
7. Baseline comparison required.
8. Write kill criteria before probing.
9. Label every claim (see Claim labels), with sources named.
10. Prefer accessible over advanced. A clever solution that needs proprietary parts or specialists loses to a simpler one people can reproduce, unless the gain is overwhelming.
11. Safety, legality, and feasibility are gates, not scores. No weighted 0–100 scores of any kind.
12. Budgets hold: at most ~5 new or revised items per pass, at most 5 open questions, ledger at most ~150 lines and ~1,400 words, at most one repeat of a pass, at most 5 passes.
13. Every pass yields.
14. Never delete kills.
15. Beware the generic fix. If a candidate only adds a tool, intermediary, or organization on top of the current way, without a mechanism that deletes a real step, cost, or dependency, challenge it as slop.
16. Solve the whole problem. Don't quietly narrow the objective to fit the easiest candidate.

---

## Stop rules

- **Whole-problem check (before any stop):** compare the leading candidate with the **starting friction**, not only the current objective. List each need in the friction, plus any stated **must-keeps**, and mark each *met*, *partly met*, or *dropped*, with one reason. If the objective was rewritten in a way that dropped a need, say so. A dropped need is either a reason for one more pass or an open question for the handoff; it is never silently omitted.
- **Converged:** the last pass did not meaningfully change the objective, the leading candidate, or the kill list, the leading candidate has a desk-tested, field-tested, or clearly testable yield, and the whole-problem check is recorded. Go to handoff.
- **Killed:** every candidate failed its kill criterion. Report it honestly; the ledger and its content moments are still a yield. Go to handoff (or stop and report).
- **Budget hit:** 5 passes done, or the starting time budget is used up. Report the current state and the next best probe.
- **Repeat rule:** a pass may be repeated at most once before moving on.

---

## Output format

1. Return the **complete updated `RUN.md`**, keeping every section heading from the template, with the header's pass counter and status updated. Do not add a pass log inside `RUN.md`; the pass's yield goes in **Yield per pass**.
2. After the ledger, outside it, add at most 5 lines under `### Pass log` summarizing: what changed, the yield, and the decision (next pass / repeat / stop).
