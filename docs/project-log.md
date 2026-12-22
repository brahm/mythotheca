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

What followed. The interviews of R-002 confirm it or bring it down.

### D-010: the MVP hypothesis (2026-12-08)

Decision. A library of structured content plus preparing and running an adventure, on one instance, with open export.

Why. It delivers value without a finished federation. It is a hypothesis: the maker chooses at the end of the Discovery.

What followed. R-008 compares it with other options.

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

## What changed direction, and what it cost

2026-12-22: the interviews went from talks to a written form (D-028). The
script for talks was rewritten the same day, before anyone was invited.

## Where the project stands, and what comes next

2026-12-22: phase P1, the Discovery, is in progress. The lessons of
Trapdoor (R-001) are done, and the interviews (R-002) wait for the answers
to their form. The fronts R-003 to R-007 run in parallel, and then R-008,
each reviewed by the maker when it ends.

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
