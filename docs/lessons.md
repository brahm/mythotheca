# Lessons

What went wrong in Mythotheca, and the guard that now prevents it.
The rules of [AGENTS.md](../AGENTS.md) were born this way: a complication
or a failure that the maker caught became a rule. This page keeps that
going without the maker having to write the rule.

A row is added when the maker corrects an agent or has to repeat an
instruction, when a check or a review catches what a rule should have
prevented, when the same mistake happens twice, or when work is redone
because something was not specified.

## The register

| Id | Date | What went wrong | Cause | Guard | Status |
| --- | --- | --- | --- | --- | --- |
| L-001 | 2026-12-12 | The kit update from 1.23.1 left the first comment line of .github/CODEOWNERS twice, the copy dangling at the end | scripts/update-kit.py keeps the lines of CODEOWNERS that the new template lacks, and the template had reworded that comment (owner to maker), so the old line looked like one the project added | In the template: update-kit.py should skip comment lines when it merges CODEOWNERS | proposed |
| L-002 | 2026-12-12 | The kit update from 1.23.1 renamed the skill interview-owner to interview-maker and removed humanizer, but left REUSE.toml naming the old folders, so the MIT skill fell under the project's AGPL default | scripts/update-kit.py does not take REUSE.toml, which the project never changes but the kit does | In the template: update-kit.py should take REUSE.toml, or check-all.sh should fail on a REUSE path that matches no file | proposed |

| Column | Meaning |
| --- | --- |
| `Id` | `L-` and a number of at least three digits, never reused |
| `What went wrong` | The event, in one sentence, without blame |
| `Cause` | Why it could happen: no rule, an unclear rule, a rule nobody applied, something not specified |
| `Guard` | What now prevents it, and where: the check, the skill, the rule or the page |
| `Status` | `open` (no guard yet), `guarded` (the guard is in this project), `proposed` (worth taking to the template), or `in template` with the pull request that took it there |

## Choosing the guard

Take the first of these that would have caught the problem:

1. A check in `scripts/` that `scripts/check-all.sh` and the CI run.
   It costs nothing when it passes, and it cannot be forgotten.
2. A line in the skill that runs at that moment.
3. A sharper wording of a rule that already exists in AGENTS.md.
4. A new rule in AGENTS.md, only when none of the others can do it.

A default of design or of code goes in [engineering.md](engineering.md).
AGENTS.md is read at the start of every session, so it stays short: when
a rule needs detail, the detail goes to a page of `docs` or to a skill.

## Taking a lesson to the template

A lesson that would help any project, not only this one, gets the status
`proposed`, and the maker is told. The `update-from-template` skill says
how it travels to the template this project was made from
([kit.md](kit.md)).
