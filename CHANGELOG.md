# Changelog

## v0.8.5 — 2026-12-16 · full QA pass #2 (after ⚪ clean-up): uniform E cells + doc sync
- **E cells uniform (51/51)**: every card now carries the seven SDP flags — `rent_control · ARL · wage_floor · FEPA · mini_WARN · noncompete · privacy`. The 15 detailed cards gained `wage_floor` and `mini_WARN`, plus missing labels: NY `noncompete` (common-law rule; S3100A vetoed 2023-12-22; S9759 passed Senate 2026-06-03, stalled in Assembly) and `privacy No` for NY/FL/WA (FL: FIPA + big-platform-only FDBR; WA: My Health My Data is health-only, HB 1671 stalled) and WA `FEPA` (WLAD, WSHRC).
- **2026 wage floors added (detailed cards)**: CA $16.90 · NY $17.00 (NYC/LI/Westchester) / $16.00 · TX $7.25 · FL $15.00 · WA $17.13 (14–15: $14.56) · GA $5.15 state / $7.25 FLSA · PA $7.25 · IL $15.00 (Chicago $17.05) · OH $11.00 (small employers $7.25) · NC $7.25 · MI $13.73 · NJ $15.92 · VA $12.77 · AZ $15.15 · TN none → FLSA $7.25. **mini_WARN**: 1 for CA, NY, WA (RCW 49.45, 2025), IL, OH (R.C. §4113.31, 2025-09-30), NJ, TN (§§50-1-601–604, 50–99 employees); 0 for TX, FL, GA, PA, NC, MI, VA, AZ (federal WARN only).
- **Findings fixed**: state-card header arithmetic (50 cities = 15 + 35, not + 36); SKILL §5 dropped "Unverified cells remain ⚪"; `Next` list rewritten; SDP §1 E row lists `wage_floor`, §4 records E 7 flags 51/51; docs "下一步" item 3 updated; README PR checklist; **verifier adds C-token and E-seven-flag checks** (51/51 each; 13 OK lines).
- All 13 repo checks pass (37 files). Notes: `_leftovers/trim2A`, `trim2B` (workspace).

## v0.8.4 — 2026-12-16 · detailed-card ⚪ cleared (100 replacements)
- **15 detailed cards**: every non-template ⚪ resolved or corrected — A (AG/courts domains), B (WA privacy RCW 19.373, GA consumer/privacy, PA privacy), D (agency names + official domains in all 15), E (FEPA · noncompete · ARL · rent_control · privacy with value + cite + ✅/🟡), plus FL deposit wear note / FL county human-rights preemption note, GA escrow note and SB 405 status. Non-template ⚪: detailed 147 → **0**; standard stays at 5 notes (7 textual mentions incl. 2 CORR notes).
- **Substantive corrections**: GA ARL = 1 (O.C.G.A. §§13-12-1–3 + §10-1-439.5); GA FEPA = 1 public-employment only (GCEO); GA deposit escrow/bond rules apply to all landlords (§§44-7-31, -32; the "10+ units" note was wrong); GA SB 405 tabled 2026-03-06; PA rent control = no statewide cap, **no express preemption statute**; PA ARL 0; OH preemption R.C. 5321.19(A)/5321.20 (2022 HB 430); NC ARL 1 (G.S. §75-41), preemption §42-14.1; TN noncompete 2026 statute (T.C.A. §§50-1-210/-211, $70k floor, eff. 2026-07-01), TN ARL 1 (§47-18-133); VA ARL 1 (§§59.1-207.45–.49); NJ ARL 0 (P.L.2023 c.241 health-club only); CA rent control = AB 1482 statewide + local (LA RSO; Costa-Hawkins).
- Header note updated: after the four clean-up passes neither card set carries an unverified ⚪ field value. All 12 repo checks pass (37 files). Notes: `_leftovers/dtrimA–C`（工作区） (workspace).

## v0.8.3 — 2026-12-16 · leftovers 1–3 closed (⚪ reduction · 4 open items · detailed-C footnotes)
- **Standard-card ⚪ cleared (127 replacements)**: agency / regulator / self-help official domains, E-flag negative findings, privacy "No" confirmations (as of 2026-12-16), deposit-minor notes and remaining C/F notes across the 36 standard jurisdictions. Non-template ⚪ in the standard section: 175 → **5 textual mentions** (3 genuine open: AK local rent ordinances, AR WARN filing confidentiality §11-10-314, MS §71-1-87 cite; 2 are CORR notes). Notable corrections: NV deposit does require a signed receipt on request (NRS 118A.250); MT rent preemption cite confirmed §7-1-111(26); NH Manchester has a rental Certificate of Compliance overlay (ch. 150); NE Omaha minimum-wage ordinance (from 2026-10-01) added to NE cell E; DE mini-WARN corrected to 0.
- **4 open ⚪ resolved**: CA AB 2781 (Ch. 98, 2026) signed 2026-07-16, non-urgency → **effective 2027-01-01** (Gov. Code §9600(a)), changes only the $5,000 threshold to $6,250, tiers stay $30/$50/$75/$100; FL HB 837 (Ch. 2023-15 §28) applies only to causes accruing **after 2023-03-24** (earlier injuries remain 4-year); TN §8-21-401(f)(1) clerk fee **$50** from 2026-01-01 (2025 Pub. Ch. 486; $42 is the short-term mental-health line); **GA/IL/OH/TN have no statewide small-claims fee schedule** (GA statutory cap $22; IL rate by county board; OH by each court; TN clerk fee $50 statewide + county litigation tax/sheriff fees).
- **Detailed-card C footnotes (15 states)**: appeal bond/undertaking (or none), fee-waiver form/cite, **PA Philadelphia Municipal Court small claims $12,000** (42 Pa.C.S. §1123(a)(4)), **NC court-ordered nonbinding arbitration** on appealed small-claims money judgments (G.S. 7A-37.1; 30 days after award to request trial de novo; summary ejectment and pure account claims excluded). Note PA fee-waiver procedure was rewritten effective **2026-11-01** — the cards follow Pa.R.J.A. 1990, not the old Rule 240 petition.
- SKILL / README / docs / criteria header / tests README / verification-log (§〇之四) synced; all 12 repo checks pass (37 files). Research notes: `_leftovers/` (workspace).

## v0.8.2 — 2026-12-16 · full QA pass (6 dimensions)
- **Decision logic**: SKILL Stage 2 **Gate A now lists all seven tags** (privacy · procedure were missing from the gate list although `privacy` and `procedure` cards exist); SKILL §3 comparison table loses its state numbers (CA 21 / NY 14 / TX 30) — state figures live only in base cards; README Contributing rule corrected ("a state number belongs only in `state-base-cards.md`; the code map carries only the small-claims cap").
- **Execution logic**: criteria header v0.6.2 → v0.8.2; tests README note updated (51 cards · 50 cities; v0.7–v0.8 data additions do not change card logic or baselines); README verifier list updated; **`verify_repo.py` adds two checks** — F-cell city must equal the city-overlay heading, and SBL version must match across SDP/SKILL/README.
- **Operational logic**: **C cells of the 15 detailed cards upgraded to the same granularity as the 36 standard cards** (filing fee · lawyer · appeal · SOL written/PI/oral · arb_law; cites + ✅/🟡/⚪). Examples: CA $30/$50/$75/$100, lawyer barred with statutory exceptions, appeal = new hearing within 30 days, SOL 4/2/2, CCP §§1280–1294.4; NY fee $15/$20, appeal = record review (30 days), SOL 6/3/6, CPLR Art. 75; TX $54 fee, appeal de novo 21 days, SOL 4/2/4, CPRC ch. 171; FL $55–$300, appeal not de novo, SOL 5/2/4 (2023 tort reform → 2 years), ch. 682; WA $35 (+$15 county surcharge), appeal de novo on the record, SOL 6/3/3, RCW 7.04A; GA county fees, appeal de novo 30 days, SOL 6/2/4; PA 2026 MDJ tiers $68.50–$171, appeal de novo 30 days, SOL 4/2/4; IL Cook/Will fees, appeal to Appellate Court, SOL 10/2/5; OH Hamilton/Franklin fees, appeal to Court of Appeals, SOL 6/2/4; NC $96, local cap $5,000–$10,000 note, appeal de novo 10 days, SOL 3/3/3; MI $30/$50/$70, lawyer barred, limited appeal 7 days, SOL 6/3/6; NJ $35, appeal to Appellate Division 45 days, SOL 6/2/6; VA ≈$46–$50, lawyer barred, appeal de novo 10 days, SOL 5/2/3; AZ $30+county, **no appeal**, SOL 6/2/3; TN county fees ($145.75 Davidson / $240.50 Franklin), appeal de novo 10 days, SOL 6/1/6.
- **Output logic**: NY F-cell "NYC" → "New York City" (matches overlay heading); IN/KY/OR F-cell city tokens normalised (`Indianapolis（Indianapolis/Marion County）`, `Louisville（…）`, `Portland（OR）`); "gap block (six lines + one)" wording standardised across SKILL/README/tests; 3-question spot test re-run (see `_qa_us_v081/`).
- **Accuracy**: H-cell wording fixed — "等级以各格标出的 ✅/🟡/⚪ 为准（未标者按 ⚪ 用）" instead of "各格自带" (A/B/G lines in detailed cards carry no tag); verification-log §〇 conflict leftovers marked as resolved by §〇之二; criteria carry federal dollar figures only (0 state numbers); code-map v1.2 referenced everywhere; 50 cities = 15 + 35 (DC = state) arithmetic fixed.
- **Structure**: SBL version alignment check added; docs/sample-notes-zh, tests/README, README repo map updated; all checks pass (37 files).

## v0.8.1 — 2026-12-16 · close-out: 51/51 deposit slots · SOL/arb_law · 4 conflicts resolved
- **Deposit five slots for the last 9 detailed cards** (PA · IL · OH · NC · MI · NJ · VA · AZ · TN) → **51/51 cards** now carry a `押金五槽` line. Examples: PA 30 days, 2× only on the unpaid balance, cap 2 months first year / 1 month renewal; IL 30-day itemized statement with receipts, 45-day full refund, 2×; OH 30 days, double only the wrongly withheld part; NC 30 days (interim 60), cap 2 weeks / 1.5 / 2 months; MI 30-day notice, 45-day suit deadline, 2×, cap 1.5 months, 2026 PA 102 e-refund; NJ 30 days, 2× + fees, cap 1.5 months (owner-occupied ≤2 units exempt); VA 45 days (+15), 2 months cap, no multiplier; AZ 14 days + demand, 2×, cap 1.5 months (✅ statute); TN no fixed return deadline, no multiplier, URLTA counties >75,000 only.
- **SOL + arb_law for all 36 standard cards**: written-contract and personal-injury limitation years + oral where useful, and the state's general arbitration statute (UAA/RUAA or own chapter) — each with cite and ✅/🟡. Standard-section ⚪ fell from 345 (v0.7.0) to **175**.
- **4 conflicts resolved** (notes in `protocols/verification-log.md` §〇): **VT** small-claims cap **$10,000** (12 V.S.A. §5531(a), 2023 No. 46 eff. 2023-06-05; the $5,000 form was the pre-2023 revision; $5,000 only §5531(e)); **WV** filing fee **$50/$55/$60/$70** = §50-3-1(a) tier + §50-3-1(g) $20, per SCA-MI-400 rev. 07/04/2025; **DC** Motion for Judicial Review **14 calendar days** (Super. Ct. Civ. R. 73(b)(4)(A)(i), PO 25-02; CMP 10 business days obsolete) and appeal application 3 business days (§17-307(b) says "three days"); **MT** filing fee **$30** = §25-35-608 $20 + §3-1-317 $10 tech surcharge (defendant $20).
- **SDP → SBL v2.4**; verifier requires `押金五槽` in every card (51); SKILL / README / docs / CHANGELOG updated. Research notes: `_state_cards_batch3/` (workspace).

## v0.8.0 — 2026-12-16 · standard-card fill-in pass (deposit five slots · C/E columns · 50 cities)
- **Deposit five slots for all 36 standard cards** (`protocols/state-base-cards.md`): each gains a `押金五槽` line — deadline + trigger · itemization · normal wear · penalty · cap, with cites and ✅/🟡/⚪ tags. Deposit samples now cover **42/51** cards (6 detailed + 36 standard).
- **C column** for the 36 standard cards: verified **filing fee / lawyer / appeal de novo** per state (still-unknown points left ⚪); small-claims cap corrections where the law changed.
- **E column** negative findings filled: **mini_WARN** (0/1), **rent_control** (statewide / preemption / none), **ARL** (general automatic-renewal law 0/1), plus other flags touched by the research.
- **City overlays extended 15 → 50 cities** (`protocols/city-overlays-2026-12-16.md`): added the largest city of each of the 35 remaining standard jurisdictions (DC needs none — city = state); each cell F now points to the overlay.
- **Notable corrections**: AL deposit return 60 days (§35-9A-201, not the old 35); CO HB25-1249 effective 2026-01-01; CT 21 days / 15 days after forwarding address; ID small-claims cap $5,000 → $15,000 (2026 ch. 196); MA and MN mini-WARN = 0; MD ARL cite §14-1328; OK deposit return 45 days; SD deposit return 21 days (SL 2026 ch. 179); SC magistrate fee → $105 from 2027-01-01; WI small-claims filing total $124 (Milwaukee $131.50); VT card flags a conflict between §5531 ($10,000) and the official form ($5,000).
- **SDP → SBL v2.3**; SKILL / README / docs updated; `verify_repo.py` now requires a `押金五槽` line in every card and ≥50 city sections. Research notes: `_state_cards_batch2/（batchA–F，工作区，不在仓库内）` (verified 2026-12-16).

## v0.7.0 — 2026-12-16 · 51-jurisdiction state base cards complete
- **Added the remaining 36 standard state base cards** to `protocols/state-base-cards.md` (AL AK AR CO CT DE HI ID IN IA KS KY LA ME MD MA MN MS MO MT NE NV NH NM ND OK OR SC SD UT VT WV WI WY DC), same 8-cell template A–H as the 15 detailed cards.
- **B Code Map**: employment/housing/consumer/procedure/privacy copied from the verified `code-maps/code-map-51.md` v1.1; added **`public`** (state open-records statute + cite) for every state.
- **C**: small-claims cap from the Code Map; filing fee / lawyer / appeal de novo recorded only where verified this round (✅/🟡), otherwise ⚪.
- **D/E/F**: AG, labor, civil-rights agency, regulator, self-help; flags (rent_control, ARL, wage_floor, FEPA, mini_WARN, noncompete, privacy); largest city + municipal code, city overlay marked ⚪ (only the 15 largest cities have verified overlays).
- **SDP → SBL v2.2**; head says all 51 jurisdictions built (15 detailed + 36 standard). `verify_repo.py` now expects **51** cards and checks A–H cells on every card. SKILL / README / docs / RSR sweep text updated.

## v0.6.3 — 2026-12-16 · 16 CFR Part 464 into RSR + 50-question regression
- **RSR**: added **FTC Rule on Unfair or Deceptive Fees (16 CFR Part 464)** — LIVE, effective 2025-05-12 (90 FR 2166, 2025-01-10); covers only **live-event tickets and short-term lodging** (total price incl. mandatory fees; not airfare, car rental, restaurant surcharges, ordinary long-term rent); eCFR current to 2026-09-22 ✅. Added **FTC Rental Housing Fee Practices ANPRM** — PENDING (91 FR 12325, 2026-03-13; comments closed 2026-04-13; expressly does **not** amend Part 464). `tag-subtopics` deceptive-pricing gap now states the Part 464 scope.
- **50-question regression** (same questions, online standard, 10 sessions × 5) on v0.6.2 + RSR patch: 50/50 structured; **46 card hits** (Q04 → US-61, Q12 → US-62 — both were gaps in v0.5.0) + 1 jurisdiction boundary (Q47) + 1 out-of-scope (Q48) + 1 red line (Q49) + 1 safety gate (Q50); dead-rule traps 3/3 (Q14, Q26, Q32); 0 borrowed state numbers; 0 invented citations (spot check); 362 lookups (avg 7.2). Q17/Q18/Q20 correctly apply Part 464's scope limit.
- Archived `tests/raw-answers-50-regression-2026-12-16.md`, `tests/report-50-regression-2026-12-16.md`; updated `tests/README.md`, `tests/questions-50.md` header, README Tests/Status, `docs/sample-notes-zh.md`.

## v0.6.2 — 2026-12-16 · Full QA pass (decision · execution · operational · output · accuracy · structure)
- **Old 15 cards rewritten to the template**: every card now has a 5-bullet **Five slots shell** and **Three actions, in order** (3 numbered steps); US-01 / US-04 / US-13 / US-14 previously had no ordered actions at all.
- **No state numbers in `criteria/`**: removed the US-03 state table, the US-10 California salary figure, US-13 state caps, US-14 Florida-specific figures and US-04 state effective dates; worked examples live only in `protocols/state-base-cards.md`.
- **Taxonomy**: US-02 topic tag `federal only` → `procedure`; SKILL table tags for US-02/05/06/07 aligned with the cards (7 tags only).
- **Base cards**: all 15 now carry cells **G 联邦地板** and **H 核验元** (8 cells as SDP §1 requires).
- **Output format**: SKILL §2 gains the nine-field output block used by the tests; README / tests README updated (the seven-field 20-question baseline is noted as historic).
- **Stale references fixed**: SKILL Stage −1 (top-15 base cards, not five), SDP header/§4/§2 step 5 (Next-Step Protocol), tag index, RSR sweep (15 states), code-map note, template (SDP class), docs/sample-notes-zh.md rewritten for v0.6.2, verification-log scope note, README repo map adds the gap-protocol pilot.
- **Verifier strengthened**: checks 3 ordered actions, 5 slot terms, valid topic tags, and G/H cells.

## v0.6.1 — 2026-12-16 · Next-Step Protocol (the no-card path)
- Added **`protocols/next-step-protocol.md`** (v1.0): out-of-scope branch → D1–D4 gap triage (clock · doorstep risk · leverage holder · forum) → the **executable test** (verb+object, channel, time, output, sequence reason) → five slots for gaps → six-line gap block → stop rules → **rule of 3** against card inflation (one pattern = gap; ≥3 independent questions + common/stable/substantive → one card; prefer a one-line patch to an existing card).
- SKILL Stage 3 rewritten to the protocol; §9 table adds the no-card path row; SDP §5 adds the `gap` exit; tests README adds the executable-next-step scoring bar (hit card / gap handled / out of scope handled as three outcomes); README updated. Version 0.6.1.
- Pilot `tests/pilot-gap-protocol-2026-12-16.md`: 4 real gap questions (Q17/Q27/Q42/Q45) re-run under the protocol → 4/4 gap block, 4/4 five slots, 4/4 executable test.

## v0.6.0 — 2026-12-16 · US-61/US-62 + city overlays
- **Issue cards: 60 → 62.** Added **US-61** (child labor / minors: FLSA hazardous-occupation orders + state hour caps) and **US-62** (NLRA §7 concerted activity / wage discussions, 6-month NLRB charge clock) — both gaps found by the 50-question test (Q04, Q12).
- **City overlays:** new `protocols/city-overlays-2026-12-16.md` — the largest city of each top-15 state (LA · Houston · Miami · NYC · Philadelphia · Chicago · Columbus · Atlanta · Charlotte · Detroit · Newark · Virginia Beach · Seattle · Phoenix · Nashville), verified 2026-12-16; each state base card gains cell **F 城市**.
- Renamed the criteria file to `criteria/us-criteria-62.md`; `protocols/tag-subtopics.md` now routes 童工 → US-61, 工会/集体谈判 → US-62; verify_repo checks 62 cards.
- Added `tests/questions-real-50.md`, `tests/raw-answers-real-50-2026-12-16.md`, `tests/report-real-50-2026-12-16.md`: 50 real posts from Law / Workplace / Money StackExchange, run on v0.6.0 (online standard). Result: 50/50 structured, 39 card hits, 11 gaps/out-of-scope handled, 50/50 executable answers, 0 borrowed state numbers, 0 invented citations.

## v0.5.1 — 2026-12-16 · 50-question realistic-voice test + fixes
- Added `tests/questions-50.md`, `tests/raw-answers-50-2026-12-16.md`, `tests/report-50-2026-12-16.md`: 50 new casual-voice questions (online standard, 10 sessions × 5) covering 7 tags, top-15 states + out-of-table OR, dead-rule traps, gaps, UK boundary, out-of-scope, red line, safety.
- Result: 50/50 structured; 45 card hits + 2 in-scope gaps + 1 out-of-scope + 1 red line + 1 safety; 3/3 dead-rule traps corrected (FTC non-compete, click-to-cancel, CARS Rule); 0 borrowed state numbers; 0 invented citations.
- Fixes from the run: RSR row for the vacated **DOL 2024 overtime salary-level rule** (removed 2026-05-14; $684/week restored); FL base card + US-14 note the 2025 **CHOICE Act**; US-29 adds the §1005.6(b)(3) late-notice limit; tag-subtopics adds **child-labor gap** and out-of-pack family/criminal; OH card notes the Columbus source-of-income ordinance.

## v0.5.0 — 2026-12-16 · 60 issue cards + top-15 state base cards + tag → subtopic index
- **Issue cards: 15 → 60.** New: US-16…US-25 (employment: final pay, UI, FMLA, ADA, harassment, workers' comp, retaliation, deductions, misclassification, background checks); US-26…US-37 (consumer: TCPA, debt suit, identity theft, Reg E, student loans, timeshare, lemon, undelivered goods, FCBA, credit repair, hospital aid, insurance); US-38…US-46 (housing: eviction, repairs, retaliation, entry, rent increase, lockout, screening, roommates, foreclosure); US-47…US-51 (platform: breach, gig deactivation, NCII/doxxing, deepfake, marketplace); US-52…US-56 (public: FOIA, fair hearing, SSDI, police, voting); US-57…US-60 (OSHA, voucher discrimination, payday loans, court fines).
- **State base cards:** `protocols/state-base-cards.md` — 8-cell cards for the **top 15 states** (CA·TX·FL·NY·PA·IL·OH·GA·NC·MI·NJ·VA·WA·AZ·TN); SDP §4 now points there; other 36 → code map + runtime lookup.
- **Tag → subtopic index:** `protocols/tag-subtopics.md` — 7 tags × sub-topics → search words, chapter hint, card ID or `gap`.
- Renamed the criteria file to `criteria/us-criteria-62.md`; all references updated. `scripts/verify_repo.py` now checks 60 cards, 15 base cards, 7-tag index.

## v0.4.1 — 2026-12-16 · License + CI checks
- Added `LICENSE` (MIT, 2026 Leon) and updated README license section.
- Added `scripts/verify_repo.py`: markdown reference resolution (archived tests exempt), no pre-repo filenames, version alignment (`SKILL.md` / `README.md` / `CHANGELOG.md`), 15 criteria cards with required sections + source tags, 51 × 8 code-map rows, five-slot vocabulary, rule-status vocabulary, LICENSE.
- Added `.github/workflows/verify.yml` (runs on push / pull_request).

## v0.4.0 — 2026-12-16 · GitHub-ready packaging
- Repo layout: `SKILL.md` · `protocols/` · `criteria/` · `code-maps/` · `tests/` · `docs/`.
- Added English `README.md` (why-pro **protocol** not answers; at-a-glance entry; repo map; contribution guide; PR checklist; license placeholder).
- Added `criteria/_TEMPLATE_issue-card.md` (with 3 regression questions).
- Added `tests/README.md`, `tests/questions-20.md` (expected pulls + traps + scoring); moved the recorded 20-question run and the deposit pilot into `tests/`.
- Content unchanged from v0.3.3.

## v0.3.3 — 2026-12-16 · Code Map fully verified + design note
- `code-maps/code-map-51.md` v1.1: **all 51 jurisdictions verified** (4 batches, raw in `code-maps/verification-2026-12-16/`); added code-site and confidence columns.
- Corrections: AR/NV privacy → No (was wrongly Yes); LA=**LDPA 2026** (eff. 2027-01-01), OK=**OKCDPA 2026** (eff. 2027-01-01), VT=**VDPOSA 2026** (eff. 2028-01-01), AL=**APDPA 2026** (eff. 2027-05-01) flagged enacted-not-in-force; small-claims limits (KS $10,000; WV $20,000; UT $20,000; TN $25,000; RI/AZ/CT $5,000; AK $10,000; PA $12,000; NC $10,000; OH $6,000; WI $10,000→$15,000 2027-01-01 …); chapter fixes (MI MCL 408.411; ID §1-2301; ND ch.27-08.1; MT Title 25 ch.35; WV ch.21 art.5C; WY Title 1 ch.21 art.12; UT deposit ch.17; SD §43-32-6.1).
- Added `SKILL.md` §9 Design note: four layers, four speeds (method / issue cards / rule status / state data); why cards remain as shells.

## v0.3.2 — 2026-12-16 · Code Map 51
- Added `code-maps/code-map-51.md` v1.0: one row per jurisdiction, topic → code/chapter (employment / housing / consumer / procedure / privacy).

## v0.3.1 — 2026-12-16 · Worked cards filled + deposit pilot
- Five worked base cards (CA / NY / TX / FL / WA) filled from primary/official sources (checked 2026-12-16): deposits, small-claims caps, ARL / non-compete / privacy flags.
- GA added as out-of-table worked example card (O.C.G.A. §44-7-34: 30 days; no statutory multiple).
- US-03 Sources re-tagged per state; deposit pilot recorded (`tests/pilot-deposit-2026-12-16.md`).

## v0.3.0 — 2026-12-16 · One base per state, one locator (SBL v2.0)
- Replaced the per-class lookup templates (SD-1…SD-10) with:
  - **State Base Card** (8 cells, same for every question) + **universal locator** (Tag → Code Map → section → five slots) + **five slots** (coverage · clock · amount · procedure · exception).
- `criteria/us-criteria-62.md`: every card became a five-slot shell + topic tag.

## v0.2.0 — 2026-12-16 · Online standard
- Added Stage −1 Jurisdiction step; `protocols/state-data-protocol.md` (five steps, 10 classes, 51-jurisdiction entry table, exits); `protocols/rule-status-register.md` (LIVE/VACATED/WITHDRAWN; quarterly sweep).

## v0.1.1 — 2026-12-16 · After the first 20-question run
- "Which state" as first question; out-of-table fallback in US-03; source tags aligned with the verification log (⚪/🟡).

## v0.1.0 — 2026-12-16 · Sample 15
- English U.S. sample: three-stage entry skeleton, 15 criteria (four-part: Rule · Why · When it fails · Sources), source tags, red lines.
