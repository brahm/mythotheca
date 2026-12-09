#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Mythotheca contributors
# SPDX-License-Identifier: AGPL-3.0-or-later

# Runs every check of the CI on the working tree, in the same order, and
# stops at the first that fails. Run it once before opening or updating a
# pull request.

set -euo pipefail
cd "$(dirname "$0")/.."

step() {
    printf '\n==> %s\n' "$1"
}

# No technology of the product is chosen yet (D-025 of docs/decisions.md).
# The change that brings the first code adds its checks here (format, lint,
# tests, documentation with warnings as errors), before the registers.

step 'Backlog register'
python3 scripts/check-backlog.py

step 'Dashboard sources'
python3 scripts/dashboard.py --check

step 'Security register'
python3 scripts/security.py check

step 'Second Brain: notes and their index'
python3 scripts/brain.py check

step 'Pages: links, ids and the decision log'
python3 scripts/check-docs.py

# Fails while the dashboard was not recorded, or the change has no line in
# HISTORY.md and no entry in the project log. Run this script once the
# records are written.
step 'Records of the set of tasks'
python3 scripts/check-records.py

if command -v reuse >/dev/null; then
    step 'REUSE compliance'
    reuse lint
else
    printf '\n(reuse is not installed: skipping the licence check; the CI runs it)\n'
fi

printf '\nAll checks passed.\n'
