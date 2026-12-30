# Licences, trademark and governance

Front R-006 of the [inventory](../inventory/README.md), written on
2026-12-30 by [the rules of research](README.md#the-rules-of-research).
It answers question 5 of the [goals](../goals.md#the-target): what needs a
lawyer before the first public release.

This page is not legal advice. It prepares the talk with a lawyer and
answers none of the questions in the lawyer's place.

## The answer in short

1. Twenty questions go to a lawyer. Seven of them should be answered before
   the first public instance ([the list](#questions-for-a-lawyer)).
2. Both reference systems can be used, on the terms of their licences. The
   licences cover the rules and leave out the brands
   ([the check](#the-licences-of-the-reference-systems)).
3. For contributions, this page recommends the DCO. The choice is the
   maker's, since it closes the door to selling the Core under other terms
   ([DCO or CLA](#dco-or-cla)).
4. The three auxiliary licences of D-017 hold, with one gap: CC0 gives no
   patent licence ([the check](#the-auxiliary-licences)).
5. Nobody else uses or asked for the name Mythotheca, on the web and in the
   Brazilian register. That register has close names in the same classes,
   such as Mythoverse and Mythos, so the name is not cleared
   ([the search](#the-name)).
6. The code of conduct and the rules of moderation have a
   [draft](#draft-code-of-conduct).

## How to read this page

"What the sources say" holds facts, with codes such as [S04] that point to
the [catalogue](#catalogue-of-sources). "Deduction" marks what this page
concludes from them. "Proposal" marks what the maker may accept or refuse.

## The licences of the reference systems

D-012 asked for this check. The SRD 5.1 file, the interim ORC text and its
explanations were read in the original. The rest was read through a digest.

| Point | SRD 5.1, CC BY 4.0 | Basic Roleplaying, ORC |
| --- | --- | --- |
| What is licensed | The whole document [S01] | The rules, stat blocks and methods of play. Names, settings, plots and art stay reserved unless the publisher says otherwise [S03] |
| May it be sold, translated, changed | Yes, saying what was changed [S02] | Yes, for the licensed part. A translation credits the original and the translator [S04] |
| Terms on what you make | Your own, if they do not stop others from meeting CC BY [S02] | The new rules you add go out under ORC. Your story and names stay yours [S03] |
| What to write | The exact attribution of page 1, and no other attribution to Wizards [S01] | Four notices: the licence, the credits, what is reserved, and what you chose to open [S03] |
| Technical locks | Forbidden when they restrict what the licence allows [S02] | The same [S03] |
| Can it be taken back | The licence ends for whoever breaks it, and returns if they correct it within 30 days of finding out [S02] | It cannot be revoked. For whoever breaks it, the same, with 60 days [S03] |
| The brand | Not licensed [S02]. "Compatible with fifth edition" and "5E compatible" are allowed [S01] | Not licensed [S03]. "Basic Roleplaying" is a trademark of Chaosium [S05] |

Three details matter to the product:

- Chaosium has two sets of terms. An older page of its site still carries
  the BRP Open Game License of its own, which forbids some content and
  requires a logo [S06]. The document this project uses is the ORC one of
  2023 [S05]. Mixing the two would bring in the older limits.
- Wizards also offers the SRD 5.2.1 under CC BY 4.0, and keeps the 5.1
  available [S07]. The project tests with the 5.1 (D-012).
- The ORC text read whole is the interim copy. The final one has the
  number TX 9-307-067 [S08], and its digest shows the same five articles.
  The two were not compared word by word.

### What this asks of the product

These are proposals for P2, deduced from the table.

- The notices of a content travel with it: on the screen, in the export and
  between instances. D-032 already keeps rights per part.
- A part under ORC needs fields for the four notices, and a part under CC BY
  a field for what was changed.
- No lock on content under either licence. An instance may limit who enters,
  and whoever receives the content must be able to use it as the licence says.
- No logo of a publisher in the product. The name of a system appears only
  to say what a content works with.

## The auxiliary licences

D-017 named three candidates. The code of the Core stays AGPL-3.0-or-later
(D-004).

| Part | Candidate | What the sources say | Proposal |
| --- | --- | --- | --- |
| SDK | Apache-2.0 | Compatible with version 3 of the GPL, by the Free Software Foundation [S09]. It includes a patent licence and gives no right to the brand ([sections 3 and 6](../../LICENSES/Apache-2.0.txt)) | Confirm. A closed program can use the SDK, which principle 11 and D-006 need |
| Federation specification | CC0-1.0 | It leaves patents and trademarks out [S10]. The Fediverse Enhancement Proposals use it, and an open discussion of 2026 asks for a patent promise there [S11] | Confirm for the text, and add a short patent promise written by the lawyer before others contribute to it |
| Documentation | CC-BY-SA-4.0 | Its text may enter a work under GPL version 3, and the reverse is not allowed [S09] [S12]. The passages read do not speak of the AGPL | Confirm, with the code samples of the documentation under Apache-2.0, so that anyone can copy them |

Alternatives considered:

- For the specification, the Community Specification License 1.0 has a
  patent licence, and asks for a scope file, notices and a window of 45 days
  to exclude patents [S13]. It suits a working group, and is heavy for one
  person.
- For the documentation, CC BY 4.0 is simpler and equals the licence of the
  example stories (D-035). It lets someone publish a closed manual based on
  this one.
- Leaving all of it under the AGPL costs nothing now. An SDK under the AGPL
  would push away the programs that D-006 wants to welcome.

If confirmed, the change of the documentation in `REUSE.toml` is simple
while the maker holds all the rights. Each outside contribution makes a
later change harder.

## DCO or CLA

Today no outside contribution is accepted (D-021).

### What the sources say

- The Developer Certificate of Origin (DCO) is a short statement. The
  person signs each commit and certifies the right to send the work under
  the licence of the file [S14]. It grants no licence by itself [S15].
- A Contributor License Agreement (CLA) is a contract that grants rights
  to the project. The one of Apache has a copyright and a patent licence
  [S15].
- A CLA may let the project publish the contribution under other terms,
  even closed ones [S16]. The Harmony model lists five choices, from "the
  original licenses" to "any license", with a promise to keep the original
  one too [S17].
- The Software Freedom Conservancy calls the CLA unnecessary when a project
  only needs the contribution under its own licence. It counts the cost of
  keeping records and the friction for who contributes [S18]. Karl Fogel
  prefers a CLA in simple form as the best balance of safety and ease [S16].
- ownCloud, whose community edition uses the AGPL, dropped its CLA in 2026.
  The CLA existed to sell the same code under closed terms, and made
  contributors uncomfortable [S19]. Forgejo asks for the DCO [S20].
- In Brazil, a total and definitive transfer of copyright needs a written
  contract [S21]. The author of a program keeps the right to be named, and
  to oppose changes that harm their honour [S22].

### The options

| | DCO | CLA with a promise | CLA with free choice |
| --- | --- | --- | --- |
| What it is | Each commit is signed, under the licence of the file | A contract: the project may change to another free licence | A contract: the project may use any licence, closed ones included |
| Change the licence later | Only with the agreement of each author, or by "or later" | Yes, among free licences | Yes |
| Use contributions in a closed Narrator | No | No | Yes |
| Work for who contributes | One option in the commit command | Read and accept a contract | The same, with more to distrust |
| Work for the maker | An automatic check | Lawyer, records and an automatic check | The same |
| Fit with the principles | Free forever (1) is protected by the many holders | Depends on the promise | Strains 1 and 11 |

### Proposal

Take the DCO. The Narrator uses only the public interfaces that everyone
has (D-005, D-006), so it does not need the code of others under closed
terms. The "or later" of the licence keeps the door open to a new version
of the AGPL.

What it costs: the founder gives up selling the Core under a commercial
licence once others have contributed. If that is a plan, the choice is a
CLA, and it has to come before the first contribution.

The holder in the headers can stay "Mythotheca contributors" (D-020). With
the DCO each person keeps their rights, and that name says so. The founder
stays in [AUTHORS.md](../../AUTHORS.md). If the maker chooses a CLA, the
question of the holder goes back to the lawyer (Q8).

## The name

### What was searched

This is a first look, and a search by a professional still has to follow.

| Where | Result |
| --- | --- |
| Web: "Mythotheca" | Only this project |
| Web: "Mythoteca", "Mitoteca", "Mythothek", "Mythothèque", "Mythoteka", "Mitoteka", "Μυθοθήκη" | No product with these names in the results |
| Web: the name with `.com`, `.org` and `.net` | No site in the results. Nobody checked whether the domains are registered |
| INPI (Brazil), option "Radical", all classes: MYTHOTHECA, MYTHOTECA, MITOTECA, MYTHOTEC, MITOTEC | No request and no registration [S45] |
| INPI, the same option: MYTHO in classes 9, 41 and 42 | 14, 14 and 6 cases, many of them closed [S45] |
| INPI, the same option: MITO in classes 9, 41 and 42 | 73, 118 and 46 cases, most of them far from games. In class 41 only the first 100 were read [S45] |
| Register of USPTO (United States) | Not searched: its page asks for a check against automated visits. The names below come from copies of the register |
| Registers of EUIPO (Europe) and WIPO | Not searched |

### Names that are near

| Name | What the source shows | Why it matters |
| --- | --- | --- |
| Mythweaver | Request of 2023-10-09 in the United States, class 9, for software with AI for game masters [S23] | The same public, and the same beginning |
| Mythwright | International registration 1837342 of 2024-10-10, classes 9, 41 and 42, for games, publications and online communities [S24] | The same three classes |
| Mythos | Registered in the United States in 2012, class 9, for game software. The page shows no renewal after 2021 [S25] | The root of the name. Its present state is unknown |
| Mythic Archive | A tool on Steam since 2021 that prepares and stores content for tabletop RPGs [S26] | Close in meaning: an archive of myths, for the same use |
| Mythoverse | In force in Brazil, class 41, for a website where people create and show fantasy characters and art [S46] | "Mytho" and an ending, for a service close to this one |
| Mythos RP | Requested in Brazil on 2026-10-26, class 41, for online games. RP stands for roleplay. Others can still oppose it [S47] | The same public |
| Mythos and Claude Mythos | Requested in Brazil on 2026-03-27 by Anthropic, classes 9 and 42, for software with AI. Waiting for the exam [S48] | The same classes and a large company |
| Mythos Media | Requested in Brazil on 2026-12-02, classes 9 and 41 [S45] | The same classes |
| Mythica | Requested in 2004, abandoned in 2008 [S27] | No obstacle by itself |

Deduction: many names in games begin with "Myth", so that beginning alone
hardly sets one apart. "Theca" is what makes this one different. The
nearest in use and meaning are Mythweaver and Mythic Archive, and in Brazil
Mythoverse and Mythos RP. The examiner looks for close names in the class
requested [S28], so class 41 looks like the harder one.

This page was written by Claude, a model made by Anthropic, which is the
holder of one of the requests above. The lawyer should weigh it anew.

### What the registration asks for

- INPI compares marks by sound, spelling and meaning [S28]. A term that only
  suggests what the product is may be registered. One that describes it
  may not [S28].
- INPI advises searching the core of the name with the option "Radical"
  [S29], which is how the search above was made.
- The classes that fit are 9 (programs), 41 (publishing and online games)
  and 42 (software as a service) [S30].
- The request costs R$ 880 per class with a ready-made description. It
  costs R$ 440 for a person, a small company or a non-profit that meets the
  conditions of the table [S31]. Three classes at the lower price are
  R$ 1,320. The layout of the table was hard to read, so check the price
  before paying.
- The exam takes about 12 to 13 months, and the registration lasts ten
  years [S29].

### Proposal

1. Take the list above to a lawyer (Q15), and search the register of the
   United States by hand, before spending anything on the brand.
2. Ask for the registration in Brazil, in the maker's name, before the first
   public release. It costs money, so it waits for the maker's yes.
3. Look at other countries when there are users there.
4. Publish a page on the use of the name with the first release. The AGPL
   covers the code and allows a notice that it grants no trademark
   ([section 7e](../../LICENSES/AGPL-3.0-or-later.txt)).

The page on the name could follow what others do:

| Use | Mastodon [S32] | The model for free projects [S33] | Proposal |
| --- | --- | --- | --- |
| Say "works with" or "based on" | Free | Free | Free |
| Distribute the program unchanged, with the name | Free, small changes included | Free | Free, small changes included |
| Publish a changed version | Own name; may say where it came from | Own name when the change is large; no logo | Own name; may say where it came from |
| Use the name in the name of an instance | With permission | No | Free in "an instance of Mythotheca"; with permission inside a brand |
| Use the name in a domain | Not in the main part | No | Not in the main part |

## Draft: code of conduct

Proposal: adopt the Contributor Covenant 3.0 for the spaces of the project
(repository, issues, chat). Its text describes the behaviour expected, the
behaviour refused, a private report and four steps of answer [S34]. It is
under CC BY-SA 4.0 and asks for its attribution [S35]. Its authors invite
each community to adapt the part on repairing harm [S36].

It enters as `CODE_OF_CONDUCT.md`, with its entry in `REUSE.toml`, together
with the opening to contributions. What the project fills in:

| Field | Draft |
| --- | --- |
| Where to report | An address read only by who moderates. The maker creates it before the opening |
| Who answers | The maker, while alone. A report about the maker needs a second person, named before the opening |
| Time to answer | A first answer within seven days |
| Steps | A warning, limits for a time, suspension for a time, removal |
| Appeal | One request, read by someone who did not decide, when there is a second person |
| Record | What happened, what was decided and why, kept private and only as long as needed |

## Draft: moderation of instances

Each instance decides its rules (principle 8). The project offers tools and
a model text, and moderates only its own spaces and its own instance. No
central list can switch an instance off (D-011).

### What the sources say

- In Brazil the Supreme Court changed the rule for services that show the
  content of others, in June 2025, with adjustments on 2026-06-17. A notice
  can now make the service liable if it does not act, unless there is
  reasonable doubt about whether the content is unlawful [S37]. Offences
  against honour still depend on a court order [S37].
- Services that do not interfere with the flow of information stay under
  the older rule [S37] [S38]. No threshold of size entered the text [S39].
- For copyright, the internet law of Brazil sends the matter to the
  copyright law [S40].
- Law 15.211, on children and adolescents online, is in force since
  2026-03-17. It reaches services likely to be used by them. It asks for
  accounts up to 16 linked to a guardian, and for removal after a notice.
  Several duties vary with the size of the service and its control over
  the content [S41].
- An organised company that offers an application keeps the records of
  access for six months [S40].
- In Europe, an instance counts as a hosting service or an online
  platform. Small and micro companies are free of some duties [S42].
- In the United States, the protection against copyright claims requires
  an agent registered with the Copyright Office. It costs US$ 6 and lasts
  three years [S43].

### Draft of the model text

An instance copies this text and changes what it wants.

1. You keep the rights over what you publish, and you choose its licence.
2. Publish only what you made, or what its licence lets you publish. Keep
   the credits.
3. Not accepted: sexual content with minors, threats, harassment, incitement
   to violence or hate, private data of others, and content you have no
   right to publish.
4. Fiction may show violence and dark subjects. Mark such content, so that
   each person chooses.
5. Anyone can report a content. The report says where it is, what is wrong
   and how to reach who reports.
6. Who moderates looks at the report, decides and writes the reason. The
   author hears of the decision and can ask for a review.
7. When there is danger to a person, or sexual content with a minor, the
   content leaves first and the review comes after.
8. Removing a content from public view does not erase the author's copy. The
   author can export it, unless the law forbids it.
9. The instance may stop exchanging content with another one, and says so in
   public with the reason.

### What this asks of the product

Proposals for P2 and for R-004:

- A report button, a queue for who moderates, a record of each decision and
  a notice to the author.
- Hiding a content without deleting it, and a mark for sensitive subjects.
- Blocking another instance, and telling the others when a content was
  withdrawn. A copy already sent may stay where it is.
- A page per instance with who answers for it, the contact and the rules.
- A decision on the minimum age. The simplest first instance is by
  invitation and for adults, as the interviews were (D-027).

## Questions for a lawyer

The seven marked "Before" should be answered before the first public
instance or release. None is answered here.

### Licences of the code and contributions

| | Question | When |
| --- | --- | --- |
| Q1 | The Narrator is closed and talks to the Core only by public interfaces, on another server. Is it an independent work under the AGPL? The Free Software Foundation says that the form of the exchange and how close it is both count, and that a judge decides [S44] | Before |
| Q2 | Does that change if both are sold together, installed on one machine, or share the SDK? | Later |
| Q3 | Is an extension that runs inside the Core a derived work? Would an exception under section 7 of the AGPL be wise? | Before extensions exist |
| Q4 | Is the DCO enough in Brazil, or does the law ask for a written licence from each contributor? | Before |
| Q5 | Most of the code and text here is written with AI, under the direction of the maker. Who holds the rights, what do the headers have to say, and can the AGPL be enforced over it? | Before |
| Q6 | Which text gives a simple patent promise for a specification under CC0? | Later |
| Q7 | Who may act against someone who breaks the licence, when the holders are many? | Later |
| Q8 | Who should hold the copyright and the brand: the founder, a company or a foundation? What if the founder leaves? | Later |

### Content

| | Question | When |
| --- | --- | --- |
| Q9 | Are the story and the stat blocks of an adventure one work, or separate works side by side? ([the log of the model](../specs/content-model.md#log)) | Before |
| Q10 | An instance has content of many systems. ORC speaks of the portion of a website related to each game [S03]. Does it reach only that portion? | Later |
| Q11 | How far do fair use and the list of the Brazilian law reach for an instance open to every country (D-036)? | Later |
| Q12 | A fan translates a book and shares it in a community. The Brazilian law asks for the author's permission to translate [S21]. What must the instance do before and after a notice? | Before |
| Q13 | May an instance keep and export a book the user bought, for that user alone? ([lessons of Trapdoor](trapdoor.md#questions-this-opens)) | Later |
| Q14 | When an author withdraws a content or changes its licence, what must the instances that hold a copy do? | Before federation |

### The name

| | Question | When |
| --- | --- | --- |
| Q15 | Is Mythotheca free to use and register, given Mythoverse, Mythos RP, the requests for Mythos, Mythweaver and Mythic Archive? In which classes? | Before |
| Q16 | How can the product say that it works with a system, without the brand of its publisher causing trouble in Brazil? | Later |

### Who runs an instance

| | Question | When |
| --- | --- | --- |
| Q17 | Which duties fall on a person who runs a small instance for free: notices, records of access, data protection and a representative? | Before |
| Q18 | When does Law 15.211 reach an instance? Is "adults only" enough, and how must the age be checked? | Before opening to minors |
| Q19 | Does federation count as interfering with the flow of information, after the decision of 2026? | Before federation |
| Q20 | Does the project answer for what instances of others do with its program and its name? | Later |

What to take to the lawyer: this page, the
[boundaries](../architecture.md#the-boundaries), the
[content model](../specs/content-model.md) and the licences. A lawyer of
intellectual property fits Q1 to Q16, and one of digital law Q17 to Q20.

## Decisions for the maker

| Decision | Options | Recommended |
| --- | --- | --- |
| How contributions enter (D-021) | DCO; CLA with a promise; CLA with free choice | DCO, with the holder of D-020 kept |
| The auxiliary licences (D-017) | Confirm the three; documentation in CC BY 4.0; all under the AGPL | Confirm the three |
| The brand | Lawyer's opinion and registration before the release; opinion only; wait | Opinion and registration before the release |

The code of conduct and the model of moderation are drafts. They enter force
only when the maker opens the project to contributions or opens an instance.

## Catalogue of sources

Opened on 2026-12-30. S01, S03, S04 and S05 were read in the original file:
S03 and S04 whole, S01 on page 1 and S05 on its first pages. S45 to S48 were
read on the page of INPI. The others were
read through a tool that returns a digest with short quotes. No archived address was
recorded, since the Internet Archive cannot be reached from here.

| Code | Source | Author and date | Kind |
| --- | --- | --- | --- |
| S01 | [SRD 5.1](https://media.dndbeyond.com/compendium-images/srd/5.1/SRD_CC_v5.1.pdf), page 1 | Wizards of the Coast, no date read | Official primary |
| S02 | [CC BY 4.0, legal code](https://creativecommons.org/licenses/by/4.0/legalcode), sections 2, 3 and 6 | Creative Commons, no date read | Official primary |
| S03 | [ORC License](https://www.chaosium.com/content/orclicense/ORC_License_FINAL.pdf) | Azora Law, as published by Chaosium, no date | Official primary, by a copy marked interim |
| S04 | [ORC answers and explanations](https://www.chaosium.com/content/orclicense/ORC_AxE_FINAL.pdf) | Azora Law, as published by Chaosium, no date | Official primary, by a copy |
| S05 | [Basic Roleplaying, ORC content document](https://www.chaosium.com/content/orclicense/BasicRoleplaying-ORC-Content-Document.pdf) | Chaosium, 2023 | Official primary |
| S06 | [BRP, legal information](https://brp.chaosium.com/basic-roleplaying/0-legal-information) | Chaosium, no date | Official primary |
| S07 | [Creator FAQ](https://dndbeyond.com/creator-faq) | D&D Beyond, no date | Official primary |
| S08 | [ORC License, final](https://azoralaw.com/wp-content/uploads/2023/09/ORC-License.FINAL_.pdf) | Azora Law, 2023-09 by its address | Official primary |
| S09 | [Various licenses and comments about them](https://www.gnu.org/licenses/license-list.html) | Free Software Foundation, no date | Official primary |
| S10 | [CC0 FAQ](https://wiki.creativecommons.org/CC0_FAQ) | Creative Commons, no date | Official primary |
| S11 | [Add IPR / Patent release, issue 844](https://codeberg.org/fediverse/fep/issues/844) | Fediverse Enhancement Proposals, 2026-05-01 | User account |
| S12 | [CC BY-SA 4.0 now one-way compatible with GPLv3](https://creativecommons.org/2015/10/08/cc-by-sa-4-0-now-one-way-compatible-with-gplv3/) | Creative Commons, 2015-10-08 | Official primary |
| S13 | [Community Specification License 1.0](https://spdx.org/licenses/Community-Spec-1.0.json) | As listed by SPDX, no date | Official primary, by a copy |
| S14 | [Developer Certificate of Origin](https://bestpractices.linuxfoundation.org/ip/contribution-mechanisms-dco.html) | Linux Foundation, no date | Official primary |
| S15 | [DCO Not CLA](https://writing.kemitchell.com/2021/07/02/DCO-Not-CLA) | Kyle E. Mitchell, 2021-07-02 | Reliable secondary |
| S16 | [Contributor agreements](https://producingoss.com/en/contributor-agreements.html) | Karl Fogel, no date | Reliable secondary |
| S17 | [Guide to the contributor agreements](https://harmonyagreements.org/guide) | Project Harmony, no date | Official primary |
| S18 | [Why your project doesn't need a CLA](https://sfconservancy.org/blog/2014/jun/09/do-not-need-cla/) | Bradley M. Kuhn, 2014-06-09 | Reliable secondary |
| S19 | [We killed our own CLA](https://owncloud.com/blogs/we-killed-our-own-cla-heres-why-thats-a-good-thing/) | David Walter, 2026-04-23 | Official primary |
| S20 | [Forgejo, DCO](https://forgejo.org/docs/latest/contributor/dco/) | Forgejo, no date | Official primary |
| S21 | [Law 9.610 of 1998](https://planalto.gov.br/ccivil_03/leis/l9610.htm), articles 27, 29, 49 and 50 | Presidency of Brazil, 1998-02-19 | Official primary |
| S22 | [Law 9.609 of 1998](https://planalto.gov.br/ccivil_03/leis/L9609.htm), articles 2, 4 and 9 | Presidency of Brazil, 1998-02-19 | Official primary |
| S23 | [Mythweaver, 98214985](https://trademarks.justia.com/982/14/mythweaver-98214985.html) | Justia, state of 2023-10-12 | Reliable secondary |
| S24 | [Mythwright, 79416276](https://trademarks.justia.com/794/16/mythwright-79416276.html) | Justia, state of 2025-02-06 | Reliable secondary |
| S25 | [Mythos, 77797862](https://trademarks.justia.com/777/97/mythos-77797862.html) | Justia, last entry of 2021 | Reliable secondary |
| S26 | [Mythic Archive](https://store.steampowered.com/app/1334470/Mythic%20Archive) | Grim Dark Dev, 2021-09-28 | Official primary |
| S27 | [Mythica, 78414989](https://trademark.justia.com/784/14/mythica-78414989.html) | Justia, state of 2008 | Reliable secondary |
| S28 | [Trademark manual, chapter 5](https://manualdeig.inpi.gov.br/attachments/download/2338/Manual%20de%20Marcas_2a_edicao_Cap%C3%ADtulo5.pdf) | INPI, second edition, no date read | Official primary; the end was not read |
| S29 | [Steps of a trademark request](https://www.gov.br/inpi/pt-br/plataforma-integrada-de-atendimento/arquivos/documentos/etapas-para-pedido-de-registro-de-marca.pdf) | INPI, no date | Official primary |
| S30 | [Nice classification, edition 13-2026](https://www.gov.br/inpi/pt-br/servicos/marcas/classificacao-marcas/Caputs_enotas_NCL_13_2026.pdf) | INPI, 2026 | Official primary |
| S31 | [Table of fees for trademarks](https://www.gov.br/inpi/pt-br/servicos/custos-e-pagamento/NovaTabeladeRetribuiesINPI_MARCAS_Final_20_dez_25.pdf) | INPI, 2025-12-20 by its name | Official primary |
| S32 | [Trademark policy](https://joinmastodon.org/trademark) | Mastodon, no date read | Official primary |
| S33 | [Model Trademark Guidelines](https://static.fsf.org/nosvn/licensing/2020/ModelTrademarkGuidelinesv1.0.pdf) | modeltrademarkguidelines.org, version 1.0 | Official primary, by a copy |
| S34 | [Contributor Covenant 3.0, as used by vector2d](https://www.rubydoc.info/gems/vector2d/file/CODE_OF_CONDUCT.md) | Organization for Ethical Source, no date | Official primary, by a copy |
| S35 | [Contributor Covenant 3.0, as used by btop](https://raw.githubusercontent.com/aristocratos/btop/main/CODE_OF_CONDUCT.md) | Organization for Ethical Source, no date | Official primary, by a copy |
| S36 | [Contributor Covenant, FAQ](https://contributor-covenant.org/faq) | Organization for Ethical Source, no date | Official primary |
| S37 | [The Supreme Court updates its thesis](https://www.mattosfilho.com.br/unico/stf-atualiza-teses-fixadas/) (Portuguese) | Mattos Filho, 2026-06-22 | Reliable secondary |
| S38 | [The final thesis on the internet law](https://teletime.com.br/17/06/2026/stf-conteudos-marco-civil-internet/) (Portuguese) | Teletime, 2026-06-17 | Reliable secondary |
| S39 | [Adjustments to the thesis and its reach in time](https://www.oliberal.com/politica/stf-aprova-ajustes-em-tese-sobre-marco-civil-da-internet-e-define-alcance-temporal-1.1134693) (Portuguese) | O Liberal, 2026-06 | Reliable secondary |
| S40 | [Law 12.965 of 2014](https://planalto.gov.br/ccivil_03/_Ato2011-2014/2014/Lei/L12965.htm), articles 15, 18, 19, 21 and 31 | Presidency of Brazil, 2014-04-23 | Official primary |
| S41 | [Law 15.211 of 2025](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/Lei/L15211.htm), articles 1, 2, 24, 29, 39 and 41-A | Presidency of Brazil, 2025-09-17 | Official primary |
| S42 | [The DSA and the fediverse](https://astrid-online.it/static/upload/2025/2025-02_dsa_fediverse-explainer_final-1.pdf) | Paula Gürtler, CEPS, 2025-02 | Reliable secondary, by a copy |
| S43 | [DMCA agent directory, FAQ](https://copyright.gov/dmca-directory/faq.html) | U.S. Copyright Office, no date | Official primary |
| S44 | [Questions about the GNU licences](https://www.gnu.org/licenses/gpl-faq) | Free Software Foundation, no date | Official primary; the end was not read |
| S45 | [Search of trademarks](https://busca.inpi.gov.br/pePI/jsp/marcas/Pesquisa_classe_basica.jsp) | INPI, state of 2026-12-30 | Official primary |
| S46 | [Case 501697962, Mythoverse](https://busca.inpi.gov.br/pePI/servlet/MarcasServletController?Action=detail&CodPedido=5265632) | INPI, state of 2026-12-30 | Official primary |
| S47 | [Case 945675569, Mythos RP](https://busca.inpi.gov.br/pePI/servlet/MarcasServletController?Action=detail&CodPedido=6878912) | INPI, state of 2026-12-30 | Official primary |
| S48 | [Case 944479170, Mythos](https://busca.inpi.gov.br/pePI/servlet/MarcasServletController?Action=detail&CodPedido=6775412) | INPI, state of 2026-12-30; Claude Mythos is 944480284 and 944480667 in S45 | Official primary |

## Log

- 2026-12-30. Searches: the name and its variants; DCO and CLA with the
  AGPL; the fees and the manual of INPI; the thesis of the Supreme Court
  on the internet law; Law 15.211; the Digital Services Act and small
  instances; the DMCA agent; the Contributor Covenant 3.0; models of
  trademark policy; the licences of specifications.
- The maker allowed the sites of INPI and USPTO on 2026-12-30. INPI answered
  the searches. Its site warns that an empty result does not mean that the
  mark can be registered.
- Gap: the registers of USPTO, EUIPO and WIPO were not searched. The one of
  USPTO checks for automated visits, and the check was not bypassed.
- Gap: the text of the Supreme Court. Its site did not answer, so S37 to S39
  tell the decision at second hand. The lawyer should start from the ruling.
- Gap: the text of the Digital Services Act. The site of the European Union
  was out of reach three times, and S42 does not list the duties one by
  one.
- Gap: the interim and the final text of ORC were not compared word by word.
  The site of the final one opens only through the digest.
- Gap: the page of the Contributor Covenant that holds its text was not
  opened. S34 and S35 are copies in two projects.
- Contradiction: the thesis of 2025 is described with email, closed meetings
  and private messages as the services under the older rule. The text of
  2026 adds those that do not interfere with the flow of information [S37].
  This page follows the later one.
- Limit: Brazil, the United States and Europe were looked at. An instance
  elsewhere answers to other laws.
- Limit: a digest can miss a detail.
