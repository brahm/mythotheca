# Architecture

How Mythotheca is built, for a person who will change it.

The product has no code yet. Its parts and its technology are defined in
phase P2, after the owner chooses the MVP (D-001, D-025). This page holds
what is already fixed: the parts of the repository during the Discovery,
and the boundaries every later design must keep.

## The parts

| Part | What it does | May depend on | Licence |
| --- | --- | --- | --- |
| `docs` | The goals, the decisions, the plan, the research and the specifications | nothing else of the project | AGPL-3.0-or-later (D-017) |
| `scripts` | The checks and the dashboard of the project kit | `docs` | AGPL-3.0-or-later |

## The boundaries

Each is a rule an agent must keep, as a sentence it can check:

1. The Core works with no Narrator, no subscription, no language model
   and no server controlled by the founder (D-005).
2. This repository holds no AI model code, no audio capture, no billing
   and no commercial code (D-005).
3. Every interface an official product uses is public, versioned and
   documented, and open to any other application on the same terms
   (D-006).
4. The Core is the source of truth of campaign data. A change that comes
   from outside is a proposal with its author, which a person with the
   right permission approves or rejects, and which is recorded and can
   be undone (D-005).
5. No instance needs a central server or a central catalogue to work or
   to find and exchange content (D-011).
6. The licence of the Core does not apply to the content of its users;
   each content carries the licence its holder chose (D-004).
7. No file of a third party enters this repository without a licence
   that allows it (D-014).
8. `main` holds no production code and no experiment during the
   Discovery (D-007).
9. Nothing in the design rules out a virtual tabletop or the automation
   of rules later (D-002, D-008, D-013).

A change that needs to break a boundary is a decision for the owner.

A separate repository, process or server, and communication through an
API, are not enough to make a program legally independent of an AGPL
work. Front R-006 writes the questions for a lawyer and answers none.

## How data flows

To be drawn in P2 with the parts of the product.

## Extensions to standards

Where the project extends a standard (a file format, a protocol, a
component library), each extension is listed here or in a page of its own,
with its definition and its fallback, in the same change that adds it.
