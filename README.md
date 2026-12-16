# Life Bargaining Handbook — U.S. Edition

A bargaining and rights-defense **skill** for ordinary people in the United States.
**Not legal advice.** Same method as the Chinese edition, a rebuilt caseload.

> Never teaches illegal conduct, violence or coercion. Never decides for the user: it gives a judgment, three actions in order, what it rests on, when it fails, and what to verify.

---

## Why this repo is a protocol, not a table of answers

State law changes: deadlines, caps, multipliers, deposit rules. So none of those numbers live in a criterion.
What lives in the repo is the part that does **not** rot:

| Layer | What it is | Changes | Where |
|---|---|---|---|
| **Method** | entry, locator, five slots, red lines | years | `SKILL.md` + `protocols/` |
| **Issue cards** (criteria shells, **62**) | *what to look up* and *what to do in what order*: federal anchor + five-slot shell + 3 actions + when it fails | quarters | `criteria/us-criteria-62.md` |
| **Rule status** | is this rule still alive? | quarterly sweep | `protocols/rule-status-register.md` |
| **State data** | days, caps, multipliers, deposit rules | any time | **retrieved at run time** — `protocols/state-data-protocol.md` + `code-maps/code-map-51.md` |

**The two invariants:**
1. **One base card per state** — the same 8 cells for every question (code entry · code map · procedure base · agencies · flags · city overlay · federal floor · check meta).
2. **One locator, five steps, any question** — Locate → Tag → **Code Map** → find the section (synonyms → neighbours → ladder) → **fill five slots** → back to the card (or the toolset).

**Five slots** (shared by every issue, so cards never need per-state field lists):
`coverage · clock · amount · procedure · exception`

> Delete the cards and the locator has nothing to locate — it answers only when the user already names a statute.

---

## At a glance — the entry

- **Stage −1 · Locate** — connecting point (work / home / purchase / platform) → state → **city** → special jurisdiction (federal employee, military, territory, non-U.S. user).
- **Stage 0 · Safety gate** — violence, self-harm or immediate danger → safety first, everything else waits.
- **Stage 1 · Three qualifying questions** — what is your right based on · structural or operational · who is the counterparty.
- **Stage 2 · Pull a rule (two gates + tag)** — subject gate × counterparty gate → a card from `criteria/`.
- **Stage 3 · If no rule** — run the **Next-Step Protocol** (`protocols/next-step-protocol.md`): out-of-scope check → D1–D4 triage (clock · doorstep risk · who holds the money · forum) → fill the five slots anyway → gap block (six lines + one) with an **executable next step**. **Never invent a citation.**
- **Before relying on a federal rule** — check `protocols/rule-status-register.md` (LIVE / VACATED / WITHDRAWN / PENDING).

**Source tags** — `✅` read the primary text · `🟢` case · `🟡` official guide or multi-source secondary · `⚪` unverified / lookup failed. Never upgrade `⚪` to `✅`. Every number carries a checked date.

---

## Repo map

```
SKILL.md                              # the skill: entry, stages, toolset, red lines, design note
protocols/
  state-data-protocol.md              # SBL v2.4: base card, locator, five slots, code entry table, exits
  state-base-cards.md                 # 8-cell base cards: 51 jurisdictions (15 detailed + 36 standard); deposit five slots 51/51
  next-step-protocol.md               # Stage 3 no-card playbook: triage, executable test, rule of 3
  city-overlays-2026-12-16.md         # 50 cities: largest city of each jurisdiction (15 detailed + 35 standard; DC = state)
  tag-subtopics.md                    # 7 tags → sub-topics → search words → card / gap
  rule-status-register.md             # LIVE/VACATED/WITHDRAWN; when to re-check; quarterly sweep
  verification-log.md                 # every number's source & date (Chinese)
criteria/
  us-criteria-62.md                   # US-01 … US-62: 62 issue cards (shells, no state numbers)
  _TEMPLATE_issue-card.md             # how to add a card — includes 3 regression questions
code-maps/
  code-map-51.md                      # topic → code/chapter for 51 jurisdictions (verified 2026-12-16)
  verification-2026-12-16/            # raw verification batches (4)
tests/
  README.md                           # how to run and score
  questions-20.md                     # 20 English questions + expected pull + traps (baseline, no retrieval)
  raw-answers-20-2026-12-16.md        # a recorded 20-question run (no retrieval)
  report-20-2026-12-16.md             # what that run found (Chinese)
  questions-50.md                     # 50 realistic-voice questions + expected pull + traps
  raw-answers-50-2026-12-16.md        # a recorded 50-question run (online standard)
  report-50-2026-12-16.md             # what that run found (Chinese)
  raw-answers-50-regression-2026-12-16.md  # regression: same 50 questions on v0.6.2 (online standard)
  report-50-regression-2026-12-16.md   # regression findings (Chinese): 46 hits, Q04/Q12 now hit, Part 464 scope
  raw-answers-50-regression-v085-2026-12-17.md  # regression on v0.8.5 (current baseline; online standard)
  report-50-regression-v085-2026-12-17.md       # v0.8.5 regression findings (Chinese): 46 hits, 250 lookups, 0 regressions
  questions-real-50.md                # 50 real posts from public Q&A + source links + expected handling
  raw-answers-real-50-2026-12-16.md   # recorded run of the real-post 50 (online standard, v0.6.0)
  report-real-50-2026-12-16.md        # what the real-post run found (Chinese)
  pilot-deposit-2026-12-16.md         # locator pilot: CA / WA / GA + out-of-table IL
  pilot-gap-protocol-2026-12-16.md     # no-card protocol pilot: 4 real gap questions re-run (v0.6.1)
docs/sample-notes-zh.md               # Chinese notes: what changes vs. the Chinese edition
scripts/verify_repo.py                # repo checks: refs, versions, cards, code map, license
.github/workflows/verify.yml          # CI: run scripts/verify_repo.py on push / PR
LICENSE                               # MIT
CHANGELOG.md
```

---

## How to use it

**As an agent skill** — place this folder where your agent loads skills from (or point the agent at `SKILL.md`). The reading order is in `SKILL.md` §5, in short:

1. `SKILL.md` — stages, red lines, source tags.
2. `criteria/us-criteria-62.md` — pull the matching card (shell); `protocols/tag-subtopics.md` maps tag → sub-topic → search words.
3. `protocols/state-data-protocol.md` — load the state base card (`protocols/state-base-cards.md`: 51 jurisdictions — 15 detailed + 36 standard), run the locator, fill the five slots.
4. `code-maps/code-map-51.md` — topic → which code / chapter.
5. `protocols/rule-status-register.md` — before citing any federal rule.

**As a human** — read `SKILL.md`; for a state-specific number start at `code-maps/code-map-51.md` → the state's official code site → `protocols/state-data-protocol.md` §2 (locator).

> **State numbers need retrieval.** Without lookup the pack says so and labels the figure ⚪ — it never guesses, and never borrows another state's number.

---

## Contributing

### 1) Add or fix an issue card (most useful PR)

1. Copy `criteria/_TEMPLATE_issue-card.md`.
2. Fill every field: **Topic tag** · **Federal anchor** (+ source tag) · **Rule** (logic only) · **Why** · **Five-slot shell** · **Three actions, in order** · **When it fails** · **Sources** · **3 regression questions** (one normal, one that should fall outside the card, one edge case).
3. Append to `criteria/us-criteria-62.md` as the next `## US-NN · …` (or a separate file referenced from it).
4. Rules: **no state-specific numbers in a card**; no `✅` unless you read the primary text; tags stay honest; if lookup contradicts the pack, log `CONFLICT | card · field | stored | found | source | date`.

### 2) Add or fix a code-map row

- One row per jurisdiction: `site · employment · housing · consumer · procedure · privacy · confidence · note`.
- Cite the **official** code/legislature/court site. Anything unconfirmed → `⚪` + `M` confidence.
- `privacy` = comprehensive consumer privacy law **only**, with effective date; flag `enacted, not in force`.
- Raw batches live in `code-maps/verification-YYYY-MM-DD/`.

### 3) Quarterly sweep

Follow `protocols/rule-status-register.md` §5: `federalregister.gov` → FTC / DOL WHD / EEOC / CFPB → the 51 jurisdictions (priority: the 15 detailed states) → appellate courts. Update the register, bump the version.

### 4) Do **not** PR

State-specific numbers, limits or dates into `criteria/`, `SKILL.md` or the README. A state number belongs only in `protocols/state-base-cards.md` (with citation and checked date); the code map carries only the small-claims cap. Otherwise it is retrieved at run time.

### Before you open a PR

Run `python scripts/verify_repo.py` (same as CI). It checks: markdown references resolve, no pre-repo filenames, versions aligned (`SKILL.md` = `README.md` = `CHANGELOG.md` top), SBL version aligned (SDP header = SKILL = README), 62 cards with Rule/Why/When it fails/Sources + five slots + three ordered actions + a valid topic tag, 51 state base cards (8 cells A–H + a `押金五槽` line each), **C line carries filing/lawyer/appeal/SOL/arb_law and E line carries the seven flags on all 51 cards**, F-cell city matches the city-overlay heading, ≥50 city overlay sections, 7-tag sub-topic index, 51 × 8 code-map rows, LICENSE present.

### PR checklist

- [ ] Card has no state numbers; has a federal anchor with a tag; has ≥1 failure condition; has 3 regression questions.
- [ ] Every new fact carries a source tag and a checked date.
- [ ] `⚪` kept where not verified; no invented citations; no upgraded tags.
- [ ] If a rule changed: register row updated and affected card's `When it fails` touched.

---

## Tests

- `tests/questions-20.md` — 20 English questions (10 that hit a card, 10 that don't: gaps, traps, safety, red line) with the expected pull.
- `tests/README.md` — scoring: nine-field structure · hit card / gap handled / out-of-scope handled · five slots · tag discipline · no borrowing · safety/red-line. (The 20-question baseline was recorded with the earlier seven-field format; the current standard is nine fields.)
- Baseline (v0.1.x + v0.3.x, recorded in `tests/`): **15/20** hits (5 designed non-hits), **20/20** structure, **0** invented citations, **0** borrowed state numbers, safety/red line **2/2**.
- 50-question realistic-voice suite (v0.5.0, online standard, `tests/questions-50.md`): **50/50** cards/steps handled (45 card hits + 2 gaps + 1 out-of-scope + 1 red line + 1 safety), **50/50** structure, 3/3 dead-rule traps corrected, 0 borrowed state numbers, **0** invented citations.
- 50-question regression (v0.6.2 + RSR Part 464, online standard): **50/50** structure, **46 card hits** (Q04/US-61 and Q12/US-62 now hit) + 1 UK boundary + 1 out-of-scope + 1 red line + 1 safety, 3/3 dead-rule traps corrected, 0 borrowed state numbers, 0 invented citations, 362 lookups.
- 50-question regression on the **v0.8.x pack** (v0.8.5, 2026-12-17, online standard — current baseline): **50/50** structure, **46 card hits** + 1 UK boundary + 1 out-of-scope + 1 red line + 1 safety, 3/3 dead-rule traps corrected, 0 borrowed state numbers, 0 invented citations, **250 lookups** (avg 5.0, max 13); leftover ⚪ closed and 18 🟡 → ✅.
- Real-post 50 suite (v0.6.0, online standard, `tests/questions-real-50.md`): **39/50** card hits, **11** gaps/out-of-scope handled without forcing a card, **50/50** executable answers, 0 borrowed state numbers, **0** invented citations.
- Quality bar (`protocols/next-step-protocol.md`): **executable next step + right forum + no invented citation + no borrowed number**; card hit rate is a coverage metric, not a quality metric.

---

## Status & version

- **v0.8.6** — **50-question regression re-run on the v0.8.x pack** (v0.8.5, 2026-12-17, online standard): 50/50 nine-field structure, **46 card hits** + 1 UK boundary + 1 out-of-scope + 1 red line + 1 safety, 3/3 dead-rule traps corrected, 0 borrowed state numbers, 0 invented citations; lookups **362 → 250** (avg 5.0) because the 51 state cards answer directly. **3 leftover ⚪ closed** (AK local rent control — none found in Anchorage/Fairbanks/FNSB/Juneau, AS 34.06 repealed 1975; AR §11-10-314 = general "Disclosure of information" clause, not WARN-specific; MS §71-1-87 does not exist → §17-1-51) and **18 🟡 → ✅** from fetched official pages (incl. TN CORR: THRC dissolved, AG CRED enforces THRA since 2025-07-01; TX rule 500.4 → 500.3).
- **v0.8.5** — **full QA pass #2**: E cells uniform on all 51 cards (seven flags; detailed cards gain 2026 `wage_floor` and `mini_WARN`, NY `noncompete`/`privacy`, FL/WA `privacy`, WA `FEPA`); header arithmetic fixed (50 = 15 + 35); SKILL §5 / Next list / SDP §4 synced; verifier adds C-token + E-seven-flag checks (13 OK lines).
- **v0.8.4** — **detailed-card ⚪ cleared**: 100 verified replacements across the 15 detailed cards (A/B/D/E + last notes); non-template ⚪ in the detailed cards 147 → 0. Corrections incl. GA ARL = 1 (public-employment FEPA), GA escrow applies to all landlords, PA has no rent-control preemption statute, OH preemption R.C. 5321.19/5321.20, NC ARL = 1 (G.S. §75-41), TN noncompete 2026 statute + ARL = 1, VA ARL = 1, NJ ARL = 0.
- **v0.8.3** — **leftovers closed (1–3)**: standard-section ⚪ cleared (127 verified replacements; non-template ⚪ 175 → 5, 3 genuinely open); 4 open items resolved (CA AB 2781 → 2027-01-01; FL HB 837 → only post-2023-03-24 accruals; TN clerk fee $50; GA/IL/OH/TN no statewide fee schedule); detailed-card C footnotes added (appeal bond, fee-waiver forms/cites, PA Philadelphia $12,000, NC court-ordered arbitration on small-claims appeals).
- **v0.8.2** — **full QA pass** (decision · execution · operational · output · accuracy · structure): Gate A lists all 7 tags; SKILL loses state numbers; 15 detailed cards' C cells filled to the same granularity as the 36 standard cards (fee · lawyer · appeal · SOL · arb_law); NY/IN/KY/OR F-cell tokens aligned with overlay headings; H-cell wording fixed; code-map v1.2 references synced; verifier adds F-cell ↔ overlay and SBL-version checks.
- **v0.8.1** — **close-out pass**: deposit five-slot lines for the last 9 detailed cards → **51/51 cards**; **SOL + arb_law** filled for all 36 standard cards; 4 conflicts resolved on current official texts (VT cap $10,000 · WV fee $50–$70 = statute tiers + $20 · DC judicial review 14 days under Rule 73 · MT $30 = $20 + $10 tech surcharge). SDP → SBL v2.4.
- **v0.8.0** — **standard-card fill-in pass**: 36 standard cards gain a **deposit five-slot line** (42/51 cards now carry deposit samples); **C column** (filing fee / lawyer / appeal de novo) and **E column** negative findings (mini_WARN / rent_control / ARL) re-verified per state; **city overlays extended to 50 cities** (largest city of every jurisdiction except DC); corrections logged (AL 60 days · CO HB25-1249 · ID cap $15,000 · OK 45 days · SD 21 days · SC fee $105 from 2027 · WI $124/$131.50 · MA/MN mini-WARN 0 · MD ARL §14-1328). SDP → SBL v2.3.
- **v0.7.0** — **51-jurisdiction state base cards complete** (added the remaining 36 standard cards: same 8-cell A–H template; `public` open-records cell added to B; unverified cells marked ⚪; city overlays remain the 15 largest cities). SDP → SBL v2.2.
- **v0.6.3** — RSR gains **16 CFR Part 464** (FTC Rule on Unfair or Deceptive Fees, LIVE, eff. 2025-05-12, only live-event tickets and short-term lodging) and the **FTC Rental Housing Fee Practices ANPRM** (PENDING, 2026-03-13, does not amend Part 464); 50-question regression on v0.6.2 archived (**46 card hits**, Q04/Q12 now hit, 0 borrowed, 0 invented, 362 lookups).
- **v0.6.2** — full QA pass: all 62 cards share the same shell (five slots + three ordered actions, no state numbers); base cards carry cells G/H; SKILL publishes the nine-field output format; stale cross-references fixed; verifier checks card structure and tags.
- **v0.6.1** — **62 issue cards** · top-15 state base cards with **city overlays** · **`protocols/next-step-protocol.md`** (no-card playbook: executable next step, rule of 3 against card inflation) · real-post 50-question test archived. Content base: v0.3.3 (51-row verified code map · SBL v2.0 · Rule Status Register).
- Status: **sample**. Not legal advice. Statutes and rules change; every citation carries the date it was checked.

## License

MIT — see `LICENSE`. Attribution (the copyright notice) is the one condition.

## Provenance

Adapted from a Chinese-edition method (three-stage entry · criteria · five slots). The method layer carries over; the rule layer is rebuilt from U.S. law.
