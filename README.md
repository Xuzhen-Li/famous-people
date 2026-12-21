# famous-people

Explore a person through public sources, across professions and eras. Give a name to choose an angle, combine several, or ask a specific question directly. The command is still `/famous-bio`.

从公开资料认识一个人。可以是作家、企业家、运动员、艺术家、研究者，也可以是只留下少量公开作品的普通人。保留 `/famous-bio` 命令、研究者档案和「生物学名人系列」长文。

## Choose an angle / 先选角度

Start with `/famous-bio <name>`. Choose by number or in your own words. A specific request skips the menu. See [the portrait guide](profile/PERSON.md).

| 选择 / Choice | 关心的问题 |
|---|---|
| 0 全面了解 / Overview | 哪些经历、作品和关系最能解释这个人的变化？ |
| 1 社会角色与公众评价 / Public life | 参与过什么公共事务？不同群体怎么看？ |
| 2 事业与作品 / Career and work | 做了什么？其中哪些决定是他自己做的？ |
| 3 科研与学术 / Scholarship | 解决了什么问题？同行怎样检验？ |
| 4 私下的一面 / Offstage | 从公开访谈、自述和具名回忆里能看到哪些兴趣、习惯和相处片段？ |
| 5 合作与交往 / Collaborations | 和谁共事？如何分工、互相影响？ |
| 6 成长与转折 / Turning points | 哪些经历改变了后来的选择？ |

```text
你：/famous-bio 汪曾祺
助手：你想从哪些角度认识汪曾祺？（列出选项）
你：2+4，想知道他谈吃的那些文章和日常兴趣有什么联系。
你：再加上他与其他作家的交往，重点看对写作的影响。
```

也可以直接说 `/famous-bio 全面了解一位导演，重点看作品和社会影响`，加上姓名即可跳过菜单。只问一项就查一项。调研时区分可核实的事件、本人自述、旁人回忆和综合判断，注明来源。需要文件时，通用人物报告写入 `work/<slug>/PORTRAIT.md`。

## Dual-axis routing / 双维路由

Pick a strategy by person type, then pick a side or a full weave by the 0–6 angles. The [strategy registry](strategies/README.md) says where to look, what to trust, which traps to avoid, and which scripts and templates to use. The researcher pack is the first complete playbook. Other person types currently use [Person portrait](profile/PERSON.md), [Social matching](strategies/SOCIAL_MATCHING.md) and [Privacy](profile/PRIVACY.md) until a dedicated pack is filled from a public demo.

先按人物类型选策略，再按 0–6 角度选侧面或全面串联。[人物策略注册表](strategies/README.md) 写明去哪找、信什么、防什么坑、用哪套脚本和模板。科研工作者是首个完备策略包。其他人物类型现阶段走 [多角度人物调研](profile/PERSON.md)、[社交媒体匹配](strategies/SOCIAL_MATCHING.md) 和 [隐私与中立](profile/PRIVACY.md)，待对应公开 demo 后再补专属策略包。

## Social matching across person types / 跨人物社交媒体匹配

[Social matching](strategies/SOCIAL_MATCHING.md) is shared by every person type. Mining collects public entrances; filing keeps only accounts whose ownership is shown, graded A / B / C. Look only at what is visible without signing in. A login wall is written `not checked: sign-in needed` / `未查：需要登录`. Details and the platform list are in that file and in section K of [the source checklist](profile/SOURCES.md).

[社交媒体匹配](strategies/SOCIAL_MATCHING.md) 适用于所有人物类型。挖掘阶段找全公开入口；入档阶段只保留归属已被证明的账号，按 A / B / C 分级。只看不登录就能看到的内容。遇到登录墙写 `not checked: sign-in needed` / `未查：需要登录`。细则和平台清单见该文件，以及[来源清单](profile/SOURCES.md)第 K 节。

## Optional researcher profile / 专项：研究者档案

For a full researcher profile or advisor selection, use the dedicated workflow below. Other portraits do not need scholarly databases or this template.

完整研究者档案或选导师时才用下表。只看科研成果时可以直接[从论文到选题](profile/RESEARCH_FIT.md)。

| Part of the profile | What goes in |
|---|---|
| Identity | ORCID, OpenAlex id, Google Scholar, lab page, and why they are one person |
| Career and lineage | Positions, degrees, advisors and host labs |
| Research over time | Directions by period, key papers with DOIs checked on Crossref |
| Output and metrics | Counts with their caveats |
| Grants | Public funder records |
| Lab | Current size, join announcements, where former members went (counts) |
| Collaborators | Frequent co-authors and a small network |
| Mentoring signals | Dated things the person said or the lab published, labelled as signals |
| Public personal background | Only what the person or a named outlet made public, labelled Self-stated or Reported by |
| Social media and public presence | Accounts tied to the person by an official page, and what is public |
| Community reactions | Formal, press and community reactions, with who said it and when |
| Recent activity, openings, contact | Latest work, admissions text, the contact route the lab asks for |
| Records to check | Retraction, correction and concern notices, stated neutrally |
| Fit checklist and questions | What to tick, what to ask in a first email or interview |

A person with little public information gets a short profile that says so. Nothing is padded.

公开信息很少的人，得到的是一份写明“很少”的短档案，不会凑数。

### Researcher tools / 研究者工具

```text
python3 profile/scripts/openalex_author.py search --name "Given Family"
python3 profile/scripts/openalex_author.py fetch --id A1234567890 --out work/<slug>/openalex
python3 profile/scripts/openalex_author.py summary --dir work/<slug>/openalex --out work/<slug>/openalex/summary.md
python3 profile/scripts/coauthors.py --dir work/<slug>/openalex --out-dir work/<slug>/network
python3 profile/scripts/check_dois.py --works work/<slug>/openalex/works.jsonl --out work/<slug>/doi_check.tsv
python3 profile/scripts/check_profile.py work/<slug>/PROFILE.md
```

Read `profile/PRIVACY.md` and `profile/WORKFLOW.md` first. Copy `profile/templates/profile.en.md` or `profile.zh.md` to `work/<slug>/PROFILE.md` and fill it in. Other helpers: `orcid_record.py`, `nih_reporter.py`, `lab_page.py`, `social_links.py`. The source list is `profile/SOURCES.md`; the first email and interview questions are in `profile/templates/outreach.en.md` and `outreach.zh.md`. The scripts use only the Python standard library and public sources, and never overwrite a file. Offline tests: `python3 -B profile/scripts/test_profile_scripts.py`.

先读 `profile/PRIVACY.md` 和 `profile/WORKFLOW.md`，再把 `profile/templates/` 里的模板复制到 `work/<slug>/PROFILE.md` 填写。脚本只用 Python 标准库和公开来源，不覆盖已有文件。

## Follow a research question / 从论文到选题

Ask for a paper inventory, a synthesis, or a proposal for a specific lab. These are optional follow-ups, not extra sections in every profile. [Research fit](profile/RESEARCH_FIT.md) shows how to report coverage, distinguish evidence from interpretation, and keep an applicant's plan separate from the public record. Mining searches widely across sources; filing keeps only items that meet the evidence and attribution bar. Three template pairs sit in `profile/templates/`: paper archive `paper-archive.{en,zh}.md`, figure-level evidence `evidence-matrix.{en,zh}.md`, and proposal / interview brief `research-proposal-brief.{en,zh}.md`. Only a full 0–17 researcher profile uses `check_profile.py`.

可以直接问其中一步，也可以沿用已有档案继续问。只查论文时给出检索范围和研究脉络；需要拟课题时，才结合申请者的背景和已明确的任务。见[论文与选题](profile/RESEARCH_FIT.md)。线索阶段跨源尽量找全，入档阶段按证据层级与归属核验过滤。`profile/templates/` 里有三组模板：论文库 `paper-archive.{en,zh}.md`、逐图核验 `evidence-matrix.{en,zh}.md`、课题与面谈简报 `research-proposal-brief.{en,zh}.md`。仅完整 0–17 节研究者档案使用 `check_profile.py`。

```text
/famous-bio 查这位研究者的全部论文，按科学问题梳理，说明哪些只看到了摘要。
/famous-bio 我从邻近领域转来。按这个组目前的需求拟一个博后课题，列出我先要读懂的工作。
```

## Worked example / 案例

[`examples/doudna/`](examples/doudna/README.md) is a full profile of a well-known public scientist, in English and Chinese, with the data files behind it. Every fact carries a source that was opened on the day. It shows the method and its limits; it is not an assessment of the person.

[`examples/doudna/`](examples/doudna/README.md) 是一位知名公开科学家的完整档案，中英文各一份，附带背后的数据文件。每个事实都带当天打开过的来源。它演示方法和局限，不是对这个人的评价。

[`examples/cheng-liang/`](examples/cheng-liang/README.md) is a second full profile, in English and Chinese. It shows a common pinyin name, OpenAlex split and contamination, a move between institutions, and institution-page social links that are not personal accounts. It is a method demonstration, not an assessment of the person.

[`examples/cheng-liang/`](examples/cheng-liang/README.md) 是第二份完整档案，中英文各一份。它演示高频拼音重名、OpenAlex 拆分与误并、跨机构迁移，以及机构页外链并非个人账号。它演示方法，不是对这个人的评价。

## Privacy and neutrality / 隐私和中立

Public information only: the professional record, personal background that the person or a named outlet made public, public accounts that an official page ties to the person, and public reactions. No home address, no non-public data, no locked accounts, no sign-ins, no scraping, no background checks, no doxxing. Reactions are recorded as reactions, never as findings, and unverified allegations are not repeated. Details in [`profile/PRIVACY.md`](profile/PRIVACY.md). Profiles of real people are written under `work/`, which git ignores.

只用公开信息：职业记录、本人或署名媒体公开的个人背景、官方页面能对应到本人的公开账号、公开的反应。不查家庭住址，不碰非公开数据，不看加锁账号，不登录，不抓取，不做背景调查，不做人肉搜索。反应只记为反应，不当结论，未经核实的指控不转述。细则见 [`profile/PRIVACY.md`](profile/PRIVACY.md)。真人的档案写在 `work/` 下，git 会忽略它。

## Optional output: WeChat longread / 可选输出：公众号长文

It checks the sources, finds existing figures, and writes the way a scientist writes for a magazine. It does not post unless you say so.

查证、找现成的图，按科学家给杂志写人物的方式成文。未明确要求时不发布。

## Example / 案例

<p align="center">
  <a href="examples/morgan/article.md">
    <img src="assets/read-demo-full.png" alt="阅读 demo 全文" width="420">
  </a>
</p>

**Morgan** — [full article](examples/morgan/README.md)

托马斯·亨特·摩尔根：果蝇的白眼改变了他对遗传学的看法。九张现成的图，后续写到 2024 年的果蝇全脑。

![2005年的雄性黑腹果蝇](examples/morgan/figures/drosophila-melanogaster-2005.jpg)

*安德烈·卡瓦特摄，Wikimedia Commons，CC BY-SA 2.5。*

## Install / 安装

```bash
git clone https://github.com/Xuzhen-Li/famous-people.git
mkdir -p ~/.cursor/skills
ln -sfn "$(pwd)/famous-people" ~/.cursor/skills/famous-bio
```

Needs Python 3.10+. The slash command is `/famous-bio`. This skill is not auto-attached: read `SKILL.md` first, and do not load other skills.

需要 Python 3.10+。命令是 `/famous-bio`。本技能不会自动挂上：先读 `SKILL.md`，不加载其他 skill。

## Use / 用法

This section is for the longread mode. For general portraits see Choose an angle above.

本节是生物学名人长文模式；通用人物调研见上面的「先选角度」。

In the workspace where you want `work/<slug>/`:

在要写出 `work/<slug>/` 的工作区里：

```text
/famous-bio 写下一篇：托马斯·亨特·摩尔根
```

Four steps / 四步：

1. Research → `work/<slug>/facts.md`（`templates/facts.md`，`references/research.md`）.
2. Draft and figures → `work/<slug>/draft.md`，图放 `work/<slug>/figures/`，登记 `figures.md`（`references/style.md`，`references/figures.md`）.
3. Read aloud, write `revise.md` against the questions at the end of `references/style.md`, then `article.md`.
4. Check: `python3 scripts/check_article.py work/<slug>/article.md`. Fix every ERROR. Read each WARN and decide.

查证、写和配图、按改稿问题自改、跑检查。有 ERROR 就改；WARN 读一下再判断。

Famous lives usually land at 6000–9000 Chinese characters, others at 4000–6000. That length is what you get after the seven parts are actually told: the era, the person, one or two core pieces of work, the lab, how the work was received, what later research did with it up to the present decade, and the late life. It is not a target to pad or to cut toward.

著名人物一般 6000–9000 字，一般人物 4000–6000 字。字数是七样都讲开以后的结果：时代、本人、一两件核心工作、实验室、当时怎样被接受、后人做到今天的进展、晚年。不是凑字或砍字的目标。

Use existing plates and photographs. Do not draw diagrams for the article.

用现成的图版和照片。不为文章自己画图。

## File map / 文件

| Path | Role |
|------|------|
| `SKILL.md` | Entry point: choose person-type strategy, then angles, and route the request |
| `strategies/README.md` | Person-type strategy registry: dual-axis routing, four-piece packs, expansion slots |
| `strategies/SOCIAL_MATCHING.md` | Cross-cutting social matching: public entrances, A/B/C ownership grades, sign-in walls |
| `profile/PERSON.md` | General portraits, evidence by angle and source attribution |
| `profile/RESEARCH_FIT.md` | Paper inventory, research synthesis and project fit |
| `references/longread.md` | Four steps for the biology longread |
| `references/style.md` | How the prose should read, and the revision questions |
| `references/research.md` | Where to look, and how deep |
| `references/figures.md` | Where to find figures, licenses, captions |
| `templates/facts.md` | Fact sheet |
| `scripts/check_article.py` | Mechanical check |
| `scripts/test_check_article.py` | Tests for the checker |
| `examples/morgan/` | One finished article and its figures |
| `profile/WORKFLOW.md` | The researcher profile workflow, step by step, English and Chinese |
| `profile/PRIVACY.md` | What is collected, what never is, how to word reactions |
| `profile/SOURCES.md` | Source checklist with addresses and cautions |
| `profile/templates/` | Profile templates (English, Chinese), first email and interview questions; plus paper archive `paper-archive.{en,zh}.md`, evidence matrix `evidence-matrix.{en,zh}.md`, and proposal / interview brief `research-proposal-brief.{en,zh}.md` |
| `profile/scripts/` | OpenAlex, ORCID, Crossref, NIH, lab page, social links, co-author network, the profile check, and offline tests |
| `examples/doudna/` | One finished profile, English and Chinese, with its data files and source log |
| `examples/cheng-liang/` | A second finished profile, English and Chinese, with public-data caveats for a common name and split OpenAlex ids |

`work/` holds one article's notes and draft. It is gitignored and is not part of this package. So are private exemplars and the previous rebuild notes.

`work/` 是一篇的笔记和成稿，已忽略，不属于本包。私有范文和上一轮重建笔记同样不发布。

## Checker / 检查

From this directory / 在本目录：

```bash
python3 scripts/check_article.py work/<slug>/article.md
python3 scripts/check_article.py work/<slug>/article.md --json
python3 scripts/test_check_article.py
```

Exit 0 means no ERROR. WARN is a reading prompt, not a failure. The checker does not decide whether a fact is true.

退出码 0 表示没有 ERROR。WARN 是给写手看的提示，不是失败。检查器不判断事实对不对。

## License / 许可

MIT for this skill's text and code, including the example article. The example images keep the licenses in `examples/morgan/figures/SOURCES.md`.

本技能的文字和代码为 MIT，案例正文也一样。案例图片的许可写在 `examples/morgan/figures/SOURCES.md`。
