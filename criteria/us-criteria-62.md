# The Issue Cards — U.S. Edition (v0.8.10 · 62 cards)

**62 cards**: US-01 … US-15 (first sample) + US-16 … US-60 (added v0.5.0) + US-61 … US-62 (added v0.6.0: child labor · NLRA concerted activity). Each card is a shell: it says what to look up and what to do in what order.

Each item has the same parts: **Rule** → **Why** → **Five slots shell** (5 bullets) → **Three actions, in order** (3 steps) → **When it fails** → **Sources** (with source tags). The five-slot shell is the parameter block introduced in v0.3.0.

> **No state-specific numbers live in this file.** A card's logic is fixed; state numbers (days, caps, multipliers, thresholds) are retrieved at run time per `protocols/state-data-protocol.md` (one **state base card** + **five slots**: coverage · clock · amount · procedure · exception) and checked against `protocols/rule-status-register.md` (LIVE / VACATED / WITHDRAWN). Worked examples with dates and section numbers live in `protocols/state-base-cards.md` (top 15 states, checked 2026-12-16) — never borrow one state's number for another.

> Source tags: ✅ = primary text read · 🟢 = case · 🟡 = reported · ⚪ = unverified
> Federal figures and deadlines checked 2026-12-15/16; verify before relying on them.

---

## US-01 · Fired with no reason: "at-will" is the default — check four exceptions first

> **Topic tag** · `employment`
> **Federal anchor** · state common law at-will; exceptions: Title VII / ADA / ADEA; WARN Act, 29 U.S.C. §§2101–2109 ✅
> **Pull** · employment × employer — fired with no reason or a vague reason; no statutory severance

**Rule**
Most U.S. private employment is at-will: either side can end the relationship at any time, for any reason or no reason. **There is no automatic severance (no "N months").** Before concluding "I get nothing," check four exceptions:
- **Protected class or retaliation** → file an EEOC charge (see US-09).
- **A promise** — offer letter, handbook, policy, or conduct that creates an implied contract; or promissory estoppel.
- **A just-cause regime** — union CBA, civil service, or a written "for cause only" clause.
- **Mass layoff / plant closing** → WARN Act: 100+ employees, 60 days' written notice, 50+ affected at a single site.

Separately, collect what you are owed **regardless of at-will**: final wages, accrued vacation (if state law or contract says so), earned commissions, and the COBRA notice.

**Why**
Under at-will, "unfair" is not automatically "illegal." The lever is not fairness — it is fitting a statutory or contractual exception. If you do not fit one, the fastest money is almost always what the employer owes anyway, not a wrongful-termination claim.

**Five slots shell**
- `coverage` — private employee × employer in the state; public employees, union CBA, and written "for cause" contracts are separate tracks
- `clock` — final-pay deadline (state); WARN 60-day notice; EEOC/state charge deadline if discrimination (US-09)
- `amount` — final wages, accrued vacation (if owed), commissions; WARN penalties; no automatic severance
- `procedure` — written demand → state wage claim or small claims; EEOC charge if discrimination; DOL WHD for overtime/minimum wage
- `exception` — the four exceptions; state wrongful-discharge law (Montana's WDEA); a signed release

**Three actions, in order**
1. Write to HR for the written reason, your final pay stub, accrued-vacation balance, and any severance policy; do not sign a release.
2. Check the four exceptions: protected class/retaliation (US-09), a promise (offer letter/handbook), a just-cause regime (CBA/civil service), or WARN (100+ employees; 50+ affected).
3. Send a written demand for unpaid final wages/vacation; file a state wage claim or small claims if not paid; if discrimination, file an EEOC charge before the deadline (US-09).

**When it fails**
- **Montana** is the only state with a general wrongful-discharge statute (WDEA) — check its terms; elsewhere at-will governs.
- A signed contract "for cause only," or an internal policy that creates an implied contract, overrides at-will.
- WARN only applies to employers with 100+ employees; many states have their own (stronger) plant-closing laws.
- A negotiated severance is a contract, not an entitlement — and it usually contains a release.

**Sources**
- At-will: state common law (varies by state) ⚪
- WARN Act, 29 U.S.C. §§2101–2109: 60 days' notice; 100+ employees; 50+ affected at a single site ✅ (DOL)
- Vacation pay: not required by federal FLSA — state law or contract ⚪

---

## US-02 · The arbitration clause: the gate that closes the courthouse

> **Topic tag** · `procedure`
> **Federal anchor** · Federal Arbitration Act, 9 U.S.C. §§1–16 ✅; EFAA (2022) ✅
> **Pull** · contract / app × employer or platform — arbitration clause before suing

**Rule**
Before you sue — or join a class action — read the contract, the app's terms of service, and the offer letter for an **arbitration clause**, especially one with a **class-action waiver**. Courts enforce these under the Federal Arbitration Act. Then look for four doors out:
- **Opt-out window** — many clauses let you opt out within a stated window after accepting.
- **Small-claims carve-out** — many clauses exclude small-claims court.
- **Injunctive-relief carve-out** — some allow court for urgent relief.
- **EFAA (2022)** — sexual harassment or sexual assault claims can be taken to court at the employee's election.

If none applies, your dispute goes to private arbitration: you file with AAA/JAMS, **filing fees may be hundreds to thousands upfront**, and the award is rarely appealable.

**Why**
This is the biggest structural difference from a civil-law system: the arbitration clause is a **silent gate** that turns a class action into a small private case. Check the clause first — filing in court just to be sent back to arbitration wastes months.

**Five slots shell**
- `coverage` — employee, applicant, or consumer bound by a contract/app ToS; EFAA carve-out for sexual harassment or sexual assault
- `clock` — opt-out window stated in the clause; deadline to move to compel or oppose arbitration
- `amount` — filing fees, arbitrator fees, exposure vs. court; the class waiver's effect on the value of the claim
- `procedure` — read the clause → exercise the opt-out or a carve-out → raise the clause before filing → arbitration (AAA/JAMS)
- `exception` — no valid agreement; arbitrability not delegated; small-claims carve-out; urgent injunctive relief; EFAA

**Three actions, in order**
1. Find the arbitration clause and class waiver in the contract / app ToS / offer letter; calendar any opt-out deadline and send a written opt-out if you want out.
2. Check the four doors out: opt-out window, small-claims carve-out, injunctive-relief carve-out, EFAA (sexual harassment or assault).
3. If none applies, do not file in court first: raise the clause and demand arbitration with AAA/JAMS; keep the fee schedule and all correspondence.

**When it fails**
- No valid agreement (no signature, no assent, a clause buried in a link) → a court may refuse to compel arbitration.
- Clause does not delegate arbitrability to the arbitrator → a court decides.
- Small-claims court (if carved out) or urgent injunctive relief.
- EFAA (effective 2022-03-03): sexual harassment/assault disputes, at the employee's election.

**Sources**
- Federal Arbitration Act, 9 U.S.C. §§1–16 ⚪ (well-known statute; text not read line-by-line for this sample)
- *Epic Systems Corp. v. Lewis*, 584 U.S. 497 (2018) (class-action waivers enforceable) 🟢
- Ending Forced Arbitration of Sexual Assault and Sexual Harassment Act, Pub. L. 117-90 (2022) ✅

---

## US-03 · Security deposit: the deadline is state law, not federal

> **Topic tag** · `housing`
> **Federal anchor** · none federal — state security-deposit statutes (see the state base cards / Code Map) ⚪
> **Pull** · housing × landlord — deposit withheld, or no itemized statement

**Rule**
Know three numbers before you move: the **return deadline**, the **penalty** for wrongful withholding, and whether **normal wear and tear** can be deducted. All three are **state law** — there is no federal deposit statute. Two things usually decide the fight: whether you gave a **written forwarding address** (the clock often runs from it), and whether the landlord sent an **itemized statement** (a missing statement is itself a violation in many states).

**Why**
Normal wear and tear is **not deductible** in most states. A missing **itemized statement** is itself a violation, and the statutory penalty is often 2–3× the deposit — more than the deposit itself.

**Five slots shell**
- `coverage` — residential lease; who is covered / exemptions (varies by state; roommates and subtenants — US-45)
- `clock` — return deadline + what starts it (move-out vs. written forwarding address)
- `amount` — penalty multiple (bad-faith vs. ordinary) + small-claims cap
- `procedure` — itemized statement required? · written demand · small-claims filing
- `exception` — unpaid rent · actual damage · cleaning beyond move-in condition · small deductions exempt from an itemized statement

**Three actions, in order**
1. Give a **written forwarding address** and keep proof of delivery — in many states the clock does not start until you do.
2. Photograph/video the unit at move-out; keep a dated inventory, the lease, rent receipts, and the move-in condition report.
3. Send a written demand citing the state deposit statute and asking for the itemized statement; if ignored, file in small claims (check the cap and the deadline in the state base card).

**When it fails**
- Unpaid rent, actual damage, or cleaning beyond "move-in condition."
- The clock runs from move-out **and** forwarding address in many states.
- Cities may add rules; check the state statute first.
- **Your state is not in the top-15 base cards** — the deadline and penalty are ⚪ until retrieved: do not borrow another state's number; run the three actions and verify your state's statute (Code Map → official code / state AG / legal aid).

**Sources**
- No federal deposit statute ⚪
- State security-deposit statutes — worked examples with dates and section numbers live in `protocols/state-base-cards.md` (CA / NY / TX / FL / WA / GA, checked 2026-12-16) ✅
- 50-state locator: `code-maps/code-map-51.md` → the state's housing row

---

## US-04 · Auto-renewal: the federal click-to-cancel rule is dead — use ROSCA and state law

> **Topic tag** · `consumer`
> **Federal anchor** · ROSCA, 15 U.S.C. §§8401–8405 ✅; FTC Part 425 (2024) VACATED — see Rule Status Register
> **Pull** · consumer × subscription seller / platform — recurring charge after cancel

**Rule**
**The FTC's 2024 "click-to-cancel" rule was vacated** by the Eighth Circuit on July 8, 2025. The FTC restored the pre-2024 Part 425 (which covers only "prenotification" plans) on Feb 12, 2026, and opened a new rulemaking in March 2026 — **no replacement rule is in force as of late 2026**.

What you actually have:
- **Federal: ROSCA** (15 U.S.C. §8403) — clear disclosure, express informed consent, and a simple mechanism to stop recurring charges. Enforced by the FTC and by state AGs (15 U.S.C. §8405).
- **State law** is the main weapon: California Automatic Renewal Law (Bus. & Prof. Code §17600 et seq., as amended — see CA base card); New York; New York City; Minnesota; Colorado; Vermont; Virginia.

Cancel in writing; cite ROSCA or your state ARL; demand a refund of charges after the cancellation date; complain to the state AG or the FTC.

**Why**
Most people still quote the dead federal rule. The live lever is state law (California is the strongest) plus ROSCA. Being specific ("under Cal. Bus. & Prof. Code §17602") moves faster than "this is illegal."

**Five slots shell**
- `coverage` — consumer subscription or recurring charge; not B2B; fixed-term contracts separate
- `clock` — renewal date, cancellation lead time, charge date; effective date of the state ARL
- `amount` — refund of charges after cancellation; statutory penalties (state)
- `procedure` — cancel in writing → written refund demand → state AG / FTC (ROSCA) → small claims
- `exception` — fixed-term contracts with early-termination fees; cancellation usually stops the next charge, not the current period; B2B

**Three actions, in order**
1. Cancel in writing today (keep the timestamp and screenshot or email), cite the state ARL and ROSCA, and demand written confirmation.
2. Dispute the post-cancellation charge in writing and demand a refund of charges after the cancellation date.
3. If ignored, complain to your state AG (ARL) and the FTC (ROSCA); file in small claims for the amount.

**When it fails**
- Fixed-term contracts with early-termination fees — the law covers the **renewal**, not the whole term.
- Cancellation usually stops the **next** charge, not the current period.
- Business-to-business subscriptions — consumer statutes do not apply.

**Sources**
- ROSCA, 15 U.S.C. §§8401–8405 ✅
- 16 CFR Part 425 (2024 amendments vacated; pre-2024 text restored Feb 12, 2026) ✅ (Federal Register)
- *Custom Communications, Inc. v. FTC*, 142 F.4th 1060 (8th Cir. July 8, 2025) 🟢
- State ARLs (CA Bus. & Prof. Code §17600 et seq.; other states) — see state base cards ⚪

---

## US-05 · Credit report error: 30 days, then delete (FCRA §611)

> **Topic tag** · `consumer`
> **Federal anchor** · FCRA, 15 U.S.C. §1681i (30-day reinvestigation) ✅
> **Pull** · consumer × credit bureau or furnisher — error on a credit report

**Rule**
- Dispute **in writing** with each credit bureau (Equifax / Experian / TransUnion): the bureau must reasonably reinvestigate within **30 days** (plus 15 if you send more information during the period) — 15 U.S.C. §1681i(a)(1).
- The bureau must notify the **furnisher** within **5 business days** (§1681i(a)(2)).
- If the item cannot be verified, it must be **deleted or corrected** (§1681i(a)(5)).
- **Identity theft**: use the Identity Theft Report from IdentityTheft.gov, then dispute/block (see US-28).
- Sue within **2 years of discovery, or 5 years of the violation** (§1681p); statutory damages $100–$1,000 per violation plus actual damages and attorney's fees (§1681n).

**Why**
You do not need a lawyer to start, and the clock runs against the bureau, not you. The 30-day wall is what makes a written dispute stronger than a phone call.

**Five slots shell**
- `coverage` — consumer; credit bureau and furnisher; items on a consumer report
- `clock` — 30-day reinvestigation (+15); 5 business days to notify the furnisher; suit within 2 years of discovery or 5 years of the violation
- `amount` — delete or correct; statutory $100–$1,000 per violation + actual damages + fees
- `procedure` — written dispute to each bureau → dispute with the furnisher → identity-theft report if applicable → suit
- `exception` — frivolous or irrelevant dispute; item verified as accurate; dispute only with the bureau and never the furnisher

**Three actions, in order**
1. Send a written dispute (certified mail) to each credit bureau with account numbers and documents; keep the delivery receipt and date.
2. Send the same dispute to the furnisher; if identity theft, file at IdentityTheft.gov and attach the report.
3. Diary the 30-day clock; if the item is not deleted or corrected, follow up in writing and consider suit within 2 years of discovery (or 5 years of the violation).

**When it fails**
- Dispute is judged frivolous or irrelevant (§1681i(a)(3)).
- The item is verified as accurate.
- You dispute only with the bureau and never contact the furnisher — keep both in the loop.
- "Credit repair" firms promising to delete accurate information: illegal, and it does not work.

**Sources**
- FCRA, 15 U.S.C. §1681i (30-day reinvestigation; 5-day notice; delete/correct) ✅
- 15 U.S.C. §1681p (limitations), §1681n (damages) ✅
- FTC consumer guidance: dispute with bureau and furnisher; identity theft via IdentityTheft.gov ✅

---

## US-06 · Debt collector: a written dispute within 30 days stops collection (FDCPA)

> **Topic tag** · `consumer`
> **Federal anchor** · FDCPA, 15 U.S.C. §1692g (30-day written dispute) ✅
> **Pull** · consumer × debt collector — calls, verification, harassment

**Rule**
- Within **5 days** of first contact, a debt collector must send a written **validation notice** stating the amount, the creditor, and your right to dispute — 15 U.S.C. §1692g(a).
- Send a **written dispute within 30 days** → the collector must **cease collection** until it sends verification (§1692g(b)).
- Harassment limits: no calls before 8 a.m. or after 9 p.m.; no calls to your employer if they know your employer prohibits it; no third-party disclosure (§1692c).
- Statute of limitations: **1 year** (§1692k(d)). Damages: actual + up to **$1,000 statutory** + attorney's fees (§1692k(a)).

**Why**
The 30-day window is the one lever that is completely in your hands. A written dispute freezes collection at almost no cost.

**Five slots shell**
- `coverage` — consumer debt; debt collector (not the original creditor); business debts generally excluded
- `clock` — validation notice within 5 days of first contact; written dispute within 30 days; suit within 1 year
- `amount` — actual damages + up to $1,000 statutory + attorney's fees
- `procedure` — written dispute → verification → collection must stop → complaint to CFPB / state AG → suit
- `exception` — original creditor (state law may cover); no dispute filed; collector may still report to credit bureaus during the 30 days

**Three actions, in order**
1. Save the validation notice and note the first-contact date; send a written dispute within 30 days (certified mail) demanding verification.
2. Tell the collector in writing to stop phone calls; log any calls before 8 a.m./after 9 p.m. or to your employer.
3. If collection continues without verification, complain to the CFPB and state AG; sue within 1 year for actual and statutory damages.

**When it fails**
- The FDCPA covers **debt collectors**, not the original creditor — but many state laws cover original creditors too.
- If you do not dispute, the debt is not "admitted" (§1692g(c)) — but the practical leverage is gone.
- A debt collector can still report to credit bureaus during the 30 days.

**Sources**
- FDCPA, 15 U.S.C. §1692g (validation), §1692c (communication), §1692k (damages) ✅
- Note: FDCPA applies to consumer debts; business debts generally not covered ⚪

---

## US-07 · Surprise medical bill: No Surprises Act

> **Topic tag** · `consumer`
> **Federal anchor** · No Surprises Act, 42 U.S.C. §300gg-131 et seq. ⚪
> **Pull** · consumer × hospital / provider / insurer — surprise balance bill

**Rule**
- **Emergency care** and **out-of-network doctors at an in-network hospital** — no balance billing (No Surprises Act, effective Jan 1, 2022). The patient pays in-network cost-sharing; insurer and provider settle the rest.
- Ask for an **itemized bill** (not a total) — check the CPT codes and compare with the insurer's explanation of benefits.
- **Nonprofit hospitals** must have financial-assistance policies (IRS §501(r)) — ask (see US-36).
- Billing error → written dispute → state attorney general / CMS complaint.

**Why**
The balance bill usually comes from an out-of-network clinician you never chose. The statute moves that fight off your bill and onto the insurer and the provider. Ask for the itemized bill before paying anything.

**Five slots shell**
- `coverage` — emergency care and out-of-network clinicians at an in-network facility; nonprofit-hospital financial assistance
- `clock` — when the bill arrives; the plan's or state's claim/appeal window
- `amount` — balance billed, in-network cost-sharing, financial-assistance eligibility
- `procedure` — itemized bill → compare CPT codes and EOB → written dispute with insurer/provider → state AG / CMS complaint
- `exception` — elective out-of-network care you chose; ground ambulance; self-pay patients not using insurance

**Three actions, in order**
1. Ask for an itemized bill and the explanation of benefits; do not pay the out-of-network balance yet.
2. Write to the insurer and the provider disputing the balance bill under the No Surprises Act; ask for financial assistance if the hospital is nonprofit.
3. If unresolved, complain to the state AG / insurance department and CMS; keep copies of everything.

**When it fails**
- Elective care from an out-of-network provider you chose.
- Ground ambulance — not covered by the NSA (a known gap).
- Self-pay patients who are not using insurance — the NSA's protections differ.

**Sources**
- No Surprises Act, 42 U.S.C. §300gg-131 et seq. (effective 2022-01-01) ⚪ (well-known; text not read line-by-line for this sample)
- IRS §501(r) financial assistance requirements for nonprofit hospitals ⚪

---

## US-08 · Platform account ban: a private company can ban you — the fight is about procedure and money

> **Topic tag** · `platform`
> **Federal anchor** · no U.S. federal platform-account statute ⚪; contract (ToS); EU DSA for EU users ✅
> **Pull** · platform × platform — account banned or suspended

**Rule**
A platform is a private company; the First Amendment does not bind it. It can suspend or terminate an account under its Terms of Service. What you can do:
- **Read the ToS clause** cited (or the absence of one) and demand the stated reason in writing.
- Use the platform's **appeal** process; keep timestamps, screenshots, and the exact wording.
- **Money is the hook**: held funds, payouts, or purchases → a contract/consumer claim (small claims, state AG, CFPB for payments).
- **EU/UK users** have extra rights (DSA notice-and-appeal for large platforms); **U.S. users have no federal statute** requiring a platform to explain or provide an appeal.

**Why**
There is no U.S. equivalent of "file a complaint with the platform regulator." The realistic levers are (a) the ToS process, (b) the money, (c) state consumer law. Do not spend energy on "free speech" arguments — they do not work against a private platform.

**Five slots shell**
- `coverage` — account holder (U.S. user; EU/UK extra rights under DSA/Online Safety Act); business seller (US-51) or gig worker (US-48)
- `clock` — appeal window in the ToS; payout or held-fund deadlines
- `amount` — held funds, payouts, purchases, ad spend
- `procedure` — read the ToS → appeal → written demand for the reason → contract claim / small claims; state AG (consumer) or CFPB (payments)
- `exception` — no money involved; ToS violation (spam, fraud, harassment); no U.S. federal statute requiring an appeal

**Three actions, in order**
1. Screenshot the ban notice, the cited ToS clause, and your account balance/payout page.
2. Send a written request for the specific reason and use the platform appeal; keep timestamps and the exact wording.
3. If money is held, send a written demand and file a small-claims/contract claim (or state AG / CFPB for payments).

**When it fails**
- No money involved and the ToS gives the platform discretion → very limited remedies.
- You violated the ToS (spam, fraud, harassment) → appeals rarely succeed.
- If you are in the EU/UK, the DSA/Online Safety Act may add notice-and-appeal rights.

**Sources**
- Terms of Service (contract) ⚪
- EU Digital Services Act (Regulation (EU) 2022/2065) — for EU users ✅
- No U.S. federal platform-account statute ⚪

---

## US-09 · Discrimination at work: EEOC charge first — 180 or 300 days

> **Topic tag** · `employment`
> **Federal anchor** · Title VII, 42 U.S.C. §2000e-5; ADA, 42 U.S.C. §12117; ADEA, 29 U.S.C. §626 ✅
> **Pull** · employment × employer / agency — discrimination or retaliation

**Rule**
- File a charge with the **EEOC within 180 days** of the discriminatory act — **300 days** if a state/local law covers the same basis and a state/local agency exists.
- **ADEA (age, 40+)**: the 300-day extension applies only if a **state** law (not just a local ordinance) covers age.
- **Equal Pay Act**: no EEOC charge required — go directly to court; **2 years**, or **3 if willful**.
- Employer size: Title VII / ADA **15+** employees; ADEA **20+**.
- After the EEOC closes: **right-to-sue letter**, then **90 days** to file suit.
- **Retaliation** is a separate claim and often the strongest one.

**Why**
The 180/300-day clock is the single most common way a good case dies. File the charge early — you can amend it later, but you cannot revive an expired one.

**Five slots shell**
- `coverage` — employers of 15+ (Title VII/ADA) or 20+ (ADEA); employees and applicants; federal employees follow a separate EEO process
- `clock` — 180 days, or 300 with a state/local FEPA; 90 days from right-to-sue; EPA 2 or 3 years; federal EEO counselor 45 days
- `amount` — back pay, reinstatement, compensatory and punitive damages (statutory caps), attorney's fees
- `procedure` — EEOC charge (and/or state FEPA) → mediation/investigation → right-to-sue → court
- `exception` — deadline missed; federal-employee process; continuing violation; small employer below the threshold

**Three actions, in order**
1. Put the date of the discriminatory act on the calendar and calculate the 180/300-day deadline; check whether your state has a FEPA.
2. File an EEOC charge (online, by mail, or in person) and/or a state FEPA charge; keep the charge number and a copy.
3. Preserve evidence (emails, texts, witness names, performance reviews); after the right-to-sue letter, file suit within 90 days or pursue state remedies.

**When it fails**
- The deadline has passed (unless equitable tolling applies — ask a lawyer).
- Federal employees: different process — contact an EEO counselor within **45 days**.
- A single incident vs a pattern: each act runs its own clock (continuing-violation doctrine applies in some circuits).

**Sources**
- EEOC charge filing deadlines: 180 days / 300 days; EPA 2/3 years; 90 days to sue after right-to-sue ✅ (EEOC.gov)
- Title VII, 42 U.S.C. §2000e-5; ADA, 42 U.S.C. §12117; ADEA, 29 U.S.C. §626 ✅

---

## US-10 · Unpaid overtime: 1.5× over 40 hours, and the clock is 2 or 3 years (FLSA)

> **Topic tag** · `employment`
> **Federal anchor** · FLSA, 29 U.S.C. §§207, 216(b), 255(a) ✅
> **Pull** · employment × employer — hours over 40 in a workweek unpaid

**Rule**
- **Non-exempt employees**: 1.5 × regular rate for every hour over **40 in a workweek** (29 U.S.C. §207). Each workweek stands alone.
- **Exempt** requires **both** a salary basis (≥$684/week, $35,568/year federal) **and** a duties test. Job title does not decide; a 1099 does not decide.
- **Regular rate** includes nondiscretionary bonuses and commissions.
- **Statute of limitations: 2 years; 3 years if willful** (§255(a)).
- **Remedies**: back wages + **an equal amount in liquidated damages** + attorney's fees (§216(b)); **collective actions** (§216(b)).
- **Free complaint** with the DOL Wage & Hour Division (1-866-487-9243); retaliation is prohibited (§215(a)(3)).

**Why**
The FLSA makes it cheap to start (free DOL complaint) and expensive to ignore (double damages + fees). The exemptions are narrower than most employers assume: a salary alone does not make you exempt.

**Five slots shell**
- `coverage` — non-exempt employees; exempt requires salary basis + duties test; independent contractors under the economic-realities test
- `clock` — each workweek stands alone; 2 years to sue, 3 if willful
- `amount` — 1.5× over 40 hours; liquidated damages equal to back pay; attorney's fees
- `procedure` — DOL WHD complaint (free) → collective action; state wage claim if state law gives more
- `exception` — genuinely exempt (executive, administrative, professional, outside sales, certain computer employees); off-the-clock work needs your records

**Three actions, in order**
1. Keep your own time records (hours, dates, duties, pay stubs) going back 2–3 years; note any off-the-clock work.
2. Raise it in writing; file a free complaint with the DOL Wage & Hour Division (or your state labor agency) and keep the complaint number.
3. If needed, follow up with a collective action or state wage claim; do not sign a release without payment.

**When it fails**
- You are genuinely exempt (executive, administrative, professional, outside sales, certain computer employees).
- Independent contractor — but the label is not decisive; the economic-realities test decides.
- State law may give more: a higher exempt salary floor or daily overtime — check the state base card (⚪ if not verified).
- Off-the-clock work: your own records matter (§211(c)).

**Sources**
- FLSA, 29 U.S.C. §207 (overtime), §216(b) (damages, collective action), §255(a) (2/3 years), §215(a)(3) (retaliation) ✅
- DOL Fact Sheet 17A (salary threshold $684/week) ✅
- State salary floors and daily overtime: state law ⚪ — see `protocols/state-base-cards.md`

---

## US-11 · HOA fines and liens: procedure is the whole game

> **Topic tag** · `housing`
> **Federal anchor** · state HOA statutes (e.g. CA Davis-Stirling, Civ. Code §4000 et seq.) ✅
> **Pull** · housing × HOA — fine, assessment or lien

**Rule**
- An HOA can **fine** you only under its CC&Rs and state HOA statute, after **notice and an opportunity to be heard** (board hearing).
- Unpaid assessments can become a **lien** — and in many states foreclosure. Never simply ignore an HOA letter.
- Read three documents: the **CC&Rs**, the **annual budget/reserve study**, and the **state HOA statute** (e.g., California Davis-Stirling Act, Civ. Code §4000 et seq.).
- Remedies: appeal within the HOA process (often a short window), then court or state AG (where available).

**Why**
Unlike a Chinese owners' committee, a U.S. HOA has statutory teeth — fines, liens, foreclosure. The defense is usually procedural: was there notice, a hearing, a board vote, and a record?

**Five slots shell**
- `coverage` — HOA member/owner; board; CC&Rs plus the state HOA statute
- `clock` — notice and hearing deadline; internal appeal window; assessment due dates
- `amount` — fine cap, assessments, lien, foreclosure costs
- `procedure` — notice → board hearing → internal appeal → court or state AG
- `exception` — no notice or hearing; failure to exhaust; stopping assessments risks a lien

**Three actions, in order**
1. Write to the HOA for the CC&Rs, the fine notice, the board minutes, and the hearing procedure.
2. Demand a hearing and submit written objections; pay undisputed assessments under written protest if needed to avoid a lien.
3. Appeal within the HOA process; if denied, sue in court or contact the state AG (where available).

**When it fails**
- You did not exhaust the HOA's internal appeal process.
- You stopped paying assessments → foreclosure risk; pay under protest in writing.
- State law may cap fines (some states limit per-violation fines and require a hearing).

**Sources**
- State HOA statutes (CA: Davis-Stirling Act, Cal. Civ. Code §4000 et seq.) ✅
- CC&Rs (contract) ⚪

---

## US-12 · Gift cards and prepaid services

> **Topic tag** · `consumer`
> **Federal anchor** · CARD Act, 15 U.S.C. §1693l-1 ⚪; state unclaimed property ⚪
> **Pull** · consumer × issuer / merchant — gift card or prepaid balance

**Rule**
- **Federal (CARD Act 2009, 15 U.S.C. §1693l-1)**: gift cards cannot expire within **5 years** of issuance; **no dormancy or inactivity fees in the first 12 months**.
- **Business closed** → state **unclaimed property** law may apply after a period (state-by-state).
- **Prepaid services** (gym, classes, salons) are different: state prepaid-service laws vary; check the contract and the state AG.

**Why**
Gift cards are one of the few consumer items with a clear federal floor. Prepaid services are the opposite — almost entirely state law, so the state name is the first question.

**Five slots shell**
- `coverage` — gift certificates/cards from retailers; prepaid services (gym, classes, salons) are separate
- `clock` — federal 5-year expiry floor; 12 months with no fees; state unclaimed-property dormancy period
- `amount` — balance, fees, refund
- `procedure` — issuer → written demand → state AG or unclaimed-property claim site
- `exception` — promotional/reward cards; partly used services; bankruptcy

**Three actions, in order**
1. Check the card terms, receipt, and expiry/fee history; photograph the card and keep the purchase proof.
2. Write to the issuer demanding the balance or refund; cite the CARD Act (5-year expiry; 12-month fee ban).
3. If the business closed, check the state unclaimed-property site and file a claim; complain to the state AG.

**When it fails**
- Promotional or reward cards may have different rules.
- Services already partly used — the contract and state law decide the refund.
- Business bankrupt → unsecured creditor; the card is probably worthless.

**Sources**
- 15 U.S.C. §1693l-1 (gift card expiry and fees) ⚪ (well-known; text not read line-by-line for this sample)
- State unclaimed property statutes ⚪

---

## US-13 · Small claims: the cheapest courtroom

> **Topic tag** · `procedure`
> **Federal anchor** · state small-claims statutes ✅
> **Pull** · procedure × any civil party — money claim within the small-claims cap

**Rule**
- Dollar limits vary by state and by court level (and sometimes by whether the plaintiff is a person or a business): **check your state's base card / Code Map row** — never use another state's cap.
- Filing fees are low (often tens of dollars to ~$100); lawyers are usually not required.
- **Send a demand letter first** — it resolves many disputes in two weeks.
- Above the limit: file in limited civil court, or waive the excess.

**Why**
For claims under the limit, small claims is faster and cheaper than any other route. The main risk is **collection** — winning is not the same as getting paid (see the collection tools in US-48 and US-27).

**Five slots shell**
- `coverage` — civil money claims within the state's cap; excluded claims (eviction, family, certain torts)
- `clock` — statute of limitations for the underlying claim; filing deadline
- `amount` — cap; filing fee; costs; interest
- `procedure` — demand letter → file in small claims → hearing → judgment → collection
- `exception` — claim above the cap; defendant has no assets; excluded subject matter

**Three actions, in order**
1. Send a demand letter with a deadline (e.g., 14 days) and keep proof of delivery.
2. Look up the local small-claims cap and filing fee; prepare a one-page timeline, receipts, photos, and messages; file.
3. Serve the defendant and appear; if the claim exceeds the cap, either waive the excess or file in limited civil court.

**When it fails**
- Claim above the limit.
- The counterparty has no assets (judgment-proof).
- Some claims (eviction, certain family matters) are not small-claims.

**Sources**
- State small-claims statutes and court self-help pages — check `protocols/state-base-cards.md` and `code-maps/code-map-51.md` ⚪
- No federal small-claims statute ⚪

---

## US-14 · Non-compete: there is no federal ban — state law decides

> **Topic tag** · `employment`
> **Federal anchor** · no federal ban (FTC rule vacated/removed — see Rule Status Register); state law governs ✅
> **Pull** · employment × employer — non-compete clause

**Rule**
**The FTC's 2024 non-compete rule is dead.** A federal court set it aside in August 2024, and the FTC formally removed it from the Code of Federal Regulations on **Feb 12, 2026**. So there is **no federal ban**.

State law governs:
- **California**: void, with narrow exceptions (sale of a business, partnership dissolution) — Bus. & Prof. Code §16600 et seq.
- **Minnesota**: banned (effective July 1, 2023).
- **Colorado, Washington, Illinois**: enforceability limited by income thresholds and notice requirements.
- Many other states enforce if reasonable in time and geography.
- **Florida**: Fla. Stat. §542.335 (reasonableness; court must modify an overbroad restraint) + the 2025 **CHOICE Act** (ss. 542.41–.45) — a separate covered-noncompete regime for high earners with notice and counsel conditions (worked details in the FL base card).

**Why**
The old headline ("FTC banned non-competes") is wrong. The answer depends on the state — and for a California employee, the clause is very likely void.

**Five slots shell**
- `coverage` — employee vs. employer; sale-of-business exceptions; high earners under a state threshold
- `clock` — duration, notice, consideration; state-specific limits
- `amount` — damages or injunction exposure; any statutory limits
- `procedure` — review the clause → negotiate a carve-out → court challenge or defense; check the choice-of-law clause
- `exception` — void states; sale of a business; a separate non-solicit or confidentiality clause may still be enforceable

**Three actions, in order**
1. Check the law of the state where you work (and any choice-of-law clause) before signing, resigning, or accepting a competitor's offer.
2. Ask for the clause to be narrowed in writing (scope, geography, duration, customers) or for consideration; keep the offer and the signed version.
3. If the former employer threatens enforcement, get a lawyer and consider a declaratory-judgment action; check the non-solicit and confidentiality clauses too.

**When it fails**
- You are in a state that still enforces reasonable non-competes.
- Sale-of-business or partnership exceptions.
- The clause may be paired with a **non-solicit** or **confidentiality** clause that is separately enforceable.

**Sources**
- FTC final rule (Feb 12, 2026): Non-Compete Rule removed from CFR ✅ (Federal Register)
- Cal. Bus. & Prof. Code §16600 et seq. ✅
- Minnesota: ban effective 2023-07-01 ✅

---

## US-15 · Data privacy: CCPA/CPRA for California residents

> **Topic tag** · `privacy`
> **Federal anchor** · state comprehensive privacy law (e.g. Cal. Civ. Code §1798.100 et seq.) ✅
> **Pull** · privacy × business — consumer-privacy rights (access / delete / opt-out)

**Rule**
California residents (CCPA/CPRA, Cal. Civ. Code §1798.100 et seq.):
- Right to **know**, **delete**, **correct**, and **opt out** of sale/sharing; limit use of sensitive personal information.
- A business must respond within **45 days** (extendable by 45).
- **Right to non-discrimination** for exercising these rights.
- **B2B and employee data** are covered (since Jan 1, 2023).
- Enforcement: **California Privacy Protection Agency** and the state AG; **no private right of action** except data breach.

Other states (Virginia, Colorado, Connecticut, Utah, Texas, Oregon, Montana, and others — see the Code Map privacy column) have similar laws with different thresholds and effective dates.

**Why**
The state you live in decides everything. California is the broadest; the "right to opt out" is the most practical lever for ordinary people.

**Five slots shell**
- `coverage` — state residents; businesses over statutory thresholds; employee/B2B data; sensitive data
- `clock` — 45 days to respond (extendable by 45); request and appeal windows
- `amount` — statutory damages only where the law provides them; no private right of action except data breach
- `procedure` — verified request to know/delete/correct/opt out → response → complaint to the privacy agency or state AG
- `exception` — not a resident; business below thresholds; exemptions; no private right of action

**Three actions, in order**
1. Identify your state's privacy law (Code Map privacy column) and the business's request channel; send a verified request to know, delete, correct, or opt out.
2. Keep proof of the request date and diarize the response deadline (45 days, extendable).
3. If ignored, complain to the state privacy agency or attorney general; a private suit is available only for a data breach.

**When it fails**
- You are not a state resident (GDPR applies only if you are in the EU or the company targets EU residents).
- The business is below the state-law thresholds (revenue / data volume).
- "No private right of action" — you must go through the CPPA or AG.

**Sources**
- CCPA/CPRA, Cal. Civ. Code §1798.100 et seq. ✅
- State privacy laws (VA/CO/CT/UT/TX/OR/MT and others) ⚪ — check your state

---

## US-16 · Final paycheck and vacation pay unpaid

> **Topic tag** · `employment`
> **Federal anchor** · FLSA, 29 U.S.C. §206 et seq. — no final-pay deadline; state law supplies it ✅
> **Pull** · Former employee × employer — final wages or promised vacation unpaid.

**Rule**
FLSA sets wage/overtime floors, not a final-pay deadline. State wage law (or valid policy) supplies the clock and vacation-payout rule. State wage claims and DOL complaints are separate routes.

**Why**
State wage law supplies the leverage; vacation is owed only if law or policy says so.

**Five slots shell**
- `coverage` — employee, employer, separation; vacation earned?
- `clock` — state deadline; trigger (discharge, resignation, notice)
- `amount` — unpaid wages, vacation, penalties, fees
- `procedure` — demand, state agency, DOL WHD, small claims
- `exception` — exemption, forfeiture, lawful deductions, missing records

**Three actions, in order**
1. Preserve pay stubs, handbook, vacation policy, time records; compute shortfall.
2. Send written demand citing state wage law and FLSA overtime.
3. File state wage claim or DOL complaint; small claims for small sums.

**When it fails**
- Policy forfeits vacation, or none accrued.
- Exempt worker claiming only overtime; deadline passed or arbitration applies (US-02).

**Sources**
- FLSA, 29 U.S.C. §§206, 207, 216(b) ✅
- DOL WHD guidance; state wage statutes ⚪

---

## US-17 · Unemployment benefits denied or too low

> **Topic tag** · `employment`
> **Federal anchor** · FUTA, 26 U.S.C. §3301 et seq. — federal framework only; state UI law controls ✅
> **Pull** · Claimant × state UI agency — benefits denied or too low.

**Rule**
Unemployment insurance is state-administered. The determination gives the reason, wage record, benefit amount, and appeal deadline. "Misconduct" is a legal test, not any policy breach; keep certifying weekly while appealing.

**Why**
Appeal is the only path; the employer often bears the burden on misconduct.

**Five slots shell**
- `coverage` — covered employment, wage credits, separation
- `clock` — appeal deadline and trigger; further review
- `amount` — weekly formula, duration, dependents, offsets
- `procedure` — claim, written appeal, hearing, evidence, review
- `exception` — misconduct, voluntary quit, refused work, fraud, late appeal

**Three actions, in order**
1. Keep determination, envelope, wage records; note deadline; keep certifying weekly.
2. File written appeal before deadline; request hearing file and employer evidence.
3. At hearing, contest "misconduct" with witnesses, documents; check further review.

**When it fails**
- Employer proves misconduct, or you quit without good cause.
- Deadline passes (good-cause exception narrow), or the formula sets the rate.

**Sources**
- FUTA, 26 U.S.C. §3301 et seq. ✅
- State UI statute; determination notice ⚪

---

## US-18 · FMLA leave denied or punished for taking it

> **Topic tag** · `employment`
> **Federal anchor** · FMLA, 29 U.S.C. §2601 et seq. — 12 weeks unpaid; 50+ employees within 75 miles; 12 months/1,250 hours ✅
> **Pull** · Employee needing leave × covered employer — qualifying reason, eligible.

**Rule**
Eligible employees get 12 weeks unpaid, job-protected leave for a serious health condition, birth/adoption, or covered family reason. Employers need 50+ employees within 75 miles. Give notice and certification; interference/retaliation violates §2615.

**Why**
Denials ignore eligibility or treat leave as ordinary absence. Fix notice and certification early.

**Five slots shell**
- `coverage` — months/hours; employer size/radius; qualifying reason
- `clock` — leave entitlement; notice/certification timing; deadline
- `amount` — reinstatement, back pay, lost benefits, damages, fees
- `procedure` — written request, certification, HR notice, DOL WHD, suit
- `exception` — key employee, no serious condition, late notice, small employer

**Three actions, in order**
1. Request leave in writing, citing FMLA; supply dates, certification.
2. If denied, demand written reasons; cure certification defects.
3. File DOL WHD complaint/suit; plead retaliation separately.

**When it fails**
- Employer fails 50/75-mile test; you lack 12 months/1,250 hours.
- No qualifying reason; prejudicial late notice; key-employee defense.

**Sources**
- FMLA, 29 U.S.C. §§2612, 2615, 2617 ✅
- DOL FMLA guidance ⚪

---

## US-19 · Employer won’t accommodate my disability

> **Topic tag** · `employment`
> **Federal anchor** · ADA Title I, 42 U.S.C. §12101 et seq. — 15+ employees; reasonable accommodation; undue hardship ✅
> **Pull** · Worker/applicant with disability × employer (15+) — accommodation refused.

**Rule**
Covered employers (15+ employees) must reasonably accommodate a qualified individual with a disability unless undue hardship. Use the interactive process; employers may request reasonable medical documentation, not full history.

**Why**
The test is reasonableness, not a medical excuse; a written request builds the record.

**Five slots shell**
- `coverage` — employer size, disability, qualified status, essential functions
- `clock` — request date; EEOC charge deadline (US-09)
- `amount` — reinstatement, back pay, compensatory/punitive caps, fees
- `procedure` — written request, meeting, EEOC charge, court
- `exception` — undue hardship, direct threat, not qualified, unreasonable request

**Three actions, in order**
1. Request accommodation in writing; tie it to an essential function; propose alternatives.
2. Document the interactive meeting and denials; share necessary medical information only.
3. File EEOC (US-09) or state charge; preserve retaliation.

**When it fails**
- Under 15 employees, or accommodation removes an essential function.
- Undue hardship proven, no disclosure of need, or EEOC deadline missed (US-09).

**Sources**
- ADA, 42 U.S.C. §§12111(5), 12111(8), 12112, 12117 ✅
- EEOC accommodation guidance ⚪

---

## US-20 · Harassment at work — when is it illegal?

> **Topic tag** · `employment`
> **Federal anchor** · Title VII, 42 U.S.C. §2000e-2(a) — 15+ employees; severe/pervasive; EFAA court route ✅
> **Pull** · Employee × employer (15+ employees) — protected-trait harassment, severe/pervasive.

**Rule**
Title VII bars severe/pervasive harassment based on race, color, religion, sex, national origin—not isolated rudeness. Liability depends on actor and complaint. EFAA allows a sexual-harassment court claim despite arbitration (US-02).

**Why**
Bullying is not Title VII; protected-trait harassment must be severe/pervasive—complain early.

**Five slots shell**
- `coverage` — employer size, protected basis, actor, severity
- `clock` — EEOC charge deadline (US-09); continuing acts
- `amount` — back pay, compensatory/punitive caps, fees
- `procedure` — written report, evidence, EEOC charge, arbitration/court
- `exception` — no protected basis, isolated conduct, prompt correction, Faragher/Ellerth

**Three actions, in order**
1. Log incidents, witnesses, messages; report in writing to HR.
2. Check arbitration clause for EFAA court election (US-02).
3. File EEOC/state charge within US-09 deadline; preserve retaliation.

**When it fails**
- No protected trait; not severe/pervasive.
- Employer proves reasonable care/prompt correction and your unreasonable failure to complain; or under 15 employees.

**Sources**
- Title VII, 42 U.S.C. §§2000e-2(a), 2000e-5, 1981a; EFAA, Pub. L. 117-90 ✅
- *Meritor*/*Harris*/*Faragher*/*Ellerth* (U.S. 1986–1998) 🟢

---

## US-21 · Hurt on the job — workers' comp comes first

> **Topic tag** · `employment`
> **Federal anchor** · No general federal private-sector statute; state acts govern. Federal employees: FECA, 5 U.S.C. §8101 et seq. ⚪
> **Pull** · Injured worker × employer/insurer — work-related injury.

**Rule**
Workers' comp trades medical/wage benefits for an exclusive-remedy bar on most employer tort suits. Report to the employer and file with the state board on time; anti-retaliation rules protect claimants.

**Why**
A missed deadline is fatal; a quiet cash offer favors the employer. A board claim documents retaliation.

**Five slots shell**
- `coverage` — employee/employer, work-related injury, exemptions
- `clock` — report deadline; board claim deadline; trigger
- `amount` — medical, disability, rehabilitation, death benefits
- `procedure` — written report, claim form, denial, board appeal
- `exception` — exclusive-remedy bar, missed deadline, intoxication/misconduct

**Three actions, in order**
1. Report injury in writing; keep copy; tell doctors it is work-related.
2. File board claim; keep incident, witness, medical, wage records.
3. If denied or retaliated against, request hearing and file retaliation claim.

**When it fails**
- Work-related injury fails, or reporting/filing deadline expires.
- Federal employee (FECA route), or employer tort suit barred by exclusive remedy.

**Sources**
- State workers' comp/anti-retaliation acts ⚪
- FECA, 5 U.S.C. §8101 et seq. ✅

---

## US-22 · Punished for complaining — retaliation and whistleblowing

> **Topic tag** · `employment`
> **Federal anchor** · Title VII §2000e-3(a); FLSA §215(a)(3); OSH Act §11(c) (30 days); NLRA §158 ✅
> **Pull** · Employee × employer — adverse action after protected complaint, safety report, organizing.

**Rule**
Retaliation needs protected activity, adverse action, causation. Title VII (15+; EEOC via US-09) covers equal-rights complaints; FLSA covers wage complaints; OSHA §11(c) covers safety complaints (30-day clock); NLRA covers union/concerted activity. State whistleblower laws add remedies.

**Why**
Retaliation can win though the underlying complaint fails; each forum has its clock.

**Five slots shell**
- `coverage` — protected activity, adverse action, causation, scope
- `clock` — EEOC (US-09), OSHA, NLRB/state deadlines
- `amount` — reinstatement, back pay, damages, fees
- `procedure` — written complaint, HR record, agency charge, court
- `exception` — no protected activity/adverse action, legitimate reason, late filing

**Three actions, in order**
1. Preserve dates, complaints, messages, reviews; identify protected activity.
2. Send written HR complaint; file promptly—OSHA's 30-day safety-retaliation clock.
3. Parallel-track wage/discrimination claims; check state whistleblower law, US-02.

**When it fails**
- Complaint was personal, not a legal violation.
- Employer proves same action would have happened anyway; coverage or deadline fails.

**Sources**
- Title VII §2000e-3(a); FLSA §215(a)(3); OSH Act §660(c); NLRA §§158(a)(1), (4), 160(b) ✅

---

## US-23 · My tips or wages withheld

> **Topic tag** · `employment`
> **Federal anchor** · FLSA, 29 U.S.C. §§203(m), 206, 207 — tip credit/minimum wage/overtime ✅
> **Pull** · Tipped/hourly worker × employer — tips unpaid, pool raided, pay unlawfully docked.

**Rule**
FLSA §203(m) allows a tip credit only with required notice and if you keep all tips or share a valid pool of customarily tipped workers. Improper deductions can cut pay below minimum wage/overtime; FLSA adds liquidated damages, fees.

**Why**
Compare tips, hours, deductions weekly; the employer bears the tip-credit burden.

**Five slots shell**
- `coverage` — tipped employee, enterprise coverage, manager tips?
- `clock` — FLSA limitations period; state deadline
- `amount` — shortfall, withheld tips, liquidated damages
- `procedure` — demand, DOL WHD, state claim, suit
- `exception` — valid tip credit/pool, lawful deductions, service charges

**Three actions, in order**
1. Gather pay stubs, time records, tip reports, pool policy; compute shortfall.
2. Demand payment in writing, citing §203(m), state wage law.
3. File DOL WHD or state claim; use §216(b) collective suit if larger.

**When it fails**
- Tip-credit notice given, tips reach minimum wage.
- Pool covers only tipped staff; managers excluded; deductions lawful.

**Sources**
- FLSA, 29 U.S.C. §§203(m), 206, 207, 216(b) ✅
- 29 C.F.R. Part 531; state wage laws ⚪

---

## US-24 · Paid as a 1099 contractor — am I really an employee?

> **Topic tag** · `employment`
> **Federal anchor** · FLSA (economic realities); IRS common-law test; state ABC test ⚪
> **Pull** · Worker labeled 1099 × company — facts show control, integration, dependence.

**Rule**
The label does not decide. FLSA applies the economic-realities test (control, profit/loss, integration; circuit variations). IRS uses common-law control facts; some states use the ABC test. Consequences differ: FLSA wages, state wage/UI/workers' comp, taxes.

**Why**
One test says employee, another contractor; build facts, choose forum.

**Five slots shell**
- `coverage` — law/test, worker, company, exclusions
- `clock` — FLSA limitations period; state wage/UI deadlines; tax
- `amount` — back wages, damages, fees; taxes; UI/WC premiums
- `procedure` — demand, DOL WHD, IRS SS-8, state agency, court
- `exception` — independent business, multiple clients, ABC exemptions

**Three actions, in order**
1. Preserve contract, invoices, pay records, schedule, equipment, supervision, exclusivity.
2. Demand reclassification in writing; file DOL WHD, IRS SS-8, state claims.
3. Use strongest state ABC claim; pursue wage, UI/WC, tax separately.

**When it fails**
- Genuine independent business: profit/loss, multiple clients.
- Tests differ; agency findings do not bind; deadline/exemption bars claim.

**Sources**
- FLSA, 29 U.S.C. §201 et seq.; economic-realities test ✅
- IRS Pub. 15-A; state ABC statutes ⚪

---

## US-25 · A background check was used against me

> **Topic tag** · `employment`
> **Federal anchor** · FCRA, 15 U.S.C. §1681b(b); §1681m(a) — disclosure, authorization, pre-adverse/adverse notices ✅
> **Pull** · Applicant/employee × employer/CRA — background/credit report used; adverse action taken.

**Rule**
Obtaining an employment-purpose report requires standalone written disclosure and authorization. Before adverse action, give the report and FCRA rights summary; afterward, give an adverse-action notice. Answer the pre-adverse notice and dispute CRA errors; willful violations bring statutory damages and fees.

**Why**
The notice lets you fix a false record early; standalone-disclosure defects are often strongest.

**Five slots shell**
- `coverage` — employment-purpose report, applicant/employee, employer/CRA, exclusions
- `clock` — pre-adverse response; FCRA limitations period; state deadlines
- `amount` — actual, statutory, punitive damages, fees
- `procedure` — report request, CRA dispute, agency complaint
- `exception` — accurate report, proper process, misconduct investigation

**Three actions, in order**
1. Demand report, rights summary, notices; keep timeline.
2. Dispute errors in writing with CRA; tell employer why.
3. File CFPB/FTC/state complaint or FCRA suit; check fair-chance laws, US-02.

**When it fails**
- Report accurate, process followed, or no adverse decision.
- Suit deadline expired, or disclosure/investigation exception applies.

**Sources**
- FCRA, 15 U.S.C. §1681b(b); §1681m(a) ✅
- FCRA, 15 U.S.C. §§1681n, 1681o, 1681p ✅
- FTC/CFPB guidance ⚪

---

## US-26 · Robocalls and texts won't stop — TCPA consent, do-not-call, damages

> **Topic tag** · `consumer`
> **Federal anchor** · TCPA: 47 U.S.C. §227; 47 C.F.R. §64.1200 ✅
> **Pull** · marketing calls or texts × telemarketer or lead seller

**Rule**
Autodialed or prerecorded telemarketing calls and texts to a cell phone need your **prior express written consent**. Registered numbers also block sales calls — the Do Not Call Registry. Each call or text is a separate violation: **$500, or $1,500 if willful or knowing** (§227(b)(3), (c)(5)).

**Why**
The call log is the evidence; agency complaints pay nothing — the money is a private suit.

**Five slots shell**
- `coverage` — robocalls, texts, live telemarketing
- `clock` — limitations period; consent duration
- `amount` — $500 per call; $1,500 willful
- `procedure` — revoke; registry; FTC/FCC complaint
- `exception` — existing relationship; consent; informational calls

**Three actions, in order**
1. Stop answering; screenshot texts; log every call.
2. Revoke in writing; register; keep proof.
3. FTC/FCC complaint; TCPA lawyer takes per-call cases.

**When it fails**
- Informational calls or calls you initiated.
- Consent never revoked.
- No autodialer — after *Duguid*, a manual list isn't an ATDS.
- One-to-one consent rule vacated (2025).

**Sources**
- 47 U.S.C. §227(b)(3), (c)(5); 47 C.F.R. §64.1200 ✅
- *Facebook v. Duguid*, 592 U.S. 395 (2021) 🟢
- *Insurance Marketing Coalition v. FCC*, 127 F.4th 303 (2025) 🟢

---

## US-27 · Sued by a collector — answer first, make them prove the debt

> **Topic tag** · `consumer`
> **Federal anchor** · FDCPA, 15 U.S.C. §1692g, §1692i ✅
> **Pull** · collection lawsuit or default judgment × third-party collector or debt buyer

**Rule**
A lawsuit is not a call: you must answer by the summons deadline — or a **default judgment** follows. Deadlines are state rules ⚪. Federally, a written dispute within 30 days of the validation notice forces verification (§1692g); the collector must sue where you signed or live (§1692i).

**Why**
Default hands the collector garnishment untested; an answer makes it prove ownership and amount.

**Five slots shell**
- `coverage` — collectors, debt buyers; not original creditors
- `clock` — answer deadline; set-aside deadline; limitations
- `amount` — judgment, interest, fees; garnishment exemptions
- `procedure` — answer; motion to set aside; §1692g dispute
- `exception` — final default; verified debt with valid assignment

**Three actions, in order**
1. Read the summons; calendar the answer deadline.
2. Send a written §1692g dispute; demand proof of ownership.
3. Default entered: move to set aside; check exemptions; AG complaint.

**When it fails**
- Default final; set-aside window closed.
- Original creditor plaintiff — no FDCPA.
- Debt is yours, in time, documented.

**Sources**
- FDCPA, 15 U.S.C. §1692g, §1692i, §1692k ✅
- State rules of civil procedure (answer, default, vacatur) ⚪
- FDCPA covers collectors, not original creditors ⚪

---

## US-28 · Accounts opened in my name — report, alert, block, dispute

> **Topic tag** · `consumer`
> **Federal anchor** · FCRA, 15 U.S.C. §1681c-1, §1681c-2 ✅
> **Pull** · unfamiliar accounts or inquiries × bureaus, creditors, collectors

**Rule**
1. Report at **IdentityTheft.gov** — an Identity Theft Report; a police report helps.
2. **Fraud alert**: any bureau, 1 year (§1681c-1(a)); with the Report, extended alert 7 years (§1681c-1(b)).
3. **Block**: proof of identity + the Report + a statement → block within 4 business days (§1681c-2).
4. Dispute bureaus and furnishers in writing (US-05).

**Why**
The Identity Theft Report unlocks the extended alert and the block.

**Five slots shell**
- `coverage` — the Report; bureaus, resellers, furnishers
- `clock` — 4 business days; alerts 1/7 years; suit 2/5 years
- `amount` — actual damages; $100–$1,000 willful; fees
- `procedure` — IdentityTheft.gov; freeze/alert/block; written disputes
- `exception` — furnisher verifies; misrepresentation; goods received

**Three actions, in order**
1. Report at IdentityTheft.gov; file a police report.
2. Bureaus: freeze or alert; request the block; dispute.
3. Dispute furnishers (US-05, US-06); CFPB complaint; lawyer.

**When it fails**
- Account is yours or creditor verifies it.
- You authorized the charge — a dispute (US-29).
- Late: 2 years from discovery, 5 from violation (§1681p).

**Sources**
- 15 U.S.C. §1681c-1, §1681c-2(a) (alerts; 4-day block) ✅
- FCRA §1681i, §1681n, §1681p; IdentityTheft.gov 🟡

---

## US-29 · Unauthorized charge on my card — the 60-day clock

> **Topic tag** · `consumer`
> **Federal anchor** · Reg E, 12 C.F.R. §1005.6; FCBA, 15 U.S.C. §1666 ✅
> **Pull** · a transfer you didn't authorize × bank or card issuer

**Rule**
- **Debit, ACH, bank → Regulation E.** Lost card: report within 2 business days — liability ≤ $50, late ≤ $500. Unauthorized transfer: report on a statement within 60 days. Provisional credit within 10 business days. **Miss the 60-day statement deadline**: liability only for unauthorized transfers that occur after the close of the 60 days and before notice (and only if the bank shows timely notice would have prevented them) — §1005.6(b)(3); the $50/$500 tiers key on loss/theft of the access device.
- **Credit card → FCBA**: written notice within 60 days; withhold the disputed amount (US-34).
- **Chargeback**: card-network rules, not statute.

**Why**
After a lost card, speed sets the $50/$500 cap; the 60-day statement clock is the whole card.

**Five slots shell**
- `coverage` — debit, ACH, credit; not business
- `clock` — 2 days after loss; 60 days from statement
- `amount` — $50/$500 tiers; refund
- `procedure` — report loss; written notice; CFPB
- `exception` — shared PIN; late notice; wire, crypto

**Three actions, in order**
1. Report the card lost; freeze the account.
2. Written error notice; withhold the disputed amount.
3. Denied: CFPB/state AG complaint; small claims.

**When it fails**
- You handed over the card or PIN.
- 60-day deadline missed — the charge already on the statement is not automatically yours (§1005.6(b)(3)); the bank's §1005.11 investigation duty ends, and later transfers may fall on you (extenuating circumstances → §1005.6(b)(4)).
- Wire, crypto, money order — not covered.

**Sources**
- 12 C.F.R. §1005.6(b) ($50/$500/60-day tiers) ✅
- 12 C.F.R. §1005.11 ✅
- 15 U.S.C. §1666(a); 12 C.F.R. §1026.13 ✅

---

## US-30 · Student loan payment impossible — free federal fixes

> **Topic tag** · `consumer`
> **Federal anchor** · 20 U.S.C. §1087e(d), (h), (m) ✅
> **Pull** · student debt you can't pay or a "relief" offer × servicer, Education Dept., relief firm

**Rule**
- **Federal loans: never pay a company.** Repayment plans, consolidation, PSLF, discharges are free.
- Routes: income-driven repayment; **PSLF** after 120 qualifying payments in government or nonprofit work; borrower defense if the school misled you.
- **Private loans**: no federal program. Upfront-fee "relief" offers are a red flag (16 C.F.R. §310.4(a)(5)) ⚪.

**Why**
The repayment menu changed in 2025–2026 (OBBBA; SAVE ended; RAP opened) — verify on StudentAid.gov.

**Five slots shell**
- `coverage` — Direct, FFEL, private; qualifying employer
- `clock` — recertification; 120 payments; plan status
- `amount` — income-based payment; tax on forgiveness
- `procedure` — StudentAid.gov application; PSLF certification
- `exception` — defaulted, Parent PLUS, private

**Three actions, in order**
1. List every loan on StudentAid.gov; stop paying third parties.
2. Apply for the plan or discharge; certify PSLF employment.
3. Denied: appeal; FSA ombudsman, CFPB; scam fee → chargeback.

**When it fails**
- Private loans, or federal loans in default.
- You paid a "relief" firm upfront.
- Plan rules in flux — check `protocols/rule-status-register.md`.

**Sources**
- 20 U.S.C. §1087e(d), (h), (m) ✅
- 34 C.F.R. §685.222 (borrower defense) ✅
- StudentAid.gov repayment pages 🟡; OBBBA, Pub. L. 119-21 ⚪

---

## US-31 · Timeshare pressure — the deadline is before you sign

> **Topic tag** · `consumer`
> **Federal anchor** · FTC Cooling-Off Rule, 16 C.F.R. §429 ✅; state timeshare acts ⚪
> **Pull** · timeshare or travel-club pitch × developer, resort, seller

**Rule**
- **Timeshare**: state timeshare acts give a rescission window from signing or receipt of the disclosure statement — written notice, sometimes notarized. Never borrow another state's number.
- **Hotel-seminar travel club**: the FTC Cooling-Off Rule gives 3 business days for a $130+ sale — but **excludes real estate**, so timeshares are outside.
- Resale/"exit" firms wanting upfront fees: red flag.

**Why**
The tour is engineered; after signing, your only leverage is the rescission clock.

**Five slots shell**
- `coverage` — new timeshare, resale, club
- `clock` — rescission days; from signing or disclosure
- `amount` — deposit refund; penalties
- `procedure` — written notice, certified mail; regulator
- `exception` — resale; waiver; real estate

**Three actions, in order**
1. Don't sign on site; take contract and disclosure home.
2. Cancel in writing inside the window, certified mail, as the contract says.
3. State regulator or AG; dispute the deposit with the card issuer.

**When it fails**
- Rescission window closed — contract stands.
- Resale or club membership, not a timeshare.
- Another state's law selected; seller offshore.

**Sources**
- 16 C.F.R. §429.0(a), §429.1 (real estate excluded) ✅
- State timeshare acts, UDAP statutes ⚪

---

## US-32 · Car keeps breaking — state lemon law; CARS Rule is dead

> **Topic tag** · `consumer`
> **Federal anchor** · Magnuson-Moss, 15 U.S.C. §§2301–2312 ✅; CARS Rule WITHDRAWN ✅; state lemon law ⚪
> **Pull** · car with repeated defects or a changed deal × manufacturer or dealer

**Rule**
- **New-car lemon**: state lemon law — usually several repair attempts or days out of service, plus written notice to the manufacturer; remedy: replacement or refund minus offset. Used cars usually excluded.
- **Magnuson-Moss**: warranties marked full or limited; attorney's fees to a prevailing consumer.
- **Dealer tricks** ("yo-yo" financing, add-ons, odometer) → state UDAP. FTC **CARS Rule: WITHDRAWN** — never cite.

**Why**
The lemon law is strong inside a narrow fence: warranty and repair records decide.

**Five slots shell**
- `coverage` — new vs used
- `clock` — lemon-law rights period; notice deadline
- `amount` — refund or replacement minus offset
- `procedure` — written notice; final repair; arbitration
- `exception` — used; misuse

**Three actions, in order**
1. Keep repair orders and buyer's order; count days out.
2. Written notice to the manufacturer's agent citing the lemon law.
3. State arbitration, then court or small claims.

**When it fails**
- Used car, no written warranty.
- Arbitration clause (US-02).
- CARS Rule cited? Withdrawn.

**Sources**
- Magnuson-Moss, 15 U.S.C. §§2302, 2304, 2310(d) ✅
- FTC CARS Rule — WITHDRAWN ✅ (rule-status register); state lemon law ⚪

---

## US-33 · Online order never arrived — 30-day rule, then chargeback

> **Topic tag** · `consumer`
> **Federal anchor** · 16 C.F.R. Part 435 (Mail/Internet/Telephone Order Rule) ✅
> **Pull** · order never shipped × seller or card issuer

**Rule**
- Ship by the advertised date; with none, **within 30 days** (16 C.F.R. §435.2).
- Can't ship on time? The seller must offer an accepted delay or a full refund — not store credit; refund within 7 working days.
- No refund → chargeback: credit card under FCBA (US-34); debit under Reg E (US-29).

**Why**
Waiting isn't a strategy: the Rule turns silence into a violation; the chargeback puts the issuer on it.

**Five slots shell**
- `coverage` — mail, phone, internet goods; not services
- `clock` — stated date or 30 days; refund 7 days
- `amount` — price plus shipping; no store credit
- `procedure` — written demand; chargeback; FTC/AG
- `exception` — accepted delay; non-goods purchase

**Three actions, in order**
1. Save the confirmation and ship date; email the seller.
2. Write to the card issuer: "goods never received."
3. FTC and state AG complaints; small claims.

**When it fails**
- Stated pre-order or made-to-order ship date.
- Past the billing-error/chargeback window.
- Zelle, wire, crypto — usually no chargeback.

**Sources**
- 16 C.F.R. §435.1(b), §435.2 (30 days; refunds) ✅
- FTC, "Billed for Things You Never Got" 🟡
- 15 U.S.C. §1666; 12 C.F.R. §1005.11 ✅

---

## US-34 · Credit-card bill error — write within 60 days, withhold

> **Topic tag** · `consumer`
> **Federal anchor** · FCBA, 15 U.S.C. §1666 ✅; Reg Z, 12 C.F.R. §1026.13 ✅
> **Pull** · wrong or undelivered credit-card charge × issuer

**Rule**
1. **Write** to the issuer's **billing-inquiries** address (not payments) within **60 days** of the statement (§1666(a)).
2. Billing errors: unauthorized charges, wrong amount, undelivered goods.
3. You may **withhold the disputed amount**; pay the rest.
4. Issuer: acknowledgment within **30 days**; resolution within two billing cycles, at most **90 days**.

**Why**
Writing creates a statutory dispute with a clock on the issuer; a phone call can forfeit it.

**Five slots shell**
- `coverage` — credit cards; not debit
- `clock` — 60 days from statement; 30-day acknowledgment; 90 days
- `amount` — disputed charge plus finance charges
- `procedure` — written notice; withhold
- `exception` — quality disputes; late notice

**Three actions, in order**
1. Note the statement date; gather order and delivery proof.
2. Send it to the billing-inquiries address; withhold the amount.
3. Denied: CFPB complaint; FCBA suit for damages and fees.

**When it fails**
- Quality dissatisfaction — not a "billing error."
- Sent to the payments address, or after 60 days.
- Paid by debit card; goods received and accepted.

**Sources**
- 15 U.S.C. §1666(a) (60 days; withholding) ✅
- 12 C.F.R. §1026.13(a)–(d) ✅
- FTC/CFPB dispute guidance 🟡

---

## US-35 · "We'll erase your bad credit" — credit-repair and debt-relief traps

> **Topic tag** · `consumer`
> **Federal anchor** · CROA, 15 U.S.C. §1679b(b), §1679e ✅; TSR, 16 C.F.R. §310.4(a)(5) ⚪
> **Pull** · fee-charging credit-repair or debt-settlement firm × firm, callers, creditors

**Rule**
- No one removes accurate negative information; bureaus delete only what they can't verify — dispute free.
- **CROA**: no credit repair firm may charge or receive any fee before the service is fully performed (§1679b(b)); cancel within **3 business days** (§1679e).
- **Debt relief**: telemarketed advance fees are banned (§310.4(a)(5)) ⚪.
- Settlement: creditors may still sue.

**Why**
Usually: fee taken, payments stopped, then a judgment. Free levers: dispute inaccuracies, negotiate, nonprofit counselor.

**Five slots shell**
- `coverage` — credit repair firms; telemarketed debt relief
- `clock` — 3 business days to cancel
- `amount` — fee refund; actual and punitive damages
- `procedure` — cancel in writing; chargeback; state AG
- `exception` — service completed; nonprofit

**Three actions, in order**
1. Stop paying; cancel in writing; keep contract, receipts.
2. Demand a CROA refund; dispute the card charge.
3. FTC, CFPB, state AG, licensing agency; CROA suit.

**When it fails**
- Nonprofit counselor or bank — CROA doesn't cover.
- Fees paid only after the service finished.
- "Guaranteed deletion" of accurate items — report it.

**Sources**
- 15 U.S.C. §1679b(b), §1679e, §1679g ✅
- 15 U.S.C. §1681i ✅
- 16 C.F.R. §310.4(a)(5) ⚪

---

## US-36 · Hospital bill too high — ask for charity care

> **Topic tag** · `consumer`
> **Federal anchor** · IRC §501(r), 26 U.S.C. §501(r)(4)–(6) ✅
> **Pull** · large or unpaid hospital bill × nonprofit hospital

**Rule**
Nonprofit hospitals, facility by facility:
1. Keep a written **financial-assistance policy (FAP)** and plain-language summary.
2. Before suing, garnishing, liens, credit reporting, debt sales, or denying care: wait **120 days after the first post-discharge bill**.
3. Accept applications for at least **240 days**; a complete application suspends collection.
4. If eligible, insured-patient rates cap the bill (§501(r)(5)).

**Why**
The bill is an opening offer; most aid goes unclaimed. Ask for the itemized bill and FAP application.

**Five slots shell**
- `coverage` — 501(c)(3) hospitals; medically necessary care
- `clock` — 120 days; 30-day notice; 240 to apply
- `amount` — free or discounted; insured-rate cap
- `procedure` — itemized bill; FAP application; appeal
- `exception` — for-profit; elective care; missed deadline

**Three actions, in order**
1. Ask billing in writing for the itemized bill and FAP application.
2. Apply with income documents; get the decision in writing.
3. Denied: appeal; state charity-care regulator or AG; dispute credit reports.

**When it fails**
- For-profit hospital — §501(r) doesn't apply.
- Elective care, or an unfinished application.
- Already reduced by insurance.

**Sources**
- 26 U.S.C. §501(r)(4)–(6) ✅
- 26 C.F.R. §1.501(r)-4, -5, -6 ✅
- IRS guidance, §501(r)(6) ✅

---

## US-37 · Insurance claim denied — state insurance department or ERISA?

> **Topic tag** · `consumer`
> **Federal anchor** · ERISA, 29 C.F.R. §2560.503-1 ✅; 42 U.S.C. §300gg-19 ✅; state law ⚪
> **Pull** · denied or underpaid claim × insurer or employer plan

**Rule**
**Employer health plan or state-regulated policy?**
- **State-regulated** (auto, home, life, disability): state insurance department; bad faith only in some states ⚪.
- **Employer plan → ERISA**: no jury, no punitive damages; recovery is plan benefits. Appeal within **180 days**; decisions: 30 days pre-service, 60 post-service.
- Final denial → external review within **4 months**.

**Why**
Wrong arena burns the appeal window; under ERISA the appeal record is nearly the whole case.

**Five slots shell**
- `coverage` — state-regulated vs self-funded ERISA
- `clock` — 180 days to appeal; 4 months external review
- `amount` — benefits, interest; bad-faith damages only
- `procedure` — internal appeal; external review; department complaint
- `exception` — preemption; grandfathered plans; missed appeal

**Three actions, in order**
1. Get the denial letter; note the deadline and reason code.
2. Appeal in writing with records and the plan's criteria.
3. State-regulated: department complaint. ERISA: external review, lawyer.

**When it fails**
- Missed appeal deadline — exhaustion required.
- Eligibility dispute — often outside external review.
- Self-funded plan — bad-faith claims preempted.

**Sources**
- 29 C.F.R. §2560.503-1(h), (i) ✅
- 42 U.S.C. §300gg-19; 45 C.F.R. §147.136; 15 U.S.C. §§1011–1015 ✅

---

## US-38 · "My landlord says I must be out by Friday"

> **Topic tag** · `housing`
> **Federal anchor** · none — state eviction statute + lease ⚪
> **Pull** · housing × landlord: notice to vacate, or removal without court

**Rule**
A landlord cannot evict alone: it must serve a **written notice** for the ground claimed (nonpayment, violation, no-cause), then win an eviction case in court. A notice is a precondition, not an order. The **answer deadline** runs from service — miss it and default follows.

**Why**
Tenants lose by missing the answer date or moving out on a mere notice. Its ground and dates decide the defenses.

**Five slots shell**
- `coverage` — tenant (written, oral, monthly, subsidized) vs. guest
- `clock` — notice period per ground; answer deadline
- `amount` — rent claimed, costs, fees, statutory penalty
- `procedure` — notice · filing · answer · hearing · appeal · enforcement
- `exception` — local just-cause, diversion, public-housing rules

**Three actions, in order**
1. Calendar the answer deadline; keep notice and envelope.
2. File an answer raising payment, habitability (US-39), retaliation (US-40).
3. Appear; settle only in writing, in court.

**When it fails**
- Ignore the complaint → default judgment, then lockout.
- No just-cause rule and term ended → no-cause termination is lawful.
- Roommate or guest, not named tenant → US-45.

**Sources**
- State eviction statutes ⚪
- *Alabama Ass'n of Realtors v. HHS* (2021): CDC moratorium ended 🟢

---

## US-39 · "The landlord won't fix it — what can I do?"

> **Topic tag** · `housing`
> **Federal anchor** · none — state implied warranty of habitability ⚪
> **Pull** · housing × landlord: reported health or safety defect left unfixed

**Rule**
Every state implies a **warranty of habitability**: heat, water, plumbing, safety. Remedies vary: **written notice + cure period** first; then **repair-and-deduct** (only where the statute allows), rent **abatement** as a defense, escrow with the court, or a **code-enforcement** complaint.

**Why**
A dated written notice starts the cure period; illegal withholding makes you the defendant.

**Five slots shell**
- `coverage` — tenant; single-family, mobile home, subsidized
- `clock` — cure period; nonpayment answer deadline
- `amount` — repair cost (capped), abatement, fees, penalties
- `procedure` — notice → inspection → escrow or court → defense
- `exception` — tenant-caused damage; agreed repairs; no repair-and-deduct state

**Three actions, in order**
1. Photograph each defect; send a dated written repair request.
2. After the cure period, pick one remedy (code complaint is free).
3. Raise abatement in eviction court, or small-claims for repair cost.

**When it fails**
- Withholding rent where not permitted → nonpayment eviction.
- Defect is tenant-caused or never reported.
- Mold or lead stays ⚪ until confirmed by an inspector.

**Sources**
- State habitability / repair-and-deduct statutes ⚪
- EPA/HUD lead disclosure rule ⚪

---

## US-40 · "I complained — and now I'm being evicted"

> **Topic tag** · `housing`
> **Federal anchor** · 42 U.S.C. §3617 (FHA interference) ✅; state anti-retaliation statute ⚪
> **Pull** · housing × landlord: after you complained, rent rose or notice came

**Rule**
State anti-retaliation statutes forbid eviction, rent rises or service cuts after **protected activity**: repair requests, code complaints, tenant organizing. Typical design (fill `clock`): a **presumption of retaliation** if the adverse act follows within a set window, rebuttable by lawful cause. §3617 covers Fair Housing Act interference.

**Why**
Retaliation is the counterattack after enforcing rights: a dated sequence, complaint first, adverse act second.

**Five slots shell**
- `coverage` — rent current? protected acts? owner or agent
- `clock` — presumption window; trigger date; use limit
- `amount` — actual, statutory or punitive damages; fees
- `procedure` — log · defense to eviction · suit · agency
- `exception` — landlord shows lawful cause; waiver void

**Three actions, in order**
1. Build a dated log: complaints, reports, then the adverse notice.
2. Object in writing; plead retaliation as a defense if sued.
3. Small claims for damages; HUD or state agency for discrimination.

**When it fails**
- Behind on rent — many statutes exclude defaulting tenants.
- Landlord proves genuine lawful cause.
- No state presumption → circumstantial proof only.

**Sources**
- 42 U.S.C. §3617 ✅ (read 2026-12-16)
- Cal. Civ. Code §1942.5 ✅ (read; other states ⚪)

---

## US-41 · "My landlord keeps walking in without notice"

> **Topic tag** · `housing`
> **Federal anchor** · none — lease + state statute ⚪
> **Pull** · housing × landlord: entry over your objection, or repeated unannounced entry

**Rule**
No federal statute governs a private landlord's entry: the **lease** and **state statute or case law** do. Some states require **reasonable prior notice** (fill `clock`); **emergencies** need none. Unlawful entry is a breach or statutory violation, evidence of interference with quiet enjoyment — not an eviction.

**Why**
A silent statute can't change; the record can — who entered, when, what they touched.

**Five slots shell**
- `coverage` — tenants, roommates; owner, agent, contractor
- `clock` — allowed hours; minimum notice
- `amount` — actual damages, statutory penalty, abatement, fees
- `procedure` — demand · log · police report · small claims
- `exception` — emergency; consent; ordered inspection; abandonment

**Three actions, in order**
1. Write: "Entry requires notice under the lease and state law."
2. Log each entry; changing locks can itself support eviction.
3. Police report for losses; AG or civil-rights agency; small claims.

**When it fails**
- Lease or state law grants broad entry rights.
- Emergency or noticed repair justified it.
- Entry based on a protected class → Fair Housing Act (US-40).

**Sources**
- State entry statutes ⚪
- Fair Housing Act, 42 U.S.C. §3604 ⚪

---

## US-42 · "My landlord just raised my rent — is that allowed?"

> **Topic tag** · `housing`
> **Federal anchor** · none — state law and city ordinance ⚪
> **Pull** · housing × landlord: a rent increase or reset under your tenancy

**Rule**
No federal ceiling. **Lease**: a fixed term fixes rent. **Ordinance**: does state or city rent stabilization cover this building (age, size), cap the increase, and require a notice form (fill `clock`)? New construction and small owner-occupied buildings are often **exempt**; some states preempt cities. **Retaliation**: an increase after a complaint (US-40) is unlawful.

**Why**
Rent control is a city patchwork; the notice's percentage against the cap is the dispute.

**Five slots shell**
- `coverage` — covered buildings; ordinance cities vs. preemption states
- `clock` — allowed frequency; notice days
- `amount` — cap formula; pass-throughs; overcharge penalty
- `procedure` — notice · rent-board registration or petition
- `exception` — exemption; vacancy decontrol; fixed-term lease

**Three actions, in order**
1. Pull the lease and city ordinance: cap, form, date.
2. If above the cap, pay the lawful part under written protest.
3. Petition the rent board; small claims for the overcharge.

**When it fails**
- No ordinance and a valid month-to-month notice → lawful.
- Exempt unit or preempted city.
- You stop paying everything → nonpayment eviction.

**Sources**
- State and local rent-stabilization ordinances ⚪
- State preemption statutes ⚪

---

## US-43 · "My landlord changed the locks and cut the power"

> **Topic tag** · `housing`
> **Federal anchor** · none — state self-help eviction ban (e.g., Cal. Civ. Code §789.3 ⚪); state utility shutoff rules ⚪
> **Pull** · housing × landlord: utilities cut, locks changed, goods removed, no court order

**Rule**
Removing a tenant without a court order — changing locks, cutting power, gas or water, removing belongings — is a **self-help eviction**. Every state forbids it; many add per-day or per-violation damages (fill `amount`). Utilities must follow state **utility commission** shutoff rules (notice, payment plan). The landlord's lawful path is always court (US-38).

**Why**
Breaking back in creates a criminal problem. Call the utility and sheriff, then seek an emergency order.

**Five slots shell**
- `coverage` — tenants, subtenants, occupants; owner vs. agent
- `clock` — emergency hearing; penalty accrual; reconnection
- `amount` — per-day damages, hotel costs, fees
- `procedure` — utility call · emergency motion · small claims
- `exception` — abandoned unit; court-ordered lockout; brief repair

**Three actions, in order**
1. Demand restoration in writing; photograph the lock and meters.
2. Call the utility commission; ask police to document; get legal aid.
3. Seek an emergency order; sue for statutory damages; never break in.

**When it fails**
- A court order authorized the sheriff's lockout.
- Unit abandoned: belongings gone, no contact.
- Brief, noticed repair interruption.

**Sources**
- State self-help eviction statutes (e.g., Cal. Civ. Code §789.3 ⚪)
- State utility shutoff rules ⚪

---

## US-44 · "I paid the application fee — why was I rejected?"

> **Topic tag** · `housing`
> **Federal anchor** · FCRA, 15 U.S.C. §1681i (dispute) ✅, §1681m (adverse action) ✅
> **Pull** · housing × landlord: fee paid; denied, or a screening report has errors

**Rule**
A tenant screening report is a **consumer report**. A landlord that denies you based on it owes an **adverse-action notice**: the agency's name and contact, and your right to a free copy and to dispute; the agency must then reinvestigate (US-05). Some states and cities **cap fees** and require itemized receipts.

**Why**
The notice unlocks the report that rejected you; errors in it open the FCRA dispute path.

**Five slots shell**
- `coverage` — applicants, landlords, screening agencies; exemptions
- `clock` — notice timing; reinvestigation period
- `amount` — fee cap; refund; statutory damages
- `procedure` — report request · dispute · AG/CFPB · small claims
- `exception` — legitimate credit criteria; applicant-caused fees

**Three actions, in order**
1. Demand the adverse-action notice, the report and the receipt.
2. Dispute wrong items with agency and landlord; keep delivery proof.
3. AG/CFPB complaint for fee violations; small claims for refund.

**When it fails**
- No report used → no notice right.
- Disclosed, uniform income or credit criterion decided it.
- No local fee cap → contract only.

**Sources**
- FCRA, 15 U.S.C. §1681i, §1681m ✅ (as in US-05)
- State and local application-fee caps ⚪

---

## US-45 · "Whose name is on the lease?"

> **Topic tag** · `housing`
> **Federal anchor** · none — lease + state landlord-tenant law ⚪
> **Pull** · household or landlord: who signed, pays, lives there, stays or leaves

**Rule**
Rights follow the **signature**. **Co-tenant**: each signer is jointly and severally liable; one roommate usually cannot evict another — only the landlord can. **Subtenant**: validity turns on the **sublet clause** and state law; a valid subtenant is the head tenant's tenant, removable only by court eviction. **Guest**: a long stay with rent can create a tenancy.

**Why**
The signature decides roommate disputes; a subtenant has possession rights — no self-help emptying.

**Five slots shell**
- `coverage` — tenant, subtenant, guest; possession rights
- `clock` — guest-to-tenant threshold; notice periods
- `amount` — rent share, deposit, damages, fees
- `procedure` — written agreement · notice · court eviction
- `exception` — sublet or guest bans; unauthorized occupant

**Three actions, in order**
1. Write it down: shares, guests, sublets, notice.
2. Roommate leaving → written landlord release; sublet → written consent.
3. Remove a subtenant: head tenant files the eviction.

**When it fails**
- Lease requires landlord approval → unapproved sublet is breach.
- Co-tenant without written release still owes full rent.
- Long "guest" stay → now a tenancy; court eviction needed.

**Sources**
- Lease terms ⚪
- State landlord-tenant statutes (subletting, occupants) ⚪

---

## US-46 · "My house is in foreclosure — can I still get a modification?"

> **Topic tag** · `housing`
> **Federal anchor** · RESPA / Reg X, 12 C.F.R. §1024.41 ✅; 12 U.S.C. §2605(f) ✅
> **Pull** · housing × servicer: delinquent or in foreclosure; you want a modification

**Rule**
Under Reg X §1024.41, a servicer receiving a **complete loss-mitigation application** early enough before a foreclosure sale must acknowledge, evaluate every available option, give a written decision, allow an **appeal** of a first-lien modification denial, and take no foreclosure step or hold the sale while it is pending. No option is guaranteed; foreclosure follows state law.

**Why**
The rule forces a written decision and buys time; most losses are **incomplete** applications filed too late.

**Five slots shell**
- `coverage` — federally related loans; no HELOCs or reverse mortgages
- `clock` — apply-by cutoff before sale; evaluation; appeal
- `amount` — arrearage, fees, RESPA damages
- `procedure` — application · appeal · CFPB complaint · court motion
- `exception` — too late; prior application already evaluated

**Three actions, in order**
1. Submit the **complete** application early, by trackable means.
2. Demand written acknowledgement, decision and appeal rights (12 C.F.R. §1024.41).
3. CFPB/AG complaint; move to stop the sale in court; legal aid.

**When it fails**
- Application too late before the sale.
- Prior application already evaluated.
- HELOC or reverse mortgage → not covered.

**Sources**
- 12 C.F.R. §1024.41 ✅ (CFPB / eCFR excerpts, 2026-12-16)
- 12 U.S.C. §2605(f) ✅ (cited in §1024.41(a))

---

## US-47 · "My personal data was leaked — what now?"

> **Topic tag** · `platform`
> **Federal anchor** · no general federal breach law — state statutes ⚪; FTC Act §5 ✅
> **Pull** · platform or business × data holder: a breach exposed your data

**Rule**
No federal breach law covers all companies. The core duty is the **state breach-notification statute**: after discovering a breach of personal information, the company must notify residents without unreasonable delay (fill `clock`), often also the state AG. Sector rules overlay (HIPAA, FTC Health Breach Rule, GLBA). FTC Act §5 reaches unfair data security. Then **freeze** credit (US-05).

**Why**
The notice says what leaked; the harm is identity theft — a freeze and Identity Theft Report matter most.

**Five slots shell**
- `coverage` — entities; data types; residency
- `clock` — notice deadline; trigger; suit deadline
- `amount` — statutory/actual damages; monitoring; fees
- `procedure` — AG · FTC · private suit
- `exception` — encrypted data; law-enforcement delay

**Three actions, in order**
1. Freeze credit at all three bureaus; keep the notice; change passwords.
2. FTC Identity Theft Report; dispute with bureaus and furnishers.
3. Late notice → AG or FTC; sue for losses where allowed.

**When it fails**
- State definition excludes the leaked data.
- Encrypted data, no shown risk.
- No private right of action → AG/FTC only.

**Sources**
- FTC Act §5, 15 U.S.C. §45 ✅
- State breach-notification statutes ⚪
- FCRA, 15 U.S.C. §1681c-1 (freeze; identity theft report) ✅

---

## US-48 · "The app turned me off and is holding my earnings"

> **Topic tag** · `platform`
> **Federal anchor** · none — app ToS + FAA arbitration ⚪
> **Pull** · platform × app: gig deactivation, with unpaid earnings or held funds

**Rule**
Deactivation is decided by the **ToS**: the cited clause, the notice, the appeal. Most terms require arbitration with a class-action waiver (US-02). Then **classification** (US-24): employee → final-pay and termination rules; contractor → contract only. **Money**: earnings for work already done are owed regardless of deactivation. Some cities require notice or minimum pay.

**Why**
Money already earned is the strongest ground — the appeal is faster; unpaid earnings fit small claims.

**Five slots shell**
- `coverage` — driver/courier vs. employee; local gig rules
- `clock` — appeal deadline; final-pay timing
- `amount` — unpaid earnings, tips, bonuses, penalties
- `procedure` — appeal → written demand → arbitration or small claims
- `exception` — safety or fraud; discretion clause

**Three actions, in order**
1. Screenshot the notice and clause; export earnings; note the appeal date.
2. File the appeal and a dated written demand for unpaid earnings.
3. Check the clause for small-claims relief; complain to labor agency.

**When it fails**
- No appeal right, nothing owed → US-08.
- Safety or fraud alleged → payout claim survives.
- No state law → contract only.

**Sources**
- App Terms of Service (contract) ⚪
- FAA, 9 U.S.C. §§1–16 ⚪
- State final-pay and local gig-worker laws ⚪

---

## US-49 · "Someone posted intimate images of me"

> **Topic tag** · `platform`
> **Federal anchor** · TAKE IT DOWN Act, Pub. L. 119-12 (2025): 48-hour removal of intimate images ✅
> **Pull** · platform × poster: intimate images, address posted, or harassment not removed

**Rule**
**Platform**: report in its removal channel — for non-consensual intimate images (real or AI-generated), the TAKE IT DOWN Act requires covered platforms to remove the image and known copies within **48 hours** of a valid request. **Criminal**: state NCII and doxxing statutes, 47 U.S.C. §223(h); police report and an **ex parte protective order**. **Preserve** dated screenshots.

**Why**
Speed beats argument: a 48-hour takedown or protective order beats suing — doxxing is a safety risk.

**Five slots shell**
- `coverage` — platforms; adults vs. minors; NCII defined
- `clock` — takedown time; protective-order timing
- `amount` — statutory and actual damages; penalty
- `procedure` — platform report → FTC · police · protective order
- `exception` — prompt removal; lawful or newsworthy; foreign actor

**Three actions, in order**
1. Report in writing; keep the request number; preserve dated screenshots.
2. Threat or doxxing → police report and an ex parte protective order.
3. Ignored valid request → FTC complaint at TakeItDown.ftc.gov; lawyer.

**When it fails**
- Removal within 48 hours → target the poster, not the platform.
- Consensual or newsworthy image → no NCII claim.

**Sources**
- TAKE IT DOWN Act, Pub. L. 119-12 (2025-05-19) ✅ (congress.gov; FTC, 2026)
- 47 U.S.C. §223(h) ✅

---

## US-50 · "A deepfake of me is being used to scam people"

> **Topic tag** · `platform`
> **Federal anchor** · FTC Act §5 ✅; Impersonation Rule (16 C.F.R. Part 461) — government and business only ✅
> **Pull** · platform × creator: an AI voice or face of you used to defraud

**Rule**
**FTC Act §5 / Impersonation Rule** — unlawful to pose as a government entity or business; a fake of you impersonating a business or agency is covered, while impersonation of a private individual is only proposed. **TAKE IT DOWN Act** — AI-generated intimate images come down within 48 hours (US-49). **State law** — right of publicity (e.g., Cal. Civ. Code §3344).

**Why**
You'll hear "there is no law." The hook is advertising, fraud or likeness law, not likeness alone.

**Five slots shell**
- `coverage` — commercial use; private vs. public figure
- `clock` — takedown timing; limitations
- `amount` — statutory damages, profits, fees
- `procedure` — platform report · cease-and-desist · FTC/AG · court
- `exception` — parody, news, political speech; consent

**Three actions, in order**
1. Preserve the post, URL and timing; don't engage.
2. Report under the platform's impersonation policy; cease-and-desist the advertiser.
3. FTC and state AG complaints; lawyer for a publicity claim.

**When it fails**
- Parody without commercial use → weak claim.
- Anonymous or offshore poster → takedown is fastest.
- Private individual, non-intimate fake → state law only.

**Sources**
- 16 C.F.R. Part 461 (Impersonation Rule) ✅
- FTC Act §5, 15 U.S.C. §45 ✅

---

## US-51 · "My marketplace account is suspended and payouts are frozen"

> **Topic tag** · `platform`
> **Federal anchor** · none — seller agreement + state UDAP statutes; FTC Act §5 ✅
> **Pull** · platform × seller: marketplace account suspended, or disbursement balance frozen

**Rule**
**Account**: the seller agreement controls — notice, appeal; check for "termination for convenience" and "funds may be held". **Money**: balances for delivered orders are a contract claim; suspension does not erase them unless the agreement allows set-off. **Never open a second seller account** — it reads as evasion and can cost the held funds.

**Why**
A suspension is not a judgment; payout for delivered orders is a debt the platform must justify — arbitration (US-02) picks the forum.

**Five slots shell**
- `coverage` — seller of record; state UDAP
- `clock` — appeal deadline; fund-hold period
- `amount` — held balance, inventory, damages, fees
- `procedure` — appeal → written demand → arbitration/suit
- `exception` — counterfeit, IP or safety triggers

**Three actions, in order**
1. Download payout reports and the clause; no second account.
2. File the appeal; written demand for the delivered-order balance.
3. Check forum and limitations; small claims, arbitration or UDAP suit.

**When it fails**
- IP or counterfeit complaint → handle that claim.
- Claim deadline passed, or no small-claims carve-out.
- Account not in your name → standing problem.

**Sources**
- Seller agreement (contract) ⚪
- FTC Act §5, 15 U.S.C. §45 ✅
- State UDAP statutes ⚪

---

## US-52 · Where are my federal agency records?

> **Topic tag** · `public`
> **Federal anchor** · FOIA, 5 U.S.C. §552 ✅
> **Pull** · federal agency records × that agency

**Rule**
FOIA covers federal agency records only. Describe narrowly; cap fees or seek a waiver. Answer due in **20 working days** (+**10**, "unusual circumstances") ✅. Nine exemptions allow redaction; the rest must be released ✅. Denied or ignored: appeal to the agency head (agency deadline, often 90 days ⚪), then court ⚪. State/local: own statutes ⚪.

**Why**
Written requests and appeals move agencies.

**Five slots shell**
- `coverage`: federal or state/local body?
- `clock`: response, extension, appeal deadline
- `amount`: fees; 2 hours, 100 pages free ✅
- `procedure`: request, appeal, court, OGIS
- `exception`: exemption; too broad; no record

**Three actions, in order**
1. Write narrow; cap fees; keep a copy.
2. Diary 20 working days; if missed, write the liaison and appeal.
3. Appeal exemption by exemption; then court or OGIS.

**When it fails**
- Not federal: private company, state, city, courts.
- Exempt: open investigation, others' privacy, deliberative advice.
- Too broad, or the clock tolls.

**Sources**
- 5 U.S.C. §552 (20 working days; +10; nine exemptions) ✅
- FOIA.gov FAQ (fees; two hours, 100 pages free) ✅
- Privacy Act; state acts ⚪

---

## US-53 · They cut my SNAP, Medicaid or TANF

> **Topic tag** · `public`
> **Federal anchor** · 7 C.F.R. §273.15; 42 C.F.R. §431.221; 45 C.F.R. §205.10 ✅
> **Pull** · a benefits-cut notice × the welfare agency

**Rule**
SNAP: request within **90 days** of the action; benefits continue if requested within the notice period ✅. TANF: up to **90 days**; continued if requested within the timely notice period ✅. Medicaid: up to **90 days** from the mailed notice; continued if requested before the action date, reinstated if within **10 days** of receipt ✅.

**Why**
Short deadline keeps money; long one keeps the hearing.

**Five slots shell**
- `coverage`: which program, which notice?
- `clock`: hearing, continuation, decision
- `amount`: benefit at stake; overpayment risk
- `procedure`: request, conference, state hearing
- `exception`: notice defect; law-only issue; managed care

**Three actions, in order**
1. Photograph the notice; note both dates.
2. Request the hearing now; ask for continued benefits.
3. File notice and proofs; ask for an expedited hearing.

**When it fails**
- Late: benefits drop; longer clock may remain.
- Law or policy only: continuation refused.
- You lose: continued benefits become an overpayment.

**Sources**
- 7 C.F.R. §273.15 (90 days; 60-day decision; continuation) ✅
- 42 C.F.R. §§431.221(d), 431.230, 431.231 ✅
- 45 C.F.R. §205.10(a)(5)–(6) ✅

---

## US-54 · My disability claim was denied

> **Topic tag** · `public`
> **Federal anchor** · 20 C.F.R. §§404.907–404.970 ⚪
> **Pull** · a disability denial × Social Security

**Rule**
Levels: reconsideration → ALJ hearing → Appeals Council → federal court ⚪. Each: **60 days** from receipt, presumed **5 days** after notice ✅. ALJ evidence due **5 business days before the hearing**, absent good cause ✅. Appeals Council: usually the ALJ record only; new evidence must be new, material, about the period to the decision, outcome-changing, with good cause ✅.

**Why**
Won at the ALJ hearing.

**Five slots shell**
- `coverage`: which benefit; who claims?
- `clock`: 60 days each; +5 mail days; 5-day evidence
- `amount`: monthly, past-due benefits ⚪
- `procedure`: reconsideration, hearing, Council, court
- `exception`: good-cause lateness; later evidence

**Three actions, in order**
1. Date the denial; mark 60 days; keep treating.
2. Appeal in writing with a one-page statement of error.
3. At the ALJ, submit records 5 business days early.

**When it fails**
- Reapplying risks the earlier filing date.
- Late records: Appeals Council usually cannot take them.
- Miss 60 days at the Council: final, no good cause.

**Sources**
- SSA POMS SI 04040.020 (60 days; 5-day presumption; good cause) ✅
- 20 C.F.R. §§404.935, 404.970 ✅; 404.907, 404.933 ⚪

---

## US-55 · How do I complain about police misconduct?

> **Topic tag** · `public`
> **Federal anchor** · 42 U.S.C. §1983 ⚪; no federal complaint agency
> **Pull** · officer conduct × the police department

**Rule**
No federal body investigates one complaint. Levers: internal affairs; civilian review boards ⚪; the state public-records law for body-camera footage, reports and discipline records ⚪ (US-52 logic); state tort claims ⚪; 42 U.S.C. §1983 ⚪. Footage is often overwritten quickly ⚪: send a preservation demand day one.

**Why**
Internal affairs is not a court.

**Five slots shell**
- `coverage`: which agency; sworn officers; off-duty?
- `clock`: complaint, notice of claim, limitations
- `amount`: damages; punitive; fees; immunity
- `procedure`: complaint, review board, prosecutor, suit
- `exception`: pending criminal case; police bill of rights

**Three actions, in order**
1. Preserve photos, exams, witnesses, badge numbers; written demand to the department.
2. File a written complaint: internal affairs, review board.
3. Stalled? Records request; lawyer about deadlines.

**When it fails**
- Rudeness is not §1983; state tort only.
- Qualified immunity may defeat the claim.
- Accused? Internal-affairs statements can reach your criminal case.

**Sources**
- 42 U.S.C. §1983 ⚪
- Body-camera, records, notice-of-claim rules: state law ⚪
- DOJ pattern-or-practice review (34 U.S.C. §12601) ⚪

---

## US-56 · The polls say I'm not registered

> **Topic tag** · `public`
> **Federal anchor** · HAVA §302, 52 U.S.C. §21082 ✅
> **Pull** · a registration or polling-place problem × the county election office

**Rule**
HAVA guarantees a **provisional ballot** in federal elections when your name is missing or an official calls you ineligible: sign the written affirmation; it counts if verified under state law ✅. Same-day-registration states (ID, MN, NH, WI, WY) and ND are exempt ✅. NVRA sets federal list rules; state law sets deadlines, ID and cure windows ⚪.

**Why**
Never leave without a ballot.

**Five slots shell**
- `coverage`: which election; already registered?
- `clock`: registration, cure window, contest
- `amount`: none; a counted ballot
- `procedure`: poll worker, provisional ballot, verification
- `exception`: exempt states; wrong precinct; ineligible

**Three actions, in order**
1. Ask for a provisional ballot; sign; record the number.
2. Call the county or Secretary of State: what cures it, when?
3. Cure in writing by the deadline; check the count.

**When it fails**
- Left without asking for a ballot.
- Wrong precinct, where state law requires it.
- Exempt state: its own rules.

**Sources**
- 52 U.S.C. §21082 ✅
- EAC, Best Practices on Provisional Voting ✅
- NVRA, 52 U.S.C. §20501 et seq. ⚪

---

## US-57 · My workplace is dangerous

> **Topic tag** · `employment`
> **Federal anchor** · OSH Act §11(c), 29 U.S.C. §660(c) ✅
> **Pull** · an unsafe workplace, or retaliation × the employer

**Rule**
Any worker may file an OSHA complaint any time ⚪; name the hazard in writing ⚪. Imminent danger: call 1-800-321-OSHA ✅. Refusal is protected only if you reasonably fear death or serious injury, have no alternative or time to inspect, and first asked the employer to fix it ✅. Retaliation: an 11(c) complaint within **30 days** ✅; OSHA answers in **90 days**; can sue for back pay and reinstatement ✅.

**Why**
The 30-day clock guards your job.

**Five slots shell**
- `coverage`: OSHA, state plan or federal employee?
- `clock`: 30 days for 11(c)
- `amount`: reinstatement, back pay, costs
- `procedure`: complaint, inspection, 11(c), court
- `exception`: refusal test unmet; 30+ days

**Three actions, in order**
1. Document dates, photos, witnesses.
2. Report in writing to the employer; file the OSHA complaint.
3. Fired or disciplined after complaining: file 11(c) within 30 days.

**When it fails**
- Retaliation over 30 days old.
- Employer's reason documented and independent.
- Refusal missed a protected-refusal condition.

**Sources**
- 29 U.S.C. §660(c) (30 days; 90-day notice; court relief) ✅
- 29 C.F.R. §1977.3; OSHA fact sheet ✅

---

## US-58 · Landlord says "no vouchers"

> **Topic tag** · `housing`
> **Federal anchor** · 42 U.S.C. §3604 ⚪; 24 C.F.R. §103.35 ✅
> **Pull** · a refused voucher × the landlord

**Rule**
FHA bans discrimination by race, color, religion, sex, familial status, national origin, disability, but **not** "source of income" ✅. A refused voucher is federal only as a protected-class proxy or disparate-impact claim ⚪. HUD FHEO complaint: within **one year** ✅. Landlords may decline vouchers ⚪; housing authorities hold an informal hearing before termination ⚪.

**Why**
State and city law decide.

**Five slots shell**
- `coverage`: voucher type; local class?
- `clock`: FHEO one year; suit two years
- `amount`: damages; fees; injunction
- `procedure`: HUD FHEO, state agency, court
- `exception`: no local class; small owner-occupied

**Three actions, in order**
1. Get the refusal in writing, or log words, date, rent.
2. Check state and city law for a source-of-income class.
3. File with HUD FHEO or state agency; tell the housing authority.

**When it fails**
- No state/city law, no protected-class link: no claim.
- Expired voucher or refused unit: assistance can end.
- State law may exempt small owner-occupied landlords.

**Sources**
- 42 U.S.C. §3604 (no source-of-income class) ✅
- 24 C.F.R. §103.35 (one year) ✅
- 42 U.S.C. §3613 ⚪

---

## US-59 · Payday loan trap

> **Topic tag** · `consumer`
> **Federal anchor** · 10 U.S.C. §987; 32 C.F.R. Part 232 ✅
> **Pull** · a high-cost small loan × the lender

**Rule**
No federal usury cap covers civilians. **Military Lending Act**: **36%** MAPR cap for active duty and covered dependents; covers payday, title, installment loans; bars rollover and refinancing of covered loans ✅. **CFPB Payday Rule**: underwriting rescinded 2020; payment provisions remain, but the CFPB (March 2025) won't prioritize enforcement 🟡. **State law** decides: usury, licensing, rollover limits, bans ⚪.

**Why**
Never refinance: fees never cut principal.

**Five slots shell**
- `coverage`: product; service member?; lender?
- `clock`: due date; rollover limits; limitations
- `amount`: state cap; MLA 36%; refunds
- `procedure`: dispute, revoke ACH, regulator, CFPB
- `exception`: tribal, offshore, bank-chartered

**Three actions, in order**
1. Revoke the auto-debit in writing; sign no rollover.
2. Write citing your state's rate or licensing law; demand a ledger.
3. Complain to the state regulator and CFPB.

**When it fails**
- Tribal or out-of-state bank lender: caps contested.
- No effective state cap: ask for a hardship plan.
- CFPB de-prioritized enforcement; statute stands (check register).

**Sources**
- 10 U.S.C. §987; 32 C.F.R. Part 232; CFPB MLA chart ✅
- CFPB statement, March 2025 🟡; state usury/licensing statutes ⚪

---

## US-60 · Court fines and fees I can't pay

> **Topic tag** · `public`
> **Federal anchor** · *Bearden v. Georgia* (1983) 🟢; *Timbs* (2019) 🟢
> **Pull** · an unpayable fine or fee × the court

**Rule**
*Bearden*: probation cannot be revoked and a person jailed for nonpayment if the failure is due to poverty, not willful refusal 🟢. *Timbs*: the Excessive Fines Clause binds states 🟢. Fines and fees differ; many states require an ability-to-pay inquiry before jail or licence suspension ⚪.

**Why**
A hearing makes the state show you can pay.

**Five slots shell**
- `coverage`: fine, fee or restitution?
- `clock`: due date; warrant; motion deadline
- `amount`: owed; caps; service credit
- `procedure`: clerk, payment plan, ability-to-pay motion
- `exception`: can pay; willful refusal; restitution

**Three actions, in order**
1. Appear; check for warrants; get the fee-waiver form.
2. Bring income proof and bills; ask for an ability-to-pay hearing.
3. Get the order in writing; if jailed, ask legal aid.

**When it fails**
- Skip court: warrant, extra fees, licence hold.
- Victim restitution or civil judgment: different.
- Found able to pay or willfully refusing: *Bearden* fails.

**Sources**
- *Bearden v. Georgia*, 461 U.S. 660 (1983) 🟢
- *Timbs v. Indiana* (2019) 🟢
- 18 U.S.C. §3572 ⚪; state fee-waiver statutes ⚪

---

## US-61 · Minor in a hazardous job: child-labor limits are a hard floor

> **Topic tag** · `employment`
> **Federal anchor** · FLSA child-labor provisions, 29 U.S.C. §212; 29 C.F.R. Part 570 (Subpart C hours for 14–15; Subpart E hazardous occupations HO 1–17) ✅
> **Pull** · employment × employer — worker under 18 (hazardous task or hours)

**Rule**
- **Under 18 → no hazardous occupation** listed in 29 C.F.R. Part 570 Subpart E. HO 10 covers **meat slicers**, grinders, choppers, and power-driven meat-processing machines — and its text expressly reaches **grocery stores, delis, restaurants, butcher shops**, including cleaning and setting up the machine. HO 7 (hoisting), HO 12 (paper balers/compactors), HO 5 (power saws), HO 2 (driving) likewise apply under 18.
- **14–15**: federal hour limits (outside school hours; 3 hrs/school day · 18 hrs/school week; 7 a.m.–7 p.m., summer to 9 p.m.; 40 hrs/week when school is not in session) + Subpart C banned tasks (no cooking over open flame, no power-driven machinery).
- **16–17**: FLSA does **not** cap hours — **state child-labor law sets the clock** (work permit, school-night limits, rest breaks, meal breaks: five slots).
- Enforcement: U.S. DOL Wage & Hour Division and state labor department; civil money penalties, back wages, and retaliation protection.

**Why**
A minor in a hazardous job is a violation even if the schedule is legal and nobody is hurt. Employers treat minors as flexible cheap labor; the child-labor rules are the one area where one shift can create hard federal and state exposure — and the fix is to get off the machine in writing, not to argue on the floor.

**Five slots shell**
- `coverage` — age bracket (under 18 / 14–15 / 16–17) · task vs hazardous-occupation list · enterprise coverage
- `clock` — state work permit, school-day/school-week hour caps, latest hour, rest breaks
- `amount` — federal/state civil money penalties; back wages; state fines
- `procedure` — stop the task in writing → parent/guardian → state labor department child-labor unit and/or DOL WHD complaint
- `exception` — approved student-learner/apprentice programs (29 C.F.R. §570.50(b)–(c)) for narrow occupations; family-farm and state-specific exemptions

**Three actions, in order**
1. Stop the prohibited task in writing today (text/email: age, task, "I won't operate or clean it until I turn 18"); tell a parent or guardian the same day; keep a copy.
2. Pull the paper: work permit, schedules and pay stubs; compare each school week against the state's hour limits and note dates over the limit.
3. File a child-labor complaint with the state labor department and/or the U.S. DOL Wage & Hour Division; if hours are cut or you are disciplined after step 1, record it and report retaliation.

**When it fails**
- The task is not on the hazardous list and the state hours are met — then there is no violation; say so.
- A properly approved student-learner/apprentice program under 29 C.F.R. §570.50(b)–(c).
- Worker is 18 or older; or a narrow state/family exemption applies (verify the state text).
- Federal child-labor rules do not reach the employer (e.g. certain family farms) — state law may still apply.

**Sources**
- 29 C.F.R. §570.61 (HO 10 — meat slicers; retail/wholesale/service establishments) ✅ (eCFR, checked 2026-12-16)
- 29 C.F.R. Part 570 Subpart C (14–15 hours) ✅; Subpart E (hazardous occupations) ✅
- State example: PA Child Labor Act (2012 Act 151) §§3, 4, 8 ✅ — 16–17 hours (28 hrs/school week, 8 hrs/day, until midnight), work permit
- `protocols/tag-subtopics.md` — row: 童工 / 未成年工 → US-61

---

## US-62 · "Don't talk about pay": NLRA §7 protects coworkers' wage talk

> **Topic tag** · `employment`
> **Federal anchor** · NLRA §7 (29 U.S.C. §157), §8(a)(1) (29 U.S.C. §158(a)(1)), §10(b) (29 U.S.C. §160(b)) ✅
> **Pull** · employment × employer — threat or rule against discussing wages / working conditions with coworkers

**Rule**
- NLRA §7 gives employees the right to engage in "concerted activities for the purpose of collective bargaining or other mutual aid or protection." Coworkers discussing pay is the core case; a **threat of firing** for it is interference and coercion under §8(a)(1) — the threat itself is the unfair labor practice, before anyone is fired.
- No union required; "at-will" and "no union here" are not defenses.
- File an unfair-labor-practice charge with the NLRB (Form NLRB-501; free; regional office or online) **within 6 months** of the threat or adverse action (§10(b)).
- Remedies: cease-and-desist, posting, make-whole (reinstatement + back pay + interest if fired). No punitive damages under the NLRA.

**Why**
"Pay secrecy" keeps wage information one-sided. The right belongs to **employees** (not supervisors), and it protects group action about pay and conditions — not every loud individual complaint or leaked customer data. A direct threat is the cleanest case: it needs no handbook rule to strike down.

**Five slots shell**
- `coverage` — non-supervisory employees of NLRA-covered private employers (excluded: supervisors §2(11), independent contractors, public employees, rail/air carriers, agricultural and domestic workers)
- `clock` — 6 months from the threat or adverse action to file the charge
- `amount` — make-whole relief: back pay + interest, reinstatement; no punitive damages
- `procedure` — dated memo → written objection to HR (optional) → NLRB charge (Form NLRB-501, regional office) → Board/ALJ
- `exception` — statutory supervisors; purely individual gripes not for mutual aid; speech losing protection (threats, disruption, genuinely confidential business information)

**Three actions, in order**
1. Preserve the exact words today: date, time, place, who heard it; save the handbook/confidentiality policy wording; keep copies off work devices.
2. Stay inside the protected lane: talk about pay with coworkers on breaks, off the clock, away from customers; do not sign a new NDA or "pay secrecy" acknowledgment without advice.
3. File an NLRB charge within 6 months (Form NLRB-501; nearest Regional Office; free); if you are written up, cut or fired, file immediately and quote the threat.

**When it fails**
- You are a statutory supervisor (§2(11)), independent contractor, public employee, rail/air carrier worker, or agricultural/domestic worker.
- The employer's rule is a neutral handbook policy (no direct threat) — Board standards on such rules shift; check the current standard.
- The talk loses protection (threats, disruption, or disclosing genuinely confidential business information).
- A state law or local ordinance may add a claim — most states do not; check state law.

**Sources**
- 29 U.S.C. §§157, 158(a)(1), 160(b) ✅ (Cornell LII, checked 2026-12-16)
- US-22 card (retaliation) ✅ — separate route; this card is the NLRA §7 concerted-activity route
- NLRB pages (nlrb.gov) ⚪ — fetch failed in the test run; confirm Form 501 and the Regional Office at nlrb.gov
- `protocols/tag-subtopics.md` — row: 工会 / 集体谈判 → US-62
