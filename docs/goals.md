# Goals of Mythotheca

*Set on 2026-12-08. Each rule points to its entry in
[decisions.md](decisions.md).*

Mythotheca is a free, open-source and federated platform for creating,
publishing, sharing and managing tabletop role-playing games (TTRPG). It
treats books and adventures as structured, interactive content, supports
the path from authoring to a session played in person, remotely or both,
and lets every author, publisher and community keep its own instance and
its own library. It is more than a virtual tabletop.

This repository is Mythotheca Core, the community product. Public name:
Mythotheca. Greek identity: ΜΥΘΟΘΗΚΗ, from *mythos* (myth, story) and
*theke* (container, collection); it is a proposed brand, not a
historically attested word. Tagline: The Federated Library of Worlds.
Author and founder: Wagner Brahm.

## The problem

People who play tabletop RPGs depend on closed services that hold their
character sheets, their campaigns and the books they bought. When the
service changes owner or price, or closes, the content goes with it.

Trapdoor Technologies shows it. Playbook for Pathfinder was an app
licensed by Paizo. In October 2016 the company's owner closed it, the
servers went offline about ten days later, and the app became read-only
when each subscription ended: saved characters could no longer be edited
([the note](brain/trapdoor-technologies.md)).

Mythotheca exists so that this cannot happen: the data stays with the
people who made it, in an open format, and no instance depends on a
central server.

The first user is the game master who prepares and runs an adventure of a
system with an open SRD, at a table in person or remote (D-009). The
interviews of the Discovery test this choice.

## The target

The project is in its Discovery (D-001). The Discovery is done when the
owner has what is needed to choose the MVP. It answers five questions:

1. Which concrete pain of the first user does Mythotheca solve better
   than today's tools?
2. Can one content model represent an adventure and a bestiary of two
   open systems, keeping apart the original, the version, the variant
   (a translation is one), the campaign instance and the session state?
3. What do the existing federation standards solve for an RPG library,
   what do they not solve, and what is missing for two instances to
   exchange open content?
4. What do the history of Trapdoor and today's products teach about what
   to build and what to avoid?
5. Which questions of licence and trademark need a lawyer before the
   first public release?

It is ready for the owner's review when:

- each question has a written answer, with sources that were opened and
  read, and its gaps stated;
- two to four MVP options are compared by value, difficulty, risk and
  dependencies, with one recommended;
- the risks and the questions for the lawyer are recorded;
- the decisions that belong to the owner are listed, each with its
  options and a recommendation.

The architecture of the product, the implementation roadmap, the product
backlog and the build estimates are written after the owner chooses the
MVP, in phase P2. Finishing the Discovery approves no scope, no
architecture and no start of implementation.

The [inventory](inventory/README.md) has one row per front of the
Discovery (R-001 to R-008).

## The principles

They hold for every phase. A change to one is a decision of the owner.

1. **Free forever.** The code of the Core is AGPL-3.0-or-later. Personal
   and commercial use, study, modification, redistribution and hosting
   are allowed, and the copyleft is kept. Whoever offers a modified
   version over a network offers its corresponding source to its users,
   as section 13 of the licence says (D-004).
2. **Federation first.** Each instance is autonomous in its users,
   content, policies and infrastructure. Discovery and exchange need no
   central catalogue (D-011).
3. **Content at the centre.** Books and adventures are semantic,
   interactive content, not only PDF files (D-010).
4. **System-agnostic.** No publisher, setting, edition or rules system
   is assumed (D-012).
5. **Story first.** The technology serves the story and the people at
   the table (D-008).
6. **Modular and extensible.** Components and extensions have stable
   contracts (D-006).
7. **Open standards and portability.** Open formats, import and export,
   public documentation (D-010).
8. **Autonomy of communities and publishers.** They control their
   libraries, identities, licences and ways of distribution. The licence
   of the Core does not apply to the content of its users (D-004).
9. **Privacy and security by design.** Least access needed, and the data
   belongs to its makers (D-024).
10. **AI optional.** The Core works without AI and offers open
    interfaces to authorised integrations (D-005).
11. **Commercial independence.** No fundamental function of the Core
    needs an official commercial product (D-005, D-006).

Offline-first, local-first and support for several kinds of device are
hypotheses the Discovery evaluates. Play in person with a poor network is
a common case, so front R-003 says early what works without a connection.

## The rules of the target

1. **In scope:** the eight fronts of the Discovery, R-001 to R-008, each
   with its deliverable, its limit in days and its stopping rule (D-001).
2. **Out of scope but kept on record:** what is not done in the
   Discovery, with the reason. Such rows stay in the inventory with their
   mark and reason, and the architecture must not rule them out (D-002).
3. **Not applicable:** what has no meaning on this platform, unless the
   platform has an equivalent (D-003).
4. **No production code in the Discovery.** A technical experiment is
   proposed with its estimate, built only on the owner's yes, and kept
   out of `main` (D-007).
5. **Material of third parties stays out of this repository** (D-014).

## The boundary with the Narrator

Mythotheca Narrator is another project: a commercial assistant for game
masters that uses AI, with its own repository, cycle and licence (D-005).
The rules the Core keeps are in
[architecture.md](architecture.md#the-boundaries).

## Verification

What the work is checked against, and where: see
[verification.md](verification.md).

## Technology and distribution

No technology of the product is chosen yet (D-025). During the Discovery
the repository holds Markdown pages, TSV registers and the Python scripts
of the project kit. The platform, the languages and the way the product
is shipped are decided in phase P2.

## Documentation and code

The project is documented for outside contributors, human or agent:
architecture, decisions, roadmap and diagrams. Every source file is
commented so that a person or an agent understands how it works by
reading it alone ([CONTRIBUTING.md](../CONTRIBUTING.md#comments)).

Everything in the repository is in English. Reports to the owner and the
dashboard are in Brazilian Portuguese (D-016).

## What is not done

Whatever a set of tasks leaves undone is recorded with its reason in
[backlog](backlog/README.md), and the backlog of a phase is worked at the
end of that phase.
