# From papers to a project / 从论文到课题

Use the parts the user asked for. Reuse the dated sources in an existing profile. For a standalone answer, cite opened sources inline with dates or use a local source key. [Privacy](PRIVACY.md) applies throughout. Keep the user's own planning constraints out of the public record and search queries. Do not copy private correspondence into notes or examples.

只做问到的部分。先看用户指定的工作区和已有档案，核对对象、资料日期、已解决的问题和最近一次要求。已有来源编号沿用；独立交付时给出可追溯的链接或 DOI、读到的内容与查阅日期。遵守[隐私边界](PRIVACY.md)：只用公开材料研究人物。用户给的任务条件只用于方案取舍，不进人物档案或外部检索，不摘录私聊。

**Wide search, then graded filing.** In discovery, chase every public lead across databases, name variants, successive institutions, co-author lists, preprints, conference abstracts and public reports. In filing, keep a work only when evidence and attribution meet the bar; list pending and excluded items separately. Do not treat a lead as a confirmed paper, and do not drop a lead because the first database missed it.

**广域找全、分级入档。** 挖掘阶段尽量跨库、跨姓名异写、跨历任机构、沿合作者回溯，并查预印本、会议摘要和公开报告。入档阶段按证据与归属级别过滤：确认项、待定项、排除项分列。线索不等于已确认论文；第一库没检到，不等于没有这篇。

## 1. Which papers belong here? / 「所有文章」查到了多少

Separate records retrieved, distinct works attributed to the researcher and papers actually read. Keep a reviewable inventory for exhaustive requests. The most cited list is a starting point, never the denominator. After discovery, archive key papers under the original title and classify every related name into one of three collaboration tiers.

分别报告检得记录、去重后归属到该研究者的作品、以及实际读过的论文。要求查全时交付可核对清单。被引最高的列表只是起点，不能当分母。找全之后，关键论文按原题归档，并把相关人名按合作三档分开写。

- 从 [WORKFLOW 第 1、3 步](WORKFLOW.md) 开始。将 `openalex/works.jsonl` 与独立来源交叉核查：本人履历、机构书目、领域索引、Crossref、PubMed 或学科库、预印本服务器、会议摘要、公开报告与基金结题页。用姓名异写、历任机构、合作者名单和已确认论文找漏项；换单位时按论文署名核对。公开主页、报告或账号线索只作入口，账号归属按 [Social matching](../strategies/SOCIAL_MATCHING.md) 分级，同名不够。同名存疑单列，不计入确认数。
- 记录检索日期、来源、检索式或作者 ID、年份、文献类型及截断或访问失败。保留原始记录。规范化 DOI 去重；无 DOI 时比对题名、作者、年份和刊源。预印本、会议摘要和期刊版核实对应后关联，保留版本日期；更正、撤稿通知与原文关联，综述与原创研究分列。
- 要求查全时交付可核对的逐篇清单，长清单可放在 `work/<slug>/PAPERS.md`。每条至少有题名、年份、类型、DOI 或稳定链接、归属依据、版本关系、阅读深度（书目／摘要／全文）和来源。分别报告检得记录、去重确认作品、待定、排除以及阅读覆盖。来源不足时写「截至某日，在这些来源中确认……」，列缺口，不把官网精选、搜索命中或数据库总数称为全集。

### Original-title archive / 原题论文库

File each key paper in a folder named with the original title. Replace only illegal path characters in the folder name; keep the original title on the notes page. Give every paper a `README` or `文件说明` that records the version, main text (publisher PDF, author manuscript or JATS), supplementary figures, supplementary tables, Source Data, correction or retraction notices, and a side-by-side of the original versus corrected figure when a figure changed. State what is missing. Separate the local file version from the citation wording used in notes.

关键论文用原始题名建目录。非法路径字符只在文件夹名里替换，原文题名留在说明页。每篇配 `README` 或 `文件说明`：写清版本、正文（出版社 PDF、作者稿或 JATS）、补图、补表、Source Data、更正或撤稿通知；图被改过时做原图与更正图对照。缺什么写缺失说明。分开写「本地版本」和「引用口径」：本地打开的是哪一版，笔记和清单按哪一版引用。JATS 或提取文本不等于带图 PDF。模板：[Paper archive template (EN)](templates/paper-archive.en.md) / [论文库归档模板（中文）](templates/paper-archive.zh.md)。

### Three collaboration tiers / 合作关系三档

Classify every related name before writing a relationship. Only published co-authorship may be written as collaboration on that paper. Topic overlap is for comparative reading. Methodological reference is for technique. Unpublished collaboration and unpublished progress stay `[待确认]` / `[TBD]`.

写关系之前先分档。只有已发表共同署名，才能写成「在该论文中合作过」。

| Tier / 档 | What it is / 是什么 | How to write it / 怎么写 |
|---|---|---|
| 1. Published co-authorship / 已发表共同署名 | Both names appear on the same published work, with a DOI or stable record | 「在该论文中合作过」，附题名、年份和出处 |
| 2. Topic overlap / 主题重叠 | Same question or system, no shared byline | 用于比较阅读，不写成合作 |
| 3. Methodological reference / 方法参照 | Shared assay, pipeline or analysis choice, no shared byline | 用于技术借鉴，不写成合作 |

未发表合作、口头约定、共同基金意向和未公开进展，一律标 `[待确认]` / `[TBD]`，不写进公开档案。共同出现在致谢、会议合影或同一机构，不够升到第 1 档。

## 2. What changed? / 论文之间怎样接起来

Trace changes in the scientific question. For each turning point, connect a specific comparison to the conclusion it supports and one alternative it leaves open. Attribute contributions from evidence, not author order. Keep four source layers apart, check key claims figure by figure, and treat public-data checks as limited.

按问题分线，沿时间追踪转折。选出发点、改变解释的工作和近期延续，兼查可能改变判断的独立研究、更正和相反结果。贡献按证据归属，不按作者排序。来源四层分开写；关键论点逐图核验；公开数据只做有限复核。

可以用一行讲清一篇：

> 原来有哪几种解释 → 在什么对象上比较了什么 → 直接观察到了什么 → 哪种解释变得不可信 → 下一篇解决了哪一部分？

写清材料、比较对象和证据边界。书目只能证实发表信息；只读到摘要不补图号、样本数或摘要没给的机制。通讯身份和贡献查原刊或贡献声明，不能由末位推断。区分训练期间、独立带组和合作工作；某位作者参与过，不代表现课题组具备当时的材料或平台。

### Four source layers / 来源四层

Label every sentence with its layer. Do not let a later layer overwrite an earlier one.

每句话先标来源层。后一层不能改写前一层已经测到或没测到的内容。

| Layer / 层 | What it can support / 能支持什么 | What it cannot support / 不能支持什么 |
|---|---|---|
| Original study / 原始研究 | What was measured directly, in which material, with which comparison | A mechanism the paper did not test |
| Review / 综述 | Background, named controversies, a map of who measured what | A new measurement, sample size or figure number |
| Personal study notes / 个人学习笔记 | The reader's own understanding and remaining questions | Independent evidence |
| Project discussion draft / 课题讨论稿 | A hypothesis still to be tested | A published finding or a lab commitment |

原始研究：直接测到了什么。综述：背景与争议，以及谁测过什么。个人学习笔记：辅助理解，不是独立证据。课题讨论稿：待验证假说，不是已发表结果。

### Figure-level check and safe wording / 逐图核验与安全表述

A key claim must point back to a figure number or supplementary table, the species or tissue, the independent replicate unit (donor or sample count, not cell count), the comparison and control, and the explanations the paper did not exclude. Write a safe sentence and a forbidden sentence for each key claim. Leave unmeasured items blank; do not fill them with zero. Do not treat a difference between two papers as a tissue effect. Separate sufficiency of an added signal from necessity of removing the natural signal.

关键论点必须指回具体图号或补表、物种或组织、独立重复单位（供体或样本数，细胞数不能代替）、比较与对照、以及论文未排除的解释。每条关键论点写出「安全表述」和「禁写红线」。未测留白，不填零。不把不同研究之间的差异直接写成组织效应。外加信号后出现某结果，只说明该信号在该条件下充分；要证明自然信号必要，需要去除或阻断实验。模板：[Evidence matrix template (EN)](templates/evidence-matrix.en.md) / [证据与逐图核验模板（中文）](templates/evidence-matrix.zh.md)。

- 安全表述示例：在该论文的该图、该组织、该比较下，观察到……；仍不能排除……。
- 禁写红线：摘要没给的机制、把相关写成因果、把邻近写成维持、把未测写成阴性、把单篇补表核对写成独立队列验证。

### Cross-domain entry / 跨领域切入

When the reader comes from another field, build a concept map from the reader's own discipline: which skills transfer, and which analogies fail. Then proceed in order: a review to draw the map, core original studies, and staged products the reader can check, each with a self-test question.

读者来自其他学科时，先按原有背景做概念对照表：标明哪些技能可迁移、哪些类比不成立。再按「综述建图 → 核心原始研究 → 分阶段可检查产物与自测问题」推进。自测问题要能卡住结论，例如「去掉哪组对照，这句话就不成立？」。

### Limited public-data and supplement checks / 公开数据与补表有限复核

Default to lightweight metadata, supplementary tables or a small statistical check. Do not download and rerun a full raw matrix unless the user asked for that. Keep three activities apart: a public-data recheck, a within-paper supplement check (internal consistency, not an independent cohort), and the applicant's own experiment. State what the check can support and what it cannot extrapolate.

默认只做轻量元数据、补表或小型统计校验，不默认下载并重跑全量原始矩阵。分开写三件事：公开数据复核、论文补表核对（单篇内一致性，不是独立队列）、自有实验。写清复核能支持什么、不能外推什么。补表对得上，只说明该文内部数字可复查，不证明换一批供体仍成立。

**收束**：用一句话概括每条主线，附足以复查的关键论文。明确哪些是直接结果，哪些是你的综合判断。用户要补基础时，把陌生概念放回关键比较，给出阅读顺序和自测问题。到这里即可结束论文调研。

## 3. What fits this lab now? / 面谈和 proposal 按当前任务取舍

Only when requested, turn one unresolved comparison into a project. Use five writing layers. Design two tracks. Keep the discussion draft, the formal proposal and the slide script as three separate deliveries. When the user narrows the brief, revise the aims, resources and milestones together. Keep every planning file physically separate from `PROFILE.md`.

仅在用户要求时，把一个尚未解决的比较收成课题。用写作五层依据，做双轨方案，并把课题讨论稿、正式计划书和汇报脚本分成三种交付。用户收窄任务时，同步改目标、材料和节点。方案文件与 `PROFILE.md` 物理隔离。

先按写作五层依据分开写，未知条件固定标 `[待确认]` / `[TBD]`，别把它们串成一句「导师想做……」：

| 依据 | 能决定什么 | 不足以证明什么 |
|---|---|---|
| 已发表证据，带图号或补表 | 已经回答到哪里 | 组里尚无后续结果 |
| 公开数据或补表复核，带复核范围 | 公开材料能复查到哪一步 | 独立队列、自有实验或组织效应 |
| 申请者既往成果 | 申请者能独立交付什么 | 现课题组已具备同样材料或平台 |
| 待检验假说 | 值得做的比较及失败条件 | 已证实的机制或全领域首创 |
| 团队待确认条件 | 面谈要问清的分岔 | 某个岗位、样本、设备或分工已落实 |

近期公开项目、招聘或报告只证明带日期的公开方向，归入「团队待确认条件」一侧，不写成已为申请者落实的资源。用户明确的任务和限制只决定本次方案的优先级，不写成可公开归于研究者的事实。

**先查是否重复。** 对照团队后续工作和最接近的外部研究，比较对象、情境、关键对照和终点。若唯一差别是换技术，指出新测量能区分哪两种旧数据分不开的解释。解释不清就收窄问题。没检到不等于没人做过。

**双轨方案。** 具备理想材料时走主轨：写清配对材料、独立重复单位和主要读出。暂无理想材料时走先导替代轨：改用当前能取得的材料，并降低结论层级，例如从同一细胞降到区域。两轨都给第一阶段的继续或转向标准。模板：[Research proposal & interview brief (EN)](templates/research-proposal-brief.en.md) / [课题讨论稿与面谈简报模板（中文）](templates/research-proposal-brief.zh.md)。

**三种下游交付。** 课题讨论稿写研究设计与比较。正式计划书按用户要求的申请格式另写。汇报逐页脚本按「我学了什么 → 我知道了什么 → 我打算做什么」组织；每张配图标 `[文献原图]`、`[公开数据复算]`、`[拟开展示意]` 或 `[结构流程图]`。面谈分岔提问清单里，每个问题写明它会改变哪个设计决定。

**写一个主项目。** 先给研究问题和可证伪假说，再写关键比较、最小材料、独立重复单位、主要读出、能改变结论的反例。说明申请者能独立交付什么、哪一步依赖合作。先导、独立验证和扩展分期。把面谈问题写成能改变设计的分岔，例如「能否取得同一供体的配对材料？若不能，哪些结论必须降到区域层面？」

**追问不自动变成硬目标。** 「能否加入 X」先评估 X 会改变哪个决定；如果只体现申请者兴趣，留作备选。任一条件变更时，同步更新题目、假说、目标、样本、汇报页和验收标准，不在最后一年偷偷补回已撤下的任务。面谈只交付判断和问题。上述方案、脚本和清单全部与 `PROFILE.md` 分开存放。

### Worked decision / 虚构示例：当用户改口说「主要做多组学」

A team has already mapped a cell population to a tissue region. The applicant enjoys comparative genomics, but the current task is paired imaging. Test whether the apparent cell state survives an independent boundary check before expanding the project.

假设已有工作说明某类细胞集中在一个组织区域。申请者擅长比较基因组，先问能否加演化，随后明确当前任务是少量供体的原位 RNA 和蛋白联合分析。

- **值得问的下一步**：同一区域内，候选状态与特定邻居的关联，在蛋白辅助校正细胞边界、匹配局部密度后是否仍存在？若消失，原图可能反映了邻居信号混入。
- **为什么要两层数据**：RNA 定义状态，独立蛋白辅助辨认身份与边界。先确认配准质量；只有相邻切片时改做区域复核，不声称同一细胞共表达。先导按供体分别报告可辨认比例和关联方向，不能把细胞数当供体数，邻近也不证明诱导。
- **如何取舍**：身份不稳先解决测量；关系可重复再用独立材料验证。比较基因组和建库不列为必交成果。若用户只问该读什么，给能读懂上述比较的论文和概念即可。
