# Science (Research Article and Report)

**Verified:** 2026-12-07, with a caveat. Every science.org page returned
HTTP 403 when fetched directly, including the Word template and the AI-use
PDF, so **no page was read in full**. Every fact below comes from
search-engine excerpts of these official pages:
<https://www.science.org/content/page/science-information-authors>,
<https://www.science.org/content/page/instructions-preparing-initial-manuscript>,
<https://www.science.org/content/page/instructions-authors-new-research-articles>,
<https://www.science.org/content/page/instructions-authors-revised-research-articles>,
<https://www.science.org/content/page/information-authors-research-articles>,
<https://www.science.org/content/page/preparing-manuscripts-using-latex>,
<https://www.science.org/content/page/science-journals-editorial-policies>,
<https://www.science.org/content/blog-post/change-policy-use-generative-ai-and-large-language-models>,
<https://www.science.org/cms/asset/cea1081d-3aa4-42a2-96b7-72290067116a/sept26_science_journals_guidelines_ai_use.pdf>,
<https://www.science.org/content/blog-post/leveraging-metrics-drive-data-sharing-science-journals>,
<https://www.science.org/pb-assets/PDF/Information%20for%20reviewers/Instructions%20for%20Reviewers%20of%20Reports-1630080682.pdf>.
Treat the whole file as **unverified**, and read the pages in a browser
before trusting any number for a submission.
**Register:** `journal-manuscript`

AAAS's flagship weekly. Its readers are scientists in every field plus
science journalists and policy readers, so an ML weather model paper has to
argue why its result matters beyond meteorology and machine learning. A
benchmark gain alone is not enough. The paper makes one claim of broad
consequence and keeps the rest in the supplement.

## Section skeleton

Science departs from the IMRaD default in three places. The **one-sentence
summary** is a required item. **Materials and Methods go in the
Supplementary Materials**, not the main text. The main text is a short
narrative, not a full methods paper.

1. **Title**: a limit exists but was not confirmed. One excerpt gave 125
   characters for the full title and 40 for the short title, but it may come
   from a sister journal (**unverified**).
2. **One-sentence summary**: required for all papers. It states the single
   most important point (limit under Abstract).
3. **Abstract**: one paragraph, written for a general reader.
4. **Main text**: opens with the motivation and the gap, then gives the
   findings and what they mean. Whether Science wants an `Introduction`
   heading, and how Research Article and Report subheadings differ, was not
   confirmed (**unverified**).
5. **References and Notes**: a single numbered list (see References).
6. **Acknowledgments**: Science calls this a "structured acknowledgments
   section". It includes a data, code and materials availability section
   that holds the repository DOIs and accession codes. The other subsection
   names were not confirmed; funding, author contributions and competing
   interests are expected but **unverified**.
7. **Supplementary Materials**: a single separate file. It holds Materials
   and Methods, and those methods must "provide sufficient information to
   allow replication of the study." For an ML weather model this is where
   the architecture, training data and periods, hyperparameters, compute,
   and evaluation protocol go. The main text says only what a general reader
   needs in order to trust the result.

At revision, Research Articles in the print format are reported to need a
one-page structured summary of about 500 words. Its headings are
`Introduction / Rationale / Results / Conclusion`, and it comes with a
summary figure whose caption is at most 65 words (**unverified**; whether it
applies to every Research Article was not confirmed).

## Limits

| Article type | Body (main text) | Display items | Main-text references |
| --- | --- | --- | --- |
| Research Article | 3000 words | 3 to 5 figures or tables | about 50 |
| Research Article, extended format (online) | up to 6000 words | up to 6 (may include videos) | up to 100 |
| Report | **unverified**: 2000 to 2500 words ("about 3 printed pages") | **unverified**: up to 4 figures | **unverified** |

The Report row comes only from a 2021 reviewer-instructions PDF. The current
Information for Authors excerpt lists Research Articles, Reviews and
Editorials, and **did not mention Reports**. Science may have merged Reports
into the Research Article format, or the excerpt may have left them out.
**Confirm that Reports still exist before planning one.** One other excerpt
gave "up to 8000 words … 8 figures/tables" for research articles. That
probably belongs to a sister journal, but it was not ruled out.

**What counts toward the body:** the main text only. The excerpts exclude
the abstract, legends ("brief legends") and references. Supplementary
Materials, including Materials and Methods, sit outside the limit. Exactly
what else is excluded is **unverified**.

## Abstract

- One paragraph, written for a general reader. Preferred length is **125
  words or fewer**; up to **250 words** is allowed at submission.
- No citations and no undefined abbreviations.
- **One-sentence summary:** at most **135 characters including spaces** at
  initial submission. The revised-manuscript instructions say **150
  characters**. The two pages conflict, so use 135.
- Keywords: **unverified**.

## References

- One numbered list covers both the main text and the Supplementary
  Materials. Each reference has a unique number. Do not combine references
  or embed them in explanatory notes.
- Figures are numbered in the order they are first cited.
- Datasets and archived code that have DOIs go in the reference list, in
  DataCite format.
- Related preprints must be cited.
- Citation style details and journal abbreviations: **unverified**.

## Required apparatus

- **Data and code.** Code that goes beyond simple fitting routines or common
  algorithms must be deposited in a permanent repository, such as Zenodo or
  Code Ocean. Code on GitHub must be archived there in its current form
  before publication, and the archived version is the one cited. A citable
  DOI is preferred over a bare accession number. For an ML weather model,
  this covers the training and inference code, and in practice the weights.
  Whether trained weights are explicitly required is **unverified**. A 2026
  Science blog post said the journals plan to tighten requirements for
  providing the data values behind plots (**unverified** whether this is in
  force).
- **AI / LLM use.** These rules come from a recent editorial and policy page;
  the September 2026 AI-use table could not be read. The 2023 rules, which
  required the prompts to be disclosed, have been replaced.
  - Using an LLM to edit text for clarity, or to help gather references,
    needs no disclosure.
  - Using one beyond that, such as drafting manuscript text, must be
    declared. Where the declaration goes under the current policy is
    **unverified**.
  - AI-generated figures and other images are not allowed without explicit
    permission from the editors. Exceptions are considered case by case,
    including for papers specifically about AI or ML.
  - AI tools cannot be authors. All authors are responsible for all content.
- **Cover letter.** It gives the title and the paper's main point, and lists
  related manuscripts submitted elsewhere. It also states that none of the
  material is published or under consideration elsewhere.
- Ethics, limitations, competing-interest wording, and whether a reporting
  checklist is required: **unverified**.

## Review model

Whether Science's main journal uses single-blind review, or offers a
double-blind option, was **not confirmed**. Excerpts only showed that
Science's partner journals are mostly single-blind. Preprints on arXiv and
similar servers are allowed. Do not post versions revised in response to
editorial input or peer review while the paper is under consideration.

## Submission mechanics

- Submit through the Science Manuscript Submission & Information Portal at
  <https://cts.sciencemag.org>.
- Initial submission: Science prefers one complete Word `.docx` file with
  the figures and tables embedded. LaTeX authors either convert to `.docx`
  or submit a PDF. The LaTeX instructions describe compiling one combined
  PDF and splitting it into a main-text PDF and a supplement PDF. Main-text
  figures are uploaded separately in the `Figures` section.
- Supplementary Materials: one separate `.docx` or PDF file.
- Revision (LaTeX): the `.bbl` contents are required, and without them the
  submission cannot be accepted.
- Figure file formats and resolutions: **unverified**.

## What reviewers here punish

Leave empty rather than inventing it; fill it in after a review cycle.

- One policy-grounded item: a code-availability line that points only to a
  live GitHub repository does not meet Science's data and code policy. Cite
  an archived, DOI-bearing snapshot of the code version that produced the
  paper's numbers.
