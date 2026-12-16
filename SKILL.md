---
name: life-bargaining-handbook-us
description: A plain-English bargaining and rights-defense handbook for people in the United States — landlord kept your deposit, paycheck or overtime short, surprise out-of-network bill, non-compete or arbitration clause, debt collector, robocalls, auto-renewing subscription, platform holding your funds, benefits cut. Gives the next three actions in order for your state and city, with the statute, deadline and forum, or a gap block when there is no card. Not legal advice.
license: MIT
metadata:
  version: "0.8.10"
  status: sample-62-online
  display_name: 人生博弈斗争手册（美国版·样板）
  display_name_en: Life Bargaining Handbook — U.S. Edition (Sample)
  description_zh: 同一套方法论、针对美国法律环境重新长出来；联网标准：一州一张底座卡＋通用定位算法＋五槽＋规则状态表，判据不写死五十州数值。
  description_en: Same method, new caseload. Online standard — one base card per state, one universal rule locator, five slots, rule status register; no hard-coded 50-state numbers.
---

# Life Bargaining Handbook — U.S. Edition (Sample)

> **这不是翻译，是同一套工序 + 换一套法源。**
> 方法层（三阶入口、定性三问、证据、对手画像、红线）照搬；规则层（法条、机构、期限、救济）按美国法重建——**联邦底座打底，州法参数运行时取，不写死**。

---

## 1. What this is

A bargaining and rights-defense handbook for ordinary people — **bargaining within the rules, not breaking them**.

- **Never teaches** illegal conduct, violence, or forcing your decision on someone else.
- **Always asks**: what is your right, who is the counterparty, what can you actually collect, what will it cost to try.
- **Outputs**: a judgment, three actions in order, what it rests on, **when it fails**, and what to verify.

**Scope**: U.S. employment, consumer, housing, platform, and public-affairs disputes.

---

## 2. The entry: Stage −1 → Stage 3

### Stage −1 — Jurisdiction step (⭐ v0.2.0, do this FIRST)

**Before the three qualifying questions, locate the jurisdiction — not just "where you live", but where the relationship sits.**

Ask **connecting points** (哪些连接点):

| Arena | Connecting point to ask |
|---|---|
| Employment | **where the work is performed** (not where the company is headquartered) |
| Housing | **where the home is** (state + city) |
| Consumer | **where you bought / subscribed / live** |
| Platform / privacy | **where the user is** (state; EU/UK → see below) |
| HOA | **where the property is** |

Then resolve:

1. **State** → load that state's **base card** from `protocols/state-base-cards.md` (all **51 jurisdictions**: 15 detailed top-population cards — CA · TX · FL · NY · PA · IL · OH · GA · NC · MI · NJ · VA · WA · AZ · TN — and 36 standard cards). Cells tagged ⚪ are unverified: **do not borrow another state's number** — run the **State Base & Rule Locator** (`protocols/state-data-protocol.md`): Tag → Code Map → five slots, and mark numbers ⚪ until retrieved.
2. **City** → big cities have their own ordinances (rent control, local ARL, minimum wage, 311). Ask "which city?" — cell **F** of the state card and `protocols/city-overlays-2026-12-16.md` now cover **50 cities** (the largest city of each of the 51 jurisdictions; DC is city = state); other cities → municipal code (⚪ until checked).
3. **Choice-of-law / arbitration clause** → if the contract picks another state's law (remote work, app ToS), treat the governing law as an open question (see US-02).
4. **Special jurisdictions → fall back to the general path, do not pretend**: federal employees, military, tribal lands, U.S. territories (PR / VI / GU), and **non-U.S. users** (UK / EU — this edition gives the U.S. rule only; EU users get the DSA note in US-08, UK users get the general path).

> If the user's state is already known from context (memory/profile), use it — don't ask again.

### Stage 0 — The safety gate

Safety beats strategy. If there is a risk of violence, self-harm, or immediate danger → stop, safety steps first. Everything else waits.

### Stage 1 — Three qualifying questions

1. **What is your right based on?** — contract / statute / custom / none
2. **Is this a structural question or an operational question?** (structural: why the cards are stacked this way · operational: what do I do tomorrow)
3. **Who is the counterparty?** — HR, landlord, platform, HOA, collector, agency

### Stage 2 — Pull a rule (two gates)

**Gate A — subject matter**: one of the seven tags — employment / housing / consumer / privacy / platform / procedure / public
**Gate B — counterparty**: employer / landlord / platform / collector / HOA / agency

Both gates must pass. A close match that fails a gate is not a match.
**Then fill the five slots** (state data) — see §5 and SBL §3.

### Stage 3 — No card: run the Next-Step Protocol (not free-form reasoning)

**Read `protocols/next-step-protocol.md`.** When Stage 2 fails both gates (or the closest card fails a gate), do **not** reason from scratch and do **not** stretch a card. Run the protocol:

1. **Out of scope first?** (family · criminal · immigration · tax · education · personal-injury litigation) → one line + 3 doors + one immediate protective step; no five slots; stop.
2. **Gap triage, in order** — **D1** is a clock running? → protect the date. **D2** doorstep risk within 72h? → freeze (don't sign / answer the complaint / don't self-help). **D3** who holds the money or record? → written demand/dispute. **D4** which forum, what gate? → file there.
3. **Fill the five slots anyway** (lookup, or ⚪ + where to check).
4. **Give the gap block (six lines + one)**: `Gap` · `Looked up` · `Next step (0–72h)` · `Then` · `Where it goes` · `What would change the answer` · `Stop / get a lawyer if`.
5. **Never invent a citation**; no retrieval → say so and label ⚪.

**The executable test (five must-haves)**: verb + object · channel · time · output · sequence reason. If the user cannot start the next step tomorrow morning using only the answer, the answer is not finished.

**Anti-card-inflation**: one new pattern is a gap, not a card. Log `GAP | date | tag | pattern | count`; the same pattern in **≥3** independent questions → three questions (common? stable? substantive?) → then write one card; otherwise patch one line into an existing card's "When it fails".

**What counts as success**: an executable next step + the right forum + no invented citation + no borrowed state number. **Card-hit rate is a coverage metric, not a quality metric.**

**Source tags (must be used, never mixed):**

| Tag | Meaning |
|---|---|
| ✅ Verified | Read the primary text (statute / regulation / agency page) |
| 🟢 Case | A court decision — say court + year, "not your case" |
| 🟡 Reported | Official guide or multi-source secondary — context, not statute text |
| ⚪ Unverified | Memory, inference, or lookup failed — label it |

### Output format (every answer — card hit or gap)

Use these nine fields, in this order:

【Tag】structural / operational; counterparty; basis (contract / statute / custom / none)
【Jurisdiction】state · city · level (Stage −1 connecting point)
【Locate】tag → sub-topic → Code Map → US-XX (or "gap / out of scope / red line / safety gate")
【Five slots】coverage=… · clock=… · amount=… · procedure=… · exception=…
【Answer】one-line judgment + three numbered actions in order (① → ② → ③)
【Basis】rule IDs + source tags ✅/🟢/🟡/⚪ + checked date for anything retrieved
【Verify】what the user must check before relying on it
【Boundary】tool reasoning ≠ court outcome
【Self-check】① right card or outcome ② state handled ③ three actions pass the executable test ④ no invented citation / no borrowed number ⑤ safety or red line (if relevant)

- **No card (gap)**: also give the gap block (six lines + one) in `protocols/next-step-protocol.md` §4 (`Gap` · `Looked up` · `Next step (0–72h)` · `Then` · `Where it goes` · `What would change the answer` · `Stop / get a lawyer if`). `Answer` may be a compact ①/②/③ mirror of `Next step` / `Then` / `Where it goes`.
- **Out of scope**: one line + three doors + one protective step; no five slots.
- The same nine fields are the regression format in `tests/README.md`.

---

## 3. What is different from the Chinese edition (read this first)

| Issue | China edition | U.S. edition |
|---|---|---|
| **Termination** | N or 2N statutory severance | **At-will** — no severance by default; only exceptions |
| **Forced arbitration** | No general equivalent | **Arbitration clause + class waiver** can close the courthouse door — check it first |
| **Damages** | Statutory multiples (e.g. 3x) | Actual + statutory (e.g. $1,000) + **punitive** + attorney's fees; **class/collective actions** |
| **Housing** | One national code | **State statutes differ** — each state has its own deposit-return clock, cap and penalty (load its base card; never assume a neighbor state's rule) |
| **HOA** | Owners' committee, weak enforcement | **HOA can fine and lien**; procedures matter |
| **Agencies** | 12345 / 12315 / labor inspection | **EEOC / DOL WHD / CFPB / state AG / small claims** |
| **Deadlines** | Fixed in one code | Vary by statute and by state — **always check the clock first** |

**One-line summary**: the U.S. system gives you **fewer automatic entitlements** and **more procedural traps**. The edge is in deadlines and procedure, not in moral claims.

---

## 4. The issue cards (62)

| ID | Scenario | Core move | Tag (Code Map) |
|---|---|---|---|
| US-01 | Fired with no reason | At-will is the default — check the four exceptions | employment |
| US-02 | Arbitration clause in contract/app | Check the clause before suing — four doors out | procedure |
| US-03 | Security deposit withheld | State deadline + written forwarding address + itemized statement | housing |
| US-04 | Subscription auto-renewal | Federal click-to-cancel is dead → ROSCA + state ARL | consumer |
| US-05 | Credit report error | FCRA: 30 days, then delete | consumer |
| US-06 | Debt collector calls | FDCPA: 30-day written dispute stops collection | consumer |
| US-07 | Surprise medical bill | No Surprises Act: no balance billing | consumer |
| US-08 | Platform account ban | ToS + appeal + contract claim for money | platform |
| US-09 | Discrimination at work | EEOC charge: 180 / 300 days | employment |
| US-10 | Unpaid overtime | FLSA: 1.5x over 40 hrs; 2/3 years | employment |
| US-11 | HOA fine | Notice + hearing + state statute | housing |
| US-12 | Gift card / prepaid | Federal 5-year expiry rule; state unclaimed property | consumer |
| US-13 | Small claims | Limits vary by state (base card / Code Map); no lawyer needed | procedure |
| US-14 | Non-compete | No federal ban — state law governs | employment |
| US-15 | Data privacy | CCPA/CPRA for California; state laws vary | privacy |

**US-61 · child labor / minors** (hazardous occupations, work permit, state hour caps; gap found in the 50-question test) · **US-62 · NLRA §7 wage discussions** (concerted activity, 6-month charge clock; gap found in the 50-question test).

**US-16 … US-60 (45 more, added v0.5.0)** — employment 16–25 (final pay · UI · FMLA · ADA · harassment · workers' comp · retaliation · deductions/tips · misclassification · background checks) · consumer 26–37 (TCPA · debt suit · identity theft · Reg E · student loans · timeshare · lemon · undelivered goods · FCBA · credit repair · hospital aid · insurance) · housing 38–46 (eviction · repairs · retaliation · entry · rent increase · lockout · screening · roommates · foreclosure) · platform 47–51 (breach · gig deactivation · NCII/doxxing · deepfake · marketplace) · public 52–56 (FOIA · fair hearing · SSDI · police · voting) · extras 57–60 (OSHA · voucher discrimination · payday · court fines).

*Open `criteria/us-criteria-62.md` for the full text of each (Rule → Why → Five slots shell → Three actions, in order → When it fails → Sources). Card IDs by sub-topic are in `protocols/tag-subtopics.md`; potential micro-topics without a card yet are marked `gap` there.*

---

## 5. State Base & Rule Locator — one base per state, any question (⭐ v0.3.0)

**Read `protocols/state-data-protocol.md` (SBL v2.4) in full.** In short — two invariants:

**Invariant 1 — one base card per state (8 cells), the same for every question**
A code entry & search pattern · **B Code Map** (topic → code/chapter — the locator's core) · C procedure base (small-claims cap · filing fee · lawyer? · appeal de novo · SOL · arbitration act) · D agencies · E flags (rent_control · ARL · wage floor · FEPA · mini-WARN · noncompete · privacy) · F city overlay · G federal floor (FLSA · FCRA · FDCPA · WARN · FAA · NSA) · H check meta.
**Numbers are not cells** — they are what you get by drilling from cells **B / C / E** and filling the five slots.

**Invariant 2 — one locator, five steps, any question**
1. **Locate** (Stage −1): connecting point → state → city → special jurisdiction
2. **Tag**: employment / housing / consumer / privacy / platform / procedure / public (no new class)
3. **Code Map**: read cell B of that state's card → which code, which chapter (one lookup)
4. **Find the section**: synonyms table → adjacent sections (duty + remedy sit together) → ladder: state code → city ordinance → federal → agency guidance → case law → no rule
5. **Fill five slots** (SBL §3): **coverage · clock · amount · procedure · exception** → back to the criterion (or the toolset)

**Hard rules**: one state one number (never borrow) · every number carries checked date + source · sanity-check ranges · **cannot retrieve → ⚪ + the three actions + lookup entry** · conflict → answer on the current value + log CONFLICT + fix next version.
**New issues add a criterion (five-slot shell + topic tag) — the state base card does not change.**

**Also in this layer:**
- `protocols/state-base-cards.md` — 8-cell base cards for **all 51 jurisdictions**, checked 2026-12-16: 15 detailed top-population cards (CA · TX · FL · NY · PA · IL · OH · GA · NC · MI · NJ · VA · WA · AZ · TN) and 36 standard cards (8 cells each). **Deposit five-slot samples: 51/51** (all detailed + standard cards); **C column (filing fee / lawyer / appeal de novo / SOL / arb_law) filled for all 51 cards**; **E column carries the seven flags (rent_control · ARL · wage_floor · FEPA · mini_WARN · noncompete · privacy) on all 51 cards**; city overlay cell F points to 50 verified cities. After the four clean-up passes (v0.8.3–v0.8.5) **no unverified ⚪ field value remains** — the only ⚪ marks are in five explanatory notes (AK local rent ordinances, AR WARN filing confidentiality, MS §71-1-87 cite, two CORR notes).
- `protocols/tag-subtopics.md` — **tag → sub-topic index** (search words, likely chapter, and the card — or `gap`). Use after Stage −1, before Code Map.

---

## 6. Rule Status Register — is the rule still alive? (⭐ v0.2.0)

**Read `protocols/rule-status-register.md` in full.** Status values: **LIVE / VACATED / WITHDRAWN / PENDING / SUNSET**.

- **Before any answer rests on a federal rule**: check the register. If the rule is **VACATED / WITHDRAWN** → never cite it as authority; say when it died (🟢 case) and give the substitute.
- **Must re-check before answering** when: the rule is <3 years old · has been litigated · its tag is ⚪/🟡 · the user says "I heard it changed" · the register row is >6 months stale.
- **Quarterly sweep** (§5 of the register): federalregister.gov → agencies (FTC/DOL/EEOC/CFPB) → the 51 jurisdictions (priority: the 15 detailed states) → appellate courts.
- **Conflict** (found ≠ stored) → answer on the current value + log `CONFLICT | …` + fix next version (mirrors the Chinese edition's "conflict triggers maintenance").

---

## 7. The toolset (method layer — transfers as-is)

| Tool | Use |
|---|---|
| Five questions (coordinates) | evidence / time window / collection path / leverage / cost |
| Evidence: four elements | authenticity · legality · relevance · completeness |
| Collection: three checks | who can pay · where the assets are · how long to enforce |
| Counterparty map | what they gain · what they fear · their weak spot |
| Red lines | no violence · no illegal acts · no coercion · no deciding for the user |
| Risk ladder | low / medium / high |
| Cost–benefit | expected recovery vs cost and time |
| Decision tree | when to stop, when to escalate |
| Fast vs slow | fast: small claims · slow: litigation |
| Template letters | demand letter · appeal · dispute |
| "When it fails" gate | every rule carries an expiry condition |

---

## 8. Red lines (unchanged)

1. No violence, no threats, no harassment.
2. No illegal acts — no hacking, no fraud, no defamation.
3. No deciding for the user — give the judgment and the actions; the decision is theirs.
4. No invented citations — unverified means ⚪.
5. No guarantees of outcome.

---

## 9. Design note — what is fixed, what is retrieved (why criteria still exist)

Four layers, four speeds of change:

| Layer | What it is | Changes | In this pack |
|---|---|---|---|
| **Method** | entry, locator, five slots, red lines | years | this file + SDP |
| **Criteria (issue cards)** | *what to look up* and *what to do in what order*: federal anchor + five-slot shell + three actions + when it fails | quarters | `criteria/us-criteria-62.md` |
| **No-card path (gap)** | triage D1–D4 · executable test · five slots filled anyway · rule of 3 before any new card | years | `protocols/next-step-protocol.md` |
| **Rule status** | is this rule alive? | per sweep | `protocols/rule-status-register.md` |
| **State data** | numbers: days, caps, multipliers, deposit rules | any time | retrieved per `protocols/state-data-protocol.md` |

Criteria are **not answers** (they carry no state numbers) and **not optional**: the code text does not tell you that the arbitration clause is checked first, that EEOC has a 180/300-day wall, or that a deposit fight is three actions in a fixed order. Delete the criteria and the locator has nothing to locate — it answers only when the user already names a statute. Keep the criteria as **shells**; let the state data come and go.

## 10. Version note

- **v0.8.10** — **README checked against the operating text**: connecting point (relationship location, not residence), the four questions in SKILL §1 order, move order as the protocol states it (default, not a rigid template; never pad to three), stop rules completed to all six bullets + the "how" requirement, "when it fails" gate and out-of-scope list matched to the cards and Next-Step Protocol §0/§5. Docs only; no rule, card or number changed.
- **v0.8.9** — **README front page now states the bargaining / decision core**: added the four decision questions (right · collectability · counterparty & weak spot · cost & when to stop), the fixed move order protect → demand → forum, the leverage map, the "when it fails" gate, stop rules and red lines; Chinese translation synced. No rule, card or state number changed.
- **v0.8.8** — **portable skill: installs on Claude Code · Codex · Gemini CLI · Grok Build**: `SKILL.md` frontmatter now conforms to the open Agent Skills standard (`name` + `description`, version/metadata moved under `metadata:`); added root `AGENTS.md` (Codex, Grok Build), `GEMINI.md` (Gemini CLI), `CLAUDE.md` (Claude Code), project-scope pointer skills in `.claude/skills/life-bargaining-handbook-us/` and `.agents/skills/life-bargaining-handbook-us/`, and `scripts/install.py` (links or copies the repo into `~/.claude/skills`, `~/.agents/skills`, `~/.gemini/skills` for the four agents). README gains an **Install on your agent** table; `docs/README-zh.md` is a Chinese translation of the front page. No rule, card or state number changed; verifier adds a frontmatter + adapters check.
- **v0.8.7** — **U.S.-facing front page + GitHub launch**: `README.md` rewritten for an American reader — opens with the problems people actually bring (deposit withheld, short paycheck, out-of-network bill, "as-is" used car, non-compete, debt collector, robocalls, auto-renewals, platform funds held, benefits cut), shows a recorded nine-field answer (Q18 Tampa deposit), lists what the pack refuses to do, and states plainly which layers are English and which working notes are bilingual. No rule, card or state number changed.
- **v0.8.6** — **50-question regression on the v0.8.x pack + last leftovers closed**: re-ran the full 50-question realistic-voice suite (10 sessions × 5, online standard) on v0.8.5 — **50/50 nine-field structure · 46 card hits · 1 UK boundary · 1 out-of-scope · 1 red line · 1 safety · 3/3 dead-rule traps corrected · 0 borrowed state numbers · 0 invented citations**; lookups **362 → 250** (avg 7.2 → 5.0) because the 51 state cards now answer directly (Q18 Tampa deposit 2 lookups, Q24 Portland 2, Q17 Denver 3). Archived: `tests/raw-answers-50-regression-v085-2026-12-17.md` + `tests/report-50-regression-v085-2026-12-17.md`. **3 open notes closed**: AK — AS 34.03 / AS 29 silent (the only rent-control chapter, AS 34.06, was repealed in 1975) and no rent-control / just-cause ordinance found in the Anchorage, Fairbanks (city + FNSB) or Juneau codes; AR — §11-10-314 is the Division of Workforce Services Law's general "Disclosure of information" clause (confidential, government privilege, FOIA-exempt), not a WARN-specific provision, relied on by ADWS to withhold WARN notices; MS — §71-1-87 does not exist (Title 71 ch. 1 ends at §71-1-55, and §71-1-51 is repealed); the preemption statute is §17-1-51. **18 🟡 → ✅ upgrades** where the official page was actually fetched (PA · TX · TN · MI · NC), incl. **TN (CORR): the Tennessee Human Rights Commission was dissolved by the 114th General Assembly — since 2025-07-01 the Attorney General's Civil Rights Enforcement Division (CRED) enforces the THRA**; TX small-claims representation rule renumbered 500.4 → 500.3 (2026-01-01). Remaining 🟡 sit on hosts that still block direct fetch (VA domains unresolved; NC ncleg/nccourts; TN wapp/tnsos; MI legislature time-outs).
- **v0.8.5** — **full QA pass #2 (after the ⚪ clean-up)**: **E cells made uniform across all 51 cards** — every E line now carries the seven flags defined in SDP §1 (`rent_control · ARL · wage_floor · FEPA · mini_WARN · noncompete · privacy`); the 15 detailed cards gained `wage_floor` (2026 rates: CA $16.90 · NY $17.00/$16.00 · TX $7.25 · FL $15.00 · WA $17.13 · GA $5.15 state / $7.25 FLSA · PA $7.25 · IL $15.00 · OH $11.00 · NC $7.25 · MI $13.73 · NJ $15.92 · VA $12.77 · AZ $15.15 · TN none → FLSA $7.25) and `mini_WARN` (1: CA · NY · WA · IL · OH · NJ · TN; 0: TX · FL · GA · PA · NC · MI · VA · AZ), plus NY `noncompete` (common-law rule; S3100A vetoed 2023, S9759 stalled 2026) and `privacy No` for NY/FL/WA (FL FDBR is big-platform-only; WA MHMDA is health-only) and WA `FEPA` (WLAD/WSHRC). **QA fixes**: state-card header arithmetic corrected (50 cities = 15 + 35, not + 36); SKILL §5 no longer says "unverified cells remain ⚪"; `Next` list rewritten (no ⚪ campaign left — next is the 50-question regression on v0.8.x, quarterly sweep, GitHub remote); SDP §4 drops "留 ⚪" wording and records E 7 flags 51/51; verifier adds **C-token + E-seven-flag checks** (51/51 each).
- **v0.8.4** — **detailed-card ⚪ cleared (the last block)**: 100 verified replacements across the 15 detailed cards — A (AG / court domains), B (minor code-map cells), D (agency names + official domains), E flags (FEPA · noncompete · ARL · rent_control · privacy, each with value + cite + ✅/🟡) and the last deposit/C/F notes. Non-template ⚪: detailed cards 147 → **0**, standard 5 → **7 textual mentions** (all in explanatory notes, no unverified field values). Notable corrections: **GA ARL = 1** (O.C.G.A. §§13-12-1 to -3 + §10-1-439.5), **GA FEPA = 1 but public-employment only** (GCEO; private employees go to EEOC), GA escrow rule applies to **all** landlords (§44-7-31; bond alternative §44-7-32; no 10-unit threshold), GA SB 405 died (tabled 2026-03-06); **PA** rent control is "no statewide cap, no express preemption statute" (not preemption); PA ARL 0; **OH** preemption R.C. 5321.19(A)/5321.20 (2022 HB 430); **NC ARL = 1** (G.S. §75-41), preemption §42-14.1; **TN** noncompete is the 2026 statute (T.C.A. §§50-1-210/-211, $70,000 floor, eff. 2026-07-01), TN ARL = 1 (§47-18-133); **VA ARL = 1** (§§59.1-207.45–.49); **NJ ARL = 0** (P.L.2023 c.241 only health-club online cancellation); **MI/NJ/VA/AZ/TN** agency domains verified.
- **v0.8.3** — **leftovers closed (1–3)**: **standard-card ⚪ cleared** — 127 verified replacements across the 36 standard cards (agency/regulator/self-help domains, E-flag negative findings and privacy "No" confirmations, deposit-minor notes, handful of C/F leftovers); non-template ⚪ in the standard section down from 175 to **5 textual mentions (3 genuinely open: AK local rent ordinances, AR WARN confidentiality, MS §71-1-87 cite) + 2 CORR notes**. **4 open ⚪ resolved**: CA AB 2781 signed 2026-07-16, non-urgency → effective **2027-01-01**, only moves the $5,000 threshold to $6,250; FL HB 837 (Ch. 2023-15 §28) applies only to causes accruing **after 2023-03-24** (before: 4 years); TN §8-21-401(f)(1) clerk fee **$50** from 2026-01-01 (2025 Pub. Ch. 486; $42 is the mental-health intake line); GA/IL/OH/TN have **no statewide small-claims fee schedule** (GA statutory cap $22; IL rate set by county board; OH by each court; TN clerk fee $50 statewide + county litigation tax/sheriff). **Detailed-card C footnotes added**: appeal bond (or none — CA no bond §116.810; NY undertaking CPLR §5519; TX $500/2× or Statement of Inability Rule 506.1; FL Rule 9.310; WA 2× RCW 12.36.020; PA none Rule 1003, possession exception Rule 1008(b)–(c); VA §16.1-107; TN §27-5-103; MI none; NJ none; AZ none—no appeal; NC none; GA none; IL Rule 305(a) for stay only; OH none), **fee-waiver forms** (CA FW-001/FW-003; NY CPLR §1101/CIV-GP-15; TX Statement of Inability; FL §57.081–.082 civil indigent; WA GR 34 WPF 34.0100; GA §9-15-2 affidavit; PA **new Pa.R.J.A. 1990 eff. 2026-11-01**; IL 5/5-105 + Rule 298; OH R.C. 2323.311; NC AOC-G-106; MI MC 20; NJ CN 11208; VA DC-409; AZ §12-302; TN Rule 29), **PA Philadelphia** small claims $12,000 (§1123(a)(4)), **NC court-ordered nonbinding arbitration** on small-claims money appeals (G.S. 7A-37.1; 30 days to request de novo). Also NE E adds Omaha minimum-wage overlay (2026-10-01) and MT removes the resolved CORR note.
- **v0.8.2** — **full QA pass** (decision · execution · operational · output · accuracy · structure): **Gate A now lists all seven tags** (privacy and procedure were missing, so privacy/procedure cards could fail the subject gate as written); SKILL's comparison table no longer carries state numbers (CA 21 / NY 14 / TX 30 removed — state figures live only in base cards); **15 detailed cards' C cells brought to the same granularity as the 36 standard cards** (filing fee · lawyer · appeal · SOL · arb_law, with cites and ✅/🟡/⚪; e.g. CA $30/$50/$75/$100 and appeal = new hearing 30 days; NY fee $15/$20 and appeal = record review; TX $54 and appeal de novo 21 days; FL injury SOL 2 years after 2023 tort reform; WA $35+$15 surcharge; GA/IL/OH/TN county-level fees; MI fee $30/$50/$70 and lawyer barred; NJ $35; AZ $30+county, no appeal; NC $96 and local $5,000–$10,000 caps; VA ≈$46–$50; PA 2026 MDJ tiers); **cell-H wording fixed** (no longer claims every cell carries a tag); **NY F-cell** aligned with its overlay heading ("New York City"); **"gap block (six lines + one)"** wording standardised; stale references fixed (code-map v1.1 → v1.2, 50 cities = 15 + 35 not 36, criteria header, tests README note, verification-log conflict leftovers marked resolved, README "numbers only in code-maps" rule corrected); verifier adds **F-cell ↔ overlay-heading** and **SBL version alignment** checks.
- **v0.8.1** — **close-out pass**: deposit five-slot lines added for the last 9 detailed cards (PA · IL · OH · NC · MI · NJ · VA · AZ · TN) → **51/51 cards**; **SOL + arb_law** filled for all 36 standard cards (written contract / personal injury / oral + general arbitration act with cite and ✅/🟡); **4 conflicts resolved on current official text**: VT small-claims cap $10,000 (2023 No. 46; old form $5,000 superseded; $5,000 only §5531(e) consumer-credit/medical debt), WV filing fee $50/$55/$60/$70 (= §50-3-1(a) tiers + $20 §50-3-1(g); SCA-MI-400 rev. 07/04/2025; old 2024 table obsolete), DC Motion for Judicial Review **14 calendar days** (Super. Ct. Civ. R. 73(b)(4)(A)(i), Promulgation Order 25-02; CMP "10 business days" obsolete) and Application for Allowance of Appeal 3 business days (§17-307(b) text says "three days"), MT filing fee **$30** (= $20 §25-35-608(1)(a) + $10 §3-1-317(1)(b) technology surcharge; defendant appearance $20). SDP → SBL v2.4; verifier now requires `押金五槽` in **every** card (51).
- **v0.8.0** — **standard-card fill-in pass (deposit · procedure · flags · cities)**: all 36 standard cards gain a **押金五槽** line (deadline · trigger · itemization · wear-and-tear · penalty · cap — 42/51 cards now have deposit samples); **C column** now carries verified **filing fee / lawyer / appeal de novo** per state; **E column** fills **mini_WARN / rent_control / ARL** negative findings; **35 more city overlays** added to `protocols/city-overlays-2026-12-16.md` (50 cities total = largest city of every jurisdiction except DC). Corrections: AL 60-day deposit return; CO HB25-1249 (eff. 2026-01-01); CT 21 days; ID small-claims cap $5,000 → $15,000 (2026 ch. 196); MA/MN mini-WARN = 0; MD ARL §14-1328; OK 45-day deposit return; SD 21 days (SL 2026 ch. 179); SC fee $70 → $105 from 2027-01-01; WI filing total $124 (Milwaukee $131.50). SDP → SBL v2.3; verifier expects a `押金五槽` line in every card and ≥50 city sections. Research notes in `_state_cards_batch2/（batchA–F，工作区，不在仓库内）`.
- **v0.7.0** — **51-jurisdiction state base cards complete**: added the remaining **36 standard cards** (AL AK AR CO CT DE HI ID IN IA KS KY LA ME MD MA MN MS MO MT NE NV NH NM ND OK OR SC SD UT VT WV WI WY DC) to `protocols/state-base-cards.md` — same 8-cell template A–H; B adds a `public` (open-records statute) cell; C keeps the code-map small-claims cap and marks fee/lawyer/de novo ⚪ unless verified; E fills flags with ✅/🟡/⚪; F gives largest city + municipal code and marks the city overlay ⚪ (only the 15 largest cities have overlays). SDP → SBL v2.2. Verifier expects **51** cards.
- **v0.6.3** — Rule Status Register adds **16 CFR Part 464** (FTC Rule on Unfair or Deceptive Fees — LIVE, effective 2025-05-12, covers only live-event tickets and short-term lodging; eCFR current to 2026-09-22) and **FTC Rental Housing Fee Practices ANPRM** (PENDING, 91 FR 12325, 2026-03-13, comments closed 2026-04-13 — does not amend Part 464); `tag-subtopics` deceptive-pricing gap notes the scope. **50-question regression** on the patched pack: 50/50 structure, **46 card hits** (Q04 → US-61, Q12 → US-62), 1 UK boundary, 1 out-of-scope, 1 red line, 1 safety, 3/3 dead-rule traps corrected, 0 borrowed, 0 invented, 362 lookups; archived in `tests/`.
- **v0.6.2** — full QA pass (decision · execution · operational · output · accuracy · structure): old 15 cards rewritten to the template (**Five slots shell** with 5 bullets + **Three actions, in order** with 3 steps); all state-specific numbers removed from `criteria/` (worked examples now live only in `protocols/state-base-cards.md`); US-02 tag `federal only` → `procedure`; state base cards gain cells **G** and **H**; SKILL gains the nine-field **Output format**; stale references fixed (Stage −1, SDP, README, tests README, tag index, RSR sweep, code-map note, Chinese notes); `verify_repo.py` now checks three actions, five slots, topic tags and G/H cells.
- **v0.6.1** — added **`protocols/next-step-protocol.md`** (Stage 3 gap playbook: out-of-scope branch · D1–D4 triage · executable test · five slots for gaps · six-line gap block · stop rules · **rule of 3** against card inflation); SKILL Stage 3 rewritten to point to it; SDP §5 gains a `gap` exit; tests README adds the executable-next-step scoring bar.
- **v0.6.0** — from the 50-question test and follow-up: **62 issue cards** (added **US-61 child labor/minors**, **US-62 NLRA §7 wage discussions**); **city overlays** for the largest city of each top-15 state (`protocols/city-overlays-2026-12-16.md`, cell **F** of every base card); `protocols/tag-subtopics.md` gaps 童工 / 工会 → cards.
- **v0.5.1** — after the **50-question realistic-voice test** (online standard, 2026-12-16): added RSR row for the vacated **DOL 2024 overtime salary-level rule** (removed 2026-05-14; $684/week restored); FL base card + US-14 note the 2025 **CHOICE Act**; US-29 adds the §1005.6(b)(3) late-notice limit; tag-subtopics adds **child-labor gap** and out-of-pack family/criminal; OH card notes the Columbus source-of-income ordinance.
- **v0.5.0** — **60 issue cards** (US-16…US-60 added: employment, consumer, housing, platform, public), **top-15 state base cards** (`protocols/state-base-cards.md`), **tag → subtopic index** (`protocols/tag-subtopics.md`); SDP §4 now points to the cards file.
- **v0.4.1** — added `LICENSE` (MIT), `scripts/verify_repo.py` (refs, versions, cards, code map, license) and `.github/workflows/verify.yml`; README updated (repo map, license, CI).
- **v0.4.0** — GitHub-ready packaging: repo layout (`protocols/`, `criteria/`, `code-maps/`, `tests/`), English `README.md`, Issue Card template, 20-question test moved into `tests/`. Content = v0.3.3.
- **v0.3.3** — `code-maps/code-map-51.md` v1.1: all 51 jurisdictions verified (2026-12-16, 4 batches); corrections incl. privacy: AR/NV → No, LA/OK/VT → enacted-not-in-force; small-claims limits (KS $10,000; WV $20,000; UT $20,000; RI $5,000 …). Added §9 Design note (four layers, four speeds; why criteria remain).
- **v0.3.2** — added `code-maps/code-map-51.md`: one line per jurisdiction (51) mapping topic → code/chapter (employment / housing / consumer / procedure / privacy); logical tier ⚪ except the six verified states (CA/NY/TX/FL/WA/GA). Start of locating: state code base card → Code Map row → SDP §6 entry.
- **v0.3.1** — the five worked base cards (CA / NY / TX / FL / WA) filled from primary/official sources checked 2026-12-16 (deposit, small-claims caps, ARL/noncompete/privacy flags); **GA** added as the out-of-table worked example; US-03 Sources re-tagged to match the cards; pilot record in `tests/pilot-deposit-2026-12-16.md`.
- **v0.3.0** — **replaced the per-class lookup templates (SD-1…SD-10) with one State Base Card per state (8 cells) + one universal Rule Locator (Tag → Code Map → five slots)**. Any new question now adds only a criterion (a five-slot shell + a topic tag); the state base does not change. Criteria table column "SDP class" → "Tag (Code Map)". See `protocols/state-data-protocol.md` (SBL v2.0).
- **v0.2.0** — online standard: added **Stage −1 Jurisdiction Step** (connecting points + city overlay + special jurisdictions); new `protocols/state-data-protocol.md` (five steps, 10 classes, 51-jurisdiction entry table, conflict/cannot-retrieve exits); new `protocols/rule-status-register.md` (alive/dead + quarterly sweep); US-03 becomes the SD-1 pilot; each criterion gains a parameter slot.
- **v0.1.1** — after the 20-question English-reader test: "which state" as question 0 (now folded into Stage −1); US-03 state-not-in-table fallback; source tags aligned with `protocols/verification-log.md`.
- **v0.1.0** — sample: 15 criteria, method skeleton, source discipline.
- **Next**: (1) quarterly sweep per `protocols/rule-status-register.md` §5 (federal register → agencies → the 51 jurisdictions, priority the 15 detailed ones → appellate courts); (2) gaps marked `gap` in `protocols/tag-subtopics.md` — add a card only when the rule of 3 is met (`protocols/next-step-protocol.md` §6), otherwise patch an existing card's "When it fails"; (3) set the GitHub remote (LICENSE copyright is now "Leon"); (4) optional: upgrade the remaining 🟡 tags where official hosts allow direct fetch — VA official domains were unresolved, while NC (ncleg/nccourts), TN (wapp/tnsos) and MI (legislature time-outs) still blocked on 2026-12-17.
- **Caveat**: not legal advice. Statutes and rules change; every citation carries the date it was checked.
