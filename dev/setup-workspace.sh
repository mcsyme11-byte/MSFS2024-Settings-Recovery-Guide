#!/bin/sh
# MSFS 2024 Settings Recovery Guide · workspace setup · © 2026 Malcolm Syme · mcsyme11@gmail.com
# Run once in every new clone: sh dev/setup-workspace.sh  (switches on the commit check)
set -e
R=$(cd "$(dirname "$0")/.." && pwd)
git -C "$R" config core.hooksPath .githooks && echo "commit check on (.githooks); read the rules: sh dev/read-rules.sh"
