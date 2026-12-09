# Verification

What the work of Mythotheca is checked against, where, and how the
result is recorded. "It looks right" is not a check.

## The references

| Reference | Used for | Where it runs |
| --- | --- | --- |
| The owner's brief of 2026-12-08, as written in [goals.md](goals.md) and the [inventory](inventory/README.md) | The deliverable, the limit in days and the stopping rule of each front | By reading, when the front ends |
| The sources of each front, opened and read, listed in its page of [research](research/README.md) | Every important claim of a research page | By reading; the owner checks a sample |
| SRD 5.1 (CC BY 4.0) and one content under the ORC licence (D-012) | The examples of the content model, R-003 | In the specification of R-003, as worked examples |

When two sources disagree, the page says so and names the one it follows
and why. When two references disagree, the decisions say which one wins.

## How a front of the Discovery is checked

A front is `Done` when all of these hold, and its inventory row says so:

1. Its deliverable exists at the path named in the row.
2. Its stopping rule is met, or the page says what is missing and the
   owner chose to stop.
3. Every important claim cites a source of the page's catalogue, and
   every source of the catalogue was opened and read
   ([the rules of research](research/README.md)).
4. Fact, reconstruction and proposal are told apart on the page.
5. The owner reviewed it (D-019).

An experiment that the owner approved has acceptance criteria in a page
of [specs](specs/README.md) before it is built (D-007).

## Reference cases

A reference case is an input made with, or taken from, the reference, plus
the output the reference gives. Name each case after the inventory row it
checks, so that a failing test points to the row. Keep cases made by the
project; never commit material whose licence forbids it (D-014).

## Parity documents

When an item is checked by comparing with a reference by eye (screenshots,
documents side by side), the comparison is a document of its own: what was
compared, on which version and machine, on which day, what matched, what
did not, and the row it belongs to. It is kept with the reference cases or
linked from the inventory row.

## Recording the result

The inventory row says how the item was checked (`note`) and its status.
An item is done only when it was checked against its reference and nothing
asks for a second look (`review` is `-`).
