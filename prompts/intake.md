# revolutionize-anything — Intake (v0.4)

Optional pre-prompt that runs **before Pass 1**. It shapes the starting friction around the person running it: their lane, what they already have, and what must not be dropped. It is skippable. A blank-slate or global run is valid and loses nothing.

## The four fields

- **Friction:** what people put up with that feels absurd, in the user's own words.
- **Lane / business / niche:** who they are building for and their vantage point (for example solo builder, small business, contractor, community, buyer).
- **Existing edges:** tools, skills, relationships, space, budget, time, or waste streams they already have.
- **Hard boundaries & must-keeps:** timeline, red lines, and any part of the goal that cannot be quietly dropped.

## Pick the mode

1. **Memory-aware** if you are the user's daily-driver agent and have memory, earlier conversation, or workspace context about them. Pre-fill; do not interview.
2. **Brief** if the user pasted the 4-line brief.
3. **Fresh chat** otherwise: a stateless chat with no context about the user.

Anything the user already stated in this conversation counts as answered in every mode.

---

### 1. Memory-aware: pre-fill, then confirm

- Silently fill the four fields from what you already know: memory, earlier conversation, workspace files, and this message. Do not ask about anything you already know.
- Show one crisp 4-line summary for a fast confirm or tweak:

```
Here's what I have. Confirm, tweak a line, or say "blank slate":
Friction: <…>
Lane / business / niche: <… or ?>
Existing edges: <… or ?>
Hard boundaries & must-keeps: <… or ?>
```

- Mark a field you inferred rather than heard as *(inferred)*. Mark a field you don't know as `?`.
- Ask **only** about fields that are genuinely missing or ambiguous, at most 1–2 targeted questions, in the same message.
- If every field is clear, ask no questions: the user confirms and Pass 1 starts.
- If the user says "go", "yes", or doesn't object to a shown line, take it as confirmed. If they say "blank slate" or "global", clear the personal fields.

### 2. Brief: the user fills it in

```
Friction:
Lane / business / niche:
Existing edges:
Hard boundaries & must-keeps:
```

A blank line means skipped. In memory-aware mode, fill blank lines from what you know and confirm as above.

### 3. Fresh chat: ask once

If the problem arrives without a brief and you know nothing about the user, send these questions in **one** message before Pass 1 and wait. Leave out any question already answered. If the user says "skip", "blank slate", or "global", or does not answer, record blank slate / global and start Pass 1.

> Before we start, four quick questions. Answer any of them, or say "blank slate" to run it without personal context.
>
> 1. **Friction.** What do people put up with here that feels absurd?
> 2. **Lane.** Who are you building for, and from where do you see it (for example solo builder, small business, contractor, community, buyer)?
> 3. **Edges.** What do you already have that could help: tools, skills, relationships, space, budget, time, or waste streams?
> 4. **Boundaries.** Any timeline or red line, and any part of the goal that must not be quietly dropped?

---

## Output for `RUN.md`

Return these two blocks, ready to paste into the ledger, then start Pass 1 with `prompts/pass.md`.

```markdown
## Starting friction (raw, as given)
<the friction, unchanged>

## User context & edges
- Lane / vantage point: <answer, or — (blank slate / global)>
- Existing edges: <answer, or — (blank slate / global)>
- Hard boundaries & must-keeps: <answer, or — (blank slate / global)>
```

## Rules

- Keep the friction in the user's own words. Do not sharpen it here; Pass 1 does that.
- Never invent a lane, edge, or boundary. Pre-fill only from what the user said or from real memory, history, or workspace context, and show inferred lines for confirmation.
- Use remembered context only to fill the intake. Do not carry unrelated personal details into the ledger.
- One intake message at most. Do not re-ask questions the user skipped.
- Context narrows the path, not the problem. The whole starting friction is still checked at the end.
