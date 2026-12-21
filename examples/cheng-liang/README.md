# Worked example: a public profile with a common pinyin name

This folder holds a finished profile built with the workflow in `profile/WORKFLOW.md`. The subject is Liang Cheng (程亮), chosen because the public record is real and the method has to handle a common name, split database ids, and a move between institutions. It demonstrates the method and its limits. It is not an assessment of the person, not a recommendation, and not a ranking.

这个文件夹是按 `profile/WORKFLOW.md` 做完的一份档案，对象是程亮（Liang Cheng）：公开记录是真实的，方法必须处理高频重名、数据库编号拆分和跨机构迁移。它演示方法和局限，不是对这个人的评价、推荐或排名。

| File | What it is |
|---|---|
| `PROFILE.en.md` | The profile in English (sections 0 to 17 of the template) |
| `PROFILE.zh.md` | The same profile in Chinese |
| `PAPERS.en.md` | Paper inventory in English (step 7; search coverage, original titles, versions) |
| `PAPERS.zh.md` | The same paper inventory in Chinese |
| `EVIDENCE_MATRIX.en.md` | Figure-level evidence notes in English (step 7; public papers only) |
| `EVIDENCE_MATRIX.zh.md` | The same evidence notes in Chinese |
| `data/` | The tables and records the profile cites, produced by the scripts |
| `data/SOURCES_LOG.tsv` | For every page read: address, day, size and sha256 of what was read |
| `data/openalex_search.md` | OpenAlex name search, first 25 hits |
| `data/openalex/summary.md` | Counts for OpenAlex id A5103964650, with the usual caveats |
| `data/openalex/FETCHED.tsv` | Fetch log for that author id |
| `data/doi_check.tsv` | Crossref check of the DOIs on that 22-work record |
| `data/orcid.md` | Public ORCID record 0009-0002-0669-5037 |
| `data/network/coauthors.tsv` | Co-author counts from A5103964650 only |
| `data/nih_find.md` | NIH RePORTER name search |
| `data/lab_smart_zh.md` | SMART Chinese faculty-page fetch record |
| `data/lab_smart_en.md` | SMART English faculty-page fetch record |
| `data/lab_smart_news.md` | SMART join-news fetch record |
| `data/social_links_smart_zh.md` | Social links found on the Chinese faculty page |
| `data/social_links_smart_en.md` | Social links found on the English faculty page |
| `data/social_links_smart_news.md` | Social links found on the join-news page |

Both profiles pass `python3 profile/scripts/check_profile.py` with no errors. That check only confirms that tags, dates and labels exist; it cannot tell whether a source says what a line says.

两份档案都通过 `python3 profile/scripts/check_profile.py`。这项检查只确认标签、日期和用语在不在，不能判断来源是否真这样写。

## What this example shows, next to doudna

[`../doudna/`](../doudna/README.md) is a well-known scientist with a rich public record. This folder is the complementary case:

- Identity: a common pinyin name. An OpenAlex search for "Liang Cheng" did not return this person in the first 25 hits. ORCID and DOIs, not the name, lock the record.
- Split and contaminated counts: two OpenAlex ids share ORCID 0009-0002-0669-5037. The 22-work id also carries works of other people. Several earlier papers have an empty author id. Neither 22 nor 3 is a clean publication total.
- Cross-institution move: UNC-Chapel Hill, then Wuhan University, then SMART in July 2026. Paper affiliations stay as printed; the current post is taken from the institution pages.
- Public presence: `social_links.py` finds Weibo, Xiaohongshu and Bilibili links on the SMART Chinese faculty page. They have no `rel=me` and are treated as institution footer links, not as A-grade personal accounts.
- Follow-on files: `PAPERS.*` and `EVIDENCE_MATRIX.*` show a paper inventory and figure-level checks from public papers only. Topic overlap and method references stay out of the collaboration list in the profile.

[`../doudna/`](../doudna/README.md) 是公开信息很多的知名科学家。本文件夹是互补案例：高频拼音重名、OpenAlex 拆分和误并、跨机构迁移、机构页外链识别，以及只用公开论文的论文库和逐图核验。

## Regenerating the data

The scripts are in `profile/scripts/`. These commands produced the files in `data/`. The downloaded works list (`works.jsonl`) is large and is not kept here; the fetch command recreates it. Counts change as the sources change. Pages and records were read on 2026-12-21 (China Standard Time).

```text
python3 profile/scripts/openalex_author.py search --name "Liang Cheng" --limit 25 --out data/openalex_search.md
python3 profile/scripts/openalex_author.py fetch --id A5103964650 --out work/cheng-liang/openalex
python3 profile/scripts/openalex_author.py summary --dir work/cheng-liang/openalex --out data/openalex/summary.md
python3 profile/scripts/coauthors.py --dir work/cheng-liang/openalex --out-dir data/network --top 15
python3 profile/scripts/check_dois.py --works work/cheng-liang/openalex/works.jsonl --out data/doi_check.tsv
python3 profile/scripts/orcid_record.py --orcid 0009-0002-0669-5037 --out data/orcid.md
python3 profile/scripts/nih_reporter.py find --last Cheng --first Liang
python3 profile/scripts/lab_page.py --url https://smart.org.cn/smart-fellow/chengliang --out data/lab_smart_zh.md
python3 profile/scripts/lab_page.py --url https://smart.org.cn/en/faculty/chengliang --out data/lab_smart_en.md
python3 profile/scripts/lab_page.py --url https://smart.org.cn/en/detail/1220.html --out data/lab_smart_news.md
python3 profile/scripts/social_links.py page --url https://smart.org.cn/smart-fellow/chengliang --out data/social_links_smart_zh.md
python3 profile/scripts/social_links.py page --url https://smart.org.cn/en/faculty/chengliang --out data/social_links_smart_en.md
python3 profile/scripts/social_links.py page --url https://smart.org.cn/en/detail/1220.html --out data/social_links_smart_news.md
python3 profile/scripts/check_profile.py examples/cheng-liang/PROFILE.en.md
python3 profile/scripts/check_profile.py examples/cheng-liang/PROFILE.zh.md
```

The split OpenAlex id A5139300760 has to be fetched and read separately; a single fetch of A5103964650 does not give a clean total. WHU pages were read by hand because `robots.txt` stopped the scripts. Xiaohongshu needs a sign-in and was not opened.

拆分编号 A5139300760 要单独抓取和阅读；只抓 A5103964650 得不到干净总数。武大页面因 `robots.txt` 未用脚本抓取。小红书需要登录，没有打开。

## Disclaimer

This is a method demonstration from public sources. It is not an evaluation, ranking, or recommendation of Liang Cheng, and it is not a hiring or collaboration decision.

这是基于公开来源的方法示范，不是对程亮的评价、排名或推荐，也不是招聘或合作决定。
