# Paper archive: Liang Cheng (程亮)

Prepared: 2026-12-21, China Standard Time. Purpose: exhaustive paper list, version and correction check, and a base for evidence review.
Scope: public bibliographic records, public full-text entry points and public correction notices only. Every line below ends with a source tag such as [S3], or says unknown.

Keep this file separate from the full profile `PROFILE.en.md`: search coverage, original-title filing, version statements and reading depth live here; identity, career and public presence stay in `PROFILE.en.md`. Do not run `check_profile.py` on this file. Add each database page, institution page, paper page and correction notice you read to section 6 as S1, S2 and so on, with the address, what you read there, and the day you read it.

## 0. Metadata

| Item | Value | Source |
|---|---|---|
| Subject of this archive | Liang Cheng (程亮); this archive holds only works attributed to this person | [S6][S7] |
| Search date | 2026-12-21, China Standard Time | [S1] |
| Name variants | Liang Cheng; Cheng Liang; 程亮; PubMed form Cheng L | [S6][S10] |
| Institutions over time | 2006–2011 Ph.D., Institute of Biophysics, Chinese Academy of Sciences; 2011–2020 UNC-Chapel Hill; 2020–2026 Medical Research Institute, Wuhan University; from July 2026, Shenzhen Medical Academy of Research and Translation (SMART). When the person moved, check the byline on that paper | [S6][S7][S8] |
| ORCID | 0009-0002-0669-5037 | [S5] |
| OpenAlex author id | Two ids share that ORCID: `A5103964650` (22 works) and `A5139300760` (3 papers dated 2026). Keep both; do not add the counts before a merge | [S2][S3] |
| Other author IDs | PubMed name form `Cheng L`; Scopus Author ID and ResearcherID not checked | [S10] |
| Why these IDs are one person | (1) The SMART English and Chinese faculty pages name the same person and list the same representative papers, including Immunity 2026 and JCI 2017; (2) ORCID `0009-0002-0669-5037` lists `10.1172/jci90745`; (3) an OpenAlex ORCID filter returns only those two author ids; (4) Molecular Therapy 2026 lists Wuhan University and SMART and sits on the split OpenAlex id | [S3][S5][S6][S14] |

A name search is not the starting point. OpenAlex `search=Liang+Cheng&per-page=25` returned 25 author rows, and neither `A5103964650` nor `A5139300760` was among them. The lock is a known DOI (Immunity 2026, JCI 2017) plus ORCID `0009-0002-0669-5037`, then a cross-check of the 8 public ORCID work groups, PubMed/PMC, Crossref (`data/doi_check.tsv`) and the SMART representative-paper lists. [S1][S3][S5][S6][S16]

## 1. Search scope and coverage counts

As of 2026-12-21, works were confirmed in the sources below. A curated lab list, a single author-record works count, or one name search is not a complete set.

### 1.1 Search sources

| Search source | Query or ID | Date | Hits | Truncation or access failure |
|---|---|---|---|---|
| OpenAlex name search | `https://api.openalex.org/authors?search=Liang+Cheng&per-page=25` | 2026-12-21 | 25 author rows | first 25 only; this immunologist was not among them |
| OpenAlex author record | `A5103964650` | 2026-12-21 | 22 works | none; includes mis-merged records, see 4.6 |
| OpenAlex split record | `A5139300760` | 2026-12-21 | 3 works | none |
| OpenAlex ORCID filter | `orcid:0009-0002-0669-5037` | 2026-12-21 | 2 author records | none |
| PubMed | `Cheng L[Author] AND Su L[Author] AND HIV` | 2026-12-21 | 28 | none; same-name noise remains and needs an institution check |
| PubMed | `"Cheng L"[Author] AND "Su L"[Author]` | 2026-12-21 | 54 | none; includes other Cheng L / Su L pairs |
| PubMed | named DOI list | 2026-12-21 | PMIDs in section 4 | none |
| PMC | `Cheng L[Author] AND Su L[Author] AND HIV` | 2026-12-21 | 32 | none; same-name noise remains and needs an institution check |
| Europe PMC | `DOI:10.1016/j.immuni.2026.01.028` | 2026-12-21 | 1 | not open access; no PMC full text |
| Europe PMC | `DOI:10.1016/j.ymthe.2026.07.048` | 2026-12-21 | 1 | record marked not open access |
| PMC | `PMC5199717`; `PMC13128924` | 2026-12-21 | 2 open full texts | none |
| PMC | Immunity 2026 DOI | 2026-12-21 | 0 | no PMC full text |
| PMC | Molecular Therapy 2026 DOI | 2026-12-21 | 1 (PMC13673483) | XML marked EMBARGO; pmc-release date 2027-10-07; full text not opened |
| Crossref | DOIs in `data/doi_check.tsv`, plus split-id and follow-up DOIs | 2026-12-21 | 22 in the main table; 21 in Crossref, 1 HTTP 404 | `10.20267/j.issn.2096-3807.2025.03.028` returned 404 |
| Public CV | no independent public CV file found | 2026-12-21 | not checked | used SMART faculty pages and the public ORCID record |
| Institution page | `https://smart.org.cn/en/faculty/chengliang` | 2026-12-21 | 11 representative papers | curated list, not a complete set |
| Institution page | `https://smart.org.cn/smart-fellow/chengliang` | 2026-12-21 | 11 representative papers | list differs from the English page |
| Institution page | `https://smart.org.cn/en/detail/1220.html` | 2026-12-21 | 7 selected papers | news-page selection |
| Preprints | bioRxiv `10.64898/2025.12.10.693434v1` | 2026-12-21 | 1 | none |
| ORCID public works | `https://pub.orcid.org/v3.0/0009-0002-0669-5037/works` | 2026-12-21 | 8 public work groups | HTML page once returned HTTP 403; API readable |
| GEO | `GSE313153`, `GSE267253`, `GSE267255` | 2026-12-21 | 3 entry points | GEO HTML showed reCAPTCHA; not bypassed |
| NIH RePORTER | PI last name Cheng, first name Liang | 2026-12-21 | 19 | all 19 under Zhiliang Cheng |
| Scopus / Google Scholar | — | 2026-12-21 | not checked | this demonstration cross-checks OpenAlex, ORCID, PubMed, Crossref and institution pages |

### 1.2 Counts reported separately

Report the numbers below separately. An OpenAlex works count on one author id is not a true output total.

| Count | Number | Definition (with date) | Source |
|---|---|---|---|
| Retrieved records | 173 | Work-level source hits, duplicates included: OpenAlex 22+3, ORCID 8, PubMed 54, PMC 32, Crossref main table 22, SMART English 11, Chinese 11, news 7, bioRxiv 1, Europe PMC 2. The 25 name-search rows are author records and are not added here. The PubMed HIV subset of 28 sits inside the 54 and is not added again. As of 2026-12-21 | [S1]–[S16] |
| Deduplicated confirmed works | 51 | Section 4.1: 43 rows (38 journal original-research papers + 5 conference abstracts) + section 4.2: 4 reviews + section 4.3: 2 preprints + section 4.4: 2 correction notices. That is 43+4+2+2=51. DOI-normalized deduplication. 22+3 on OpenAlex cannot be added as a confirmed total. As of 2026-12-21 | [S2][S3][S10] |
| Preprint–journal pairs | 2 | Verified: Molecular Therapy 2026 `10.1016/j.ymthe.2026.07.048` matches bioRxiv `10.64898/2025.12.10.693434v1` (posted 2025-12-13). Crossref links the TWO-SIGMA-G journal paper to `10.1101/2021.01.24.427979`; the preprint text was not opened, and the pair is recorded from Crossref `has-preprint` | [S14][S15][S16] |
| Corrections and retractions | 2 correction notices; 0 retractions | `data/doi_check.tsv` covers only the 22 DOIs on the OpenAlex main record: Crossref notice column empty; OpenAlex `is_retracted` False; retractions 0. Follow-up found 2 extra corrections: C1 `10.1007/s11481-021-10024-5` (matches P15) and C2 `10.1371/journal.ppat.1004718` (matches P37). Crossref `new_version` on PLoS Pathogens `10.1371/journal.ppat.1009025`, `10.1371/journal.ppat.1006505` and `10.1371/journal.ppat.1006819` points to the same DOI and is treated as a publisher version record, not a retraction | [S16][S22][S24] |
| Unresolved same-name records | 1 | Cell Discovery 2018: MEDLINE full name Cheng, Liang and co-author Su, Lishan, but authors and affiliations are not in one-to-one order, and Crossref gave no affiliation | [S10][S16] |
| Excluded | 6 main exclusions, plus remaining institution-mismatched rows in the 54 PubMed hits | another person's work, item that could not be checked, or institution mismatch. Main exclusions in 4.6 | [S1][S16][S23] |
| Actual reading-depth coverage | 51 | bibliography only 45; abstract 3; full text 2; figure-by-figure check 1. That is 45+3+2+1=51. As of 2026-12-21. A bibliographic hit is not a reading | [S11][S12][S14][S20] |

Reading-depth breakdown (same date as "Actual reading-depth coverage" above):

| Reading depth | Papers | Note |
|---|---|---|
| Bibliography only | 45 | title, year, venue, DOI or PMID, and affiliation checked only |
| Abstract | 3 | Molecular Therapy 2026 journal abstract; matching bioRxiv abstract; Vaccines 2024 review abstract |
| Full text | 2 | Cheng et al., JCI 2017, PMC `PMC5199717`; Cheng et al., CMI 2026, PMC `PMC13128924` |
| Figure-by-figure check | 1 | Lu et al., Immunity 2026, publisher PDF full text and figure-by-figure check |

## 2. Original-title paper library layout

File each key paper in its own folder. Name the folder with the original title as published. Replace only characters that the file system forbids: `/ \ : * ? " < > |`.

Suggested relative paths (from the paper-library root):

```text
papers/<original title, forbidden characters replaced only>/
  NOTES.md
  <main-text file>
  supplements/
  corrections/
```

Each key-paper folder keeps at least `NOTES.md`, the main-text version actually obtained, supplements, a correction notice if one exists, and a missing-item note. The master index remains this file. A folder that exists does not mean the paper has been read or checked. This public demonstration does not store publisher PDFs or raw sequencing matrices in the repository.

## 3. Per-paper archive card (`NOTES.md` skeleton)

### 3.1 Demonstration card A: Lu et al., Immunity 2026 (publisher PDF, figure-by-figure check)

Suggested folder: `papers/Homeostatic maturation programs drive human cDC2s into a tolerogenic state/`

#### Bibliographic record

| Item | Value | Source |
|---|---|---|
| Original title | Homeostatic maturation programs drive human cDC2s into a tolerogenic state | [S20] |
| Year | 2026 | [S10] |
| Venue | Immunity 59(5):1201–1220.e13; online 2026-02-18, issue date 2026-05-12 | [S10][S21] |
| DOI | 10.1016/j.immuni.2026.01.028 | [S16] |
| PMID | 41713421 | [S10] |
| PMCID | none | [S10][S21] |
| Work type | original research | [S10] |
| Archive ID | P1 | section 4 of this file |

Co-corresponding authors: Qing Zhang, Li Wang and Liang Cheng. Lead contact: Liang Cheng. The byline lists Wuhan University and collaborating institutions. [S13][S20]

#### File list

| Class | Local file name or relative path | Version or date | Status | Source |
|---|---|---|---|---|
| Main text: publisher PDF | `papers/Homeostatic maturation programs drive human cDC2s into a tolerogenic state/publisher.pdf` | journal version of record | this demonstration read the publisher PDF of this DOI; the public repository does not store the file | [S20] |
| Main text: author manuscript | missing | — | no open author manuscript found | [S21] |
| Main text: JATS XML | missing | — | no PMC record | [S10] |
| Supplementary figures | `papers/Homeostatic maturation programs drive human cDC2s into a tolerogenic state/supplements/` | Figures S1–S7 | legends read from the supplement attached to the publisher PDF | [S20] |
| Supplementary tables | same | Table S1 | Table S1 checked | [S20] |
| Source Data | missing | Data S1–S6 entry points named in the paper | raw matrices not downloaded | [S20] |
| Correction notice | no notice | Crossref has no update-to / updated-by | no notice | [S16] |
| Original-versus-corrected figures | no corrected figure | — | no corrected figure | [S16] |
| Missing items | PMC full text; GEO pages would not open that day | Cell full-text page showed a security check, not bypassed; GEO HTML showed reCAPTCHA, not bypassed | missing-item note written | [S13][S18] |

#### Local version versus citation statement

| Item | Value |
|---|---|
| Version actually stored locally | this public demonstration stores no PDF; the check used the publisher PDF of this DOI |
| Version used when citing | journal version of record, Immunity 2026;59(5):1201–1220.e13 |
| If the two statements differ | no preprint found |
| After a correction, what is authoritative | no correction notice found as of 2026-12-21 |

#### Public data entry points

| Data source | Accession or URL | Access condition | Downloaded in this library? | Source |
|---|---|---|---|---|
| GEO | GSE313153 (CITE-seq; Key resources say 2 healthy donors) | public accession | not downloaded; GEO HTML showed reCAPTCHA and was not bypassed. Donor counts are quoted from the paper methods | [S18][S20] |
| GEO | GSE267253 (scRNA-seq; Key resources say 3 healthy donors) | public accession | not downloaded; same | [S18][S20] |
| GEO | GSE267255 (multiome; Key resources say a healthy donor) | public accession | not downloaded; same | [S18][S20] |
| GEO | GSE287912 (bulk RNA-seq, listed in Key resources) | public accession | not downloaded | [S20] |

The methods state that spleen tissue came from donors with traumatic spleen rupture, was stored at 4°C, and processing started within 12–24 hours after splenectomy. The Key resources phrase “healthy donors” is copied as printed and is not rewritten into another cohort definition. [S20]

#### Reading depth

- [ ] Bibliography only
- [ ] Abstract
- [ ] Full text
- [x] Figure-by-figure check

Reading note for this paper: on 2026-12-21 the publisher PDF legends, main text, Table S1, STAR Methods and Limitations were read. Figures checked: Fig. 1, Fig. 2G–H, Figs. S3L–S3P, Fig. 3H–I, Fig. 4C–E/I/M, Fig. 5A/C/F, Fig. 7C and Fig. 7N–V. Raw sequencing matrices were not downloaded or recomputed.

### 3.2 Demonstration card B: Cheng et al., JCI 2017 (open PMC full text)

Suggested folder: `papers/Blocking type I interferon signaling enhances T cell recovery and reduces HIV-1 reservoirs/`

#### Bibliographic record

| Item | Value | Source |
|---|---|---|
| Original title | Blocking type I interferon signaling enhances T cell recovery and reduces HIV-1 reservoirs | [S11] |
| Year | 2017 (PubMed DEP 2016-12-12; issue date 2017 Jan 3) | [S10] |
| Venue | The Journal of Clinical Investigation 127(1):269–279 | [S10] |
| DOI | 10.1172/JCI90745 | [S16] |
| PMID | 27941247 | [S10] |
| PMCID | PMC5199717 | [S10][S11] |
| Work type | original research | [S10] |
| Archive ID | P24 | section 4 of this file |

Co-first authors: L. Cheng, J. Ma and J. Li. Corresponding authors: Lishan Su and Liguo Zhang. [S11]

#### File list

| Class | Local file name or relative path | Version or date | Status | Source |
|---|---|---|---|---|
| Main text: publisher PDF | journal PDF entry linked from PMC | journal version of record | this demonstration used the PMC full text | [S11] |
| Main text: author manuscript | `https://pmc.ncbi.nlm.nih.gov/articles/PMC5199717/` | PMC full text | opened | [S11] |
| Main text: JATS XML | not stored separately | — | not downloaded | [S11] |
| Supplementary figures | paper cites Supplemental material DOI `10.1172/JCI90745DS1` | supplement | supplement PDF not opened page by page | [S11] |
| Supplementary tables | same | — | not opened | [S11] |
| Source Data | no separate Source Data accession seen | — | not checked | [S11] |
| Correction notice | no notice | Crossref has no notice | no notice | [S16] |
| Original-versus-corrected figures | no corrected figure | — | no corrected figure | [S16] |
| Missing items | supplement PDF not opened | PMC page gives the supplement entry | missing-item note written | [S11] |

#### Local version versus citation statement

| Item | Value |
|---|---|
| Version actually stored locally | this public demonstration stores no PDF; reading used the PMC full text |
| Version used when citing | journal version of record, J Clin Invest. 2017;127(1):269–279 |
| If the two statements differ | no difference that required a change of wording |
| After a correction, what is authoritative | no correction notice found as of 2026-12-21 |

#### Public data entry points

| Data source | Accession or URL | Access condition | Downloaded in this library? | Source |
|---|---|---|---|---|
| PMC | PMC5199717 | open full text | web full text read only; not stored separately | [S11] |

#### Reading depth

- [ ] Bibliography only
- [ ] Abstract
- [x] Full text
- [ ] Figure-by-figure check

Reading note for this paper: on 2026-12-21 the PMC full text was opened and the rebound counts in Fig. 5 and Table 1 were checked. The supplement was not opened page by page. Another usable open-full-text card is Cheng et al., CMI 2026, DOI `10.1038/s41423-026-01398-8`, PMID `41927787`, PMC `PMC13128924`. [S12]

## 4. Work-by-work inventory

Fill only the reading-depth level actually reached. A paper read only as an abstract is not marked as full text.

### 4.1 Confirmed original research

| ID | Original title | Year | Type | DOI or stable link | Attribution basis | Version relation | Reading depth | Source |
|---|---|---|---|---|---|---|---|---|
| P1 | Homeostatic maturation programs drive human cDC2s into a tolerogenic state | 2026 | original research | doi:10.1016/j.immuni.2026.01.028; PMID 41713421 | OpenAlex `A5139300760`; SMART representative list; last and corresponding author | no matching preprint; Crossref has no correction | figure-by-figure check | [S3][S6][S20] |
| P2 | Febrile-range temperature selectively limits sustained pDC-Derived IFN-α via attenuation of STAT1-Dependent feedback signaling | 2026 | original research | doi:10.1016/j.cellin.2026.100344; PMID 42564948 | OpenAlex `A5139300760`; SMART representative list | none | bibliography only | [S3][S6][S10] |
| P3 | Persistent IFN-I signaling inhibits mitochondrial oxidative metabolism in CD8+ T cells during HIV-1 infection under cART | 2026 | original research | doi:10.1038/s41423-026-01398-8; PMID 41927787; PMC13128924 | OpenAlex `A5103964650`; SMART representative list; first and corresponding author. Title follows the Crossref journal form `CD8+`; PubMed writes `CD8(+)` | none | full text | [S2][S6][S12] |
| P4 | Synchronized latency reversal and immune clearance by a multifunctional fusion protein enables HIV-1 reservoir reduction | 2026 | original research | doi:10.1016/j.ymthe.2026.07.048; PMID 42528136; PMC13673483 | OpenAlex `A5139300760`; SMART English representative list; MEDLINE full name Cheng, Liang | matches PP1; PMC embargo until 2027-10-07 | abstract | [S3][S6][S14] |
| P5 | Human CD123(+)AXL(+) dendritic cells express Siglec1 that captures and transmits HIV-1 particles to the T cells | 2025 | original research | doi:10.1016/j.jve.2025.100587; PMID 40213469 | MEDLINE full name Cheng, Liang; affiliation includes Wuhan University; co-author Su, Lishan | none | bibliography only | [S10] |
| P6 | Depletion of plasmacytoid dendritic cells rescues HIV-reactive stem-like CD8+ T cells during chronic HIV-1 infection | 2025 | original research | doi:10.1126/scitranslmed.adr3930; PMID 41191775 | OpenAlex `A5103964650`; SMART representative list | none | bibliography only | [S2][S6] |
| P7 | Persistent Type I Interferon Signaling Impairs Innate Lymphoid Cells During HIV-1 Infection Under Suppressive ART | 2025 | original research | doi:10.3390/v17081099; PMID 40872811 | OpenAlex `A5103964650`; SMART representative list | none | bibliography only | [S2][S6] |
| P8 | Flux Balance Analysis Reveals Potential Anti–HIV-1 Metabolic Targets | 2024 | original research | doi:10.1097/id9.0000000000000109; PMID 42325287 | OpenAlex `A5103964650`; MEDLINE last author Cheng L, Wuhan University | none | bibliography only | [S2][S10] |
| P9 | Metabolic modeling of single bronchoalveolar macrophages reveals regulators of hyperinflammation in COVID-19 | 2022 | original research | doi:10.1016/j.isci.2022.105319; PMID 36246577 | OpenAlex `A5103964650`; ORCID work group | none | bibliography only | [S2][S5] |
| P10 | TWO-SIGMA-G: a new competitive gene set testing framework for scRNA-seq data accounting for inter-gene and cell–cell correlation | 2022 | original research | doi:10.1093/bib/bbac084; PMID 35325048 | OpenAlex `A5103964650`; Crossref affiliations UNC and Wuhan University | matches PP2 | bibliography only | [S2][S16] |
| P11 | Type I interferons and TGF-β cooperate to induce liver fibrosis during HIV-1 infection under antiretroviral therapy | 2022 | original research | doi:10.1172/jci.insight.152738; PMID 35639478 | MEDLINE full name Cheng, Liang; UNC Lineberger; co-author Su, Lishan | none | bibliography only | [S10] |
| P12 | Multi-omics analyses reveal that HIV-1 alters CD4+ T cell immunometabolism to fuel virus replication | 2021 | original research | doi:10.1038/s41590-021-00898-1; PMID 33767427 | OpenAlex `A5103964650` | none | bibliography only | [S2] |
| P13 | TLR9- and CD40-Targeting Vaccination Promotes Human B Cell Maturation and IgG Induction via pDC-Dependent Mechanisms in Humanized Mice | 2021 | original research | doi:10.3389/fimmu.2021.672143; PMID 34093572 | ORCID work group; first author | none | bibliography only | [S5] |
| P14 | Phenotypic and Functional Study of Human Plasmacytoid Dendritic Cells | 2021 | methods paper | doi:10.1002/cpz1.50; PMID 33818926 | OpenAlex `A5103964650` | none | bibliography only | [S2] |
| P15 | Extracellular Microvesicles Released From Brain Endothelial Cells are Detected in Animal Models Of HIV-1 Signifying Unresolved Inflammation | 2021 | original research | doi:10.1007/s11481-021-10008-5; PMID 34435263 | MEDLINE full name Cheng, Liang; affiliations include UNC and Wuhan University; co-author Su, Lishan | matches correction C1 | bibliography only | [S10][S22] |
| P16 | DCAF1 regulates Treg senescence via the ROS axis during immunological aging | 2020 | original research | doi:10.1172/JCI136466; PMID 32730228 | MEDLINE full name Cheng, Liang; co-author Su, Lishan; affiliation block includes UNC and Xuzhou Medical University | none | bibliography only | [S10] |
| P17 | Identification of pathogenic TRAIL-expressing innate immune cells during HIV-1 infection in humanized mice by scRNA-Seq | 2020 | original research | doi:10.1172/jci.insight.135344; PMID 32406872 | OpenAlex `A5103964650`; ORCID; SMART representative list | none | bibliography only | [S2][S5][S6] |
| P18 | Streptavidin Promotes DNA Binding and Activation of cGAS to Enhance Innate Immunity | 2020 | original research | doi:10.1016/j.isci.2020.101463; PMID 32861998 | OpenAlex `A5103964650` | none | bibliography only | [S2] |
| P19 | TLR-9 agonist and CD40-targeting vaccination induces HIV-1 envelope-specific B cells with a diversified immunoglobulin repertoire in humanized mice | 2020 | original research | doi:10.1371/journal.ppat.1009025; PMID 33253297 | MEDLINE full name Cheng, Liang; affiliation block includes UNC Lineberger | Crossref `new_version` points to the same DOI (not a retraction) | bibliography only | [S10][S16] |
| P20 | Specific Activation In Vivo of HIV-1 by a Bromodomain Inhibitor from Monocytic Cells in Humanized Mice under Antiretroviral Therapy | 2019 | original research | doi:10.1128/jvi.00233-19; PMID 30971469 | OpenAlex `A5103964650` | none | bibliography only | [S2] |
| P21 | IgG Fc-binding motif-conjugated HIV-1 fusion inhibitor exhibits improved potency and in vivo half-life: Potential application in combination with broad neutralizing antibodies | 2019 | original research | doi:10.1371/journal.ppat.1008082; PMID 31805154 | OpenAlex `A5103964650` | none | bibliography only | [S2] |
| P22 | TLR3 agonist and CD40-targeting vaccination induces immune responses and reduces HIV-1 reservoirs | 2018 | original research | doi:10.1172/jci99005; PMID 30148455 | ORCID work group; SMART representative list | none | bibliography only | [S5][S6] |
| P23 | Humanized Mice Engrafted With Human HSC Only or HSC and Thymus Support Comparable HIV-1 Replication, Immunopathology, and Responses to ART and Immune Therapy | 2018 | original research | doi:10.3389/fimmu.2018.00817; PMID 29725337 | MEDLINE first author; UNC Lineberger | none | bibliography only | [S10] |
| P24 | Blocking type I interferon signaling enhances T cell recovery and reduces HIV-1 reservoirs | 2017 | original research | doi:10.1172/JCI90745; PMID 27941247; PMC5199717 | ORCID; SMART representative list; co-first author | OpenAlex author id empty on this work, so the 22-work record does not hold it | full text | [S4][S5][S6][S11] |
| P25 | Type I interferons suppress viral replication but contribute to T cell depletion and dysfunction during chronic HIV-1 infection | 2017 | original research | doi:10.1172/jci.insight.94366; PMID 28614789 | ORCID; SMART representative list | none | bibliography only | [S5][S6] |
| P26 | Human innate responses and adjuvant activity of TLR ligands in vivo in mice reconstituted with a human immune system | 2017 | original research | doi:10.1016/j.vaccine.2017.09.052; PMID 28958808 | OpenAlex `A5103964650` | none | bibliography only | [S2] |
| P27 | Regulatory T Cells Contribute to HIV-1 Reservoir Persistence in CD4+ T Cells Through Cyclic Adenosine Monophosphate-Dependent Mechanisms in Humanized Mice In Vivo | 2017 | original research | doi:10.1093/infdis/jix547; PMID 29045701 | MEDLINE affiliation UNC Lineberger | none | bibliography only | [S10] |
| P28 | HIV-1 infection depletes human CD34+CD38- hematopoietic progenitor cells via pDC-dependent mechanisms | 2017 | original research | doi:10.1371/journal.ppat.1006505; PMID 28759657 | MEDLINE affiliation UNC Lineberger | Crossref `new_version` points to the same DOI (not a retraction) | bibliography only | [S10][S16] |
| P29 | Minicircle HBV cccDNA with a Gaussia luciferase reporter for investigating HBV cccDNA biology and developing cccDNA-targeting drugs | 2016 | original research | doi:10.1038/srep36483; PMID 27819342 | MEDLINE full name Cheng, Liang; affiliation block includes UNC Lineberger and Guangzhou Eighth People's Hospital | none | bibliography only | [S10] |
| P30 | Infection and depletion of CD4+ group-1 innate lymphoid cells by HIV-1 via type-I interferon pathway | 2018 | original research | doi:10.1371/journal.ppat.1006819; PMID 29304123 | MEDLINE affiliation UNC | Crossref `new_version` points to the same DOI (not a retraction) | bibliography only | [S10][S16] |
| P31 | Glycosylphosphatidylinositol-Anchored Anti-HIV scFv Efficiently Protects CD4 T Cells from HIV-1 Infection and Deletion in hu-PBL Mice | 2016 | original research | doi:10.1128/jvi.01389-16; PMID 27881659 | OpenAlex `A5103964650` | OpenAlex year 2016, PubMed year 2017 | bibliography only | [S2][S10] |
| P32 | Plasmacytoid dendritic cells promote HIV-1–induced group 3 innate lymphoid cell depletion | 2015 | original research | doi:10.1172/jci82124; PMID 26301812 | OpenAlex `A5103964650`; ORCID; SMART representative list | none | bibliography only | [S2][S5][S6] |
| P33 | Ribavirin Contributes to Hepatitis C Virus Suppression by Augmenting pDC Activation and Type 1 IFN Production | 2015 | original research | doi:10.1371/journal.pone.0135232; PMID 26274905 | MEDLINE affiliation UNC Lineberger | none | bibliography only | [S10] |
| P34 | Hyper-IL-15 suppresses metastatic and autochthonous liver cancer by promoting tumour-specific CD8+ T cell responses | 2014 | original research | doi:10.1016/j.jhep.2014.07.004; PMID 25016226 | ORCID; SMART representative list. Title follows the Crossref / PubMed / ORCID journal form; a SMART-page rendering with plural cancers, US tumor and CD8 without the plus sign is recorded as an institution-page transcription | none | bibliography only | [S5][S6][S10][S16] |
| P35 | Immunotherapy of metastatic and autochthonous liver cancer with IL-15/IL-15Rα fusion protein | 2014 | original research | doi:10.4161/21624011.2014.963409; PMID 25941592 | MEDLINE first author; Institute of Biophysics / UNC. Title follows the Crossref journal form `IL-15Rα`; PubMed writes `IL-15Ralpha` | none | bibliography only | [S10][S16] |
| P36 | Plasmacytoid dendritic cells suppress HIV-1 replication but contribute to HIV-1 induced immunopathogenesis in humanized mice | 2014 | original research | doi:10.1371/journal.ppat.1004291; PMID 25077616 | MEDLINE affiliation UNC Lineberger | none | bibliography only | [S10] |
| P37 | Hepatitis B virus infection and immunopathogenesis in a humanized mouse model: induction of human-specific liver fibrosis and M2-like macrophages | 2014 | original research | doi:10.1371/journal.ppat.1004032; PMID 24651854 | MEDLINE affiliation UNC Lineberger | matches correction C2 | bibliography only | [S10][S24] |
| P38 | Interleukin-6 induces Gr-1+CD11b+ myeloid cells to suppress CD8+ T cell-mediated liver injury in mice | 2011 | original research | doi:10.1371/journal.pone.0017631; PMID 21394214 | MEDLINE first author; Institute of Biophysics; co-author Su L | none | bibliography only | [S10] |
| P39 | p38 MAPK is critical for nuclear translocation of IRF-7 during CpG-induced type I IFN expression in human plasmacytoid dendritic cells | 2018 | conference abstract | doi:10.4049/jimmunol.200.supp.109.6 | OpenAlex `A5103964650` | none | bibliography only | [S2] |
| P40 | Efficient activation of latent HIV reservoir in human memory T cells by depletion of regulatory T cells in humanized mice in vivo | 2017 | conference abstract | doi:10.4049/jimmunol.198.supp.78.21 | OpenAlex `A5103964650` | none | bibliography only | [S2] |
| P41 | Blockade of type I interferon signaling reverses HIV-1 induced immune dysfunction and reduces HIV-1 reservoirs | 2017 | conference abstract | doi:10.4049/jimmunol.198.supp.158.3 | OpenAlex `A5103964650` | adjacent in topic to P24; kept as a separate conference abstract | bibliography only | [S2] |
| P42 | Plasmacytoid dendritic cells prime anti-viral T cells during acute HIV-1 infection but deplete and impair anti-viral T cells during chronic HIV-1 infection | 2018 | conference abstract | doi:10.4049/jimmunol.200.supp.183.5 | OpenAlex `A5103964650` | none | bibliography only | [S2] |
| P43 | Chronic HIV-1 infection induces the depletion and functional impairment of group-3 innate lymphoid cells through plasmacytoid dendritic cells and type I interferon | 2016 | conference abstract | doi:10.4049/jimmunol.196.supp.61.1 | OpenAlex `A5103964650` | none | bibliography only | [S2] |

### 4.2 Reviews

| ID | Original title | Year | Type | DOI or stable link | Attribution basis | Version relation | Reading depth | Source |
|---|---|---|---|---|---|---|---|---|
| R1 | Advancing Human Vaccine Development Using Humanized Mouse Models | 2024 | review | doi:10.3390/vaccines12091012; PMID 39340042 | MEDLINE last author; Wuhan University | none | abstract | [S10] |
| R2 | T-Regulatory Cells and Vaccination "Pay Attention and Do Not Neglect Them": Lessons from HIV and Cancer Vaccine Trials | 2016 | review | doi:10.3390/vaccines4030030; PMID 27608046 | MEDLINE full name Cheng, Liang; UNC Lineberger | none | bibliography only | [S10] |
| R3 | Modeling hepatitis B virus infection, immunopathology and therapy in mice | 2015 | review | doi:10.1016/j.antiviral.2015.06.012; PMID 26099683 | MEDLINE first author; UNC Lineberger | none | bibliography only | [S10] |
| R4 | Liver immune-pathogenesis and therapy of human liver tropic virus infection in humanized mouse models | 2013 | review | doi:10.1111/jgh.12092; PMID 23855307 | MEDLINE full name Cheng, Liang; co-author Su, Lishan; shared affiliation UNC Lineberger | none | bibliography only | [S10] |

### 4.3 Preprints

| ID | Original title | Year | Type | DOI or stable link | Attribution basis | Version relation | Reading depth | Source |
|---|---|---|---|---|---|---|---|---|
| PP1 | Synchronized Latency Reversal and Immune Clearance by a Multifunctional Fusion Protein Enables HIV-1 Reservoir Reduction | 2025 | preprint | doi:10.64898/2025.12.10.693434v1 | author list includes Liang Cheng; title matches the journal paper | matches journal version P4 | abstract | [S15] |
| PP2 | TWO-SIGMA-G preprint | 2021 | preprint | doi:10.1101/2021.01.24.427979 | Crossref links journal version P10 to this preprint | matches P10; preprint text not opened | bibliography only | [S16] |

### 4.4 Corrections and retractions

| ID | Original title | Year | Type | DOI or stable link | Attribution basis | Version relation | Reading depth | Source |
|---|---|---|---|---|---|---|---|---|
| C1 | Correction to: Extracellular Microvesicles Released From Brain Endothelial Cells are Detected in Animal Models Of HIV-1 Signifying Unresolved Inflammation | 2021 | correction | doi:10.1007/s11481-021-10024-5; PMID 34596820 | the notice points to the authors and DOI of original paper P15 | matches P15; only the notice bibliography was checked; replaced sentences were not compared line by line | bibliography only | [S10][S22] |
| C2 | Correction: Hepatitis B Virus Infection and Immunopathogenesis in a Humanized Mouse Model: Induction of Human-Specific Liver Fibrosis and M2-Like Macrophages | 2015 | correction | doi:10.1371/journal.ppat.1004718; PMID 25781615 | the notice points to the DOI of original paper P37, `10.1371/journal.ppat.1004032`; venue PLoS Pathog | matches P37; Crossref `updated-by` type correction, date 2015-03-17. Only the notice bibliography was checked; replaced sentences were not compared line by line | bibliography only | [S10][S24] |

As of 2026-12-21, OpenAlex retraction flags on both author records are 0. `data/doi_check.tsv` covers only the 22 DOIs on the OpenAlex main record, and its Crossref notice column is empty. Follow-up found two extra corrections, C1 and C2. Crossref records for Immunity 2026, JCI 2017, CMI 2026 and Molecular Therapy 2026 showed no correction notice. [S2][S3][S16][S22][S24]

### 4.5 Unresolved same-name records

| ID | Original title | Year | Type | DOI or stable link | Attribution basis | Version relation | Reading depth | Source |
|---|---|---|---|---|---|---|---|---|
| U1 | CD24-p53 axis suppresses diethylnitrosamine-induced hepatocellular carcinogenesis by sustaining intrahepatic macrophages | 2018 | original research | doi:10.1038/s41421-017-0007-9; PMID 29423273 | MEDLINE full name Cheng, Liang and co-author Su, Lishan; authors and affiliations are not in one-to-one order, and Crossref gave no affiliation, so a second independent institution link is not closed | unknown | bibliography only | [S10][S16] |

### 4.6 Excluded

| ID | Original title | Year | Type | DOI or stable link | Attribution basis | Version relation | Reading depth | Source |
|---|---|---|---|---|---|---|---|---|
| X1 | Mechanism of Berberine Ameliorating Severe Pneumonia by Targeting PTGS2 Inhibition to Regulate C-Type Lectin Receptor Pathway, Mitochondrial Function and Cellular Focalization | 2025 | original research | doi:10.1002/ddr.70178 | another person's work: Liang Cheng, tuberculosis department, Wuxi Fifth Hospital, ORCID `0009-0007-2529-2723`. Once merged into OpenAlex `A5103964650` | if once linked by mistake, the link was split | bibliography only | [S16][S23] |
| X2 | 磁共振成像在布鲁氏菌性脊柱炎早期诊断中的临床应用价值 | 2025 | journal article | doi:10.20267/j.issn.2096-3807.2025.03.028 | could not be checked: Crossref 404. Once present on OpenAlex `A5103964650` | split | bibliography only | [S2][S16] |
| X3 | (author record, not a single paper) | — | namesake | OpenAlex `A5100384261`; ORCID `0000-0001-6049-5293` | Liang Cheng in urologic pathology, Brown / Indiana, 1747 works | — | bibliography only | [S1] |
| X4 | (author record, not a single paper) | — | namesake | OpenAlex `A5028364292`; ORCID `0000-0001-5324-9094` | Liang Cheng in nanoplatforms / photodynamic therapy, 418 works | — | bibliography only | [S1] |
| X5 | Affinity-optimized bispecific CAR-T cells targeting HLA-G and CD70 for the treatment of clear cell renal cell carcinoma | 2026 | original research | doi:10.1136/jitc-2026-015799; PMID 42869577 | PubMed `Cheng L` + `Su L` hit, but MEDLINE full name is Cheng, Limin, affiliation Guangzhou FineImmune; co-author Su, Lianpan | — | bibliography only | [S10] |
| X6 | 19 NIH RePORTER PI records | — | grant records | NIH RePORTER search | all under Zhiliang Cheng / University of Pennsylvania | — | bibliography only | [S17] |

Among the 54 PubMed hits for `"Cheng L"[Author] AND "Su L"[Author]`, remaining rows whose affiliations sit at other institutions are excluded for institution mismatch and are not listed one by one. Other namesake author records in the first 25 OpenAlex name-search hits are likewise kept out of this archive. [S1][S10]

## 5. Unknowns

- Scopus Author ID, ResearcherID and Google Scholar: unknown, not checked on 2026-12-21.
- Independent public CV file: unknown; SMART faculty pages and the public ORCID record were used instead, 2026-12-21.
- PMC full text of Immunity 2026: none; Europe PMC and PMC searches were not open / no PMCID, 2026-12-21.
- GEO page metadata for `GSE313153`, `GSE267253` and `GSE267255`: GEO HTML showed reCAPTCHA and was not bypassed, 2026-12-21. Donor counts are quoted only from the paper methods.
- Molecular Therapy 2026 figures: PMC `PMC13673483` is under EMBARGO, pmc-release date 2027-10-07, checked 2026-12-21.
- Cell Press full text and the mmc1 supplement PDF: security check or HTTP 403, not bypassed; Immunity main text was checked from the publisher PDF, 2026-12-21.
- Wuhan University MRI pages: scripts refused because of robots.txt; some URLs returned 404, 2026-12-21.
- Which sentences the C1 notice replaced: unknown; only the notice bibliography was checked, 2026-12-21.
- Which sentences the C2 notice replaced: unknown; only the notice bibliography was checked, 2026-12-21.
- PP2 preprint text: not opened, 2026-12-21.
- Author-to-affiliation mapping for U1: unknown, 2026-12-21.

## 6. Sources

| Tag | Address or DOI | What was read | Read on | Note |
|---|---|---|---|---|
| S1 | https://api.openalex.org/authors?search=Liang+Cheng&per-page=25 | first 25 namesake author rows; neither id of this person appeared | 2026-12-21 | see `data/openalex_search.md` |
| S2 | https://api.openalex.org/authors/A5103964650 | main record, 22 works; includes mis-merges | 2026-12-21 | see `data/openalex/summary.md` |
| S3 | https://api.openalex.org/authors/A5139300760 ; https://api.openalex.org/authors?filter=orcid:0009-0002-0669-5037 | split record with 3 papers dated 2026; ORCID filter returned two ids | 2026-12-21 | |
| S4 | https://api.openalex.org/works/https://doi.org/10.1172/JCI90745 | Liang Cheng OpenAlex author id empty on this work | 2026-12-21 | |
| S5 | https://pub.orcid.org/v3.0/0009-0002-0669-5037/record ; https://pub.orcid.org/v3.0/0009-0002-0669-5037/works | 8 public work groups; employment lists Wuhan University | 2026-12-21 | see `data/orcid.md` |
| S6 | https://smart.org.cn/en/faculty/chengliang | current post, career table, 11 representative papers | 2026-12-21 | |
| S7 | https://smart.org.cn/smart-fellow/chengliang | Chinese current post and 11 representative papers | 2026-12-21 | |
| S8 | https://smart.org.cn/en/detail/1220.html | joined SMART in July 2026; 7 selected papers | 2026-12-21 | |
| S10 | https://pubmed.ncbi.nlm.nih.gov/ ; E-utilities | PMID, DOI, PMCID, volume, author list and affiliations | 2026-12-21 | |
| S11 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5199717/ | JCI 2017 open full text; Fig. 5 rebound counts | 2026-12-21 | |
| S12 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13128924/ | CMI 2026 author-manuscript full text | 2026-12-21 | |
| S13 | https://www.cell.com/immunity/abstract/S1074-7613(26)00050-6 | online date, issue, co-corresponding authors | 2026-12-21 | full-text page showed a security check, not bypassed |
| S14 | PubMed PMID 42528136; Europe PMC DOI record; PMC XML PMC13673483 | Molecular Therapy 2026 abstract; EMBARGO, pmc-release 2027-10-07 | 2026-12-21 | |
| S15 | https://www.biorxiv.org/content/10.64898/2025.12.10.693434v1 | preprint title, authors, abstract; posted 2025-12-13 | 2026-12-21 | |
| S16 | https://api.crossref.org/works/ ; `data/doi_check.tsv` | DOI, title, notice / update fields | 2026-12-21 | |
| S17 | https://api.reporter.nih.gov/v2/projects/search | all 19 records under Zhiliang Cheng | 2026-12-21 | |
| S18 | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE313153 and related accessions | GEO HTML showed reCAPTCHA; not bypassed | 2026-12-21 | |
| S20 | publisher PDF of doi:10.1016/j.immuni.2026.01.028 | legends, Table S1, STAR Methods, Limitations, GEO accessions | 2026-12-21 | |
| S21 | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1016/j.immuni.2026.01.028 | not open access, no PMC full text; online date 2026-02-18 | 2026-12-21 | |
| S22 | https://api.crossref.org/works/10.1007/s11481-021-10008-5 | updated-by points to correction DOI `10.1007/s11481-021-10024-5` | 2026-12-21 | |
| S23 | https://api.crossref.org/works/10.1002/ddr.70178 ; https://pub.orcid.org/v3.0/0009-0007-2529-2723 | Liang Cheng at Wuxi Fifth Hospital | 2026-12-21 | |
| S24 | https://api.crossref.org/works/10.1371/journal.ppat.1004032 ; https://api.crossref.org/works/10.1371/journal.ppat.1004718 ; https://pubmed.ncbi.nlm.nih.gov/25781615/ | Crossref `updated-by` on P37 points to correction DOI `10.1371/journal.ppat.1004718`, type correction, date 2015-03-17; PubMed PMID 25781615, venue PLoS Pathog | 2026-12-21 | |
