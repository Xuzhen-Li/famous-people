# famous-people

This is a custom skill for the Cursor editor. It helps you get to know a researcher thoroughly from public sources, with a citation on every line, whether you are choosing an advisor or looking for a collaborator. It can also turn a biologist's scientific life into a long-form Chinese WeChat article.

这是一个为 Cursor 编辑器制作的自定义技能。它能帮你从公开来源清楚地了解一位研究者，每一条信息都附有出处，方便选导师、找合作者；另外，它也可以把一位生物学家的科学人生写成中文公众号长文。

## What it does / 它做什么

Start with a researcher's name, and it gathers and organizes what is publicly available about that person, helping you choose an advisor, find a collaborator, or simply learn more about their work. Every line cites a web page, record, or paper that was actually opened, and anything that cannot be found is marked unknown.

只要提供一个研究者的姓名，它就会从公开来源收集并整理这个人的资料，帮你选导师、找合作者，或者单纯了解对方的工作。档案里的每一条信息都附带一个真正打开过的网页、公开记录或论文，查不到的内容会直接标为未知。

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

If a researcher has very little public information online, the result is simply a short profile that says so plainly, with nothing padded to fill space.

如果某位研究者的公开资料本来就很少，生成的就会是一份如实说明公开信息很少的短档案，不会为了填满篇幅而凑数。

## Quick start / 快速开始

```text
python3 profile/scripts/openalex_author.py search --name "Given Family"
python3 profile/scripts/openalex_author.py fetch --id A1234567890 --out work/<slug>/openalex
python3 profile/scripts/openalex_author.py summary --dir work/<slug>/openalex --out work/<slug>/openalex/summary.md
python3 profile/scripts/coauthors.py --dir work/<slug>/openalex --out-dir work/<slug>/network
python3 profile/scripts/check_dois.py --works work/<slug>/openalex/works.jsonl --out work/<slug>/doi_check.tsv
python3 profile/scripts/check_profile.py work/<slug>/PROFILE.md
```

Start by reading `profile/PRIVACY.md` and `profile/WORKFLOW.md` so you know the ground rules and step-by-step process. Then copy `profile/templates/profile.en.md` or `profile.zh.md` to `work/<slug>/PROFILE.md` (replace `<slug>` with a short folder name for the person) and fill it in as you gather information. Other helper scripts include `orcid_record.py`, `nih_reporter.py`, `lab_page.py`, and `social_links.py`. The list of public sources is in `profile/SOURCES.md`, and draft first-email and interview questions are in `profile/templates/outreach.en.md` and `outreach.zh.md`. These scripts use only Python's built-in standard library and public sources, so you do not need to install extra packages, and they never overwrite an existing file. You can run the offline tests with `python3 -B profile/scripts/test_profile_scripts.py`.

开始前先读一遍 `profile/PRIVACY.md` 和 `profile/WORKFLOW.md`，了解隐私边界和具体步骤。接着把 `profile/templates/` 里的模板复制到 `work/<slug>/PROFILE.md`（把 `<slug>` 换成代表这位研究者的简短文件夹名），再逐步填写。这些脚本只使用 Python 自带的标准库和公开来源，不需要额外安装工具包，也不会覆盖已有文件。

## Worked example / 案例

If you want to see what a finished profile looks like before trying it yourself, take a look at [`examples/doudna/`](examples/doudna/README.md). It holds a complete English and Chinese profile of a well-known public scientist, along with the underlying data files. Every fact points to a source that was opened on the day the profile was put together. The example is meant to show how the method works and where its limits are, not to evaluate the scientist.

动手之前如果想先看看成品是什么样，可以点开 [`examples/doudna/`](examples/doudna/README.md)。里面是一位知名公开科学家的完整档案，中英文各有一份，还附带了对应的数据文件，每一条事实都标注了当天实际打开过的来源。这份案例只用来展示这套方法的做法和局限，不是对这位科学家本人的评价。

## Privacy and neutrality / 隐私和中立

This tool relies strictly on public information: a researcher's professional record, personal background shared publicly by the person or a named outlet, public accounts linked from an official page, and public reactions. It never collects home addresses or non-public data, never opens locked accounts or signs in to websites, and never performs scraping, background checks, or doxxing. Reactions are recorded strictly as reactions, never as findings, and unverified allegations are not repeated. Full guidelines are in [`profile/PRIVACY.md`](profile/PRIVACY.md). Profiles of real people are saved under `work/`, which Git ignores so they stay local on your computer.

这套工具只收集公开信息，范围限于研究者的职业记录、本人或署名媒体公开的个人背景、官方页面能对应到本人的公开账号，以及公开的反应。它不查家庭住址，不碰非公开数据，不看加锁账号，也不会登录网站、抓取网页、做背景调查或人肉搜索。外界的反应只会如实记为反应，不当作结论，未经核实的指控一概不转述。具体规则见 [`profile/PRIVACY.md`](profile/PRIVACY.md)。所有真人档案都存放在 `work/` 目录下，Git 会自动忽略这个文件夹，保证这些本地文件不会被传到仓库里。

## Optional output: WeChat longread / 可选输出：公众号长文

Besides researcher profiles, this skill can also draft a long-form Chinese WeChat article. It checks the sources, looks for existing figures, and writes the way a scientist writes a feature for a magazine. It will not post anything unless you explicitly tell it to.

除了整理研究者档案，这个技能也可以用来写中文公众号长文。它会先核查资料、寻找现成的图片，再按照科学家给杂志写人物文章的方式成文。没有你的明确要求，它不会自行发布。

## Example / 案例

<p align="center">
  <a href="examples/morgan/article.md">
    <img src="assets/read-demo-full.png" alt="阅读 demo 全文" width="420">
  </a>
</p>

**Morgan** — [full article](examples/morgan/README.md)

托马斯·亨特·摩尔根：白眼果蝇改变了他对遗传学的看法。全文选用了九张现成的图片，后续进展一直写到 2024 年的果蝇全脑。

![2005年的雄性黑腹果蝇](examples/morgan/figures/drosophila-melanogaster-2005.jpg)

*安德烈·卡瓦特摄，Wikimedia Commons，CC BY-SA 2.5。*

## Install / 安装

```bash
git clone https://github.com/Xuzhen-Li/famous-people.git
mkdir -p ~/.cursor/skills
ln -sfn "$(pwd)/famous-people" ~/.cursor/skills/famous-bio
```

You will need Python 3.10 or newer installed on your computer. Once the three commands above finish, you can call the skill in Cursor by typing `/famous-bio`. It does not attach itself automatically, so open and read `SKILL.md` first, and avoid loading other skills at the same time.

使用前需要确保电脑上装有 Python 3.10 或更高版本。运行完上面三条命令后，在 Cursor 里输入 `/famous-bio` 就能调用这个技能。它不会自动启用，使用前请先读一遍 `SKILL.md`，也不要同时加载其他技能。

## Use / 用法

This section covers the WeChat longread mode. If you want to build a researcher profile instead, follow the Quick start section above.

这一节介绍公众号长文模式；如果你要整理研究者档案，请看上面的快速开始部分。

Open the workspace folder where you want `work/<slug>/` to be saved, then type:

在你想生成 `work/<slug>/` 文件夹的工作区里，直接输入下面这行命令：

```text
/famous-bio 写下一篇：托马斯·亨特·摩尔根
```

Four steps / 四步：

1. Gather and verify the facts in `work/<slug>/facts.md`, using `templates/facts.md` and `references/research.md` as guides.
2. Write the draft in `work/<slug>/draft.md`, save the images in `work/<slug>/figures/`, and log them in `figures.md`, following `references/style.md` and `references/figures.md`.
3. Read the draft aloud, write `revise.md` against the questions at the end of `references/style.md`, and then produce the finished `article.md`.
4. Run `python3 scripts/check_article.py work/<slug>/article.md`. Fix every ERROR, and read each WARN to decide whether it needs a change.

整个写作流程分为四步：先做资料查证，再写初稿并找好配图，接着对照改稿问题自己通读修改，最后运行检查脚本。遇到 ERROR 都要修改；遇到 WARN 时，读一下提示内容再自行判断。

Articles about well-known scientists usually come out to around 6000–9000 Chinese characters, while less prominent figures tend to land around 4000–6000. That length happens naturally once all seven parts of the story are told properly: the historical era, the person, one or two core pieces of work, the lab, how the work was received at the time, how later research built on it up to the present decade, and the person's later years. Treat it as a typical outcome, not a word count to stretch or trim toward.

写著名人物时，成文一般在 6000–9000 字，其他人物多在 4000–6000 字。这个篇幅是把七部分内容都展开讲清之后的自然结果：所处的时代、人物本人、一两件核心工作、实验室、当时怎样被接受、后人推进到今天的进展，以及晚年。它不是用来凑字数或硬砍篇幅的目标。

Stick to existing plates and photographs for illustrations, and do not draw new diagrams for the article.

配图只用现成的图版和照片，不要为了写文章自己画图。

## File map / 文件

| Path | Role |
|------|------|
| `SKILL.md` | Agent entry: what the piece is, and the four steps |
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
| `profile/templates/` | Profile templates (English, Chinese), first email and interview questions |
| `profile/scripts/` | OpenAlex, ORCID, Crossref, NIH, lab page, social links, co-author network, the profile check, and offline tests |
| `examples/doudna/` | One finished profile, English and Chinese, with its data files and source log |

The `work/` folder holds the notes and draft for a single piece. Git ignores it, so it is not included in this package, and the same applies to private examples and the previous rebuild notes.

`work/` 文件夹用来存放单篇文章的笔记和成稿，Git 会自动忽略它，不包含在本工具包内。私有的参考范文以及上一轮的重建笔记同样不会对外发布。

## Checker / 检查

From this directory / 在本目录：

```bash
python3 scripts/check_article.py work/<slug>/article.md
python3 scripts/check_article.py work/<slug>/article.md --json
python3 scripts/test_check_article.py
```

An exit code of 0 means there is no ERROR. Any WARN you see is simply a prompt to pause and review, not a failure. Keep in mind that the checker is only a mechanical check and does not decide whether a fact is true.

程序结束时如果返回退出码 0，就说明没有 ERROR。WARN 只是给写作者看的阅读提示，不算检查失败。另外，检查器本身并不判断事实对不对。

## License / 许可

The text and code in this skill, including the example article, are released under the MIT License. The example images keep their original licenses, which are listed in `examples/morgan/figures/SOURCES.md`.

本技能的文字和代码均采用 MIT 许可协议，案例文章的正文也适用同一许可。案例中的图片则各自保留原有许可，具体说明写在 `examples/morgan/figures/SOURCES.md` 里。
