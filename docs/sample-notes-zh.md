# 人生博弈斗争手册 · 美国版（v0.8.10）— 中文说明

> 不是翻译，是「同一套方法、换一套法源」＋「联网标准」。
> 更新：2026-12-17 ｜ 规模：62 条判据壳 ＋ 51 法域底座卡（15 人口州详版＋36 标准版；押金五槽样例 51/51；最大城市叠加层 50 城）＋ 51 法域 Code Map ＋ 规则状态表 ＋ 无卡路径规程

---

## 文件分工

| 文件 | 是什么 |
|---|---|
| `SKILL.md` | 主文件：Stage −1 法域定位 → 三阶入口 → 九字段输出格式 → 62 卡索引 → 州底座与定位 → 规则状态表 → 工具层 → 红线 |
| `criteria/us-criteria-62.md` | 62 条判据全文：Rule → Why → Five slots shell（5 槽）→ Three actions, in order（3 步）→ When it fails → Sources；**卡内不写州数值** |
| `criteria/_TEMPLATE_issue-card.md` | 新卡模板（含 3 道回归题与提交前自检） |
| `protocols/state-data-protocol.md` | **SBL v2.4**：一州一张底座卡（8 格 A–H）· 通用定位算法（Tag → Code Map → 条文 → 五槽）· 五槽定义 · 51 法域入口表 · 四个出口（取不到 / 冲突 / 无检索 / 缓存） |
| `protocols/state-base-cards.md` | **51 法域底座卡**：15 个人口州详版（CA/TX/FL/NY/PA/IL/OH/GA/NC/MI/NJ/VA/WA/AZ/TN；6 州附押金五槽样例）＋ 其余 36 法域标准版（8 格满；**押金五槽 51/51、C 列含 SOL/arb_law、E 列阴性项均已补核**）；15 张详版卡的 C 列已于 v0.8.2 补齐到同一颗粒度；核于 2026-12-16 |
| `protocols/city-overlays-2026-12-16.md` | **50 城**叠加条例（F 格）：15 人口州最大城市 ＋ 35 个标准版法域最大城市（DC 市=州，不另设） |
| `protocols/tag-subtopics.md` | 7 个 Tag → 子主题 → 检索词 → 卡 ID / gap |
| `protocols/next-step-protocol.md` | **Stage 3 无卡路径**：范围外分流 → D1–D4 分诊 → 可执行测试 → 五槽照填 → 六行 gap 块 → 停止规则 → rule of 3 反立卡膨胀 |
| `protocols/rule-status-register.md` | **规则状态表**：LIVE／VACATED／WITHDRAWN／PENDING／SUNSET；触发复核；季度扫 |
| `protocols/verification-log.md` | 首批 15 条判据逐条数字出处（中文）；2025–2026 规则变动清单 |
| `code-maps/code-map-51.md` | 51 法域 × 主题 → 法典/章（v1.2，全核于 2026-12-16）；原始核验在 `verification-2026-12-16/` |
| `tests/` | 20 题基线（无检索）· 50 题口吻（联网）· 50 题回归（v0.6.2；v0.8.5 基线 2026-12-17）· 50 条真实帖（联网）· 押金试点 · 无卡规程试点；逐题原文与报告 |

---

## 四个不变式

| 不变式 | 是什么 | 落在哪 |
|---|---|---|
| **一州一底座** | 每州一张卡、固定 8 格（法源入口 / **Code Map** / 程序底座 / 机构 / 开关 / 城市叠加 / 联邦地板 / 核验元）；答十个问题只用一张 | `protocols/state-base-cards.md`（51 法域）、`protocols/state-data-protocol.md` §1 |
| **一题一算法** | 定位 → Tag（7 个）→ Code Map → 章内定位（同义词·邻接条·阶梯）→ 填五槽 | `protocols/state-data-protocol.md` §2 |
| **五槽** | 所有问题共用：coverage · clock · amount · procedure · exception；判据壳就是这五槽 ＋ 三步动作 | `protocols/state-data-protocol.md` §3 |
| **无卡也是规程** | 没命中判据 → 不硬套、不自由发挥：D1–D4 分诊 → 五槽 → 六行 gap 块 → 可执行下一步；同形态 ≥3 次才考虑立卡 | `protocols/next-step-protocol.md` |

**数值规则**：州数值不进判据卡、不进 SKILL；存在底座卡里的只是「带日期、带州名的已验证样例」，其他州/其他日期以运行时检索为准；取不到 → ⚪ ＋ 三步动作照给 ＋ Code Map 入口自查，**绝不借他州数字**。

---

## 三个最硬的发现（说明为什么不能翻译）

1. **中国最热的「被裁拿 N」在美国不存在**——at-will 默认；US-01 反过来写：先查四个例外（歧视/报复、书面承诺、just-cause、WARN），查不到就追「不管怎样都欠你的钱」。
2. **两条规则死了，网上还在传它们活**——FTC click-to-cancel（2025-07-08 被第八巡回撤销）、FTC 竞业禁令（2024-08 撤销、2026-02-12 从 CFR 移除）。→ 所以必须有 `protocols/rule-status-register.md`。
3. **命门在期限和程序**——EEOC 180/300 天、FCRA 30 天、FDCPA 30 天、FLSA 2/3 年、押金州差异、WARN 60 天、强制仲裁的四个例外。

---

## 测试与当前判断

- **20 题基线**（无检索）：结构 20/20，命中 15，编造条号 0。
- **50 题口吻**（联网）：50/50 结构；45 卡命中 + 2 缺口 + 1 范围外 + 1 红线 + 1 安全；死规则陷阱 3/3。
- **50 条真实帖**（Law/Workplace/Money StackExchange）：50/50 结构；39 卡命中 + 11 缺口/范围外；可执行答案 50/50；借州 0、编造 0。
- **无卡规程试点**：4 道真实 gap 题重跑 → 4/4 六行块、4/4 五槽、4/4 可执行测试。
- 结论：**命中率是覆盖指标，不是质量指标**；质量线 = 可执行下一步 + 对的 forum + 不编条号 + 不借州数。

---

## 下一步

1. 季度扫（`protocols/rule-status-register.md` §5）：联邦公报 → 机构 → 51 法域（优先 15 人口州）立法/AG → 上诉法院。
2. 缺口池（`protocols/tag-subtopics.md` 标 `gap` 的子主题）：同形态被真实问题撞上 ≥3 次 → 按 rule of 3 评估立卡；优先给已有卡的 When it fails 打一行补丁。
3. 押金五槽、SOL/arb_law、C 列程序项、E 列七项 flag（含 2026 工资下限与 mini-WARN）与 50 城叠加层均已补齐，4 处官方口径冲突已裁定；两版卡已无未核 ⚪ 字段值。2026-12-17 已在 v0.8.5 上重跑 50 题回归（46 卡命中、250 次检索）；下一步：季度扫、配置 GitHub remote、剩余 🟡 待官方站可直取时升级。
