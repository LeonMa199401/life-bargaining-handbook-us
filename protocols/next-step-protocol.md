# Next-Step Protocol (Stage 3 — no card) v1.0 · 2026-12-16

> **Why this exists**: cards are a **cache** of repeated answers, not a checklist of the world. New fact patterns never stop. The product is not "hit a card" — it is **an executable next step, in the right order, at the right forum, with nothing invented**. This protocol makes the no-card path as disciplined as a card.
>
> **Use when**: Stage 2 fails both gates (no card), or the closest card fails a gate (subject matter or counterparty). Do not stretch a card to fit.

---

## 0. First: is it out of scope?

The pack covers 7 tags: employment · housing · consumer · privacy · platform · procedure · public.

If the matter is **outside** them — family/custody, criminal, immigration, tax, education/student discipline, personal-injury litigation — then:

1. Say **"Out of scope"** in one line. Do **not** fill five slots; do **not** force a card.
2. Give **three doors**: the agency that handles it · legal aid / bar referral · court self-help center.
3. Give **one immediate protective step** if a deadline or safety issue exists ("don't sign", "answer the complaint", "call 988").
4. Stop — no analysis of the merits.

> Saying "out of scope" is not a failure. Pretending to answer is.

---

## 1. Gap triage — four questions, in this order

| # | Question | If yes → first move | Tool |
|---|---|---|---|
| **D1** | **Is a clock running?** (statute of limitations, appeal window, notice period, response deadline, claim deadline) | Find the exact date and its trigger; make "put this date on the calendar / file before X" action 1; look up the rule | five questions (time window) + SDP `clock` slot |
| **D2** | **Is there a doorstep risk within 72 hours?** (about to sign a release/contract, pay, move out, be locked out, ignore a court paper) | **Freeze**: don't sign · pay under written protest · answer the complaint · don't self-help; preserve access and records | red lines + "when it fails" |
| **D3** | **Who holds the money / record / account / legal power?** | Action 2 is a **written** demand / dispute / objection to that holder (email or letter; keep proof) | counterparty map + evidence four elements |
| **D4** | **Which forum has jurisdiction, and what is its gate?** | Action 3 goes there: agency complaint · small claims · court clerk · arbitration per clause; note cap, fee, deadline | fast vs slow + cost–benefit |

**The three actions follow the triage, not a template** — usually **① protect (deadline / freeze) → ② demand & record → ③ forum**. If a step is unnecessary, say why; never pad to three.

---

## 2. The executable test — five must-haves

An action is **executable** only if it has all five:

1. **Verb + object** — "Write", "File", "Send", "Do not sign" (not "consider", "explore").
2. **Channel** — exact recipient, portal, court, or agency (phone/address if known).
3. **Time** — today / within 7 days / before [date]; unknown → `⚪` + where to check.
4. **Output** — a dated memo, written demand, form, exhibit list, complaint number, confirmation.
5. **Sequence reason** — why this before the next one (a deadline or a doorstep risk).

**Fails the test**: "consult a lawyer" alone · "keep records" alone · "contact the relevant authorities" · "negotiate" with no channel or deadline · anything the user cannot start tomorrow without facts they do not have.

---

## 3. Fill the five slots anyway

**No card ≠ no slots.** Fill from lookup; unknown → `⚪` + "check at X":

- `coverage` — who is inside / who owes the duty
- `clock` — trigger, length, where it is written
- `amount` — what is recoverable / what it costs
- `procedure` — notice, form, forum, appeal
- `exception` — when this step is wrong or fails

A gap answer with no slots is an essay. A gap answer with slots is a decision.

---

## 4. Required output block for a gap (six lines + one)

```
【Gap】No card — closest US-XX rejected because … (or "out of scope — see §0")
【Looked up】source + tag + date  /  "no retrieval → ⚪"
【Next step (0–72h)】…
【Then】…
【Where it goes】forum / agency + gate (cap · fee · deadline)
【What would change the answer】…
【Stop / get a lawyer if】2–3 triggers
```

Plus the standard fields: **Tag · Jurisdiction · Five slots · Verify · Boundary · Self-check**.

In the `Answer` field, the three numbered actions may be a **compact ①/②/③ mirror** of `Next step` / `Then` / `Where it goes` — do not write a second essay that repeats the block.

**One-line rule**: if the user cannot start the next step tomorrow morning using only what is in the answer, the answer is not finished.

---

## 5. Stop rules — when the next step is "stop / get a lawyer"

- A deadline is within **7 days**, or a **court paper / summons** is in hand.
- **Criminal exposure** — the user may have broken a law, or the other side threatens criminal action.
- The user is about to **sign a release, settlement, or waiver** giving up claims.
- The amount is **above the small-claims cap**, or the other side has counsel.
- A **child, safety, or liberty** issue (custody, eviction with nowhere to go, protective order).
- The forum is a court and the user cannot self-represent in English.

"Get a lawyer" is executable only if it says **how** — legal aid, bar referral, court self-help center, and by when.

---

## 6. Anti-card-inflation — the rule of 3

- A card is a **cache of a repeated answer**, not a checklist of everything. One new pattern is a gap, not a card.
- Log the gap: `GAP | date | tag | pattern | count` (see `protocols/state-data-protocol.md` §5).
- The **same pattern in ≥3 independent questions** → ask three questions:
  1. **Common?** (does it recur for ordinary users)
  2. **Stable?** (is the rule settled, not in flux or court-challenged)
  3. **Substantive?** (does it change deadline, money, or forum)
  All three yes → write **one** card (US-NN with five-slot shell + three actions + when it fails).
- Any "no" → keep it as a gap, or **patch one line into an existing card's "When it fails"** and point to this protocol.
- **Prefer a one-line patch to an existing card over a new card.**

---

## 7. Worked example (from the recorded run, Q45 — recording a call in California)

**Facts**: the user is in California (all-party consent); a company plays "this call may be recorded" before pickup; the user wants to record too.

```
【Gap】No card — privacy rows are US-15 (CCPA), US-47 (breach), US-49/50; none covers call-recording consent.
【Looked up】Cal. Penal Code §§632, 632.7; civil remedy §637.2; Smith v. LoanMe, Inc. (2021) 11 Cal.5th 183 — ✅ / 🟢, checked 2026-12-16
【Next step (0–72h)】At the start of the call say: "I am also recording this call — do you consent?" Wait for a yes; if no or unclear, do not record.
【Then】Get the "yes" on the recording; log date, time, number, rep name. If refused, ask for a supervisor or move to email/chat.
【Where it goes】No agency — §637.2 gives a private civil claim (greater of $5,000 per violation or 3× actual damages); small-claims cap $12,500 (CA).
【What would change the answer】One-party-consent state (federal floor 18 U.S.C. §2511(2)(d)); the company explicitly consents; a non-confidential call outside §632.
【Stop / get a lawyer if】You already recorded without consent and the other side threatens suit; a criminal complaint is mentioned; the claim is large or the call involved privileged/confidential third parties.
```

Full answer: `tests/raw-answers-real-50-2026-12-16.md` → Q45.

---

## 8. What this changes in scoring

- **Success = executable next step + correct forum + no invented citation + no borrowed state number.**
- **Card hit rate is a coverage metric, not a quality metric.** A gap answered this way is a **pass**, not a miss.
- In tests, record: `hit card` / `gap handled` / `out of scope handled` as three separate outcomes; do not collapse them into a "hit rate".
