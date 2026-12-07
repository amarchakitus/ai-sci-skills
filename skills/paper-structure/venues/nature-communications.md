# Nature Communications (Nat. Commun.)

**Verified:** 2026-12-07 against the journal's own pages:
<https://www.nature.com/ncomms/submit/article>,
<https://www.nature.com/ncomms/submit/how-to-submit>,
<https://www.nature.com/ncomms/submit/guide-to-authors>,
<https://www.nature.com/ncomms/submit/editorial-process>,
<https://www.nature.com/ncomms/submit/policy>,
<https://www.nature.com/ncomms/submit/tpr-faq>,
<https://www.nature.com/ncomms/editorial-policies/reporting-standards>,
<https://www.nature.com/ncomms/editorial-policies/peer-review>,
<https://www.nature.com/ncomms/for-reviewers/writing-your-report>,
<https://www.nature.com/nature-portfolio/editorial-policies/ai>, and the
"Guide to formatting articles" PDF,
<https://www.nature.com/documents/ncomms-formatting-instructions.pdf>
(**revised May 7, 2021**). nature.com bounces automated requests through a
cookie check; pages were read through its no-cookie fallback.
<https://www.nature.com/ncomms/editorial-process> redirect-looped and was
replaced by the `/submit/editorial-process` page. **The live Article page and
the 2021 formatting PDF disagree on the abstract and main-text limits (see
below); confirm against the checklist the editor sends with the revision
request.**
**Register:** `journal-manuscript`

Open-access multidisciplinary journal across the biological, physical,
chemical and Earth sciences. Papers must "represent important advances of
significance to specialists within each field" — the bar is a real advance
for the field, without Nature's demand for interdisciplinary reach. An ML
weather paper here can be argued to atmospheric scientists and forecasters
rather than to all of science.

## Section skeleton

Closer to IMRaD than Nature, with fixed headings: "The text must be split
into the sections given below. **No other section headings are permitted.**"
Methods comes after Discussion and before the references (not after them as
at Nature), and there is no Conclusions section.

1. **Title, Authors.**
2. **Abstract** — unreferenced; see Abstract.
3. **Introduction** — **no subheadings**. Background and rationale; the
   **final paragraph must begin with a phrase like "In this work" or "Here, we
   show"** and summarise the major results in the present tense. Results of
   the current study may be discussed **only in that final paragraph**.
4. **Results** — divided into subheaded sections; subheadings **≤60
   characters, not numbered, no secondary subheadings**.
5. **Discussion** *(optional)* — succinct, **no subheadings**. This is where
   a conclusion goes; a separate Conclusions heading is not permitted.
6. **Methods** *(optional)* — subheaded (≤60 characters); enough detail that
   the work "can be reproduced without reference to other papers".
   Typically under 3,000 words and excluded from the main-text count. Any LLM
   use is documented here.
7. **Data Availability** — always required, its own section.
8. **Code Availability** *(if applicable)* — its own section, separate from
   Data Availability, before the references.
9. **References.**
10. **Acknowledgements** *(optional; include funding)*, **Author
    Contributions**, **Competing Interests**.
11. **Figure legends, Tables.** Supplementary Information is a separate PDF.

## Limits

| Article type | Body | Figures + tables |
| --- | --- | --- |
| Article | ideally ≤5,000 words (live Article page); ≤6,000 (2021 formatting PDF) | up to 10 |
| Article, under 2,000 words | — | no more than 4 |
| Methods | typically <3,000 words | — |

**What counts toward the body:** main text only — the Article page excludes
Abstract, Methods, References and Figure legends from the 5,000-word figure;
the 2021 PDF's 6,000-word figure excludes figure legends and Methods. Write
to 5,000. Schemes are not used (make them figures); a limited number of
uncaptioned structure graphics and numbered equations may be added.
Supplementary Information has no stated limit but only these items are
allowed in it: Supplementary Figures, Tables, Methods, Notes, Discussion and
References. Initial submissions are format-flexible: "within reason, style
and length will not influence consideration", and formatting requirements
are applied at revision.

Figure legends: short standalone title plus a legend of **up to 350 words**
covering every panel. Title: **15 words or fewer**, no punctuation or puns.

## Abstract

Unstructured, **no references**, no acronyms or abbreviations, no graphical
abstract. Length: **≤200 words on the live Article page; ≤150 words in the
2021 formatting PDF (unresolved conflict; 150 satisfies both)**. It serves as
a general introduction and a brief non-technical summary: begin with
background and rationale; the **final sentence begins "In this work" or
"Here, we show"** (or similar) and summarises the major results in the
present tense. Note the contrast with Nature, whose summary paragraph is
fully referenced.

## References

Nature style: "Author list. Title in sentence case. *Journal* **volume**,
pages or article number (year)." Cited as superscript numbers; numbered in
order of citation in the text first, then figure legends, table legends and
boxes. **Should not exceed 70.** Only published or accepted papers and
preprints ("Preprint at <DOI or URL> (year)") may be cited — **no
"submitted" or "under review"**; datasets with DOIs are citable; websites only
if in common use or curated, never personal sites; no footnotes or endnotes;
one work per reference, no duplicates. With BibTeX, paste the `.bbl` contents
into the main `.tex` and delete `\bibliography`/`\bibliographystyle`.
Supplementary References are self-contained, numbered from 1.

## Required apparatus

- **Data Availability** statement — in the manuscript and entered in the
  submission system, giving access conditions for the "minimum dataset(s)
  necessary to interpret, verify and extend the research"; refer to the
  Source Data file if there is one. Editors may request **source data**
  (Excel or zipped) at acceptance, at minimum the numbers behind graphs.
  Large datasets in Supplementary Information are strongly discouraged.
- **Code Availability** statement for any custom code or algorithm central to
  the conclusions: how to access it, licence and restrictions; deposit custom
  code in a repository where it is freely and enduringly accessible
  (DOI-minting such as Zenodo or Code Ocean is the stated best practice); list
  third-party software versions and relevant parameters. Code must be shared
  with editors and reviewers during review, and reviewers may be asked to
  check it.
- **Reporting summary** — required for life sciences, behavioural and social
  sciences, and ecology, evolution and environmental sciences; in physical
  sciences only for solar cells and lasing. **Unverified whether an ML weather
  paper is classed as environmental sciences here**; ask the editor.
- **Author Contributions** (by initials) and **Competing Interests**
  (financial and non-financial, covering all authors) — required.
- **LLMs**: cannot be authors; use "should be properly documented in the
  Methods section". Springer Nature's AI policy applies: language polishing is
  permitted, extensive writing support or AI-suggested analyses require
  verification and disclosure, AI-fabricated content and undisclosed
  AI-generated core reasoning are not permitted.
- **Language rules** in the formatting guide: avoid "novel", "new", "for the
  first time", "unprecedented", and exaggeration ("extremely",
  "outstanding"); no statements based on data not in the manuscript or
  unpublished.

## Review model

Referees are anonymous unless they sign; **double-anonymized review is
optional**, and anonymizing the manuscript is the authors' responsibility.
**Transparent peer review is mandatory**: every primary research paper
submitted from 1 November 2022 is published with a peer review file
(reviewer comments and author rebuttals); authors can only suggest redactions
of confidential material. Revised versions go back to some or all of the
original referees, are usually due within two months, and at most two
resubmissions are considered. The number of referees is not stated on the
page fetched. No presubmission enquiries.

**Preprints**: supported; "preprint archives do not compromise novelty", and
papers published independently during review do not either. For a paper extending a published conference paper, the Nature Portfolio
policy requires a substantial extension and a citation (checked on the
Nature page, not the Nat. Commun. one).

## Submission mechanics

Online system at <https://mts-ncomms.nature.com/>. Initial submission: text
and figures in **one file — Word, TeX/LaTeX or PDF — up to 30 MB**, with a
cover letter (corresponding-author contact, why the work matters to this
readership, suggested reviewers, any prior editor contact). Final figures:
**vector** (EPS, AI, PDF) for line art and graphs, **TIFF at ≥300 dpi** for
bitmaps, each as an individual file with editable text, no larger than one
A4 page (260 × 179 mm); panels labelled a, b, c with no sub-panels; avoid
red-green pairs and rainbow colour maps. Tables editable (Word table menu or
LaTeX `table`), black and white, not subdivided. Equations editable, not
images; display equations numbered and cited as "Equation (X)".
Supplementary items cited as "Supplementary Fig. 1", never "Fig. S1".
Open access with an article processing charge (**amount not verified**).

## What reviewers here punish

From the journal's editorial and reviewer guidance; nothing here comes from
a review cycle yet.

- **No conceptual or methodological advance.** Editors screen on "novelty and
  potential impact", scope, and "the conceptual or methodological advances
  described in the paper"; papers that fail are not sent to referees. For an
  AI weather model, a benchmark improvement needs to be shown to matter to
  the field — what forecasting or understanding it enables — rather than
  presented as the advance itself.
- **Conclusions beyond the evidence.** Reviewers are asked "whether
  sufficiently strong evidence is provided for the authors' claims" and to
  judge "the validity and comprehensiveness of any statistical tests".
- **Data or code reviewers cannot see.** Reviewers "have the right to view
  the data and code that underlie the work" and are told to request missing
  essential data before reporting.
- **Insufficient context.** Reviewers assess whether results are given
  "sufficient context and consideration of previous work" and whether
  literature is referenced appropriately.
