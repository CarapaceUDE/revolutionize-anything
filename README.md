# Revolutionize Anything

Revolutionize Anything is an iterative, first-principles problem-solving loop for AI agents. You bring a friction that people put up with. The agent goes around a short loop a few times, and each pass builds on what the last one learned. The run ends with a reproducible answer, a short summary, a concrete next step, and an interactive report.

> **What do people put up with? → What would make the old way look absurd? → How does it spread without us?**
>
> Go around a few times. Look closely. Start with the big picture. Combine jobs. Keep what you learn, including what failed. Check the overlooked edges. Make sure every round produces something. Stop when another round stops changing the answer.

The prompts are plain Markdown. They work in any chat model or agent. No tools or accounts are required.

## Run it in one shot

Copy this into your AI agent (replace the `<...>` line) to have it pull the repo and run the whole workflow for you:

```text
Use https://github.com/CarapaceUDE/revolutionize-anything to help me solve this problem:
<describe the friction or problem you want to tackle>

1. Pull or read the repo (prompts/intake.md, prompts/pass.md, prompts/handoff.md, templates/RUN.md, templates/report.html, scripts/render_report.py).
2. Run prompts/intake.md first. If you already know my context, pre-fill what you know and only ask me about genuine gaps—wait for my quick confirmation before starting Pass 1.
3. Once I confirm, create a run folder from templates/RUN.md and run the full iterative loop using prompts/pass.md (3–4 passes, max 5) until it converges or hits a stop rule, saving longer probe notes in probes/.
4. Finish with prompts/handoff.md and scripts/render_report.py, then give me the 30-second summary, the Actionable Path Forward, and the rendered report.html.
```

## Run it in one shot

Copy this straight into your AI agent as-is (or add your problem at the bottom). It pulls the repo and kicks off the dynamic intake—if it's your daily-driver agent, it pre-fills what it already knows about you and only asks for real gaps before starting the loop:

```text
Pull or read https://github.com/CarapaceUDE/revolutionize-anything (prompts/intake.md, prompts/pass.md, prompts/handoff.md, templates/RUN.md, templates/report.html, scripts/render_report.py) and run it with me.

Start with prompts/intake.md—do NOT start Pass 1 or try to solve anything yet:
- If you already know me (memory, chat history, or workspace context), silently pre-fill the four intake fields (Friction, Lane / business / niche, Existing edges, Hard boundaries & must-keeps), mark inferred lines as (inferred) and unknowns as ?, show me the 4-line summary to confirm, and ask at most 1–2 targeted questions for real gaps.
- If this is a fresh chat with no context on me, ask the intake questions in one message (leaving out anything I already gave you) and let me say "blank slate" to skip personal context.

Once I confirm (or say "go" / "blank slate"), create a run folder from templates/RUN.md, run the iterative loop with prompts/pass.md (3–4 passes, max 5, saving longer probe notes in probes/) until it converges or hits a stop rule, then finish with prompts/handoff.md and scripts/render_report.py and give me the 30-second summary, the Actionable Path Forward, and the rendered report.html.

Problem (optional — leave blank to figure it out during intake):
```

## Quick start

1. **Intake (optional).** Give the agent [`prompts/intake.md`](prompts/intake.md) and your problem. If the agent already knows you, it pre-fills four fields (friction, lane or niche, existing edges, boundaries and must-keeps), marks anything it inferred, and shows a 4-line summary for you to confirm. It asks only about real gaps. In a fresh chat it asks up to four questions in one message. Say "blank slate" to skip personal context.
2. **Start the ledger.** Copy [`templates/RUN.md`](templates/RUN.md) to `runs/<your-run>/RUN.md` and paste in the starting friction and the intake result.
3. **Run the loop.** Give the agent [`prompts/pass.md`](prompts/pass.md) with the current ledger, once per pass. Each pass reads and updates the one ledger file. The default is 3 working passes, a 4th if the answer is still moving, and a hard cap of 5. Longer probe notes go in `probes/`.
4. **Hand off.** When the run converges, is killed, or hits its budget, give the agent [`prompts/handoff.md`](prompts/handoff.md) with the final ledger. It writes:
   - `handoff.md`: the result, how to reproduce it, evidence, gates, and an **Actionable Path Forward** (this week, first 30 days, days 31–90, and an entry wedge).
   - `content.md`: a small content pack built from moments logged during the run.
   - `report.json` and `report.html`: an interactive dark-theme report.
   - A **30-second summary** reply, including the first move this week.
5. **Render the report** (optional if the agent already did):

   ```bash
   python3 scripts/render_report.py runs/<your-run>/report.json runs/<your-run>/report.html
   ```

   Then open `report.html` in a browser. It is a single offline file.

## Repo layout

```
revolutionize-anything/
├── README.md
├── LICENSE                  # MIT License
├── prompts/
│   ├── intake.md            # optional intake: memory-aware, brief, or fresh chat
│   ├── pass.md              # one pass of the loop (five beats)
│   └── handoff.md           # final package: handoff, content pack, report, summary
├── templates/
│   ├── RUN.md               # the ledger template
│   └── report.html          # dark report template with one embedded JSON block
├── scripts/
│   └── render_report.py     # injects report.json into templates/report.html
├── docs/
│   └── LOOP-DESIGN.md       # why the loop is built this way
└── runs/
    └── 001-local-power/     # flagship showcase run
```

## Flagship showcase: local-first power

[`runs/001-local-power/`](runs/001-local-power/) runs the loop on this friction: *"Power grid transmission lines cannot keep up, and we need a local-first solution for power generation within 5 years globally."*

The run took 4 passes and converged at the desk-tested level. Nothing in it is field-tested yet.

- Read the result: [`runs/001-local-power/handoff.md`](runs/001-local-power/handoff.md)
- See the interactive report: open [`runs/001-local-power/report.html`](runs/001-local-power/report.html) locally in a browser.
- Follow the loop pass by pass: [`runs/001-local-power/snapshots/`](runs/001-local-power/snapshots/) and the final ledger [`runs/001-local-power/RUN.md`](runs/001-local-power/RUN.md). Probe notes are in [`runs/001-local-power/probes/`](runs/001-local-power/probes/).

## Design

[`docs/LOOP-DESIGN.md`](docs/LOOP-DESIGN.md) covers the five beats of a pass, how permaculture design principles shape the mechanics, the stop rules, the intake modes, and how the report is built.

## License

Released under the **MIT License**. See [`LICENSE`](LICENSE).

Built by [carapaceai.org](https://carapaceai.org).
