# Roadmap

The implementation plan for the target of [goals.md](goals.md), written on
2026-12-08. The `phase` column of the [inventory](inventory/README.md)
gives every item its phase.

## How a phase runs

1. **Start:** list the inventory rows of the phase and, for each, how it
   will be checked ([verification.md](verification.md)) and, when no
   reference defines it, its [specification](specs/README.md). Order them: what
   unblocks other work first, then what the owner asked for first, then
   what carries most risk. Set the phase to `in-progress` in
   [`dashboard/phases.tsv`](dashboard/phases.tsv).
2. **Work:** each item comes with tests, comments by the standard of
   [CONTRIBUTING.md](../CONTRIBUTING.md), and its inventory row updated.
3. **Anything left undone** gets a row in
   [`backlog/deferred.tsv`](backlog/README.md) in the same pull request,
   and the owner is told which item moved to which phase.
4. **End:** the backlog of the phase is worked, then
   `scripts/check-backlog.py --phase NAME` and `scripts/check-all.sh` pass.
   A row that still cannot be done moves to a named later phase, with the
   owner told. The phase is set to `done`, and its estimate is corrected
   here and in [`dashboard/forecast.tsv`](dashboard/forecast.tsv).

## Phases

The dashboard reads this table: keep its form, one row per phase, the id in
bold at the start of the first cell, the number of inventory rows (or `-`)
and the estimate in days (or text, such as "In progress").

| Phase | What it delivers | Inventory rows | Estimate (days) |
| --- | --- | --- | --- |
| **P0** Planning | Goals, decisions, inventory, verification, this roadmap, and the checks passing on the empty project | - | 1 |
| **P1** Discovery | The fronts R-001 to R-008 and the recommendation of an MVP | 8 | 17 |
| **P2** Definition of the MVP | After the owner's choice: the target of the MVP, the architecture with its boundaries, the inventory of the MVP, the build phases and their estimate | - | 3 |

**Estimate: about 21 working days**, between 18 and 25. It is a first
guess, with no history of this project to calibrate it, and each phase
corrects it when it ends. The experiments of R-003 and R-004 are not
counted: each comes with its own estimate when it is proposed (D-007).
The interviews of R-002 depend on the owner's calendar and may stretch
the dates without changing the effort (D-018).

R-001 to R-007 run in parallel; R-008 depends on all of them. The owner
reviews each front when it ends (D-019). The build phases are written in
P2, after the choice of the MVP.

A phase whose name begins with `Security audit` is a milestone that the
plan judged critical for security; it runs the standard audit of
[security](security/README.md) and closes only with it recorded. One runs
before the first public instance with real users, and enters this table
in P2 (D-022).

## Out of scope, kept on record

Rows of the inventory that are out of the phases keep their row and their
reason. Taking one back in is a new decision in [decisions.md](decisions.md).
