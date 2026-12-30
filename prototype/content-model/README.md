# Prototype: one content model, two systems

Throwaway code for R-003. It answers one question: do an adventure
chapter and a monster of two open systems fit the model of
`docs/specs/content-model.md` with no exception per system?

The maker approved it on 2026-12-30, with the SRD 5.1 and Basic
Roleplaying. It never enters `main` (D-007). The verdict is in the
specification.

    python3 data.py && python3 check.py          the criteria, on both systems
    python3 check.py --show                      also the pages, the clashes and the session

- `model.py`: the rules of the model. It knows no word of either system.
- `data.py`: writes the contents into `data/`. The chapter is ours.
- `check.py`: runs the same steps on both systems.

## Licences of the contents

The story of the mill is by Mythotheca contributors, under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode), by the
maker's decision of 2026-12-30 (D-035). The code stays under
AGPL-3.0-or-later. Each record names its own licence.

5e rules: This work includes material taken from the System Reference
Document 5.1 (“SRD 5.1”) by Wizards of the Coast LLC and available at
https://dnd.wizards.com/resources/systems-reference-document. The SRD 5.1
is licensed under the Creative Commons Attribution 4.0 International
License available at https://creativecommons.org/licenses/by/4.0/legalcode.

Basic Roleplaying rules (`system-brp.json`, `beasts-brp.json` and the
record `tracks` of `mill-brp.json`): This product is licensed under the ORC
License held in the Library of Congress at TX 9-307-067 and available
online at various locations including www.chaosium.com/orclicense. All
warranties are disclaimed as set forth therein. Based on Basic
Roleplaying: Universal Game Engine, copyright © Chaosium Inc., by Jason
Durall and Steve Perrin. To credit this adaptation: Mythotheca
contributors. Reserved Material: the story, places and people of the mill
at Cold Ford. Nothing else is designated as Licensed Material.
