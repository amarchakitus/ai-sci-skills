# Scientific Data (Sci. Data)

**Verified:** 2026-12-07 against the journal's own pages:
<https://www.nature.com/sdata/submission-guidelines>,
<https://www.nature.com/sdata/aims-and-scope>,
<https://www.nature.com/sdata/policies>,
<https://www.nature.com/sdata/policies/editorial-and-publishing-policies>,
<https://www.nature.com/sdata/policies/for-referees>,
<https://www.nature.com/sdata/policies/data-policies>,
<https://www.nature.com/sdata/policies/repositories>,
<https://www.nature.com/sdata/policies/ai>,
<https://www.nature.com/sdata/open-access>, plus the Portfolio-wide
<https://www.nature.com/nature-portfolio/editorial-policies/peer-review>.
nature.com bounces automated requests through a cookie check; the pages were
read with a cookie-carrying `curl`, so the text was there but the layout may
have been lost. `/sdata/content` and
`/nature-portfolio/editorial-policies/preprints-and-conference-proceedings`
returned "Page not found"; the article types were taken from the submission
guidelines and aims-and-scope pages instead.
**Register:** `journal-manuscript`

Online-only, fully open-access Nature Portfolio journal "dedicated to data".
It publishes descriptions of research datasets from all of the natural
sciences, and papers on how research data are shared. Papers are handled by
an academic Editorial Board, not by professional editors. Manuscripts "are
not assessed based on their perceived significance, importance or impact":
the bar is technical soundness, and a dataset "useful to at least one other
research group". Here an AI weather or climate paper is the dataset itself:
a reforecast or ML-forecast archive, a set of gridded benchmark fields, or
training data. It is not a model, and not a skill result.

There are two article types:

- **Data Descriptor**, the primary type. It describes "new, open research
  datasets in a manner that promotes reuse, without reporting whether
  datasets support hypotheses or conclusions".
- **Article**, on "data policy, repositories, standards, ontologies,
  workflows, or any topic relating to the mechanics of data sharing". It also
  takes shorter opinion pieces, because the separate **Comment** format no
  longer exists. **There is no Analysis type**, and the journal "does not
  publish traditional research articles using data to validate regular
  scientific hypotheses".

## Section skeleton

**A Data Descriptor is not IMRaD, and this is not a research article.** It
has no Results and no Discussion, and in the journal's words it should not
contain "tests of new scientific hypotheses, extensive analyses aimed at
providing new scientific insights". The guidelines say: "Please do not include
general results or analyses in this section (or anywhere in the paper)". The
abstract "should not make any claims regarding new scientific findings".
Referees "may ask authors to remove in-depth analyses or new scientific
conclusions". So the spine is not a claim about the atmosphere. It is a
dataset, how it was made, and the evidence that it is technically sound.
The job of a Results section passes to Technical Validation, and that section
argues quality, not findings.

Mandated order for a Data Descriptor, with the guide's own headings:

1. **Title.** See Limits.
2. **Author list** (no heading needed).
3. **Abstract.** See Abstract.
4. **Background & Summary.** An overview of the dataset: why it was made,
   and its "potential reuse value where applicable". Cite and briefly
   summarise any earlier papers that used these data. There is "no formal
   mandate to cite a given amount of prior art for comparison", but citing
   some related datasets is recommended. "Please do not include subjective
   claims on novelty, impact, or utility." Most papers will not need a gap
   paragraph or a hypothesis.
5. **Methods.** The steps that created the data, including "any
   computational processing". For secondary data compiled from other
   sources, describe every input precisely enough that a reader can source
   the exact data used (an `Input data` subheading is suggested). Give the
   version number or search terms for inputs that are continuously updated,
   and data-cite inputs that have DOIs. Methods that were published before
   may be cited rather than restated. No results or analyses. Where relevant,
   an **Ethics statement** goes here as a subheading, and so does any LLM use.
6. **Data Record.** (The current guide's heading is singular; published
   papers mostly use "Data Records", so match recent issues.) What the dataset contains: the repository, an overview
   of the files and their formats, the folder structure, and definitions of
   any variable names or fields a user would not understand. Each dataset is
   data-cited. **No summary statistics.** For a weather or climate dataset
   this is where the file format, variable names and units, grid, time axis
   and lead-time conventions are written down.
7. **Data Overview (optional).** The only place where descriptive or summary
   statistics may appear: "a small number of figures or tables (1-2) and a
   single paragraph of text". Editors "will request larger amounts are
   removed or reduced".
8. **Technical Validation.** "The experiments, analyses or checks needed to
   support the technical quality of the dataset", with figures and tables as
   needed. Most of the evidence in the paper lives here.
9. **Usage Notes (optional).** Technical notes on accessing or processing the
   data. "Please do not use this section to write a conclusions section,
   general selling points, worked cases studies, or similar, as we do not
   publish these." A continuously updated version of the dataset is also
   described here (see Required apparatus).
10. **Data Availability.** A short statement that repeats the accession
    numbers, URLs and data-citation reference numbers from Data Records.
    "Some duplication is expected."
11. **Code Availability.** Required even when no custom code was used. It
    goes "at the end of the manuscript, immediately before the references".
12. **References.**
13. **Author Contributions; Competing Interests; Acknowledgements
    (optional); Funding.** See Required apparatus for which of these go in
    the file and which go in the submission system.

There is no Conclusions section, and none can be smuggled in under Usage
Notes.

**Article:** title, author list, abstract, then the "[Main sections]". IMRaD
is "recommend[ed]" but "not mandated", and speculative works may use another
structure. Data Availability, Code Availability, References and the same
statements follow.

## Limits

| Article type | Body | Figures + tables |
| --- | --- | --- |
| Data Descriptor | **No word limit.** The main sections, "and particularly the Methods section, have no word length limits". | "We recommend ... not ... more than eight figures" (not a mandate) and "no more than ten tables" (more allowed if needed). Separate budgets. |
| Article | No word limit stated (**unverified**; the pages give none) | Same recommendations: ≤8 figures, ≤10 tables |
| Data Overview (inside a Data Descriptor) | one paragraph | 1–2 figures or tables |

**What counts toward the body:** nothing is counted, because there is no
word limit. The figure guidance is the real constraint: the guide warns that
needing more than eight figures often means "including general summaries,
results, or analyses that may not be within scope of a Data Descriptor".

- **Title:** at most **110 characters including spaces**. **Colons and
  parentheses are not permitted.** Avoid acronyms other than very common
  ones. No dataset brand names and no self-constructed acronyms. No
  "advertising claims" (the guide's examples include "novel, first, AI-ready,
  open"). Capitalise only the first word and proper nouns. A title like
  "XBench: an AI-ready benchmark for ..." breaks four rules at once.
- **Figure legends:** start with a brief title sentence and total **no more
  than 350 words**. They may contain references. Descriptions too long for a
  legend go in Methods. Define error bars and the statistical treatment.
- **Tables:** only tables that fit one printed A4 page appear in the PDF.
  Larger ones become Supplementary Tables (xlsx or csv). Tables with hundreds
  or thousands of rows belong in the deposited dataset instead.
- **Supplementary Information** is discouraged, because there is no length
  limit. If used, it is one PDF of at most **10 MB**, it must not carry
  results or analyses that are out of scope, and its references restart at 1
  and are not indexed as citations.

## Abstract

**Recommended maximum of 170 words** (worded as "We recommend", not as a
hard limit). Unstructured: "Please do not use sub-headings". It "should
succinctly describe the data and how it may be used but should not make any
claims regarding new scientific findings". Download URLs and other access
details are not recommended in it. The title and abstract must be
understandable "to any scientist", with abbreviations kept to a minimum and
defined at first use (no abbreviations section). Voice and person are not
specified. No keywords are requested. Whether citations are allowed in the
abstract is not stated (**unverified**).

## References

Numbered sequentially, cited in the text as superscript numbers, one
publication per number. "Scientific Data suggests the use of the standard
Nature referencing style", but the guide says the most useful element is a
DOI for every item that has one, written as `https://doi.org/...`. Exact
formatting matters less than including "a name, a title, a journal, and - most
importantly - a DOI". The journal abbreviation is **Sci. Data**. No reference
limit is stated. For literature-compiled datasets, citing up to 500 sources
is suggested.

**Data citation is mandatory.** Every dataset described or used is cited in
the text and listed in References like a paper. That covers the dataset
being described as well as every input, such as a reanalysis or an
operational archive. A data citation needs the author list and title as
recorded at the repository (omit them if the repository does not record
them), the repository name, the URL, and the year the data were made
available. DOIs are "strongly encourage[d]", and identifiers.org URLs are
used for accession-based repositories. Staff check and enforce data
citation before publication. For datasets that were published before, cite
both the research article and the dataset.

Only published or accepted papers and preprints on recognised servers go in
the numbered list. Grants and acknowledgements are not allowed as references,
and no footnotes are used. LaTeX references must be embedded in the `.tex`
file, with no separate `.bib` or `.bbl`.

## Required apparatus

- **Data deposit.** First round: the data must be downloadable by reviewers
  "via any URL that allows seamless and anonymous access". That can be the
  final repository or temporary cloud storage, if you want to hold the data
  back during review. Put any private-link or passcode instructions in the
  **Data Records section**, because the cover letter is not visible to
  reviewers. Catalogue-only reviewer links are not accepted, and long Zenodo
  reviewer links can break in a PDF (a shortlink is suggested). **From the
  second round on**, the data must be public in a formal repository that
  meets the policy. The journal recommends depositing publicly from the
  start. The policies landing page says Scientific Data "requires that
  authors deposit their data to an appropriate data repository before
  submission". The detailed data-policy and repository pages allow a
  temporary location in round one. **Follow the detailed pages, but this
  wording conflict is unresolved.**
- **Repository requirements.** Use a discipline-specific repository where one
  exists, otherwise a generalist one. Apart from mandated data types
  (genomics, protein structures, and so on), the journal "does not mandate,
  endorse, or recommend any specific resource". It points to DataCite's
  Repository Finder, FAIRsharing and re3data. The repository must guarantee
  long-term preservation, provide a persistent identifier (DOI by default),
  give "direct https download ... preferably as a single download/unit", and
  allow public access without an application process. Personal, lab or
  informal cloud hosting is not enough. **Datasets larger than 1 TB:**
  "elements of the above policies may be waived", including the rule on
  self-hosting. This matters for global ensemble reforecasts.
- **Dataset licence.** **CC0 or CC-BY (or equivalent) is required in most
  cases. No -NC or -SA clauses are allowed**, except where a secondary dataset
  has to keep a third-party licence term from its inputs. Inputs licensed
  under -ND generally cannot be compiled into a secondary dataset. Check the
  licence of every reanalysis or operational input before you commit to
  redistributing derived fields.
- **Data Records and Data Availability:** both are required (see Section
  skeleton). An Article without shared outputs still has to state "No data is
  shared as part of this article".
- **Code Availability:** required for every paper. "Any previously unreported
  custom computer code or algorithm used to generate or process the data"
  must be available to editors, reviewers and readers. GitHub plus a
  DOI-minting archive (Zenodo or figshare) is recommended, and the code can
  be cited in References. Software versions and the parameters used to
  generate or process the data go here if they are not in Methods. Referees
  are asked whether the code "has been shared and is available for download".
- **Prior disclosure / related publications.** A dataset whose DOI or
  accession was already published in an earlier paper is not eligible as the
  same dataset. Data that are "majority new" (more than 50% unpublished),
  or combined, re-processed or supplemented, are exempt. Secondary
  compilations "will be assessed against their added value vs their input
  sources". If a forecast archive was already released through the data
  statement of a model paper, check this rule first.
- **Dataset updates.** Describe only finished, existing data. A static,
  DOI-cited version of record must be deposited and left unchanged after
  acceptance. A continuously updated version (such as an operational
  reforecast that keeps growing) is hosted separately and described in
  Usage Notes. Authors must also keep the data on their own servers for **at
  least five years** after publication.
- **Statements.** **Author Contributions** and **Competing Interests** are
  required. If you submit through the new SNAPP system, they are captured on
  the system and **must not** be put in the manuscript file. Through the old
  MTS system, include them in the file. **Funding** must be in the paper
  under a `Funding` subheading in both systems, even when the work had no
  external funding. **Acknowledgements** are optional, for non-author
  contributors only.
- **LLMs:** cannot be authors. "Use of an LLM should be properly documented
  in the Methods section". The journal's AI page reproduces Springer Nature's
  risk framework. Language polishing and formatting are permitted, and
  disclosure is encouraged. Extensive writing support, AI-suggested analyses
  and literature comparison are permitted with human oversight and
  disclosure. Fabricated data or citations, undisclosed AI-generated core
  reasoning, and photorealistic generated images are not permitted.
- **Human data checklist:** only for human-derived data, so it does not
  apply to gridded weather fields.
- **Article processing charge:** **£2150 / $2690 / €2390**, plus VAT or local
  taxes. The rate is set by the date of acceptance. Springer Nature offers
  waivers and discounts to corresponding authors in the lowest-income
  countries, and considers other requests case by case on financial need.
  Discretionary requests must be made at submission, on the system and not
  in the cover letter. The **article** licence is CC BY or CC BY-NC-ND, and the
  authors keep copyright. This is separate from the dataset licence above.

## Review model

**Single-anonymised.** Referees are not named to authors unless they sign
("I sign my reviews"). **Double-anonymised review is not mentioned on the
journal's pages (unverified).** **Transparent peer review is not mentioned
either (unverified).** The Portfolio peer-review page says only that TPR
varies by journal.

Process: an initial quality check of files, data access, code access and
scope. Papers outside the technical scope are rejected at this stage, "such
as traditional research papers not sharing any data". The journal says it
sends "all in-scope manuscripts that meet our technical requirements for
peer review and do[es] not make assessments on perceived impact". An
Editorial Board Member then handles the paper; Board Members "may choose to
recommend rejection without peer review" for scope or standards. The paper
needs a **minimum of two reviewers**, who are given about 10 days. Decisions
are Accept, Revise or Reject. Revisions get one month (flexible). The journal
aims for **two rounds**. The second round starts with a stricter compliance
check, and rejection at that stage is "generally rare". The cover letter is a
required upload but "not used to make editorial decisions" and is not seen
by reviewers. Revisions need a Response file answering every reviewer and
editor point, and that file is visible to reviewers. One appeal is allowed,
only after peer review, by email to scientificdata@nature.com before you
resubmit.

**Preprints:** may be posted "before or during peer review". Theses,
conference abstracts, and dataset-page narratives at repositories are also
allowed. Related manuscripts under consideration elsewhere must be uploaded
and flagged at submission.

## Submission mechanics

The submission guidelines link the MTS system at
<http://mts-scidata.nature.com/>. The site's "Submit manuscript" button goes
to SNAPP, <https://submission.springernature.com/new-submission/41597/3>, and
the guide refers to both systems. **No template is provided or wanted.** Do
not use an old Overleaf template or another journal's. The only formatting
requirement is the mandated headings.

- **First round:** a single PDF containing all figures and tables with
  captions, plus an optional SI PDF. No separate figure files are needed.
- **Revision:** `.docx` or `.tex` only, **no PDF**. Supply a clean copy with
  no tracked changes or highlighting. LaTeX must be **one standalone `.tex`**
  that compiles with no `.bib`, `.bbl`, style files or zip. Computer Modern
  and `graphicx` are recommended. No `\cref` or other internal hyperlinks;
  write "see Fig. 1". Upload one file per figure, with panels merged into
  that file and the a/b/c labels embedded. Figures need a sans-serif typeface
  (e.g. Helvetica), a white background, no truncated histogram axes, and SI
  units. Figures do not need to be large: files over "a few Mbs" carry detail
  that compression will remove. Use parenthetical equation numbers, written
  in the text as "equation (1)".
- **No in-depth copy editing.** Language editing is the authors' job, so the
  submitted prose is roughly what gets published.

## What reviewers here punish

From the journal's referee guide and editorial criteria; nothing here comes
from a review cycle yet. Referees are asked these questions:

- **Out of scope:** "Does this paper present a description of a series of
  data files available at a repository, without associated results or
  analyses being presented?" Analyses or claims "that appear to go beyond
  this scope" may be cut on request. "Scientific Data will not be a place to
  publish preliminary or weakly supported results." An ML weather paper that
  ranks models or interprets skill differences is doing a research paper's
  job. On these definitions, a paper whose spine is a model leaderboard fits
  neither the Data Descriptor nor the Article type. That conclusion is an
  inference, so confirm it with the editorial office.
- **Not new enough:** "are most of the data newly described and not
  published elsewhere?" For derived data, "do they present new annotations
  or compilation vs their primary sources?"
- **Not reproducible:** are the methods and processing steps "described in
  sufficient detail to allow others to reproduce these steps"?
- **Files that cannot be used, or do not match the paper:** are the file
  descriptions enough for users (file names, types, folder structure,
  variable names)? Did the files "appear complete, and do they match the
  descriptions in the Data Record section?" Were they deposited "in the most
  appropriate available data repository"? Was the custom code shared?
- **Flaws that block reuse:** the criterion is no "flaws in experimental
  design, data collection or processing that would inhibit their re-use".
  Referees "may request additional information, analyses or experiments"
  where needed to support this, and authors "will be asked to provide
  evidence of quality-control experiments whenever necessary".

For a weather or climate dataset, Technical Validation is where these
questions get answered. Compare the fields with an independent reference (for
example, observations or a different analysis than the one used to produce
or train the data). Show that the checks found the known failure modes.
Data Records has to document every file format, variable name and unit, grid
and coordinate convention, time and lead-time axis, and missing-value
convention a stranger needs to open the files correctly. A referee who
downloads the data and cannot match it to the description will report
exactly that.
