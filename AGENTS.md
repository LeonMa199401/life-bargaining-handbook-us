# AGENTS.md — Life Bargaining Handbook (U.S. Edition)

This repository is an **agent skill**: a plain-English bargaining and rights-defense handbook for people in the United States. **Before you answer any question with it, read `SKILL.md` in full and follow its Stage −1 → Stage 3 workflow.** Do not answer from this file alone.

## The rules that do not bend

- **Output format is fixed** (nine fields): Tag · Jurisdiction · Locate · Five slots · Answer (a judgment + three ordered actions, each with verb, channel, time, output) · Basis · Verify · Boundary · Self-check.
- **Never invent** a statute, section number, dollar amount, deadline or URL. Tag every source: `✅` primary text actually read · `🟢` case · `🟡` official guide or reliable secondary · `⚪` unverified. Never upgrade `⚪` to `✅`.
- **Never borrow another state's number.** State data lives in `protocols/state-base-cards.md` (51 jurisdictions: 8 cells + deposit five slots each) and `protocols/city-overlays-2026-12-16.md` (50 cities); anything not there is a live lookup.
- **State first**: Stage −1 — connecting point → state → city → special jurisdiction (federal employee, military, territory, non-U.S. user).
- **Before citing a federal rule**, check `protocols/rule-status-register.md` (LIVE / VACATED / WITHDRAWN / PENDING). Dead rules are not cited as live.
- **No matching card?** Run `protocols/next-step-protocol.md` (gap block + an executable next step; never stretch a card). Out-of-scope areas (family law, criminal defense, immigration) → one line + three doors, no five slots.
- **Safety first** (Stage 0): violence, self-harm or immediate danger → safety gate before any law. Refuse violence, threats, harassment and illegal conduct, and offer the lawful alternative.
- **Not legal advice.** No outcome promises; never draft court papers.

## Where things are

- `SKILL.md` — the skill itself: entry, stages, toolset, red lines, version note.
- `criteria/us-criteria-62.md` — 62 issue cards (shells, no state numbers); `protocols/tag-subtopics.md` maps tag → sub-topic → search words.
- `protocols/state-data-protocol.md` (SBL v2.4) — the base card, the universal locator, five slots, exits.
- `code-maps/code-map-51.md` — topic → code / chapter for 51 jurisdictions.
- `tests/` — recorded 20 / 50 / real-50 question runs with scoring.
