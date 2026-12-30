# Federation

Front R-004 of the [Discovery](../roadmap.md), written on 2026-12-30. No
standard read here covers the whole library. The closest fit is a catalogue
that each instance publishes and others read, in the form of OPDS 2.0, with
versions that carry their own digest and signature. ActivityPub fits a
second step, for following authors and talking about their work. A
[test between two instances](#the-test-between-two-instances) passed on the
same day, and corrected three points of the first draft.

This is a recommendation for phase P2, and chooses no technology (D-025).
Federation comes after the MVP and starts with metadata and open content
(D-011). What the MVP needs from it is small: [four
things](#what-the-mvp-must-already-do) that are hard to add later.

Three kinds of statement stay apart. [What each standard
gives](#what-each-standard-gives) holds facts with their sources. The tables
of [fit](#how-each-standard-fits-the-use-cases) are deductions from those
facts. [The proposal](#the-proposal) is an idea of this project.

## The use cases

They come from the [goals](../goals.md), the
[content model](../specs/content-model.md) and the
[lessons of Trapdoor](trapdoor.md#lessons-for-mythotheca). The project has
no federated product to observe, so their order is an assumption (D-037).

| Code | Use case | Where it comes from | Result |
| --- | --- | --- | --- |
| U1 | A game master finds open content that another instance publishes | Boundary 5, principle 2 | Path, once the other instance is known |
| U2 | They bring a version to their own instance and use it with no connection | The model, "Without a connection" | Path |
| U3 | They learn that a newer version exists | AC-4, D-031 | Path |
| U4 | They know who published a version and that nobody changed it, even from a third instance | The model, "Identifiers" and "Provenance" | Path, with the limits of [keys](#what-stays-open) |
| U5 | A translator publishes a variant of a content that lives elsewhere | D-030 | Path |
| U6 | An instance closes, and its content and its authors go on | Trapdoor, "Plan the end" | Path, if someone holds a copy and the author holds the key |
| U7 | An author corrects or withdraws a content | R-003 leaves it to this front | A correction has a path; a withdrawal is a request |
| U8 | An instance refuses a content, an author or another instance | Principle 8 | Path |
| U9 | People of two instances share a private campaign | D-011 leaves it out | Open problem |
| U10 | Selling, lending and revoking across instances | R-015, out of the Discovery | Open problem, [described](#commercial-distribution-and-revocation) |

U1 to U8 are the priority. Each has a path, and the part with none is named
in [what stays open](#what-stays-open).

## What each standard gives

### ActivityPub

A W3C Recommendation of 2018 [S01]. Each actor has an inbox and an outbox,
and servers post activities to the inboxes of other servers. A W3C group
maintains it since January 2026 [S02], and version 1.1 was a working draft
on 2026-12-18 [S03].

An update between servers replaces the whole object, and a deleted object
may leave a marker in its place [S01]. The standard names no agreed way to
authenticate servers, in either version [S01] [S03]. In practice each
product documents its own. Mastodon asks for signed requests, and is moving
from an old draft to RFC 9421 [S04].

The identity belongs to the server. When a person moves on Mastodon, the
followers move and the posts stay [S05]. LOLA, a draft for moving the
content too, needs the old server online and gives each object a new
identifier [S06]. Another draft, FEP-ef61, ties objects to a key of the
author, so they can live on several servers [S07]. It builds on signatures
inside the object, defined by FEP-8b32, a draft too [S08].

BookWyrm shows a library on ActivityPub. It sends works and editions as
types of its own [S09], and turns reviews into articles for software that
does not know them [S10]. Mastodon treats only notes and polls as its own
types. It reduces an article to a text and a link [S11].

### AT Protocol

The protocol behind Bluesky. Each account has a repository with its current
records, signed by the account and addressed by digest [S12]. The format is
an individual draft at the IETF [S12], where a working group was approved
in March 2026 [S13].

An account can move between hosts and keep its identity, even with the old
host offline, if the person kept a key and a copy exists [S14]. Shared
schemas give names to the types of data. Relays collect the updates of many
servers, and other services build search and discovery on top [S15].

One of its two kinds of identifier, did:plc, depends on a central directory.
Its specification says that the server asks for some trust [S16]. The other,
did:web, has no keys to recover an identity [S15]. Data for a
restricted audience, called spaces, reached the live network in December
2026. It has no end-to-end encryption, and its full specification was not
on the site yet [S17].

### OPDS

A format for catalogues of publications. Version 2.0 is JSON, and its core is stable since 2017 [S18]. A
catalogue has navigation, groups, publications, pages and an optional search.
Each publication has at least one link to get it, and the kinds of link
include download, borrow and buy.

It defines no field for a licence, a digest or a version, and no signature
or notice of change [S18] [S19]. A separate draft covers how a reader signs
in [S20].

### OAI-PMH

A protocol to collect metadata from archives, in version 2.0 since 2002
[S21]. A harvester asks for what changed between two dates, and gets it in pages. An
archive says whether it remembers deleted records for ever, for a while or
not at all. It carries metadata in XML, and leaves the content itself out.

### Solid and Linked Web Storage

They separate the application from the place where a person stores data. The
W3C group works from the Solid protocol [S22]. Its draft of August 2026
covers storage, sign-in, permissions and notices [S23]. It answers "who may
use my data in this store", and has no catalogue of publications.

### IPFS

Each file has an address made from its digest, so any copy can be checked.
Content stays available only while someone keeps it [S24]. The network has
no privacy layer, and shows who asks for what [S25].

### Pieces that serve any of them

- WebSub is a W3C Recommendation. A publisher tells a hub that a page
  changed, and the hub sends it to the subscribers. Each subscriber must be
  reachable from the network [S26].
- RFC 9421 signs an HTTP message. It leaves to the application how to find
  the key and whether to trust it, and covers the content only through a
  digest [S27].
- BagIt is a folder with a list of files and their digests, described in an
  informational RFC of 2018 [S28].
- The W3C Publication Manifest describes a digital publication, with an
  optional digest for each file [S29].

## How each standard fits the use cases

A deduction from the sources above. "Part" says that something must be
added.

| Use case | ActivityPub | AT Protocol | OPDS 2.0 | OAI-PMH | Solid, LWS | IPFS |
| --- | --- | --- | --- | --- | --- | --- |
| U1 Find | Part: following, no catalogue | Yes, through relays and indexes | Yes, on a known instance | Yes, metadata only | No | No |
| U2 Bring and use offline | Part: the object, no package | Yes, the repository exports | Yes, by a download link | No | Part: a file at a time | Yes |
| U3 New version | Yes, by a message | Yes, by a stream | Part: the reader asks again | Yes, by date | Part: notices | No |
| U4 Author and integrity | Part: only in drafts | Yes | No | No | No | Integrity only |
| U5 Variant | Part: a link of our own | Part: a schema of our own | Part: a link of our own | Part | No | No |
| U6 Closing | Part: only in drafts | Yes, with a key and a copy | Part: copies, no proof | No | No | Yes, while someone keeps it |
| U7 Correct, withdraw | Part: replaces, asks to delete | Part: asks to delete | Part: leaves the list | Yes, as a notice | No | No |
| U8 Refuse | Part: each product | Part: each service | Yes: nobody else writes | Yes, for the same reason | Not its problem | Part |

Three facts weigh most for this library:

1. ActivityPub and the repository of AT Protocol describe the present state.
   Our versions never change (AC-1). Each version would then be an object of
   its own, and the update of the standard would be left unused.
2. No standard proves, on its own and in a finished form, who made a content
   that arrives from a third instance. AT Protocol is the nearest. Its
   did:plc rests on a central directory, against
   [boundary 5](../architecture.md#the-boundaries), and did:web gives no way
   to recover an identity.
3. A catalogue that others read opens no door for outsiders to write. With
   an inbox, spam and abuse start on the first day. ActivityPub itself says
   it has no mechanism against spam [S01].

## The options

| Option | What it gives | What it costs | Main risk |
| --- | --- | --- | --- |
| A. Catalogue in OPDS 2.0, with signed versions | U1 to U8. An instance can be plain files on any web host | Fields of our own for version, digest, licence and variant. New versions arrive when someone asks | The signature part is ours, so nobody else checks it yet |
| B. ActivityPub first | Following, comments and presence in the fediverse | An inbox, delivery queues, moderation and a rule for signatures, before the first exchange | Much work before a game master gets a bestiary |
| C. AT Protocol | Signed data, moving accounts, large-scale discovery | Relays and indexes for discovery, and an identity to choose | did:plc against boundary 5, and drafts that still move |
| D. A protocol of our own | A perfect fit | All of it, forever | Nobody else speaks it |

Option A is the recommended one. Readers of OPDS can list the catalogue,
though they will not understand a structured adventure. Option B remains as
the step after it. An author's page can become an ActivityPub actor that
announces each version with a link, and Mastodon already shows a text with a
link [S11].

What would change the recommendation: if P2 finds that people want
to follow and discuss more than to exchange content, B comes first.

## The proposal

Everything in this section is an idea of this project. A small test on one
machine supports it, and no real use does yet.

### The address of a content

R-003 left the form of the address to this front. The identity and the
address stay apart:

- The identity is the UUID, the number of the version and its digest. It is
  the same on every instance.
- The address is an ordinary HTTPS address where one instance serves that
  version.
- A reference carries the identity alone. The instance looks for it in the
  catalogues it knows, and any copy with the right digest will do. If none has
  it, the label remains (AC-12).

The address stays out of the signed text, because it would die with the
instance and nobody could correct it. Beside the text it can still be a hint.

A new scheme, such as the one of FEP-ef61, would need special software to
open a link. An HTTPS address opens in any browser.

### The published version

A version travels as a package: its files, and a manifest that lists each
file with its digest. The manifest also holds the identity, the title, and the
name and key of the author. The licences, the credits and the origin stay in
the content, in one place only. The author's key signs the exact bytes of the
manifest, and the digest of the version is the digest of those bytes. So a
reference to a version also fixes who made it.

Signing bytes avoids a step that signed JSON needs. The usual method first
rewrites the document in one canonical form [S30], and two programs that
differ in that step disagree on the signature. The cost is that the manifest
must be kept exactly as it came.

A digest inside a reference has a consequence: the target must be published
first. Two contents cannot each name the exact version of the other.

### The catalogue

Each instance publishes one catalogue, with only what its authors chose to
publish under an open licence. A content with no licence does not enter.
Another instance reads the catalogue when a person adds its address, and
asks again from time to time. The catalogue is not signed. It helps to find
a package, and only the package is believed.

A catalogue can also list the instances it knows. A person sees that list
and decides whom to add. Nothing is added alone, and no list is the official
one.

### Who the author is

Each author has a pair of keys, and may use a pseudonym. The first time an
instance sees a content, it records which key signed it. A later version
under the same UUID must have the same key, or a change of key signed by the
old one. Anything else is shown as a conflict and does not replace what is
there.

The author can export the key with their content. After the closing of an
instance they publish elsewhere, and readers see the same author.

### Withdrawing

An author can publish a signed notice that a version was withdrawn, with a
reason. An instance that reads it stops offering the version and tells the
people who use it. Campaigns keep their copy (D-031). Whether an instance
must also delete it is a question of law, for R-006.

## Security risks

| Risk | What shows it | What the proposal does |
| --- | --- | --- |
| Someone publishes in the name of another | In 2024 a flaw in the check of origin let attackers take over any remote account in Mastodon, rated 9.4 of 10 [S31] | The signature is checked on every version, wherever it came from |
| Someone reuses the UUID of a content | A UUID proves nothing about its author (deduction) | The first key seen holds; another key is a conflict |
| An address points to the internal network | ActivityPub and the draft of AT Protocol both warn about it [S01] [S12] | Refuse any address that is not public, on each redirect too, and connect to the address that was checked [S32] |
| A huge or endless answer | ActivityPub asks for limits on depth and against floods [S01]; the size of an archive counts after opening it [S33] | Limits on size, files, depth and time, before anything is stored (AC-17) |
| A file of the package lands outside its folder | BagIt names the paths that try it [S28] | Refuse absolute paths and paths that go up |
| Active content in a text or an image | ActivityPub asks to clean the markup [S01] | Clean on display; a schema is data and never code (D-013) |
| The secrets of an adventure | A published content is open whole, so the mark "only the game master" hides nothing from another instance (deduction) | Say so to the author when they publish. The mark guides the display, and is no secret |
| A key is lost or stolen | Any signature by key has this limit (deduction) | Partly open: see [below](#what-stays-open) |
| An instance hides a newer version | It serves what it wants (deduction) | Show when the catalogue was last read, and accept versions from any address |
| Personal data spreads | Deletion cannot be assured: the draft of AT Protocol says so of its own network [S12] | Only published content leaves. Campaigns and sessions never do. The author sees that publishing cannot be undone |
| Abuse and illegal content | A study of Pleroma found that only 4.2% of the users on rejected instances shared harmful posts [S34] | Refuse by content, by author or by instance, so that one author does not close a door on all |

## What stays open

None of these stops the exchange of open content.

- Finding the first instance. With no central list, someone must give an
  address. Lists that instances share help, and nobody has a view of the
  whole. A search over every instance needs an index that someone runs. It
  can exist, as one among several, and the Core cannot depend on it.
- The first meeting. An instance that never saw a content keeps the first key
  that signs it, even if it is of a thief. The true author then appears as the
  conflict, as a run of the code showed. A reference with a digest avoids it. A
  person who found the content in a catalogue has only the address to trust.
- The lost key. Without it an author cannot prove that they are the same.
  A second key kept apart helps those who planned. A central directory would
  solve it and break boundary 5.
- The stolen key. Readers cannot tell the thief from the author until a
  notice reaches them.
- Private sharing between instances (U9). It needs identities and permissions
  that both sides accept. AT Protocol released its answer this month, and
  Linked Web Storage is still a draft [S17] [S23].
- Withdrawal that is certain. No standard read here offers it.
- Two instances with different ideas of what is allowed. The proposal lets
  each refuse, and arbitrates nothing.

### Commercial distribution and revocation

D-011 asks this front to describe the problem and solve none of it (R-015).

OPDS has links to buy and to borrow, with a price [S18]. They send the reader
to a shop, and what happens next is outside the catalogue. Three questions
remain. The instance of the reader must prove a purchase made in another. The
shop must trust an instance that it does not control. A revocation must reach
a copy on a server of someone else, whose code anyone can change.

The third has no technical answer in free software: an instance can ignore
the order. It also clashes with the reason of this project, since a book that
can be revoked can be lost as in the case of Trapdoor. The architecture only
keeps room for it: the licence and the links of a content accept other kinds
later.

## What the MVP must already do

A proposal for R-008 and P2. Both options of the MVP publish versions with
an identity and rights, so this serves either.

1. Fix each published version, and compute its digest over a manifest whose
   bytes are kept.
2. Export a version as a package that stands alone, with its licence and
   credits.
3. Keep the identity apart from the address in every reference.
4. Treat every imported file as hostile (AC-17).

The catalogue and the reading of other instances can wait for the federation
phase. Keys can wait too, at a price: the key is part of the manifest, so a
version from before the keys stays unsigned for ever. The next version is the
first one with proof of its author. P2 weighs that against creating a key for
each author from the start.

## The test between two instances

The maker approved it on 2026-12-30, and it ran on the same day. It is on the
branch `prototype/federation` and never enters `main` (D-007). Its
[eleven steps](../specs/federation-test.md) all pass.

Each instance is a folder of plain files behind a simple web server, with its
own process and address. The chapter and the wolf of R-003 crossed from one to
the other, opened with the first one turned off, and kept author, version and
rights. After the first instance was deleted, its author went on from a third
one with the exported key.

Two readers of OPDS made by others listed the catalogue: `pyopds2` 0.1.0, and
`r2-opds-js` 1.0.46 of the Readium project. The second one warns that there is
no cover image, and does not know the short name `download`. The older full
name of the link works in both. Neither can open the adventure itself.

Then 16 rules were removed from the code, one at a time, and the script noticed
each time.

The test corrected the first draft:

| What the draft said | What the test showed |
| --- | --- |
| A reference carries addresses as hints | They would be signed and could not be corrected after a closing. The identity and the known catalogues were enough |
| The manifest repeats the licences and the origin | Two copies can disagree, so they stay in the content only |
| A version from before the keys can be signed later | The key is in the manifest, so signing changes the digest |

What it does not show:

- HTTPS and names of real domains. Everything ran on one machine, over HTTP.
- A change of key signed by the old one, which was not built.
- Many instances, large catalogues and speed.
- Whether people understand a conflict of keys.

## Sources

Opened on 2026-12-30, through a tool that returns a digest with short quotes.
Some digests came from a stored copy of the page. No archived address was
recorded. "No date" means that the digest showed none.

| Code | Source | Author and date | Kind |
| --- | --- | --- | --- |
| S01 | [ActivityPub](https://www.w3.org/TR/activitypub/) | W3C, 2018-01-23 | Official primary |
| S02 | [Social Web Working Group, charter](https://www.w3.org/groups/wg/social/charters/active) | W3C, from 2026-01-15 to 2028-01-31 | Official primary |
| S03 | [ActivityPub 1.1, working draft](https://www.w3.org/TR/activitypub11/) | W3C, 2026-12-18 | Official primary |
| S04 | [Mastodon, security](https://docs.joinmastodon.org/spec/security/) | Mastodon, no date | Official primary |
| S05 | [Mastodon, moving an account](https://docs.joinmastodon.org/user/moving/) | Mastodon, no date | Official primary |
| S06 | [LOLA 0.3](https://swicg.github.io/activitypub-data-portability/lola) | Social Web Incubator Community Group, no date | Official primary, a draft |
| S07 | [FEP-ef61, Portable Objects](https://fediverse.codeberg.page/fep/fep/ef61/) | silverpill, received 2023-12-06 | Official primary, a draft |
| S08 | [FEP-8b32, Object Integrity Proofs](https://fediverse.codeberg.page/fep/fep/8b32/) | No author read, received 2022-11-12 | Official primary, a draft |
| S09 | [BookWyrm, FEDERATION.md](https://git.rossabaker.com/ross/bookwyrm/blame/branch/nix/FEDERATION.md) | BookWyrm, no date | Official primary, by a copy in another repository |
| S10 | [BookWyrm, ActivityPub](https://docs.joinbookwyrm.com/activitypub.html) | BookWyrm, no date | Official primary |
| S11 | [Mastodon, ActivityPub](https://docs.joinmastodon.org/spec/activitypub/) | Mastodon, no date | Official primary |
| S12 | [AT repository, draft 04](https://datatracker.ietf.org/doc/html/draft-holmgren-at-repository-04) | Holmgren, 2026-11-02 | Official primary, an individual draft |
| S13 | [AT Protocol roadmap, spring 2026](https://atproto.com/blog/2026-spring-roadmap) | AT Protocol, 2026-03-24 | Official primary |
| S14 | [Account migration](https://atproto.com/guides/account-migration) | AT Protocol, no date | Official primary |
| S15 | [Protocol overview](https://atproto.com/guides/overview) | AT Protocol, no date | Official primary |
| S16 | [did:plc, version 0.1](https://web.plc.directory/spec/v0.1/did-plc) | PLC directory, no date | Official primary |
| S17 | [Spaces](https://atproto.com/specs/space) | AT Protocol, no date; it cites December 2026 | Official primary |
| S18 | [OPDS Catalog 2.0](https://specs.opds.io/opds-2.0) | OPDS, no date; "a living standard" | Official primary |
| S19 | [OPDS Catalog 2.0, in Markdown](https://specs.opds.io/opds-2.0.md) | OPDS, no date | Official primary |
| S20 | [Authentication for OPDS 1.0](https://drafts.opds.io/authentication-for-opds-1.0.html) | OPDS, no date | Official primary, a draft |
| S21 | [OAI-PMH 2.0](https://openarchives-new.library.cornell.edu/OAI/openarchivesprotocol.html) | Open Archives Initiative, 2002-06-14, document of 2015-01-08 | Official primary; the end was not read |
| S22 | [Linked Web Storage, charter](https://www.w3.org/2024/09/linked-web-storage-wg-charter) | W3C, 2024-09-09 | Official primary; a newer charter exists |
| S23 | [Linked Web Storage Protocol 1.0](https://www.w3.org/TR/2026/WD-lws10-core-20260803/) | W3C, 2026-08-03 | Official primary, a draft; the end was not read |
| S24 | [IPFS, persistence](https://docs.ipfs.tech/concepts/persistence/) | IPFS, no date | Official primary |
| S25 | [IPFS, privacy and encryption](https://docs.ipfs.tech/concepts/privacy-and-encryption/) | IPFS, no date | Official primary |
| S26 | [WebSub](https://www.w3.org/TR/2026/REC-websub-20260602/) | W3C, 2026-06-02 | Official primary |
| S27 | [RFC 9421, HTTP Message Signatures](https://www.rfc-editor.org/rfc/rfc9421.txt) | IETF, 2024-02 | Official primary; the section on replay was not read |
| S28 | [RFC 8493, BagIt](https://www.rfc-editor.org/rfc/rfc8493.html) | J. Kunze and others, 2018-10 | Official primary |
| S29 | [Publication Manifest](https://w3.org/TR/pub-manifest/) | W3C, 2020-11-10 | Official primary; the end was not read |
| S30 | [Data Integrity EdDSA Cryptosuites](https://www.w3.org/TR/2025/CRD-vc-di-eddsa-20250217/) | W3C, 2025-02-17 | Official primary, a draft; the end was not read |
| S31 | [Notice of CVE-2024-23832](https://openwall.com/lists/oss-security/2024/02/02/4) | oss-security list, 2024-02-02 | Reliable secondary |
| S32 | [Webhook security](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html) | OWASP, no date | Reliable secondary |
| S33 | [File upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) | OWASP, no date | Reliable secondary |
| S34 | [Content moderation in the decentralised web: Pleroma](https://arxiv.org/pdf/2110.13500) | arXiv, 2021-10 by its number | Reliable secondary |

## Log

- 2026-12-30. Searches: OPDS 2.0 and its sign-in, FEP-ef61 and FEP-8b32, the
  AT Protocol at the IETF, its migration, its spaces and did:plc, BookWyrm,
  moving accounts on Mastodon, ForgeFed, OAI-PMH, Solid and Linked Web
  Storage, IPFS, RFC 9421, the W3C group of ActivityPub, WebSub, BagIt, the
  Readium manifest, CVE-2024-23832, moderation, and the attacks on servers.
- One search for a federated project of tabletop RPGs found no library of
  RPG content. [Mesaverse](https://github.com/gobengo/mesaverse) has
  "tabletop" in its description and is a prototype of a shared 2D space. One
  search does not prove that none exists.
- [ForgeFed](https://nlnet.nl/project/ForgeFed/) extends ActivityPub to code
  forges, a case with versions. Only the page of its grant was read, which
  gives no present state, so the comparison leaves it out.
- The national database of vulnerabilities returned an empty page for
  CVE-2024-23832. The notice of the list was read instead [S31].
- Contradiction: the project asks for discovery with no central catalogue,
  and large-scale discovery in AT Protocol comes from relays and indexes. This
  page follows boundary 5 and keeps the search of the whole network open.
- Limit: a digest can miss a detail. The absence of a field in OPDS was asked
  twice, on two forms of the page, with the same answer [S18] [S19].
- Limit: only the recommended option was tried. The fit of the other standards
  is a reading of their text.
- This page gives no legal advice. For R-006: which licences count as open for
  the catalogue, and whether an instance must delete what an author withdrew.
