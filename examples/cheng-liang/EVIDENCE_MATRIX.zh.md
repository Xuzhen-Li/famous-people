# 证据核验表：Liang Cheng（程亮）

整理日期：2026-12-21，中国标准时间。用途：跨论文核对关键论点、限定可写进公开文字的表述、记录公开数据复核边界。
范围：已打开的公开论文、公开补表、公开数据入口和公开机构页。下面每一条都以 [S3] 这样的来源标签结尾，或者写明未知。

本文件与公开人物档案 `PROFILE.zh.md` 分开维护：逐图核验、安全表述、公开数据复核和合作关系分档写在这里，身份与履历仍写在 `PROFILE.zh.md`。论文检索范围和原题归档写在 `PAPERS.zh.md`。本文件不运行 `check_profile.py`。读过的每篇论文、每张图、每份补表和每个公开数据页，都在第 7 节登记为 S1、S2……，写明地址、读到了什么、哪一天读的。

## 0. 来源四层声明与冲突仲裁规则

本示例严格只基于已公开发表的原始研究、公开综述或 Preview，以及公开数据库元数据。不含未发表数据，也不含个人课题方案。

| 来源层 | 这一层是什么 | 可以支持什么 | 不能当成什么 |
|---|---|---|---|
| 原始研究 | 已发表论文的正文、图、补表、方法；本表示范用 Lu et al., Immunity 2026；Cheng et al., JCI 2017；Cheng et al., CMI 2026；Luo et al., Molecular Therapy 2026 摘要 | 该研究在其材料、比较和读出范围内直接报告的结果 | 另一项研究的重复，或该团队尚未发表的后续 |
| 综述 | 综述、观点或同刊 Preview，例如 López-Hernández 与 Dalod, Immunity 2026 | 作者如何归纳已有文献；可用来找原始出处 | 独立实验证据；综述转述不能代替打开原图 |
| 个人学习笔记 | 自己的读书笔记、中文解读、课堂记录 | 帮助自己记住问题和下一步要核对的图号 | 可引用的证据；笔记复述原始研究不算第二次测量 |
| 课题讨论稿 | 尚未作为公开档案发布的方案、提纲或讨论记录 | 待检验的比较和需要向团队确认的条件 | 已发表事实，或可写入 `PROFILE.zh.md` 的公开记录 |

冲突仲裁：

- 更正图与本地旧版冲突时：以出版社更正通告及其替换后的图或文字为准。本地旧版保留备查，并在对应论文的 `文件说明.md` 写明本地版本与引用口径。通告未涉及的图，仍按当前引用口径的正文版本核对。截至 2026-12-21，本表核过的四篇主论文未见更正通告。
- 未测留白：实验没有测量的项目保持空白，并写「未测」。空白表示没有数据，计数时不填 0，也不把未测写成阴性结果。Immunity 2026 的免疫肽组因细胞稀有未做，按未测留白。
- 正文与中文解读：中文解读、学习笔记和讨论稿对同一篇论文的复述，与该篇正文属于同一来源层的再表述，不算独立重复。独立重复需要另一套材料、另一次实验或另一项已发表研究，并在表中写明独立重复单位。
- 预印本与期刊版冲突时：写明两版日期和差异所在的图或段落；对外引用默认采用论文库卡片声明的引用口径。Molecular Therapy 2026 本次只读摘要，预印本与期刊摘要都报告 PLWH PBMC 中 replication-competent HIV-1 DNA 下降 93.8%；图级差异未核。
- 机构宣传句与论文 Limitations 冲突时：以论文正文和 Limitations 为准。SMART 页面写 DC2hm “enforces peripheral tolerance”；Immunity 2026 Limitations 写明 AIRE/TRA 相关的外周耐受直接证据仍属 circumstantial。公开文字跟论文走。

本表采用的默认口径：期刊正式版；若有更正，以更正后文本为准。日期：2026-12-21。

## 1. 跨论文逐图核验与安全表述总表

只填 100% 公开已发表、且本次实际核过的条目。只读到摘要的论文，不补图号、样本数或摘要未给出的机制。

| 编号 | 关键论点 | 论文与图号或补表（附版本） | 物种、组织与独立重复单位（n） | 比较与对照 | 证据局限与未排除解释 | 安全表述 | 禁写红线 |
|---|---|---|---|---|---|---|---|
| E1 | 人脾中存在 IL-7Rα+CCR7+ 的 DC2hm，频率很低 | Lu et al., Immunity 2026；Fig. 1、Fig. 2G、Figs. S3L–S3M；期刊正式版 | 人脾细胞；Figs. S3L n=10 名成人供体；Figs. S3M 人源化鼠 n=7 | 流式比较各 DC 亚群占脾细胞比例 | Table S1 共 15 名供体，全部 Male，年龄 19–69；脾切除后 4°C 保存，12–24 h 内处理；未纳入女性样本 | 在该文检测的成人创伤脾和人源化鼠中，IL-7Rα+CCR7+ DC2hm 约占脾细胞 0.02% | 把 0.02% 写成全人群、女性或健康稳态脾的通用频率 |
| E2 | mIHC 显示 DC2hm 位于白髓 PALS / T 细胞区，并与 CD3+FOXP3+ Treg 空间共定位 | Lu et al., Immunity 2026；Fig. 2H、Figs. S3N–S3P、Fig. 4M；期刊正式版；方法为 Opal mIHC | 人脾切片；Table S1 标明 mIHC 见于 Donor 23 与 Donor 25 | 同一切片上 DC2hm 标记与 CD3+FOXP3+ 的空间关系 | 空间邻近只支持该切片、该标记和该定量下两者靠近；本文是 mIHC/Opal，不是空间转录组 | 在 Donor 23 与 Donor 25 的脾切片 mIHC 中，DC2hm 见于白髓 PALS / T 细胞区，并与 CD3+FOXP3+ Treg 空间共定位 | 把空间邻近写成体内诱导 Treg 的因果；把 mIHC 写成空间转录组证据 |
| E3 | 异体 naive CD4+ T 共培养下，DC2hm 提高 FOXP3+CD25+ 比例与数量 | Lu et al., Immunity 2026；Fig. 4C–E、Fig. 4I；期刊正式版 | 人脾分选 DC 与异体 naive CD4+ T；共培养含 rhIL-2 10 U/mL | DC2hm 对 cDC2 或其他 DC 亚群；读出为 FOXP3+CD25+ 频率与数量 | 全文未见经典 Treg suppression assay；Limitations 写明 AIRE/TRA 相关外周耐受直接证据仍属 circumstantial | 在该文异体 naive CD4+ T 共培养、含 rhIL-2 10 U/mL 的条件下，DC2hm 组 FOXP3+CD25+ 细胞比例与数量上升 | 把 FOXP3+CD25+ 标记上升写成已证实的抑制功能或功能性稳定耐受；把机构宣传句当成已证实结论 |
| E4 | DC2hm 转录组与 AIRE 表达被测量，抗原呈递直接证据未测 | Lu et al., Immunity 2026；Fig. 5A、Fig. 5C、Fig. 5F；期刊正式版 | Fig. 5A/F bulk RNA-seq n=4 供体；Fig. 5C AIRE RT-qPCR 图注写 3 名供体中展示 1 名 | cDC2 对 DC2hm | 免疫肽组因细胞稀有未做，Limitations 写约需 5×10^8 细胞；Fig. 5C 只展示 1/3 供体 | bulk RNA-seq（n=4）显示 DC2hm 与 cDC2 转录差异；AIRE RT-qPCR 图注写 3 名供体中展示 1 名。免疫肽组未测 | 把转录或 AIRE 表达写成已经完成的抗原呈递直接证据；把未测免疫肽组写成阴性或阳性结果 |
| E5 | 外加 TSLP 足以引出 DC2hm 样表型；生理稳态下 TSLP 必要性未结论性验证 | Lu et al., Immunity 2026；Fig. 7C、Fig. 7N–V、Fig. 3H–I；期刊正式版 | 体外 TSLP 50 ng/mL；人源化鼠 rhTSLP 1 mg/kg i.p.，Fig. 7N–V n=8 vs n=8；STAT5 抑制剂 100 μM sc-355979 | TSLP 对 PBS 或未刺激对照；STAT5 抑制剂对溶剂对照 | Fig. 7C 为总 STAT5 Western blot，正文与图注未见 pSTAT5；Limitations 写明因人组织操作限制，未能结论性验证 TSLP 在生理稳态中的必要性 | 外加 TSLP 在该文体外与人源化鼠条件下足以引出 DC2hm 样读出；STAT5 抑制剂处理后 Fig. 3H–I 同步报告存活下降。生理稳态下 TSLP 必要性未证 | 把 Fig. 7C 写成 pSTAT5；把外加 TSLP 的充分性写成生理必要性已证 |
| E6 | cART 下阻断 IFNAR 推迟停药后病毒反弹，并降低部分组织病毒库指标 | Cheng et al., JCI 2017；Fig. 5、Table 1；期刊正式版 / PMC5199717 | HIV-1 感染人源化鼠；Fig. 5 n=18 对照 vs n=11 IFNAR 阻断 | cART + 对照抗体 对 cART + α-IFNAR1 | 第 3 周两组反弹动物的病毒载量达到同一水平；模型是人源化鼠，不是临床试验 | 在该文人源化鼠、cART 条件下，IFNAR 阻断推迟停药后反弹：第 3 周对照组 18/18 反弹，IFNAR 阻断组 8/11 反弹；并降低部分组织病毒库指标 | 写成彻底清除或治愈 HIV |
| E7 | IFNAR 阻断降低病毒库依赖 CD8+ T 细胞，并伴随线粒体氧化磷酸化与 2-DG 代谢重编程 | Cheng et al., CMI 2026；Fig. 1–6；期刊正式版 / PMC13128924 作者稿 | 人源化鼠为主；部分读出来自 PLWH PBMC 体外实验 | α-IFNAR 对同型对照；α-IFNAR + CD8 清除；2-DG 对溶剂对照 | 论文写明人源化鼠局限，并指出关键发现仍需猴模型和临床试验确认 | 在该文人源化鼠实验中，IFNAR 阻断降低病毒库依赖 CD8+ T 细胞；2-DG 重编程与线粒体氧化磷酸化读出相关。PLWH 材料限于文中报告的体外或 ex vivo 条件 | 直接外推为临床疗效或人体治疗方案 |
| E8 | 摘要报告 PLWH PBMC 中 replication-competent HIV-1 DNA 下降 93.8% | Luo et al., Molecular Therapy 2026；仅摘要；PMID 42528136；PMC13673483 禁运至 2027-10-07 | 摘要写 PLWH PBMC；样本数与图号摘要未给出，本次未核 | 摘要未给出可核对的对照细节 | 阅读深度为摘要层；未做逐图核验 | 期刊摘要报告：在 PLWH 的 PBMC 中，该融合蛋白使 replication-competent HIV-1 DNA 下降 93.8% | 补写未核对的图号、样本数或摘要未给出的机制细节 |

核验状态（与上表同一编号）：

| 编号 | 阅读深度 | 本地文件与版本 | 核验日期 | 来源 |
|---|---|---|---|---|
| E1 | 逐图核验 | 相对路径示例 `papers/Homeostatic maturation programs drive human cDC2s into a tolerogenic state/publisher.pdf`；出版社 PDF | 2026-12-21 | [S1] |
| E2 | 逐图核验 | 同上 | 2026-12-21 | [S1] |
| E3 | 逐图核验 | 同上 | 2026-12-21 | [S1] |
| E4 | 逐图核验 | 同上 | 2026-12-21 | [S1] |
| E5 | 逐图核验 | 同上 | 2026-12-21 | [S1] |
| E6 | 全文 | PMC 全文 `https://pmc.ncbi.nlm.nih.gov/articles/PMC5199717/` | 2026-12-21 | [S2] |
| E7 | 全文 | PMC 作者稿 `https://pmc.ncbi.nlm.nih.gov/articles/PMC13128924/` | 2026-12-21 | [S3] |
| E8 | 摘要 | PubMed / Europe PMC 摘要；PMC 全文禁运，未打开 | 2026-12-21 | [S4] |

## 2. 因果与机制边界检查清单

- [x] 外加信号的充分性，与去除自然信号的必要性，分开写。E5：外加 TSLP 只支持该实验条件下的充分性；论文 Limitations 写明生理必要性未结论性验证。E6/E7：IFNAR 阻断是干预实验，结论仍限于人源化鼠或文中报告的体外条件。
- [x] 空间邻近或共定位，只支持在该切片、该标记和该定量方法下两者靠近。E2：Fig. 4M 的 mIHC 共定位不写成诱导。
- [x] 转录水平上升，或表型标记上升，只支持该读出在该条件下升高。E3：FOXP3+CD25+ 上升不写成已证明的抑制功能。E4：AIRE 与 TRA 转录不写成已完成的抗原呈递。
- [x] 两项研究在物种、组织、取材时间、处理或读出上不同时，差异先记为研究间差异。E1 的人脾与人源化鼠频率、E6/E7 的人源化鼠与 PLWH 体外材料，都不直接写成同一组织效应。

本表已检查的论点编号：E1, E2, E3, E4, E5, E6, E7, E8
仍待补实验或仍待打开原图的边界：E4 免疫肽组未测；E5 生理 TSLP 必要性未证；E8 Molecular Therapy 全文图未打开；E3 经典 Treg suppression assay 全文未见。

## 3. 跨领域切入概念对照区（可选）

面向从非免疫或计算生物学进入树突状细胞与免疫耐受领域的读者。类比只帮助入门。

| 读者原领域概念 | 目标领域对应概念 | 可迁移技能 | 不成立的类比 | 阅读顺序与自测题 |
|---|---|---|---|---|
| 单细胞聚类得到的稀有状态 | 人脾 cDC2 经稳态成熟形成的 DC2hm；流式对应 IL-7Rα+CCR7+ | 把聚类标签回对到蛋白标记、频率和供体表 | 把计算簇直接当成已证明的功能细胞群 | 先读 Immunity 2026 Fig. 1 与 Fig. 2G；自测：去掉 Table S1 的供体性别与取材条件，频率句还能推广到谁？ |
| 空间邻近或共表达模块 | mIHC 上 DC2hm 与 CD3+FOXP3+ Treg 的邻近 | 核对切片编号、标记组合和定量方法 | 把邻近写成诱导或维持 | 核 Fig. 2H、Figs. S3N–S3P、Fig. 4M；自测：若只有共定位、没有干预，因果句还成立吗？ |
| 表型标记上升 | 共培养后 FOXP3+CD25+ 比例与数量上升 | 区分标记、数量和抑制实验 | 把 FOXP3 标记写成已完成的 Treg 抑制功能 | 核 Fig. 4C–E 与 Fig. 4I；自测：本文有没有经典 suppression assay？ |
| 通路激活或总蛋白印迹 | TSLP–STAT5 轴；Fig. 7C 为总 STAT5 | 区分外加配体、抑制剂和生理敲除 | 把总 STAT5 写成 pSTAT5；把充分性写成必要性 | 核 Fig. 7C、Fig. 7N–V、Fig. 3H–I 与 Limitations；自测：外加 TSLP 之后，还缺哪一类去除实验？ |
| 受体阻断后的表型恢复 | IFNAR 阻断后人源化鼠免疫读出与病毒库指标变化 | 把干预、时间点和模型边界写进句子 | 把推迟反弹写成治愈；把人源化鼠结果写成临床疗效 | 先读 JCI 2017 Fig. 5，再读 CMI 2026 Fig. 1–6；自测：第 3 周 8/11 仍反弹，能否写成清除？ |

阅读顺序：1. Lu et al., Immunity 2026 的 Fig. 1、Fig. 2G–H、Fig. 4、Fig. 5、Fig. 7 与 Limitations；2. López-Hernández 与 Dalod 的同刊 Preview；3. Cheng et al., JCI 2017 Fig. 5；4. Cheng et al., CMI 2026 Fig. 1–6 与 Discussion 中的模型局限；5. Molecular Therapy 2026 只读摘要，等 PMC 解禁后再核图。
自测题：E2 若只保留 mIHC 共定位、去掉任何干预或时间顺序证据，公开文字最多能写到哪一句？E6 第 3 周对照 18/18、阻断组 8/11，安全表述为什么停在「推迟反弹」？

## 4. 公开数据与补表有限复核记录表

复核范围是独立公开元数据的有限核对，加上 Immunity 2026 单篇内补表与正文对照。原始大矩阵未下载、未复算。

| 编号 | 数据源 URL 或编号 | 复核脚本或方法 | 复核类型 | 复核结果 | 可支持判断 | 不可外推边界 | 来源 |
|---|---|---|---|---|---|---|---|
| D1 | https://api.openalex.org/authors/A5103964650 | 手工核对该记录 works 列表与 `data/openalex/summary.md` | 独立公开元数据 | 22 works；含 2 篇误并；撤稿标记 0 | 书目可用来找漏项和误并；不能当干净产出总数 | OpenAlex 计数不等于真实产出总数 | [S5] |
| D2 | https://api.openalex.org/authors/A5139300760 | 手工核对该拆分记录 3 篇 2026 论文 | 独立公开元数据 | Immunity 2026、Cell Insight 2026、Molecular Therapy 2026 | 同一 ORCID 下存在拆分编号 | 3 不是完整 2026 产出，也不能与 22 直接相加 | [S6] |
| D3 | `data/doi_check.tsv`；https://api.crossref.org/works/ | 对照 DOI、题名、notice 栏 | 独立公开元数据 | 主表 22 条中 21 条在 Crossref，1 条 404；notice 栏为空 | 主检索集未见 Crossref 更正通告 | 补检另发现 2 条更正（C1、C2），见 `PAPERS.zh.md`；主表 0 不等于全部作品 0 | [S7] |
| D4 | https://pub.orcid.org/v3.0/0009-0002-0669-5037/works | 阅读 ORCID 公开作品 API | 独立公开元数据 | 8 个公开作品组 | 可用于锁定身份和补 OpenAlex 漏文 | 8 不是完整论文清单；就业栏未写 SMART 现职 | [S8] |
| D5 | GEO GSE313153 / GSE267253 / GSE267255 | 尝试打开 GEO HTML；对照论文 Key resources | 独立公开元数据 | GEO HTML 遇 reCAPTCHA，未绕过；登录号与供体数引自论文 | 论文登记了这些入口 | 未下载原始矩阵，不作新的生物学结论；GEO 网页元数据本次未核成 | [S1][S9] |
| D6 | Immunity 2026 Table S1 与正文频率句 | 对照 Table S1 供体、Fig. 2G / Figs. S3L–S3M 图注 | 单篇内补表校验 | Table S1 为 15 名 Male 供体；频率句写 10 名成人供体 | 单篇内供体表与频率句可以分开引用 | 单篇内一致不能当成独立队列重复 | [S1] |

复核类型说明：

- 单篇内补表校验：Immunity 2026 的 Table S1 与正文、图注对照。
- 独立公开元数据：OpenAlex、Crossref、ORCID、GEO 入口状态；这些库的样本与原文样本是否同一批，本次未用原始矩阵核对。

## 5. 合作关系三档核验表

三档分开填。只有第 5.1 档可以写「在该论文中合作过」。

### 5.1 已发表共同署名

| 编号 | 对方姓名（公开署名） | 论文 DOI | 本人作者位次 | 对方作者位次 | 通讯或贡献声明 | 可写的句子 | 来源 |
|---|---|---|---|---|---|---|---|
| A1 | Lishan Su | doi:10.1172/JCI90745 | 共同第一作者 | 通讯作者 | PMC 页：Address correspondence to Lishan Su 或 Liguo Zhang | 在该论文中合作过 | [S2] |
| A2 | Lishan Su | doi:10.1126/scitranslmed.adr3930 | 中间作者 | SMART 代表作名单标通讯 | 本次只核书目与机构名单，未重读贡献声明全文 | 在该论文中合作过 | [S10] |
| A3 | Lishan Su | doi:10.1038/s41423-026-01398-8 | 第一作者兼通讯 | 通讯作者 | PMC 作者稿：Correspondence to Liang Cheng or Lishan Su | 在该论文中合作过 | [S3] |
| A4 | Qing Zhang | doi:10.1016/j.immuni.2026.01.028 | 末位作者、共同通讯、Lead contact | 共同通讯 | 出版社 PDF：Correspondence 列出 Qing Zhang、Li Wang、Liang Cheng | 在该论文中合作过 | [S1] |
| A5 | Li Wang | doi:10.1016/j.immuni.2026.01.028 | 末位作者、共同通讯、Lead contact | 共同通讯 | 同上 | 在该论文中合作过 | [S1] |
| A6 | Haisheng Yu | doi:10.1172/JCI90745 | 共同第一作者 | 共同作者 | 通讯作者为 Lishan Su 与 Liguo Zhang；Yu 在作者名单中 | 在该论文中合作过 | [S2] |
| A7 | Haisheng Yu | doi:10.1038/s41423-026-01398-8 | 第一作者兼通讯 | 共同作者 | 通讯为 Liang Cheng 或 Lishan Su | 在该论文中合作过 | [S3] |
| A8 | Haisheng Yu | doi:10.1016/j.ymthe.2026.07.048 | 末位作者兼通讯 | 共同通讯 | SMART 英文教师页名单标 H Yu*、L Cheng*；Europe PMC 记录 Yu 与 Cheng 为电子通讯地址作者 | 在该论文中合作过 | [S4][S10] |
| A9 | Liguo Zhang | doi:10.1172/JCI90745 | 共同第一作者 | 通讯作者 | PMC 页通讯声明见 A1 | 在该论文中合作过 | [S2] |
| A10 | Hanjie Li | doi:10.1016/j.immuni.2026.01.028 | 末位作者、共同通讯 | 共同作者 | 作者名单列出 Hanjie Li；通讯为 Zhang、Wang、Cheng | 在该论文中合作过 | [S1] |

`data/network/coauthors.tsv` 由 OpenAlex 主记录 `A5103964650` 的 22 works 生成；其中 Lishan Su 共同署名 14 篇，因拆分与缺作者 ID 而低于全部合作论文数。Guangming Li 在该表拆成 `A5100635449`（3 篇，2016–2019）与 `A5100635454`（2 篇，2019–2021）；合并前不加总。[S11]

### 5.2 主题重叠

| 编号 | 对方姓名或团队（公开来源） | 对方论文 DOI | 重叠的科学问题 | 比较阅读要核对的差异 | 来源 |
|---|---|---|---|---|---|
| T1 | Abel López-Hernández 与 Marc Dalod | doi:10.1016/j.immuni.2026.04.010 | 人 cDC2 是否在稳态下发生耐受相关成熟 | Preview 是评论，不是独立实验；核它如何转述 Lu et al. 的 TSLP 与耐受句 | [S12] |
| T2 | Ardouin 等，Immunity 2016 | doi:10.1016/j.immuni.2016.07.019 | 树突状细胞稳态成熟与耐受 / 免疫原性成熟的分子变化 | 小鼠胸腺与外周 vs 人脾 cDC2；物种与组织不同，差异先记为研究间差异 | [S1] |
| T3 | Bosteels 与 Janssens, Nat. Rev. Immunol. 2025 | doi:10.1038/s41577-024-01079-5 | 稳态树突状细胞成熟的综述框架 | 综述转述不能代替打开 Immunity 2026 原图 | [S1] |

### 5.3 方法参照

| 编号 | 对方姓名或团队（公开来源） | 对方论文 DOI | 参照的方法 | 技术对照要核对的条件 | 来源 |
|---|---|---|---|---|---|
| M1 | Brown et al., Cell 2019 | doi:10.1016/j.cell.2019.09.035 | Immunity 2026 引用的人脾 DC scRNA-seq，GEO GSE137710 | 公共数据重分析不等于共享样本；核组织、平台和供体来源 | [S1] |
| M2 | Tabula Sapiens Consortium, Science 2022 | doi:10.1126/science.abl4896 | Immunity 2026 引用的多器官单细胞图谱，GEO GSE201333 | 图谱重分析不等于共享脾样本 | [S1] |
| M3 | He et al., J. Allergy Clin. Immunol. 2020 | doi:10.1016/j.jaci.2020.01.042 | Immunity 2026 引用的人皮肤 scRNA-seq，GEO GSE147424 | 皮肤图谱不能直接替代脾 DC 测量 | [S1] |
| M4 | Rojahn et al., J. Allergy Clin. Immunol. 2020 | doi:10.1016/j.jaci.2020.03.041 | Immunity 2026 引用的人皮肤 scRNA-seq，GEO GSE153760 | 同上 | [S1] |

### 5.4 未发表合作与现职核验

| 项目 | 内容 | 查阅日期 | 状态 | 来源 |
|---|---|---|---|---|
| 研究对象现职 | SMART 人类免疫学研究所 Principal Investigator / 高级研究员；新闻写 2026 年 7 月加入 | 2026-12-21 | 已按官网记录 | [S10][S13] |
| 对方现职（如需填写） | 本次未逐一打开合作者当日机构页 | 2026-12-21 | 未查 | — |
| 历史论文署名 | Immunity 2026 署武汉大学；Molecular Therapy 2026 同时署武汉大学与 SMART。现职不回写到旧论文 | 2026-12-21 | 已按发表时署名记录 | [S1][S4] |
| 未发表合作 | 未查 | 2026-12-21 | [待确认] | — |
| 未发表进展 | 不把讨论中的结果写成已完成 | 2026-12-21 | [待确认] | — |

## 6. 未知项

- Immunity 2026 PMC 全文：无，日期 2026-12-21。
- GEO 网页元数据：reCAPTCHA，未绕过，日期 2026-12-21。
- Molecular Therapy 2026 全文图：PMC 禁运至 2027-10-07，日期 2026-12-21。
- JCI 2017 补充材料 PDF：未逐页打开，日期 2026-12-21。
- 合作者当日现职页：未逐一打开，日期 2026-12-21。
- 未发表合作与未发表进展：[待确认]，日期 2026-12-21。

## 7. 来源

| 标签 | 地址或 DOI | 读到了什么 | 读于 | 备注 |
|---|---|---|---|---|
| S1 | doi:10.1016/j.immuni.2026.01.028 出版社 PDF | 图注、Table S1、STAR Methods、Limitations、参考文献 DOI | 2026-12-21 | |
| S2 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5199717/ | JCI 2017 Fig. 5、Table 1、通讯声明 | 2026-12-21 | |
| S3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13128924/ | CMI 2026 Fig. 1–6、通讯、Discussion 局限 | 2026-12-21 | |
| S4 | PubMed PMID 42528136；Europe PMC；PMC XML PMC13673483 | 摘要 93.8%；EMBARGO 至 2027-10-07；SMART 署名 | 2026-12-21 | |
| S5 | https://api.openalex.org/authors/A5103964650 | 22 works；误并与撤稿标记 | 2026-12-21 | |
| S6 | https://api.openalex.org/authors/A5139300760 | 3 篇 2026 论文 | 2026-12-21 | |
| S7 | `data/doi_check.tsv`；Crossref API | 主表 notice 为空；1 条 404 | 2026-12-21 | |
| S8 | https://pub.orcid.org/v3.0/0009-0002-0669-5037/works | 8 个公开作品组 | 2026-12-21 | |
| S9 | GEO HTML `GSE313153` 等 | reCAPTCHA，未绕过 | 2026-12-21 | |
| S10 | https://smart.org.cn/en/faculty/chengliang | 现职与代表作名单 | 2026-12-21 | |
| S11 | `data/network/coauthors.tsv` | 主记录合作计数；Guangming Li 拆分 | 2026-12-21 | |
| S12 | doi:10.1016/j.immuni.2026.04.010 ；PMID 42119363 | Preview 作者与摘要 | 2026-12-21 | |
| S13 | https://smart.org.cn/en/detail/1220.html | 2026 年 7 月加入 SMART | 2026-12-21 | |
