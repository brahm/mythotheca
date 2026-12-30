# R-003: the content model

A candidate, written on 2026-12-30 for front R-003 of the
[Discovery](../roadmap.md). It chooses no technology (D-025), and nothing
is built from it before the maker chooses the MVP. One chapter and one
monster fit it in two systems, with no exception for either
([the experiment](#the-experiment)). That experiment also corrected five
points of the first draft.

Three kinds of statement stay apart here. [What the sources
show](#what-the-sources-show) holds facts. The model and its criteria are
proposals of this project. [The choices](#the-choices-and-their-alternatives)
name what each proposal costs.

## Goal

One model represents an adventure and a bestiary of two open systems. It
keeps apart the original, the version, the variant, the campaign instance
and the session state ([question 2 of the goals](../goals.md#the-target)).
A game master can change anything for their table, lose nothing when the
author publishes again, and take it all to another place.

## The model

### The layers

```mermaid
flowchart BT
    V["Version: fixed once published"] -->|belongs to| C["Content"]
    X["Variant: a content of its own"] -->|derives from one| V
    I["Campaign instance: one version and the changes of the table"] -->|pins one| V
    S["Session state: what is true now"] -->|runs on| I
```

| Layer | What it holds | Who changes it | When it changes |
| --- | --- | --- | --- |
| Content | An identifier, its holders and the list of its versions | Its holders | When they publish |
| Version | The whole text, data and rights, as published | Nobody | Never |
| Variant | A content with a link to the exact version it came from | Whoever made the variant | As any content |
| Campaign instance | The version in use and the changes this campaign made | The people of the campaign with that permission | While preparing and between sessions |
| Session state | Current values, and what the players already know | Whoever runs the session | During play |

A lower layer never writes to a higher one. Losing a point of health in
play leaves the campaign as it was, and a change in the campaign leaves
the published version as it was.

### Content and its parts

An adventure, a bestiary, a single monster and a set of rules are all
contents. A content is a tree of parts. Each part has:

| Field | What it is |
| --- | --- |
| Identifier | Unique in the content, and the same in every later version |
| Kind | Section, text, record, schema, table, image or reference |
| Title and text | What a person reads |
| Audience | Everyone, or only the game master until it is revealed. A part without its own follows what contains it, and each part can be revealed alone |
| Rights | Only where they differ from those of the content |
| Parts | The parts inside it, in order |

A chapter is a section with text, records and references inside. The
identifier of the part is what lets a link, a change of the campaign and a
comparison of versions point to the same paragraph.

### Records and systems

A record is a part with data a program can read, such as a monster. It has
three things beyond the fields of a part: the system it belongs to, the
version of that system's schema, and the data.

A system is a content too. It publishes the schemas of its records: the
names, the types and the labels of the fields, and which ones the session
tracks. The Core reads the schema and knows
nothing of armour, levels or health. A field that only one system has
lives in the schema of that system.

Every record also carries its text, which the reader always sees, beside
the fields. The text can quote a field by its path, as in "a DC {dc}
check". When a campaign changes the field, the sentence changes with it.
An instance without the schema shows the text and keeps the data untouched.

### References

A reference names a content, a version and, when needed, a part. It also
keeps a label. When the target is missing, the reader sees the label and
what is missing, and the reference stays.

A campaign that has its own instance of the target sees that one. The wolf
of the chapter is then the wolf the game master changed.

### Identifiers

- A content gets a UUID when it is created, on any device and with no
  connection. The identifier says nothing about its author, its title or
  its instance.
- A version is the identifier of the content, a number that grows by one,
  and a digest of what was published. Two copies with the same digest are
  the same version. The name an author gives it, such as "second
  printing", is a label.
- The address where an instance serves a content is not its identifier. It
  can change or vanish with the instance. Front R-004 decides the form of
  the address.

### Variants

A translation, an adaptation and a conversion to another system or edition
are variants. Each says which kind it is and which version it came from,
and it is stored whole. A part that comes from the original keeps a link
to the original part, so a translator sees what changed since.

A chapter for two systems is therefore two contents: the original and its
conversion.

### The campaign instance

A campaign has one instance for each content it changes, such as the
adventure and the bestiary. Each stores the version it uses and a list of
changes. A change adds, replaces, hides or moves one part, or sets one
field of a record. It says who made it and when, and it can be undone.

When a newer version exists, the game master sees what it changes and what
clashes with their own changes. They accept it or stay where they are. The
two edits of a clash are kept until a person chooses.

A change that comes from another program is a proposal until someone with
permission accepts it ([boundary 4](../architecture.md#the-boundaries)).

### The session state

One monster of the chapter can appear three times in a fight. Each
appearance is an occurrence, with its own current values. It can also fix
any other field for itself. In Basic Roleplaying the wolf is published as
dice and averages, and each wolf at the table is rolled. The state holds
the occurrences, the tracked fields, the order of turns and what was
revealed to whom.

The state stays until a person clears it, so a session can stop halfway.
What should last, such as the death of an innkeeper, enters the campaign
by an action of the game master.

### Provenance and rights

Each version says who made it and in which role, when, from which versions
it derives, under which licence, and the notice that licence requires. An
author may use a pseudonym. Rights go down the tree: a part without its
own follows the part that contains it.

A variant repeats the credits of what it came from. The reader sees them
in the content, and the export carries them.

### Without a connection

Reading, editing, running a session and exporting need no connection for
what the device or the instance already holds. Fetching a content for the
first time, and learning that a new version exists, need the other
instance. A campaign keeps a copy of each version it uses, so the closing
of the author's instance takes nothing from the table.

## Acceptance criteria

- AC-1. A published version never changes. A correction creates the next
  version, and the earlier one still opens.
- AC-2. A part that exists in two versions has the same identifier in both.
- AC-3. Someone who reads a variant can reach the exact version it came
  from, its kind and its credits.
- AC-4. Publishing a new version changes no campaign. The campaign takes
  it when a person accepts it.
- AC-5. When a new version and a campaign changed the same part, both edits
  are kept until a person chooses.
- AC-6. Undoing every change of a campaign instance gives back the version
  it uses, equal by digest.
- AC-7. Changing the session state changes neither the campaign instance
  nor the version.
- AC-8. Two occurrences of one monster hold different current values.
- AC-9. No field of the Core is named after a concept of one system. Adding
  a system adds a content and changes nothing in the Core.
- AC-10. A record whose schema is missing shows its text, and an export
  gives its data back unchanged.
- AC-11. Data that breaks the schema gives a warning that names the field.
  The person can still save it.
- AC-12. A reference to a missing content or part shows its label and what
  is missing. The rest of the page opens.
- AC-13. A content can hold parts under different rights, and each part
  shows its own licence and credits.
- AC-14. The export of a campaign holds the versions, the changes, the
  state and the credits. Importing it into an empty instance gives the same
  campaign.
- AC-15. A part for the game master never reaches a player before it is
  revealed, in the page, the search or the player's export.
- AC-16. A field that the campaign changed shows its new value in the text
  of the record too, with or without the schema.
- AC-17. An imported file is untrusted. One that is malformed or too large
  is refused with a reason, and leaves no half-imported content.

## What the sources show

The two reference systems describe the same animal with different ideas.
The wolf of the SRD 5.1 has an armour class, six abilities with modifiers
and a challenge rating [S01]. The wolf of Basic Roleplaying has five
characteristics given as dice, armour as points, and a percentage for each
skill and attack [S02]. A list of common fields would leave most of each
out.

Foundry VTT already separates the two. The type of a document is common,
and what belongs to a rules system sits under one `system` field that the
system declares and validates [S03].

It also has a neighbour of the campaign instance. A token keeps only its
differences from its base actor, and what the token did not change follows
the actor [S04]. An import from a compendium is different: it makes a copy
with a new identifier [S05], and a field records where the copy came from
[S06].

A standard way to describe changes, JSON Merge Patch, replaces a whole list
to change one item of it, and uses null to remove a field [S07]. Changes to
the actions of a monster would then overwrite each other.

Libraries draw another line. In the IFLA model a translation is an
expression of the same work, while an adaptation is usually a new work.
The model says it takes no position on where the line falls [S08].
Schema.org has a property that points from a translation to the work it
translates [S09]. The W3C model of provenance has derivation, revision and
attribution as separate relations [S10].

A UUID needs no central registration [S11].

The licences were read in full, and ask for more than a name at the end:

- The SRD 5.1 is under CC BY 4.0 and gives the text of the attribution that
  a work using it must carry [S12].
- The ORC licence asks for its own notice, the credit of each licensor
  upstream, and a notice of what is reserved. Adaptations of the licensed
  material go out on the same terms [S13].
- The publisher of ORC explains that the contents of a stat block are
  licensed, while proper nouns, world lore and story arcs are normally
  reserved. Material under CC BY may enter an ORC product. ORC material may
  not go out under CC BY [S14].

So one chapter can hold parts under different rights. This reading is not
legal advice. Front R-006 [checked both
licences](../research/licensing.md#the-licences-of-the-reference-systems) (D-012).

## The choices and their alternatives

| Choice | Alternative | Why this one | What it costs |
| --- | --- | --- | --- |
| A translation is a content of its own (D-030) | One content with many languages, close to the model of libraries [S08] | Each translation has its own author, versions and licence, and the glossary already calls it a variant | A search must group the variants of one original |
| A variant is stored whole (D-030) | Store only the differences | It opens when the original is gone | More space, and the comparison is computed |
| A chapter for two systems is two contents (D-030) | One chapter with a block per system | It needs no new mechanism, and keeps the terms of ORC and CC BY apart | A correction of the story is made twice |
| The campaign stays on its version (D-031) | What was not changed follows the original, as in a Foundry token [S04] | Nothing changes under a game master in the middle of a campaign | Someone must accept each update |
| Changes point to parts by identifier (D-031) | JSON Merge Patch [S07] | Two changes to one list do not erase each other | Every item of a list needs an identifier |
| Rights per part (D-032) | One licence per content | An ORC work mixes licensed and reserved material [S14] | More to fill in; the default covers most cases |
| The session changes the campaign only by an action (D-033) | Save everything at the end | A mistake during play stays out of the campaign | One more step after the session |

## What each option of the MVP needs

R-008 compares two options (D-029). This is a deduction from the model.

| Layer | Library, preparation and play (D-010) | Content prepared for other tools (D-029) |
| --- | --- | --- |
| Content, version, rights | Needed | Needed |
| Variant | Needed | Needed: the adapted monster is the common case |
| Campaign instance | Needed | Needed, to keep the changes before the export |
| Session state | Needed | Lives in the other tool |
| Schema of a system | To show and to track | To show, and to translate each field to the other tool |

The first four rows are almost the same work for both. The second option
trades the session state for one translation per system and per tool, which
must follow the changes of that tool.

## Out of this item

- Maps, tokens and fog of war (R-013), and the automation of rules
  (R-014). Tracked fields and image parts leave room for both.
- The creation of characters (R-017). A character sheet can be a record.
- How instances exchange content, and what happens when an author withdraws
  a version that others hold (R-004, R-006).
- The import and export formats of other tools (R-005).
- Two people or devices that edit the same campaign with no connection.
  AC-5 gives the rule, both edits are kept, and P2 chooses the mechanism.
- The file format, the database and the language of the schemas (P2).

## How it is checked

By [the experiment](#the-experiment) for AC-1 to AC-14 and AC-16. It checks
the page of AC-15 only: the search and the player's export need a program,
and so does AC-17. The product tests each criterion again when it exists.

### The experiment

The maker approved it on 2026-12-30 (D-034). It is on the branch
[`prototype/content-model`](https://github.com/brahm/mythotheca/tree/prototype/content-model/prototype/content-model)
and never enters `main` (D-007). It has a short chapter of our own, its
conversion, and the wolf of each system. One script runs the same steps on
both: a new version, a campaign with six changes, a fight with three wolves
and an export.

Every criterion it covers passes on both. AC-3 applies only to the
conversion, since the original derives from nothing. Nine breaks made on
purpose in the code of the model were all caught.

No system needed an exception. The model has no word of either one, and
the differences are in the schemas. The first draft did need corrections,
and each serves both systems:

| What the draft missed | What changed |
| --- | --- |
| A schema had no place in the tree | It is a kind of part |
| The text of a record vanished when its fields were shown, and with it a piece of the story | The text is always shown |
| A changed field left the old number in the text | The text quotes the field |
| Changing the wolf meant changing another content | A campaign has one instance per content, and references follow it |
| An animal rolled at the table had nowhere to keep its values | An occurrence can fix any field |

What it does not show:

- It is one short chapter and one simple monster. A spell list, a class or
  a long table can still bring surprises.
- "Three wolves" is only text, so a person creates the three occurrences.
- An original and its conversion repeat the whole story. The parts keep the
  link, and nothing carries a correction from one to the other.
- The changes are applied in order on a small file. Size and speed were not
  measured.

## Assumptions

The maker confirmed the four on 2026-12-30.

- D-030: a variant is a content of its own, stored whole.
- D-031: a campaign stays on its version until a person accepts a newer one.
- D-032: rights are kept per part, with the content as the default.
- D-033: the session changes the campaign only by an action of a person.

## Questions for the maker

None. The maker approved the model on 2026-12-30 (D-019). It stays a
candidate until the choice of the MVP.

## Sources

Opened on 2026-12-30. S01, S02 and S12 to S14 were read in the original
file: the licences whole, the rules only in the pages named. The others were
read through a tool that returns a digest with short quotes. No archived
address was recorded.

| Code | Source | Author and date | Kind |
| --- | --- | --- | --- |
| S01 | [SRD 5.1](https://media.dndbeyond.com/compendium-images/srd/5.1/SRD_CC_v5.1.pdf), page 393 | Wizards of the Coast, no date read | Official primary |
| S02 | [Basic Roleplaying, ORC content document](https://www.chaosium.com/content/orclicense/BasicRoleplaying-ORC-Content-Document.pdf), pages 263 to 265 | Chaosium, no date read | Official primary |
| S03 | [System data models](https://foundryvtt.com/article/system-data-models) | Foundry VTT, no date | Official primary |
| S04 | [Actor delta](https://foundryvtt.com/article/v11-actor-delta/) | Foundry VTT, no date | Official primary |
| S05 | [Compendium packs](https://foundryvtt.com/article/compendium/) | Foundry VTT, no date | Official primary |
| S06 | [DocumentStats, API version 14](https://foundryvtt.com/api/v14/interfaces/foundry.data.types.DocumentStats.html) | Foundry VTT, no date | Official primary |
| S07 | [RFC 7396, JSON Merge Patch](https://www.rfc-editor.org/rfc/rfc7396.html) | P. Hoffman and J. Snell, 2014-10 | Official primary |
| S08 | [IFLA Library Reference Model](https://repositorio.iaen.edu.ec/bitstream/24000/5926/1/IFLA%20Library%20Reference%20Model.pdf) | P. Riva, P. Le Bœuf and M. Žumer, 2017-03 | Official primary, by a copy; a version before the final one |
| S09 | [translationOfWork](https://schema.org/translationOfWork) | Schema.org, no date | Official primary |
| S10 | [PROV-DM](https://www.w3.org/TR/prov-dm/) | W3C, 2013-04-30 | Official primary; read up to the start of section 5.5 |
| S11 | [RFC 9562, UUIDs](https://www.rfc-editor.org/rfc/rfc9562.html) | K. Davis, B. Peabody and P. Leach, 2024-05 | Official primary; the end was not read |
| S12 | [SRD 5.1](https://media.dndbeyond.com/compendium-images/srd/5.1/SRD_CC_v5.1.pdf), page 1 | Wizards of the Coast, no date read | Official primary |
| S13 | [ORC License](https://www.chaosium.com/content/orclicense/ORC_License_FINAL.pdf) | Azora Law, as published by Chaosium, no date | Official primary, by a copy marked interim |
| S14 | [ORC answers and explanations](https://www.chaosium.com/content/orclicense/ORC_AxE_FINAL.pdf) | Azora Law, as published by Chaosium, no date | Official primary, by a copy |
| S15 | [ORC License, final](https://azoralaw.com/wp-content/uploads/2023/09/ORC-License.FINAL_.pdf) | Azora Law, 2023-09 by its address | Official primary; the notice and the definitions, by a digest |
| S16 | [The final ORC license is here](https://www.enworld.org/threads/the-final-open-rpg-creator-orc-license-is-here.698527/) | EN World, 2023-06-30 | Reliable secondary |
| S17 | [Various licenses and comments about them](https://www.gnu.org/licenses/license-list.html) | Free Software Foundation, no date | Official primary; the entries on Creative Commons |
| S18 | [17 U.S.C. 107](https://uscode.house.gov/us/usc/t17/s107/) | United States Code, no date read | Official primary |
| S19 | [Fair Use Index](https://www.copyright.gov/fair-use/index.html) | U.S. Copyright Office, no date | Official primary |
| S20 | [Law 9.610 of 1998](https://planalto.gov.br/ccivil_03/leis/l9610.htm), articles 8, 46 and 47 | Presidency of Brazil, 1998-02-19 | Official primary |
| S21 | [Games](https://www.copyright.gov/register/tx-games.html) | U.S. Copyright Office, no date | Official primary |
| S22 | [CC BY 4.0, legal code](https://creativecommons.org/licenses/by/4.0/legalcode) | Creative Commons, no date read | Official primary; sections 1 and 2 |

## Log

- 2026-12-30. Searches: the attribution of the SRD 5.1, the ORC document of
  Basic Roleplaying, the ORC licence, Foundry's actor delta and document
  source, the IFLA model, PROV-DM, JSON Merge Patch, UUID version 7 and
  Schema.org translations.
- The maker allowed the two sites of the publishers in the agent's
  environment on 2026-12-30, and the four files were downloaded. They are
  not in the repository (D-014).
- The copy of the ORC licence behind S13 is marked interim, with no
  registration number. The final text [S15] has TX 9-307-067. The
  announcement of 2023-06-30 says that only the number would be added
  [S16]. The two texts were not compared word by word.
- May a story under a copyleft licence stand beside rules under other
  terms? Beside CC BY 4.0, yes: the Free Software Foundation finds it
  compatible with the GPL [S17], and this page extends that to the AGPL.
  Beside ORC there is a risk. Section 5c of the AGPL asks for the whole work
  under the AGPL, and section II.b of the ORC licence allows no other terms
  on the rules [S13]. ORC lets the story keep terms of its own, so the
  example stories of the project are under CC BY 4.0 (D-035).
- The maker asked to consider fair use where it applies (D-036). In the
  United States a court weighs it case by case, by four factors, and no
  fixed amount is safe [S18] [S19]. Brazil has a list instead: quoting for
  study or criticism with the source named, and small excerpts under
  conditions [S20]. It also leaves the rules of games as such out of
  protection, and the United States does the same with the method of a game
  [S20] [S21].
- So it covers a short quote in a study, a review or a page like this one.
  This page does not rest on it to copy whole stat blocks, or to let an
  adventure ignore the terms of its parts. An instance in another country
  answers to another law. The three licences leave such rights as they are:
  section 2 of the AGPL, V.b of ORC [S13] and 2(a)(2) of CC BY 4.0 [S22].
- For the lawyer (R-006): are the story and the stat blocks of an adventure
  one work, or separate works side by side? How far does fair use, or the
  Brazilian list, reach for an instance open to every country? This page gives no legal advice.
- Limit: the digest can miss a detail in the sources read that way.
