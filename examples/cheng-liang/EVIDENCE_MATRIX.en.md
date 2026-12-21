# Evidence matrix: Liang Cheng (程亮)

Prepared: 2026-12-21, China Standard Time. Purpose: cross-paper check of key claims, limits on wording allowed in public text, and a record of public-data recheck boundaries.
Scope: public papers, public supplements, public data entry points and public institution pages that were actually opened. Every line below ends with a source tag such as [S3], or says unknown.

Keep this file separate from the public profile `PROFILE.en.md`: figure-by-figure checks, safe wording, public-data rechecks and collaboration tiers live here; identity and career stay in `PROFILE.en.md`. Search coverage and original-title filing live in `PAPERS.en.md`. Do not run `check_profile.py` on this file. Add each paper, figure, supplement and public data page you read to section 7 as S1, S2 and so on, with the address, what you read there, and the day you read it.

## 0. Four source layers and conflict rules

This example uses only published primary research, public reviews or Previews, and public database metadata. It contains no unpublished data and no personal project plan.

| Source layer | What this layer is | What it can support | What it must not be treated as |
|---|---|---|---|
| Primary research | Main text, figures, supplements and methods of a published paper. This matrix uses Lu et al., Immunity 2026; Cheng et al., JCI 2017; Cheng et al., CMI 2026; and the Luo et al., Molecular Therapy 2026 abstract | Results the study reports directly, within its materials, comparisons and readouts | A replication by another study, or unpublished follow-up from the same team |
| Review | A review, perspective or journal Preview, for example López-Hernández and Dalod, Immunity 2026 | How the authors summarise the literature; useful for finding the primary source | Independent experimental evidence; a review paraphrase does not replace opening the original figure |
| Personal study notes | Reading notes, translated explanations, lecture notes | Reminders of the question and of the figure numbers still to check | Citable evidence; restating a primary paper in notes is not a second measurement |
| Project discussion draft | A plan, outline or discussion note not released as a public profile | Comparisons still to test, and conditions still to confirm with a team | A published fact, or a public record that may be written into `PROFILE.en.md` |

Conflict rules:

- When a corrected figure conflicts with an older local file: the publisher correction notice and the replacement figure or text are authoritative. Keep the older local file for audit, and state the local version and the citation statement in that paper's `NOTES.md`. Figures the notice does not mention are still checked against the main-text version named in the citation statement. As of 2026-12-21, the four main papers checked in this matrix had no correction notice.
- Unmeasured items stay blank: if an experiment did not measure an item, leave the cell blank and write "not measured". A blank means no data. Do not enter 0 when counting, and do not write an unmeasured item as a negative result. Immunopeptidomics in Immunity 2026 was not done because the cells are rare; that item stays blank.
- Main text and a translated explanation: a Chinese explanation, study notes or a discussion draft that restates the same paper sit in the same source layer as a rewording of that paper. They are not an independent replication. An independent replication needs another set of materials, another experiment, or another published study, and the table must name the independent unit.
- When a preprint and a journal version conflict: write both dates and the figure or passage that differs. Public citation follows the citation statement declared on the paper archive card. For Molecular Therapy 2026 only the abstracts were read; both the preprint and journal abstracts report a 93.8% drop in replication-competent HIV-1 DNA in PLWH PBMCs. Figure-level differences were not checked.
- When an institutional publicity sentence conflicts with the paper Limitations: the paper text and Limitations are authoritative. The SMART pages say DC2hm “enforces peripheral tolerance”. The Immunity 2026 Limitations say that direct evidence of peripheral tolerance linked to AIRE/TRA remains circumstantial. Public wording follows the paper.

Default statement used in this matrix: journal version of record; if a correction exists, the corrected text. Date: 2026-12-21.

## 1. Cross-paper figure-level check and safe-wording table

Only entries that are 100% publicly published and actually checked in this pass are filled. If only the abstract was read, do not add figure numbers, sample sizes or mechanisms the abstract does not give.

| ID | Key claim | Paper and figure or supplement (with version) | Species, tissue and independent unit (n) | Comparison and control | Limits and explanations not ruled out | Safe wording | Do-not-write line |
|---|---|---|---|---|---|---|---|
| E1 | Human spleen contains a rare IL-7Rα+CCR7+ DC2hm population | Lu et al., Immunity 2026; Fig. 1, Fig. 2G, Figs. S3L–S3M; journal version of record | Human splenocytes; Figs. S3L n=10 adult donors; Figs. S3M humanized mice n=7 | Flow-cytometry comparison of DC subset frequencies among splenocytes | Table S1 lists 15 donors, all Male, ages 19–69; spleens stored at 4°C and processed within 12–24 h; no female samples | In the adult trauma spleens and humanized mice assayed in this paper, IL-7Rα+CCR7+ DC2hm were about 0.02% of splenocytes | Writing 0.02% as a general frequency for all people, female donors, or healthy steady-state spleens |
| E2 | mIHC places DC2hm in white-pulp PALS / T-cell zones and shows spatial co-localisation with CD3+FOXP3+ Treg cells | Lu et al., Immunity 2026; Fig. 2H, Figs. S3N–S3P, Fig. 4M; journal version of record; Opal mIHC | Human spleen sections; Table S1 marks mIHC for Donor 23 and Donor 25 | Spatial relation of DC2hm markers and CD3+FOXP3+ on the same section | Proximity supports only that the two signals sit near each other on that section, with those markers and that quantification; the assay is mIHC/Opal, not spatial transcriptomics | On spleen-section mIHC from Donor 23 and Donor 25, DC2hm were seen in white-pulp PALS / T-cell zones and spatially co-localised with CD3+FOXP3+ Treg cells | Writing spatial proximity as in-vivo induction of Treg cells; writing mIHC as spatial-transcriptomic evidence |
| E3 | In allogeneic naive CD4+ T-cell co-culture, DC2hm raise the frequency and number of FOXP3+CD25+ cells | Lu et al., Immunity 2026; Fig. 4C–E, Fig. 4I; journal version of record | Sorted human spleen DCs and allogeneic naive CD4+ T cells; co-culture includes rhIL-2 10 U/mL | DC2hm versus cDC2 or other DC subsets; readout is FOXP3+CD25+ frequency and number | The full text shows no classic Treg suppression assay; the Limitations say direct peripheral-tolerance evidence linked to AIRE/TRA remains circumstantial | Under the paper’s allogeneic naive CD4+ T-cell co-culture conditions with rhIL-2 10 U/mL, the DC2hm group showed a higher frequency and number of FOXP3+CD25+ cells | Writing the FOXP3+CD25+ marker rise as proven suppressive function or functionally stable tolerance; treating an institutional publicity sentence as a proven conclusion |
| E4 | DC2hm transcriptome and AIRE expression were measured; direct antigen-presentation evidence was not measured | Lu et al., Immunity 2026; Fig. 5A, Fig. 5C, Fig. 5F; journal version of record | Fig. 5A/F bulk RNA-seq n=4 donors; Fig. 5C AIRE RT-qPCR legend says one donor shown out of three | cDC2 versus DC2hm | Immunopeptidomics was not done because the cells are rare; Limitations say reliable detection needs about 5×10^8 cells; Fig. 5C shows 1 of 3 donors | Bulk RNA-seq (n=4) shows transcriptional differences between DC2hm and cDC2; the AIRE RT-qPCR legend says one donor shown out of three. Immunopeptidomics: not measured | Writing transcript or AIRE expression as completed direct evidence of antigen presentation; writing unmeasured immunopeptidomics as a negative or positive result |
| E5 | Added TSLP is sufficient to elicit a DC2hm-like phenotype; physiological necessity of TSLP at steady state was not conclusively verified | Lu et al., Immunity 2026; Fig. 7C, Fig. 7N–V, Fig. 3H–I; journal version of record | In vitro TSLP 50 ng/mL; humanized mice rhTSLP 1 mg/kg i.p., Fig. 7N–V n=8 vs n=8; STAT5 inhibitor 100 μM sc-355979 | TSLP versus PBS or unstimulated control; STAT5 inhibitor versus vehicle control | Fig. 7C is a total STAT5 Western blot; the main text and legends do not show pSTAT5; the Limitations say technical limits of human-tissue handling precluded conclusive verification of TSLP’s essential role in physiological homeostasis | Added TSLP was sufficient to elicit DC2hm-like readouts under the paper’s in-vitro and humanized-mouse conditions; after STAT5-inhibitor treatment, Fig. 3H–I also report reduced survival. Physiological necessity of TSLP at steady state is unproven | Writing Fig. 7C as pSTAT5; writing sufficiency of added TSLP as proven physiological necessity |
| E6 | IFNAR blockade during cART delayed viral rebound after treatment interruption and reduced some tissue reservoir measures | Cheng et al., JCI 2017; Fig. 5, Table 1; journal version of record / PMC5199717 | HIV-1-infected humanized mice; Fig. 5 n=18 control vs n=11 IFNAR blockade | cART + control antibody versus cART + α-IFNAR1 | At week 3, viral load in animals that rebounded reached the same level in both groups; the model is humanized mice, not a clinical trial | In this paper’s humanized mice under cART, IFNAR blockade delayed rebound after interruption: at week 3, 18/18 control mice rebounded and 8/11 IFNAR-blockade mice rebounded; some tissue reservoir measures were also lower | Writing complete clearance or cure of HIV |
| E7 | IFNAR blockade lowers the reservoir through a CD8+ T-cell-dependent mechanism, with mitochondrial oxidative phosphorylation and 2-DG metabolic reprogramming | Cheng et al., CMI 2026; Figs. 1–6; journal version of record / PMC13128924 author manuscript | Mainly humanized mice; some readouts from PLWH PBMC in-vitro assays | α-IFNAR versus isotype control; α-IFNAR + CD8 depletion; 2-DG versus vehicle | The paper states humanized-mouse limitations and says key findings still need confirmation in monkey models and clinical testing | In this paper’s humanized-mouse experiments, IFNAR blockade reduced the reservoir in a CD8+ T-cell-dependent manner; 2-DG reprogramming tracked with mitochondrial oxidative-phosphorylation readouts. PLWH material is limited to the in-vitro or ex-vivo conditions reported | Direct extrapolation to clinical efficacy or a human treatment regimen |
| E8 | The abstract reports a 93.8% drop in replication-competent HIV-1 DNA in PLWH PBMCs | Luo et al., Molecular Therapy 2026; abstract only; PMID 42528136; PMC13673483 embargo until 2027-10-07 | Abstract says PLWH PBMCs; sample size and figure numbers are not given in the abstract and were not checked | The abstract does not give checkable control details | Reading depth is abstract only; no figure-by-figure check | The journal abstract reports that, in PBMCs from PLWH, the fusion protein reduced replication-competent HIV-1 DNA by 93.8% | Adding unchecked figure numbers, sample sizes, or mechanisms the abstract does not give |

Check status (same IDs as the table above):

| ID | Reading depth | Local file and version | Checked on | Source |
|---|---|---|---|---|
| E1 | figure-by-figure check | relative-path example `papers/Homeostatic maturation programs drive human cDC2s into a tolerogenic state/publisher.pdf`; publisher PDF | 2026-12-21 | [S1] |
| E2 | figure-by-figure check | same | 2026-12-21 | [S1] |
| E3 | figure-by-figure check | same | 2026-12-21 | [S1] |
| E4 | figure-by-figure check | same | 2026-12-21 | [S1] |
| E5 | figure-by-figure check | same | 2026-12-21 | [S1] |
| E6 | full text | PMC full text `https://pmc.ncbi.nlm.nih.gov/articles/PMC5199717/` | 2026-12-21 | [S2] |
| E7 | full text | PMC author manuscript `https://pmc.ncbi.nlm.nih.gov/articles/PMC13128924/` | 2026-12-21 | [S3] |
| E8 | abstract | PubMed / Europe PMC abstract; PMC full text under embargo, not opened | 2026-12-21 | [S4] |

## 2. Causal and mechanistic boundary checklist

- [x] Keep sufficiency of an added signal separate from necessity of removing the natural signal. E5: added TSLP supports only sufficiency under those experimental conditions; the paper Limitations say physiological necessity was not conclusively verified. E6/E7: IFNAR blockade is an intervention, and the conclusion stays inside humanized mice or the in-vitro conditions reported.
- [x] Spatial proximity or co-localisation supports only that the two signals sit near each other on that section, with those markers and that quantification. E2: mIHC co-localisation in Fig. 4M is not written as induction.
- [x] A rise in transcript level, or a rise in a phenotypic marker, supports only that the readout increased under that condition. E3: a FOXP3+CD25+ rise is not written as proven suppressive function. E4: AIRE and TRA transcripts are not written as completed antigen presentation.
- [x] When two studies differ in species, tissue, sampling time, treatment or readout, record the difference first as a between-study difference. Frequencies in human spleen versus humanized mice in E1, and humanized-mouse versus PLWH in-vitro material in E6/E7, are not written as one tissue effect.

Claim IDs already checked: E1, E2, E3, E4, E5, E6, E7, E8
Boundaries still waiting for an experiment or for the original figure to be opened: E4 immunopeptidomics not measured; E5 physiological TSLP necessity unproven; E8 Molecular Therapy figures not opened; E3 classic Treg suppression assay not seen in the full text.

## 3. Cross-field concept map (optional)

For readers entering dendritic-cell biology and immune tolerance from a non-immunology or computational-biology background. An analogy is only a way in.

| Concept in the reader's field | Corresponding concept in the target field | Transferable skill | Analogy that does not hold | Reading order and self-check question |
|---|---|---|---|---|
| A rare state found by single-cell clustering | DC2hm formed by homeostatic maturation of human spleen cDC2s; flow-cytometry counterpart IL-7Rα+CCR7+ | Map a cluster label back to protein markers, frequency and the donor table | Treating a computational cluster as a proven functional cell population | Read Immunity 2026 Fig. 1 and Fig. 2G first; self-check: if Table S1 donor sex and sampling conditions are removed, to whom can the frequency sentence still be generalised? |
| Spatial proximity or a co-expression module | mIHC proximity of DC2hm and CD3+FOXP3+ Treg cells | Check section IDs, marker combinations and quantification | Writing proximity as induction or maintenance | Check Fig. 2H, Figs. S3N–S3P and Fig. 4M; self-check: if only co-localisation is present, with no intervention, does a causal sentence still hold? |
| A rise in a phenotypic marker | Rise in FOXP3+CD25+ frequency and number after co-culture | Separate marker, cell number and suppression assays | Writing a FOXP3 marker as completed Treg suppressive function | Check Fig. 4C–E and Fig. 4I; self-check: does this paper contain a classic suppression assay? |
| Pathway activation or a total-protein blot | TSLP–STAT5 axis; Fig. 7C is total STAT5 | Separate added ligand, inhibitor and physiological knockout | Writing total STAT5 as pSTAT5; writing sufficiency as necessity | Check Fig. 7C, Fig. 7N–V, Fig. 3H–I and the Limitations; self-check: after added TSLP, which class of removal experiment is still missing? |
| Phenotype recovery after receptor blockade | Immune readouts and reservoir measures after IFNAR blockade in humanized mice | Write the intervention, time point and model boundary into the sentence | Writing delayed rebound as cure; writing humanized-mouse results as clinical efficacy | Read JCI 2017 Fig. 5, then CMI 2026 Figs. 1–6; self-check: if 8/11 still rebound at week 3, can the result be written as clearance? |

Reading order: 1. Lu et al., Immunity 2026, Fig. 1, Fig. 2G–H, Fig. 4, Fig. 5, Fig. 7 and the Limitations; 2. the same-issue Preview by López-Hernández and Dalod; 3. Cheng et al., JCI 2017 Fig. 5; 4. Cheng et al., CMI 2026 Figs. 1–6 and the model limits in the Discussion; 5. Molecular Therapy 2026 abstract only, with figures to be checked after the PMC embargo lifts.
Self-check questions: For E2, if only mIHC co-localisation is kept and every intervention or time-order piece of evidence is removed, what is the strongest sentence public text may still use? For E6, week 3 shows 18/18 control rebound and 8/11 blockade rebound; why does safe wording stop at “delayed rebound”?

## 4. Limited public-data and supplement recheck log

The recheck is a limited check against independent public metadata, plus an internal comparison of Immunity 2026 supplements against the same paper. Raw large matrices were not downloaded or recomputed.

| ID | Data-source URL or accession | Recheck script or method | Recheck type | Recheck result | Judgement supported | Boundary not to extrapolate | Source |
|---|---|---|---|---|---|---|---|
| D1 | https://api.openalex.org/authors/A5103964650 | Manual check of the works list against `data/openalex/summary.md` | independent public metadata | 22 works; 2 mis-merged papers; retraction flags 0 | The bibliography can be used to find missing items and mis-merges; it is not a clean output total | An OpenAlex count is not the true output total | [S5] |
| D2 | https://api.openalex.org/authors/A5139300760 | Manual check of the 3 papers dated 2026 on the split record | independent public metadata | Immunity 2026, Cell Insight 2026, Molecular Therapy 2026 | A split id exists under the same ORCID | 3 is not a complete 2026 output and cannot be added directly to 22 | [S6] |
| D3 | `data/doi_check.tsv`; https://api.crossref.org/works/ | Compare DOI, title and notice column | independent public metadata | 21 of 22 main-table DOIs are in Crossref, 1 HTTP 404; notice column empty | The main search set showed no Crossref correction notice | Follow-up found 2 corrections (C1, C2), see `PAPERS.en.md`; 0 on the main table is not 0 across all works | [S7] |
| D4 | https://pub.orcid.org/v3.0/0009-0002-0669-5037/works | Read the ORCID public works API | independent public metadata | 8 public work groups | Useful for locking identity and filling OpenAlex gaps | 8 is not a complete paper list; the employment block does not list the SMART current post | [S8] |
| D5 | GEO GSE313153 / GSE267253 / GSE267255 | Attempt to open GEO HTML; compare with paper Key resources | independent public metadata | GEO HTML showed reCAPTCHA and was not bypassed; accessions and donor counts quoted from the paper | The paper registers these entry points | Raw matrices were not downloaded, so no new biological conclusion is drawn; GEO page metadata were not confirmed in this pass | [S1][S9] |
| D6 | Immunity 2026 Table S1 and the frequency sentence in the main text | Compare Table S1 donors with Fig. 2G / Figs. S3L–S3M legends | internal supplement check | Table S1 lists 15 Male donors; the frequency sentence cites 10 adult donors | Donor table and frequency sentence inside one paper can be quoted separately | Agreement inside one paper is not an independent-cohort replication | [S1] |

Recheck-type notes:

- Internal supplement check: Immunity 2026 Table S1 compared with the main text and legends.
- Independent public metadata: OpenAlex, Crossref, ORCID and GEO entry-point status; whether those repositories hold the same sample batch as the paper was not checked with raw matrices.

## 5. Three-tier collaboration check

Fill the three tiers separately. Only tier 5.1 may say “collaborated on that paper”.

### 5.1 Published co-authorship

| ID | Other person's name (as published) | Paper DOI | Subject's author position | Other person's author position | Corresponding-author or contribution statement | Sentence allowed | Source |
|---|---|---|---|---|---|---|---|
| A1 | Lishan Su | doi:10.1172/JCI90745 | co-first author | corresponding author | PMC page: Address correspondence to Lishan Su or Liguo Zhang | collaborated on that paper | [S2] |
| A2 | Lishan Su | doi:10.1126/scitranslmed.adr3930 | middle author | corresponding author on the SMART representative list | bibliography and institution list checked; contribution statement not re-read in full | collaborated on that paper | [S10] |
| A3 | Lishan Su | doi:10.1038/s41423-026-01398-8 | first and corresponding author | corresponding author | PMC author manuscript: Correspondence to Liang Cheng or Lishan Su | collaborated on that paper | [S3] |
| A4 | Qing Zhang | doi:10.1016/j.immuni.2026.01.028 | last author, co-corresponding, Lead contact | co-corresponding | publisher PDF: Correspondence lists Qing Zhang, Li Wang and Liang Cheng | collaborated on that paper | [S1] |
| A5 | Li Wang | doi:10.1016/j.immuni.2026.01.028 | last author, co-corresponding, Lead contact | co-corresponding | same | collaborated on that paper | [S1] |
| A6 | Haisheng Yu | doi:10.1172/JCI90745 | co-first author | co-author | corresponding authors are Lishan Su and Liguo Zhang; Yu is on the author list | collaborated on that paper | [S2] |
| A7 | Haisheng Yu | doi:10.1038/s41423-026-01398-8 | first and corresponding author | co-author | correspondence is Liang Cheng or Lishan Su | collaborated on that paper | [S3] |
| A8 | Haisheng Yu | doi:10.1016/j.ymthe.2026.07.048 | last and corresponding author | co-corresponding | SMART English faculty list marks H Yu* and L Cheng*; Europe PMC lists Yu and Cheng as electronic-address corresponding authors | collaborated on that paper | [S4][S10] |
| A9 | Liguo Zhang | doi:10.1172/JCI90745 | co-first author | corresponding author | PMC corresponding-author statement as in A1 | collaborated on that paper | [S2] |
| A10 | Hanjie Li | doi:10.1016/j.immuni.2026.01.028 | last author, co-corresponding | co-author | author list includes Hanjie Li; corresponding authors are Zhang, Wang and Cheng | collaborated on that paper | [S1] |

`data/network/coauthors.tsv` was generated from the 22 works on OpenAlex main record `A5103964650`; Lishan Su is a co-author on 14 of those papers, a count that sits below the full co-authorship total because of the split record and missing author ids. Guangming Li is split on that table into `A5100635449` (3 papers, 2016–2019) and `A5100635454` (2 papers, 2019–2021); do not add the counts before a merge. [S11]

### 5.2 Topic overlap

| ID | Other person or team (public source) | Other paper DOI | Overlapping scientific question | Difference to check in comparative reading | Source |
|---|---|---|---|---|---|
| T1 | Abel López-Hernández and Marc Dalod | doi:10.1016/j.immuni.2026.04.010 | whether human cDC2s undergo tolerance-related maturation at steady state | The Preview is a comment, not an independent experiment; check how it restates the TSLP and tolerance sentences in Lu et al. | [S12] |
| T2 | Ardouin et al., Immunity 2016 | doi:10.1016/j.immuni.2016.07.019 | molecular changes in dendritic-cell homeostatic versus immunogenic maturation | mouse thymus and periphery versus human spleen cDC2s; species and tissue differ, so record a between-study difference first | [S1] |
| T3 | Bosteels and Janssens, Nat. Rev. Immunol. 2025 | doi:10.1038/s41577-024-01079-5 | review frame for homeostatic dendritic-cell maturation | a review paraphrase does not replace opening the Immunity 2026 figures | [S1] |

### 5.3 Method reference

| ID | Other person or team (public source) | Other paper DOI | Method referred to | Condition to check in the technical comparison | Source |
|---|---|---|---|---|---|
| M1 | Brown et al., Cell 2019 | doi:10.1016/j.cell.2019.09.035 | human spleen DC scRNA-seq cited by Immunity 2026, GEO GSE137710 | reanalysis of public data is not shared samples; check tissue, platform and donor source | [S1] |
| M2 | Tabula Sapiens Consortium, Science 2022 | doi:10.1126/science.abl4896 | multi-organ single-cell atlas cited by Immunity 2026, GEO GSE201333 | atlas reanalysis is not a shared spleen sample | [S1] |
| M3 | He et al., J. Allergy Clin. Immunol. 2020 | doi:10.1016/j.jaci.2020.01.042 | human skin scRNA-seq cited by Immunity 2026, GEO GSE147424 | a skin atlas does not replace spleen DC measurements | [S1] |
| M4 | Rojahn et al., J. Allergy Clin. Immunol. 2020 | doi:10.1016/j.jaci.2020.03.041 | human skin scRNA-seq cited by Immunity 2026, GEO GSE153760 | same | [S1] |

### 5.4 Unpublished collaboration and current-post check

| Item | Value | Checked on | Status | Source |
|---|---|---|---|---|
| Subject's current post | Principal Investigator / 高级研究员, Institute of Human Immunology, SMART; news says joined in July 2026 | 2026-12-21 | recorded from the official page | [S10][S13] |
| Other person's current post (if needed) | collaborators’ official pages were not opened one by one on that day | 2026-12-21 | not checked | — |
| Historical paper bylines | Immunity 2026 lists Wuhan University; Molecular Therapy 2026 lists Wuhan University and SMART. The current post is not written back onto older papers | 2026-12-21 | recorded from the byline at publication | [S1][S4] |
| Unpublished collaboration | not checked | 2026-12-21 | [TBD] | — |
| Unpublished progress | do not write results still under discussion as completed | 2026-12-21 | [TBD] | — |

## 6. Unknowns

- PMC full text of Immunity 2026: none, 2026-12-21.
- GEO page metadata: reCAPTCHA, not bypassed, 2026-12-21.
- Molecular Therapy 2026 figures: PMC embargo until 2027-10-07, 2026-12-21.
- JCI 2017 supplement PDF: not opened page by page, 2026-12-21.
- Collaborators’ current-post pages: not opened one by one, 2026-12-21.
- Unpublished collaboration and unpublished progress: [TBD], 2026-12-21.

## 7. Sources

| Tag | Address or DOI | What was read | Read on | Note |
|---|---|---|---|---|
| S1 | publisher PDF of doi:10.1016/j.immuni.2026.01.028 | legends, Table S1, STAR Methods, Limitations, reference DOIs | 2026-12-21 | |
| S2 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5199717/ | JCI 2017 Fig. 5, Table 1, corresponding-author statement | 2026-12-21 | |
| S3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13128924/ | CMI 2026 Figs. 1–6, correspondence, Discussion limits | 2026-12-21 | |
| S4 | PubMed PMID 42528136; Europe PMC; PMC XML PMC13673483 | abstract 93.8%; EMBARGO until 2027-10-07; SMART affiliation | 2026-12-21 | |
| S5 | https://api.openalex.org/authors/A5103964650 | 22 works; mis-merges and retraction flags | 2026-12-21 | |
| S6 | https://api.openalex.org/authors/A5139300760 | 3 papers dated 2026 | 2026-12-21 | |
| S7 | `data/doi_check.tsv`; Crossref API | main-table notice empty; 1 HTTP 404 | 2026-12-21 | |
| S8 | https://pub.orcid.org/v3.0/0009-0002-0669-5037/works | 8 public work groups | 2026-12-21 | |
| S9 | GEO HTML for `GSE313153` and related accessions | reCAPTCHA, not bypassed | 2026-12-21 | |
| S10 | https://smart.org.cn/en/faculty/chengliang | current post and representative-paper list | 2026-12-21 | |
| S11 | `data/network/coauthors.tsv` | main-record co-author counts; Guangming Li split | 2026-12-21 | |
| S12 | doi:10.1016/j.immuni.2026.04.010 ; PMID 42119363 | Preview authors and abstract | 2026-12-21 | |
| S13 | https://smart.org.cn/en/detail/1220.html | joined SMART in July 2026 | 2026-12-21 | |
