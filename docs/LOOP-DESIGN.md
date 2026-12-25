# Loop design

This document explains how the Revolutionize Anything loop works and why it is built this way. For day-to-day use, see the [README](../README.md) and the prompts in [`prompts/`](../prompts/).

## Why a loop

A single heavy pass tends to lock in its first framing of the problem. Several short passes let evidence, and the ideas themselves, correct that framing. Each pass sees what the last one learned.

So the loop is the engine. A run is a few short passes over **one compact ledger**, `RUN.md`. Each pass is light, ends with something usable, and leaves the next pass better informed.

In plain words:

> Go around a few times. Look closely. Start with the big picture. Combine jobs. Keep what you learn, including what failed. Check the overlooked edges. Make sure every round produces something. Stop when another round stops changing the answer.

The three guiding questions:

> **What do people put up with? → What would make the old way look absurd? → How does it spread without us?**

## The five beats of a pass

Every pass runs the same five beats. Only the altitude and the emphasis change.

| Beat | What happens | Budget |
|---|---|---|
| **1. Observe** | Read the ledger, including the user's context and edges from intake. Note what the last pass's yield or probe changed. Look at anything new from reality. | Read only the ledger |
| **2. Diverge** | Generate at the current altitude. Mine the user's existing edges first. Include at least one edge item and, from pass 2 on, at least one idea that combines jobs. | Up to about 5 new or revised items |
| **3. Challenge** | Try to break each item: the absurdity test, comparison with the baseline, necessity vs. convention, accessibility, and the safety gate. Reality checks beat opinion. | Short reasons only |
| **4. Yield** | Record the pass's usable output: a sharper problem, a kill with its reason, a probe to run, a result, or a unit someone else can reproduce. Run the probe now if it is cheap. | One yield line plus evidence |
| **5. Update & decide** | Update the ledger in place: survivors, kills with reasons, open questions, content moments, and this pass's line under *Yield per pass*. Before stopping, run the whole-problem check. Then decide: next pass, repeat this pass once, or stop. | Ledger about 150 lines and 1,400 words at most |

A pass should feel like a working session, not a report. A desk pass takes minutes. A pass with a physical probe can take hours or days.

## Pass progression

The default is 3 working passes plus a handoff. A 4th working pass is allowed when the stop check says the picture is still moving. The hard cap is 5 passes.

| Pass | Name | Altitude | Main job | Required yield |
|---|---|---|---|---|
| **1** | **Survey & Pattern** | Patterns and mechanisms only | Observe the friction and who has it. State the real objective without naming any tool. Separate necessity from convention. Collect patterns from other fields and from the edges. | A one-sentence real objective, plus 3–5 candidate patterns, each with the assumption it challenges |
| **2** | **Stress & Stack** | Patterns, moving toward structure | Attack the survivors. Combine jobs, merge steps, turn outputs into inputs. Check the edges again. Kill weak candidates with reasons. Pick 1–2 to probe. | 1–2 survivors, a kill list with reasons, and a probe plan with a baseline and a kill criterion |
| **3** | **Probe & Yield** | Details, only for survivors | Run the smallest probe. Measure against the baseline. Record what happened, including failures. Let the result change the design or the objective. | A result or documented failure, labeled *desk-tested* or *field-tested*, and the revised survivor |
| **4** *(if needed)* | **Refine** | Details | Only if pass 3 changed the picture or the probe was inconclusive: adjust and probe again, smaller. | A confirmed or killed survivor |
| **Last** | **Package & Hand off** | Reproducible unit | Turn the survivor into something a stranger can reproduce. Add the give-away vs. sell split, the Actionable Path Forward, the content pack, and the report. | `handoff.md`, `content.md`, `report.json`, `report.html`, and the 30-second summary |

## Permaculture principles as mechanics

The principles shape how the loop works. They are not vocabulary users have to learn. Public text uses the plain wording in the right-hand column.

| Principle | How it works in the loop | Plain wording |
|---|---|---|
| **Observe & interact** | Every pass starts from observation, not ideas. Pass 1 observes the friction and the people. Later passes observe what the last probe or test actually showed. A cheap probe is allowed in any pass. | "Look first. Let reality push back early." |
| **Design from patterns to details** | Pass 1 works only at the level of patterns and mechanisms. No dimensions, parts lists, or specs until a pattern survives a pass. | "Big picture first. Details only for what survives." |
| **Integrate rather than segregate / stack functions** | From pass 2, every surviving candidate is checked for stacking: can one element do two jobs, can two steps merge, can an output or waste stream become an input elsewhere? Deleting steps is usually what makes the old way look absurd. | "Combine jobs so steps disappear." |
| **Catch & store energy / produce no waste** | Everything goes into one ledger: friction, patterns, candidates, kills with reasons, probe results, surprises. Killed ideas stay, because their reasons stop the next pass from retrying them and often seed a better idea. Byproducts are logged as content moments. | "Keep what you learn, including what failed." |
| **Use edges & value the marginal** | Each pass looks at the edges at least once: seams between domains, unused materials and spaces, people left out by the current way, off-cuts and waste, and skills people already have but don't count. | "Check the overlooked edges." |
| **Obtain a yield** | A pass isn't finished until it produces a usable yield. If it produced none, it is rerun smaller, not extended. | "Every round produces something." |
| **Apply self-regulation & accept feedback** | Each pass has a budget. Each pass ends with a feedback check: did the yield change the picture? Stop rules end the run when it converges or the budget runs out. | "Stop when another round stops changing the answer." |

## One compact ledger

A run is a folder with one ledger and a few small extras.

```
runs/<run-id>/
├── RUN.md          # the ledger: the only file every pass reads and updates
├── snapshots/      # optional copies of the ledger after each pass
├── probes/         # notes, measurements, and sources from probes (linked from RUN.md)
├── handoff.md      # written once, at handoff
├── content.md      # content pack assembled at handoff from ledger moments
├── report.json     # the run's facts in the report schema
└── report.html     # interactive dark report rendered from report.json
```

The agent rereads one short state instead of several long documents, so each pass costs less and stays anchored to the current objective. A person can see the whole run at a glance. The ledger is also the evidence trail and the source for the content pack. The short pass log stays outside `RUN.md`, in the agent's reply. Each pass's yield stays inside, under *Yield per pass*.

The template is [`templates/RUN.md`](../templates/RUN.md).

## Rules that keep results honest

1. **Observe before inventing.** Each pass starts from the ledger and from reality.
2. **No solutions before the objective is stated** in pass 1.
3. **Stay at pattern altitude in pass 1.** No dimensions, parts lists, brands, or specs in candidates until a pattern survives. Real costs and times of the old way belong in the baseline.
4. **The absurdity test.** Every candidate must finish: *"After this, doing it the old way looks absurd because ___."* If the blank only fits "a bit faster or cheaper," it is incremental. Label it honestly or kill it.
5. **Name what disappears.** Each candidate says which step, tool, cost, or dependency it removes, and which jobs it combines.
6. **Candidates must differ in mechanism,** not styling or materials.
7. **Baseline comparison required.** State what the old way costs in time, money, effort, or dependency, and compare.
8. **Kill criteria first.** Write what result would disprove the idea before probing it.
9. **Label every claim** *documented* (source named), *firsthand*, *proposed*, *desk-tested* (checked against sources, rules, quotes, or math, with the kill criterion written first; say whether each source was opened, excerpted, or only recalled), or *field-tested* (a live transaction, prototype, measurement, or real-world execution). A claim with no source is *proposed*. Never let *desk-tested* read as *field-tested*.
10. **Prefer accessible over advanced.** A clever solution that needs proprietary parts or specialists loses to a simpler one people can reproduce, unless the gain is overwhelming.
11. **Safety, legality, and feasibility are gates, not scores.** There is no weighted "revolutionary potential" score.
12. **Budgets hold.** At most about 5 new or revised items per pass, at most 5 open questions, a ledger of at most about 150 lines and 1,400 words, at most one repeat of a pass, and at most 5 passes. Overflow goes to `probes/`.
13. **Every pass yields.** A pass with no usable yield is rerun smaller, not padded.
14. **Never delete kills.** Record the reason.
15. **Beware the generic fix.** If a candidate only adds a tool, intermediary, or organization on top of the current way, without removing a real step, cost, or dependency, challenge it.
16. **Solve the whole problem.** Don't quietly narrow the objective to fit the easiest candidate.
17. **No new facts at handoff.** The handoff, content pack, and report use only what is in the ledger and `probes/`.

## Stop rules

- **Whole-problem check (before any stop):** compare the leading candidate with the **starting friction**, not only the current objective. List each need in the friction, plus any stated **must-keeps**, and mark each *met*, *partly met*, or *dropped*, with one reason. If the objective was rewritten in a way that dropped a need, say so. A dropped need is either a reason for one more pass or an open question for the handoff. It is never silently omitted.
- **Converged:** the last pass did not meaningfully change the objective, the leading candidate, or the kill list; the leading candidate has a desk-tested, field-tested, or clearly testable yield; and the whole-problem check is recorded. Go to handoff.
- **Killed:** every candidate failed its kill criterion. Report it honestly. The ledger and its content moments are still a yield. Go to handoff.
- **Budget hit:** 5 passes done, or the starting time budget is used up. Report the current state and the next best probe.
- **Repeat rule:** a pass may be repeated at most once before moving on.

## Intake modes

Intake is optional and runs before Pass 1. It shapes the starting friction around the person running it. A blank-slate or global run is valid and loses nothing. See [`prompts/intake.md`](../prompts/intake.md).

Four fields: **Friction**, **Lane / business / niche**, **Existing edges**, and **Hard boundaries & must-keeps**.

| Mode | When | What the agent does |
|---|---|---|
| **Memory-aware** | The agent is the user's daily driver and has memory, earlier conversation, or workspace context | Pre-fills the four fields from what it knows, marks inferred lines *(inferred)* and unknown lines `?`, shows a 4-line summary to confirm or tweak, and asks only about genuinely missing or ambiguous fields (0 questions if clear, at most 1–2 otherwise). |
| **Brief** | The user pastes the 4-line brief | Uses the filled lines. Blank lines mean skipped. In memory-aware mode, blank lines are filled from context and confirmed. |
| **Fresh chat** | A stateless chat with no context about the user | Asks up to four questions in one message, leaving out anything already answered. "Skip", "blank slate", or no answer means blank slate / global. |

The intake writes two blocks into the ledger: *Starting friction* (unchanged, in the user's words) and *User context & edges*. During passes, Beat 1 reads that context, Beat 2 mines the user's existing edges first, and the whole-problem check grades stated must-keeps alongside the starting friction. The intake never invents a lane, edge, or boundary.

## Handoff and the Actionable Path Forward

The handoff turns the result into something a stranger can understand, judge, and reproduce. It adds an **Actionable Path Forward**, written from the user's position, or for an ordinary person who does not control the whole system when the run is blank slate:

- **This week (days 1–7, cheapest proof):** 1–3 actions that need no one's permission and test the riskiest assumption.
- **First 30 days (first real yield):** the minimum working pilot, prototype, or first deal, with a go/kill check.
- **Days 31–90 (compound & spread):** package the proof, publish the first byproduct, and tie it to give away vs. sell.
- **Entry wedge:** what a builder, buyer, or operator in the niche can do without waiting on institutions.

Steps are labeled *proposed* unless tested. The 30-second summary the user receives includes a **First move this week** line.

## Report architecture

- [`templates/report.html`](../templates/report.html) is a single offline file with no CDN and a restrained dark style.
- All run data lives in one `<script id="run-data" type="application/json">` block. [`scripts/render_report.py`](../scripts/render_report.py) injects a run's `report.json` into that block and escapes `<` so strings cannot break out of the script. It has no dependencies and checks that the embedded JSON round-trips.
- The top of the report is a 30-second summary: starting friction, the breakthrough, the absurdity test, what disappears, the whole-problem check, and the first move this week.
- Five tabs: **Solution & Steps**, **Path Forward**, **Loop & Kills**, **Evidence & Receipts**, and **Spread & Content Pack**. The Path Forward tab and the first-move strip are hidden when `action_path` is absent, so older reports still render.
- The Evidence tab lists source URLs with whether each was opened, excerpted, or recalled, and keeps the claim labels.

## How success is judged

Something has been revolutionized when people who meet the old way afterward find it needlessly hard, costly, or restrictive, and when others reproduce the new way without the people who built it. The loop doesn't promise that outcome. It makes the attempt systematic, iterative, and checkable.
