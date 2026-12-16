#!/usr/bin/env python3
"""Repo checks for life-bargaining-handbook-us.

Run:  python scripts/verify_repo.py
CI:   .github/workflows/verify.yml (push / pull_request)
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARCHIVE_PREFIXES = ("tests/raw-answers-", "tests/report-")
OLD_NAMES = (
    "SKILL_en.md",
    "State_Data_Protocol.md",
    "Rule_Status_Register.md",
    "Code_Map_51.md",
    "US_Criteria_15.md",
    "sbl_pilot_押金_2026-12-16.md",
    "核验来源与时效.md",
)

errors = []
ok = []


def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return f.read()


def walk_files():
    out = []
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d != ".git"]
        for f in fn:
            out.append(os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, "/"))
    return out


files = walk_files()
md = [f for f in files if f.endswith(".md")]
basenames = {os.path.basename(f) for f in files}

# --- 1. Markdown references resolve ---------------------------------------
ref_re = re.compile(r"[A-Za-z0-9_\-./]+\.md")
for f in md:
    if f.startswith(ARCHIVE_PREFIXES):
        continue  # verbatim records; paths are historic by design
    t = read(f)
    for m in ref_re.findall(t):
        m = m.strip("`").rstrip(".,;:)`")
        if "/" in m:
            if not os.path.exists(os.path.join(ROOT, m)):
                errors.append("broken ref in %s: %s" % (f, m))
        elif m not in basenames:
            errors.append("broken ref in %s: %s" % (f, m))
ok.append("markdown references resolve")

# --- 2. old pre-repo filenames are gone (outside archived tests) ----------
for f in md:
    if f.startswith(ARCHIVE_PREFIXES):
        continue
    t = read(f)
    for o in OLD_NAMES:
        if o in t:
            errors.append("old filename %s left in %s" % (o, f))
ok.append("no pre-repo filenames (outside archived tests)")

# --- 3. version consistency ----------------------------------------------
skill = read("SKILL.md")
m = re.search(r"(?m)^\s+version:\s*[\"']?([\d.]+)", skill) or re.search(r"(?m)^version:\s*[\"']?([\d.]+)", skill)
if not m:
    errors.append("SKILL.md: no version in frontmatter")
else:
    ver = m.group(1)
    if ("v" + ver) not in read("README.md"):
        errors.append("README.md does not mention current version v%s" % ver)
    ch = read("CHANGELOG.md")
    m2 = re.search(r"^## v([\d.]+)", ch, re.M)
    if not m2 or m2.group(1) != ver:
        errors.append("CHANGELOG.md top entry != SKILL.md version (%s)" % ver)
    else:
        ok.append("versions aligned: %s" % ver)

# --- 4. criteria: 15 cards, each a shell with required parts -------------
crit = read("criteria/us-criteria-62.md")
parts = re.split(r"(?m)^## (US-\d\d) ", crit)
cards = {}
for i in range(1, len(parts) - 1, 2):
    cards[parts[i]] = parts[i + 1]
if len(cards) != 62:
    errors.append("criteria: expected 62 US-NN cards, found %d" % len(cards))
required = ("**Rule**", "**Why**", "**When it fails**", "**Sources**",
            "**Five slots shell**", "**Three actions, in order**")
TAGS = ("employment", "housing", "consumer", "privacy", "platform", "procedure", "public")
SLOTS = ("coverage", "clock", "amount", "procedure", "exception")
for cid, body in cards.items():
    for r in required:
        if r not in body:
            errors.append("criteria %s: missing %s" % (cid, r))
    if "Five slots" not in body:
        errors.append("criteria %s: missing five-slot shell" % cid)
    for s in SLOTS:
        if s not in body:
            errors.append("criteria %s: five-slot term missing: %s" % (cid, s))
    m_act = re.search(r"(?ms)\*\*Three actions, in order\*\*(.*?)\*\*When it fails\*\*", body)
    if not m_act:
        errors.append("criteria %s: three-actions section not found before When it fails" % cid)
    elif len(re.findall(r"(?m)^\d\. ", m_act.group(1))) != 3:
        errors.append("criteria %s: three-actions section must have exactly 3 numbered steps" % cid)
    m_tag = re.search(r"\*\*Topic tag\*\*\s*·\s*`([^`]+)`", body)
    if not m_tag:
        errors.append("criteria %s: no topic tag" % cid)
    elif m_tag.group(1).strip() not in TAGS:
        errors.append("criteria %s: topic tag '%s' is not one of the 7 tags" % (cid, m_tag.group(1).strip()))
    if not re.search(r"[✅🟢🟡⚪]", body):
        errors.append("criteria %s: no source tag" % cid)
if not errors:
    ok.append("criteria: %d cards with Rule/Why/Five slots shell/Three actions/When it fails/Sources + valid tag" % len(cards))

# --- 5. code map: 51 rows, 8 columns -------------------------------------
cm = read("code-maps/code-map-51.md")
rows = []
for line in cm.split("\n"):
    if line.startswith("| ") and line.count("|") >= 9 and "---" not in line:
        cells = [c.strip() for c in line.strip("|").split("|")]
        if cells[0] and cells[0] != "法域":
            rows.append(cells)
if len(rows) != 51:
    errors.append("code-map: expected 51 rows, found %d" % len(rows))
badcols = [r[0] for r in rows if len(r) != 8]
if badcols:
    errors.append("code-map: rows not 8 columns: %s" % ", ".join(badcols[:10]))
if not badcols and len(rows) == 51:
    ok.append("code-map: 51 jurisdictions x 8 columns")

# --- 6. protocols present with required vocab ----------------------------
sdp = read("protocols/state-data-protocol.md")
for w in ("coverage", "clock", "amount", "procedure", "exception"):
    if w not in sdp:
        errors.append("state-data-protocol: five-slot term missing: %s" % w)
if "51" not in sdp:
    errors.append("state-data-protocol: 51-jurisdiction table missing")
rsr = read("protocols/rule-status-register.md")
for w in ("LIVE", "VACATED", "WITHDRAWN"):
    if w not in rsr:
        errors.append("rule-status-register: missing status %s" % w)
if "LIVE" in rsr and "VACATED" in rsr:
    ok.append("protocols: five slots + rule statuses present")

# --- 7. LICENSE ----------------------------------------------------------
if not os.path.exists(os.path.join(ROOT, "LICENSE")):
    errors.append("LICENSE file missing")
else:
    lc = read("LICENSE")
    if not lc.startswith("MIT License"):
        errors.append("LICENSE does not look like MIT")
    if "not yet set" in read("README.md").lower():
        errors.append("README still says license not set")
    ok.append("LICENSE present (MIT)")

# --- 8. state base cards (51) + tag subtopics -----------------------------
sbc = read("protocols/state-base-cards.md")
st = re.findall(r"(?m)^### ([A-Z]{2}) ", sbc)
if len(st) != 51 or len(set(st)) != 51:
    errors.append("state-base-cards: expected 51 state cards, found %d (%s)" % (len(st), ",".join(st)))
else:
    bl = re.split(r"(?m)^### [A-Z]{2} ", sbc)[1:]
    dep = 0
    for code, body in zip(st, bl):
        for cell in ("**A**", "**B Code Map**", "**C**", "**D**", "**E**", "**F 城市**", "**G 联邦地板**", "**H 核验元**"):
            if cell not in body:
                errors.append("state-base-cards: %s missing cell %s" % (code, cell))
        if "**押金五槽**" in body:
            dep += 1
    if dep < 51:
        errors.append("state-base-cards: deposit five-slot line in only %d cards (expected >= 51)" % dep)
    ok.append("state-base-cards: 51 jurisdictions with cells A-H; deposit five slots in %d cards" % dep)
    # C-column tokens and E-column seven flags on every card
    ctok = ("filing", "lawyer", "appeal", "SOL", "arb_law")
    etok = ("rent_control", "ARL", "wage_floor", "FEPA", "mini_WARN", "noncompete", "privacy")
    ncf = nef = 0
    for code, body in zip(st, bl):
        cl = [l for l in body.split("\n") if l.startswith("- **C**")]
        el = [l for l in body.split("\n") if l.startswith("- **E**")]
        if not cl or not el:
            continue
        if all(k in cl[0] for k in ctok):
            ncf += 1
        else:
            errors.append("state-base-cards: %s C line missing a token (filing/lawyer/appeal/SOL/arb_law)" % code)
        if all(k in el[0] for k in etok):
            nef += 1
        else:
            errors.append("state-base-cards: %s E line missing one of the seven flags" % code)
    ok.append("state-base-cards: C tokens in %d/51 cards; E seven flags in %d/51 cards" % (ncf, nef))
    # city overlays: >= 50 city sections
    cov = read("protocols/city-overlays-2026-12-16.md")
    ncity = len(re.findall(r"(?m)^### .+ [(][A-Z]{2}[)]", cov))
    if ncity < 50:
        errors.append("city-overlays: expected >= 50 city sections, found %d" % ncity)
    else:
        ok.append("city-overlays: %d city sections" % ncity)
    # every non-DC card's F-cell city must match its overlay heading
    cmap = {c: n for n, c in re.findall(r"(?m)^### (.+?) [(]([A-Z]{2})[)]", cov)}
    fm = 0
    for code, body in zip(st, bl):
        if code == "DC":
            continue
        if "**F 城市**：" not in body:
            errors.append("state-base-cards: %s has no F-cell line" % code)
            continue
        rest = body.split("**F 城市**：", 1)[1]
        cname = re.split(r"[（(]|\s*—", rest)[0].strip()
        if cmap.get(code) != cname:
            errors.append("state-base-cards: %s F city '%s' != overlay heading '%s'" % (code, cname, cmap.get(code)))
        else:
            fm += 1
    if fm:
        ok.append("state-base-cards: F-cell city matches overlay heading in %d cards" % fm)
# SBL version aligned: SDP header == SKILL == README
m_sdp = re.search(r"SBL\) v([\d.]+)", sdp)
if m_sdp:
    sbl = "SBL v" + m_sdp.group(1)
    for nm, tx in (("SKILL.md", skill), ("README.md", read("README.md"))):
        if sbl not in tx:
            errors.append("SBL version mismatch: %s does not mention %s" % (nm, sbl))
    if "SBL v" + m_sdp.group(1) in skill and "SBL v" + m_sdp.group(1) in read("README.md"):
        ok.append("SBL version aligned: %s" % sbl)
ts = read("protocols/tag-subtopics.md")
tags = ["employment", "housing", "consumer", "privacy", "platform", "procedure", "public"]
missing_tags = [x for x in tags if not re.search(r"(?m)^## \d+\. " + x + r"[（ ]", ts)]
if missing_tags:
    errors.append("tag-subtopics: missing tag sections: %s" % ", ".join(missing_tags))
else:
    ok.append("tag-subtopics: 7 tag sections present")

# --- 9. Agent Skills frontmatter + per-agent adapters ---------------------
fm = re.match(r"---\n(.*?)\n---\n", skill, re.S)
if not fm:
    errors.append("SKILL.md: missing YAML frontmatter")
else:
    head = fm.group(1)
    mn = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", head)
    md_ = re.search(r"(?m)^description:\s*(.+)$", head)
    if not mn or mn.group(1) != "life-bargaining-handbook-us":
        errors.append("SKILL.md: frontmatter name missing / not kebab-case life-bargaining-handbook-us")
    if not md_ or len(md_.group(1).strip()) < 20 or len(md_.group(1).strip()) > 1024:
        errors.append("SKILL.md: frontmatter description missing or outside 20-1024 chars")
    if mn and md_:
        ok.append("SKILL.md frontmatter: name + description (%d chars)" % len(md_.group(1).strip()))
adapters = ["AGENTS.md", "GEMINI.md", "CLAUDE.md",
            ".claude/skills/life-bargaining-handbook-us/SKILL.md",
            ".agents/skills/life-bargaining-handbook-us/SKILL.md", "scripts/install.py"]
miss_a = [a for a in adapters if not os.path.exists(os.path.join(ROOT, a))]
if miss_a:
    errors.append("agent adapters missing: " + ", ".join(miss_a))
else:
    for a in adapters[3:5]:
        at = read(a)
        if "name: life-bargaining-handbook-us" not in at or "description:" not in at:
            errors.append("%s: pointer skill lacks name/description frontmatter" % a)
        if "SKILL.md" not in at:
            errors.append("%s: pointer skill does not point to SKILL.md" % a)
    ok.append("agent adapters present: AGENTS.md / GEMINI.md / CLAUDE.md + 2 pointer skills + scripts/install.py")

# --- report --------------------------------------------------------------
for x in ok:
    print("[OK]  " + x)
if errors:
    for e in errors:
        print("[FAIL] " + e)
    print("\n%d check(s) failed" % len(errors))
    sys.exit(1)
print("\nAll checks passed (%d files)." % len(files))
