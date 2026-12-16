# State Base & Rule Locator (SBL) v2.0 — 2026-12-16

> **为什么从 v0.2 改**：v0.2 把取数办法按 10 个问题类写成 10 张模板（SD-1…SD-10）——**问题无限，模板就永远写不完**，每出新问题都要新模板。
> **v2.0 (2026-12-16)** 五张样例底座卡已填实（CA/NY/TX/FL/WA）。
> **本版**：**一州一张「州底座卡」（与问题无关）＋ 一套通用「定位算法」（与问题无关）＋ 五个固定槽位（与问题无关）**。不再有「类」——只剩「给问题打主题标签 → 在 Code Map 里查一次表」。

---

## 0. 两条不变式

1. **一州一底座**：无论问押金、加班、竞业、隐私、HOA……州的入口、法典结构、程序底座、机构、开关——**同一张卡**。答十个问题不需要十张州表，只要一张。
2. **一题一算法**：任何问题走**同一条定位序列**（Tag → Code Map → 条文 → 五槽）；判据只是「五个槽位的空壳 ＋ 一个主题标签」，新问题只加判据，底座不动。

---

## 1. 州底座卡（State Base Card）— 每州一张 · 固定 8 格

| 格 | 内容 | 服务范围 |
|---|---|---|
| **A 法源入口** | 州法典官方站 · 检索式 · 立法追踪 · 州 AG · 州法院 | 全部问题 |
| **B 法典主题映射（Code Map）** ⭐ | 该州「主题 → 法典名/章」的一次查表：employment → ? · housing → ? · consumer → ? · privacy → ? · procedure → ? · public → ? | 全部问题（**定位的核心**） |
| **C 程序底座** | 小额法庭上限 · 立案费 · 可否请律师 · appeal de novo · 一般时效 · 州仲裁法 · 行政申诉结构 | 一切涉程序/时效 |
| **D 机构** | AG 消费者 · 州劳工部 · 人权/反歧视局 · 行业监管（保险/公用） · 法院自助 | 投诉与执行 |
| **E 开关（flags，0/1 或 city）** | rent_control · ARL · state 工资门槛 · FEPA · mini_WARN · noncompete · privacy_law | **一切「这州有没有这个制度」** |
| **F 城市叠加** | 主要城市 · 市政法规入口 · 叠加规则（州先、市可更严） | 房租管制/本地 ARL/最低工资 |
| **G 联邦地板/优先** | 统一：FLSA · FCRA · FDCPA · WARN · FAA · NSA（不得低于联邦；平台/仲裁类联邦优先） | 全部 |
| **H 核验元** | checked 日期 · 等级（✅/🟡/⚪）· 6 个月过期复核 | 全部 |

**注意**：数值（押金几天、竞业可不可执行、工资门槛多少）**不是卡上的独立字段**——它们是卡的 **B/C/E 格下钻后**、用五槽填出来的结果。

### 卡的模板（直接复制填空）

```
【State Base Card】state=__ · city=__ · checked=____ · level=__
A code=____  search=____  bill=____  AG=____  courts=____
B map: employment→____ · housing→____ · consumer→____ · privacy→____ · procedure→____ · public→____
C small_claims=____  fee=____  lawyer=____  de_novo=____  SOL=____  arb_law=____
D AG_consumer=____  labor=____  civil_rights=____  regulator=____  self_help=____
E flags: rent_control=__ ARL=__ wage_floor=__ FEPA=__ mini_WARN=__ noncompete=__ privacy=__
F cities=____  municipal_code=____
G federal_floor=FLSA·FCRA·FDCPA·WARN·FAA·NSA（统一）
H stale_after=6m
```

---

## 2. 通用定位算法（Locator）— 任何问题 · 五步 · 15 秒

**Step 1 · Tag** — 给问题打 1—2 个主题标签：
`employment｜housing｜consumer｜privacy｜platform｜procedure｜public`
（没有贴切标签 → 打最近的一个；**不新立类**）

**Step 2 · 读 Code Map** — 用州底座卡的 B 格：该标签 → 哪本法典、哪一章（一次查表，不靠记忆）
例：CA + employment → Labor Code（+ IWC wage orders）；TX + housing → Prop. Code Title 8；WA + privacy → RCW 19.373

**Step 3 · 章内定位条文** — 三把钥匙：
- **同义词**（下表，一张表通用）
- **邻接条**：同一章前后条一起看（义务条旁边通常就是救济条）
- **阶梯**：**州法典 → 市法规 → 联邦法 → 机构指引 → 判例 → 无规则（→ 推演）**

**同义词对照（通用，一张表）**

| 用户说法 | 条文里叫法 | 常在哪 |
|---|---|---|
| deposit / bond / 「押金」 | security deposit · advance | housing |
| 加班 / off the clock | hours worked · overtime compensation | employment |
| 自动续费/取消不了 | automatic renewal · negative option · continuous service | consumer |
| 竞业 / 不挖人 | restrictive covenant · covenant not to compete · non-solicit | employment |
| 封号/限流 | account termination · acceptable use · suspension | platform |
| 押金扣了/墙坏了 | itemized statement · normal wear and tear · deductions | housing |
| 信息被卖 | sale / sharing / opt-out / sensitive data | privacy |
| 涨租 | rent increase · notice · rent control · just cause | housing (+ city) |
| 被罚/被催 | fine · penalty · delinquency · collection | consumer · housing |

**Step 4 · 填五槽**（§3）— 不是按类定字段，是按槽抓条文

**Step 5 · 回判据 / 推演** — 有判据 → 填槽（判据的「参数槽」＝这五槽）；没判据 → 五槽 + 工具层推演，并记「候选判据」（走三问再立）

### 产出（State Data Block · 任何类同形）

```
【State Base】state=TX · city=— · checked=2026-12-16 · level=✅
【Locate】tag=housing → Code Map: TX Prop. Code Title 8 (Ch. 92) → §92.103–.109
【五槽】coverage=住宅租赁 · clock=30 天（搬出日起） · amount=$100+3×+律师费 · procedure=明细单+书面地址 · exception=欠租/实损/超常清洁
→ US-03：三步动作照旧
```

---

## 3. 五槽（Five Slots）— 所有问题共用的五个空位

| 槽 | 问什么 | 押金 | 加班 | 竞业 | 隐私 |
|---|---|---|---|---|---|
| **coverage** | 谁在内？谁负义务？范围外是？ | 住宅租赁 | 非豁免雇员 | 雇员（不含卖公司） | 州居民/员工数据 |
| **clock** | 期限／时效／起算点 | 21 天（何时起算） | 2/3 年 | 离职后期限 | 45 天响应 |
| **amount** | 金额／倍数／上限 | 2×（恶意） | 1.5×＋等额 | —（无效/限缩） | 法定赔偿（有/无） |
| **procedure** | 通知／听证／前置／申诉顺序 | 明细单＋书面地址→小额庭 | DOL 投诉→集体诉讼 | 通知义务 | 向 AG/监管局投诉 |
| **exception** | 例外／失效 | 欠租、实损、超常清洁 | 豁免测试 | 门槛/地域/合理 | 无私人诉权等 |

**判据的「参数槽」就是这五槽**——判据里不写"某州字段清单"，只写「去哪个主题下填这五个空」。

---

## 4. 五州底座卡（worked cards · 2026-12-16 核过）＋ GA 表外示例

> ✅ = 读过官方原文/官方页；🟡 = 官方指南或二手汇编；⚪ = 未核。**其余 45 法域的 Code Map 已核（`code-maps/code-map-51.md` v1.1），底座卡其余格按 §1 模板填（未填＝⚪）。**

### CA — 核于 2026-12-16（leginfo + 官方指南）
- **A** leginfo.legislature.ca.gov ｜ 州 AG oag.ca.gov ｜ 法院 courts.ca.gov
- **B Code Map** employment → Labor Code（+ IWC wage orders）｜ housing → Civ. Code §1940 et seq. · **§1950.5**（押金）· §4000 et seq.（Davis-Stirling HOA）｜ consumer → Bus. & Prof. §17200（UCL）· §17600 et seq.（ARL）｜ privacy → Civ. Code §1798.100 et seq.（CCPA/CPRA）｜ procedure → Code Civ. Proc. §116.110 et seq.（small claims）
- **C** small_claims **$12,500 个人 / $6,250 其他** ✅（CCP §116.221 / §116.220）· filing ≈ $30–$75 ⚪ · lawyer: 不可（小额庭）⚪ · appeal de novo ⚪
- **D** AG consumer ｜ Labor Commissioner（DIR）｜ Civil Rights Dept（CRD）｜ CPPA ｜ selfhelp.courts.ca.gov
- **E** ARL **1** ✅（B&P §17600）· noncompete **void** ✅（B&P §16600）· privacy **1** ✅（CCPA）· rent_control = 全州 AB 1482 + 城市 ⚪ · FEPA（FEHA）1 ⚪
- **押金五槽**：期限 **21 个日历日**（**腾退之日起**）✅（§1950.5(h)(1)，2025 AB 414 修，2026-01-01 生效）· 恶意扣留 **最高 2× + 实际损失** ✅（(m)）· 分项明细单＋单据/工时/时薪＋照片 ✅（(h)、(g)）· 正常磨损不可扣 ✅（(e)(2)）· 小额 ≤$125 可免单据（(h)(4)）✅

### NY — 核于 2026-12-16（nysenate）
- **A** nysenate.gov/laws ｜ 州 AG ag.ny.gov ｜ 法院 nycourts.gov
- **B Code Map** employment → Labor Law ｜ housing → **GOL §7-108** · RPAPL ｜ consumer → GBL §349–350 ｜ privacy → SHIELD Act（GBL §899-aa，仅泄露）｜ procedure → CPLR · NYC Civil Court
- **C** small_claims $10,000（NYC Civil Court）🟡 · filing fee 🟡 · lawyer ⚪
- **D** AG ｜ Dept of Labor ｜ DHR（人权局）｜ 法院自助
- **E** ARL 1 ⚪ · FEPA（NY Human Rights Law）1 ⚪ · rent_control = 纽约市 rent stabilization ⚪ · 综合隐私法 ⚪
- **押金五槽**：期限 **14 天** ✅（§7-108(1)(e)）· 逾期 → **丧失扣留权** ✅ · 恶意最高 **2×** ✅（(1)(g)）· 押金上限 **1 个月租** ✅（(1-a)(a)）· 不可扣正常磨损/前租客损坏 ✅（(1)(b)）

### TX — 核于 2026-12-16（Texas State Law Library 指引，引条文原文；法典站本轮打不开）
- **A** statutes.capitol.texas.gov ｜ 州 AG texasattorneygeneral.gov ｜ 法院 txcourts.gov
- **B Code Map** employment → Lab. Code Ch. 21（TCHRA）｜ housing → Prop. Code Title 8 · **§92.101–.109**（押金）｜ consumer → Bus. & Com. Code Ch. 17（DTPA）｜ privacy → Bus. & Com. Code Ch. 541（TDPSA）｜ procedure → Justice Court（Tex. R. Civ. P. 500–507）
- **C** small_claims **$20,000** ✅（Gov't Code §27.031(a)(1)，2025-09-01）
- **D** AG ｜ Texas Workforce Commission ｜ 法院自助
- **E** FEPA（TCHRA）1 ⚪ · noncompete 合理即有效（§15.50）⚪ · rent_control 无（州抢占）⚪ · ARL ⚪ · privacy 1 ⚪
- **押金五槽**：期限 **30 天** ✅（§92.103(a)）· **书面新地址**才启动义务 ✅（§92.107）· 明细单 ✅（§92.104(c)）· 正常磨损不可扣 ✅（§92.104(b)）· 恶意 **$100 ＋ 3× ＋ 律师费** ✅（§92.109(a)）；逾期推定恶意 ✅（(d)）；2025-09-01 起可 email ✅（§92.113）

### FL — 核于 2026-12-16（leg.state.fl.us 原文）
- **A** leg.state.fl.us ｜ 州 AG myfloridalegal.com ｜ 法院 flcourts.gov
- **B Code Map** employment → Fla. Stat. Title XXXI（Ch. 440–448）｜ housing → Ch. 83 Part II · **§83.49** ｜ consumer → Ch. 501（FDUTPA）｜ privacy → Ch. 501.171（FIPA，泄露）｜ procedure → Fla. Sm. Cl. R.
- **C** small_claims **$8,000** ✅（多家法院书记官页；Fla. Sm. Cl. R.）· filing $55–$300 按标的 🟡
- **D** AG ｜ FCHR ｜ 州劳工局 ｜ 法院自助
- **E** FEPA（FCHR, Ch. 760）1 ⚪ · rent_control 无（州抢占）⚪ · noncompete（Ch. 542.335）⚪ · ARL ⚪
- **押金五槽**：不扣押 → **15 天**内退；要扣押 → **30 天**内书面通知（须载明法定文句）✅（§83.49(3)(a)）· 租客 **15 天**内书面异议 ✅（(3)(b)）· 逾期未通知 → **丧失扣押权** ✅（(3)(a)）· 正常损耗 ⚪

### WA — 核于 2026-12-16（app.leg.wa.gov 原文）
- **A** app.leg.wa.gov/RCW ｜ 州 AG atg.wa.gov ｜ 法院 courts.wa.gov
- **B Code Map** employment → RCW Title 49 ｜ housing → **RCW 59.18**（押金 59.18.260/.280；租金 59.18.700–.720）｜ consumer → RCW 19.86（CPA）｜ privacy → RCW 19.255 · 19.373 ⚪ ｜ procedure → RCW 12.40
- **C** small_claims **$10,000 个人 / $5,000 其他** ✅（RCW 12.40.010）· filing **$35** ✅（RCW 12.40.020）
- **D** AG ｜ Dept of Labor & Industries ｜ WSHRC ｜ 法院自助
- **E** rent_control **全州租金上限 1** ✅（RCW 59.18.700，2025-05-07 起：前 12 月不得涨；每 12 月 ≤ min(7%+CPI, 10%)；90 天通知 ⚪）· WLAD（RCW 49.60）1 ⚪ · noncompete（RCW 49.62）限制 ⚪ · ARL ⚪
- **押金五槽**：期限 **30 天** ✅（RCW 59.18.280(1)）· 明细单＋收据/工时/时薪 ✅（(1)(b)）· 正常磨损/无单据地毯/清单未记不可扣 ✅（(1)(c)）· 逾期 → **全额退还** ✅；故意最高 **2×** ＋ 律师费 ✅（(2)）· 须签入住清单（RCW 59.18.260）✅

### GA — 试点州（表外州示例 · 2026-12-16 核）
- **A** georgiacommons.org（O.C.G.A. 官方文本）｜ 州 AG law.georgia.gov ｜ 法院 georgiacourts.gov
- **B Code Map** employment → Title 34（LABOR AND INDUSTRIAL RELATIONS，Ch. 34-9 工伤等）⚪ ｜ housing → **Title 44 · Ch. 7 · Art. 2（§44-7-30–.37，押金）** ✅ ｜ consumer → Title 10（COMMERCE AND TRADE，FBPA §10-1-390 et seq.）⚪ ｜ privacy → **无综合隐私法 ⚪** ｜ procedure → Magistrate Court（§15-10-2）
- **C** small_claims **$15,000**（Magistrate Court）🟡 · 2026 SB 405 拟提 $50,000 — **已提出、非现行法** ⚪
- **D** 州 AG ｜ 州劳工部 ⚪ ｜ 法院自助
- **E** FEPA ⚪ · rent_control 无（州抢占）⚪ · noncompete 合理即有效 ⚪ · ARL ⚪ · privacy 无综合法 ⚪
- **押金五槽**：期限 **30 天**（房东取得房屋占有之日起）✅（§44-7-34(a)）· 书面说明「确切理由」＋ 明细清单，一等邮件寄至最后已知地址 ✅ · 正常磨损不可扣 ✅ · **无法定倍数罚则**（条文无罚则条款）⚪ — 不要按别州 2×/3× 默算
- 注：押金条只对「10 套以上/委托管理」房东另有 escrow 要求（§§44-7-30–33）⚪

---

---

## 5. 取不到 / 冲突 / 无检索 / 缓存 —— 四个出口

| 情形 | 动作 | 不许 |
|---|---|---|
| **取不到** | 标 ⚪；**判据三动作照给**＋给 Code Map 入口自查 | 借别州数字；说"无法回答"就停 |
| **冲突**（检索值 ≠ 库内样例） | ① 按检索到的现行值答，标来源日期 ② 记 `CONFLICT｜判据·字段｜库值｜外部值｜来源｜日期` ③ 下次版本改（同中文版「冲突即触发维护」） | 静默覆盖、不留痕 |
| **无检索能力**（C 档） | 明说未做外部核验；给**联邦地板＋三步＋自查清单**，州数值 ⚪ | 假装查过、把记忆标 ✅ |
| **缓存（临时卡）** | 一次成功的 State Data Block → 记台账；同「州＋主题」≥3 次 → 三问后进样例；样例**≠唯一值**，仍以当次为准，每年复核 | 把样例当恒定 |

---

## 6. 51 个法域入口表（法源入口 · 域名级 · 2026-12-16 整理）

> **主题→法典的一行速查见 `code-maps/code-map-51.md`（v1.1 · 51 行全部核于 2026-12-16）**——每州：employment / housing / consumer / procedure / privacy 各去哪个法典哪一章；先查它，再进本表找入口。

> 通用检索式：`"[state] official code" OR "[state] statutes" site:.gov`；或从州议会首页找 "Statutes / Code / Laws"。
> 判例：`"[state] supreme court" opinion [year]`（或 Google Scholar Case Law 页）。
> 州 AG 名单：naag.org → 本州 AG 的 consumer protection 页。
> ⚠️ **域名级整理，未逐个测试可达（⚪）**；失效时按通用式回落，不得编造链接。

| 法域 | 官方法典/立法院入口 | 备注 |
|---|---|---|
| AL | legislature.state.al.us（Code of Alabama） | alisondb 检索 |
| AK | akleg.gov（Alaska Statutes） | |
| AZ | azleg.gov/ars（A.R.S.） | |
| AR | arkleg.state.ar.us（Arkansas Code） | |
| CA | leginfo.legislature.ca.gov | 可分享条文页 |
| CO | leg.colorado.gov（C.R.S.） | |
| CT | cga.ct.gov（General Statutes） | |
| DE | delcode.delaware.gov | |
| FL | leg.state.fl.us（Online Sunshine） | |
| GA | legis.ga.gov → "Georgia Code"（O.C.G.A.） | 公版在 LexisNexis |
| HI | capitol.hawaii.gov | |
| ID | legislature.idaho.gov | |
| IL | ilga.gov（ILCS） | |
| IN | iga.in.gov（Indiana Code） | |
| IA | legis.iowa.gov（Iowa Code） | |
| KS | kslegislature.gov（K.S.A.） | |
| KY | legislature.ky.gov（KRS） | |
| LA | legis.la.gov | |
| ME | legislature.maine.gov（M.R.S.） | |
| MD | mgaleg.maryland.gov | |
| MA | malegislature.gov/laws/generallaws | |
| MI | legislature.mi.gov（MCL） | |
| MN | revisor.mn.gov/statutes | 官方法典（Revisor） |
| MS | legislature.ms.gov → "Code" | |
| MO | revisor.mo.gov（RSMo） | |
| MT | leg.mt.gov（MCA） | |
| NE | nebraskalegislature.gov（R.R.S.） | |
| NV | leg.state.nv.us（NRS） | |
| NH | gencourt.state.nh.us（RSA） | |
| NJ | njleg.state.nj.us（NJSA） | |
| NM | nmlegis.gov（NMSA） | |
| NY | nysenate.gov/laws | 合并法全文 |
| NC | ncleg.gov（General Statutes） | |
| ND | ndlegis.gov（NDCC） | |
| OH | codes.ohio.gov（ORC） | |
| OK | oklegislature.gov | 法典检索在议会站 |
| OR | oregonlegislature.gov/ors | 官方 ORS |
| PA | legis.state.pa.us | Purdon's 公版页 |
| RI | rilegislature.gov | |
| SC | scstatehouse.gov | |
| SD | sdlegislature.gov（SDCL） | |
| TN | capitol.tn.gov（TCA） | |
| TX | statutes.capitol.texas.gov | |
| UT | le.utah.gov（Utah Code） | |
| VT | legislature.vermont.gov（V.S.A.） | |
| VA | law.lis.virginia.gov | |
| WA | app.leg.wa.gov/RCW | |
| WV | wvlegislature.gov（W.Va. Code） | |
| WI | docs.legis.wisconsin.gov | |
| WY | wyoleg.gov（W.S.） | |
| DC | dccouncil.gov（DC Code） | 市=州同层 |

**联邦层入口**：`uscode.house.gov` · `ecfr.gov` · `federalregister.gov` · `eeoc.gov` · `dol.gov/agencies/whd` · `consumerfinance.gov` · `ftc.gov` · `uscourts.gov`

---

## 7. 一页速记

1. **定位**：Stage −1 连接点 → 州 → 市 → 特别法域 → **取一张州底座卡**
2. **Tag**：employment｜housing｜consumer｜privacy｜platform｜procedure｜public
3. **Code Map**：标签 → 哪本法典/哪章（卡上 B 格，一次查表）
4. **定位条文**：同义词 → 邻接条 → 阶梯（州→市→联邦→机构→判例→无）
5. **填五槽**：coverage · clock · amount · procedure · exception
6. **回判据/推演**：有 → 填槽；无 → 五槽＋工具＋记候选
7. **标级记元**：✅/🟡/⚪ ＋ 查于日期 ＋ 条文号；取不到 → 三动作照给＋自查入口
