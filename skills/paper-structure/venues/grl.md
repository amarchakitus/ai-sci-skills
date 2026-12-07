# Geophysical Research Letters (GRL)

**Verified:** 2026-12-07. Read directly:
<https://grl-submit.agu.org/cgi-bin/main.plex?form_type=display_auth_instructions>
(GEMS author instructions, mostly a link hub),
<https://grl-submit.agu.org/cgi-bin/main.plex?form_type=display_rev_instructions>
(GEMS reviewer instructions),
<https://www.agu.org/-/media/files/publications/latex_submission_guidelines_jan162023.pdf>
(AGU LaTeX submission guidelines, 16 Jan 2023),
<https://www.overleaf.com/latex/templates/agu-geophysical-research-letters-agutex-article/rnyzczmyvkbj>
(AGU's own GRL template, CC BY 4.0),
<https://www.agu.org/-/media/files/publications/agu_suppinfo_word_mar_23.docx>
(AGU Supporting Information template, Mar 2023),
<https://data.agu.org/resources/agu-data-software-sharing-guidance> (Jul 2021),
<https://data.agu.org/resources/availability-citation-checklist-for-authors> (Oct 2021),
<https://www.agu.org/-/media/Files/Publications/GRL_OpenAccess_FAQ.pdf> (Sep 2022).
**Every www.agu.org HTML page and every agupubs.onlinelibrary.wiley.com page
returned 403 to non-browser requests.** That covers Text & Graphics
Requirements, Plain Language Summary, Submission Checklist, Publication Fees,
Author Policies, Data & Software for Authors, GRL Review Criteria, and the GRL
aims-and-scope and open-access pages. Facts that exist only on those pages are
marked **unverified**: they come from search-engine extracts of the pages, not
from reading them. **Before submitting, open the Text & Graphics Requirements
and Submission Checklist pages in a browser and confirm every unverified
number.**
**Register:** `journal-manuscript`

AGU's letters journal, published by Wiley, fully open access since 1 January
2023. Readers come from every AGU discipline, so a paper here has to matter
outside its own subfield. The AGU template calls GRL papers
"communications-length articles". An ML weather-model paper fits only when it
has a geophysical consequence a reader outside ML would care about, and fits
that into a very short paper.

## Section skeleton

Front matter is where GRL departs most from the IMRaD default. In order:

1. **Title, authors, affiliations, one corresponding author.** The review
   process uses only one corresponding author; others can be added after
   acceptance (LaTeX guidelines).
2. **Key Points.** One to three. AGU's template says each must be "140
   characters or fewer with no special characters or punctuation" and "must
   be complete sentences". This is a front-matter element the IMRaD default
   does not have, and it is effectively a second abstract.
3. **Abstract.** See below.
4. **Plain Language Summary**, as an unnumbered section. The AGU template
   says "A Plain Language Summary is required in GRL." It should state the
   general problem, what was done, and the result (LaTeX guidelines).
5. **Body sections**, numbered `\section`s. No AGU source I could read
   prescribes body section names, so `Introduction / Data and Methods /
   Results / Discussion / Conclusions` is the author's choice, not a
   requirement. At 12 publication units, a merged Results and Discussion is
   common. That observation is not stated in AGU guidance.
6. **Appendices** *(optional)*. They **count toward the word limit**.
7. **Open Research**, unnumbered, after the body and before the
   bibliography. Required. See Required apparatus. This section does not
   exist in the IMRaD default.
8. **Inclusion in Global Research Statement** *(as applicable)*, a
   standalone section after the Conclusions.
9. **Conflict of Interest** statement. The AGU template asks for "a
   comprehensive conflict of interest statement", with a standard sentence
   if there are none.
10. **Acknowledgments**: funding, thanks, secondary affiliations.
11. **References.**

Supporting Information is a separate file built from AGU's SI template. The
template says SI text must be "additional explanatory text" such as extended
results or full model details. It "should not be additional discussion,
analysis, interpretation or critique" and should not be "an additional
scientific experiment or paper". All SI is peer reviewed.

## Limits

| Article type | Body | Figures + tables |
| --- | --- | --- |
| Research Letter | **12 publication units (unverified)**. Over-length papers are "returned to the author" without review (Submission Checklist, search extract only) | Shared budget: each figure or table costs 1 PU (**unverified**) |
| Commentary (invited by editors) | ~1,500 words | 1–2 figures (GEMS reviewer instructions, verified) |

**Publication unit formula (unverified):** 1 PU = 500 words, or one figure,
or one table. So 12 PU is about 6,000 words with no display items, or about
3,000 words with 4 figures and 2 tables.

**What counts toward the body (verified, AGU LaTeX guidelines 2023):** "Word
count includes abstract, text, in-text citations, figure captions, and
appendices. Word count excludes title, author list and affiliations, plain
language summary, text inside the table, Open Research Section, references,
and supporting information." The LaTeX guidelines' exclusion list does not
mention Key Points. A search extract of the Text Requirements page says Key
Points are excluded (**unverified**). Two consequences for budgeting:

- **Figure captions and in-text citations count.** A long multi-panel caption
  is expensive. Author–year citations cost words too.
- **Open Research is free.** Detailed data, model and checkpoint provenance
  belongs there rather than in Methods.

Supporting Information is outside the count, but see "What reviewers here
punish": GRL is policing SI used to dodge the limit.

## Abstract

One paragraph, **under 150 words for GRL** (AGU's general limit is 250).
**Unverified**: this comes from search extracts of the Text Requirements and
Plain Language Summary pages. The abstract **counts toward the PU word
count** (verified, LaTeX guidelines). The AGU template advises opening with
"a short description of the problem". It is unstructured, with no headings.

**Plain Language Summary:** a single paragraph, **no more than 200 words**,
with no jargon, acronyms, equations or unexplained technical terms, pitched
at an undergraduate level of scientific understanding (**unverified**, search
extract of the PLS page). It does not count toward the PU limit (verified).

**Index terms / keywords:** AGU Index Terms are chosen at submission. The
count and rules are **unverified**; the Index Terms page returned 403.

## References

APA style, produced by AGU's `agujournal2019.cls`, which loads `apacite`. Do
not set a bibliography style. Use only `\cite{}` (parenthetical) and
`\citeA{}` (in-text). `\citet`, `\citep` and similar commands are not to be
used. Pre-notes go in angle brackets: `\cite<e.g.>[p. 43]{key}`. The class
deliberately adds initials to disambiguate authors and extends in-text
citations, so the output "might appear unorthodox". It meets AGU's
expectations, so do not fight it.

Data and software are cited in the reference list in APA style. Each entry
needs a DOI (preferred) or URL and a bracketed label: `[Dataset]`,
`[Software]`, `[Collection]` or `[ComputationalNotebook]`. In BibTeX this is
the `type = {dataset}` field. References used only in SI must still appear in
the main paper's reference list, where `\nocite` is permitted. The reference
section does not count toward length. No limit on the number of references
was found.

## Required apparatus

- **Open Research section (required).** It must contain a **Data
  Availability Statement** and, for "software that is central to your
  research such as for model simulations, data analysis, data visualization,
  and model output analysis", a **Software Availability Statement**. For an
  ML weather model, that means the training and inference code, plus any
  scoring or verification code.
  - Data and software "must be available to the editors and reviewers" **at
    the time of submission**, not at acceptance. A temporary private share
    link may go in the last sentence of Open Research for review only; it is
    removed at publication.
  - "data available from authors" is not acceptable. Data may not be stored
    solely in supporting information. In AGU's words, the supplement "is not
    a repository".
  - "git/GitHub/GitLab are not acceptable software preservation repositories
    because they are not archival." Keep code on GitHub if you like, but
    archive the exact version used (for example GitHub to Zenodo) with a
    persistent identifier.
  - Required elements: the type of data or software, and a URL or
    persistent identifier that resolves. Best practice adds the repository
    name, access conditions, licence (for example MIT for code, CC-BY for
    data), version, development platform, and an in-text citation.
  - **Numerical models (applies to ML emulators and forecasts):** deposit the
    model output that is instrumental to the research, especially the output
    behind figures and tables, in a trusted repository. Describe the model
    configuration in the text. Preserve and cite the scripts or workflow and
    any boundary or initial-condition datasets. The goal is that a user with
    adequate computing resources can replicate the simulation. Third-party
    inputs such as reanalyses must be cited as datasets.
  - Restricted data: "as open as possible, as closed as necessary". Use a
    repository with access controls and state the conditions. Editors decide
    whether a statement is adequate.
  - Open Research does not count toward the limit.
- **Conflict of Interest statement**: required by the template.
- **Acknowledgments**: funding goes here.
- **Inclusion in Global Research Statement** and CRediT contributor roles.
  The editor may request these, especially for work relying on local
  collaborators, data or samples in low-resourced locations. Failing to
  provide them is the one return-for-more-information trigger stated on the
  GEMS author page.
- **ORCID** is required for the corresponding author and strongly encouraged
  for coauthors (GEMS).
- **AI / LLM disclosure (unverified, search extract of AGU author policies).**
  AI tools cannot be authors, following COPE. Use of AI in writing, in
  producing images or graphics, or in collecting and analysing data must be
  disclosed in the Materials and Methods or a similar section, naming the
  tool and describing how it was used. Authors remain responsible for
  AI-produced content. This is separate from the ML model that *is* the
  research, which is described as method, not disclosed as assistance.

## Review model

**Single anonymized (single-blind)**: reviewers see the authors (**unverified**,
from search extracts of AGU Author Policies and the GRL ethics page; AGU
Advances is the stated exception). No author anonymization is needed. The
final decision is the editor's alone. Per the GEMS reviewer instructions
(verified), reviewers:

- open with a summary of the paper's main contribution and its fit for GRL;
- answer drop-down questions on content and presentation;
- explicitly check the Open Research statement against AGU data and software
  guidelines;
- may not use generative AI to review or upload the manuscript to AI tools,
  though they may use AI to polish their own text, with disclosure.

**Preprints (unverified, search extracts of AGU policy pages):** AGU
encourages posting preprints to ESS Open Archive (ESSOAr) or another preprint
server, before review or as accepted versions. GEMS offers an opt-in transfer
to ESSOAr at submission, and the ESSOAr record links automatically to the
published article. Posting on an approved preprint server is not prior
publication. Accepted manuscripts may be self-archived without embargo. The
version of record may be posted 6 months after publication.

**Fees:** article processing charge only. There are no page or excess-length
charges since the open-access switch (verified, GRL OA FAQ, Sep 2022, which
gave US$2,900 at that time). The current APC is **unverified**: a search
extract of the Wiley GRL open-access page gives US$3,440 before tax. Waivers
and discounts exist for Research4Life countries and through AGU's waiver fund.

## Submission mechanics

GEMS at <https://grl-submit.agu.org>. The LaTeX class is
`agujournal2019.cls`, with sample `agujournaltemplate.tex`. The SI LaTeX
class is `agutexSI2019.cls`, and `trackchanges.sty` is included for marked
revisions (option `finalnew` gives a clean copy). A Word template and an SI
Word template are also available from the GEMS author page. Overleaf AGU
templates can be **transferred directly to GRL**.

LaTeX rules from AGU's guidelines:

- Upload the `.tex` as file type "Article" and the `.bib` as "Latex Bib
  File", or paste the `.bbl` in.
- Keep all text in one file: no `\input`.
- Use no subdirectories in figure paths.
- Do not use `subfigure`: multi-panel figures must be one file.
- Do not use vertical lines in tables.
- Uncommon packages must be uploaded as "latex supplemental files".
- Upload a self-compiled PDF of the SI, because SI is not copyedited. A
  self-compiled manuscript PDF may also be uploaded.
- Turn on line numbers (`lineno`).

The guidelines suggest TeXCount for the word count, after removing the
excluded sections.

Figure formats, resolutions and sizes are **unverified**; the Graphics
Requirements page returned 403.

## What reviewers here punish

Sources are AGU's own editorial pages; those marked unverified came through
search extracts only.

- **No clear, significant advance with broad geophysical implications.** GRL
  is judged on "high-impact, innovative results with broad geophysical
  implications". Sound work that is "not obviously a significant advance",
  or a "routine application" with little immediate impact, is not top-rated,
  and papers needing major revision to meet "impact, innovation, and
  timeliness" get rejected (GRL Review Criteria, **unverified**). For an ML
  weather paper: a skill gain on a benchmark is not by itself a geophysical
  implication. State what the gain lets someone learn or predict that they
  could not before.
- **A methods paper with no science it enables.** Methods papers qualify
  when they introduce "an innovative technique that makes new science
  advance possible" (GRL Review Criteria, **unverified**). Show the science,
  not only the technique.
- **Main results parked in Supporting Information.** A 2026 GRL editorial
  (Karnauskas, "Supporting Information in GRL: It's the Function, Not the
  Quantity", doi:10.1029/2026GL125980, **unverified**: 403, search extract
  only) says GRL is tightening scrutiny of SI used to get around the PU cap.
  "If your figure is a main character, it belongs in the main body", and
  tables that constitute datasets belong in an open repository, not SI. A
  per-variable, per-lead-time scorecard is supporting material. The figure
  carrying the claim is not.
- **An Open Research statement that fails AGU's policy.** Reviewers are told
  to check it (GEMS, verified). The usual failures are a GitHub link with no
  archived version, figure-producing model output that was not deposited, and
  "available on request".
- **Exceeding 12 PU.** The paper is returned before review (Submission
  Checklist, **unverified**).
