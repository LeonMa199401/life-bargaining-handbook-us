# The 15 Starter Criteria — U.S. Edition (Sample v0.3.1)

Each item has the same four parts as the Chinese edition:
**Rule** → **Why** → **When it fails** → **Sources** (with source tags) — **plus a five-slot parameter block (v0.3.0)**.

> **Numbers here are worked examples, not the law of every state.** The logic of each criterion is fixed; state-specific numbers are injected at run time per `protocols/state-data-protocol.md` (one **state base card** + **five slots**: coverage · clock · amount · procedure · exception) and checked against `protocols/rule-status-register.md` (LIVE / VACATED / WITHDRAWN). A value shown with a state name (e.g. "CA 21 days") was checked for that state on 2026-12-15/16 — for any other state, look it up; never borrow.

> Source tags: ✅ = primary text read · 🟢 = case · 🟡 = reported · ⚪ = unverified
> Deadlines and dollar amounts checked 2026-12-15/16; verify before relying on them.

---

## US-01 · Fired with no reason: "at-will" is the default — check four exceptions first

> **Five slots · Tag: employment** — coverage · clock · amount · procedure · exception → state mini-WARN · final-pay deadline · accrued-vacation payout · state FEPA (SBL §2–§3)

**Rule**
Most U.S. private employment is at-will: either side can end the relationship at any time, for any reason or no reason. **There is no automatic severance (no "N months").** Before concluding "I get nothing," check four exceptions:

1. **Protected class or retaliation** → file an EEOC charge (see US-09).
2. **A promise** — offer letter, handbook, policy, or conduct that creates an implied contract; or promissory estoppel.
3. **A just-cause regime** — union CBA, civil service, or a written "for cause only" clause.
4. **Mass layoff / plant closing** → WARN Act: 100+ employees, 60 days' written notice, 50+ affected at a single site.

Separately, collect what you are owed **regardless of at-will**: final wages, accrued vacation (if state law or contract says so), earned commissions, and the COBRA notice.

**Why**
Under at-will, "unfair" is not automatically "illegal." The lever is not fairness — it is fitting a statutory or contractual exception. If you do not fit one, the fastest money is almost always what the employer owes anyway, not a wrongful-termination claim.

**When it fails**
- **Montana** is the only state with a general wrongful-discharge statute (WDEA) for employees with 5+ months.
- A signed contract "for cause only," or an internal policy that creates an implied contract, overrides at-will.
- WARN only applies to employers with 100+ employees; many states have their own (stronger) plant-closing laws.
- A negotiated severance is a contract, not an entitlement — and it usually contains a release.

**Sources**
- At-will: state common law (varies by state) ⚪
- WARN Act, 29 U.S.C. §§2101–2109: 60 days' notice; 100+ employees; 50+ affected at a single site ✅ (DOL)
- Vacation pay: not required by federal FLSA — state law or contract ⚪

---

## US-02 · The arbitration clause: the gate that closes the courthouse

> **Five slots · federal only** — status: FAA LIVE · EFAA LIVE (see `protocols/rule-status-register.md`)

**Rule**
Before you sue — or join a class action — read the contract, the app's terms of service, and the offer letter for an **arbitration clause**, especially one with a **class-action waiver**. Courts enforce these under the Federal Arbitration Act. Then look for four doors out:

1. **Opt-out window** — many clauses let you opt out within 30 days of accepting.
2. **Small-claims carve-out** — many clauses exclude small-claims court.
3. **Injunctive-relief carve-out** — some allow court for urgent relief.
4. **EFAA (2022)** — sexual harassment or sexual assault claims can be taken to court at the employee's election.

If none applies, your dispute goes to private arbitration: you file with AAA/JAMS, **filing fees may be hundreds to thousands upfront**, and the award is rarely appealable.

**Why**
This is the biggest structural difference from a civil-law system: the arbitration clause is a **silent gate** that turns a class action into a small private case. Check the clause first — filing in court just to be sent back to arbitration wastes months.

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

> **Five slots · Tag: housing** — full block below (pilot)

**Rule**
Know three numbers before you move: the **return deadline**, the **penalty** for wrongful withholding, and whether **normal wear and tear** can be deducted.

| State | Return deadline | Remedy | Statute |
|---|---|---|---|
| California | 21 days | up to 2× deposit (bad faith) | Cal. Civ. Code §1950.5 |
| New York | 14 days | up to 2× (willful) | N.Y. GOL §7-108 |
| Texas | 30 days | $100 + 3× withheld + attorney's fees | Tex. Prop. Code §92.103–.109 |
| Florida | 15 days (no deduction) / 30 days (written claim) | forfeiture of claim | Fla. Stat. §83.49 |
| Washington | 30 days | up to 2× | RCW 59.18.260–.280 |

Three actions, in order:
1. Give a **written forwarding address** — in many states the clock does not start until you do.
2. Photograph/video the unit at move-out; keep a dated inventory.
3. Written demand citing the state statute → **small claims court** if ignored.

**Why**
Normal wear and tear is **not deductible** (CA/TX/NY and most states). A missing **itemized statement** is itself a violation, and the statutory penalty is often 2–3× the deposit — more than the deposit itself.

**Five slots — Tag: housing (security deposit) · pilot**
- **coverage**: residential lease (who is covered / exemptions — vary by state)
- **clock**: return deadline + what starts it (move-out vs written forwarding address)
- **amount**: penalty multiple (bad-faith vs ordinary) + small-claims cap
- **procedure**: itemized statement required? · written demand · small-claims filing
- **exception**: unpaid rent · actual damage · cleaning beyond move-in condition (CA §1950.5(b)(3))
- **Code Map examples** (worked, checked 2026-12-16): CA Civ. Code §1950.5 (21 d) · NY GOL §7-108 (14 d) · TX Prop. Code §92.103–.109 (30 d) · FL Stat. §83.49 (15/30 d) · WA RCW 59.18.260–.280 (30 d) — ✅. Any other state: SBL §2 → fill the five slots; not retrievable → three actions + ⚪

**When it fails**
- Unpaid rent, actual damage, or cleaning beyond "move-in condition" (CA: §1950.5(b)(3)).
- The clock runs from move-out **and** forwarding address in many states.
- Cities may add rules; check the state statute first.
- **Your state is not in the table** — the table covers CA / NY / TX / FL / WA only. For any other state the deadline is ⚪: do not borrow another state's number; run the three actions and verify your state's statute (official code / state AG / legal aid).

**Sources**
- CA: Cal. Civ. Code §1950.5 ✅ (read 2026-12-16; 21 days; 2× bad faith (m); items (h); wear (e)(2); 2025 AB 414 eff. 2026-01-01)
- NY: N.Y. GOL §7-108 ✅ (read 2026-12-16; 14 days; forfeiture (1)(e); 2× willful (1)(g); 1-month cap (1-a))
- TX: Tex. Prop. Code §92.103–.109 ✅ (read via Texas State Law Library guide 2026-12-16; 30 days; $100 + 3× + fees §92.109)
- FL: Fla. Stat. §83.49 ✅ (read 2026-12-16; 15/30 days; 15-day objection (3)(b); forfeiture (3)(a))
- WA: RCW 59.18.260 · 59.18.280 ✅ (read 2026-12-16; 30 days; full refund/2× (2))
- GA: O.C.G.A. §44-7-34 ✅ (read 2026-12-16; 30 days; no statutory multiple)

---

## US-04 · Auto-renewal: the federal click-to-cancel rule is dead — use ROSCA and state law

> **Five slots · Tag: consumer** — state ARL: exists? · disclosure · cancellation method · penalty · effective date

**Rule**
**The FTC's 2024 "click-to-cancel" rule was vacated** by the Eighth Circuit on July 8, 2025. The FTC restored the pre-2024 Part 425 (which covers only "prenotification" plans) on Feb 12, 2026, and opened a new rulemaking in March 2026 — **no replacement rule is in force as of late 2026**.

What you actually have:
- **Federal: ROSCA** (15 U.S.C. §8403) — clear disclosure, express informed consent, and a simple mechanism to stop recurring charges. Enforced by the FTC and by state AGs (15 U.S.C. §8405).
- **State law** is the main weapon: California Automatic Renewal Law (Bus. & Prof. Code §17600 et seq.; AB 2863 effective July 1, 2025); New York; New York City (effective Oct 1, 2026); Minnesota; Colorado; Vermont; Virginia.

Action: cancel in writing; cite ROSCA or your state ARL; demand a refund of charges after the cancellation date; complain to the state AG or the FTC.

**Why**
Most people still quote the dead federal rule. The live lever is state law (California is the strongest) plus ROSCA. Being specific ("under Cal. Bus. & Prof. Code §17602") moves faster than "this is illegal."

**When it fails**
- Fixed-term contracts with early-termination fees — the law covers the **renewal**, not the whole term.
- Cancellation usually stops the **next** charge, not the current period.
- Business-to-business subscriptions — consumer statutes do not apply.

**Sources**
- ROSCA, 15 U.S.C. §§8401–8405 ✅
- 16 CFR Part 425 (2024 amendments vacated; pre-2024 text restored Feb 12, 2026) ✅ (Federal Register)
- *Custom Communications, Inc. v. FTC*, 142 F.4th 1060 (8th Cir. July 8, 2025) 🟢
- Cal. Bus. & Prof. Code §17600 et seq. (AB 2863, eff. 2025-07-01) ✅

---

## US-05 · Credit report error: 30 days, then delete (FCRA §611)

> **Five slots · federal only** — status: FCRA LIVE; state credit-reporting analogues ⚪

**Rule**
1. Dispute **in writing** with each credit bureau (Equifax / Experian / TransUnion): the bureau must reasonably reinvestigate within **30 days** (plus 15 if you send more information during the period) — 15 U.S.C. §1681i(a)(1).
2. The bureau must notify the **furnisher** within **5 business days** (§1681i(a)(2)).
3. If the item cannot be verified, it must be **deleted or corrected** (§1681i(a)(5)).
4. **Identity theft**: use the Identity Theft Report from IdentityTheft.gov, then dispute/block.
5. Sue within **2 years of discovery, or 5 years of the violation** (§1681p); statutory damages $100–$1,000 per violation plus actual damages and attorney's fees (§1681n).

**Why**
You do not need a lawyer to start, and the clock runs against the bureau, not you. The 30-day wall is what makes a written dispute stronger than a phone call.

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

> **Five slots · federal only** — status: FDCPA LIVE; state collection acts ⚪

**Rule**
1. Within **5 days** of first contact, a debt collector must send a written **validation notice** stating the amount, the creditor, and your right to dispute — 15 U.S.C. §1692g(a).
2. Send a **written dispute within 30 days** → the collector must **cease collection** until it sends verification (§1692g(b)).
3. Harassment limits: no calls before 8 a.m. or after 9 p.m.; no calls to your employer if they know your employer prohibits it; no third-party disclosure (§1692c).
4. Statute of limitations: **1 year** (§1692k(d)). Damages: actual + up to **$1,000 statutory** + attorney's fees (§1692k(a)).

**Why**
The 30-day window is the one lever that is completely in your hands. A written dispute freezes collection at almost no cost.

**When it fails**
- The FDCPA covers **debt collectors**, not the original creditor — but many state laws cover original creditors too.
- If you do not dispute, the debt is not "admitted" (§1692g(c)) — but the practical leverage is gone.
- A debt collector can still report to credit bureaus during the 30 days.

**Sources**
- FDCPA, 15 U.S.C. §1692g (validation), §1692c (communication), §1692k (damages) ✅
- Note: FDCPA applies to consumer debts; business debts generally not covered ⚪

---

## US-07 · Surprise medical bill: No Surprises Act

> **Five slots · federal only** — status: No Surprises Act LIVE (text ⚪ in RSR); state balance-billing laws vary

**Rule**
1. **Emergency care** and **out-of-network doctors at an in-network hospital** — no balance billing (No Surprises Act, effective Jan 1, 2022). The patient pays in-network cost-sharing; insurer and provider settle the rest.
2. Ask for an **itemized bill** (not a total) — check the CPT codes and compare with the insurer's explanation of benefits.
3. **Nonprofit hospitals** must have financial-assistance policies (IRS §501(r)) — ask.
4. Billing error → written dispute → state attorney general / CMS complaint.

**Why**
The balance bill usually comes from an out-of-network clinician you never chose. The statute moves that fight off your bill and onto the insurer and the provider. Ask for the itemized bill before paying anything.

**When it fails**
- Elective care from an out-of-network provider you chose.
- Ground ambulance — not covered by the NSA (a known gap).
- Self-pay patients who are not using insurance — the NSA's protections differ.

**Sources**
- No Surprises Act, 42 U.S.C. §300gg-131 et seq. (effective 2022-01-01) ⚪ (well-known; text not read line-by-line for this sample)
- IRS §501(r) financial assistance requirements for nonprofit hospitals ⚪

---

## US-08 · Platform account ban: a private company can ban you — the fight is about procedure and money

> **Five slots · Tag: platform** — ToS; state consumer law (and city) overlay ⚪

**Rule**
A platform is a private company; the First Amendment does not bind it. It can suspend or terminate an account under its Terms of Service. What you can do:

1. **Read the ToS clause** cited (or the absence of one) and demand the stated reason in writing.
2. Use the platform's **appeal** process; keep timestamps, screenshots, and the exact wording.
3. **Money is the hook**: held funds, payouts, or purchases → a contract/consumer claim (small claims, state AG, CFPB for payments).
4. **EU/UK users** have extra rights (DSA notice-and-appeal for large platforms); **U.S. users have no federal statute** requiring a platform to explain or provide an appeal.

**Why**
There is no U.S. equivalent of "file a complaint with the platform regulator." The realistic levers are (a) the ToS process, (b) the money, (c) state consumer law. Do not spend energy on "free speech" arguments — they do not work against a private platform.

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

> **Five slots · Tag: employment** — state FEPA exists? agency? protected classes? (drives the 300-day hook)

**Rule**
1. File a charge with the **EEOC within 180 days** of the discriminatory act — **300 days** if a state/local law covers the same basis and a state/local agency exists.
2. **ADEA (age, 40+)**: the 300-day extension applies only if a **state** law (not just a local ordinance) covers age.
3. **Equal Pay Act**: no EEOC charge required — go directly to court; **2 years**, or **3 if willful**.
4. Employer size: Title VII / ADA **15+** employees; ADEA **20+**.
5. After the EEOC closes: **right-to-sue letter**, then **90 days** to file suit.
6. **Retaliation** is a separate claim and often the strongest one.

**Why**
The 180/300-day clock is the single most common way a good case dies. File the charge early — you can amend it later, but you cannot revive an expired one.

**When it fails**
- The deadline has passed (unless equitable tolling applies — ask a lawyer).
- Federal employees: different process — contact an EEO counselor within **45 days**.
- A single incident vs a pattern: each act runs its own clock (continuing-violation doctrine applies in some circuits).

**Sources**
- EEOC charge filing deadlines: 180 days / 300 days; EPA 2/3 years; 90 days to sue after right-to-sue ✅ (EEOC.gov)
- Title VII, 42 U.S.C. §2000e-5; ADA, 42 U.S.C. §12117; ADEA, 29 U.S.C. §626 ✅

---

## US-10 · Unpaid overtime: 1.5× over 40 hours, and the clock is 2 or 3 years (FLSA)

> **Five slots · Tag: employment** — state exempt salary floor · daily overtime rule · state minimum wage

**Rule**
1. **Non-exempt employees**: 1.5 × regular rate for every hour over **40 in a workweek** (29 U.S.C. §207). Each workweek stands alone.
2. **Exempt** requires **both** a salary basis (≥$684/week, $35,568/year federal) **and** a duties test. Job title does not decide; a 1099 does not decide.
3. **Regular rate** includes nondiscretionary bonuses and commissions.
4. **Statute of limitations: 2 years; 3 years if willful** (§255(a)).
5. **Remedies**: back wages + **an equal amount in liquidated damages** + attorney's fees (§216(b)); **collective actions** (§216(b)).
6. **Free complaint** with the DOL Wage & Hour Division (1-866-487-9243); retaliation is prohibited (§215(a)(3)).

**Why**
The FLSA makes it cheap to start (free DOL complaint) and expensive to ignore (double damages + fees). The exemptions are narrower than most employers assume: a salary alone does not make you exempt.

**When it fails**
- You are genuinely exempt (executive, administrative, professional, outside sales, certain computer employees).
- Independent contractor — but the label is not decisive; the economic-realities test decides.
- State law may give more: California's exempt salary floor is $70,304 (2026), and daily overtime (over 8 hours) applies.
- Off-the-clock work: your own records matter (§211(c)).

**Sources**
- FLSA, 29 U.S.C. §207 (overtime), §216(b) (damages, collective action), §255(a) (2/3 years), §215(a)(3) (retaliation) ✅
- DOL Fact Sheet 17A (salary threshold $684/week) ✅
- CA 2026 exempt salary floor $70,304 — legal-news figure, official release not read → ⚪; daily overtime over 8 hours: state law ⚪

---

## US-11 · HOA fines and liens: procedure is the whole game

> **Five slots · Tag: housing** — fine cap · hearing requirement · lien/foreclosure rule · statute cite

**Rule**
1. An HOA can **fine** you only under its CC&Rs and state HOA statute, after **notice and an opportunity to be heard** (board hearing).
2. Unpaid assessments can become a **lien** — and in many states foreclosure. Never simply ignore an HOA letter.
3. Read three documents: the **CC&Rs**, the **annual budget/reserve study**, and the **state HOA statute** (e.g., California Davis-Stirling Act, Civ. Code §4000 et seq.).
4. Remedies: appeal within the HOA process (often 30 days), then court or state AG (where available).

**Why**
Unlike a Chinese owners' committee, a U.S. HOA has statutory teeth — fines, liens, foreclosure. The defense is usually procedural: was there notice, a hearing, a board vote, and a record?

**When it fails**
- You did not exhaust the HOA's internal appeal process.
- You stopped paying assessments → foreclosure risk; pay under protest in writing.
- State law may cap fines (for example, some states limit per-violation fines and require a hearing).

**Sources**
- State HOA statutes (CA: Davis-Stirling Act, Cal. Civ. Code §4000 et seq.) ✅
- CC&Rs (contract) ⚪

---

## US-12 · Gift cards and prepaid services

> **Five slots · Tag: consumer** — state unclaimed-property claim site · dormancy period · claim process

**Rule**
1. **Federal (CARD Act 2009, 15 U.S.C. §1693l-1)**: gift cards cannot expire within **5 years** of issuance; **no dormancy or inactivity fees in the first 12 months**.
2. **Business closed** → state **unclaimed property** law may apply after a period (state-by-state).
3. **Prepaid services** (gym, classes, salons) are different: state prepaid-service laws vary; check the contract and the state AG.

**Why**
Gift cards are one of the few consumer items with a clear federal floor. Prepaid services are the opposite — almost entirely state law, so the state name is the first question.

**When it fails**
- Promotional or reward cards may have different rules.
- Services already partly used — the contract and state law decide the refund.
- Business bankrupt → unsecured creditor; the card is probably worthless.

**Sources**
- 15 U.S.C. §1693l-1 (gift card expiry and fees) ⚪ (well-known; text not read line-by-line for this sample)
- State unclaimed property statutes ⚪

---

## US-13 · Small claims: the cheapest courtroom

> **Five slots · Tag: procedure** — small-claims limit · filing fee · lawyer allowed? · appeal de novo

**Rule**
- Dollar limits vary by state: **CA $12,500** (individual), **TX $20,000** (justice court), **NY $10,000** (NYC Civil Court), **FL $8,000**.
- Filing fees are low (often tens of dollars to ~$100); lawyers are usually not required.
- **Send a demand letter first** — it resolves many disputes in two weeks.
- Above the limit: file in limited civil court, or waive the excess.

**Why**
For claims under the limit, small claims is faster and cheaper than any other route. The main risk is **collection** — winning is not the same as getting paid (see US collection tools).

**When it fails**
- Claim above the limit.
- The counterparty has no assets (judgment-proof).
- Some claims (eviction, certain family matters) are not small-claims.

**Sources**
- State small claims limits (CA / TX / NY / FL above): secondary compilations, not read in the state codes → 🟡
- CA: Cal. Civ. Code §1950.5(o) (deposit claims up to $12,500) ⚪

---

## US-14 · Non-compete: there is no federal ban — state law decides

> **Five slots · Tag: employment** — non-compete: status (void/limited/enforceable) · income threshold · notice days · exceptions · effective date

**Rule**
**The FTC's 2024 non-compete rule is dead.** A federal court set it aside in August 2024, and the FTC formally removed it from the Code of Federal Regulations on **Feb 12, 2026**. So there is **no federal ban**.

State law governs:
- **California**: void, with narrow exceptions (sale of a business, partnership dissolution) — Bus. & Prof. Code §16600 et seq.
- **Minnesota**: banned (effective July 1, 2023).
- **Colorado, Washington, Illinois**: enforceability limited by income thresholds and notice requirements.
- Many other states enforce if reasonable in time and geography.

**Why**
The old headline ("FTC banned non-competes") is wrong. The answer depends on the state — and for a California employee, the clause is very likely void.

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

> **Five slots · Tag: privacy** — law name · thresholds · response days · private right of action · opt-out rights

**Rule**
California residents (CCPA/CPRA, Cal. Civ. Code §1798.100 et seq.):
1. Right to **know**, **delete**, **correct**, and **opt out** of sale/sharing; limit use of sensitive personal information.
2. A business must respond within **45 days** (extendable by 45).
3. **Right to non-discrimination** for exercising these rights.
4. **B2B and employee data** are covered (since Jan 1, 2023).
5. Enforcement: **California Privacy Protection Agency** and the state AG; **no private right of action** except data breach.

Other states (Virginia, Colorado, Connecticut, Utah, Texas, Oregon, Montana) have similar laws with different thresholds.

**Why**
The state you live in decides everything. California is the broadest; the "right to opt out" is the most practical lever for ordinary people.

**When it fails**
- You are not a state resident (GDPR applies only if you are in the EU or the company targets EU residents).
- The business is below the CCPA thresholds (revenue / data volume).
- "No private right of action" — you must go through the CPPA or AG.

**Sources**
- CCPA/CPRA, Cal. Civ. Code §1798.100 et seq. ✅
- State privacy laws (VA/CO/CT/UT/TX/OR/MT) ⚪ — check your state
