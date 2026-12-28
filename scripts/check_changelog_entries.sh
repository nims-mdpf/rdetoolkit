#!/usr/bin/env bash
# Reject entries written into CHANGELOG_v2.md instead of changelog.d/ (#740).
#
# Run on a pull request merge commit: HEAD^1 is the base and HEAD the merge.
# An added top-level bullet ("- ") is a new entry; other edits are allowed.
#
# A release pull request runs `towncrier build` (changelog.d/README.md), which
# adds entries. Its diff is accepted only when it also adds the
# "## <version> — <date>" heading for the version in pyproject.toml and no
# fragment is left in changelog.d/, which is the state towncrier build leaves.
set -euo pipefail

diff=$(git diff --unified=0 HEAD^1 HEAD -- CHANGELOG_v2.md)
grep -q '^+- ' <<<"$diff" || exit 0

version=$(python3 -c 'import tomllib; print(tomllib.load(open("pyproject.toml", "rb"))["project"]["version"])')
fragments=$(find changelog.d -type f ! -name README.md ! -name template.md.jinja)
if grep -qxE "\+## ${version//./\\.} — [0-9]{4}-[0-9]{2}-[0-9]{2}" <<<"$diff" && [ -z "$fragments" ]; then
  echo "Release ${version}: entries collected by towncrier build."
  exit 0
fi
echo '::error file=CHANGELOG_v2.md::Add the entry as a file in changelog.d/ instead (see changelog.d/README.md).'
exit 1
