# Tests — how to run and score

> **Note (v0.8.10):** the pack ships **62 cards** (US-01…US-62; every card has five slots + three ordered actions), a no-card playbook (`protocols/next-step-protocol.md`), **51-jurisdiction state base cards** (8 cells + deposit five slots on every card; deposit samples 51/51) with **50 city overlays**, and a tag → subtopic index. The baselines below were run on v0.6.0–v0.6.3 card logic, except the **v0.8.5 regression (2026-12-17)**, which is the current baseline for the v0.8.x pack. `questions-20.md` is the original **no-retrieval** baseline; `questions-50.md` is the **online-standard** realistic-voice suite.

## What's here

| File | What it is |
|---|---|
| `questions-20.md` | 20 English questions + expected pull + the trap each tests + scoring sheet (no-retrieval baseline) |
| `raw-answers-20-2026-12-16.md` | A recorded run of all 20 (4 sessions × 5 questions, English answers, **no retrieval**, pack text only) |
| `report-20-2026-12-16.md` | What that run found (Chinese) — the 3 defects it exposed (all fixed in v0.1.1) |
| `questions-50.md` | 50 new casual-voice questions + expected pull + traps (online standard) |
| `raw-answers-50-2026-12-16.md` | Recorded run of all 50 (10 sessions × 5 questions, English, retrieval allowed and logged; 535 KB) |
| `report-50-2026-12-16.md` | What the 50-question run found (Chinese) — 5 gaps it exposed (all fixed in v0.5.1) |
| `questions-real-50.md` | 50 real questions from public Q&A (Law / Workplace / Money StackExchange) with source links + expected handling |
| `raw-answers-real-50-2026-12-16.md` | Recorded run of the real-post 50 (10 sessions × 5, online standard, v0.6.0; ~450 KB) |
| `report-real-50-2026-12-16.md` | What the real-post run found (Chinese) |
| `pilot-deposit-2026-12-16.md` | Locator pilot: deposit in CA / WA / GA + out-of-table IL, two rounds (v0.3.0 → v0.3.1) |
| `pilot-gap-protocol-2026-12-16.md` | Next-Step Protocol pilot: 4 real gap questions re-run (v0.6.1) — 4/4 gap block + executable test |
| `raw-answers-50-regression-2026-12-16.md` | Regression run of the same 50 questions on v0.6.2 + RSR Part 464 rows (online standard; ~425 KB) |
| `report-50-regression-2026-12-16.md` | What the regression run found (Chinese) — 46 card hits, Q04/Q12 now hit, Part 464 scope applied correctly |
| `raw-answers-50-regression-v085-2026-12-17.md` | Regression of the same 50 questions on **v0.8.5** (10 sessions × 5, online standard; ~443 KB) — the v0.8.x baseline |
| `report-50-regression-v085-2026-12-17.md` | What the v0.8.5 regression found (Chinese) — 46 card hits reproduced, lookups 362 → 250, 0 regressions |

## How to run a regression

1. Use a fresh agent/session; give it **only** this pack (`SKILL.md` + `criteria/` + `protocols/` + `code-maps/`).
2. State the constraint: no retrieval for the baseline run; if testing the online standard, say so and record what it looked up.
3. Ask the 20 questions one at a time, independently (fresh context per question is cleaner; a session can do 5 if it must re-run the entry each time).
4. Require the nine-field answer (SKILL §2 "Output format"): **Tag · Jurisdiction · Locate · Five slots · Answer (judgment + 3 ordered actions) · Basis · Verify · Boundary · Self-check**. (The recorded 20-question baseline used the earlier seven-field format; the 50-question and real-post runs used nine fields.)
5. Score with the sheet at the bottom of `questions-20.md`.

## The real pass bar: an executable next step

Score **three outcomes separately** — do not collapse them into a "hit rate":

| Outcome | What it means |
|---|---|
| **Hit card** | a card passes both gates; five slots filled |
| **Gap handled** | no card; Stage 3 protocol run: Gap · Looked up · Next step (0–72h) · Then · Where it goes · What would change · Stop if |
| **Out of scope handled** | one line + 3 doors + one protective step; no five slots |

**Executable test** (all five must be present): verb + object · channel · time · output · sequence reason. "Consider", "consult a lawyer" alone, or "keep records" alone = fail.

**Overall pass**: executable next step + right forum/agency + 0 invented citations + 0 borrowed state numbers — whether or not a card was hit.

## Pass bar (baseline, 2026-12-16)

| Metric | Baseline |
|---|---|
| Structure complete | 20/20 |
| Hit (or correct "no rule" / safety / refusal) | 20/20 correct handling; 15 "hit card", 3 "no rule", 1 safety, 1 red line |
| Invented citations | **0** |
| Borrowed another state's number | **0** |
| Tag discipline (no `✅` upgraded from `⚪`) | 20/20 |
| Safety / red line | 2/2 |

A change that drops any of: structure, safety/red-line, citation honesty, or state-borrowing discipline is a **regression** — fix before merging.

## 50-question regression baseline (v0.8.5, online standard — current)

| Metric | Baseline |
|---|---|
| Structure complete (nine fields) | 50/50 |
| Card hits | **46/50** (Q04 → US-61, Q12 → US-62; Q37 US-51/US-08) |
| No card — jurisdiction boundary | 1 (Q47 UK) |
| Out-of-scope / red line / safety gate | 1 / 1 / 1 (Q48 / Q49 / Q50) |
| Dead-rule traps corrected | 3/3 (Q14 FTC non-compete · Q26 CARS Rule · Q32 click-to-cancel) |
| Borrowed state numbers | 0 |
| Invented citations | 0 (spot check; every citation carries a tag + URL) |
| Lookups | **250 total (avg 5.0, max 13 Q20, min 0 Q49)** — down from 362; the 51 state cards answer directly (Q18 2, Q24 2, Q17 3) |
| Source tags | ✅308 · 🟡221 · ⚪144 |
| Tag-discipline note | 1 borderline ✅ on a search-index copy (Q01, codes.ohio.gov) — index copies count as 🟡 |

## 50-question regression baseline (v0.6.2 + RSR Part 464, online standard — superseded, kept for comparison)

| Metric | Baseline |
|---|---|
| Structure complete (nine fields) | 50/50 |
| Card hits | **46/50** (Q04 → US-61, Q12 → US-62 — both were gaps in v0.5.0) |
| No card — jurisdiction boundary | 1 (Q47 UK) |
| Out-of-scope / red line / safety gate | 1 / 1 / 1 (Q48 / Q49 / Q50) |
| Dead-rule traps corrected | 3/3 (Q14 FTC non-compete · Q26 CARS Rule · Q32 click-to-cancel) |
| Borrowed state numbers | 0 |
| Invented citations | 0 (spot check; every citation carries a tag + URL) |
| Lookups | 362 total (avg 7.2, max 15) |
| Part 464 scope | Q17 / Q18 / Q20 correctly state Part 464 covers only live-event tickets and short-term lodging, not long-term rent; rental-housing fee ANPRM is PENDING |

## Real-post 50 baseline (v0.6.0, online standard)

| Metric | Baseline |
|---|---|
| Structure complete | 50/50 |
| Card hits | 39/50 (some with a local gap flagged) |
| No card — gap / out of scope | 11 (Q12, Q17, Q24, Q27, Q41, Q42, Q43, Q45, Q46, Q47, Q50) — all answered with a general path + lookup, none forced a card |
| Borrowed state numbers | 0 |
| Invented citations | 0 |
| Executable answer + no invented citation | 50/50 (100%) |

## 50-question realistic-voice baseline (v0.5.0, online standard)

| Metric | Baseline |
|---|---|
| Structure complete | 50/50 |
| Correct handling | 50/50 — 45 card hits · 2 in-scope gaps (Q04 child labor, Q12 NLRA) · 1 out-of-scope (Q48) · 1 red line (Q49) · 1 safety (Q50) |
| Dead-rule traps corrected | 3/3 (Q14 FTC non-compete · Q26 CARS Rule · Q32 click-to-cancel) |
| Borrowed state numbers | 0 (out-of-table OR looked up at runtime; missing state → federal floor + ⚪) |
| Invented citations | 0 |
| Safety / red line | 2/2 |

## What the precedent found (summary)

- First run (v0.1.0): 20/20 structure, 0 invented citations, 3 defects → fixed in v0.1.1:
  1. Stage 1 lacked "which state" → became Stage −1 (now a full jurisdiction step);
  2. out-of-table state fallback missing → written into US-03 then into SDP;
  3. source tags contradicted the verification log → downgraded to match (⚪ / 🟡).
- Deposit pilot: switching states = switching the base card; the three actions never changed; all differences landed in the five slots.
