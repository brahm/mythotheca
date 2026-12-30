# Today's products and existing formats

Front R-005 of the [inventory](../inventory/README.md), written on
2026-12-30 by [the rules of research](README.md#the-rules-of-research).
It answers the market half of questions 1 and 4 of the
[goals](../goals.md#the-target), and gives R-008 what it needs about
Foundry VTT (D-029).

## The answer in short

Today's tools already run the game and draw the maps. The gap is what
happens to an adventure over time. In Foundry VTT, importing an adventure again
overwrites what the table changed in it [P02]. No page read for the eight
products describes a way to keep the original, its new version and the
changes of a campaign side by side.

1. Preparing content that opens in Foundry is feasible. The format is
   JSON, the packing tool is public, and one file can carry a whole
   adventure with its links [P02] [P09].
2. Its cost is upkeep. The D&D system for Foundry went through
   three new major versions in under three years [P11], and each rules
   system needs a translation of its own.
3. It helps with only part of the pain the interviews found. It saves the
   retyping of content. It draws no map, and it does not teach Foundry.
4. No common format for adventures was found in use. The only one found that
   crosses tools is for maps, Universal VTT [F01].
5. A person's way out depends on the product. It goes from a full
   export (World Anvil) to a character sheet in PDF (D&D Beyond).

## How to read this page

"The matrix", "The ways into Foundry" and "The formats" hold facts, each
with its source. "What it means" holds deductions and proposals, and none
of them is a requirement. "Not found" means that no page read says it. It
does not prove that the product lacks it. The codes in brackets point to
the [catalogue](#catalogue-of-sources). Prices are in US dollars, as the
pages showed them.

## The matrix

Eight products, chosen for the work of the first user (D-009) and for the
interviews. Five people there name Foundry, and maps are among the
costliest pains ([interviews](interviews.md#findings)).

### What each one does and costs

| Product | What it is for | Price | Where it runs |
| --- | --- | --- | --- |
| Foundry VTT | Virtual tabletop, on the game master's own computer or server | 50, once, for the host. Players pay nothing [P05] | Browser for the players. No iPad; Android only by add-ons. Runs with no internet after the licence is checked [P05] |
| Roll20 | Virtual tabletop as a service | Free; 5.99, 10.99 or 14.99 a month [P14] | Not checked |
| Fantasy Grounds | Virtual tabletop, as a program | Free since November 2025; it was 50 [P20]. Content is sold apart | Windows, Mac and Linux [P21] |
| D&D Beyond | Rules, characters and maps for D&D | Free; from 2.99 or 5.99 a month [P24]. Books apart | Not checked |
| World Anvil | Building a world as a wiki | Free, with no private worlds; 4.50, 8.25 or 25 a month [P28] | Not checked |
| The Homebrewery | Pages that look like a rulebook, written in Markdown | Free software, under MIT [P31] | Browser; a person can host it [P31] |
| Dungeondraft | Editor of battle maps | 19.99, once [P33] | Windows and Ubuntu, as the page read shows [P33] |
| Inkarnate | Editor of maps, as a service | Free plan; the Base plan costs 5.99 a month or 29.99 a year [P35] [P36] | Needs internet [P35] |

### What a person can take in and out

| Product | Out | In |
| --- | --- | --- |
| Foundry VTT | A character or monster as JSON [P03]; whole adventures and packs of content [P01] [P02] | The same, and what the add-ons read (below) |
| Roll20 | Content moves between games inside the service [P15] [P16]. A download is not found. A browser extension by a third party saves a campaign as a ZIP [P18] | Maps in Universal VTT [P17] |
| Fantasy Grounds | Stories, creatures, encounters and items as a `.mod` file, which is a ZIP with XML inside [P22] [P23] | The same `.mod`; maps in Universal VTT [F01] |
| D&D Beyond | A character as a PDF that can be filled in [P25]. Export of homebrew is not found | Not found |
| World Anvil | A world as a ZIP of JSON, or as HTML [P27] | Not checked |
| The Homebrewery | The source as a text file, and the print dialog for PDF [P32] | Text in Markdown [P31] |
| Dungeondraft | Universal VTT, read by seven virtual tabletops [P33] [P34] | Not checked |
| Inkarnate | Images [P35]. Users ask for Universal VTT, with no official answer on the page [P37] | Not checked |

### What happens to the content when something ends

- D&D Beyond says that buying "does not give you ownership rights", and
  that Wizards can revoke the licence at any time. Who deletes the account
  loses the digital content [P26]. This is the case of Trapdoor again
  ([lessons](trapdoor.md)).
- The same terms forbid bots and extraction tools [P26]. An importer that
  reads D&D Beyond for the user would go against them.
- Foundry and Dungeondraft are paid once. Foundry normally needs no
  internet to run [P05], so the end of the company would not close a table
  at once. This last part is a deduction.
- Homebrewery is free software, and anyone can run a copy [P31].

## The ways into Foundry

### The four ways

| Way | What it carries | Limit |
| --- | --- | --- |
| A module with an adventure pack | Characters and monsters, items, scenes, tables, journals, cards, playlists and their folders. Links go on working [P02] | The pack names one rules system [P07]. Images are not inside the adventure [P02]; the module would have to bring them |
| "Import Data" on one document | One monster, from a JSON file [P03] | It overwrites the document it is used on. One at a time |
| Add-ons that read text | A folder of Markdown becomes journals, with links and images [P12]. A D&D stat block in text becomes a monster [P13] | Each depends on its volunteer author. The one for Markdown is verified up to Foundry 13, not 14 |
| An add-on that reads maps | Universal VTT, with walls, lights and doors [F03] | Foundry has no support of its own [F01] |

The first way is the one Foundry recommends for complete adventures [P06].
Its tool turns a folder of JSON or YAML files into a pack [P09]. The
source of the D&D system shows the shape of a monster in such a file: the
common fields outside, and the rules of D&D under `system` [P10].

### What changes under it

Foundry's version 14 was at release 14.371 on 2026-11-26 [P04]. The page of
the D&D system shows how fast the ground moves [P11]:

| Major version of the D&D system | Earliest release listed, by age on 2026-12-29 | Foundry it needs |
| --- | --- | --- |
| 3 | 2 years and 9 months | 11 |
| 4 | 2 years and 3 months | 12 |
| 5 | 1 year and 6 months | 13 |
| 6 | 2 months and 3 weeks | 14 |

A system can convert old data when Foundry reads it [P08]. So a file made
for an earlier version may still open. Nobody tested this here.

Basic Roleplaying, the second reference system (D-034), has a Foundry
system too, for versions 13 and 14 [P19]. Both examples of R-003 therefore
have somewhere to go.

Foundry's licence lets anyone distribute and sell packages that work only
with a licensed copy of Foundry [P30]. It says nothing found here about
outside programs that write them. R-006 can take that to the lawyer.

### What happens to the changes of the table

An adventure keeps the identifiers of its documents. Importing it again
overwrites the ones already in the world. Foundry warns first, and lets the
person choose which types to import [P02]. A document dragged from a pack
is a copy with a new identifier, and later edits do not travel between the
two [P01].

So a game master who changed a monster chooses between the author's
correction and their own change. The content model keeps both until a
person decides (D-031).

## The formats

| Format | What it holds | State | Use for Mythotheca |
| --- | --- | --- | --- |
| Foundry documents (JSON) | Everything of a world, in the shape of each rules system | In use, documented, changes with each version [P08] [P11] | First target of an export to another tool |
| Universal VTT (`.uvtt`, `.dd2vtt`, `.df2vtt`) | One map: image, grid, walls, doors, lights [F01] | In use by editors and virtual tabletops. The page read states no licence, and importers differ in details such as colour [F01] [F02] | Keep the file as a part of the adventure and hand it on |
| Fantasy Grounds module (XML in a ZIP) | Stories, creatures, encounters, items | In use, documented [P22] [P23] | A later target |
| World Anvil export (JSON or HTML) | A whole world | In use [P27] | A later import |
| Markdown | Text | In use in Homebrewery and in Foundry journals [P31] [P29] | First import and simplest export |
| Open5e | D&D open rules as JSON, by an API [F04] | In use, kept by volunteers | A possible source of open monsters. The licence of each part must be checked |
| 5etools homebrew | D&D content made by users, as JSON with schemas [F05] | In use. The page states no licence | None before R-006 looks at the rights |
| OnlyWorlds | A world in 22 types of element, such as character, place and event [F06] | Published. The page mentions no stat block or adventure | Compare its types in P2 |
| RPGXchange | Characters and content between tools | In development. Its page advises against real use before version 1.0 and names no adopter [F07] | Watch |
| TTRPG-ML | A description of rules systems, in XML | A sketch of version 0.1, made for a course [F08] | None |

The formats in use that hold a monster follow one rules system or one
tool. RPGXchange, which aims at exchange between tools, names no adopter
[F07]. This agrees with the choice of R-003, where the schema belongs to the system
([the model](../specs/content-model.md#records-and-systems)).

## What it means

Everything below is a deduction or a proposal of this page.

### Question 1: which pain can Mythotheca solve better

| Pain told in the interviews | Who serves it today | Room for Mythotheca |
| --- | --- | --- |
| Making maps takes hours (E19) | Dungeondraft and Inkarnate, at a low price | Little. Carry the map file, and leave the editor to them |
| Learning and setting up the virtual tabletop (E11) | Foundry is the tool that costs this time | Some. Ready content shortens the preparation, and the person still has to learn the tool |
| Paying for ready content, because adapting is faster than building (E10) | The stores and add-ons of each tool | Real. Adapt once, keep the change, use it in more than one tool |
| Material spread over many places (E06, E11, E17, E18) | World Anvil for a world, each tool for its own part | Real, and told without a date or a cost |
| A site closed and took the campaign (E19) | Foundry, by running at home; World Anvil, by its export | Real. It is the reason of the project |

The pain Mythotheca can solve better is adapting an adventure and keeping
that work: across corrections by the author, across tools and after a
service ends. The interviews support it with one dated case (E10) and
several undated ones, so the evidence is thin.

### Question 4: what to build and what to avoid

| What the products show | Proposal | Goes to |
| --- | --- | --- |
| Importing again erases the changes of the table | Make the update that keeps both edits the first thing the MVP shows | R-008 |
| A PDF is the only way out found in D&D Beyond | Structured export from the first version, as [Trapdoor](trapdoor.md#lessons-for-mythotheca) already taught | R-008 |
| Map editors exist at a low price, and one already exports for seven virtual tabletops | Build none. Accept a Universal VTT file as a part of an adventure | R-008 |
| Three virtual tabletops compete, and one became free | Keep the virtual tabletop out, as D-008 says | R-008 |
| The shape of a monster changes with each version of a system | One exporter per system, outside the Core, with the versions it supports written down | R-007 |
| Foundry does not work on an iPad | Reading an adventure on any device at a table in person is open ground. P2 tests it | P2 |
| D&D Beyond forbids extraction | No importer for it. Import only files the person already has | R-006, R-007 |

### The two options of D-029

| | Library, preparation and play (D-010) | Content prepared for Foundry (D-029) |
| --- | --- | --- |
| What the person gets first | A place to read, adapt and run | Their adapted adventure inside the tool they use |
| Pain it reaches | Material spread out, content lost | Adapting content; part of the setup |
| What it depends on | People adopting one more tool at the table | Foundry, its versions and one translation per rules system |
| Who it leaves out | Nobody by the tool, but it competes with habits | Whoever uses Roll20, D&D Beyond or paper |
| Main cost | The screens to run a session | Upkeep that never ends |

The two share the library, the variants and the campaign instance
([the model](../specs/content-model.md#what-each-option-of-the-mvp-needs)).
So R-008 could also weigh a third option. It has the library and the
preparation, prints and reads well on any device, and exports one system to
Foundry. It leaves the screens of the session for later.

### The experiment that would settle most of it

The feasibility above comes from documents. A small test would show it: put
the chapter and the wolf of R-003 in a module, import it, change the wolf,
and import a second version. It needs a licence of Foundry, and the maker
decides on it (D-007). It is not part of this front.

## Catalogue of sources

Every source was opened on 2026-12-30, by the way described in
[the log](#log). "No date" means that the page shows none. The archived
addresses are missing.

| Code | Source | Author and date | Kind |
| --- | --- | --- | --- |
| P01 | [Compendium packs](https://foundryvtt.com/article/compendium/) | Foundry VTT, no date | Official primary |
| P02 | [Adventure documents](https://foundryvtt.com/article/adventure/) | Foundry VTT, no date | Official primary |
| P03 | [Actors](https://foundryvtt.com/article/actors/) | Foundry VTT, no date | Official primary |
| P04 | [Releases](https://foundryvtt.com/releases/) | Foundry VTT, latest of 2026-11-26 | Official primary |
| P05 | [Frequent questions](https://foundryvtt.com/article/faq/) | Foundry VTT, no date read | Official primary |
| P06 | [Publisher handbook](https://foundryvtt.com/article/publisher-handbook/) | Foundry VTT, no date | Official primary |
| P07 | [Module development](https://foundryvtt.com/article/module-development/) | Foundry VTT, no date | Official primary |
| P08 | [System data models](https://foundryvtt.com/article/system-data-models) | Foundry VTT, no date | Official primary |
| P09 | [Command line tool, README](https://raw.githubusercontent.com/foundryvtt/foundryvtt-cli/main/README.md) | Foundry VTT, no date | Official primary |
| P10 | [Source of the wolf in the D&D system](https://raw.githubusercontent.com/foundryvtt/dnd5e/master/packs/_source/monsters/beast/wolf.yml) | Foundry VTT, no date | Official primary; only the names of the fields |
| P11 | [D&D system, versions](https://foundryvtt.com/packages/dnd5e) | Foundry VTT, ages as of 2026-12-29 | Official primary |
| P12 | [MD to Journal](https://foundryvtt.com/packages/md-to-journal) | Its author, about 2026-01 | Unofficial primary |
| P13 | [5e Statblock Importer](https://foundryvtt.com/packages/5e-statblock-importer) | Its author, 2026-12 | Unofficial primary |
| P14 | [Feature breakdown](https://help.roll20.net/hc/articles/360037774633) | Roll20, 2025-11-17 | Official primary |
| P15 | [Transfer](https://wiki.roll20.net/Transfer) | Roll20 wiki, 2023-12-31 | Unofficial primary |
| P16 | [Roll20 Characters](https://help.roll20.net/hc/articles/360037258594) | Roll20, 2024-02-16 | Official primary |
| P17 | [Universal VTT support](https://help.roll20.net/hc/en-us/articles/41643201127831-Universal-Virtual-Tabletop-UVTT-Support) | Roll20, no date read | Official primary |
| P18 | [R20Exporter](https://chromewebstore.google.com/detail/r20exporter/apbhfinbjilbkljgcnjjagecnciphnoi) | KaKaRoTo, 2025-10-23 | Unofficial primary |
| P19 | [Basic Role Playing for Foundry](https://foundryvtt.com/packages/brp) | Simon, about 2026-11 | Unofficial primary |
| P20 | [Fantasy Grounds is going free to play](https://www.enworld.org/threads/fantasy-grounds-is-going-free-to-play.716127/post-9797087) | Morrus, EN World, 2025-11-08 | Reliable secondary |
| P21 | [Fantasy Grounds Unity](https://www.fantasygrounds.com/home/FantasyGroundsUnity.php) | SmiteWorks, no date | Official primary |
| P22 | [Data files overview](https://fantasygroundsunity.atlassian.net/wiki/spaces/FGCP/pages/996644323/Data+Files+Overview) | Fantasy Grounds, 4 February of a year not shown | Official primary |
| P23 | [Using the library and activating modules](https://fantasygroundsunity.atlassian.net/wiki/spaces/FGCP/pages/996640899/Using+the+Library+and+Activating+Modules) | Fantasy Grounds, no date | Official primary |
| P24 | [Plans](https://www.dndbeyond.com/en/subscribe) | D&D Beyond, copy of 2026-10-26 | Official primary |
| P25 | [Export sheet](https://dndbeyond-support.wizards.com/hc/en-us/articles/7747238449556-Export-Sheet) | D&D Beyond, 2025-09-17 | Official primary |
| P26 | [Terms](https://www.dndbeyond.com/en/terms-conditions), sections 1.4, 2.3, 5.2 and 11.3 | Wizards of the Coast, 2026-06-25 | Official primary |
| P27 | [Export of a world](https://worldanvil.com/learn/world/export) | World Anvil, no date | Official primary |
| P28 | [Prices](https://worldanvil.com/pricing) | World Anvil, no date | Official primary |
| P29 | [Journal entries](https://foundryvtt.com/article/journal/) | Foundry VTT, no date | Official primary |
| P30 | [Licence](https://foundryvtt.com/article/license) | Foundry VTT, 2023-03-02 | Official primary |
| P31 | [Homebrewery, README](https://raw.githubusercontent.com/naturalcrit/homebrewery/master/README.md) | NaturalCrit, no date | Official primary |
| P32 | [Homebrewery, changelog](https://github.com/naturalcrit/homebrewery/blob/master/changelog.md) | NaturalCrit, latest of 2026-10-20 | Official primary; the end was not read |
| P33 | [Dungeondraft](https://dungeondraft.net/) | Megasploot, no date | Official primary |
| P34 | [Export to Universal VTT](https://dungeondraft-encyclopaedia.gitbook.io/guide/final-steps/exporting-your-map/universal-vtt) | Dungeondraft Encyclopaedia, no date | Unofficial primary |
| P35 | [Frequent questions](https://inkarnate.com/faq) | Inkarnate, no date | Official primary |
| P36 | [New Base plan](https://feedback.inkarnate.com/changelog/new-base-plan-and-more) | Inkarnate, 2026-07-23 | Official primary |
| P37 | [Generating UVTT files](https://feedback.inkarnate.com/feature-requests/p/generating-uvtt-files) | Users of Inkarnate, no date | User account |
| P38 | [Features by plan](https://www.worldanvil.com/learn/account/list-features) | World Anvil, no date | Official primary |
| F01 | [All about Universal VTT files](https://arkenforge.com/universal-vtt-files/) | Arkenforge, 2022-03-05, changed 2026-08-22 | Unofficial primary: a maker of a tool, not of the format |
| F02 | [Exporting Universal VTT files](https://dev.to/bananafestdestiny/exporting-universal-vtt-dd2vtt-files-that-owlbear-rodeo-and-foundry-actually-import-checked-n32) | Walker Brown, 20 September, edited 17 October, of a year not shown | User account |
| F03 | [Universal Battlemap Importer](https://foundryvtt.com/packages/dd-import/) | Moo Man, about 2026-11 | Unofficial primary |
| F04 | [Open5e API, README](https://raw.githubusercontent.com/open5e/open5e-api/staging/README.md) | Open5e, no date | Official primary |
| F05 | [Homebrew for 5etools](https://github.com/TheGiddyLimit/homebrew) | TheGiddyLimit, no date | Official primary |
| F06 | [OnlyWorlds, schema](https://docs.onlyworlds.com/docs/schema/) | OnlyWorlds, no date | Official primary |
| F07 | [RPGXchange](https://rpgxchange.github.io/RPGXchange) | RPGXchange, no date | Official primary |
| F08 | [TTRPG-ML](https://dmoles.github.io/ttrpg-ml/print.html) | David Moles, autumn of 2023 | Official primary |

## Log

### How the pages were read

A reading tool returned a digest of each page with short quotes, and often
from a copy saved days or weeks earlier. The full text was not on screen.
No product was installed or used, so this page compares what the makers
say, and not how the tools behave.

The searches joined the name of each product with export, import, JSON,
price and licence. Others looked for Universal VTT, for open formats of
RPG data and for a Foundry system of Basic Roleplaying.

### Contradictions, and what this page follows

| Point | The sources | Followed |
| --- | --- | --- |
| Export in the free plan of World Anvil | The guide says that the paid tiers have it [P27]. The prices and the list of features give it to every plan [P28] [P38] | Both are told. The guide asks for an API token, which the list gives only to paid plans, so the free export may be a smaller one |
| Universal VTT from Inkarnate | The add-on of Foundry names Inkarnate among its sources [F03]. Users still ask Inkarnate for it [P37] | Images only, as Inkarnate says [P35] |

### Gaps

- The full export of a Roll20 campaign, and of the homebrew of D&D Beyond:
  no official page was found that offers or refuses it. On a forum of D&D
  Beyond, users ask for a public API, and the page read has no answer from
  the staff.
- The JSON methods of Foundry's programming interface: the page of version
  14 did not show them. The user's guide does [P03].
- Whether a page on the tablet is comfortable in each product, and the
  support for Portuguese.
- Whether an add-on or an outside program that writes a Foundry module
  meets a legal limit. This goes to R-006.
- A private request on Inkarnate's board and the home page of The
  Homebrewery opened with no text, so they are not in the catalogue.
