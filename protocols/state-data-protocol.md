# State Base & Rule Locator (SBL) v2.4 — 2026-12-16

> **为什么从 v0.2 改**：v0.2 把取数办法按 10 个问题类写成 10 张模板（SD-1…SD-10）——**问题无限，模板就永远写不完**，每出新问题都要新模板。
> **v2.4 (2026-12-16)** 三轮收口：**押金五槽 51/51**（补 9 张详版 PA·IL·OH·NC·MI·NJ·VA·AZ·TN）· 36 标准版 **SOL（书面合同/人身伤害/口头）与 arb_law（一般仲裁法）** 补齐 · 4 处官方口径冲突已按现行原文裁定（VT 上限 $10,000 · WV 费 $50–$70 · DC 司法复审 14 日 · MT $30=$20+$10 技术附加费）。
> **v2.3 (2026-12-16)** 二轮补齐：36 张标准版卡加 **押金五槽**（合计 42/51 卡有押金样例；v2.4 已补至 51/51）· **C 列**（filing fee / lawyer / appeal de novo）与 **E 列阴性项**（mini_WARN / rent_control / ARL）逐州补核 · **城市叠加层扩到 50 城**（51 法域最大城市，DC 市=州）。
> **v2.2 (2026-12-16)** **51 法域底座卡已全部建成**（`protocols/state-base-cards.md`：15 个人口州详版，含押金样例与 15 城叠加层；其余 36 法域标准版，8 格满、未核标 ⚪）。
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
| **E 开关（flags，0/1 或 city）** | rent_control · ARL · wage_floor（state 工资门槛） · FEPA · mini_WARN · noncompete · privacy（七项 51/51 卡齐全） | **一切「这州有没有这个制度」** |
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

> **Tag → 子主题词表见 `protocols/tag-subtopics.md`**（7 个 Tag × 子主题 → 搜什么词 → 哪张卡 / `gap`）。**51 法域完整底座卡见 `protocols/state-base-cards.md`**（§4 指向）。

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

**Step 5 · 回判据 / 无卡路径** — 有判据 → 填槽（判据的五槽壳＝这五槽）；没判据 → 走 `protocols/next-step-protocol.md`（D1–D4 分诊 → 五槽照填 → 六行 gap 块 → 记 GAP 台账，同形态 ≥3 次再按 rule of 3 评估立卡）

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

## 4. 州底座卡（51 法域 → `protocols/state-base-cards.md`）

**完整底座卡见 [`protocols/state-base-cards.md`](state-base-cards.md)** —— 51 法域全建（2026-12-16）：15 个人口州详版（CA · TX · FL · NY · PA · IL · OH · GA · NC · MI · NJ · VA · WA · AZ · TN）＋ 其余 36 法域标准版（AL…WY + DC）。
- 每卡 8 格：A 入口 · B Code Map · C 程序底座（小额上限 + filing fee / lawyer / appeal de novo） · D 机构 · E 开关（ARL / 竞业 / 隐私 / FEPA / rent_control / mini_WARN） · F 城市叠加（**50 城**已核：15 人口州最大城市 + 35 个标准版法域最大城市（DC 市=州，不另设），详见 `protocols/city-overlays-2026-12-16.md`） · G 联邦地板（统一） · H 核验元。**押金五槽**样例 **51/51 卡**（15 张详版 + 36 张标准版）。**C 列**（filing fee / lawyer / appeal / SOL / arb_law）**51/51 卡齐全**（详版 15 张于 v0.8.2 补齐同一颗粒度）。
- 其余 36 法域：标准版卡已建（8 格满）；B 的 5 列取自 `code-maps/code-map-51.md` v1.2；C 列 filing fee / lawyer / appeal de novo 与 E 列阴性项已于 2026-12-16 二轮逐州补核，**SOL 与 arb_law 于三轮补齐**；E 格七项 flag 于 v0.8.5 补齐（51/51）；F 格为最大城市叠加层要点。**两版卡已无未核 ⚪ 字段值**（仅 5 处说明文字含 ⚪ 记号）；按 `§2` Locator → `§3` 五槽取数。
- 已验证押金五槽（样例，核于 2026-12-16，节选）：CA 21 日（腾退起）· NY 14 日 · TX 30 日（书面新地址触发）· FL 15/30 日 · WA 30 日 · GA 30 日（无法定倍数）· AL 60 日 · CO 30 日（HB25-1249，2026-01-01 起）· MS 45 日（终止+交房+催告）· OK 45 日 · SD 21 日（SL 2026 ch.179）· WI 21 日 · WY 30 日（以较晚者为准）。**其余各州见各卡 `押金五槽` 行**。
- **数值仍以运行时复核为准**（SDP §5）。

---

## 5. 取不到 / 冲突 / 无检索 / 缓存 —— 四个出口

| 情形 | 动作 | 不许 |
|---|---|---|
| **取不到** | 标 ⚪；**判据三动作照给**＋给 Code Map 入口自查 | 借别州数字；说"无法回答"就停 |
| **无卡（gap）** | 走 `protocols/next-step-protocol.md`：范围外先分流 → D1–D4 分诊 → 五槽照填 → 保护/书面/forum 三步 → 记 `GAP｜日期｜tag｜形态｜次数`；同形态 **≥3 次**才三问立卡 | 把最接近的卡硬套；为单个新问题立卡 |
| **冲突**（检索值 ≠ 库内样例） | ① 按检索到的现行值答，标来源日期 ② 记 `CONFLICT｜判据·字段｜库值｜外部值｜来源｜日期` ③ 下次版本改（同中文版「冲突即触发维护」） | 静默覆盖、不留痕 |
| **无检索能力**（C 档） | 明说未做外部核验；给**联邦地板＋三步＋自查清单**，州数值 ⚪ | 假装查过、把记忆标 ✅ |
| **缓存（临时卡）** | 一次成功的 State Data Block → 记台账；同「州＋主题」≥3 次 → 三问后进样例；样例**≠唯一值**，仍以当次为准，每年复核 | 把样例当恒定 |

---

## 6. 51 个法域入口表（法源入口 · 域名级 · 2026-12-16 整理）

> **主题→法典的一行速查见 `code-maps/code-map-51.md`（v1.2 · 51 行全部核于 2026-12-16）**——每州：employment / housing / consumer / procedure / privacy 各去哪个法典哪一章；先查它，再进本表找入口。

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
6. **回判据 / 无卡**：有 → 填槽；无 → 走 Next-Step Protocol（D1–D4 → 五槽 → 六行 gap 块 → 记 GAP）
7. **标级记元**：✅/🟡/⚪ ＋ 查于日期 ＋ 条文号；取不到 → 三动作照给＋自查入口
