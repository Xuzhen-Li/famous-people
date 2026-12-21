# Evidence matrix: <full name>

Prepared: <YYYY-MM-DD, time zone>. Purpose: <cross-paper check of key claims / limits on wording allowed in public text / record of public-data recheck boundaries>.
Scope: public papers, public supplements, public data entry points and public institution pages that were actually opened. Every line below ends with a source tag such as [S3], or says unknown.

> How to use this file. Copy it to `work/<slug>/EVIDENCE_MATRIX.md`. Keep this file separate from the public profile `PROFILE.md`: figure-by-figure checks, safe wording, public-data rechecks and collaboration tiers live here; identity and career stay in `PROFILE.md`. Search coverage and original-title filing live in `PAPERS.md`. Delete these quoted instructions when done. Do not run `check_profile.py` on this file. Add each paper, figure, supplement and public data page you read to section 7 as S1, S2 and so on, with the address, what you read there, and the day you read it.

## 0. Four source layers and conflict rules

> Before writing any cross-paper judgement, label which layer the sentence comes from. The four layers do not carry the same weight and must not be joined into one unsourced conclusion.

| Source layer | What this layer is | What it can support | What it must not be treated as |
|---|---|---|---|
| Primary research | <main text, figures, supplements and methods of a published paper or preprint> | <results the study reports directly, within its materials, comparisons and readouts> | <a replication by another study, or unpublished follow-up from the same team> |
| Review | <review, perspective or textbook-style summary> | <how the authors summarise the literature; useful for finding the primary source> | <independent experimental evidence; a review paraphrase does not replace opening the original figure> |
| Personal study notes | <reading notes, translated explanations, lecture notes> | <reminders of the question and of the figure numbers still to check> | <citable evidence; restating a primary paper in notes is not a second measurement> |
| Project discussion draft | <a plan, outline or discussion note not released as a public profile> | <comparisons still to test, and conditions still to confirm with a team> | <a published fact, or a public record that may be written into `PROFILE.md`> |

Conflict rules:

- When a corrected figure conflicts with an older local file: the publisher correction notice and the replacement figure or text are authoritative. Keep the older local file for audit, and state the local version and the citation statement in that paper's `NOTES.md` (or `文件说明.md`). Figures the notice does not mention are still checked against the main-text version named in the citation statement.
- Unmeasured items stay blank: if an experiment did not measure an item, leave the cell blank and write "not measured". A blank means no data. Do not enter 0 when counting, and do not write an unmeasured item as a negative result.
- Main text and a translated explanation: a Chinese explanation, study notes or a discussion draft that restates the same paper sit in the same source layer as a rewording of that paper. They are not an independent replication. An independent replication needs another set of materials, another experiment, or another published study, and the table must name the independent unit.
- When a preprint and a journal version conflict: write both dates and the figure or passage that differs. Public citation follows the citation statement declared on the paper archive card (section 3.3 of the paper-archive template).

Default statement used in this matrix: <for example: journal version of record; if a correction exists, the corrected text. Date: YYYY-MM-DD>

## 1. Cross-paper figure-level check and safe-wording table

> One row per key claim. The figure number or supplement must carry a version (journal version of record, preprint as of a given date, or corrected figure). Name the species and tissue, and state whether n is donors, animals, independent experiments or another unit. If only the abstract was read, do not add figure numbers, sample sizes or mechanisms the abstract does not give. Safe wording is the sentence current evidence allows in public text. The do-not-write line is a sentence on the same claim that goes beyond the evidence.

| ID | Key claim | Paper and figure or supplement (with version) | Species, tissue and independent unit (n) | Comparison and control | Limits and explanations not ruled out | Safe wording | Do-not-write line |
|---|---|---|---|---|---|---|---|
| E1 | <the claim to check, in plain words> | <author year; Fig. X / Table Y; journal version of record, or preprint date, or after correction> | <species; tissue or cell source; n=..., unit is ...> | <treated group versus which control; which readout is compared> | <measurement boundary; other explanations that still stand> | <public sentence the evidence allows> | <sentence beyond the evidence, barred from public text> |

Check status (same IDs as the table above):

| ID | Reading depth | Local file and version | Checked on | Source |
|---|---|---|---|---|
| E1 | <bibliography only / abstract / full text / figure-by-figure check> | <relative path; publisher PDF / author manuscript / JATS XML / preprint> | <YYYY-MM-DD> | [S1] |

## 2. Causal and mechanistic boundary checklist

> Run every key claim through the four checks below. A tick means the boundary was applied and the result was written on the matching row in section 1. If an item is unticked, narrow the safe wording first.

- [ ] Keep sufficiency of an added signal separate from necessity of removing the natural signal. A phenotype after adding a signal supports only that the signal was sufficient to produce that readout under those experimental conditions. Supporting "without this natural signal the process cannot occur" needs a removal or blockade experiment, with a note on whether removal was specific and whether rescue was shown.
- [ ] Spatial proximity or co-localisation supports only that the two signals sit near each other on that section, with those markers and that quantification. Induction, maintenance or a causal role needs intervention or time-order evidence; proximity itself is not written as induction.
- [ ] A rise in transcript level, or a rise in a phenotypic marker, supports only that the readout increased under that condition. Stable function, long-term fate or in-vivo potency needs the matching functional assay; a marker change is not written as proven function.
- [ ] When two studies differ in species, tissue, sampling time, treatment or readout, record the difference first as a between-study difference. Until comparable conditions have been controlled, do not write the difference directly as a tissue effect, a species effect or a developmental-stage effect.

Claim IDs already checked: <E1, E2, ...>
Boundaries still waiting for an experiment or for the original figure to be opened: <list IDs and which class of evidence is missing>

## 3. Cross-field concept map (optional)

> Fill this section when the reader is entering from another field. Each row maps a concept the reader already uses onto the measurement or mechanism that actually corresponds in the target field. An analogy is only a way in; write separately where the analogy fails. If no cross-field note is needed, leave the section empty and write "section unused".

| Concept in the reader's field | Corresponding concept in the target field | Transferable skill | Analogy that does not hold | Reading order and self-check question |
|---|---|---|---|---|
| <concept or method in the original field> | <corresponding concept, cell population, readout or assay in the target field> | <analysis, experimental or writing skill that can be carried over> | <a mapping that looks similar but cannot be carried over directly> | <which paper to read first and which figure to check; self-check: if which control is removed, the conclusion no longer holds?> |

Reading order: <1. ... 2. ...>
Self-check questions: <at least one question pointing to an ID in section 1>

## 4. Limited public-data and supplement recheck log

> State the recheck scope: an internal check of supplements against the same paper, or a limited check against independent public metadata. An internal supplement check can only show whether tables or figures inside that paper agree; it is not an independent-cohort replication. If raw large matrices were not downloaded or recomputed, say so. Keep the judgement the recheck can support separate from the boundary that must not be extrapolated.

| ID | Data-source URL or accession | Recheck script or method | Recheck type | Recheck result | Judgement supported | Boundary not to extrapolate | Source |
|---|---|---|---|---|---|---|---|
| D1 | <https://... or GEO/SRA or other accession> | <relative script path, software and key parameters, or manual check steps> | <internal supplement check / independent public metadata> | <which fields were checked; agree, disagree, or unfinished> | <judgement this recheck allows> | <tissue, cohort, species or causal sentence that must not be generalised> | [S2] |

Recheck-type notes:

- Internal supplement check: <compare the same paper's supplements or Source Data with figures or numbers in the main text>
- Independent public metadata: <sample table, accession or version record from another public repository; state whether the samples are the same batch as in the paper>

## 5. Three-tier collaboration check

> Fill the three tiers separately. Do not write the second or third tier as collaboration. Only tier 5.1 may say "collaborated on that paper". Topic overlap is for comparative reading only. Method reference is for technical comparison only. Current posts follow the institution's official page on the day checked. Unpublished collaboration and unpublished progress are always marked `[TBD]`.

### 5.1 Published co-authorship

> Only this tier may say "collaborated on that paper". Each row carries the paper DOI, both author positions, and a sentence that can be checked in the corresponding-author statement or the contribution statement. Copy author positions from the published list; do not infer contribution from last-author or co-author status alone.

| ID | Other person's name (as published) | Paper DOI | Subject's author position | Other person's author position | Corresponding-author or contribution statement | Sentence allowed | Source |
|---|---|---|---|---|---|---|---|
| A1 | <name on the public paper> | <doi:10....> | <Nth author / co-first / corresponding, as printed> | <Nth author / co-first / corresponding, as printed> | <quoted statement, or "the paper does not list contributions separately"> | collaborated on that paper | [S1] |

### 5.2 Topic overlap

> Both sides have published on a related scientific question, but they do not share a byline. This tier is for comparative reading only and is not written as collaboration.

| ID | Other person or team (public source) | Other paper DOI | Overlapping scientific question | Difference to check in comparative reading | Source |
|---|---|---|---|---|---|
| T1 | <public name or team name> | <doi:10....> | <the question itself, in plain words> | <how materials, controls, readouts or conclusion boundaries differ> | [S3] |

### 5.3 Method reference

> The other paper supplies a technique, analysis pipeline or experimental design that can be compared, without a shared byline and without necessarily asking the same scientific question. This tier is for technical comparison only.

| ID | Other person or team (public source) | Other paper DOI | Method referred to | Condition to check in the technical comparison | Source |
|---|---|---|---|---|---|
| M1 | <public name or team name> | <doi:10....> | <method name and where it sits in the paper> | <sample type, platform, key parameters or control design> | [S4] |

### 5.4 Unpublished collaboration and current-post check

> Fill a current post only from the institution's official page or the lab's public page, and write the date checked. If a meeting abstract, press note or spoken introduction mentions a collaboration, first check whether a co-authored paper exists; without a shared byline, do not promote the item to tier 5.1. Unpublished progress, unpublished joint projects and privately heard collaborations are always marked `[TBD]`.

| Item | Value | Checked on | Status | Source |
|---|---|---|---|---|
| Subject's current post | <institution, department and title on the official or lab page> | <YYYY-MM-DD> | <recorded from the official page / not shown on the official page / not checked> | [S5] |
| Other person's current post (if needed) | <the other institution's official page on that day> | <YYYY-MM-DD> | <recorded from the official page / not shown on the official page / not checked> | [S6] |
| Unpublished collaboration | <write only "lead still to confirm" or "not checked"; do not write details as fact> | <YYYY-MM-DD> | [TBD] | [S7] |
| Unpublished progress | <do not write results still under discussion as completed> | <YYYY-MM-DD> | [TBD] | [S7] |

## 6. Unknowns

> Items looked for and not found, figures not opened, or data entry points that could not be reached.

- <item>: unknown, searched <where> on <date>

## 7. Sources

> One row per source. Use the address you really opened, a DOI for papers, and the day you read it. Say what you read there. A page that needed a login or showed a security check is not a source.

| Tag | Address or DOI | What was read | Read on | Note |
|---|---|---|---|---|
| S1 | <https://...> | <what the page says that is used above> | <YYYY-MM-DD> | <optional> |
