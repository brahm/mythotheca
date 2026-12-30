# Narrator boundary

> Mythotheca Narrator is a separate, commercial project; the Core must work fully without it and gives it no interface that others cannot use (D-005, D-006).

Tags: narrator, boundary, licensing
Updated: 2026-12-30

## What we know

The Narrator is the maker's planned assistant for game masters, with AI:
it would listen to a session with consent, transcribe it, follow the
story and suggest adaptations. It has its own repository, cycle and
licence, and may pay for the upkeep of the Core. Audio capture,
transcription, models, billing and commercial infrastructure live there.

What the Core keeps is written as checkable rules in
[architecture.md](../architecture.md#the-boundaries), rules 1 to 4.

The roadmap of the Core is its own. The Narrator sets no scope of the
Core. By [the sketch of the contracts](../specs/integration-contracts.md)
(R-007) it is an application like any other. It reads what a person allowed
and proposes changes that a person approves (D-037, D-038). The sketch is to be
shared with it for review, as with any third party.

A separate repository or an API does not by itself make the Narrator
legally independent of an AGPL work. This is a question for a lawyer,
written in R-006 and answered by nobody in this project.

Prices and the economics of the Narrator are out of this repository
(R-019, R-020).

## Why it is so

D-005 and D-006: commercial independence and the trust of the community.

## Related

- [Trapdoor Technologies](trapdoor-technologies.md)
- [Glossary](glossary.md)
