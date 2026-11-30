#!/usr/bin/env bash
# Checks the format of staged Dart files only, so the pre-commit hook stays
# fast. quality.sh checks every file in pre-push and CI.
set -euo pipefail

# Generated files are formatted by their generators and skipped here.
mapfile -t dart_files < <(
  git diff --cached --name-only --diff-filter=ACMR -- '*.dart' |
    grep -vE '\.(g|freezed)\.dart$|^lib/l10n/gen/' || true
)
(( ${#dart_files[@]} == 0 )) && exit 0

# In batches: on Windows `dart` is a batch file and cmd.exe rejects command
# lines over 8191 characters. xargs fails when any batch fails.
if ! printf '%s\0' "${dart_files[@]}" |
  xargs -0 -n 50 dart format --output=none --summary=none --set-exit-if-changed; then
  echo "Unformatted files above. Run: dart format <file>, then stage again." >&2
  exit 1
fi
