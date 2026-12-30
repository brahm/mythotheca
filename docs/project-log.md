# Project log

The history of Mythotheca from its first day, written to be read on
its own: what was done, each decision with its reason, and what each
decision led to. It is the source for posts about the project and for the
project page, and the long form of [decisions.md](decisions.md), which
keeps one row per decision.

This is a living document. [The timeline](#timeline) is built from the
pull requests merged into main; [the decisions](#decisions-with-their-reasons-and-consequences)
are written by hand. See [Keeping this log](#keeping-this-log).

Dates are the maker's local dates (America/Sao_Paulo).

## Mythotheca in one paragraph

Mythotheca is a free, open-source and federated platform for creating,
publishing, sharing and managing tabletop role-playing games, under
AGPL-3.0-or-later. Wagner Brahm founded it, decides and approves; AI
models write the plans, the research, the code, the tests and the
documentation under the rules of [AGENTS.md](../AGENTS.md). On 2026-12-08
it has a plan and no product code: its first phase is a Discovery that
ends in the choice of an MVP.

## Why the project exists

People who play tabletop RPGs keep their characters, campaigns and
books in closed services, and lose them when a service closes. The
founder's reference is Trapdoor Technologies, whose licensed Pathfinder
app became read-only when the company was closed in 2016
([the note](brain/trapdoor-technologies.md)). In the founder's words,
Mythotheca is to be "The Federated Library of Worlds": a place where
authors, publishers and communities keep their own libraries and connect
them with no central authority.

## Timeline

Each change merged into main, newest first, with the description of its
pull request: what was delivered, the decisions it follows or assumed,
and what was left undone. `scripts/records.py` writes it between the
markers. The entries below the markers were written by hand before the
kit 2.0.

<!-- records: begin, after 75e5715 -->
<!-- Built by scripts/records.py from the commits of main: edit the pull request, not these lines. -->

### 2026-12-30

#### Added: a candidate model for adventures, monsters and campaigns (#12)

_Requested by **Brahm** · [project thread](https://claude.ai/code/project/chan_01NUdSKNrXBXPVX29R66fFRD?thread=cmsg_01NUdSKNrXBXPVX29R66fFRDBoknb1yU9edNfTsvdcRQmr)_

##### What this changes

`docs/specs/content-model.md` proposes how Mythotheca represents an adventure and a bestiary of any system. It keeps apart the content, its fixed versions, its variants, what a campaign changed and what is true during a session. One chapter and one wolf fit it in the SRD 5.1 and in Basic Roleplaying, with no exception for either. It has 17 acceptance criteria. Both MVP options of D-029 need the same first four layers, and only the session state separates them.

##### Inventory rows and decisions

R-003, now `Done`. It follows D-007, D-012, D-013 and D-025: no technology is chosen, and the code of the experiment stays out of `main`, on the branch `prototype/content-model`. The maker approved the experiment and chose the two systems (D-034).

##### Decisions assumed

None left open. The maker confirmed these four on 2026-12-30:

- D-030: a translation, an adaptation or a conversion is a content of its own, stored whole.
- D-031: a campaign stays on its version until a person accepts a newer one.
- D-032: rights and credits are kept per part.
- D-033: the session changes the campaign only by an action of a person.

##### How it was tested

`scripts/check-all.sh` passes, with warnings only. `reuse` is not installed here, so the CI runs the licence check. The script of the experiment checks AC-1 to AC-14, AC-16 and the page of AC-15 on both systems, and all pass. Nine breaks made on purpose in the model were caught. The first draft needed five corrections, listed in the page. `docs/parity/R-003.md` holds the check of the front.

##### Risk of merging

A revert undoes it. It changes documents and registers only.

##### Left undone

AC-17 and the rest of AC-15 need a program. R-006 still checks the two licences, and two questions for it are in the log of the page.

##### Records updated

- [x] Inventory rows (the phase does not change)
- [x] `docs/backlog/deferred.tsv` (no new row)
- [x] The title, one change in plain words
- [x] This description
- [x] `docs/decisions.md`: D-030 to D-034
- [x] `docs/lessons.md`: nothing to add

#### Added: what 19 people told in the interviews of the Discovery (#11)

_Requested by **Brahm** · [project
thread](https://claude.ai/code/project/chan_01NUdSKNrXBXPVX29R66fFRD?thread=cmsg_01NUdSKNrXBXPVX29R66fFRD7Dts6trRZwapW1VsgJcjNZ)_

##### What this changes

`docs/research/interviews.md` now holds the synthesis of 19 answers. The
game master holds as the first user, narrowly. The MVP hypothesis does
not hold as it was written: the costs told are mostly of making maps and
running the virtual tabletop. One person lost a whole campaign when a
site closed.

##### Inventory rows and decisions

R-002 is done, and `docs/parity/R-002.md` checks it. The page tests
D-009 and D-010 by the thresholds written before the first answer
(D-027) and changes neither. The maker then decided D-029: D-010 stays a
hypothesis, and R-008 compares it with an option that prepares content
to open in tools such as Foundry VTT.

##### Decisions assumed

None.

##### How it was tested

`scripts/check-all.sh` passes, with warnings only. A script compared the
change with the contact column of the answers, and no contact is in it.
The agent read every other column of the 19 answers. The names of
people, of communities and of the systems they created are left out.

##### Risk of merging

A revert undoes it, except that the history of Git keeps the summary. It
names nobody.

##### Left undone

The stopping rule was not met: the last three answers still brought new
pains. The archived addresses of the sources are missing. The maker
accepted both on 2026-12-30. The maker deletes the form and its answers
when the Discovery ends.

##### Records updated

- [x] Inventory rows and `docs/dashboard/phases.tsv` (the phase does not
change)
- [x] `docs/backlog/deferred.tsv` (no new row)
- [x] The title, one change in plain words: it becomes the line of
`HISTORY.md`
- [x] This description: it becomes the entry of the project log
(`scripts/records.py`)
- [x] `docs/decisions.md`, if a decision was taken or assumed (D-029)
- [ ] `docs/lessons.md`, if the maker had to correct something (nothing
to record)

https://claude.ai/code/session_01NiPLVQx2stGG7vi7apvX5q

---
_Generated by [Claude Code](https://claude.ai/code)_

---------

### 2026-12-22

#### Added: the questions of the Discovery interviews, as a form (#9)

_Requested by **Brahm** · [project
thread](https://claude.ai/code/project/chan_01NUdSKNrXBXPVX29R66fFRD?thread=cmsg_01NUdSKNrXBXPVX29R66fFRD7Dts6trRZwapW1VsgJcjNZ)_

##### What this changes

The questions of the interviews are ready, as a form that people answer
in writing. The new page `docs/research/interviews.md` holds what the
answers test, who to hear, the questions for each profile and the rules
of the synthesis. It names nobody and has no findings yet. Phase P1, the
Discovery, is now in progress.

The form is in Portuguese and lives in the maker's Google account. A
script outside the repository creates it, and the maker reviews and
publishes it.

##### Inventory rows and decisions

R-002 goes from Missing to Started. D-028 is the maker's decision of
2026-12-22: every interview is done through a form. It replaces D-018,
in which the maker conducted the talks. The page tests D-009 and D-010
without changing them.

##### Decisions assumed

D-027, assumed: only adults answer, in about 20 minutes, and the form
asks for no name. The answers stay outside the repository and are
deleted when the Discovery ends. The first five people are three game
masters, one author and one organiser. The thresholds that test D-009
and D-010 are written before the first answer.

##### How it was tested

`scripts/check-all.sh` passes, with warnings only. The licence check did
not run here; the CI runs it. The script that creates the form passed a
type check against Google's interfaces and a simulation of each path of
the form. It has not run in Google Forms, and nobody has answered it
yet.

The two articles and the guide were read in full, and the four articles
of the law that the page cites. The archived addresses could not be
reached from here, and the page lists them as a gap.

##### Risk of merging

A revert undoes it. It changes only documents and registers.

##### Left undone

The answers and the synthesis of R-002. They stay in P1 and depend on
when people answer. The archived addresses of the sources are due before
R-002 is done.

##### Records updated

- [x] Inventory rows and `docs/dashboard/phases.tsv`
- [x] `docs/backlog/deferred.tsv` (no new row;
`scripts/check-backlog.py` passes)
- [x] The title, one change in plain words: it becomes the line of
`HISTORY.md`
- [x] This description: it becomes the entry of the project log
(`scripts/records.py`)
- [x] `docs/decisions.md`, if a decision was taken or assumed
- [ ] `docs/lessons.md`, if the maker had to correct something (nothing
to record)

https://claude.ai/code/session_01NiPLVQx2stGG7vi7apvX5q

---
_Generated by [Claude Code](https://claude.ai/code)_

---------

#### Add the lessons of Trapdoor Technologies, the first front of the Discovery (#10)

_Requested by **Brahm** · [project
thread](https://claude.ai/code/project/chan_01NUdSKNrXBXPVX29R66fFRD?thread=cmsg_01NUdSKNrXBXPVX29R66fFRDBPvKri6npkPCryXSzzAvxe)_

##### What this changes

The first front of the Discovery has its page: the lessons of Trapdoor
Technologies, in `docs/research/trapdoor.md`. It holds the checked
timeline, the features with their state, what worked, why the company
ended and eleven lessons proposed for Mythotheca. Phase P1 is now in
progress.

The main finding: after the closing, people could read and print their
characters and could not edit them. The app of 2016 already tied editing
to an active subscription, so the closing made the loss permanent. No
source shows an export of structured data.

##### Inventory rows and decisions

R-001, now `Done`. It follows D-014 and D-015: links and descriptions
only, no material of third parties. The maker accepted the closing on
2026-12-22 (D-019). The check is in `docs/parity/R-001.md`.

##### Decisions assumed

None. The lessons are proposals for the later fronts, and none is a
requirement.

##### How it was tested

- `scripts/check-all.sh` passes. `reuse` is not installed here, so the
CI runs the licence check.
- 14 of the 19 starting sources were read, and 22 more were found and
read.
- The pages were read through a tool that returns a digest with short
quotes, so a detail may be missing. The page says so in its log.

##### Risk of merging

A revert undoes it. It changes documents and registers only.

##### Left undone

Five starting sources could not be opened: three pages of the Internet
Archive, one of appstor.io and one YouTube video. They are listed in the
log of the page. The maker accepted to close the front without them.

B-001, moved to P2: `scripts/check-evidence.py` ignores a parity
document named as its own documentation shows, with words after the id.
The document of this front is named `R-001.md` because of it.

##### Records updated

- [x] Inventory rows and `docs/dashboard/phases.tsv`
- [x] `docs/backlog/deferred.tsv`: B-001
- [x] The title, one change in plain words
- [x] This description
- [x] `docs/decisions.md`: no decision taken
- [x] `docs/lessons.md`: nothing to add

https://claude.ai/code/session_01NiPLVSjqTWpVBPxBGuVpdG

---
_Generated by [Claude Code](https://claude.ai/code)_

---------

#### Record the maker's answer on four assumed decisions (#8)

_Requested by **Brahm** · [project
thread](https://claude.ai/code/project/chan_01NUdSKNrXBXPVX29R66fFRD?thread=cmsg_01NUdSKNrXBXPVX29R66fFRDRqNSB5YR8Hw5PEULKUi5jQ)_

##### What this changes

The maker answered the four decisions the agents had assumed. D-022,
D-025 and D-026 are confirmed as written. For D-023 the maker asked for
the middle ponytail level. The kit has three levels, lite, full and
ultra, and full is the middle one, so the level stays. The line of
AGENTS.md called full "rule 8 at its strictest", which was wrong, and
now names it the middle level.

##### Inventory rows and decisions

No inventory row. Decisions D-022, D-023, D-025 and D-026 move from
"Current (assumed, not contested)" to "Current", and the project log
notes the confirmation of each.

##### Decisions assumed

None. Reading "middle" as level full is the agent's reading of the
maker's words; the maker can pick lite instead.

##### How it was tested

`scripts/check-all.sh` passed. `scripts/review.py classify` asks for no
local review (no code). `reuse lint` runs only in CI.

##### Risk of merging

A revert undoes it. Only records change.

##### Left undone

Nothing.

##### Records updated

- [x] `docs/decisions.md`
- [x] The title and this description

---
_Generated by [Claude Code](https://claude.ai/code)_

### 2026-12-14

#### Update the agent kit to version 2.0.10 (#7)

_Requested by **Brahm** · [project
thread](https://claude.ai/code/project/chan_01NUdSKNrXBXPVX29R66fFRD?thread=cmsg_01NUdSKNrXBXPVX29R66fFRDVYWbWoZZb6wMnoEWYzaVyw)_

##### What this changes

The agent kit goes from 2.0.9 to 2.0.10. The kit now says that it was
the project's starting point and that taking a newer version is the
maker's choice. `update-from-template` runs when the maker asks for a
newer kit, and `close-phase` names a newer version in one line instead
of taking it. `docs/guided.md` and `docs/kit.md` say the same. No script
or check changed.

##### Inventory rows and decisions

No inventory row: upkeep of the kit. It follows D-016.

##### Decisions assumed

None.

##### How it was tested

`scripts/check-all.sh` passes. `scripts/update-kit.py` merged the 2.0.10
template with no conflict, and the four changed files match it.
`scripts/review.py classify` says no local review is needed (no code).

##### Risk of merging

A revert undoes it. Only the text of two skills and two pages changes.

##### Left undone

Nothing.

##### Records updated

- [x] Inventory rows and `docs/dashboard/phases.tsv` (nothing to change)
- [x] `docs/backlog/deferred.tsv` (nothing deferred)
- [x] The title, one change in plain words: it becomes the line of
`HISTORY.md`
- [x] This description: it becomes the entry of the project log
(`scripts/records.py`)
- [x] `docs/decisions.md` (no decision)
- [x] `docs/lessons.md` (no new lesson)

---
_Generated by [Claude Code](https://claude.ai/code)_

### 2026-12-13

#### Update the agent kit to version 2.0.9 (#6)

_Requested by **Brahm** · [project thread](https://claude.ai/code/project/chan_01NUdSKNrXBXPVX29R66fFRD?thread=cmsg_01NUdSKNrXBXPVX29R66fFRDS417huEnHiev9yD1Du9i5H)_

##### What this changes

The agent kit goes from 2.0.8 to 2.0.9. `scripts/setup-github.sh` now puts the required checks of `main` in a ruleset of their own, `agent-kit: main checks`, which nobody can bypass. Before, they shared the ruleset whose bypass lets the maker merge a change that waits for the Code Owner, so a bypass could also merge a pull request with red checks. `scripts/check-evidence.py` no longer takes the code after `#[cfg(test)]` in a Rust file as a test.

##### Inventory rows and decisions

No inventory row: upkeep of the kit. It follows D-016.

##### Decisions assumed

None.

##### How it was tested

`scripts/check-all.sh` passes. The local review covered every file. The three changed files are byte for byte the 2.0.9 template filled with this project's values.

##### Risk of merging

A revert undoes it. The fix of the ruleset takes effect only when the maker runs `scripts/setup-github.sh` again on their computer.

##### Left undone

Running `scripts/setup-github.sh` again, which only the maker can do.

##### Records updated

- [x] Inventory rows and `docs/dashboard/phases.tsv` (nothing to change)
- [x] `docs/backlog/deferred.tsv` (nothing deferred)
- [x] The title, one change in plain words: it becomes the line of `HISTORY.md`
- [x] This description: it becomes the entry of the project log (`scripts/records.py`)
- [x] `docs/decisions.md` (no decision)
- [x] `docs/lessons.md` (no new lesson)

#### Update the agent kit to version 2.0.8 (#5)

_Requested by **Brahm** · [project thread](https://claude.ai/code/project/chan_01NUdSKNrXBXPVX29R66fFRD?thread=cmsg_01NUdSKNrXBXPVX29R66fFRDS417huEnHiev9yD1Du9i5H)_

##### What this changes

The agent kit goes from 2.0.1 to 2.0.8, through the kit's own `scripts/update-kit.py`, which now merges in three ways. The prose check fails only on the lines a change touches, the review gate also covers pull requests opened through the API, `check-docs.py` fails on a `REUSE.toml` path that matches no file and on a link to a missing heading, and every action of the kit's workflows is pinned by its SHA.

The project's own `project.yml` takes the 30-minute limit of 2.0.5 and the pinned checkout of 2.0.7. The glossary takes the "Never write" column of 2.0.4: `owner (as the role)` and `dono (as the role)` warn, and the owner of a company or a service does not fail. The one conflict, in `docs/inventory/README.md`, took the kit's text, which no longer names a track.

##### Inventory rows and decisions

No inventory row: upkeep of the kit. It follows D-016.

##### Decisions assumed

None.

##### How it was tested

`scripts/check-all.sh` passes. REUSE was not run here; the CI runs it. The local review covered 26 of 26 files and found nothing. 22 of them are byte for byte the 2.0.8 template filled with this project's values, and the others differ only by those values or the project's own text.

##### Risk of merging

A revert undoes it. No file was deleted.

##### Left undone

Nothing. Six of the eight problems found in the update to 2.0.1 are fixed in the kit itself from 2.0.2 to 2.0.5 (CODEOWNERS, REUSE.toml, the cut project block, the bold labels of 1.x, the ponytail level, the timeout). L-001 and L-002 can be marked `in template` once the maker confirms.

##### Records updated

- [x] Inventory rows and `docs/dashboard/phases.tsv` (nothing to change)
- [x] `docs/backlog/deferred.tsv` (nothing deferred)
- [x] The title, one change in plain words: it becomes the line of `HISTORY.md`
- [x] This description: it becomes the entry of the project log (`scripts/records.py`)
- [x] `docs/decisions.md` (no decision)
- [x] `docs/lessons.md` (no new lesson)

### 2026-12-12

#### Update the agent kit to version 2.0.1 (#4)

_Requested by **Brahm** · [project thread](https://claude.ai/code/project/chan_01NUdSKNrXBXPVX29R66fFRD?thread=cmsg_01NUdSKNrXBXPVX29R66fFRDS417huEnHiev9yD1Du9i5H)_

##### What this changes

The agent kit goes from 1.23.1 to 2.0.1, through the kit's own `tools/migrate-1x.py`. The kit's files now sit apart from the project's: `docs/kit.toml` holds the project's values, the `project` block of `AGENTS.md` its own rules, and `scripts/project-checks.sh` its own checks. HISTORY.md and the timeline of the project log are now built from the titles and descriptions of the pull requests merged with squash (`scripts/records.py`), and the dashboard reads its history from git. A new prose check (`scripts/check-prose.py`) runs in `check-all.sh`.

After the script, what was the project's was put back: the research row of `docs/README.md`, `discovery.tsv` as the first track of the inventory, the research rule (now whole) in the project block of `AGENTS.md`, and the note on D-025 in `scripts/project-checks.sh`. The project log lost its bold labels, which the prose check refuses. Every page of the project now calls the role "maker", as the kit does. The owner of a company or a service (Trapdoor, a closed service) keeps its word. The lists of goals.md, roadmap.md and the rules of research lost their bold labels for the same check.

##### Inventory rows and decisions

No inventory row: this is upkeep of the kit, not work of the Discovery. It follows D-016 (the Discovery follows the project kit).

##### Decisions assumed

- D-026 (assumed): the kit runs in the `frontier` profile, the rules alone, since the agents here run on Claude Opus and `docs/profiles.tsv` names that profile for it. One line in `docs/kit.toml` goes back to `guided`.

##### How it was tested

`scripts/check-all.sh` passes (backlog, dashboard sources, security register, Second Brain, pages, prose, evidence). REUSE was not run here; the CI runs it. The local review covered 81 of 81 files. 51 are byte for byte the 2.0.1 template filled with this project's values. The others differ only by those values or by the project's own text, read line by line. It found five problems, all fixed: four lost or broken project texts and one comment line that the update repeated in `.github/CODEOWNERS`.

##### Risk of merging

A revert undoes it. The skills `capture-lesson`, `defer-work`, `record-decision`, `humanizer`, `interview-owner` and `report-to-owner` are gone. The commands of `scripts/kit.py` and the skills `fix-prose`, `interview-maker` and `report-to-maker` replace them. The Gemini CLI hooks are gone too. The dashboard records `history.tsv`, `changes.tsv` and `snapshot.tsv` were deleted, since the page now reads git.

##### Left undone

- The glossary does not forbid "owner", because its real uses ("the company's owner closed it") would then fail the prose check.
- D-023 (ponytail level full) has no setting in 2.0. It now has a line in the `project` block of `AGENTS.md`.
- L-001 and L-002 are proposed to the template. `update-kit.py` should skip comment lines when it merges CODEOWNERS, and it should take `REUSE.toml`, which here still named the old skill folders. No pull request was opened on the kit.

##### Records updated

- [x] Inventory rows and `docs/dashboard/phases.tsv` (nothing to change)
- [x] `docs/backlog/deferred.tsv` (nothing deferred; `scripts/check-backlog.py` passes)
- [x] The title, one change in plain words: it becomes the line of `HISTORY.md`
- [x] This description: it becomes the entry of the project log (`scripts/records.py`)
- [x] `docs/decisions.md`: D-026
- [x] `docs/lessons.md`: L-001 and L-002, proposed

<!-- records: end -->

### 2026-12-08: planning

- The maker brought a Discovery prompt written before the project kit
  was installed. A review found it too large for the project (about 80
  documents, with no limit and no central question), out of step with
  the kit, and wrong on two facts of the Trapdoor history. It was
  rewritten as a brief, and the maker approved it with one change, on
  who conducts the interviews (D-018).
- The project was started from that brief: the goals, 25 decisions
  (D-001 to D-025), the inventory of the Discovery (8 fronts in scope,
  14 items out of scope and kept), the roadmap of three phases, the
  verification, the boundaries of the architecture, the rules of
  research, and the first notes of the Second Brain. #2
- Estimate: about 21 working days, between 18 and 25, for P0 to P2.
- Nothing was left undone. The checks of a language wait for the first
  code (D-025).

### 2026-12-08: the README

- The README was rewritten from the plan: the problem, the state of the
  phases, the MVP hypothesis, the principles, the boundary with the
  Narrator and where to read more. #3
- No decision was taken and nothing was left undone.

## Decisions, with their reasons and consequences

### D-001: the target is the Discovery (2026-12-08)

Decision. The first phases answer five questions with opened sources and end with MVP options compared, one recommended.

Why. The maker's first prompt asked for an exhaustive Discovery with no limit; the decisions that unblock the project (for whom, which first product, federated or not in the MVP) were left for its last step. The maker approved the revised brief on 2026-12-08.

What followed. Eight fronts with a limit in days and a stopping rule each. The architecture, the build roadmap and the backlog wait for the choice of the MVP.

### D-002: out-of-scope items are kept (2026-12-08)

Decision. Out-of-scope items keep their row and their reason, and the architecture must not rule them out.

Why. A rule of the project kit: what was cut can come back by a decision, and nobody rebuilds the list from memory.

What followed. Rows R-009 to R-022.

### D-003: not applicable (2026-12-08)

Decision. What has no meaning on this platform is marked N/A.

Why. A rule of the project kit.

What followed. No row uses it yet.

### D-004: AGPL-3.0-or-later (2026-12-08)

Decision. The code of the Core is AGPL-3.0-or-later.

Why. The maker's principle "Free and Open Source Forever": network copyleft keeps hosted forks open. The licence does not apply to the content of users.

What followed. Every file carries it by `REUSE.toml`. Changing licence later needs every contributor's consent unless a CLA says otherwise, which is why D-021 comes first.

### D-005: the Narrator is separate (2026-12-08)

Decision. The Narrator is a separate project; the Core holds no AI, no billing and no commercial code.

Why. The maker asked that the Core be fully usable without the Narrator, without a commercial subscription, without language models and without servers controlled by the founder.

What followed. Boundaries 1, 2 and 4 of the architecture. The legal independence of the Narrator is a question for a lawyer (R-006).

### D-006: no reserved API (2026-12-08)

Decision. No essential API of the Core is reserved to official products.

Why. The trust of the community, and competitors and community tools on equal terms.

What followed. Boundary 3 of the architecture; the sketch of R-007.

### D-007: no production code in the Discovery (2026-12-08)

Decision. The Discovery produces no production code; each experiment is proposed with its estimate, built on the maker's yes, and kept out of `main`.

Why. So that a hypothesis does not become a requirement by being built. The maker chose to approve each experiment, not all in advance.

What followed. The experiments of R-003 and R-004 are outside the estimate of the roadmap.

### D-008: the VTT is out of the MVP (2026-12-08)

Decision. The virtual tabletop is out of the MVP and kept on record.

Why. The experience of the story must not depend on it, and it avoids a direct contest with Foundry and Roll20 at the start.

What followed. Row R-013; boundary 9.

### D-009: the first user (2026-12-08)

Decision. The first user is the game master who prepares and runs an adventure of a system with an open SRD.

Why. The first prompt listed seven personas and no pain. One user gives the Discovery a concrete question.

What followed. The interviews of R-002 confirm it or bring it down. On 2026-12-30
they confirmed it narrowly.

### D-010: the MVP hypothesis (2026-12-08)

Decision. A library of structured content plus preparing and running an adventure, on one instance, with open export.

Why. It delivers value without a finished federation. It is a hypothesis: the maker chooses at the end of the Discovery.

What followed. R-008 compares it with other options. On 2026-12-30 the
[interviews](research/interviews.md#the-result-of-each-test) did not
confirm it as written: the costs told are mostly of maps and of the
virtual tabletop.

### D-011: federation after the MVP (2026-12-08)

Decision. Federation follows the single-instance MVP, proven with two independent instances, starting with metadata and open content.

Why. Access control and sale of content across a federated network are open problems.

What followed. R-004 describes commercial distribution and revocation only as problems (R-015).

### D-012: the reference systems (2026-12-08)

Decision. SRD 5.1 (CC BY 4.0) and one content under the ORC licence test the content model.

Why. Open content carries no legal risk, and two systems test the claim of being system-agnostic.

What followed. R-006 checks both licences before R-003 uses the texts.

### D-013: rules as content first (2026-12-08)

Decision. Rules start as structured content with schemas; automation is optional, per system, after the MVP.

Why. A universal rules engine is the largest technical risk, and running third-party rule code is a security risk.

What followed. Rows R-014 and R-017 are out of scope.

### D-014: third-party material stays out (2026-12-08)

Decision. Material of third parties never enters this repository; it stays in a local folder of the maker, outside Git.

Why. `REUSE.toml` labels every file AGPL, so a screenshot of Trapdoor would be published under a licence its holder never gave.

What followed. Rule 6 of the research rules; rule 15 of AGENTS.md.

### D-015: Trapdoor: lessons only (2026-12-08)

Decision. The research on Trapdoor delivers one document of lessons.

Why. The first prompt gave the company almost half of its text, with a gallery and frame-by-frame analysis. The value is in the lessons.

What followed. R-001 has 2 to 3 days; R-009 and R-010 are out of scope.

### D-016: the kit and the languages (2026-12-08)

Decision. The Discovery follows the project kit; the repository is in English, reports and the dashboard in Brazilian Portuguese.

Why. The first prompt proposed a second tree of documents beside the kit's. One place per record, and `scripts/check-all.sh` checks those places.

What followed. The only new directory is `docs/research`.

### D-017: auxiliary licences are candidates (2026-12-08)

Decision. SDK in Apache-2.0, federation specification in CC0-1.0 and documentation in CC-BY-SA-4.0 are candidates, validated in R-006.

Why. None was examined yet.

What followed. The documentation follows the default of the repository until then.

### D-018: who conducts the interviews (2026-12-08)

Decision. The maker names the people and conducts the talks; the agent prepares the script and writes the synthesis.

Why. The maker's answer to the brief.

What followed. R-002 depends on the maker's calendar.

### D-019: the maker's review (2026-12-08)

Decision. The maker reviews once per finished front, with no fixed deadline.

Why. The maker's attention is the bottleneck of a research phase.

What followed. A front is `Done` only after that review.

### D-020: the copyright holder (2026-12-08)

Decision. The headers keep "Mythotheca contributors" until R-006; the founder is credited in AUTHORS.md.

Why. The question belongs with DCO or CLA.

What followed. AUTHORS.md was added.

### D-021: no outside contributions yet (2026-12-08)

Decision. No outside contribution is accepted during the Discovery.

Why. With the AGPL, the terms of contribution decide whether the licence can ever change; they must be chosen before the first contributor.

What followed. CONTRIBUTING.md says so.

### D-022: security audit before the first public instance (2026-12-08)

Decision. A phase `Security audit` runs before the first public instance with real users.

Why. Assumed by the agent: the kit asks for one before each milestone critical for security, and a federated server exposed to the internet is one.

What followed. It enters the roadmap in P2. The maker confirmed it on 2026-12-22.

### D-023: ponytail level full (2026-12-08)

Decision. The code is written at level full.

Why. Assumed by the agent: the kit's default, and the maker named no other.

What followed. On 2026-12-22 the maker asked for the middle level. The
kit has three levels, lite, full and ultra, and full is the middle one,
so the level stays. The line of AGENTS.md no longer calls it the
strictest. There is no code yet.

### D-024: the principles (2026-12-08)

Decision. The eleven principles of goals.md hold for every phase.

Why. They are the maker's, from the first prompt, kept whole.

What followed. Each later decision is checked against them.

### D-025: no technology before P2 (2026-12-08)

Decision. No technology of the product is chosen before phase P2.

Why. Assumed by the agent: the first prompt forbade an irreversible choice of technology without alternatives, and the MVP is not chosen.

What followed. `scripts/check-all.sh` has no check of a language yet. The maker confirmed it on 2026-12-22.

### D-026: the frontier profile (2026-12-12)

Decision. The kit runs in the frontier profile: the rules of AGENTS.md
alone, without the steps of docs/guided.md at every task.

Why. Assumed by the agent when the kit went from 1.23.1 to 2.0.1. The
agents of this project run on Claude Opus, and docs/profiles.tsv names
the frontier profile for it.

What followed. The maker can go back to `guided` with one line in
docs/kit.toml, for a weaker model or when steps are being skipped.
The maker confirmed it on 2026-12-22. D-023 (ponytail level full) stays in force through a line of the
`project` block of AGENTS.md, since 2.0 has no level setting and the
frontier profile does not read docs/guided.md.

### D-027: how the interviews run (2026-12-22)

Decision. Only adults answer, in about 20 minutes, and the form asks for
no name. The answers stay outside the repository and are deleted when the
Discovery ends. The first five people are three game masters, one author
and one organiser. The thresholds that test D-009 and D-010 are written
before the first answer.

Why. Assumed by the agent: D-018 and then D-028 say who does what, and
nothing about how. Answers without names keep the least personal data. A
threshold written after the answers would confirm whatever was heard.

What followed. The questions of [interviews.md](research/interviews.md).

### D-028: the interviews are a form (2026-12-22)

Decision. Everyone answers in writing, in a form that the maker shares.
It replaces D-018, in which the maker conducted the talks.

Why. The maker asked, on 2026-12-22, for a Google Forms to share with the
interviewees, with every interview done through it.

What followed. The script written for talks became a form with fewer
questions. Nobody can ask what happened next while the person writes, so
the prompts are in the help of each question, and a last question asks
for a contact. Written answers tend to be shorter; the synthesis says when
an episode came without its date or its cost.

### D-029: the MVP hypothesis goes to R-008 (2026-12-30)

Decision. D-010 stays a hypothesis. R-008 compares it with an option that
prepares content to open in the tools people already use, such as Foundry
VTT. The virtual tabletop stays out of the MVP (D-008).

Why. The interviews did not confirm D-010 as written, and only three game
masters told a recent cost of preparing. That is little to change the MVP
now. The maker chose this over asking more people first and over bringing
the virtual tabletop into the MVP.

What followed. The row of R-008 names the option to compare.

### D-030: a variant is a content of its own (2026-12-30)

Decision. A translation, an adaptation or a conversion to another system is
stored whole, with its own identifier, versions and licence, and a link to
the exact version it came from.

Why. Each has its own author and terms, and must open when the original is
gone.

What followed. A chapter for two systems is two contents, so a correction
of the story is made twice ([the model](specs/content-model.md#variants)).

### D-031: a campaign stays on its version (2026-12-30)

Decision. A campaign keeps its changes apart from the version it uses, and
a newer version enters only when a person accepts it.

Why. Nothing should change under a game master in the middle of a campaign.

What followed. The campaign keeps a copy of each version it uses, and a
clash of edits waits for a person.

### D-032: rights per part (2026-12-30)

Decision. Rights and credits are kept per part of a content, and a part
without its own follows what contains it.

Why. By the explanations of the ORC licence, a stat block is licensed while
names and lore are normally reserved, so one work mixes both.

What followed. R-006 still checks the licences (D-012).

### D-033: the session does not write to the campaign (2026-12-30)

Decision. The session state is kept until a person clears it, and changes
the campaign only by an action of a person.

Why. A session can stop halfway, and a mistake during play should not
change what was prepared.

What followed. The game master takes one more step to keep what should
last.

### D-034: Basic Roleplaying is the second system (2026-12-30)

Decision. The experiment of R-003 is approved, with the SRD 5.1 and Basic
Roleplaying.

Why. The maker first chose Pathfinder 2e and changed the answer minutes
later. Basic Roleplaying is further from D&D, so it tests more: it rolls
percentages, and has no armour class or challenge rating.

What followed. The [experiment](specs/content-model.md#the-experiment)
passed on both systems and corrected five points of the draft.

### D-035: example stories under CC BY 4.0 (2026-12-30)

Decision. The example stories the project writes are under CC BY 4.0. The
code stays under AGPL-3.0-or-later, and each author chooses the licence of
their own content.

Why. The AGPL asks for the whole work under its terms, and the ORC licence
allows no other terms on the rules. Someone who adapts a story under the
AGPL with rules under ORC could not meet both. CC BY 4.0 showed no conflict
with either system of the test.

What followed. Adaptations of these stories may be closed. The story of the
[experiment](specs/content-model.md#the-experiment) changed licence. The
first example that enters `main` brings its entry in `REUSE.toml` and the
text of the licence.

### D-036: fair use where it applies (2026-12-30)

Decision. Fair use, and its equivalent in the law of each country, is
considered where it applies to questions of several licences.

Why. The maker asked for it when the two questions of R-003 were answered.

What followed. By the sources read, it covers short quotes and does not
replace the licences of an adventure
([the log of the model](specs/content-model.md#log)). D-035 stays as it is.
R-006 takes its reach to the lawyer.

### D-037: an application acts for a person (2026-12-30)

Decision. An outside application acts for the person who authorised it. It
never has more access than that person, only in the campaigns and contents
they chose, and the person can take it back at any time. Assumed.

Why. Principle 9 of the goals asks for the least access. One rule of access
serves the person and their applications, and a secret part stays secret
for the application of a player.

What followed. A tool for a whole table depends on the permission of one
person ([the sketch](specs/integration-contracts.md#permission)).

### D-038: applications propose, people decide (2026-12-30)

Decision. Only a person, in the pages of the instance, edits directly, gives
permission, approves a proposal and publishes. An application proposes, an
official product included. A person can approve some of the changes.
Assumed.

Why. It is boundary 4 of the architecture, applied to every application on
the same terms (D-006). An application that could approve would approve
itself.

What followed. A fight in another tool does not update Mythotheca live, and
a separate editor can only propose. The page keeps
[the two alternatives](specs/integration-contracts.md#questions-for-the-maker)
for the maker, and each would change boundary 4.

### D-039: no central registry of applications (2026-12-30)

Decision. An application asks for access on each instance, with no central
registry and no approval by the project. The administrator of an instance
can block it. Assumed.

Why. No instance depends on a central authority (D-011), and no tool waits
for the founder.

What followed. A person judges an application they do not know. The page of
permission shows its address and warns when it is new to the instance.

## What changed direction, and what it cost

2026-12-22: the interviews went from talks to a written form (D-028). The
script for talks was rewritten the same day, before anyone was invited.

## Where the project stands, and what comes next

2026-12-30: phase P1, the Discovery, is in progress. The lessons of
Trapdoor (R-001), the interviews (R-002) and the content model (R-003) are
done. The fronts R-004 to R-007 run in parallel, and then R-008,
each reviewed by the maker when it ends. The sketch of the integration
contracts (R-007) is written and waits for that review.

## Keeping this log

This log is one of the documents kept throughout the project, with the
inventory, the backlog register, the dashboard and HISTORY.md.

1. The timeline and [HISTORY.md](../HISTORY.md) are written once, as the
   title and the description of each pull request, which become the
   commit message on main when it is merged with squash.
   `python3 scripts/records.py` copies them here; never edit them
   between the markers.
2. When the maker takes a decision, or one is replaced, add it to
   [decisions.md](decisions.md) first, then here with its reason, in the
   maker's words where they exist, and its consequences. Never rewrite an
   old entry to fit a new decision: add the new one and say what it
   replaced.
3. When a consequence only shows later (an estimate missed, a decision
   that cost rework), add it to the decision it belongs to and to "What
   changed direction".
4. Keep the numbers dated.
