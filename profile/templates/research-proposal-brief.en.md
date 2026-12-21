# Research proposal brief (English)

Prepared: <YYYY-MM-DD, time zone>. Subject: <public name of the researcher or group>. Purpose: interview and project discussion, not a formal application text.

> How to use this file. Copy it to `work/<slug>/PROPOSAL_BRIEF.md`. `work/` is a personal workspace and is ignored by `.gitignore`, so it does not enter the public repository. Keep this brief physically separate from the public person profile `PROFILE.md`: the profile holds public information only; this brief is where applicant conditions, task limits and unpublished ideas belong. Never write the applicant’s private conditions, private messages, or unpublished ideas into the public person profile or the public repository. This file is not a person profile. Do not run `check_profile.py`. Delete these quoted instructions when done. Tag every claim in the body with an evidence layer (see section 1).

## 1. Five-layer evidence table

> Every kind of statement in the body must carry its evidence layer. Do not merge the five layers into one sentence such as “the advisor wants to…” or “this has been shown…”.

| Layer | What to write | How to tag it in the body | What it cannot prove |
|---|---|---|---|
| 1) Published evidence | Direct results from a paper | `[Published]` + paper DOI + figure or supplement number | Later unpublished lab results; unmeasured is not negative |
| 2) Limited check of public data or supplements | Only the stated scope | `[Limited check]` + scope checked + boundary that cannot be extrapolated | Cannot be extrapolated to unchecked objects, settings or endpoints |
| 3) Applicant’s prior work | Independently checkable outputs and skills | `[Prior work]` + checkable source (paper, code, data or certificate) | Does not mean the host group already has the same materials or platforms |
| 4) Hypothesis to test | Falsifiable prediction and counterexample | `[To test]` + prediction + result that would overturn it | Not a confirmed mechanism and not a group commitment |
| 5) Group conditions still to confirm | Samples, platforms, ethics, division of labour, unpublished progress | Tag every item `[TBD]` | Public pages or job text cannot replace confirmation in person |

Self-check each filled line:

- Published evidence: <Author Year, doi:10.……, Fig. X / Table SY> `[Published]`
- Limited check: <which public data or supplement; what was checked; what was not> `[Limited check]`
- Prior work: <one independently checkable output or skill> `[Prior work]`
- Hypothesis to test: <what should be seen if it holds; what would show it does not> `[To test]`
- Conditions to confirm: <samples / platforms / ethics / division of labour / unpublished progress> `[TBD]`

## 2. Overlap check and research gap

> First compare later public work from the group, then the closest external competing studies. Failure to find a paper does not mean nobody has done the work. If a new technique is introduced, state which two explanations the old data cannot separate; if that cannot be stated, narrow the question.

Search scope: <databases, date, query or paper list>. For items not read in full, say that only the abstract was seen.

| Comparator | Object | Setting | Key control | Endpoint | Difference from this plan | Evidence layer |
|---|---|---|---|---|---|---|
| Later public work from the group | <object> | <setting> | <control> | <endpoint> | <difference> | `[Published]` or `[TBD]` |
| Closest external study 1 | <object> | <setting> | <control> | <endpoint> | <difference> | `[Published]` |
| Closest external study 2 | <object> | <setting> | <control> | <endpoint> | <difference> | `[Published]` |

If a new technique is introduced:

- Explanation A that the old data cannot separate: <explanation A>
- Explanation B that the old data cannot separate: <explanation B>
- Extra quantity the new technique measures: <measurement>
- How that measurement separates A from B: <one sentence> `[To test]`
- Cases the new technique still cannot separate: <boundary>

Research gap (one sentence): <the comparison still missing at the step where published work stops>

## 3. Main project and two-track design

### 3.1 Single main-project skeleton

Write one main project only. Let the comparison logic choose controls from the start. Do not promise several main projects at once.

| Field | Fill in |
|---|---|
| Core question | <one answerable question> |
| Falsifiable hypothesis | <what should be seen if it holds> `[To test]` |
| Key comparison | <what is compared, under what matching conditions> |
| Minimum materials | <without these, work cannot start> `[TBD]` |
| Independent replicate unit | <donor, individual, batch or other unit; do not treat cell counts or technical repeats as independent units> |
| Primary readout | <pre-specified primary endpoint> |
| Counterexample that would overturn the hypothesis | <what observation would drop or rewrite the hypothesis> |
| Items the applicant can deliver alone | <analysis, reading or pilot results that do not depend on unconfirmed collaboration> `[Prior work]` |
| Items that need collaboration | <samples, platforms, ethics, functional assays or other division of labour> `[TBD]` |

### 3.2 Two-track plan

| Track | When to use | What to do | What it can answer | What it cannot answer |
|---|---|---|---|---|
| Track A | Ideal samples and platforms are available `[TBD]` | <ideal design> | <Track A endpoint> | <alternative explanations that remain> |
| Track B | Ideal materials are not yet available | <pilot or substitute: public data, substitute materials or a coarser readout> | <what Track B can rule out first> | <claims Track B must not make> |

### 3.3 Phased timeline

| Phase | Aim | Minimum deliverable | Condition to enter the next phase | Pivot if it fails |
|---|---|---|---|---|
| Pilot | <first confirm that the measurement holds> | <pilot readout and quality control> | <Go criterion> | <switch to Track B or narrow the question> |
| Independent validation | <recheck the pilot direction on independent units> | <validation result, reported by independent unit> | <Go criterion> | <return to measurement or change the key comparison> |
| Extension | <widen object or setting only after validation holds> | <extension scope and remaining boundaries> | <conditions that must already be met> | <stop at validation; do not list extension as required delivery> |

### 3.4 Go / Pivot criteria

Write these in advance, so the plan is not rewritten halfway through.

| ID | What is observed | Decision | Effect on the design |
|---|---|---|---|
| G1 | <pilot measurement is stable and the direction repeats> | Go | Enter independent validation |
| G2 | <independent validation agrees on the pre-specified units> | Go | Only then discuss extension |
| P1 | <identity or measurement is unstable> | Pivot | Fix the measurement first; do not interpret biology |
| P2 | <key materials or platforms cannot be secured> `[TBD]` | Pivot | Switch to Track B and lower the claims that can be made |
| P3 | <a pre-specified counterexample appears> | Pivot | Drop or rewrite the hypothesis; do not add unrelated aims |

### 3.5 Pool of alternative side lines

> For “could we add X”, first ask which design decision X would change. If X only reflects personal interest and does not change a current main-project decision, keep it as an alternative, not as required delivery.

| Proposed addition X | Which design decision it would change | Does the main project still stand without it | Disposition |
|---|---|---|---|
| <X> | <core question / control / endpoint / materials / none> | <yes / no> | <fold into the main project / keep as alternative> |
| <direction that only reflects personal interest> | none | yes | Alternative; not in phase 1 |

## 4. Decision-changing questions for the interview

> Each question must be able to change the design or the route. State a checked public fact first, then ask. Unpublished progress must be confirmed in person; a public page cannot replace that. A second conversation does not repeat the CV.

| ID | Checked public fact stated first | Interview question | How different answers change the design or route | `[TBD]` status |
|---|---|---|---|---|
| Q1 | <checked fact + DOI or public page and date> `[Published]` | <Can the key materials or paired samples be obtained?> | If yes: Track A. If no: Track B, and lower the claim to the level that can still be measured. | `[TBD]` |
| Q2 | <checked fact> `[Published]` | <How far along are the key platform, ethics or division of labour?> | If secured: write them into minimum materials. If not: the pilot does only what the applicant can deliver alone. | `[TBD]` |
| Q3 | <checked fact> `[Published]` | <Does the group already have unpublished follow-up results?> | If yes: avoid overlap first, then revise the gap. If no: still do not write “nobody has done this” from “I have not heard of it”. | `[TBD]` |
| Q4 | <checked fact> `[Published]` | <Which piece of work would a new member most likely start on, and who would supervise day to day?> | Adjust pilot scope and collaboration items from the answer. Do not treat job text as an assigned task. | `[TBD]` |

Do not repeat in the interview: the CV, the list of representative works, or background already covered in a first conversation.

## 5. Three downstream products and a page-by-page talk-script skeleton

### 5.1 Three products, written separately

| Product | Does this file cover it | Written for | What not to put in it |
|---|---|---|---|
| Discussion brief (this file) | Yes | Yourself and the interview discussion | Do not pass it off as a formal application; do not write it into `PROFILE.md` |
| Formal proposal | No; write it separately in the required application format | Readers named by the application or funder | Do not paste the discussion brief unchanged as the formal text |
| Oral talk script | No; fill the page table below separately | Listeners in the room | Do not repeat the CV in a second conversation |

Narrative order of the oral talk: what I learned → what I now know → what I plan to do.

### 5.2 Page-by-page talk-script table

The figure-source tag must be one of these four; do not invent others: `[Published figure]` `[Public-data reanalysis]` `[Proposed schematic]` `[Structure flowchart]`.

| Page | Title | Core message | Figure-source tag | Speaking points | Risk line |
|---|---|---|---|---|---|
| 1 | <title> | <one sentence> | `[Published figure]` | <state the published fact first> | Do not present a schematic as an experimental result |
| 2 | <title> | <one sentence> | `[Public-data reanalysis]` | <state the check scope and the boundary that cannot be extrapolated> | Do not present a limited check as an independent-cohort conclusion |
| 3 | <title> | <one sentence> | `[Structure flowchart]` | <explain the comparison and the phases> | Do not present TBD conditions as already secured |
| 4 | <title> | <one sentence> | `[Proposed schematic]` | <state the hypothesis, counterexample and Go / Pivot> | Do not present a proposed schematic as existing data |

Add rows for the actual page count. Keep one core message per page.

### 5.3 Sync checklist after a change of focus

After the user or the advisor shifts the focus, revise all of the following together. Do not change only the title or only the last page.

- [ ] Title
- [ ] Hypothesis and the counterexample that would overturn it
- [ ] Aims (still one main project)
- [ ] Samples and minimum materials
- [ ] Timeline and phases
- [ ] Talk pages (title, core message, figure-source tag, speaking points, risk line)
- [ ] Acceptance criteria and Go / Pivot criteria
- [ ] Withdrawn tasks have not been quietly restored later
- [ ] Five-layer evidence tags still match the revised body
