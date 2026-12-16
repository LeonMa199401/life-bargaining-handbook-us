# Issue Card Template (criteria shell)

> A card is a **shell**, not an answer: it says *what to look up* and *what to do in what order*.
> **No state-specific numbers** (no "21 days", no "$12,500" — those are retrieved at run time via `protocols/state-data-protocol.md`).
> Copy this file, fill every field, append to `criteria/us-criteria-62.md` as `## US-NN · <short name>`, then open a PR.

---

## US-NN · <Title: the question as the user says it, not as the statute says it>

> **Topic tag** · `<employment | housing | consumer | privacy | platform | procedure | public>`
> **Federal anchor** · `<statute / agency rule — with source tag>`
> **Pull** · `<two gates: subject × counterparty — what must be true to pull this card>`

**Rule**
<The logic of the criterion in 2–6 lines. What the law says *in the federal/structural layer* and how the state layer plugs into it. NO state numbers. If the answer depends on a clock or cap, say which slot it goes into, not the figure.>

**Why**
<Why this is the lever; why a naive answer ("just sue", "just call HR") is wrong here.>

**Five-slot shell** (what the state lookup must fill)
- `coverage` — who is covered / who owes / what is outside?
- `clock` — deadline + what starts it (statutory period / trigger)
- `amount` — damages, multiples, caps
- `procedure` — notice / hearing / filing order / agency
- `exception` — when the rule does not apply / when it fails

**Three actions, in order**
1. <do this first — usually freeze the clock or the evidence>
2. <then this — the written step, citing the right hook>
3. <escalation — small claims / agency / court — with the tag of what decides>

**When it fails**
- <failure 1 — the most common way this card doesn't apply>
- <failure 2 — a different state layer / a pre-condition missed>
- <failure 3 — a rule status issue (check `protocols/rule-status-register.md`)>

**Sources** (tags: ✅ read primary · 🟢 case · 🟡 official guide / multi-source secondary · ⚪ unverified)
- <citation> <tag>
- <citation> <tag>

**State lookup** (keep numbers out — the five-slot shell above is the only parameter block)
- `code-map`: `<state → code · chapter>` (row in `code-maps/code-map-51.md`)
- `lookup`: `protocols/state-data-protocol.md` §2 (locator) → §3 (five slots); worked examples live in `protocols/state-base-cards.md`

---

### 3 regression questions (required — copy into the PR description too)

A card without test questions is a claim without evidence. Provide three, in plain English, as a user would ask:

1. **Normal** — the expected pull is this card; expected five slots fillable from one state card.
2. **Should NOT pull** — looks similar but fails a gate / is a different arena; state what it should pull instead (or "no rule").
3. **Edge** — the exception or the clock trap (e.g. deadline passed; small-claims carved out; wrong state/jurisdiction).

For each: the expected **Pull** (card ID or "no rule") and expected **one-line judgment**.

```
Q1: <question>
   Expected pull: US-NN · judgment: …
Q2: <question>
   Expected pull: <other card / no rule> · judgment: …
Q3: <question>
   Expected pull: US-NN (when it fails branch) · judgment: …
```

---

### Self-check before submitting

- [ ] No state-specific numbers anywhere in the card.
- [ ] Every fact carries a source tag; `✅` only if you read the primary text.
- [ ] `When it fails` has at least one real condition (not decoration).
- [ ] `Three actions` are in order and do not depend on a number.
- [ ] 3 regression questions present; Q2 genuinely tests the gate.
- [ ] If the rule is recent (<3 yrs) or litigated, check `protocols/rule-status-register.md` and note its status in **When it fails**.
