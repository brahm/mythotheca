# Mythotheca

**The Federated Library of Worlds.**

Mythotheca is a free, open-source and federated platform for creating,
publishing, sharing and managing tabletop role-playing games (TTRPG). It
treats books and adventures as structured, interactive content, supports
the path from authoring to a session played in person, remotely or both,
and lets every author, publisher and community keep its own instance and
its own library. It is more than a virtual tabletop.

The name comes from the Greek *mythos* (myth, story) and *theke*
(container, collection): ΜΥΘΟΘΗΚΗ, a library of stories. It is a proposed
brand, not a historically attested word.

## Why

People who play tabletop RPGs keep their characters, campaigns and books
in closed services, and lose them when a service changes owner or price,
or closes. In 2016 a licensed Pathfinder app became read-only for its
users when the company behind it was closed
([the note](docs/brain/trapdoor-technologies.md)). Mythotheca exists so
that the data stays with the people who made it, in an open format, with
no instance depending on a central server.

## Status

There is no product code yet. The project has a plan, and its first
phase is a Discovery: eight fronts of research that end in the choice of
an MVP by the founder.

| Phase | What it delivers | State |
| --- | --- | --- |
| P0 Planning | Goals, decisions, inventory and roadmap | Done on 2026-12-08 |
| P1 Discovery | Lessons of Trapdoor Technologies, interviews, the content model, federation, today's products, licences, integration contracts, and the MVP options | Not started |
| P2 Definition of the MVP | The target of the MVP, its architecture and the build phases | After the founder's choice |

The current numbers are on the
[progress dashboard](docs/dashboard/README.md), the plan is in the
[roadmap](docs/roadmap.md) and the [inventory](docs/inventory/README.md),
and each change has a line in the [history](HISTORY.md).

The working hypothesis for the MVP is a library of structured content
plus preparing and running an adventure, on one instance, with export in
an open format. Federation comes next, proven with two independent
instances. The virtual tabletop and the automation of rules are out of
the MVP and kept on record. All of it is a hypothesis until the Discovery
ends ([decisions](docs/decisions.md)).

## Principles

1. **Free forever.** The code is AGPL-3.0-or-later.
2. **Federation first.** Each instance is autonomous; no central
   catalogue is needed.
3. **Content at the centre.** Books and adventures are semantic content,
   not only PDF files.
4. **System-agnostic.** No publisher, setting, edition or rules system is
   assumed.
5. **Story first.** The technology serves the story and the people at
   the table.
6. **Modular and extensible.** Components and extensions have stable
   contracts.
7. **Open standards and portability.** Open formats, import and export.
8. **Autonomy of communities and publishers.** They control their
   libraries, identities and licences. The licence of the code does not
   apply to the content of its users.
9. **Privacy and security by design.**
10. **AI optional.** The Core works without AI and offers open interfaces
    to authorised integrations.
11. **Commercial independence.** No fundamental function needs an
    official commercial product.

The full text is in [docs/goals.md](docs/goals.md).

## Core and Narrator

This repository is Mythotheca Core, the community product. A separate
commercial project, Mythotheca Narrator, is planned as an assistant for
game masters that uses AI, and may help pay for the upkeep of the Core.
The Core works fully without it, holds no AI, billing or commercial
code, and reserves no interface to official products: any application
may use the same public interfaces on the same terms
([the boundaries](docs/architecture.md#the-boundaries)).

## Where to read more

| Page | What it holds |
| --- | --- |
| [docs/goals.md](docs/goals.md) | The problem, the target of the Discovery and the principles |
| [docs/decisions.md](docs/decisions.md) | Every decision, with its reason in the [project log](docs/project-log.md) |
| [docs/roadmap.md](docs/roadmap.md) | The phases and the estimate |
| [docs/research](docs/research/README.md) | The pages of the Discovery and the rules of research |
| [docs/brain](docs/brain/README.md) | What the project knows, one note per subject, and the glossary |
| [docs](docs/README.md) | The index of all the documentation |

## Contributing

During the Discovery no outside contribution of code or text is accepted,
until the project chooses between a DCO and a CLA. Issues and comments
are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and
[docs](docs/README.md). Coding agents follow [AGENTS.md](AGENTS.md).

## Authors and licence

Mythotheca was conceived and founded by Wagner Brahm
([AUTHORS.md](AUTHORS.md)).

The code is AGPL-3.0-or-later. See [REUSE.toml](REUSE.toml) and
[LICENSES](LICENSES).
