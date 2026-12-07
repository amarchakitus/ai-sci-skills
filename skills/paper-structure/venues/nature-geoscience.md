# Nature Geoscience (Nat. Geosci.)

**Verified:** 2026-12-07 against the journal's own pages:
<https://www.nature.com/ngeo/content>,
<https://www.nature.com/ngeo/aims>,
<https://www.nature.com/ngeo/submission-guidelines> and its subpages
`/preparing-your-submission`, `/initial-formatting`, `/aip-and-formatting`,
`/editorial-process`, `/dapr`, `/writing-and-language`,
`/presubmission-enquiries`;
<https://www.nature.com/ngeo/editorial-policies> and its subpages
`/peer-review`, `/reporting-standards`, `/preprints-conference-proceedings`,
`/ai`; plus the 2015 editorial "More space for methods",
<https://www.nature.com/articles/ngeo2461>. WebFetch is redirected to a
cookie login; the pages were read with a cookie-carrying `curl`.
**Register:** `journal-manuscript`

Monthly Nature Portfolio journal covering the whole of the Earth sciences —
atmospheric science, climate science, oceanography, glaciology, hydrology,
geoinformatics and remote sensing among them — "encompassing field work,
modelling and theoretical studies". Decisions are made by full-time
professional editors with no external editorial board. Readers are
geoscientists from every subfield, so a paper here has to tell them something
new about the Earth, not only about a model.

There is **no Letter** format any more. The research types are Article,
Brief Communication and Analysis.

## Section skeleton

Article (Analysis uses the same skeleton):

1. **Title** — up to 90 characters including spaces.
2. **Abstract** — see below. It doubles as the opening summary.
3. **Introduction — without a heading.** The main text starts straight
   after the abstract with no `Introduction` label. This is the first
   departure from the IMRaD default.
4. **Results** — divided by topical subheadings.
5. **Discussion** — Results and Discussion together take **3–4 topical
   subheadings** that are "brief, but informative". There is no
   `Conclusions` heading: the Discussion ends the main text.
6. **Online Methods** — **after the main text**, not between Introduction
   and Results. Divided by topical subheadings (short and bold at final
   submission). Methods-only references continue the main numbering. This is
   the home for the rebuild recipe, and the guide requires it to contain
   "all elements necessary to allow interpretation and replication".
7. **Data availability**, then **Code availability** (when custom code is
   central), then References. Acknowledgements, funding statement, author
   contributions and competing interests follow house style at acceptance.
8. **Extended Data** (online-only, up to 10 items) and **Supplementary
   Information** outside the paper.

Brief Communication: unreferenced abstract, then 1,000–1,500 words of main
text with **no headings at all**, then an Online Methods section.

## Limits

| Article type | Main text | Display items (figures + tables) | References (guideline) |
| --- | --- | --- | --- |
| Article | up to 3,000 words | 4–6 | up to 50 |
| Analysis | up to 3,000 words | 4–6 | up to 50 |
| Brief Communication | 1,000–1,500 words, no headings | up to 2 (editor may flex within the page limit) | up to 20 |
| Perspective (non-primary) | up to 3,000 words | up to 4 (incl. boxes) | up to 50 |
| Review (non-primary) | 3,000–4,000 words | typically 4–6 (incl. boxes) | up to 100 |

Extended Data: **maximum 10** online-only display items, each referred to in
the main text; these sit outside the 4–6 main display items.

**What counts toward the body:** main text only. Excluded: abstract, online
Methods, references and figure legends. Legends are separately told not to
"exceed the word limit of the article type" — **unverified** what number that
means; no legend word limit is stated.

**Methods length — unverified as current.** The 2015 editorial introduced a
**3,000-word** Methods limit, not counting references. No current author page
restates it. Treat 3,000 words as the working ceiling and confirm it with the
editor.

## Abstract

Up to **200 words**, **unreferenced**. It gives "a brief account of the
background and rationale of the work, followed by a statement of the main
conclusions introduced by the phrase 'Here we show' or some equivalent." Not
structured: no headings. Titles and abstracts "should be easily understood by
any scientist". No keywords are requested. Brief Communication: 3 sentences,
up to 70 words, unreferenced.

## References

Nature style, numbered in order of first citation in this sequence: main
text, tables, figure legends, boxes, Methods, Data Availability section,
Extended Data. Long-form types (Articles) **include article titles**; Brief
Communication reference lists omit them. Only one publication per number.
Datasets and code with DOIs go in the reference list (authors, title,
repository, DOI as URL). Preprints are citable ("Preprint at <URL> (year)").
Not allowed as entries: unpublished abstracts, papers in preparation, papers
under review or in press without a preprint, website URLs (cite them in
parentheses in the text), grants, acknowledgements. No footnotes.

## Required apparatus

- **Data availability statement** — required for all original research.
  It must say how to access the "minimum dataset" needed to interpret, verify
  and extend the work, both data generated and data analysed, with accession
  codes or DOIs. Since January 2019, for Earth, space and environmental
  sciences, Nature Geoscience is **named as requiring deposition in a
  community repository** where one exists; otherwise Figshare, Dryad or
  Zenodo. Large datasets in Supplementary Information are strongly
  discouraged. Third-party data (e.g., reanalysis or operational archives)
  must have their restrictions stated, and the provider named to editors.
- **Code availability** — required when custom code or an algorithm is
  central to the conclusions, as its own section **after Data availability
  and before References**. Code must be available to editors and reviewers on
  request during review; editors may decline the paper if important code is
  unavailable. Best practice is a DOI-minting repository (Zenodo, Code Ocean)
  cited in the references, with an OSI licence. A **software submission
  checklist** is required when new code is central to the paper.
- **Reporting summary** — the policy requires it for life, behavioural and
  social, and ecology/evolution/environmental sciences; for physical sciences
  only for solar cells and lasing. Whether an ML weather or climate paper
  needs one is **unverified**: the editor emails the list of required
  documents when the paper goes out to review.
- **LLM use** — LLMs cannot be authors. Use "should be properly documented
  in the Methods section". Under the Springer Nature AI policy, language
  polishing is permitted with disclosure; AI that shapes analysis or
  interpretation is permitted with oversight and disclosure; undisclosed
  AI-generated reasoning, fabricated citations, and AI-generated
  photorealistic images are not permitted. Generative-AI images are not
  accepted as cover artwork.
- **Cover letter** — required. Explain why the work suits the "diverse
  readership", disclose related manuscripts and any prior editor contact.
  Not seen by reviewers.
- **Funding statement** — separate statement in the recommended format.
- Conference proceedings: allowed only if the submission is a "substantial
  extension" of them, and they must be cited. This matters for work already
  shown at an ML workshop.

## Review model

**Single-anonymous by default**: reviewers are not identified to authors
unless they sign. **Double-anonymized review is optional**, ticked in the
submission system. The authors must anonymize the manuscript, and the editor
does not check it. Author names and affiliations then go in the cover letter,
not the manuscript. Editors desk-reject papers judged of insufficient
general interest; papers sent out typically go to two or three reviewers.

**Transparent peer review** applies: the policy page lists Nature Geoscience
among titles that publish reviewer comments, rebuttals and sometimes decision
letters. Authors **opt in** at the end of peer review, before acceptance.

Preprints are encouraged on any server at any time. They are not prior
publication and are not counted against the paper's advance. Disclose the
preprint DOI and licence at submission. **No presubmission enquiries.**
Declined papers can transfer within Nature Portfolio with reviews attached.

## Submission mechanics

Submit through <https://mts-ngs.nature.com/cgi-bin/main.plex>. **Initial
submission needs no special formatting**: PDF, Word or TeX/LaTeX, with LaTeX
sent as a compiled PDF. Include the manuscript (with Methods, figures and
Extended Data), a cover letter and optional Supplementary Information.
Supplementary Information goes to reviewers.

At acceptance in principle, the **final submission must be Word or TeX/LaTeX;
PDF is not accepted**. For LaTeX: a standard class (`article`, `revtex`,
`amsart`) or the Springer Nature template, one file, Computer Modern, no
personal macros, `graphicx` for graphics. Paste the `.bbl` contents into the
`.tex` and delete the `\bibliography` commands. Tables go at the end of the
text, with complex ones in Excel. Figures: 300 dpi minimum, 180 mm maximum
width, 5–7 pt sans-serif labels, editable (not flattened) labels, cited as
"Fig. 1". Legends start with a brief title and avoid methodological detail.
They give centre values, error-bar definitions, `n` and tests. Supplementary
Information is one combined PDF, published as supplied. Papers are heavily
edited after acceptance so that non-specialists can read them.

## What reviewers here punish

From the journal's own editorial criteria and scope:

- Editors decide on review by "the degree to which it advances our
  understanding of the field, the soundness of conclusions, the extent to
  which the evidence presented … supports these conclusions, and the wide
  relevance of these conclusions to the journal's readership". Post-review
  rejection is "typically" for insufficient support for the conclusions or
  for too little interest or advance.
- The Portfolio-wide bar is "a discernible reason why the work deserves the
  visibility of publication in a Nature Portfolio journal rather than the best
  of the specialist journals". Outright rejection cites "specialist interest,
  lack of novelty, insufficient conceptual advance or major technical and/or
  interpretational problems".
- Writing that only specialists can follow: the guide requires accessibility
  to non-specialists, minimal jargon, and titles and abstracts any scientist
  can understand.

For an AI weather or climate model paper, this means a skill-score gain over
a baseline is, on these criteria, a specialist advance. The spine has to be a
geoscientific claim the model makes possible or reveals. The evidence has to
support that claim, not only the benchmark. The model code is central, so
expect reviewers to receive it.
