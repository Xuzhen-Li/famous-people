# Social matching / 社交账号匹配

Cross-cutting module for every person type. Mining finds public entrances; filing keeps only accounts whose ownership is shown. Read [privacy limits](../profile/PRIVACY.md) first. Script: [`social_links.py`](../profile/scripts/social_links.py).

所有人物类型共用的横切模块。挖掘阶段找全公开入口；入档阶段只保留归属已被证明的账号。先读[隐私边界](../profile/PRIVACY.md)。脚本：[`social_links.py`](../profile/scripts/social_links.py)。

## Core principles / 核心原则

In the mining stage, collect as many public entrances as the identified person or work already points to: official pages, ORCID, institution news, interview or podcast episode pages, book jackets, film credits, project pages, and ordinary public search. Record each entrance with its address and the day you opened it. Absence of a link is unknown, not proof that no account exists.

挖掘阶段，把已确认人物或作品已经指向的公开入口尽量找全：官方页、ORCID、机构新闻、访谈或播客节目单、书封、片尾字幕、项目页、公开搜索。每条入口写地址和打开日期。找不到链接是未知，不能据此说没有账号。

In the filing stage, sort every candidate by the A / B / C ownership grades below. Do not stitch namesakes into one person. A guessed account with the same name is never listed as the person.

入档阶段，每个候选账号都按下面的 A / B / C 三级归属标准归类。不把同名猜测拼成同一个人。同名账号从不直接写成此人。

## Ownership grades / 归属等级

### A — Verified / A 级：已确认归属

An official homepage or institution page links out to the account, especially with `rel=me`; or the official page and the account link to each other; or the platform shows an institutional verification and the public career or works cross-check. An A-grade account may be written into the formal profile. A link on a lab page can still point to an institute account rather than the person: read the account and decide which.

官方主页或机构页直接链出该账号（尤其带 `rel=me`）；或官方页与账号互相回链；或平台给出机构认证，且与公开履历或作品交叉印证。A 级账号可写入正式档案。课题组页面上的链接仍可能指向机构账号而非本人：读过账号再判断是哪一种。

### B — Strong lead, unverified / B 级：强线索待核

A one-way claim (the account bio links back to the official site, but the official site does not link out); a named interview or podcast host names the account; or the published content matches the public itinerary or works closely, yet no official mutual link exists. Record B-grade items only in a candidate-lead section, labelled “one-way lead / unverified” or 「单向线索/待确认」. Do not treat them as confirmed official accounts.

单向声称（账号简介回链官网，但官网未链出）；具名访谈或播客主持人点名该账号；或发布内容与公开行程、作品高度吻合，但缺少官方互链。B 级只记入候选线索区，标明「单向线索/待确认」或 “one-way lead / unverified”。不直接当作已确认官方账号。

`--official-url` on `social_links.py mastodon` and `social_links.py github` is a local text check of whether the profile fields or the GitHub `blog` field point back to the official site. A `yes` is a backlink hint, not by itself an A-grade confirmation. A `no` does not prove the account is someone else.

`social_links.py mastodon` 与 `social_links.py github` 的 `--official-url` 只做本地文本比对，看资料栏或 GitHub `blog` 字段是否回链官网。结果为 `yes` 只是回链提示，本身还不够升为 A 级。结果为 `no` 也不能证明账号属于别人。

### C — Namesake or excluded / C 级：同名候选或排除

Only the name, a pinyin spelling, or a similar avatar. List C-grade items separately as excluded. Never splice them into the person profile.

仅姓名、拼音或头像相似。C 级单列排除，严禁拼接进人物档案。

## Platforms, what is visible without signing in / 主流平台与免登录策略

Look by eye at what a public page shows without a login. If a platform needs a sign-in, write `not checked: sign-in needed` / `未查：需要登录`. Do not sign in, do not borrow a session, and do not go around a security check. The `page` command lists a link only when an official page actually gives it.

只看不登录就能看到的公开页。平台需要登录时，写 `not checked: sign-in needed` / `未查：需要登录`。不登录、不借会话、不绕过安全验证。`page` 命令只列出官方页实际给出的链接。

| Platform | Official identity marks | Visible without sign-in | If a sign-in is required | `social_links.py` |
|---|---|---|---|---|
| X (Twitter) | Handle on an official page; `rel=me`; platform verification plus career cross-check | Often a login wall; sometimes a short public card | `not checked: sign-in needed` | `page` lists the link and stops |
| Bluesky | Handle on an official page; custom domain handle matching the official site | Public profile: display name, bio, post count | Write `not checked: sign-in needed` if the page asks | `bluesky --handle` |
| Mastodon | Account on an official page, especially `rel=me`; profile fields linking back | Public profile: bio, fields, created date, post count, last-post date | Rare; still do not sign in | `mastodon --acct` [`--official-url`] |
| GitHub | Login linked from an official or lab page; `blog` pointing at the official site | Public user: name, bio, company, location, blog, public repo count, dates | Public API needs no token | `github --user` [`--official-url`] |
| YouTube | Channel linked from an official page or named in credits | Channel name, about text, public video list | Write `not checked: sign-in needed` if blocked | `page` lists the link; then look by eye |
| LinkedIn | Profile URL on an official or institution page | Usually a login wall | `not checked: sign-in needed` | `page` lists the link and stops |
| Facebook | Page or profile URL on an official page | Usually a login wall | `not checked: sign-in needed` | `page` lists the link and stops |
| Instagram | Handle on an official page | Usually a login wall | `not checked: sign-in needed` | `page` lists the link and stops |
| Threads | Handle on an official page | Usually a login wall | `not checked: sign-in needed` | `page` lists the link and stops |
| Personal site or blog | The site itself, or a link from the institution page | Pages the site publishes | Paywall or login: `not checked: sign-in needed` | `page` on the official URL |
| WeChat official account / 微信公众号 | Account name on an official page, book, or institution news | Often needs the app | `not checked: sign-in needed` / `未查：需要登录` | `page` if the official page links `weixin.qq.com` |
| Weibo / 微博 | UID or handle on an official page | Mixed; many views need a login | `未查：需要登录` when blocked | `page` lists the link; then look by eye |
| Zhihu / 知乎 | Profile URL on an official page | Mixed; some profiles are public | `未查：需要登录` when blocked | `page` lists the link; then look by eye |
| Bilibili / B站 | Space URL on an official page, credits, or a named show | Public space: name, bio, public uploads | Write `未查：需要登录` if the space is hidden | `page` lists `bilibili.com` / `space.bilibili.com` |
| Xiaohongshu / 小红书 | Profile URL on an official page or named credit | Usually a login or app wall | `not checked: sign-in needed` / `未查：需要登录` | `page` lists the link and stops |
| Douyin / 抖音 | Profile URL on an official page or named credit | Usually a login or app wall | `not checked: sign-in needed` / `未查：需要登录` | `page` lists the link and stops |
| Podcasts / 播客站 | Show page on Xiaoyuzhou, Apple Podcasts, or Spotify `/show/` or `/episode/` | Show title, host names, episode list | Write `not checked: sign-in needed` if the catalogue asks | `page` lists Xiaoyuzhou, Apple Podcasts, and Spotify show/episode links |

| 平台 | 官方识别点 | 免登录可见字段 | 需登录时的标准标注 | `social_links.py` 命令 |
|---|---|---|---|---|
| X (Twitter) | 官方页上的账号名；`rel=me`；平台认证且与履历交叉印证 | 常见登录墙；有时只有很短的公开卡片 | `not checked: sign-in needed` / `未查：需要登录` | `page` 列出链接后停止 |
| Bluesky | 官方页上的 handle；与官网一致的自定义域名 handle | 公开资料：显示名、简介、帖子数 | 页面要求登录则写未查 | `bluesky --handle` |
| Mastodon | 官方页上的账号，尤其 `rel=me`；资料栏回链 | 公开资料：简介、字段、创建日期、帖子数、最近一条日期 | 少见；仍不登录 | `mastodon --acct` [`--official-url`] |
| GitHub | 官方页或课题组页链出的 login；`blog` 指向官网 | 公开用户：姓名、简介、单位、地点、博客、公开仓库数、日期 | 公开 API 不需要 token | `github --user` [`--official-url`] |
| YouTube | 官方页链出的频道，或片尾/节目单署名 | 频道名、简介、公开视频列表 | 被拦截则写未查 | `page` 列出链接后用眼睛看 |
| LinkedIn | 官方页或机构页上的资料 URL | 通常要登录 | `not checked: sign-in needed` / `未查：需要登录` | `page` 列出链接后停止 |
| Facebook | 官方页上的主页或资料 URL | 通常要登录 | 同上 | `page` 列出链接后停止 |
| Instagram | 官方页上的账号名 | 通常要登录 | 同上 | `page` 列出链接后停止 |
| Threads | 官方页上的账号名 | 通常要登录 | 同上 | `page` 列出链接后停止 |
| 个人站或博客 | 站点本身，或机构页链出 | 站点公开的页面 | 付费墙或登录则写未查 | 对官方 URL 运行 `page` |
| 微信公众号 | 官方页、书或机构新闻上的账号名 | 常常需要 App | `未查：需要登录` | 官方页链到 `weixin.qq.com` 时由 `page` 列出 |
| 微博 | 官方页上的 UID 或账号名 | 参差；许多浏览要登录 | 被拦截则写 `未查：需要登录` | `page` 列出链接后用眼睛看 |
| 知乎 | 官方页上的资料 URL | 参差；部分主页公开 | 被拦截则写未查 | `page` 列出链接后用眼睛看 |
| B站 (Bilibili) | 官方页、片尾或具名节目上的空间 URL | 公开空间：名称、简介、公开投稿 | 空间不可见则写未查 | `page` 识别 `bilibili.com` / `space.bilibili.com` |
| 小红书 (Xiaohongshu) | 官方页或具名署名上的主页 URL | 通常要登录或 App | `not checked: sign-in needed` / `未查：需要登录` | `page` 列出链接后停止 |
| 抖音 (Douyin) | 官方页或具名署名上的主页 URL | 通常要登录或 App | 同上 | `page` 列出链接后停止 |
| 播客站（小宇宙 Xiaoyuzhou / Apple Podcasts / Spotify） | 小宇宙、Apple Podcasts，或 Spotify 路径含 `/show/`、`/episode/` 的节目页 | 节目名、主持人、集数列表 | 目录要求登录则写未查 | `page` 列出小宇宙、Apple Podcasts 与 Spotify 节目/单集链接 |

Commands / 命令：

```text
python3 profile/scripts/social_links.py page --url https://example.org/lab/ --out work/<slug>/social_links.md
python3 profile/scripts/social_links.py mastodon --acct @name@instance.example --official-url https://example.org/ --out work/<slug>/mastodon.md
python3 profile/scripts/social_links.py bluesky --handle name.bsky.social --out work/<slug>/bluesky.md
python3 profile/scripts/social_links.py github --user login --official-url https://example.org/ --out work/<slug>/github.md
```

Share buttons (`/share`, `/sharer`, `/intent`, `/dialog`) are skipped. An ordinary Spotify music page (`/track/`, `/album/`, `/artist/`) is not treated as a podcast show.

分享按钮（`/share`、`/sharer`、`/intent`、`/dialog`）会被跳过。普通 Spotify 音乐页（`/track/`、`/album/`、`/artist/`）不当成播客节目。

## Signals by person type / 不同人物类型的重点社交信号

**Researchers.** Start from the lab page, the institution page, ORCID, and a personal or lab site. Then GitHub, Google Scholar, Mastodon or Bluesky, YouTube talks, and for Chinese researchers WeChat, Weibo, Zhihu and Bilibili. Trap: a lab account is not automatically the person; a GitHub login that only matches the name is C-grade until an official page ties it.

**科研工作者。** 先看课题组页、机构页、ORCID、个人站或课题组站。再看 GitHub、Google Scholar、Mastodon 或 Bluesky、YouTube 报告；中国的研究者再看微信公众号、微博、知乎和 B站。误读：课题组账号不自动等于本人；仅姓名相符的 GitHub login 在官方页对应之前属于 C 级。

**Creators, writers, directors.** Start from the official site, publisher or studio page, book jacket, film credits, and project pages. Then YouTube, Bilibili, Xiaohongshu, Douyin, Weibo, Instagram, and podcast episode pages that name the person as host or guest. Trap: a fan account, a clip channel, or a same-name creator is C-grade; a work credit names a role, not every personal account.

**创作者、作家、导演。** 先看官方站、出版社或出品方页面、书封、片尾字幕和项目页。再看 YouTube、B站、小红书、抖音、微博、Instagram，以及把此人标为主持人或嘉宾的播客节目单。误读：粉丝号、切片号、同名创作者属于 C 级；作品署名证明的是角色，不是每一个私人账号。

**Founders and business figures.** Start from the company or institution site, filings that name the person, and official news. Then LinkedIn, X, Weibo, WeChat, and the company channel. Trap: a company account is not the person’s private account; employee directories and guessed LinkedIn URLs stay out of the formal profile until an official page ties them.

**企业家与商业人物。** 先看公司或机构站、点名此人的公开文件、官方新闻。再看 LinkedIn、X、微博、微信和公司频道。误读：公司账号不是本人的私人账号；员工名录和猜测的 LinkedIn 地址，在官方页对应之前不进正式档案。

**Public and historical figures.** Prefer archives, institution pages, published speeches, and named press. Living public figures may also have an office account. Trap: a memorial page, a quote account, or a later impersonation is C-grade; do not treat a historical namesake as the same person.

**公共与历史人物。** 优先档案、机构页、公开发表的讲话和署名报道。在世公共人物还可能有职务账号。误读：纪念页、语录号、后来的仿冒号属于 C 级；不把历史同名者当成同一个人。

**Ordinary people with a thin public record.** Stay with the work, event, or account the user already identified. Do not expand the search to unrelated accounts or people around them. Trap: stitching a Xiaohongshu, Douyin, or WeChat namesake onto a thin record is the failure this module is meant to stop. If nothing official ties an account, write unknown and stop.

**低曝光普通人。** 围绕用户已经指出的作品、活动或账号。不把搜索扩到无关账号或身边的人。误读：把小红书、抖音或微信上的同名者拼进一份很薄的记录，正是本模块要拦住的做法。没有官方对应时，写未知并停止。

## Privacy hard lines / 隐私与合规硬红线

These limits restate [`profile/PRIVACY.md`](../profile/PRIVACY.md). Do not sign in. Do not use someone else’s account or session. Do not go around a captcha or a security check. Do not scrape private or locked accounts. Do not collect photos of private life, or social posts that are not about work or public roles. Do not run a background check, and do not use this module to find a person who does not want to be found.

这些限制重申 [`profile/PRIVACY.md`](../profile/PRIVACY.md)。不登录。不借用他人账号或会话。不绕过验证码或安全验证。不抓取私密或加锁账号。不采集私人生活照，也不采集与工作或公共角色无关的日常私事。不做背景调查，也不把本模块用于寻找不愿被找到的人。

Public professional information, public accounts that an official page ties to the person, and public reactions by named people may be recorded, each with who, when, and the address. Anything behind a login that you did not open is `not checked: sign-in needed`.

可以记录的是：公开职业信息、官方页能对应到本人的公开账号、署名的人作出的公开反应，每条写明谁、何时、地址。需要登录而没有打开的内容，写 `not checked: sign-in needed` / `未查：需要登录`。
