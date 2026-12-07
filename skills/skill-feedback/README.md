# skill-feedback

Lets the skills improve without letting an agent rewrite them mid-task. An
agent that finds a skill wrong still follows it for the task (or follows the
person, if they override it) and records one line with `skill-note`. The
person reviews the notes when they choose, and the review proposes edits for
them to approve. `SKILL.md` is what the agent reads; the review steps are in
[`references/review.md`](references/review.md) and load only during a review.

Install it in Claude Code with
`/plugin install skill-feedback --marketplace amarchakitus/ai-sci-skills`, or
follow [`INSTALL.md`](../../INSTALL.md) for other agents.

## Recording

```bash
skill-note SKILL "what happened" "suggested change"
skill-note --list      # open notes per skill
skill-note --path      # the notes file
```

Notes go to `~/.skill-notes/inbox.jsonl`, or to `$SKILL_NOTES` when it is set,
so every agent on a machine writes to the same file. Each machine keeps its
own; review on the machine where the notes were made, or point `SKILL_NOTES`
at a shared path. A second note on the same skill from the same project within
two hours is refused (`--force` overrides it), so one confused agent cannot
flood the list.

## Reviewing

Ask the agent to review skill notes (`/skill-feedback review` in Claude Code,
`$skill-feedback` in Codex) from your skills clone. It groups and verifies the
notes, routes cluster- or project-specific facts to that project's notes,
proposes diffs in the repo's style, and moves handled notes to `done.jsonl`
with their outcome. It does not commit until you approve.

## Agents that do not load skills on their own

Agents that do not reliably trigger skills need the rule written where they
always read it. Add this to their global instructions (for Codex,
`~/.codex/AGENTS.md`):

```md
Skill fixes: follow a skill as written, or the person if they override it.
When the person corrects something a skill told you to do, or a skill's
instruction proves wrong, run `skill-note SKILL "what happened" "suggested
change"` once and mention it in one line. Never edit a skill during a task.
```
