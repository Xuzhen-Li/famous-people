# Person-type strategies / 人物类型策略

This registry is the first routing table for `/famous-bio`. Pick a strategy by person type, then pick depth by the 0–6 angles. Read [Privacy](../profile/PRIVACY.md) before any search.

本注册表是 `/famous-bio` 的第一层路由。先按人物类型选策略，再按 0–6 角度选深度。任何检索前先读[隐私与中立](../profile/PRIVACY.md)。

## Dual-axis routing / 双维路由

**Axis 1 — strategy (playbook).** Person type decides where to look, what to trust, which traps to avoid, and which scripts and templates to use. One person can hold several roles; write only the roles that public sources support.

**第一维：按人物类型选策略（Strategy / Playbook）。** 人物类型决定去哪找、信什么、防什么坑、用哪套脚本和模板。同一个人可以同时有几种身份；只写公开来源能支持的那几种。

**Axis 2 — angles 0–6.** After the strategy is chosen, the user still chooses a side or a full weave:

**第二维：按 0–6 调研角度选侧面或全面串联。** 策略选定之后，仍由用户选择侧面或全面串联：

| Choice / 选择 | Question / 问题 |
|---|---|
| 0 Overview / 全面了解 | Which events, works and relations explain this person's change? / 哪些经历、作品和关系最能解释这个人的变化？ |
| 1 Public life / 社会角色与公众评价 | What public affairs did they join, and how do groups see them? / 参与过什么公共事务？不同群体怎么看？ |
| 2 Career and work / 事业与作品 | What did they make, and which decisions were theirs? / 做了什么？其中哪些决定是他自己做的？ |
| 3 Scholarship / 科研与学术 | What problem did they change, and how did peers test it? / 解决了什么问题？同行怎样检验？ |
| 4 Offstage / 私下的一面 | What do public interviews, self-accounts and named recollections show? / 公开访谈、自述和具名回忆里能看到什么？ |
| 5 Collaborations / 合作与交往 | With whom did they work, and how was the work divided? / 和谁共事？如何分工、互相影响？ |
| 6 Turning points / 成长与转折 | Which experiences changed later choices? / 哪些经历改变了后来的选择？ |

General portraits follow [Person portrait](../profile/PERSON.md). A full researcher archive follows the researcher pack below. Biology longreads follow [the longread workflow](../references/longread.md).

通用人物画像按[多角度人物调研](../profile/PERSON.md)。完整研究者档案走下面的科研工作者策略包。生物学名人长文按[长文流程](../references/longread.md)。

## Wide search, then graded filing / 广域找全、分级入档

In the mining stage, chase public leads across databases, name variants, institutions, works, credits and official pages. Absence from the first source is unknown. In the filing stage, keep an item only when evidence grade and attribution meet the bar. List pending and excluded items separately. A lead is not a confirmed fact, and an unverified guess stays out of the profile.

线索阶段跨源尽量找全：数据库、姓名异写、历任机构、作品、署名和官方页都要查。第一源没检到，写成未知。入档阶段按证据层级与归属核验过滤。待定项与排除项分列。线索不等于已确认事实；未验证猜测不进档案。零漏查，也不混入未验证猜测。

## Standard four-piece pack / 策略包标准四件套

Every complete person-type pack has four parts:

每个人物策略包都有四件：

1. **Sources and namesake disambiguation / 来源与同名消歧** — where to look, and how to keep two people with the same name apart.
2. **Evidence grades and red lines / 证据分级与防坑红线** — what may enter the file, and what stays a lead or is excluded.
3. **Workflow and scripts / 流程与自动化脚本** — the steps and the tools that run them.
4. **Templates and public demos / 模板与公开示范** — blank forms and finished public examples.

## Registry / 注册表

### Researcher / 科研工作者 — first complete pack / 首个完备标杆策略包

Use this pack for a researcher, a full 0–17 profile, advisor selection, or a research-fit request. Angle 3 alone can stay on the relevant workflow steps.

研究者、完整 0–17 节档案、选导师或课题匹配时用本包。只问角度 3 时，按需取流程中的相关步骤。

| Piece / 件 | Path / 路径 |
|---|---|
| Workflow / 流程 | [Researcher workflow](../profile/WORKFLOW.md) |
| Papers and fit / 论文与选题 | [Research fit](../profile/RESEARCH_FIT.md) |
| Sources / 来源清单 | [Source checklist](../profile/SOURCES.md) |
| Scripts / 脚本 | `../profile/scripts/` |
| Templates / 模板 | `../profile/templates/` ([paper archive EN](../profile/templates/paper-archive.en.md) / [论文库中文](../profile/templates/paper-archive.zh.md); [evidence matrix EN](../profile/templates/evidence-matrix.en.md) / [逐图核验中文](../profile/templates/evidence-matrix.zh.md); [proposal brief EN](../profile/templates/research-proposal-brief.en.md) / [课题简报中文](../profile/templates/research-proposal-brief.zh.md)) |
| Public demo / 公开示范 | [Doudna example](../examples/doudna/README.md) |
| Public demo / 公开示范 | [Cheng Liang / 程亮 example](../examples/cheng-liang/README.md) |

Research templates in `profile/templates/`: paper archive `paper-archive.{en,zh}.md`, figure-level evidence `evidence-matrix.{en,zh}.md`, and proposal / interview brief `research-proposal-brief.{en,zh}.md`. Only a full 0–17 researcher profile uses `check_profile.py`.

科研模板在 `profile/templates/`：论文库 `paper-archive.{en,zh}.md`、逐图核验 `evidence-matrix.{en,zh}.md`、课题与面谈简报 `research-proposal-brief.{en,zh}.md`。仅完整 0–17 节研究者档案使用 `check_profile.py`。

### Cross-cutting modules / 跨人物横切模块

These apply to every person type.

所有人物类型共用。

- [Social matching / 社交媒体匹配](SOCIAL_MATCHING.md) — public entrances, A/B/C ownership grades, and sign-in walls.
- [Privacy / 隐私与中立](../profile/PRIVACY.md) — what may be collected, and what stays out.

### Expansion slots / 待实战沉淀的人物类型扩展位

Until a dedicated pack exists, these types use [Person portrait](../profile/PERSON.md) + [Social matching](SOCIAL_MATCHING.md) + [Privacy](../profile/PRIVACY.md). Each later pack will be filled from a public demo of that type.

在专属策略包补齐之前，这些类型先走 [人物画像](../profile/PERSON.md) + [社交媒体匹配](SOCIAL_MATCHING.md) + [隐私与中立](../profile/PRIVACY.md)。后续随对应人物公开 demo 逐步补齐专属策略包。

| Type / 类型 | Look first / 先看 | Main trap / 核心防坑 |
|---|---|---|
| Creators, writers, directors, artists / 创作者、作家、导演、艺术家 | Official site, publisher or studio page, book jacket, film credits, exhibition catalogue, project page | A work credit names a role. A fan account or clip channel is not the person. Separate the person's contribution from the institution's. / 作品署名证明的是角色。粉丝号或切片号不是本人。把个人贡献与机构成绩分开。 |
| Founders and business figures / 企业家、商业人物 | Company or institution site, filings that name the person, official news, annual reports | A company account is not the person's private account. Do not turn a company report into a character sketch. / 公司账号不是本人私人账号。不要把公司报告写成人物素描。 |
| Public and historical figures, including the deceased / 公共与历史人物（含已故人物） | Archives, institution pages, published speeches, named press, dated biographies | A memorial page, quote account or later impersonation is a namesake. Do not treat a historical namesake as the same person. / 纪念页、语录号或后来的仿冒号按同名处理。不把历史同名者当成同一个人。 |
| Living people with a thin public record / 低曝光在世普通人 | The work, event or account the user already identified | Stay with that entrance. Do not expand the search to unrelated accounts or people around them. If nothing official ties an account, write unknown and stop. / 围绕用户已经指出的入口。不把搜索扩到无关账号或身边的人。没有官方对应时，写未知并停止。 |
