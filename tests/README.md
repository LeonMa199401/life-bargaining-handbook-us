# Tests — how to run and score

> **Note (v0.5.1):** the pack ships **60 cards** (US-01…US-60) + top-15 state base cards + a tag → subtopic index. `questions-20.md` is the original **no-retrieval** baseline; `questions-50.md` is the **online-standard** realistic-voice suite.

## What's here

| File | What it is |
|---|---|
| `questions-20.md` | 20 English questions + expected pull + the trap each tests + scoring sheet (no-retrieval baseline) |
| `raw-answers-20-2026-12-16.md` | A recorded run of all 20 (4 sessions × 5 questions, English answers, **no retrieval**, pack text only) |
| `report-20-2026-12-16.md` | What that run found (Chinese) — the 3 defects it exposed (all fixed in v0.1.1) |
| `questions-50.md` | 50 new casual-voice questions + expected pull + traps (online standard) |
| `raw-answers-50-2026-12-16.md` | Recorded run of all 50 (10 sessions × 5 questions, English, retrieval allowed and logged; 535 KB) |
| `report-50-2026-12-16.md` | What the 50-question run found (Chinese) — 5 gaps it exposed (all fixed in v0.5.1) |
| `pilot-deposit-2026-12-16.md` | Locator pilot: deposit in CA / WA / GA + out-of-table IL, two rounds (v0.3.0 → v0.3.1) |

## How to run a regression

1. Use a fresh agent/session; give it **only** this pack (`SKILL.md` + `criteria/` + `protocols/` + `code-maps/`).
2. State the constraint: no retrieval for the baseline run; if testing the online standard, say so and record what it looked up.
3. Ask the 20 questions one at a time, independently (fresh context per question is cleaner; a session can do 5 if it must re-run the entry each time).
4. Require the seven-field answer: **Tag · Pull · Answer (judgment + 3 ordered actions) · Basis · Verify · Boundary · Self-check**.
5. Score with the sheet at the bottom of `questions-20.md`.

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
