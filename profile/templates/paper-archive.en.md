# Paper archive: <full name>

Prepared: <YYYY-MM-DD, time zone>. Purpose: <exhaustive paper list / version and correction check / base for evidence review>.
Scope: public bibliographic records, public full-text entry points and public correction notices only. Every line below ends with a source tag such as [S3], or says unknown.

> How to use this file. Copy it to `work/<slug>/PAPERS.md`, or copy it into the paper-library index folder as the master index. Keep this file separate from the full profile `PROFILE.md`: search coverage, original-title filing, version statements and reading depth live here; identity, career and public presence stay in `PROFILE.md`. Delete these quoted instructions when done. Do not run `check_profile.py` on this file. Add each database page, CV, institution page, paper page and correction notice you read to section 6 as S1, S2 and so on, with the address, what you read there, and the day you read it.

## 0. Metadata

> Pin down the subject before searching. The same name is not enough. Name variants, past institutions and author IDs are used to find missing items and to keep unresolved same-name records in a separate list.

| Item | Value | Source |
|---|---|---|
| Subject of this archive | <full name; this archive holds only works attributed to this person> | [S1] |
| Search date | <YYYY-MM-DD, time zone; if sources were searched on different days, write the date on each row in section 1> | [S1] |
| Name variants | <Latin spellings, initials, earlier spellings, forms with or without a middle name> | [S1] |
| Institutions over time | <places and years from a public CV or from paper bylines; when the person moved, check the byline on that paper> | [S2] |
| ORCID | <0000-0000-0000-0000, or unknown> | [S3] |
| OpenAlex author id | <A..., note any split or merged records> | [S4] |
| Other author IDs | <PubMed name form, Scopus Author ID, ResearcherID, or unknown> | [S5] |
| Why these IDs are one person | <at least two independent links, for example an institution page that lists the same ORCID, or the same DOI on both the author record and the institution bibliography> | [S3][S4] |

## 1. Search scope and coverage counts

> For an exhaustive request, leave a search record that another reader can check. The most-cited list is a starting point, never the denominator. When sources are incomplete, write "as of this date, confirmed in these sources..." and list the gaps. A curated lab list, a search hit list or a database total is not a complete set.

### 1.1 Search sources

> One row per source actually searched. Also write a row for each source not searched, with status "not checked" and the reason. The hit count is the number of records that source returned, before deduplication. Truncation means a result cap, only the first page, or an incomplete export. Access failure means a sign-in wall, a captcha, a timeout, an API error or a page that would not open.

| Search source | Query or ID | Date | Hits | Truncation or access failure |
|---|---|---|---|---|
| OpenAlex | <author id or name query> | <YYYY-MM-DD> | <count, or not checked> | <none / truncation note / failure note> |
| PubMed | <query> | <YYYY-MM-DD> | <count, or not checked> | <none / truncation note / failure note> |
| Europe PMC | <query> | <YYYY-MM-DD> | <count, or not checked> | <none / truncation note / failure note> |
| Crossref | <DOI list, name or institution query> | <YYYY-MM-DD> | <count, or not checked> | <none / truncation note / failure note> |
| Public CV | <address or file name of the public CV> | <YYYY-MM-DD> | <works listed, or not checked> | <none / truncation note / failure note> |
| Institution page | <institution bibliography or lab paper-page address> | <YYYY-MM-DD> | <works listed, or not checked> | <none / truncation note / failure note> |
| Preprints | <bioRxiv, medRxiv, arXiv or other server query> | <YYYY-MM-DD> | <count, or not checked> | <none / truncation note / failure note> |
| Other | <source name and query> | <YYYY-MM-DD> | <count, or not checked> | <none / truncation note / failure note> |

### 1.2 Counts reported separately

> Report the numbers below separately. Do not add them into one "paper total". Retrieved records include duplicate hits across sources. Deduplicated confirmed works count only independent works whose attribution has been checked. Link a preprint to its journal version after the correspondence is verified, and keep both dates. Count corrections and retractions by notice, and point each notice back to the original paper. Unresolved same-name records stay out of the confirmed count. For excluded records, write the reason. Reading depth follows the material actually opened; a bibliographic hit is not a reading.

| Count | Number | Definition (with date) | Source |
|---|---|---|---|
| Retrieved records | <number> | <how source hit counts were added; duplicates included> | [S4] |
| Deduplicated confirmed works | <number> | <DOI-normalized deduplication; if no DOI, compare title, authors, year and venue; as of which date> | [S4] |
| Preprint–journal pairs | <number> | <pairs verified as the same work; unverified correspondences counted separately> | [S6] |
| Corrections and retractions | <number> | <notices of correction, erratum, retraction or expression of concern; each with notice DOI or stable link> | [S7] |
| Unresolved same-name records | <number> | <records whose name matches but attribution is not closed; excluded from confirmed works> | [S4] |
| Excluded | <number> | <excluded count, and the reason class: another person's work, duplicate record, or item that could not be checked> | [S4] |
| Actual reading-depth coverage | <number> | <how many papers at bibliography only / abstract / full text / figure-by-figure check; as of which date> | [S8] |

Reading-depth breakdown (same date as "Actual reading-depth coverage" above):

| Reading depth | Papers | Note |
|---|---|---|
| Bibliography only | <number> | <title, year, venue, DOI or stable link checked only> |
| Abstract | <number> | <abstract read; figures in the paper not opened> |
| Full text | <number> | <main text opened; figures not checked one by one> |
| Figure-by-figure check | <number> | <key comparisons checked by figure number or supplement> |

## 2. Original-title paper library layout

> File each key paper in its own folder so the main text, supplements and corrections stay together. Name the folder with the original title as published. Replace only characters that the file system forbids; keep the rest of the wording, capitals and punctuation. Forbidden characters are `/ \ : * ? " < > |` and control characters the current system rejects. After replacement, write the full original title back into `文件说明.md` (`NOTES.md` in an English library).

Suggested relative paths (from `work/<slug>/` or from the paper-library root):

```text
papers/<original title, forbidden characters replaced only>/
  NOTES.md             # or 文件说明.md; the archive card for this paper
  <main-text file>     # publisher PDF, author manuscript or JATS XML; file name states the version
  supplements/         # supplementary figures, supplementary tables, Source Data
  corrections/         # correction, retraction or concern notices, plus original-versus-corrected figure comparison
```

Each key-paper folder keeps at least:

- `NOTES.md` (or `文件说明.md`): original title, identifiers, file list, version statement, public data entry points, reading depth, and a missing-item note.
- Main text: the version actually obtained; the file name shows whether it is a publisher PDF, an author manuscript or JATS XML.
- Supplements: supplementary figures, supplementary tables and Source Data; list anything not obtained in the missing-item note.
- Correction notice: if a notice exists, save the notice itself; if a figure was corrected, save the original-versus-corrected comparison and state which version is authoritative.
- Missing-item note: files searched for but not obtained, supplements that would not open, and attachments that need a sign-in, with the entry point and the date searched.

The master index remains this file (`PAPERS.md` or the paper-library index). Paper-level detail lives in that paper's `NOTES.md`; the master table keeps one checkable row. A folder that exists does not mean the paper has been read or checked.

## 3. Per-paper archive card (`NOTES.md` skeleton)

> Copy the whole block below into that paper's `NOTES.md` or `文件说明.md`. Which version is stored locally, and which version a citation refers to, are written as two separate statements. For public data, record only the accession or URL; do not default to bulk-downloading raw large matrices. Fill only the reading-depth level actually reached.

### 3.1 Bibliographic record

| Item | Value | Source |
|---|---|---|
| Original title | <full original title as published> | [S1] |
| Year | <journal-version year; if only a preprint exists, give the preprint year and say so> | [S1] |
| Venue | <journal name, volume, pages, or preprint server> | [S1] |
| DOI | <10...., or none> | [S1] |
| PMID | <number, or none> | [S2] |
| PMCID | <PMC..., or none> | [S2] |
| Work type | <original research / review / preprint / correction or retraction notice / other> | [S1] |
| Archive ID | <same ID as in the section 4 inventory, for example P12> | [S1] |

### 3.2 File list

| Class | Local file name or relative path | Version or date | Status | Source |
|---|---|---|---|---|
| Main text: publisher PDF | <path, or missing> | <version note> | <saved / missing / not checked> | [S1] |
| Main text: author manuscript | <path, or missing> | <version note> | <saved / missing / not checked> | [S3] |
| Main text: JATS XML | <path, or missing> | <version note> | <saved / missing / not checked> | [S2] |
| Supplementary figures | <path, or missing> | <supplement ID> | <saved / missing / not checked> | [S1] |
| Supplementary tables | <path, or missing> | <supplement ID> | <saved / missing / not checked> | [S1] |
| Source Data | <path, or missing> | <file ID> | <saved / missing / not checked> | [S1] |
| Correction notice | <path, or no notice> | <notice date and DOI> | <saved / no notice / not checked> | [S4] |
| Original-versus-corrected figures | <path, or no corrected figure> | <which figure numbers were compared> | <saved / no corrected figure / not checked> | [S4] |
| Missing items | <list files not obtained> | <entry point and date searched> | <missing-item note written> | [S1] |

### 3.3 Local version versus citation statement

| Item | Value |
|---|---|
| Version actually stored locally | <publisher PDF / author manuscript / JATS XML / preprint; file date or version number> |
| Version used when citing | <journal version of record / preprint as of a given date / text after correction> |
| If the two statements differ | <which section, figure or table differs; how the citation is labelled> |
| After a correction, what is authoritative | <which figures or passages the notice replaces; whether the older local file is kept for audit> |

### 3.4 Public data entry points

> Record only the accession or URL. For raw large matrices, controlled-access data and repositories that need an application, write the entry point and the access condition. Recording an accession is not the same as having downloaded or recomputed the data.

| Data source | Accession or URL | Access condition | Downloaded in this library? | Source |
|---|---|---|---|---|
| <GEO / SRA / ArrayExpress / journal Source Data / other> | <accession or https://...> | <public / application required / unknown> | <not downloaded / metadata only / which files were downloaded> | [S5] |

### 3.5 Reading depth

> Tick only the highest level actually reached. If only the abstract was read, do not add figure numbers, sample sizes or mechanisms the abstract does not give.

- [ ] Bibliography only
- [ ] Abstract
- [ ] Full text
- [ ] Figure-by-figure check

Reading note for this paper: <which files were opened on which day; which figure numbers or supplements were checked; what is still unopened>

## 4. Work-by-work inventory

> Keep six lists apart. Each row needs at least the original title, year, type, DOI or stable link, attribution basis, version relation, reading depth and source. Attribution basis says why the work is counted as this person's, for example author ID, ORCID, institution byline or a CV entry. Version relation records a preprint–journal pair, a correction linked to the original, or "no related version". Unresolved same-name records and excluded records stay out of the deduplicated confirmed-work count in section 1.2.

### 4.1 Confirmed original research

| ID | Original title | Year | Type | DOI or stable link | Attribution basis | Version relation | Reading depth | Source |
|---|---|---|---|---|---|---|---|---|
| P1 | <original title> | <year> | original research | <doi:10.... or https://...> | <author ID / ORCID / institution byline / CV> | <none / matching preprint ID / matching correction notice> | <bibliography only / abstract / full text / figure-by-figure check> | [S1] |

### 4.2 Reviews

| ID | Original title | Year | Type | DOI or stable link | Attribution basis | Version relation | Reading depth | Source |
|---|---|---|---|---|---|---|---|---|
| R1 | <original title> | <year> | review | <doi:10.... or https://...> | <author ID / ORCID / institution byline / CV> | <none / matching preprint ID / matching correction notice> | <bibliography only / abstract / full text / figure-by-figure check> | [S1] |

### 4.3 Preprints

| ID | Original title | Year | Type | DOI or stable link | Attribution basis | Version relation | Reading depth | Source |
|---|---|---|---|---|---|---|---|---|
| PP1 | <original title> | <year> | preprint | <doi:10.... or https://...> | <author ID / ORCID / institution byline / CV> | <matching journal DOI, or no journal version found yet> | <bibliography only / abstract / full text / figure-by-figure check> | [S6] |

### 4.4 Corrections and retractions

| ID | Original title | Year | Type | DOI or stable link | Attribution basis | Version relation | Reading depth | Source |
|---|---|---|---|---|---|---|---|---|
| C1 | <notice title> | <year> | <correction / erratum / retraction / expression of concern> | <notice DOI or https://...> | <authors and DOI of the original paper the notice points to> | <original-paper ID, for example P1; which figures or passages were replaced> | <bibliography only / abstract / full text / figure-by-figure check> | [S7] |

### 4.5 Unresolved same-name records

| ID | Original title | Year | Type | DOI or stable link | Attribution basis | Version relation | Reading depth | Source |
|---|---|---|---|---|---|---|---|---|
| U1 | <original title> | <year> | <type> | <doi:10.... or https://...> | <name matches, but a second independent link is missing; write what was already checked> | <known version relation, or unknown> | <bibliography only / abstract / full text / figure-by-figure check> | [S4] |

### 4.6 Excluded

| ID | Original title | Year | Type | DOI or stable link | Attribution basis | Version relation | Reading depth | Source |
|---|---|---|---|---|---|---|---|---|
| X1 | <original title> | <year> | <type> | <doi:10.... or https://...> | <exclusion reason: another person's work / duplicate record / could not be checked; write the evidence> | <if it was once linked by mistake, say that the link was split> | <bibliography only / abstract / full text / figure-by-figure check> | [S4] |

## 5. Unknowns

> Everything looked for and not found, or sources that would not open, so the reader does not mistake silence for a finding.

- <item>: unknown, searched <where> on <date>

## 6. Sources

> One row per source. Use the address you really opened, a DOI for papers, and the day you read it. Say what you read there. A page that needed a login or showed a security check is not a source.

| Tag | Address or DOI | What was read | Read on | Note |
|---|---|---|---|---|
| S1 | <https://...> | <what the page says that is used above> | <YYYY-MM-DD> | <optional> |
