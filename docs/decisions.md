# Decision log

One row per decision, newest first. A decision is never erased: when
another replaces it, its status becomes "Replaced by D-nnn" and it moves to
the second table. The maker of the project takes the decisions; the date is
the day they were taken. The reason and the consequences of each one are
in the [project log](project-log.md#decisions-with-their-reasons-and-consequences).

Agents and contributors do not take the maker's decisions: the goal, the
scope, and anything that conflicts with a row of this page. When a task
conflicts with a current decision, they stop and ask the maker. What the
maker left unspecified and the work needs, an agent settles so that the
work keeps moving, and records here with its reason and the status
"Current (assumed, not contested)" until the maker confirms it or replaces
it. Rules 1 to 3 of [AGENTS.md](../AGENTS.md) draw the line.

## Current

| Id | Date | Decision | Status |
| --- | --- | --- | --- |
| D-039 | 2026-12-30 | An application asks for access on each instance, with no central registry and no approval by the project; the administrator of an instance can block it | Current (assumed, not contested) |
| D-038 | 2026-12-30 | Only a person, in the pages of the instance, edits directly, gives permission, approves a proposal and publishes; an application proposes, an official product included, and a person can approve some of the changes | Current (assumed, not contested) |
| D-037 | 2026-12-30 | An outside application acts for the person who authorised it: it never has more access than that person, only in the campaigns and contents they chose, and the person can take it back at any time | Current (assumed, not contested) |
| D-036 | 2026-12-30 | Fair use, and its equivalent in the law of each country, is considered where it applies to questions of several licences; R-006 takes it to the lawyer | Current |
| D-035 | 2026-12-30 | The example stories the project writes are under CC BY 4.0; the code stays under AGPL-3.0-or-later (D-004), and each author chooses the licence of their own content | Current |
| D-034 | 2026-12-30 | The system under ORC that tests the content model with the SRD 5.1 (D-012) is Basic Roleplaying; the experiment of R-003 is approved and stays on the branch prototype/content-model | Current |
| D-033 | 2026-12-30 | The session state is kept until a person clears it, and changes the campaign only by an action of a person | Current |
| D-032 | 2026-12-30 | Rights and credits are kept per part of a content, and a part without its own follows what contains it | Current |
| D-031 | 2026-12-30 | A campaign stays on the version it uses and keeps its changes apart; a newer version enters only when a person accepts it | Current |
| D-030 | 2026-12-30 | A variant (translation, adaptation, conversion to another system) is a content of its own, stored whole, with its identifier, versions and licence and a link to the exact version it came from | Current |
| D-029 | 2026-12-30 | The MVP hypothesis (D-010) stays a hypothesis after the interviews; R-008 compares it with an option that prepares content to open in the tools people already use, such as Foundry VTT; the virtual tabletop stays out (D-008) | Current |
| D-028 | 2026-12-22 | Interviews: everyone answers in writing, in a form (Google Forms) that the maker shares; the maker chooses the people; the agent prepares the form and writes the synthesis from the answers | Current |
| D-027 | 2026-12-22 | Interviews: adults only, about 20 minutes to answer, no name asked, the answers outside the repository and deleted when the Discovery ends; the first five are three game masters, one author and one organiser; the thresholds that test D-009 and D-010 are in docs/research/interviews.md | Current (assumed, not contested) |
| D-026 | 2026-12-12 | The kit runs in the frontier profile (rules alone, without the steps of docs/guided.md), since the agents of this project run on Claude Opus, which docs/profiles.tsv names for frontier | Current |
| D-025 | 2026-12-08 | No technology of the product is chosen before phase P2; the Discovery produces documents and registers only | Current |
| D-024 | 2026-12-08 | The eleven principles of goals.md hold for every phase; changing one is the maker's decision | Current |
| D-023 | 2026-12-08 | The code is written at ponytail level full, the middle of the three levels (lite, full, ultra) | Current |
| D-022 | 2026-12-08 | A phase `Security audit` runs before the first public instance with real users; it enters the roadmap in P2 | Current |
| D-021 | 2026-12-08 | No outside contribution is accepted during the Discovery, until DCO or CLA is decided in R-006 | Current |
| D-020 | 2026-12-08 | The copyright holder in the headers stays "Mythotheca contributors" until R-006; the founder is credited in AUTHORS.md | Current |
| D-019 | 2026-12-08 | The maker reviews once per finished front, with no fixed deadline | Current |
| D-017 | 2026-12-08 | Auxiliary licences are candidates to validate in R-006 (SDK Apache-2.0, federation specification CC0-1.0, documentation CC-BY-SA-4.0); until then the documentation follows the default of the repository | Current |
| D-016 | 2026-12-08 | The Discovery follows the project kit: each record in the kit's place, the repository in English, reports to the maker and the dashboard in Brazilian Portuguese | Current |
| D-015 | 2026-12-08 | The research on Trapdoor Technologies delivers one document of lessons, with no visual archive and no reconstruction of screens | Current |
| D-014 | 2026-12-08 | Material of third parties (screenshots, videos, archived pages) never enters this repository, which keeps links, descriptions and dates; the material stays in a local folder of the maker, outside Git | Current |
| D-013 | 2026-12-08 | Rules start as structured content with schemas; automation of rules is optional, per system, after the MVP | Current |
| D-012 | 2026-12-08 | The reference systems that test the content model are SRD 5.1 (CC BY 4.0) and one content under the ORC licence; R-006 checks the licences | Current |
| D-011 | 2026-12-08 | Federation is the step after the single-instance MVP, proven with two independent instances; at first it federates only metadata and open content | Current |
| D-010 | 2026-12-08 | MVP hypothesis: a library of structured content plus preparing and running an adventure, on one instance, with export in an open format; the final choice is the maker's at the end of the Discovery | Current |
| D-009 | 2026-12-08 | The first user is the game master who prepares and runs an adventure of a system with an open SRD | Current |
| D-008 | 2026-12-08 | The virtual tabletop (maps, tokens, fog of war) is out of the MVP and kept on record | Current |
| D-007 | 2026-12-08 | The Discovery produces no production code; each technical experiment is proposed with its estimate, built only on the maker's yes, and kept out of `main` | Current |
| D-006 | 2026-12-08 | No essential API of the Core is reserved to official products | Current |
| D-005 | 2026-12-08 | The Narrator is a separate project; the Core holds no AI, no billing and no commercial code | Current |
| D-004 | 2026-12-08 | The code of the Core is AGPL-3.0-or-later | Current |
| D-003 | 2026-12-08 | What has no meaning on this platform is marked N/A, unless the platform has an equivalent | Current |
| D-002 | 2026-12-08 | Out-of-scope items keep their row and their reason, and the architecture must not rule them out | Current |
| D-001 | 2026-12-08 | The target of the first phases is the Discovery: five questions answered with opened sources, and MVP options compared with one recommended, as the maker's brief of 2026-12-08 says | Current |

## Replaced

| Id | Date | Decision | Status |
| --- | --- | --- | --- |
| D-018 | 2026-12-08 | Interviews: the maker names the people and conducts the talks; the agent prepares the script and writes the synthesis from the notes | Replaced by D-028 |
