# R-004: the test between two instances

The maker approved this experiment on 2026-12-30. It stays out of `main`
(D-007). The idea it tests is
[the proposal of R-004](../research/federation.md#the-proposal).

## Goal

Answer one question: does a content cross two instances that share nothing,
and keep its author, its version and its rights?

It reuses the chapter and the wolf of the
[experiment of R-003](content-model.md#the-experiment). Each instance has its
own folder, address and process, and each author has a key.

## Acceptance criteria

| Step | What must happen | Use case |
| --- | --- | --- |
| T-1 | B adds the address of A, and lists what A publishes | U1 |
| T-2 | B brings the chapter. A is turned off, and the chapter still opens in B | U2 |
| T-3 | A publishes version 2. B sees it, and the campaign in B stays on version 1 | U3 |
| T-4 | One byte of the package changes on the way, and B refuses it | U4 |
| T-5 | A third instance signs version 3 with another key, and B shows a conflict | U4 |
| T-6 | B publishes a conversion of the chapter, and A follows its link to the exact version | U5 |
| T-7 | A closes. Its author opens instance C with the same key, and B accepts version 3 from there | U6 |
| T-8 | The author withdraws version 1. B stops offering it, and the campaign keeps it | U7 |
| T-9 | B refuses one author of A, and still receives the others | U8 |
| T-10 | B refuses an internal address, a path that leaves the folder, a package too large and a content with no licence. Nothing half stored remains | Security |
| T-11 | A program that knows only OPDS 2.0 reads the catalogue of A | Option A |

It succeeds when the eleven pass. If T-11 fails, OPDS brings nothing and the
format is reconsidered. If T-5 or T-7 fails, the idea of keys goes back to
paper.

## Out of this item

An interface, accounts, a database, HTTPS, speed, many instances, and
whether people understand a conflict of keys. Those need a product.

## How it is checked

One script runs the eleven steps, and prints one line for each. Then the code
of the instance is broken on purpose, once per rule, and the script must fail
each time.
