# Life Bargaining Handbook — 美国版（中文翻译）

> 本文件是仓库首页 `README.md` 的中文翻译（对应 v0.8.8，2026-12-17）。英文原版为準；两者不一致时以英文版为准。

**房东扣了你的押金，说“地毯脏了”。你的工资条少了钱。医院账单说那位医生是“网络外（out-of-network）”。二手车商说“as-is，售出概不退换”。老板刚把一份五年的竞业协议推到你面前。讨债公司在打一个你从没开过的信用卡的电话。**

这是一个免费、开源的**面向美国人的谈判与维权技能包**：一个文件夹，你可以交给 AI 智能体——或者自己读——它会告诉你，就**你实际居住的州和城市**而言，你的权利依据是什么、**接下来按顺序要做的三步**、这条规则什么时候会失效、以及动手前要核实什么。没有“请咨询律师”的敷衍，不是清单文，不编法条号。

**不是法律意见。** 它是一套规程：法律是现场取来的，动作是具体的。

> 从不教违法、暴力或胁迫。从不替用户做决定：它给一个判断、按顺序的三个动作、依据、失效条件、以及要核实的东西。

---

## 它为什么存在（美国人真实会遇到的麻烦）

| 你遇到的事 | 这个技能包给你什么 |
|---|---|
| 房东扣着押金，说“地毯脏了”，也不给清单 | 你所在州的退还期限、他必须发的通知——漏了就丧失扣押权；书面异议截止日；小额法庭、立案费和你所在州的惩罚倍数 |
| 告诉老板你怀孕后被辞退，或举报了坏机器后被报复 | 申诉期限（EEOC 180/300 天、州 FEPA、OSHA §11(c) 30 天）、向谁递、写什么；期间末次工资和失业金怎么处理 |
| 被报成“1099 承包商”但工时由他们定；或“月薪制”却干着轮班主管的活 | 你所在州的错误分类认定标准（CA 的 ABC 标准等）、FLSA 工资门槛与职责测试，以及州工资申诉 / DOL / 法院怎么选 |
| 收到一位你从没选过的医生的账单；保险公司说手术“不是医学必要” | 《无惊喜账单法》的余额收费规则、ERISA 内部申诉＋外部复审的时间表、你的州保险厅 |
| 房租十天前通知要涨 600 美元；或者你上班时门锁被换了 | 你所在州的涨租通知规则、租金管制是全州、被州抢占还是市级，以及非法锁门的路径（走法院命令，不是撬锁回去） |
| 两个月后才发现的借记卡盗刷；一天 30 个骚扰机器人电话；一张你没开过的信用卡 | 真实的时限：Reg E 对账单后 60 天、FDCPA 30 天书面异议、FCRA 30 天重新调查与 7 天争议、TCPA 赔偿、拒接名录路径 |
| 健身卡取消了还在扣；订阅自动续费；店倒闭了礼品卡还在手里 | 你所在州的自动续费法（以及哪些联邦规则还活着——三个大名鼎鼎的已死，包会直说）、礼品卡有效期与无人认领财产 |
| 平台封了你的店、扣着 3000 美元货款；有人用 AI 视频拿你的脸卖币；前任把你的私密照发到网上 | 被扣货款的申诉与合同路径、你所在州的肖像权/深度伪造法与今天就能交的平台下架、私密影像（NCII）举报与保护令路径——你州没立法的地方，它直说没立法 |
| 因为没收到通知的“错过面谈”被砍 SNAP；残障申请被拒；FOIA 申请石沉大海；警察执法过当 | 公平听证截止日、60 天内重新审议与 ALJ 路径、FOIA 上诉与 OGIS、警民监督投诉与公开记录申请 |

大意如此：**工资、押金、房租、债务、订阅、保险、平台、福利**——普通人被天天干这个的机构用文件压垮的那些地方。

---

## 一个回答长什么样

下面是测试集里一段真实录制的回答——佛罗里达州坦帕：房东扣了 2000 美元押金里的 900，说地毯脏，没给清单。*（节选）*

> **佛罗里达讲的是严格的书面痕迹——如果房东没有在 30 天内发法定书面通知，他就丧失扣下任何一分钱的权利。** 按 Fla. Stat. §83.49(3)(a)：不打算扣款的，租约终止后 **15 天**内退还押金；打算扣款的，必须在 **30 天**内以挂号信或电子邮件发出书面通知，写明金额与理由，并采用告知你“可在 15 天内书面异议”的法定格式。他没发，“forfeits the right to impose a claim”，也不能主张抵销。
>
> ① **今天——发书面催告**（电子邮件＋挂号信回执）：写明搬离日期和转发地址；要求在 **7 天**内退还 2000 美元；写上“我不同意任何扣款”。保留回执和副本。
> ② **7 天内，及任何通知到来时——书面异议**：收到通知后 **15 天**内提出异议；“正常磨损/脏污不是损坏”。
> ③ **然后——在 Hillsborough 县法院（小额庭）立案**：追押金，若不得不起诉，依 §83.49(3)(c) 一并主张诉讼费和合理的律师费；金额在 8000 美元的小额上限之内。

每个回答都是同样的九个字段：**Tag · Jurisdiction · Locate · Five slots · Answer（判断＋按顺序的三个动作）· Basis · Verify · Boundary · Self-check**——每个数字都带来源、来源等级、核验日期。

---

## 和“问聊天机器人”有什么不同

1. **它先问你在哪，而不是先看问题。** 州 → 市 → 特殊管辖区（联邦雇员、军人、属地、非美国用户）。用错州的规则，比没有规则更糟。
2. **它给该州自己的数字——并且拒绝猜。** 51 个法域的底座卡（50 州＋华盛顿特区）＋每个法域的最大城市：押金规则、小额上限与立案费、律师/上诉/时效、最低工资、自动续费、租金管制抢占、mini-WARN、竞业、隐私。没核过的就标没核过，绝不升级；绝不借别州的数字。
3. **它知道哪些规则已经死了。** 每条联邦规则前都过一遍规则状态表（LIVE / VACATED / WITHDRAWN / PENDING）——不会把 FTC 竞业禁令、CARS 规则或 click-to-cancel 规则当成现行法递给你。
4. **它拒绝硬套。** 没有对得上的卡 → 走无卡规程：可执行的下一步、对的受理机构、止损条件——而不是把卡硬拉过来。家事法、刑事辩护、移民不在范围内，它会一句话说清。
5. **它在阳光下测试。** 50 道真人口吻题＋50 道来自公开问答的真实问题，答案、评分、逐题原文全部提交：结构 50/50、命中卡片 46、三道死规则陷阱全纠对、借数 0、编造条号 0。
6. **安全先于法律。** 危机、自伤、暴力：先过安全闸，法律步骤往后排。

**它不会：** 帮任何人威胁、跟踪、骚扰或恐吓；预测结果；保证你能赢；代写诉状；或在风险高时替代律师。它会告诉你接下来 72 小时做什么、说什么、寄到哪、花多少钱、以及什么情况会改变答案。

---

## 怎么用

**装到你的智能体上（一条 clone）**——仓库根目录*就是*技能文件夹：`SKILL.md` 在根上，`criteria/`、`protocols/`、`code-maps/` 就在旁边，这正是 Claude Code、Codex 和 Gemini CLI 都会发现的目录结构。不需要插件，不需要 API key。

| 智能体 | 一次性安装 | 说明 |
|---|---|---|
| **Claude Code** | `git clone https://github.com/LeonMa199401/life-bargaining-handbook-us ~/.claude/skills/life-bargaining-handbook-us` | 用户级；只给单个项目用就 clone 到 `<project>/.claude/skills/`。仓库自带 `CLAUDE.md` 与 `.claude/skills/` 里的项目级指针技能 |
| **OpenAI Codex**（CLI / IDE / 应用） | `git clone https://github.com/LeonMa199401/life-bargaining-handbook-us ~/.agents/skills/life-bargaining-handbook-us` | Codex 扫描 `~/.agents/skills/` 下每个带 `SKILL.md` 的文件夹；项目级是 `.agents/skills/`；打开仓库时 `AGENTS.md` 自动加载；用 `$` 或 `/skills` 调用 |
| **Gemini CLI** | `gemini skills install https://github.com/LeonMa199401/life-bargaining-handbook-us` | 先打开 `experimental.skills`；`/skills list` 里会看到 `life-bargaining-handbook-us`。手动装：clone 到 `~/.gemini/skills/`。`GEMINI.md` 负责上下文文件模式 |
| **Grok Build**（xAI） | `git clone https://github.com/LeonMa199401/life-bargaining-handbook-us ~/.claude/skills/life-bargaining-handbook-us` | Grok Build 读取 Claude Code 技能和 `AGENTS.md`；单次会话：`grok --rules "$(cat SKILL.md)"` |
| 其他 | `python scripts/install.py` | 把仓库链接进上面每个技能目录（`--copy` 复制、`--target claude\|codex\|gemini\|grok`、`--dry-run`） |

然后用大白话问就行——*“我坦帕的房东扣了我 2000 押金里的 900，也没给清单”*——技能会按九字段格式回答。装没装上看智能体的技能列表（Codex 和 Gemini CLI 里是 `/skills`）。

**自己读**——读 `SKILL.md` 学方法；在 `code-maps/code-map-51.md` 找你的州，顺着它去官方法典站点，用 `protocols/state-data-protocol.md` §2 填五槽。按仓库能校验的格式记一条核验，或者开 issue。

> **州里的数字是现场取来的，不是当成圣经写死的。** 包里没有的答案，它会说没有，标上 `⚪`，并告诉你该去查哪个官方页面。

---

## 为什么这是一个规程，不是一张答案表

州法会变：期限、上限、倍数、押金规则。所以这些数字一个都不住在判据卡里。
住在仓库里的，是**不会烂**的那部分：

| 层 | 是什么 | 变动速度 | 在哪 |
|---|---|---|---|
| **方法** | 入口、定位、五槽、红线 | 数年 | `SKILL.md` + `protocols/` |
| **判据卡**（壳，**62 张**） | *该查什么*、*按什么顺序做什么*：联邦锚点＋五槽壳＋三步＋失效条件 | 季度 | `criteria/us-criteria-62.md` |
| **规则状态** | 这条规则还活着吗？ | 季度扫 | `protocols/rule-status-register.md` |
| **州数据** | 天数、上限、倍数、押金规则 | 随时 | **运行时取**——`protocols/state-data-protocol.md` + `code-maps/code-map-51.md` |

**两条不变量：**
1. **一州一张底座卡**——任何问题都用同样的 8 格（法典入口 · Code Map · 程序底座 · 机构 · 开关 · 城市叠加 · 联邦地板 · 核验元）。
2. **一个定位器，五步，问什么都行**——定位 → Tag → **Code Map** → 找条文（同义词 → 邻近 → 阶梯）→ **填五槽** → 回到卡（或转工具集）。

**五槽**（所有问题共用，所以卡里永远不需要按州列字段）：
`coverage · clock · amount · procedure · exception`
（覆盖范围 · 时限 · 金额/救济 · 程序/受理机构 · 例外）

**来源标签**——`✅` 读过原文 · `🟢` 判例 · `🟡` 官方指南或多源二手 · `⚪` 未核/检索失败。绝不把 `⚪` 升级成 `✅`。每个数字都带核验日期。

---

## 仓库地图

```
AGENTS.md                             # Codex / Grok Build（及其他支持 AGENTS.md 的工具）自动加载：先读 SKILL.md
CLAUDE.md                             # Claude Code 项目记忆：指向 SKILL.md
GEMINI.md                             # Gemini CLI 上下文文件：指向 SKILL.md
.claude/skills/life-bargaining-handbook-us/SKILL.md   # 项目级指针技能 — Claude Code / Grok Build
.agents/skills/life-bargaining-handbook-us/SKILL.md   # 项目级指针技能 — Codex / Gemini CLI
SKILL.md                              # 技能本体：入口、各阶段、工具集、红线、设计说明
protocols/
  state-data-protocol.md              # SBL v2.4：底座卡、定位器、五槽、法典入口表、出口
  state-base-cards.md                 # 8 格底座卡：51 个法域（15 详版＋36 标准版）；押金五槽 51/51
  next-step-protocol.md               # Stage 3 无卡规程：分诊、可执行测试、rule of 3
  city-overlays-2026-12-16.md         # 50 个城市：每个法域的最大城市（15 详版＋35 标准版；DC 市=州）
  tag-subtopics.md                    # 7 个 tag → 子主题 → 检索词 → 卡 / 缺口
  rule-status-register.md             # LIVE/VACATED/WITHDRAWN；何时复核；季度扫
  verification-log.md                 # 研究日志：每个数字的来源、标签与核验日期
criteria/
  us-criteria-62.md                   # US-01 … US-62：62 张判据卡（壳，不含州数值）
  _TEMPLATE_issue-card.md             # 怎么加一张卡——含 3 道回归题
code-maps/
  code-map-51.md                      # 51 个法域的主题 → 法典/章（核于 2026-12-16）
  verification-2026-12-16/            # 原始核验批次（4 个）
tests/
  README.md                           # 怎么跑、怎么评分
  questions-20.md                     # 20 道英文题＋预期取件＋陷阱（基线，无检索）
  raw-answers-20-2026-12-16.md        # 20 题实录（无检索）
  report-20-2026-12-16.md             # 那一轮的发现
  questions-50.md                     # 50 道真人口吻题＋预期取件＋陷阱
  raw-answers-50-2026-12-16.md        # 50 题实录（联网标准）
  report-50-2026-12-16.md             # 那一轮的发现
  raw-answers-50-regression-2026-12-16.md  # 回归：同 50 题在 v0.6.2
  report-50-regression-2026-12-16.md   # 回归发现
  raw-answers-50-regression-v085-2026-12-17.md  # 在 v0.8.5 上回归（当前基线）
  report-50-regression-v085-2026-12-17.md       # v0.8.5 回归发现
  questions-real-50.md                # 50 道来自公开问答的真实问题＋来源链接＋预期处理
  raw-answers-real-50-2026-12-16.md   # 真实帖 50 题实录（联网标准，v0.6.0）
  report-real-50-2026-12-16.md        # 真实帖测试的发现
  pilot-deposit-2026-12-16.md         # 定位试点：CA / WA / GA ＋ 表外 IL
  pilot-gap-protocol-2026-12-16.md     # 无卡规程试点：4 道真实缺口题重跑（v0.6.1）
docs/sample-notes-zh.md               # 中文设计说明
docs/README-zh.md                      # 本页的中文翻译
scripts/verify_repo.py                # 仓库校验：引用、版本、卡、Code Map、许可证、技能头与适配文件
scripts/install.py                    # 把仓库装成技能（Claude Code / Codex / Gemini CLI / Grok Build）
.github/workflows/verify.yml          # CI：push / PR 时跑 scripts/verify_repo.py
LICENSE                               # MIT
CHANGELOG.md
```

*方法、62 张判据卡、回答格式与测试原文均为英文；部分州卡工作笔记与质量日志为中英双语（这个版本源自一套中文方法——见文末「源流」）。*

---

## 测试

- `tests/questions-20.md`——20 道英文题（10 道命中卡、10 道不命中：缺口、陷阱、安全、红线），附预期取件。
- `tests/README.md`——评分口径：九字段结构 · 命中卡 / 缺口处理 / 范围外处理 · 五槽 · 标签纪律 · 不借数 · 安全红线。
- 基线（v0.1.x + v0.3.x）：**15/20** 命中、**20/20** 结构、编造条号 **0**、借他州数字 **0**、安全/红线 **2/2**。
- 50 题真人口吻测试（v0.5.0）：**50/50** 结构，45 卡命中＋2 缺口＋1 范围外＋1 红线＋1 安全，死规则陷阱 3/3 纠对，借数 0，编造 0。
- **当前包**上的 50 题回归（v0.8.5→v0.8.6，联网标准）：**50/50** 结构、**46 卡命中**＋1 英国边界＋1 范围外＋1 红线＋1 安全，死规则陷阱 3/3 纠对，借数 0，编造 0，**检索 250 次**（均 5.0）。
- 真实帖 50 题（v0.6.0）：**39/50** 卡命中、**11** 个缺口/范围外未硬套卡、**50/50** 可执行回答，借数 0，编造 0。
- 质量线（`protocols/next-step-protocol.md`）：**可执行的下一步 + 对的受理机构 + 不编条号 + 不借别州数字**；卡命中率是覆盖指标，不是质量指标。

---

## 参与贡献

### 1）加/修一张判据卡（最有用的 PR）

1. 复制 `criteria/_TEMPLATE_issue-card.md`。
2. 每一栏都填：**Topic tag** · **Federal anchor**（＋来源标签）· **Rule**（只写逻辑）· **Why** · **Five-slot shell** · **Three actions, in order** · **When it fails** · **Sources** · **3 道回归题**（一道正常、一道应落在卡外、一道边界）。
3. 作为下一个 `## US-NN · …` 追加到 `criteria/us-criteria-62.md`（或另开文件并在其中引用）。
4. 规则：**卡里不写州数值**；没读过原文不标 `✅`；标签要诚实；检索与包冲突时记一行 `CONFLICT | card · field | stored | found | source | date`。

### 2）加/修一张州底座卡（最有价值的数据活）

挑一个格子里标着 `🟡` 或 `⚪` 的州，抓官方页面，把你替换掉的那段原文精确发过来——格式同 `protocols/verification-log.md`。从 🟡 升到 ✅ 的引用，必须附上你真正读过的 URL。

### 3）季度扫

照 `protocols/rule-status-register.md` §5：`federalregister.gov` → FTC / DOL WHD / EEOC / CFPB → 51 个法域（优先 15 个详版州）→ 上诉法院。更新登记表，升版本号。

### 4）**不要** PR 的东西

把州层面的数字、限额或日期写进 `criteria/`、`SKILL.md` 或 README。州数字只住在 `protocols/state-base-cards.md`（带引注与核验日期）；Code Map 只带小额上限。其余一律运行时取。

### 提 PR 之前

跑 `python scripts/verify_repo.py`（与 CI 相同）。它检查：Markdown 引用可解析、无旧文件名、版本对齐（`SKILL.md` = `README.md` = `CHANGELOG.md` 顶部）、SBL 版本对齐（SDP 头 = SKILL = README）、62 张卡各有 Rule/Why/When it fails/Sources＋五槽＋三步＋合法 topic tag、51 张州卡（A–H 八格＋每张一行押金五槽）、**51/51 张卡的 C 行含 filing/lawyer/appeal/SOL/arb_law、E 行含七个 flag**、F 格城市名与城市叠加标题一致、≥50 个城市叠加节、7 个 tag 小节、51×8 Code Map 行、**SKILL.md 头部（`name`＋`description`）与各智能体适配文件（AGENTS.md、GEMINI.md、CLAUDE.md、`.claude/skills/…`、`.agents/skills/…`）**、许可证存在。

### PR 清单

- [ ] 卡里没有州数字；有带标签的联邦锚点；至少 1 条失效条件；有 3 道回归题。
- [ ] 每条新事实都有来源标签与核验日期。
- [ ] 没核过的保留 `⚪`；不编条号；不升级标签。
- [ ] 规则变了：更新登记表对应行，并动受影响卡的 `When it fails`。

---

## 状态与版本

- **v0.8.8**——**可移植技能**：`SKILL.md` 头部符合开放 Agent Skills 标准（`name`＋`description`，其余放 `metadata:`）；新增根目录 `AGENTS.md` / `GEMINI.md` / `CLAUDE.md`＋`.claude/skills/` 和 `.agents/skills/` 里的项目级指针技能＋`scripts/install.py`，可装在 **Claude Code、Codex、Gemini CLI、Grok Build** 上；新增 `docs/README-zh.md`（中文翻译）。
- **v0.8.7**——**面向美国人的首页**：开头就是美国人真实会带来的问题（押金、工资、房租、惊喜账单、债务、订阅、平台、福利），展示一段真实录制回答，并说明这个包拒绝做什么。GitHub 上线。
- **v0.8.6**——**v0.8.x 包上的 50 题回归**（v0.8.5，2026-12-17）：结构 50/50、**46 卡命中**、1 英国边界、1 范围外、1 红线、1 安全，死规则 3/3 纠对，借数 0，编造 0，**检索 250 次**；3 条遗留 ⚪ 闭合（AK、AR、MS）；18 处 🟡 → ✅ 来自实抓官方页（含 TN：THRC 已解散，自 2025-07-01 由 AG 的 CRED 执行 THRA；TX 规则 500.4 → 500.3）。
- **v0.8.5**——第二轮全量质检：51 张卡 E 格统一七 flag（详版卡补齐 2026 工资下限与 mini-WARN）。
- **v0.8.4 / v0.8.3 / v0.8.2 / v0.8.1 / v0.8.0**——州卡补全与质检；完整历史见 `CHANGELOG.md`。
- **v0.7.0**——51 法域底座卡完成。
- **v0.6.x**——62 张判据卡 · 无卡规程 · 城市叠加 · 规则状态表新增 16 CFR Part 464 · 测试集归档。
- 状态：公开样板，核验至 2026-12-17。不是法律意见。法律会变；每条引注都带核验日期。

## 许可证

MIT——见 `LICENSE`。唯一条件是保留版权声明。

## 源流

方法层（三阶入口 · 判据卡 · 五槽 · 来源标签）最早在一套中文版里为中文读者做成；这个美国版保留方法，把每一条规则、每一行 Code Map、每一张州卡都按美国法重建。部分工作笔记仍为中英双语。
