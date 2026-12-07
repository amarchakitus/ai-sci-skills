# Nature

**Verified:** 2026-12-07 against Nature's own pages:
<https://www.nature.com/nature/for-authors/formatting-guide>,
<https://www.nature.com/nature/for-authors/initial-submission>,
<https://www.nature.com/nature/for-authors/editorial-criteria-and-processes>,
<https://www.nature.com/nature/for-authors/matters-arising>,
<https://www.nature.com/nature/editorial-policies/reporting-standards>,
<https://www.nature.com/nature/editorial-policies/preprints-conference-proceedings>,
<https://www.nature.com/nature-portfolio/editorial-policies/peer-review>,
<https://www.nature.com/nature-portfolio/editorial-policies/ai>, and the
editorial announcing universal transparent peer review,
<https://www.nature.com/articles/d41586-025-01880-9>. nature.com bounces
automated requests through a cookie check (idp.nature.com); the pages were
read through its no-cookie fallback, so layout may have been lost but text
was present. <https://www.nature.com/nature/for-authors/content-types> could
not be loaded (redirect loop). **The formatting guide and the
initial-submission page disagree on two numbers (figure legend length, see
below); confirm in a browser before final submission.**
**Register:** `journal-manuscript`

Weekly multidisciplinary journal. The reader is a scientist outside your
field: an Article must report a result of "outstanding scientific importance"
reaching "a conclusion of interest to an interdisciplinary readership". An ML
weather paper here is argued as a claim about the atmosphere, about
predictability, or about what forecasting can now do, not as a model release.

## Section skeleton

Nature departs from the IMRaD default in four places: the abstract is a
referenced summary paragraph that also serves as the Introduction's opening,
no Introduction/Results/Discussion/Conclusions headings are prescribed,
Methods sits after the references and figure legends and is online-only, and
data and code statements live at the end of Methods. The guide's order is:

1. **Title, authors, affiliations.**
2. **Summary paragraph** (bold first paragraph) — fully referenced, ~200
   words; see Abstract. It is not a separate abstract above an Introduction;
   it opens the paper.
3. **Main text** — "Sections are separated with subheadings to aid
   navigation", each subheading **at most 40 characters including spaces**.
   The guide names no Introduction, Results, Discussion or Conclusions
   headings; check recent Articles in your subject for how the opening and
   closing are handled. There is no Conclusions section to write.
4. **Main references** (numbered in order of first citation).
5. **Tables**, each with a one-line bold title, then **figure legends**,
   listed one after another after the reference list.
6. **Methods** — after the figure legends, in the same file. "As concise as
   possible but complete enough to allow replication", short bold
   subheadings, **no figures or tables**. Appears in the PDF and online HTML,
   **not in print**, so anything a reader of the print page needs cannot live
   only here. Legends must not contain methods detail when a Methods section
   exists. Methods must include separate **Data availability** and **Code
   availability** statements, and documentation of any LLM use.
7. **Methods references** — numbering continues from the last main-text
   reference.
8. **Acknowledgements; funding statement; author contributions; competing
   interests; additional information.**
9. **Extended Data legends.** Extended Data (online-only display items) is
   the main overflow for figures; Supplementary Information is for "essential
   background" only and **should not contain figures**.

## Limits

| Article type | Body | Figures + tables |
| --- | --- | --- |
| Article, 6 pages (physical sciences "normally" run to 6 pages on average) | ~2,500 words (summary plus body text) | ~4 modest display items |
| Article, 8 pages (biological, clinical, social sciences) | ~4,300 words | 5-6 modest display items |
| Methods (all Articles) | "does not typically exceed 3,000 words" ("but may be longer if necessary") | none allowed in Methods |
| Extended Data | — | typically up to 10 (multi-panel) items |
| Matters Arising | ideally ≤1,200 words | ideally 1-2 small items, plus ≤3 Extended Data items |

**What counts toward the body:** the summary paragraph plus main text. Word
counts exclude title, author list, acknowledgements and references; Methods
has its own guideline. Display items share the page budget with text: a
modest display item (about a quarter page) costs roughly 270 words, a
half-page composite figure roughly 600. Final print length is at the editor's
discretion, and papers that "significantly exceed these limits" must be
shortened before acceptance. At initial submission "within reason, style and
length will not influence consideration".

Figure legends: **under 300 words each** per the formatting guide, **under
250 words each** per the initial-submission page (**unresolved conflict**;
write to 250). Each legend begins with a brief title sentence and must define
all error bars and statistics.

Title: two printed lines, **75 characters including spaces**, normally without
numbers, acronyms, abbreviations or punctuation.

## Abstract

Called the **summary paragraph**. About **200 words**, unstructured, **fully
referenced** (unlike most journals, citations are expected in it), and
written for readers outside the discipline. Avoid numbers, abbreviations,
acronyms and measurements unless essential. Prescribed shape: 2-3 sentences
of basic introduction, background and rationale; the main conclusions
introduced by "Here we show" or an equivalent; then 2-3 sentences putting the
result in wider context. No keywords.

## References

Numbered in order of appearance, cited as **superscript numbers**, not in
brackets (unless confusable with a superscript). Surname first, initials
after; list all authors unless more than five, then first author "et al.";
article titles upright, journal titles italic and abbreviated, volume bold.
Each number refers to a single publication. **Typically no more than 50
references** in the main list; **Methods and Supplementary Information
references do not count** toward it, so method citations should go in
Methods. Preprints are cited as "Preprint at <URL> (year)".

## Required apparatus

- **Data availability** statement, in Methods under "Data availability".
  Full data access is required at publication, and data must be provided to
  referees if needed for review. For **Earth, space and environmental
  sciences** Nature is named among journals that require deposit in a
  community repository where one exists; otherwise a general repository
  (figshare, Dryad, Zenodo).
- **Code availability** statement for custom code central to the claims, as a
  separate section after the data statement. Such code "must be made
  available to editors and referees upon request", and Nature **peer reviews
  custom code** when it is central to the manuscript. Deposit in a
  DOI-minting repository (Zenodo, Code Ocean are named); OSI-approved licence
  encouraged.
- **Reporting Summary** — required for life sciences and behavioural and
  social sciences Articles (the reporting-standards page also lists ecology,
  evolution and environmental sciences); in physical sciences only for solar
  cells and lasing claims. **Unverified whether an ML weather paper falls
  under the environmental-sciences summary**; ask the editor. Published with
  the paper when required.
- **Statistics**: "comprehensive information on the statistical analyses"
  must be in the paper.
- **Author contributions** statement; **competing interests** statement
  (required for all content); separate **funding statement** where the work
  arose from a specific grant; corresponding author for materials.
- **LLMs**: cannot be authors; use "should be properly documented in the
  Methods section". The Springer Nature AI policy grades use by risk: language
  polishing and formatting help are permitted (disclosure encouraged);
  extensive writing support, AI-suggested analyses or literature comparison
  are permitted only with human verification and disclosure; AI-fabricated
  data, undisclosed AI-generated core reasoning, and photorealistic generated
  images are not permitted.
- **Related manuscripts** with overlapping authors under consideration or in
  press elsewhere must be disclosed and supplied.

## Review model

Referees are anonymous unless they sign; authors are visible to referees
unless they elect **double-anonymized review, which is optional**, chosen at submission, and anonymization is
the authors' job — editors do not check it. **Transparent peer review is
automatic**: research Articles from new submissions on or after 16 June 2025
are published with the referee reports and author responses; referees stay
anonymous unless they choose otherwise. The pages fetched do not say whether
authors can opt out (**unverified**).

Most submissions are declined by editors without review. Revisions need a
point-by-point response to every referee. Appeals are considered only for an
evident error or new critical data.

**Preprints**: the submitted version may be posted at any time, under any
licence, and is not prior publication; the accepted version may be posted 6
months after publication; the published version may not. Talking to
reporters about a preprint is allowed if its unreviewed status is made clear.
A paper extending a **published conference paper** (e.g. an ML proceedings
paper) is considered only if it is "a substantial extension of results,
methodology, analysis, conclusions and/or implications", and the proceedings
paper must be cited.

## Submission mechanics

Online system at <https://mts-nature.nature.com/>. Initial submission is
format-flexible: text and figures in **one Word or PDF file, up to 30 MB**,
**with line numbers** (number PDFs yourself). **LaTeX is accepted only at the
acceptance stage — supply a PDF before then**; LaTeX papers are converted to
Word after acceptance, and Word with style tags removed is the preferred
final format. No Nature LaTeX template is mentioned. Double-spaced, 12-point
Times New Roman preferred. High-resolution figures are not wanted at initial
submission and are supplied only when an editor asks. Figure widths 90 mm
(single column) and 180 mm (double), maximum depth 170 mm. Use plain text or
Symbol font for formulae where possible; equation editors only when needed.
The cover letter is optional and **not shared with referees**, so it can
carry confidential context.

## What reviewers here punish

From Nature's own editorial criteria; nothing here comes from a review cycle
yet.

- **Not arresting.** The editorial screen asks whether the result seems
  "novel, arresting (illuminating, unexpected or surprising)"; most papers
  stop there, and the rejection "is not a reflection on the technical
  validity". For an AI weather model, a skill gain on a standard benchmark is
  a specialist result; the paper has to say what it changes beyond the
  leaderboard (a phenomenon now predictable, a predictability limit revised,
  an operational or physical consequence) and say it in the summary
  paragraph.
- **A conclusion only one community cares about.** The criterion is "a
  conclusion of interest to an interdisciplinary readership", and referees
  are asked "who will be interested in the new results and why".
- **Technical failings that leave the case unestablished.** Referees are
  asked to identify them; with code peer review in place, a model whose code
  central to the claims cannot be shared with referees invites exactly this.
