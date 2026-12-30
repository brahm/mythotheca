# R-007: the public integration contracts

A sketch, written on 2026-12-30 for front R-007 of the
[Discovery](../roadmap.md). It says what an outside application may ask of
an instance, and what the instance promises back. It chooses no technology
(D-025), and nothing is built from it before the maker chooses the MVP.
Seven use cases fit six contracts. None needs an interface reserved to an
official product ([the check](#the-use-cases-one-by-one)).

Three kinds of statement stay apart here. [What the sources
show](#what-the-sources-show) holds facts. The contracts and their criteria
are proposals of this project. [The choices](#the-choices-and-their-alternatives)
name what each proposal costs.

## Goal

Someone can connect the tool they like to their campaign, from any maker,
on the terms an official product gets (D-006). The tool sees only what the
person allowed. What it wants to change waits for a person to approve it
([boundary 4](../architecture.md#the-boundaries)).

The words content, version, part, record, campaign instance and session
state are those of [the content model](content-model.md).

## The use cases

| Use case | Who needs it | Where it comes from |
| --- | --- | --- |
| U1. Search and read a library from another tool | A game master in the middle of a session | Six people told of looking for a rule during the game ([interviews](../research/interviews.md#findings)) |
| U2. Take an adventure or a monster to the virtual tabletop | A game master who plays there | The option of D-029 |
| U3. Send a text written elsewhere, to publish or update a content | An author or a translator | Principle 7 of the [goals](../goals.md#the-principles) |
| U4. Show a campaign to its players on another screen or in a chat | A table | Inferred: material spread over many places, in the interviews |
| U5. Follow the session while it happens | A companion screen, an assistant | The [boundary with the Narrator](../brain/narrator-boundary.md) |
| U6. Suggest a change to the campaign | An assistant with AI or without | Boundary 4 |
| U7. Bring back what happened in the other tool, such as points of health and deaths | A game master who plays in a virtual tabletop | Inferred from D-029 |

## Who is who

An application is any program outside the instance: a script, a module of a
virtual tabletop, a companion app or the Narrator. A product made by the
founder is an application like the others.

The pages the instance itself serves are part of the Core. A person signs in
there, edits by hand, approves and gives permission.

An application always acts for a person. It has no access of its own.

## The contracts

```mermaid
flowchart LR
    A["Application"] -->|"C1 what do you support?"| I["Instance"]
    A -->|"C2 may I?"| P["Person"]
    P -->|"gives or takes back permission"| I
    A -->|"C3 read, C4 what changed"| I
    A -->|"C5 propose"| Q["Proposals"]
    P -->|"approves or rejects"| Q
    Q -->|"approved changes"| I
    I <-->|"C6 file"| F["Whole copy"]
```

| Contract | What the application gets |
| --- | --- |
| C1. Description | The versions of the contracts this instance speaks, the permissions that exist and the limits of use. It needs no permission |
| C2. Permission | A way to introduce itself, ask a person for access and give it back |
| C3. Reading | Contents, versions, campaign instances and session state, with the rights and credits of each part |
| C4. Changes | An ordered list of what changed since a point the application remembers |
| C5. Proposals | A way to send changes, follow their fate and withdraw them |
| C6. File | The whole export of a content or a campaign, and its import, with no application and no permission involved |

### Versions of a contract

Instances update on their own schedule, so an application meets old and new
ones. It asks C1 first. A contract has a number that grows only when
something an application relies on changes or goes away. Additions keep the
number, and an application ignores what it does not know.

When a new number arrives, the instance keeps serving the previous one for a
time. It announces the date of the end in C1 and in each answer. P2 sets the
minimum time, before the first public release.

### Permission

An application introduces itself to the instance with its name and its
address. No central registry is involved, and the project approves nobody
(D-039). The name is only what the application says about itself. The page
that asks for permission therefore shows its address too, and warns when the
instance has not seen it before.

The person sees each permission in plain words, and chooses the campaigns or
the contents it covers. They can refuse one and grant another.

| Permission | It allows |
| --- | --- |
| Read the library | Search and read the contents this person can read |
| Read the campaign | The campaign instances of the chosen campaigns |
| Read the session | The session state of the chosen campaigns |
| Propose to the library | Drafts of a new content or of a new version |
| Propose to the campaign | Changes to the campaign instances chosen |
| Propose to the session | Changes to the session state |

An application never has more access than the person who authorised it
(D-037). The application of a player receives what the player could see. A
part that is still secret looks the same as a part that does not exist. When
the person loses access to a campaign, their applications lose it too.

Each authorisation has its own token, valid on that instance only. The
person sees the list of their applications, with the last use of each, and
takes one back alone. The next request with that token is refused. The
administrator of an instance can block an application there, an official
product included.

### Reading and following

Every answer says which version or state it describes, so the application
knows when it is looking at something old. Parts carry their rights and
credits (D-032), and records carry their text beside the data.

C4 is a list that the application reads from the last point it knows. An
entry says what changed and when, by identifier. The content of the change
is read through C3, which checks the permission again. This works for an
instance and an application that are both behind a home network, as long as
the application can reach the instance. When the point is too old, the
instance says so, and the application reads everything again.

### Proposals

A proposal is a set of changes with:

| Field | What it is |
| --- | --- |
| Target | A campaign instance, a session state, or a content to create or update |
| Base | The version or state the application was looking at |
| Changes | The operations of the content model: add, replace, hide or move a part, or set a field of a record |
| Reason | A text for the person who decides |
| Author | The application and the person who authorised it, filled in by the instance |
| Rights | Those of the material it brings, when they differ from the target |
| Key | A value the application chooses, so that sending twice creates one proposal |

```mermaid
stateDiagram-v2
    [*] --> Waiting: sent and valid
    Waiting --> Withdrawn: the application gives up
    Waiting --> Rejected: a person says no
    Waiting --> Applied: a person approves all or some
    Applied --> Undone: a person undoes it
```

1. The instance checks the proposal. One that is malformed, too large or
   outside the permission is refused with a reason, and nobody is bothered.
2. A valid one waits. The campaign stays as it was.
3. A person with the right to change the target sees each change beside the
   current text, with the reason and the author.
4. They approve all of it, some of it or none (D-038). A change that needs
   another one cannot be approved without it, and the page says which.
5. What was approved enters as changes of the campaign, in one step. Each
   one names the application, who authorised it and who approved.
6. The application learns the result by C4. It learns nothing about a part
   it cannot read.

If the same part changed after the base, the proposal shows a clash. Both
texts are kept until the person chooses, as with a new version of a content.

Undoing gives back what was there before the proposal. If someone changed
the same part later, the undo is a clash too.

For the library, approving a proposal makes a draft. Publishing is a
separate act of a holder, because a published version never changes.

For the session, one proposal can hold the result of a whole evening. A
virtual tabletop can send it at the end, and the game master approves once.

### Only a person

Four actions belong to a person in the pages of the instance: editing
directly, giving permission, approving a proposal and publishing. No
application can do them. If one could approve, it would approve itself.

The limit is the same for an official product, so D-006 holds. A phone app
made by the founder, for example, could only propose. Whether that is worth
its price is [for the maker to say](#questions-for-the-maker).

### The record

The instance keeps, for each proposal, who sent it, who decided, what and
when. It keeps the same for each permission given and taken back. People
with the right to change a campaign read the record of that campaign. The
administrator sees which applications exist and how much they use, and sees
no campaign text there.

Reading leaves only the date of the last use and a count per application. A
list of every page read would be personal data that nobody asked for. No
token and no text of a campaign enters the technical logs.

### Files

C6 is the path for a tool that will never speak to an instance. The export
carries versions, changes, state, rights and credits
([AC-14 of the model](content-model.md#acceptance-criteria)). Its form is
public, and has a version number like the other contracts.

A converter for another tool, such as Foundry VTT, reads C3 or C6 and writes
the format of that tool. It is an application, and anyone can write one.

## The use cases, one by one

This is a check on paper. No program ran.

| Use case | Contracts | Permissions | What stays with the person |
| --- | --- | --- | --- |
| U1. Read a library | C1, C2, C3 | Read the library | Giving permission |
| U2. Take it to the virtual tabletop | C3 with permission, or C6 without | Read the library, read the campaign | Giving permission, or exporting the file |
| U3. Send a text written elsewhere | C5, or C6 to import a whole file | Propose to the library | Approving the draft, publishing |
| U4. Show a campaign to players | C3, C4 | Read the campaign, from the account of a player | Revealing each part |
| U5. Follow the session | C3, C4 | Read the session | Giving permission |
| U6. Suggest a change | C3, C5 | Read and propose to the campaign | Approving |
| U7. Bring the session back | C3, C5 | Read and propose to the session | Approving once at the end |

The planned Narrator needs U5 and U6. Both use the same contracts, the same
permissions and the same limits as a script that a player writes. Without
it, every row still works.

U7 has a limit. The points of health in Mythotheca do not follow a fight in
the other tool blow by blow, because each change would wait for approval.
[The alternatives](#questions-for-the-maker) are kept for the maker.

## Acceptance criteria

- AC-1. An application learns, with no permission, which versions of each
  contract an instance speaks.
- AC-2. An application written for a version keeps working when the instance
  adds something to it.
- AC-3. Before a version of a contract stops, its answers carry the date of
  the end.
- AC-4. An application that nobody registered anywhere else can ask a person
  for access on any instance that did not block it.
- AC-5. The page that asks for permission shows the address of the
  application, each permission and the campaigns or contents it covers.
- AC-6. A request outside the permissions given is refused, and changes
  nothing.
- AC-7. An application gets no part that its person could not read. The
  answer for a secret part equals the answer for one that does not exist.
- AC-8. After a person takes a permission back, the next request with its
  token is refused. Their other applications keep working.
- AC-9. A token of one instance is refused by another.
- AC-10. Reading a part gives its rights and credits too.
- AC-11. An application that was off reads C4 from its last point and misses
  no change, or is told that it must read everything again.
- AC-12. A proposal that waits, or was rejected or withdrawn, leaves its
  target equal to what it was.
- AC-13. No request of an application changes a target directly, gives
  permission, approves a proposal or publishes a version.
- AC-14. A person can approve one change of a proposal and reject another.
  The changes approved enter together or not at all.
- AC-15. When the target changed after the base, in the same part, both
  texts are shown and kept until a person chooses.
- AC-16. Undoing an approved proposal gives back the earlier content of each
  part it changed, or shows a clash with a later change.
- AC-17. Sending the same proposal twice with the same key creates one.
- AC-18. A malformed or too large proposal is refused with a reason that
  names the field. It never appears in the list of the person.
- AC-19. The text of a proposal is shown as text. Code inside it never runs
  in the page of whoever approves.
- AC-20. The record of an applied change names the application, who
  authorised it, who approved and when.
- AC-21. An application that sends too much is told to wait, and the
  instance keeps answering the others.
- AC-22. With no application connected, every function of the Core works.
- AC-23. Every request that an official product makes is in the public
  documentation, and gets the same answer when another application makes it
  with the same permissions.

## What the sources show

People build on an interface even when nobody promised it. In June 2020
users of D&D Beyond reported that an address giving a character as data had
stopped answering [S01]. Several used it to take characters to Foundry VTT
and other tools [S02]. In July 2026 a user still described the interface as
not public and without documentation [S03].

For Foundry VTT, a module by a third party connects a world to a relay
server, which offers the interface to outside programs [S04] [S05]. The
pages read describe keys, and mention no approval by a person [S06]. The
users page of Foundry gives roles and levels to people, and does not
mention a program with a permission of its own [S07].

Independent servers can accept applications without a central registry. In
Mastodon, an application registers on each server with a public request
[S08]. Permissions are split by subject, and the documentation asks
developers to request the least [S09]. A server publishes the versions of
its interface for programs to read [S10], and marks what will go away with
a standard header [S11].

The standards for permission cover most of C2:

- An application can register itself. The server must treat its name and
  logo as claims, since an impostor can use those of another [S12].
- A token can be revoked, and the effect is immediate, with a possible delay
  between servers [S13].
- Current practice asks for the least privilege in each token and for
  tokens tied to one server. It forbids giving the password of the person to the
  application [S14].
- A device with no browser can ask for access through another device, and
  needs only to make requests [S15].
- A server can publish where its permission pages are [S16].

Two products show changes that wait for approval. On GitHub, someone with
write access applies suggestions, one or several at once, and the authors
are credited [S17]. The interface of Google Docs lets a program suggest
changes. It also lets a program accept them, with edit access [S18].

GitHub separates two kinds of application as well. One gets the
repositories chosen and precise permissions. The older one follows the
access of the user, with broader permissions [S19].

For the exchange itself, a request can carry the state it was based on. The
server then refuses to overwrite a later change [S20]. There are standard
forms for the date a resource is deprecated [S21], the date it ends [S22]
and an error a program can read [S23]. OpenAPI describes such an interface
in a form that any language can use [S24].

A push from the instance to an address has its own cost. The instance must
sign, repeat failed deliveries, and avoid being used to reach the internal
network of whoever hosts it [S25].

## The choices and their alternatives

| Choice | Alternative | Why this one | What it costs |
| --- | --- | --- | --- |
| An application has at most the access of its person (D-037) | An application with an account of its own, as a GitHub App [S19] | One rule of access to check, and nothing left behind when a person leaves | A tool for the whole table depends on one person's permission |
| Only a person approves, in the instance (D-038) | An application with edit access accepts suggestions, as in Google Docs [S18] | It keeps boundary 4 for every application | An alternative editor for the campaign can only propose |
| Applications register on each instance, without the project (D-039) | A catalogue of approved applications | No central authority (D-011), and nobody waits for the founder | The person judges an unknown application, with the help of the address and the warning |
| The application asks what changed | The instance pushes to an address [S25] | It works behind a home network, and the instance calls nobody | Some delay, and requests that find nothing |
| Six permissions | One per kind of data, as in Mastodon [S09] | A person reads six lines and understands them | Someone who wants to share only the monsters must choose contents one by one |
| One form of proposal for campaign, session and library | A form for each | One page to learn, and one place to review | Publishing takes two steps |

Adding a push, more permissions or direct edits later keeps the contract
number. Taking any of them away would break applications. The sketch starts
with less for that reason.

## What each option of the MVP needs

R-008 compares two options (D-029). This is a deduction from the sketch.

| Contract | Library, preparation and play (D-010) | Content prepared for other tools (D-029) |
| --- | --- | --- |
| C6. File | Needed: the export is part of the hypothesis | Needed: it is the product |
| C1, C2 and C3 | Can wait | Needed only if the other tool reads the instance by itself |
| C4 and C5 | Can wait | Can wait, until the session comes back from the other tool |

Either MVP can start with files alone. The first application that connects
to an instance brings C1 to C3, and the first that suggests something brings
C4 and C5. What cannot wait is already in the content model: identifiers of
parts, changes with an author, and undo.

## Candidates for P2

These are options to evaluate, and none is chosen (D-025).

| Need | Candidate | Risk to check |
| --- | --- | --- |
| Permission and tokens (C2) | OAuth 2.0 with the current practice [S14], registration [S12], revocation [S13] and the flow for devices [S15] | Many optional pieces; a library must cover them |
| Description (C1) | OpenAPI [S24], and the metadata of the permission server [S16] | The page and the program drift apart, unless a check compares them |
| Clashes, dates and errors | The headers and the format of [S20] to [S23] | Few |
| Push, if a use case asks for it | Standard Webhooks [S25] | The instance starts to call addresses that others chose |

## Out of this item

- How two instances exchange content. That is front R-004. An instance is
  not an application, and may need rules of its own.
- The formats of other tools and the converters (R-005).
- Code of third parties that runs inside the instance (R-014).
- A ready library for developers (R-018). Its licence is in D-017.
- Selling content through an application, and access to paid content (R-015).
- Audio, transcription and models (R-020). They stay in the Narrator.
- The numbers: size of a proposal, requests per minute, life of a token,
  time that an old version is kept. P2 sets them.

## How it is checked

On paper, by [the table of use cases](#the-use-cases-one-by-one). Every use
case has contracts, permissions and a person who decides. No row names an
official product as a condition. The product tests each criterion when it
exists, and the documentation of AC-23 is compared with the requests made.

The sketch was not shown to anyone who writes tools for RPGs, or to the
Narrator project.

## Assumptions

- D-037: an application never has more access than the person who
  authorised it, only where that person chose, and it can be taken back at
  any time.
- D-038: only a person, in the instance, gives permission, approves a
  proposal and publishes; approval can be of some of the changes. No
  permission given beforehand replaces the approval.
- D-039: an application asks for access on each instance, with no central
  registry and no approval by the project; the administrator of an instance
  can block it.

## Questions for the maker

None blocks the sketch. One assumption of D-038 has a price the maker may
not want to pay: no application changes anything without approval, even when
the person would allow it beforehand. That costs live tracking of a fight in
a virtual tabletop (U7), and separate editors, such as a phone app. The
maker can replace it with one of two others, and each changes boundary 4:

- Only the session state takes direct changes, with a permission of its own.
  The campaign stays protected, since the session never changes it (D-033).
- The campaign takes them too, with an edit permission. The instance could
  no longer tell the person's hand from a program acting alone.

The sketch keeps the boundary because opening it later breaks no
application, and closing it later would.

## Sources

Opened on 2026-12-30, all through a tool that returns a digest with short
quotes, in some cases from a copy it had stored on an earlier day. No
archived address was recorded.

| Code | Source | Author and date | Kind |
| --- | --- | --- | --- |
| S01 | [Removed (undocumented) API endpoints](https://www.dndbeyond.com/forums/d-d-beyond-general/d-d-beyond-feedback/71065-removed-undocumented-api-endpoints-regarding) | SolFolango, forum of D&D Beyond, 2020-06-10 | User account |
| S02 | [The same thread, page 2](https://www.dndbeyond.com/forums/d-d-beyond-general/d-d-beyond-feedback/71065-removed-undocumented-api-endpoints-regarding?page=2) | Several users, 2020-06-10 | User account |
| S03 | [D&D Beyond API](https://www.dndbeyond.com/forums/d-d-beyond-general/d-d-beyond-feedback/188822-d-d-beyond-api/unread) | wagnarokkr and others, 2024 to 2026-07-02 | User account |
| S04 | [Foundry REST API](https://foundryvtt.com/packages/foundry-rest-api) | Three Hats, no date read | Official primary, of the module |
| S05 | [REST API Relay, introduction](https://robins-foundry-relay.duckdns.org/docs/intro) | The relay project, no date | Official primary, of the relay |
| S06 | [REST API Relay, reference](https://robins-foundry-relay.duckdns.org/docs/api) | The relay project, no date | Official primary, of the relay; the index page only |
| S07 | [Users and permissions](https://foundryvtt.com/article/users/) | Foundry VTT, no date | Official primary |
| S08 | [Apps](https://docs.joinmastodon.org/methods/apps) | Mastodon, no date | Official primary |
| S09 | [OAuth scopes](https://docs.joinmastodon.org/api/oauth-scopes) | Mastodon, no date | Official primary |
| S10 | [Instance](https://docs.joinmastodon.org/entities/Instance/) | Mastodon, no date | Official primary |
| S11 | [Guidelines](https://docs.joinmastodon.org/api/guidelines/) | Mastodon, no date | Official primary |
| S12 | [RFC 7591, client registration](https://www.rfc-editor.org/rfc/rfc7591.html) | J. Richer and others, 2015-07 | Official primary |
| S13 | [RFC 7009, token revocation](https://www.rfc-editor.org/rfc/rfc7009.html) | T. Lodderstedt and others, 2013-08 | Official primary |
| S14 | [RFC 9700, OAuth 2.0 security](https://www.rfc-editor.org/rfc/rfc9700.html) | T. Lodderstedt and others, 2025-01 | Official primary; the end was not read |
| S15 | [RFC 8628, device authorization](https://www.rfc-editor.org/rfc/rfc8628.html) | W. Denniss and others, 2019-08 | Official primary |
| S16 | [RFC 8414, server metadata](https://rfc-editor.org/rfc/rfc8414.html) | M. Jones and others, 2018-06 | Official primary |
| S17 | [Incorporating feedback in your pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/incorporating-feedback-in-your-pull-request) | GitHub, no date | Official primary |
| S18 | [Work with suggestions](https://developers.google.com/docs/api/how-tos/suggestions) | Google, 2026-09-30 | Official primary |
| S19 | [GitHub Apps and OAuth apps](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/differences-between-github-apps-and-oauth-apps) | GitHub, no date | Official primary |
| S20 | [If-Match](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/headers/If-Match) | MDN, 2025-07-04 | Reliable secondary |
| S21 | [RFC 9745, Deprecation header](https://www.rfc-editor.org/rfc/rfc9745.html) | S. Dalal and E. Wilde, 2025-03 | Official primary |
| S22 | [RFC 8594, Sunset header](https://rfc-editor.org/rfc/rfc8594.html) | E. Wilde, 2019-05 | Official primary |
| S23 | [RFC 9457, problem details](https://www.rfc-editor.org/rfc/rfc9457.html) | M. Nottingham and others, 2023-07 | Official primary |
| S24 | [OpenAPI Specification, introduction](https://raw.githubusercontent.com/OAI/OpenAPI-Specification/main/README.md) | OpenAPI Initiative, no date | Official primary; the specification itself was not read |
| S25 | [Standard Webhooks 1.0.0](https://raw.githubusercontent.com/standard-webhooks/standard-webhooks/main/spec/standard-webhooks.md) | Standard Webhooks, no date | Official primary |

## Log

- 2026-12-30. Searches: Mastodon scopes and versions, an outside interface
  for Foundry VTT, an official interface of D&D Beyond, Standard Webhooks,
  GitHub Apps and suggested changes, suggestions in Google Docs, OpenAPI,
  If-Match, and the metadata of a permission server.
- RFC 9110 defines If-Match, and the tool cut the text before that section.
  The page of MDN is cited in its place.
- Gap: no statement by the staff of D&D Beyond was found in the pages read,
  so the reason for the removal is unknown. Only two pages of the first
  thread were opened.
- Gap: the details of the keys of the Foundry relay are on pages that were
  not opened. The product matrix is front R-005.
- Limit: the digest can miss a detail in the sources.
