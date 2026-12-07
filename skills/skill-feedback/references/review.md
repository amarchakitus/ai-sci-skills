# Reviewing Skill Notes

Run this only when the person asks. It turns open notes into proposed edits the
person approves; it does not commit on its own.

## 1. Read And Group

- `skill-note --path` names the notes file; read it whole. Notes recorded on
  another machine stay in that machine's file, so say which file was read.
- Group notes by skill. Within a skill, merge notes that describe the same
  problem and keep their count: three agents hitting one broken command is one
  fix with strong evidence.

## 2. Decide Each Note

For each group, decide one of:

- **Fix the skill** — the skill is wrong or out of date in a way that holds
  beyond this project. Verify first: rerun the failing command, read the tool's
  current documentation, or find the rule the correction contradicts. A note
  is a report, not evidence.
- **Route to project notes** — the fact belongs to one cluster, lab or project
  (`docs/slurm-site.md`, the project's `AGENTS.md`). Propose that edit instead,
  and do not edit another repository without asking.
- **Decline** — a preference, a one-off, or a note that contradicts a rule the
  person set on purpose (a decision recorded in the skill, a confirmed choice).
  Say why in one line.
- **Ask** — two notes conflict, or the fix changes behavior the person relies
  on. Put the question to them rather than choosing.

## 3. Write The Edit The Way The Repo Does

- One owner per rule: grep the other skills for the rule before adding it, and
  change it where it already lives, leaving a pointer elsewhere if needed.
- Match the skill's style: headings phrased as rules, short bullets, long
  commands in `references/` rather than the body, no site-specific facts.
- Prefer the smallest change that fixes the note. Do not rewrite a section to
  fix one sentence.
- Run `claude plugin validate .` and any test or checker the skill ships
  (`weather-plotting`'s `check_layout.py`, a hook's own cases) after editing.

## 4. Propose, Then Clear

- Show the person the diff and one line per note group: the decision and why.
  Commit only when they approve, following `shared-checkout-git` when other
  agents share the checkout.
- Then move the handled notes from `inbox.jsonl` to `done.jsonl` beside it,
  each with an added `"outcome"` (`fixed`, `routed`, `declined`, `asked`) and
  the commit, so a later note about the same problem can be recognized. Leave
  notes on open questions in the inbox.
