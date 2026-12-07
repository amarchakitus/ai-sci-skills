---
name: skill-feedback
description: "Record a suggested fix to a skill in one line, and review the recorded notes on request. Use when the person corrects something a skill told you to do, when a skill's instruction proves wrong (a failing command, a changed API, an outdated fact), when you explain the same uncovered situation a second time, or when asked to review skill notes."
---

# Skill Feedback

Skills change through review, not mid-task. An agent that thinks a skill is
wrong still follows it for the task at hand, records what it found, and moves
on; the skill changes only when the person reviews the notes. That keeps a
mistaken agent from working around a skill it disagrees with, and keeps the
cost of a suggestion to one command.

## Follow The Skill Now, Record The Fix For Later

- Do not edit a skill's files during a task, and do not set a skill's rule
  aside because you think it is wrong. If the person overrides it, follow the
  person: their instruction outranks the skill for this task.
- Do not argue the point, reread the skill or draft the edit. One note is the
  whole response.

## Record A Note Only For These

1. The person corrected something you did because a skill said to.
2. A skill's instruction proved wrong in practice: its command fails, a tool's
   API changed, a number or fact is out of date.
3. The person had to explain the same situation a second time, and no skill
   covers it.

Not for style preferences, guesses, "could be clearer", or anything a project
note should hold instead: a cluster's partitions, a lab's paths and a project's
conventions go in that project's notes (`docs/slurm-site.md`, `AGENTS.md`),
which you may update directly as their skills describe.

## Record It In One Command

```bash
skill-note SKILL "what happened" "suggested change"
```

For example:
`skill-note weather-plotting "ekp 1.1 renamed Map.legend to Map.colorbar" "update Choose The Tool and the earthkit recipe"`.
Keep both parts to a sentence. The command adds the time, project, host and
agent, and refuses a second note on the same skill from the same project within
two hours; `--force` is for a genuinely different problem. If the command is
not installed, append the same fields as one JSON line to
`~/.skill-notes/inbox.jsonl`.

Record at most one note per skill per session, and mention it in one line of
your final reply, such as "Logged 1 skill note (weather-plotting)". Say nothing
more about it.

## Review Notes Only When Asked

When the person asks to review skill notes, read `references/review.md` and
follow it. `skill-note --list` shows how many are open per skill. Never start a
review on your own.
