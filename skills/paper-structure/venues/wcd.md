# Weather and Climate Dynamics (WCD)

**Verified:** 2026-12-07 against these pages, all read directly:

- <https://www.weather-climate-dynamics.net/submission.html> (manuscript
  preparation, composition, LaTeX/Word, figures, references, language)
- <https://www.weather-climate-dynamics.net/about/manuscript_types.html>
- <https://www.weather-climate-dynamics.net/about/aims_and_scope.html>
- <https://www.weather-climate-dynamics.net/peer_review/interactive_review_process.html>
- <https://www.weather-climate-dynamics.net/peer_review/review_criteria.html>
- <https://www.weather-climate-dynamics.net/policies/data_policy.html>
- <https://www.weather-climate-dynamics.net/policies/competing_interests_policy.html>
- <https://www.weather-climate-dynamics.net/policies/ai_policy.html>
- <https://www.weather-climate-dynamics.net/policies/general_terms.html>
- <https://www.weather-climate-dynamics.net/policies/guidelines_for_editors.html>
- <https://www.weather-climate-dynamics.net/about/article_processing_charges.html>
- <https://publications.copernicus.org/for_authors/manuscript_preparation.html>
  (Copernicus-wide; consistent with the WCD page)

Every page loaded.

**Register:** `journal-manuscript`

EGU's open-access journal for "dynamical processes in the atmosphere",
published by Copernicus. It deliberately bridges weather-scale and
climate-scale flow research. Readers are atmospheric dynamicists, and the
journal exists "to promote studies that advance our understanding of
atmospheric dynamics". Its scope includes "atmospheric variability and
predictability on time scales from minutes to decades", the dynamics of
extreme weather, and "theoretical studies, idealized numerical studies,
full-physics numerical studies" as well as diagnostic studies of reanalysis
and observations. The aims page does not mention machine learning. An ML
weather-model paper belongs here when the model is the instrument for a
dynamical or predictability question. A model-description or skill paper
should check fit against the sister journals the aims page names, which
include Geoscientific Model Development.

## Section skeleton

Copernicus's "Manuscript composition" list, in order (verified):

1. **Title page**: full first names for every author. Initials are used only
   in the reference list.
2. **Abstract.**
3. Copyright statement *(only if applicable)*.
4. **Introduction.**
5. **Sections**: free-form numbered body sections. Copernicus does not name
   them: "Methods", "Results" and "Discussion" are the author's choice.
6. **Conclusions.** This is one of only two body sections the composition
   list names, so a closing section titled "Conclusions" (or "Summary and
   conclusions") is expected.
7. **Appendices**: lettered A, B…, with items numbered (A1), Fig. B5,
   Table C6. They are part of the manuscript, unlike supplements.
8. **Code availability**, or a combined **Code and data availability**.
9. **Data availability.**
10. Interactive computing environment / Sample availability / Video
    supplement / Team list *(if applicable)*.
11. **Author contribution.**
12. **Competing interests.**
13. Statement on inclusion in global research *(optional, up to 100 words)*.
14. Disclaimer *(if applicable)*.
15. **Acknowledgements.**
16. **Financial support.**
17. **References.**

Copernicus inserts the supplement link, special issue statement and review
statement in production. Authors do not write them.

Where WCD differs from the IMRaD default:

- **All section headings are numbered**, including Introduction and
  Conclusions.
- At most **three levels** of sectioning (3, 3.1, 3.1.1). In LaTeX,
  `\paragraph{}` is not allowed.
- Sections are cited as "Sect. 3" mid-sentence.
- Equations are cited as "Eq. (14)", or "Equation (14)" at the start of a
  sentence.
- The **availability, contribution and competing-interest statements form a
  fixed block between the Conclusions/appendices and the Acknowledgements**.
- Figures and tables sit **near their first mention** in the review PDF, not
  at the end.

## Limits

| Article type | Body | Figures + tables |
| --- | --- | --- |
| Research article | **No limit stated** | No limit stated |
| Review article | No limit stated. Contact the executive editors before submitting | No limit stated |
| Meeting summary (title starts `Meeting summary:`) | Preferred 4–8 pages in preprint format, excluding references; max 20 references | max 3, combined |
| WCD Ideas (title starts `WCD Ideas:`) | Preferred 4–8 pages in preprint format, excluding references; max 20 references | max 3, combined |
| Peer-reviewed comment (title starts `Comment on` / `Reply to`) | No limit stated | No limit stated |

**What counts toward the body:** for research articles, nothing is capped,
so the budget is set by the claim, not the venue. The review criteria ask
whether any part "should be clarified, reduced, combined, or eliminated", so
length is still judged. The APC is a **flat per-paper fee** for submissions
from 1 January 2025, so length no longer costs money. It was per page in
2024.

Supplements: a .zip or single PDF of at most 50 MB. They "cannot contain
scientific findings beyond the manuscript". Number items as (S1), Fig. S5,
Table S6.

## Abstract

- **No word limit for research articles.** The 250-word figure sometimes
  quoted is ACP's, not WCD's.
- **100 words maximum** for Meeting summaries and WCD Ideas.
- Should be "short, clear, concise", with no citations. Define abbreviations
  in the abstract and again at first use in the text.
- It is pasted into the upload form as well as appearing in the manuscript.
- Unstructured, with no headings.

**Short summary (required, separate from the abstract):** at most **500
characters including spaces**. It must be non-technical, in English, one
paragraph with no lists, and avoid abbreviations. It states the main
conclusions and implications and, if possible, why and how the work was
done. It is pasted into the upload form.

**Key figure / graphical abstract:** for the final journal article, the key
figure is preferably one of the paper's figures. It is shown as an 80 × 80
pixel avatar, expanding to at most 600 pixels. Preprints have no key figure,
so a graphical abstract must be unnumbered and placed directly after the text
abstract.

## References

Copernicus author–year style. In text: "Smith (2009)" or "(Smith, 2009)",
"Smith et al., 2006" for three or more authors, and semicolons between
multiple citations.

The list is alphabetical by first author's surname, with initials after
surnames, abbreviated journal names, then volume, pages, DOI and year.
Sorting:

1. single-author papers, chronologically;
2. two-author papers, alphabetically by second author, then chronologically;
3. team papers, chronologically, then alphabetically.

Do not use bold or italics in citations or entries. Use `copernicus.bst` for
BibTeX; EndNote and CSL styles are also provided.

**Cited works must be published, accepted, or "available as preprint with a
DOI"**. An arXiv preprint with a DOI qualifies; "in preparation" does not.
Data sets used must be cited in the reference list, ideally with DataCite
elements: creators, title, repository, identifier, year. No limit on
reference count for research articles.

## Required apparatus

- **Data availability (required).** Authors "are required to provide a
  statement on how their underlying research data can be accessed". The
  statement must:
  - name the repositories if the data sets are in more than one;
  - explain any use of third-party data and cite those data. ERA5 or other
    training and verification datasets must be cited;
  - say where and when embargoed data will appear, and make them available
    to reviewers.

  If data cannot be public, "a detailed explanation of why this is the case
  is required". **"The data needed to replicate figures in a paper should in
  any case be publicly available"**, in a public repository (strongly
  recommended) or in the supplement.

  Deposit in FAIR-aligned repositories with DOIs (re3data.org is the
  suggested directory), linked through the assets tab.
- **Code availability.** Use a "Code availability" or combined "Code and
  data availability" section. Depositing software, algorithms and model code
  in FAIR-aligned repositories, cited by DOI, is **encouraged "whenever
  possible", not strictly mandated** by the data policy. Code on GitHub
  should get a DOI through Zenodo. For an ML weather model, archive the
  training and inference code and the trained weights. A reviewer can only
  check traceability against what is archived.
- **Author contribution (required for multi-author papers)**, before the
  Acknowledgements. CRediT roles are recommended, for example "AA and BB
  designed the experiments and CC carried them out". Equal contributions are
  marked on the title page.
- **Competing interests (required).** If there are none, use exactly: "The
  authors declare that they have no conflict of interest." Non-financial,
  professional and personal conflicts count. Authors on the WCD editorial
  board state "Some authors are members of the editorial board of journal
  X." Copernicus adds the independent-editor sentence at publication; do not
  write it yourself.
- **Financial support**: a separate section from the Acknowledgements.
- **AI / LLM policy (WCD's own policy page):**
  - Assistive use (grammar, spelling, punctuation, readability) need not be
    declared.
  - Generative use must be declared in the **Methods or Acknowledgements**,
    with the tool name and the purpose and extent of use. Authors certify
    this at registration.
  - **"Generative AI must not be used for text or interpretations."** This is
    stricter than AGU's disclose-and-take-responsibility rule.
  - AI-generated illustrations and schematics are allowed if the tool is
    cited.
  - Hallucinated or unverifiable data are forbidden.
  - The ML model under study is method, not AI assistance, and belongs in
    Methods as such.
- **Spelling:** "all standard varieties of English are accepted", used
  consistently within the article. Oxford (-z-) spelling is often used.
  - Use the serial comma consistently.
  - "Data" is plural.
  - Write numbers below 10 as words in general use; use numerals for 10 and
    above and with units.
  - Use double quotation marks.
  - Use sentence case for all headings and captions.
  - Use SI units with negative exponents (km h⁻¹).
  - Write dates as dd month yyyy.

## Review model

A **two-stage, open, public process**. It is not blind: the author list is
public from the preprint onward. The stages, with WCD's stated timings,
which are guidelines only:

1. **Access review.** A co-editor checks scope and basic quality. Only
   technical corrections are requested at this stage. Scope "should be
   assessed entirely by the handling editor, not by the referees", and
   out-of-scope manuscripts are rejected **before** public discussion. After
   that point, rejecting a paper for scope is "normally not appropriate".
2. **Preprint in WCD Discussions**, posted on EGUsphere with a citable DOI.
   It stays "permanently archived, accessible, and citable" even if the
   paper is later rejected.
3. **Open discussion, 6 weeks.**
   - Nominated referees post comments, anonymously or signed as they choose.
     "Normally, every preprint receives at least two referee comments."
   - Any registered scientist may post attributed community comments.
   - Authors are encouraged to reply early.
4. **Final author response** to all comments within 4 weeks of the
   discussion closing.
5. **Revised manuscript**, normally 4–8 weeks after the discussion closes.
   It goes with a final reply structured as comment, then author response,
   then manuscript change, plus a marked-up PDF (track changes or
   latexdiff).
6. **Post-discussion review.** The co-editor accepts or rejects directly or
   consults referees again. A revision rated Excellent or Good on all
   principal criteria is normally accepted.
7. **Publication**, with all referee and editor reports, the author
   responses and every manuscript version published alongside.

Principal criteria are scientific significance, scientific quality and
presentation quality, each rated 1–4.

**Preprint policy.** The general terms allow prior "preprints … discussion
papers". The editor guidelines, however, say **"double preprinting is not
permitted"**: when editors find a near-identical preprint on another server,
they tell the authors and ask editorial support to link the external
preprint to EGUsphere. Whether a paper already on arXiv is then also posted
as a WCD Discussions preprint is not stated. **Unverified; ask the editorial
office** before relying on an arXiv-first workflow.

**Fees (APC):** preprints are free. For final full-length articles submitted
from 1 January 2025, the list price is **€1,350 net**. EGU members and
institutional-agreement authors pay €1,215. EED countries get 50% off, and
Research4Life countries are waived. Short types (meeting summaries, WCD
Ideas, comments) cost €900 list.

The page shows no 2026 table and does not say whether VAT is added to "net".
**Confirm the current rate on the page before budgeting.**

## Submission mechanics

Register at <https://editor.copernicus.org/WCD/manuscript_registration>
(Copernicus Office Editor). Upload:

- one manuscript PDF;
- the abstract, pasted into the form;
- the short summary;
- an optional supplement;
- at revision, the response PDF and the marked-up PDF.

The review PDF must be:

- one column, portrait, with embedded fonts, under 50 MB;
- page- and line-numbered;
- written with URLs spelled out rather than hyperlinked.

**LaTeX:** Copernicus LaTeX Package version 7.16 (3 September 2026), from
<https://www.weather-climate-dynamics.net/Copernicus_LaTeX_Package.zip>.
Build from its `template.tex` with the `manuscript` document class, which
gives one column with line numbers. Rules:

- **Do not add packages or define new commands or acronyms.** This is
  stricter than most templates.
- Labels may not contain spaces and may not repeat.
- No `\subfloat`: supply one file per multi-panel figure.
- No coloured tables.

**Word:** the Copernicus `.docx` template, with equations in the Microsoft
equation editor. An R Markdown route exists via `rticles` (community
maintained).

After acceptance, supply the `.tex` or `.docx` and figures as individual
files `f01`, `f02`… in one `.zip` with no subfolders.

**Figures:**

- PDF, PS, EPS, JPG, PNG or TIF, at 300 dpi and at least 8 cm wide. Vector
  graphics are preferred, with embedded fonts and one sans-serif family.
- PDF figures up to 2 MB each, other formats up to 5 MB, 30 MB total.
- Panels are labelled (a), (b).
- Legends go inside the figure; captions go in the text file.
- **Colour schemes must be readable with colour-vision deficiency.** Check
  with Coblis; Crameri's scientific colour maps are recommended.

**Tables:** in LaTeX or Word, never as images. Use horizontal rules only:
top, bottom, and under the header.

Assets (data, code, video) go in DOI-issuing repositories and are cited.

## What reviewers here punish

From WCD's own aims, review criteria and editor guidelines:

- **No advance in understanding of atmospheric dynamics.** The journal
  exists to "advance our understanding of atmospheric dynamics", and
  significance asks for "a substantial contribution to scientific progress".
  An ML weather paper whose only result is a skill score will meet the scope
  question at access review, where the editor alone decides and can reject
  before discussion. Frame the model as a tool for a predictability or
  process question within scope.
- **Results that cannot be reproduced.** Referees are asked whether methods
  are "sufficiently complete and precise to allow their reproduction by
  fellow scientists". The data policy requires the data behind every figure
  to be public. Unarchived weights or training data are the usual gap for ML
  work.
- **Conclusions that outrun the results.** "Are the results sufficient to
  support the interpretations and conclusions?" is an explicit criterion,
  and in open review the exchange is published.
- **A rough first submission.** The preprint and every comment on it are
  permanent and public even if the paper is rejected. Submit the version you
  are willing to have cited.
