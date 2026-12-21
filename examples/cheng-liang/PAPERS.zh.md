# 论文库：Liang Cheng（程亮）

整理日期：2026-12-21，中国标准时间。用途：查全论文、核对版本与更正、为证据核验准备底稿。
范围：只用公开书目、公开全文入口和公开更正通告。下面每一条都以 [S3] 这样的来源标签结尾，或者写明未知。

本文件与完整档案 `PROFILE.zh.md` 分开维护：论文检索、原题归档、版本口径和阅读深度写在这里，身份、履历和公开形象仍写在 `PROFILE.zh.md`。本文件不运行 `check_profile.py`。读过的每个数据库页、机构页、论文页和更正通告，都在第 6 节登记为 S1、S2……，写明地址、读到了什么、哪一天读的。

## 0. 元信息

| 项目 | 内容 | 来源 |
|---|---|---|
| 研究对象 | Liang Cheng（程亮）；本库只收录确认归属此人的作品 | [S6][S7] |
| 检索日期 | 2026-12-21，中国标准时间 | [S1] |
| 姓名异写 | Liang Cheng；Cheng Liang；程亮；PubMed 署名常见 Cheng L | [S6][S10] |
| 历任机构 | 2006–2011 中国科学院生物物理研究所博士；2011–2020 UNC-Chapel Hill；2020–2026 武汉大学医学研究院；2026 年 7 月起深圳医学科学院（SMART）。换单位时按该篇署名核对 | [S6][S7][S8] |
| ORCID | 0009-0002-0669-5037 | [S5] |
| OpenAlex 作者编号 | 同一 ORCID 下拆成两条：`A5103964650`（记录 22 works）与 `A5139300760`（3 篇 2026 论文）。两条都保留，合并前不加总 | [S2][S3] |
| 其他作者 ID | PubMed 姓名式 `Cheng L`；Scopus Author ID 与 ResearcherID 本次未查 | [S10] |
| 为什么这些 ID 指向同一人 | （1）SMART 中英文教师页列出同一人及代表作，含 Immunity 2026 与 JCI 2017；（2）ORCID `0009-0002-0669-5037` 公开作品含 `10.1172/jci90745`；（3）OpenAlex 按该 ORCID 过滤只返回上述两个作者编号；（4）Molecular Therapy 2026 署名同时出现武汉大学与 SMART，并与该 ORCID 的拆分记录重合 | [S3][S5][S6][S14] |

姓名检索不能当起点。OpenAlex `search=Liang+Cheng&per-page=25` 返回的前 25 条作者记录里，没有本位免疫学家的 `A5103964650` 或 `A5139300760`。锁定路径是：已知 DOI（Immunity 2026、JCI 2017）加上 ORCID `0009-0002-0669-5037`，再交叉核验 ORCID 公开作品组（8 组）、PubMed/PMC、Crossref（`data/doi_check.tsv`）和 SMART 官方代表作列表。[S1][S3][S5][S6][S16]

## 1. 检索范围与广域覆盖统计

截至 2026-12-21，在下列来源中确认作品。官网精选、单条作者记录的 works 计数和单次姓名检索都不称为全集。

### 1.1 检索来源

| 检索来源 | 检索式或 ID | 日期 | 检得数 | 截断或访问异常 |
|---|---|---|---|---|
| OpenAlex 姓名检索 | `https://api.openalex.org/authors?search=Liang+Cheng&per-page=25` | 2026-12-21 | 25 条作者记录 | 只取前 25 条；未命中本位两条作者编号 |
| OpenAlex 作者记录 | `A5103964650` | 2026-12-21 | 22 works | 无；其中含误并记录，见 4.6 |
| OpenAlex 拆分记录 | `A5139300760` | 2026-12-21 | 3 works | 无 |
| OpenAlex ORCID 过滤 | `orcid:0009-0002-0669-5037` | 2026-12-21 | 2 条作者记录 | 无 |
| PubMed | `Cheng L[Author] AND Su L[Author] AND HIV` | 2026-12-21 | 28 | 无；同名噪声仍在，须再核机构 |
| PubMed | `"Cheng L"[Author] AND "Su L"[Author]` | 2026-12-21 | 54 | 无；含其他 Cheng L / Su L 组合 |
| PubMed | 指定 DOI 列表 | 2026-12-21 | 见第 4 节 PMID | 无 |
| PMC | `Cheng L[Author] AND Su L[Author] AND HIV` | 2026-12-21 | 32 | 无；同名噪声仍在，须再核机构 |
| Europe PMC | `DOI:10.1016/j.immuni.2026.01.028` | 2026-12-21 | 1 | 非开放获取，PMC 无全文 |
| Europe PMC | `DOI:10.1016/j.ymthe.2026.07.048` | 2026-12-21 | 1 | 记录显示非开放获取 |
| PMC | `PMC5199717`；`PMC13128924` | 2026-12-21 | 2 篇开放全文 | 无 |
| PMC | Immunity 2026 DOI | 2026-12-21 | 0 | 无 PMC 全文 |
| PMC | Molecular Therapy 2026 DOI | 2026-12-21 | 1（PMC13673483） | XML 标记 EMBARGO；pmc-release 日期 2027-10-07；全文未打开 |
| Crossref | `data/doi_check.tsv` 所列 DOI，以及拆分编号与补检 DOI | 2026-12-21 | 主表 22 条；其中 21 条在 Crossref，1 条 404 | `10.20267/j.issn.2096-3807.2025.03.028` 返回 404 |
| 个人履历 | 未见独立公开 CV 文件 | 2026-12-21 | 未查 | 改用 SMART 教师页与 ORCID 公开履历 |
| 机构页 | `https://smart.org.cn/en/faculty/chengliang` | 2026-12-21 | 代表作 11 条 | 精选列表，不称为全集 |
| 机构页 | `https://smart.org.cn/smart-fellow/chengliang` | 2026-12-21 | 代表作 11 条 | 与英文页列表不完全相同 |
| 机构页 | `https://smart.org.cn/en/detail/1220.html` | 2026-12-21 | 精选 7 条 | 新闻页精选 |
| 预印本 | bioRxiv `10.64898/2025.12.10.693434v1` | 2026-12-21 | 1 | 无 |
| ORCID 公开作品 | `https://pub.orcid.org/v3.0/0009-0002-0669-5037/works` | 2026-12-21 | 8 个公开作品组 | HTML 页曾 HTTP 403；API 可读 |
| GEO | `GSE313153`、`GSE267253`、`GSE267255` | 2026-12-21 | 3 个入口 | GEO HTML 遇 reCAPTCHA，未绕过 |
| NIH RePORTER | PI last name Cheng, first name Liang | 2026-12-21 | 19 | 19 条均在 Zhiliang Cheng 名下 |
| Scopus / Google Scholar | — | 2026-12-21 | 未查 | 本次示范以 OpenAlex、ORCID、PubMed、Crossref 和机构页交叉 |

### 1.2 分开报告的汇总数

下列数字分开写。OpenAlex 单条作者记录的 works 计数不等于真实产出总数。

| 汇总项 | 数量 | 口径（含日期） | 来源 |
|---|---|---|---|
| 检得记录 | 173 | 作品层来源加总，含跨来源重复：OpenAlex 22+3、ORCID 8、PubMed 54、PMC 32、Crossref 主表 22、SMART 英文 11、中文 11、新闻 7、bioRxiv 1、Europe PMC 2。姓名检索 25 条是作者记录，不加入此数。PubMed HIV 子集 28 条已含在 54 条内，不重复加。截至 2026-12-21 | [S1]–[S16] |
| 去重确认作品 | 51 | 第 4.1 节 43 条（期刊原创 38 + 会议摘要 5）+ 第 4.2 节综述 4 + 第 4.3 节预印本 2 + 第 4.4 节更正通告 2。即 43+4+2+2=51。DOI 规范化去重。OpenAlex 22+3 不能直接相加当作确认数。截至 2026-12-21 | [S2][S3][S10] |
| 预印本-期刊对应 | 2 | 已核实：Molecular Therapy 2026 `10.1016/j.ymthe.2026.07.048` 对应 bioRxiv `10.64898/2025.12.10.693434v1`（预印本 2025-12-13 发布）。Crossref 将 TWO-SIGMA-G 期刊版关联到 `10.1101/2021.01.24.427979`，预印本正文未打开，对应关系按 Crossref `has-preprint` 记录 | [S14][S15][S16] |
| 更正与撤稿 | 更正通告 2；撤稿 0 | `data/doi_check.tsv` 仅覆盖 OpenAlex 主记录 22 条：Crossref notice 栏为空，OpenAlex `is_retracted` 为 False，撤稿 0。补检额外发现 2 条更正：C1 `10.1007/s11481-021-10024-5`（对应 P15）与 C2 `10.1371/journal.ppat.1004718`（对应 P37）。PLoS Pathogens `10.1371/journal.ppat.1009025`、`10.1371/journal.ppat.1006505`、`10.1371/journal.ppat.1006819` 的 Crossref `new_version` 指向同一 DOI，按出版社版本替换记录，不计入撤稿 | [S16][S22][S24] |
| 待定同名 | 1 | Cell Discovery 2018：MEDLINE 全名为 Cheng, Liang，共同作者有 Su, Lishan，但作者与机构不是一一对应，Crossref 未给出机构 | [S10][S16] |
| 已排除 | 6 条主排除 + PubMed 54 条中其余机构不符记录 | 他人作品、Crossref 无法核对、机构与课题不符。主排除见 4.6 | [S1][S16][S23] |
| 实际阅读深度覆盖 | 51 | 仅书目 45；摘要 3；全文 2；逐图核验 1。即 45+3+2+1=51。截至 2026-12-21。书目命中不算已读 | [S11][S12][S14][S20] |

阅读深度分项（与上表同一日期）：

| 阅读深度 | 篇数 | 说明 |
|---|---|---|
| 仅书目 | 45 | 只核对了题名、年份、刊源、DOI 或 PMID、机构署名 |
| 摘要 | 3 | Molecular Therapy 2026 期刊摘要；对应 bioRxiv 摘要；Vaccines 2024 综述摘要 |
| 全文 | 2 | Cheng et al., JCI 2017，PMC `PMC5199717`；Cheng et al., CMI 2026，PMC `PMC13128924` |
| 逐图核验 | 1 | Lu et al., Immunity 2026，出版社 PDF 全文与逐图核验 |

## 2. 原题论文库目录规范

重点论文按篇建目录。目录名用发表时的原始题名。只替换文件系统非法字符 `/ \ : * ? " < > |`。

建议的相对路径（相对于论文库根目录）：

```text
papers/<原始题名，仅替换非法字符>/
  文件说明.md
  <正文文件>
  supplements/
  corrections/
```

每一篇重点论文的子目录至少保留：`文件说明.md`、实际拿到的正文版本、补充材料、更正通知（如有）和缺失说明。总索引仍是本文件。目录存在不等于已经读完或核验过。本公开示范不在仓库里保存出版社 PDF 或原始测序矩阵。

## 3. 单篇原题归档卡片（`文件说明` 骨架）

### 3.1 示范卡片 A：Lu et al., Immunity 2026（出版社 PDF 逐图核验）

建议目录：`papers/Homeostatic maturation programs drive human cDC2s into a tolerogenic state/`

#### 书目

| 项目 | 内容 | 来源 |
|---|---|---|
| 原题 | Homeostatic maturation programs drive human cDC2s into a tolerogenic state | [S20] |
| 年份 | 2026 | [S10] |
| 刊源 | Immunity 59(5):1201–1220.e13；2026-02-18 在线，2026-05-12 卷期 | [S10][S21] |
| DOI | 10.1016/j.immuni.2026.01.028 | [S16] |
| PMID | 41713421 | [S10] |
| PMCID | 无 | [S10][S21] |
| 文献类型 | 原创研究 | [S10] |
| 本库编号 | P1 | 本文件第 4 节 |

共同通讯：Qing Zhang、Li Wang、Liang Cheng。Lead contact：Liang Cheng。论文署名机构为武汉大学及合作单位。[S13][S20]

#### 文件清单

| 类别 | 本地文件名或相对路径 | 版本或日期 | 状态 | 来源 |
|---|---|---|---|---|
| 正文：出版社 PDF | `papers/Homeostatic maturation programs drive human cDC2s into a tolerogenic state/publisher.pdf` | 期刊正式版 | 本示范阅读过该 DOI 的出版社 PDF；公开仓库不保存该文件 | [S20] |
| 正文：作者稿 | 缺失 | — | 未查到开放作者稿 | [S21] |
| 正文：JATS XML | 缺失 | — | PMC 无记录 | [S10] |
| 补图 | `papers/Homeostatic maturation programs drive human cDC2s into a tolerogenic state/supplements/` | Figure S1–S7 | 图注见于出版社 PDF 所附补充说明 | [S20] |
| 补表 | 同上 | Table S1 | 已核 Table S1 | [S20] |
| Source Data | 缺失 | Data S1–S6 入口见论文 | 未下载原始矩阵 | [S20] |
| 更正通知 | 无通告 | Crossref 无 update-to / updated-by | 无通告 | [S16] |
| 原图与更正图对照 | 无更正图 | — | 无更正图 | [S16] |
| 缺失项 | PMC 全文；GEO 网页当时打不开 | Cell 全文页有安全检查，未绕过；GEO HTML 遇 reCAPTCHA，未绕过 | 缺失说明已写 | [S13][S18] |

#### 本地版本与引用口径

| 项目 | 内容 |
|---|---|
| 本地实际保存的版本 | 本公开示范不保存 PDF；核验依据是该 DOI 的出版社 PDF |
| 引用时采用的口径 | 期刊正式版 Immunity 2026;59(5):1201–1220.e13 |
| 两套口径若不一致 | 未见预印本 |
| 更正后以何为准 | 截至 2026-12-21 未见更正通告 |

#### 公共数据入口

| 数据源 | 编号或 URL | 访问条件 | 本库是否下载 | 来源 |
|---|---|---|---|---|
| GEO | GSE313153（CITE-seq；Key resources 写 2 healthy donors） | 公开登录号 | 未下载；GEO 网页查阅时遇 reCAPTCHA，未绕过。供体数引自论文方法 | [S18][S20] |
| GEO | GSE267253（scRNA-seq；Key resources 写 3 healthy donors） | 公开登录号 | 未下载；同上 | [S18][S20] |
| GEO | GSE267255（multiome；Key resources 写 a healthy donor） | 公开登录号 | 未下载；同上 | [S18][S20] |
| GEO | GSE287912（bulk RNA-seq，论文 Key resources 列出） | 公开登录号 | 未下载 | [S20] |

方法节写明脾组织来自创伤性脾破裂供体，并在 4°C 保存、脾切除后 12–24 小时内开始处理。Key resources 的 “healthy donors” 按论文原词抄录，不改写成另一套队列定义。[S20]

#### 阅读深度

- [ ] 仅书目
- [ ] 摘要
- [ ] 全文
- [x] 逐图核验

本篇阅读记录：2026-12-21 阅读出版社 PDF 的图注、正文、Table S1、STAR Methods 和 Limitations。核到 Fig. 1、Fig. 2G–H、Figs. S3L–S3P、Fig. 3H–I、Fig. 4C–E/I/M、Fig. 5A/C/F、Fig. 7C 与 Fig. 7N–V。原始测序矩阵未下载、未复算。

### 3.2 示范卡片 B：Cheng et al., JCI 2017（开放 PMC 全文）

建议目录：`papers/Blocking type I interferon signaling enhances T cell recovery and reduces HIV-1 reservoirs/`

#### 书目

| 项目 | 内容 | 来源 |
|---|---|---|
| 原题 | Blocking type I interferon signaling enhances T cell recovery and reduces HIV-1 reservoirs | [S11] |
| 年份 | 2017（PubMed DEP 2016-12-12；卷期 2017 Jan 3） | [S10] |
| 刊源 | The Journal of Clinical Investigation 127(1):269–279 | [S10] |
| DOI | 10.1172/JCI90745 | [S16] |
| PMID | 27941247 | [S10] |
| PMCID | PMC5199717 | [S10][S11] |
| 文献类型 | 原创研究 | [S10] |
| 本库编号 | P24 | 本文件第 4 节 |

共同第一作者：L. Cheng、J. Ma、J. Li。通讯作者：Lishan Su、Liguo Zhang。[S11]

#### 文件清单

| 类别 | 本地文件名或相对路径 | 版本或日期 | 状态 | 来源 |
|---|---|---|---|---|
| 正文：出版社 PDF | 可用 PMC 对应的期刊 PDF 入口 | 期刊正式版 | 本示范以 PMC 全文为阅读本 | [S11] |
| 正文：作者稿 | `https://pmc.ncbi.nlm.nih.gov/articles/PMC5199717/` | PMC 全文 | 已打开 | [S11] |
| 正文：JATS XML | 未单独保存 | — | 未下载 | [S11] |
| 补图 | 论文给出 Supplemental material DOI `10.1172/JCI90745DS1` | 补充材料 | 本次未逐页打开补图 PDF | [S11] |
| 补表 | 同上 | — | 未打开 | [S11] |
| Source Data | 未见单独 Source Data 编号 | — | 未查 | [S11] |
| 更正通知 | 无通告 | Crossref 无 notice | 无通告 | [S16] |
| 原图与更正图对照 | 无更正图 | — | 无更正图 | [S16] |
| 缺失项 | 补充材料 PDF 未打开 | PMC 页给出补充入口 | 缺失说明已写 | [S11] |

#### 本地版本与引用口径

| 项目 | 内容 |
|---|---|
| 本地实际保存的版本 | 本公开示范不保存 PDF；阅读依据是 PMC 全文 |
| 引用时采用的口径 | 期刊正式版 J Clin Invest. 2017;127(1):269–279 |
| 两套口径若不一致 | 未见需要改口的差异 |
| 更正后以何为准 | 截至 2026-12-21 未见更正通告 |

#### 公共数据入口

| 数据源 | 编号或 URL | 访问条件 | 本库是否下载 | 来源 |
|---|---|---|---|---|
| PMC | PMC5199717 | 公开全文 | 仅阅读网页全文，未另存 | [S11] |

#### 阅读深度

- [ ] 仅书目
- [ ] 摘要
- [x] 全文
- [ ] 逐图核验

本篇阅读记录：2026-12-21 打开 PMC 全文，核到 Fig. 5 与 Table 1 的反弹计数。补充材料未逐页打开。另一张可用的开放全文卡片是 Cheng et al., CMI 2026，DOI `10.1038/s41423-026-01398-8`，PMID `41927787`，PMC `PMC13128924`。[S12]

## 4. 逐篇论文清单

阅读深度只填实际做到的一档。仅读摘要的论文不标成全文。

### 4.1 已确认原创研究

| 编号 | 原题 | 年份 | 类型 | DOI 或稳定链接 | 归属依据 | 版本关系 | 阅读深度 | 来源 |
|---|---|---|---|---|---|---|---|---|
| P1 | Homeostatic maturation programs drive human cDC2s into a tolerogenic state | 2026 | 原创研究 | doi:10.1016/j.immuni.2026.01.028；PMID 41713421 | OpenAlex `A5139300760`；SMART 代表作；末位通讯 | 无关联预印本；Crossref 无更正 | 逐图核验 | [S3][S6][S20] |
| P2 | Febrile-range temperature selectively limits sustained pDC-Derived IFN-α via attenuation of STAT1-Dependent feedback signaling | 2026 | 原创研究 | doi:10.1016/j.cellin.2026.100344；PMID 42564948 | OpenAlex `A5139300760`；SMART 代表作 | 无 | 仅书目 | [S3][S6][S10] |
| P3 | Persistent IFN-I signaling inhibits mitochondrial oxidative metabolism in CD8+ T cells during HIV-1 infection under cART | 2026 | 原创研究 | doi:10.1038/s41423-026-01398-8；PMID 41927787；PMC13128924 | OpenAlex `A5103964650`；SMART 代表作；第一作者兼通讯。原题按 Crossref 期刊写法 `CD8+`；PubMed 写作 `CD8(+)` | 无 | 全文 | [S2][S6][S12] |
| P4 | Synchronized latency reversal and immune clearance by a multifunctional fusion protein enables HIV-1 reservoir reduction | 2026 | 原创研究 | doi:10.1016/j.ymthe.2026.07.048；PMID 42528136；PMC13673483 | OpenAlex `A5139300760`；SMART 英文教师页代表作；MEDLINE 全名 Cheng, Liang | 对应 PP1；PMC 禁运至 2027-10-07 | 摘要 | [S3][S6][S14] |
| P5 | Human CD123(+)AXL(+) dendritic cells express Siglec1 that captures and transmits HIV-1 particles to the T cells | 2025 | 原创研究 | doi:10.1016/j.jve.2025.100587；PMID 40213469 | MEDLINE 全名 Cheng, Liang；机构含武汉大学；共同作者 Su, Lishan | 无 | 仅书目 | [S10] |
| P6 | Depletion of plasmacytoid dendritic cells rescues HIV-reactive stem-like CD8+ T cells during chronic HIV-1 infection | 2025 | 原创研究 | doi:10.1126/scitranslmed.adr3930；PMID 41191775 | OpenAlex `A5103964650`；SMART 代表作 | 无 | 仅书目 | [S2][S6] |
| P7 | Persistent Type I Interferon Signaling Impairs Innate Lymphoid Cells During HIV-1 Infection Under Suppressive ART | 2025 | 原创研究 | doi:10.3390/v17081099；PMID 40872811 | OpenAlex `A5103964650`；SMART 代表作 | 无 | 仅书目 | [S2][S6] |
| P8 | Flux Balance Analysis Reveals Potential Anti–HIV-1 Metabolic Targets | 2024 | 原创研究 | doi:10.1097/id9.0000000000000109；PMID 42325287 | OpenAlex `A5103964650`；MEDLINE 末位作者 Cheng L，机构武汉大学 | 无 | 仅书目 | [S2][S10] |
| P9 | Metabolic modeling of single bronchoalveolar macrophages reveals regulators of hyperinflammation in COVID-19 | 2022 | 原创研究 | doi:10.1016/j.isci.2022.105319；PMID 36246577 | OpenAlex `A5103964650`；ORCID 作品组 | 无 | 仅书目 | [S2][S5] |
| P10 | TWO-SIGMA-G: a new competitive gene set testing framework for scRNA-seq data accounting for inter-gene and cell–cell correlation | 2022 | 原创研究 | doi:10.1093/bib/bbac084；PMID 35325048 | OpenAlex `A5103964650`；Crossref 机构 UNC 与武汉大学 | 对应 PP2 | 仅书目 | [S2][S16] |
| P11 | Type I interferons and TGF-β cooperate to induce liver fibrosis during HIV-1 infection under antiretroviral therapy | 2022 | 原创研究 | doi:10.1172/jci.insight.152738；PMID 35639478 | MEDLINE 全名 Cheng, Liang；机构 UNC Lineberger；共同作者 Su, Lishan | 无 | 仅书目 | [S10] |
| P12 | Multi-omics analyses reveal that HIV-1 alters CD4+ T cell immunometabolism to fuel virus replication | 2021 | 原创研究 | doi:10.1038/s41590-021-00898-1；PMID 33767427 | OpenAlex `A5103964650` | 无 | 仅书目 | [S2] |
| P13 | TLR9- and CD40-Targeting Vaccination Promotes Human B Cell Maturation and IgG Induction via pDC-Dependent Mechanisms in Humanized Mice | 2021 | 原创研究 | doi:10.3389/fimmu.2021.672143；PMID 34093572 | ORCID 作品组；第一作者 | 无 | 仅书目 | [S5] |
| P14 | Phenotypic and Functional Study of Human Plasmacytoid Dendritic Cells | 2021 | 方法文章 | doi:10.1002/cpz1.50；PMID 33818926 | OpenAlex `A5103964650` | 无 | 仅书目 | [S2] |
| P15 | Extracellular Microvesicles Released From Brain Endothelial Cells are Detected in Animal Models Of HIV-1 Signifying Unresolved Inflammation | 2021 | 原创研究 | doi:10.1007/s11481-021-10008-5；PMID 34435263 | MEDLINE 全名 Cheng, Liang；机构含 UNC 与武汉大学；共同作者 Su, Lishan | 对应更正 C1 | 仅书目 | [S10][S22] |
| P16 | DCAF1 regulates Treg senescence via the ROS axis during immunological aging | 2020 | 原创研究 | doi:10.1172/JCI136466；PMID 32730228 | MEDLINE 全名 Cheng, Liang；共同作者 Su, Lishan；机构栏含 UNC 与徐州医科大学 | 无 | 仅书目 | [S10] |
| P17 | Identification of pathogenic TRAIL-expressing innate immune cells during HIV-1 infection in humanized mice by scRNA-Seq | 2020 | 原创研究 | doi:10.1172/jci.insight.135344；PMID 32406872 | OpenAlex `A5103964650`；ORCID；SMART 代表作 | 无 | 仅书目 | [S2][S5][S6] |
| P18 | Streptavidin Promotes DNA Binding and Activation of cGAS to Enhance Innate Immunity | 2020 | 原创研究 | doi:10.1016/j.isci.2020.101463；PMID 32861998 | OpenAlex `A5103964650` | 无 | 仅书目 | [S2] |
| P19 | TLR-9 agonist and CD40-targeting vaccination induces HIV-1 envelope-specific B cells with a diversified immunoglobulin repertoire in humanized mice | 2020 | 原创研究 | doi:10.1371/journal.ppat.1009025；PMID 33253297 | MEDLINE 全名 Cheng, Liang；机构栏含 UNC Lineberger | Crossref `new_version` 指向同一 DOI（非撤稿） | 仅书目 | [S10][S16] |
| P20 | Specific Activation In Vivo of HIV-1 by a Bromodomain Inhibitor from Monocytic Cells in Humanized Mice under Antiretroviral Therapy | 2019 | 原创研究 | doi:10.1128/jvi.00233-19；PMID 30971469 | OpenAlex `A5103964650` | 无 | 仅书目 | [S2] |
| P21 | IgG Fc-binding motif-conjugated HIV-1 fusion inhibitor exhibits improved potency and in vivo half-life: Potential application in combination with broad neutralizing antibodies | 2019 | 原创研究 | doi:10.1371/journal.ppat.1008082；PMID 31805154 | OpenAlex `A5103964650` | 无 | 仅书目 | [S2] |
| P22 | TLR3 agonist and CD40-targeting vaccination induces immune responses and reduces HIV-1 reservoirs | 2018 | 原创研究 | doi:10.1172/jci99005；PMID 30148455 | ORCID 作品组；SMART 代表作 | 无 | 仅书目 | [S5][S6] |
| P23 | Humanized Mice Engrafted With Human HSC Only or HSC and Thymus Support Comparable HIV-1 Replication, Immunopathology, and Responses to ART and Immune Therapy | 2018 | 原创研究 | doi:10.3389/fimmu.2018.00817；PMID 29725337 | MEDLINE 第一作者；机构 UNC Lineberger | 无 | 仅书目 | [S10] |
| P24 | Blocking type I interferon signaling enhances T cell recovery and reduces HIV-1 reservoirs | 2017 | 原创研究 | doi:10.1172/JCI90745；PMID 27941247；PMC5199717 | ORCID；SMART 代表作；共同第一作者 | OpenAlex 该文作者编号为空，故主记录 22 篇未收入此文 | 全文 | [S4][S5][S6][S11] |
| P25 | Type I interferons suppress viral replication but contribute to T cell depletion and dysfunction during chronic HIV-1 infection | 2017 | 原创研究 | doi:10.1172/jci.insight.94366；PMID 28614789 | ORCID；SMART 代表作 | 无 | 仅书目 | [S5][S6] |
| P26 | Human innate responses and adjuvant activity of TLR ligands in vivo in mice reconstituted with a human immune system | 2017 | 原创研究 | doi:10.1016/j.vaccine.2017.09.052；PMID 28958808 | OpenAlex `A5103964650` | 无 | 仅书目 | [S2] |
| P27 | Regulatory T Cells Contribute to HIV-1 Reservoir Persistence in CD4+ T Cells Through Cyclic Adenosine Monophosphate-Dependent Mechanisms in Humanized Mice In Vivo | 2017 | 原创研究 | doi:10.1093/infdis/jix547；PMID 29045701 | MEDLINE 机构 UNC Lineberger | 无 | 仅书目 | [S10] |
| P28 | HIV-1 infection depletes human CD34+CD38- hematopoietic progenitor cells via pDC-dependent mechanisms | 2017 | 原创研究 | doi:10.1371/journal.ppat.1006505；PMID 28759657 | MEDLINE 机构 UNC Lineberger | Crossref `new_version` 指向同一 DOI（非撤稿） | 仅书目 | [S10][S16] |
| P29 | Minicircle HBV cccDNA with a Gaussia luciferase reporter for investigating HBV cccDNA biology and developing cccDNA-targeting drugs | 2016 | 原创研究 | doi:10.1038/srep36483；PMID 27819342 | MEDLINE 全名 Cheng, Liang；机构栏含 UNC Lineberger 与广州八院 | 无 | 仅书目 | [S10] |
| P30 | Infection and depletion of CD4+ group-1 innate lymphoid cells by HIV-1 via type-I interferon pathway | 2018 | 原创研究 | doi:10.1371/journal.ppat.1006819；PMID 29304123 | MEDLINE 机构 UNC | Crossref `new_version` 指向同一 DOI（非撤稿） | 仅书目 | [S10][S16] |
| P31 | Glycosylphosphatidylinositol-Anchored Anti-HIV scFv Efficiently Protects CD4 T Cells from HIV-1 Infection and Deletion in hu-PBL Mice | 2016 | 原创研究 | doi:10.1128/jvi.01389-16；PMID 27881659 | OpenAlex `A5103964650` | OpenAlex 年 2016，PubMed 年 2017 | 仅书目 | [S2][S10] |
| P32 | Plasmacytoid dendritic cells promote HIV-1–induced group 3 innate lymphoid cell depletion | 2015 | 原创研究 | doi:10.1172/jci82124；PMID 26301812 | OpenAlex `A5103964650`；ORCID；SMART 代表作 | 无 | 仅书目 | [S2][S5][S6] |
| P33 | Ribavirin Contributes to Hepatitis C Virus Suppression by Augmenting pDC Activation and Type 1 IFN Production | 2015 | 原创研究 | doi:10.1371/journal.pone.0135232；PMID 26274905 | MEDLINE 机构 UNC Lineberger | 无 | 仅书目 | [S10] |
| P34 | Hyper-IL-15 suppresses metastatic and autochthonous liver cancer by promoting tumour-specific CD8+ T cell responses | 2014 | 原创研究 | doi:10.1016/j.jhep.2014.07.004；PMID 25016226 | ORCID；SMART 代表作。原题按 Crossref / PubMed / ORCID 期刊写法；SMART 页若作复数 cancers、美式 tumor、无加号 CD8，记为机构页转写 | 无 | 仅书目 | [S5][S6][S10][S16] |
| P35 | Immunotherapy of metastatic and autochthonous liver cancer with IL-15/IL-15Rα fusion protein | 2014 | 原创研究 | doi:10.4161/21624011.2014.963409；PMID 25941592 | MEDLINE 第一作者；机构生物物理所 / UNC。原题按 Crossref 期刊写法 `IL-15Rα`；PubMed 写作 `IL-15Ralpha` | 无 | 仅书目 | [S10][S16] |
| P36 | Plasmacytoid dendritic cells suppress HIV-1 replication but contribute to HIV-1 induced immunopathogenesis in humanized mice | 2014 | 原创研究 | doi:10.1371/journal.ppat.1004291；PMID 25077616 | MEDLINE 机构 UNC Lineberger | 无 | 仅书目 | [S10] |
| P37 | Hepatitis B virus infection and immunopathogenesis in a humanized mouse model: induction of human-specific liver fibrosis and M2-like macrophages | 2014 | 原创研究 | doi:10.1371/journal.ppat.1004032；PMID 24651854 | MEDLINE 机构 UNC Lineberger | 对应更正 C2 | 仅书目 | [S10][S24] |
| P38 | Interleukin-6 induces Gr-1+CD11b+ myeloid cells to suppress CD8+ T cell-mediated liver injury in mice | 2011 | 原创研究 | doi:10.1371/journal.pone.0017631；PMID 21394214 | MEDLINE 第一作者；机构生物物理所；共同作者 Su L | 无 | 仅书目 | [S10] |
| P39 | p38 MAPK is critical for nuclear translocation of IRF-7 during CpG-induced type I IFN expression in human plasmacytoid dendritic cells | 2018 | 会议摘要 | doi:10.4049/jimmunol.200.supp.109.6 | OpenAlex `A5103964650` | 无 | 仅书目 | [S2] |
| P40 | Efficient activation of latent HIV reservoir in human memory T cells by depletion of regulatory T cells in humanized mice in vivo | 2017 | 会议摘要 | doi:10.4049/jimmunol.198.supp.78.21 | OpenAlex `A5103964650` | 无 | 仅书目 | [S2] |
| P41 | Blockade of type I interferon signaling reverses HIV-1 induced immune dysfunction and reduces HIV-1 reservoirs | 2017 | 会议摘要 | doi:10.4049/jimmunol.198.supp.158.3 | OpenAlex `A5103964650` | 与 P24 主题相邻，仍按独立会议摘要保留 | 仅书目 | [S2] |
| P42 | Plasmacytoid dendritic cells prime anti-viral T cells during acute HIV-1 infection but deplete and impair anti-viral T cells during chronic HIV-1 infection | 2018 | 会议摘要 | doi:10.4049/jimmunol.200.supp.183.5 | OpenAlex `A5103964650` | 无 | 仅书目 | [S2] |
| P43 | Chronic HIV-1 infection induces the depletion and functional impairment of group-3 innate lymphoid cells through plasmacytoid dendritic cells and type I interferon | 2016 | 会议摘要 | doi:10.4049/jimmunol.196.supp.61.1 | OpenAlex `A5103964650` | 无 | 仅书目 | [S2] |

### 4.2 综述

| 编号 | 原题 | 年份 | 类型 | DOI 或稳定链接 | 归属依据 | 版本关系 | 阅读深度 | 来源 |
|---|---|---|---|---|---|---|---|---|
| R1 | Advancing Human Vaccine Development Using Humanized Mouse Models | 2024 | 综述 | doi:10.3390/vaccines12091012；PMID 39340042 | MEDLINE 末位作者；机构武汉大学 | 无 | 摘要 | [S10] |
| R2 | T-Regulatory Cells and Vaccination "Pay Attention and Do Not Neglect Them": Lessons from HIV and Cancer Vaccine Trials | 2016 | 综述 | doi:10.3390/vaccines4030030；PMID 27608046 | MEDLINE 全名 Cheng, Liang；机构 UNC Lineberger | 无 | 仅书目 | [S10] |
| R3 | Modeling hepatitis B virus infection, immunopathology and therapy in mice | 2015 | 综述 | doi:10.1016/j.antiviral.2015.06.012；PMID 26099683 | MEDLINE 第一作者；机构 UNC Lineberger | 无 | 仅书目 | [S10] |
| R4 | Liver immune-pathogenesis and therapy of human liver tropic virus infection in humanized mouse models | 2013 | 综述 | doi:10.1111/jgh.12092；PMID 23855307 | MEDLINE 全名 Cheng, Liang；共同作者 Su, Lishan；共享机构 UNC Lineberger | 无 | 仅书目 | [S10] |

### 4.3 预印本

| 编号 | 原题 | 年份 | 类型 | DOI 或稳定链接 | 归属依据 | 版本关系 | 阅读深度 | 来源 |
|---|---|---|---|---|---|---|---|---|
| PP1 | Synchronized Latency Reversal and Immune Clearance by a Multifunctional Fusion Protein Enables HIV-1 Reservoir Reduction | 2025 | 预印本 | doi:10.64898/2025.12.10.693434v1 | 作者名单含 Liang Cheng；题名与期刊版对应 | 对应期刊版 P4 | 摘要 | [S15] |
| PP2 | TWO-SIGMA-G 预印本 | 2021 | 预印本 | doi:10.1101/2021.01.24.427979 | Crossref 将期刊版 P10 关联到该预印本 | 对应 P10；正文未打开 | 仅书目 | [S16] |

### 4.4 更正与撤稿

| 编号 | 原题 | 年份 | 类型 | DOI 或稳定链接 | 归属依据 | 版本关系 | 阅读深度 | 来源 |
|---|---|---|---|---|---|---|---|---|
| C1 | Correction to: Extracellular Microvesicles Released From Brain Endothelial Cells are Detected in Animal Models Of HIV-1 Signifying Unresolved Inflammation | 2021 | 更正 | doi:10.1007/s11481-021-10024-5；PMID 34596820 | 通告指向原文 P15 的作者与 DOI | 对应 P15；本次只核到通告书目，未逐句对照替换了哪些句子 | 仅书目 | [S10][S22] |
| C2 | Correction: Hepatitis B Virus Infection and Immunopathogenesis in a Humanized Mouse Model: Induction of Human-Specific Liver Fibrosis and M2-Like Macrophages | 2015 | 更正 | doi:10.1371/journal.ppat.1004718；PMID 25781615 | 通告指向原文 P37 的 DOI `10.1371/journal.ppat.1004032`；刊源 PLoS Pathog | 对应 P37；Crossref `updated-by` 类型 correction，日期 2015-03-17。本次只核到通告书目，未逐句对照替换了哪些句子 | 仅书目 | [S10][S24] |

截至 2026-12-21，OpenAlex 两条作者记录上的 works 撤稿标记为 0。`data/doi_check.tsv` 仅覆盖 OpenAlex 主记录 22 条，其 Crossref notice 栏为空。补检额外发现 C1 与 C2 两条更正。Immunity 2026、JCI 2017、CMI 2026、Molecular Therapy 2026 的 Crossref 记录未见更正通告。[S2][S3][S16][S22][S24]

### 4.5 待定同名

| 编号 | 原题 | 年份 | 类型 | DOI 或稳定链接 | 归属依据 | 版本关系 | 阅读深度 | 来源 |
|---|---|---|---|---|---|---|---|---|
| U1 | CD24-p53 axis suppresses diethylnitrosamine-induced hepatocellular carcinogenesis by sustaining intrahepatic macrophages | 2018 | 原创研究 | doi:10.1038/s41421-017-0007-9；PMID 29423273 | MEDLINE 全名 Cheng, Liang，共同作者有 Su, Lishan；作者与机构不是一一对应，Crossref 未给出机构，缺闭合的第二条独立机构链接 | 未知 | 仅书目 | [S10][S16] |

### 4.6 已排除

| 编号 | 原题 | 年份 | 类型 | DOI 或稳定链接 | 归属依据 | 版本关系 | 阅读深度 | 来源 |
|---|---|---|---|---|---|---|---|---|
| X1 | Mechanism of Berberine Ameliorating Severe Pneumonia by Targeting PTGS2 Inhibition to Regulate C-Type Lectin Receptor Pathway, Mitochondrial Function and Cellular Focalization | 2025 | 原创研究 | doi:10.1002/ddr.70178 | 他人作品：无锡第五医院结核科 Liang Cheng，ORCID `0009-0007-2529-2723`。曾被并入 OpenAlex `A5103964650` | 若曾误关联，已拆开 | 仅书目 | [S16][S23] |
| X2 | 磁共振成像在布鲁氏菌性脊柱炎早期诊断中的临床应用价值 | 2025 | 期刊文章 | doi:10.20267/j.issn.2096-3807.2025.03.028 | 无法核对：Crossref 404。曾出现在 OpenAlex `A5103964650` | 已拆开 | 仅书目 | [S2][S16] |
| X3 | （作者记录，非单篇） | — | 同名学者 | OpenAlex `A5100384261`；ORCID `0000-0001-6049-5293` | Brown / Indiana 泌尿病理方向 Liang Cheng，1747 works | — | 仅书目 | [S1] |
| X4 | （作者记录，非单篇） | — | 同名学者 | OpenAlex `A5028364292`；ORCID `0000-0001-5324-9094` | 纳米 / 光动力方向 Liang Cheng，418 works | — | 仅书目 | [S1] |
| X5 | Affinity-optimized bispecific CAR-T cells targeting HLA-G and CD70 for the treatment of clear cell renal cell carcinoma | 2026 | 原创研究 | doi:10.1136/jitc-2026-015799；PMID 42869577 | PubMed `Cheng L` + `Su L` 命中，但 MEDLINE 全名为 Cheng, Limin，机构广州 FineImmune；共同作者 Su, Lianpan | — | 仅书目 | [S10] |
| X6 | NIH RePORTER 19 条 PI 记录 | — | 基金记录 | NIH RePORTER 检索 | 全部在 Zhiliang Cheng / University of Pennsylvania 名下 | — | 仅书目 | [S17] |

PubMed `"Cheng L"[Author] AND "Su L"[Author]` 的 54 条中，其余机构落在其他单位的记录，按机构不符排除，不逐条展开。OpenAlex 姓名检索前 25 条里其余同名作者记录同样不并入本位档案。[S1][S10]

## 5. 未知项

- Scopus Author ID、ResearcherID、Google Scholar：未知，本次未查，日期 2026-12-21。
- 独立公开 CV 文件：未知，改用 SMART 教师页与 ORCID 公开履历，日期 2026-12-21。
- Immunity 2026 的 PMC 全文：无，Europe PMC 与 PMC 检索均为非开放 / 无 PMCID，日期 2026-12-21。
- GEO `GSE313153`、`GSE267253`、`GSE267255` 网页元数据：GEO HTML 遇 reCAPTCHA，未绕过，日期 2026-12-21。供体数只引用论文方法。
- Molecular Therapy 2026 全文图：PMC `PMC13673483` 处于 EMBARGO，pmc-release 日期 2027-10-07，日期 2026-12-21。
- Cell Press 全文页与 mmc1 补充 PDF：出现安全检查或 HTTP 403，未绕过；Immunity 正文改核出版社 PDF，日期 2026-12-21。
- Wuhan University MRI 页面：脚本因 robots.txt 拒绝；部分 URL 404，日期 2026-12-21。
- C1 更正通告替换了原文哪些句子：未知，只核到通告书目，日期 2026-12-21。
- C2 更正通告替换了原文哪些句子：未知，只核到通告书目，日期 2026-12-21。
- PP2 预印本正文：未打开，日期 2026-12-21。
- U1 的作者-机构对应：未知，日期 2026-12-21。

## 6. 来源

| 标签 | 地址或 DOI | 读到了什么 | 读于 | 备注 |
|---|---|---|---|---|
| S1 | https://api.openalex.org/authors?search=Liang+Cheng&per-page=25 | 前 25 条同名作者记录；未出现本位两条编号 | 2026-12-21 | 见 `data/openalex_search.md` |
| S2 | https://api.openalex.org/authors/A5103964650 | 主记录 22 works；含误并 | 2026-12-21 | 见 `data/openalex/summary.md` |
| S3 | https://api.openalex.org/authors/A5139300760 ；https://api.openalex.org/authors?filter=orcid:0009-0002-0669-5037 | 拆分记录 3 篇 2026 论文；ORCID 过滤得到两条编号 | 2026-12-21 | |
| S4 | https://api.openalex.org/works/https://doi.org/10.1172/JCI90745 | 该文 Liang Cheng 的 OpenAlex 作者编号为空 | 2026-12-21 | |
| S5 | https://pub.orcid.org/v3.0/0009-0002-0669-5037/record ；https://pub.orcid.org/v3.0/0009-0002-0669-5037/works | 8 个公开作品组；就业栏写武汉大学 | 2026-12-21 | 见 `data/orcid.md` |
| S6 | https://smart.org.cn/en/faculty/chengliang | 现职、履历、代表作 11 条 | 2026-12-21 | |
| S7 | https://smart.org.cn/smart-fellow/chengliang | 中文现职与代表作 11 条 | 2026-12-21 | |
| S8 | https://smart.org.cn/en/detail/1220.html | 2026 年 7 月加入 SMART；精选论文 7 条 | 2026-12-21 | |
| S10 | https://pubmed.ncbi.nlm.nih.gov/ ；E-utilities | PMID、DOI、PMCID、卷期、作者名单与机构 | 2026-12-21 | |
| S11 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5199717/ | JCI 2017 开放全文；Fig. 5 反弹计数 | 2026-12-21 | |
| S12 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13128924/ | CMI 2026 作者稿全文 | 2026-12-21 | |
| S13 | https://www.cell.com/immunity/abstract/S1074-7613(26)00050-6 | 在线日期、卷期、共同通讯 | 2026-12-21 | 全文页有安全检查，未绕过 |
| S14 | PubMed PMID 42528136；Europe PMC DOI 记录；PMC XML PMC13673483 | Molecular Therapy 2026 摘要；EMBARGO，pmc-release 2027-10-07 | 2026-12-21 | |
| S15 | https://www.biorxiv.org/content/10.64898/2025.12.10.693434v1 | 预印本题名、作者、摘要；2025-12-13 发布 | 2026-12-21 | |
| S16 | https://api.crossref.org/works/ ；`data/doi_check.tsv` | DOI、题名、notice / update 字段 | 2026-12-21 | |
| S17 | https://api.reporter.nih.gov/v2/projects/search | 19 条均属 Zhiliang Cheng | 2026-12-21 | |
| S18 | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE313153 等 | GEO HTML 遇 reCAPTCHA，未绕过 | 2026-12-21 | |
| S20 | doi:10.1016/j.immuni.2026.01.028 出版社 PDF | 图注、Table S1、STAR Methods、Limitations、GEO 登录号 | 2026-12-21 | |
| S21 | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1016/j.immuni.2026.01.028 | 非开放获取，无 PMC 全文；在线日期 2026-02-18 | 2026-12-21 | |
| S22 | https://api.crossref.org/works/10.1007/s11481-021-10008-5 | updated-by 指向更正 DOI `10.1007/s11481-021-10024-5` | 2026-12-21 | |
| S23 | https://api.crossref.org/works/10.1002/ddr.70178 ；https://pub.orcid.org/v3.0/0009-0007-2529-2723 | 无锡五院 Liang Cheng | 2026-12-21 | |
| S24 | https://api.crossref.org/works/10.1371/journal.ppat.1004032 ；https://api.crossref.org/works/10.1371/journal.ppat.1004718 ；https://pubmed.ncbi.nlm.nih.gov/25781615/ | P37 的 Crossref `updated-by` 指向更正 DOI `10.1371/journal.ppat.1004718`，类型 correction，日期 2015-03-17；PubMed PMID 25781615，刊源 PLoS Pathog | 2026-12-21 | |
