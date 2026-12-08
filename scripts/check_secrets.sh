#!/usr/bin/env bash
# Refuse to push if any pushed commit contains a key value from .env
# (BORSDATA_API_KEY, ANTHROPIC_API_KEY, ANTHROPIC_AUTH_TOKEN), an Anthropic-style
# sk-ant- key, an authKey= URL parameter that is not redacted, or a tracked .env.
# Never prints a key.
#
# As a git pre-push hook (installed by scripts/install_hooks.sh), git passes
# "<local ref> <local sha> <remote ref> <remote sha>" lines on stdin.
# Standalone: scripts/check_secrets.sh --all   (scans every commit)
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

# Values of every secret named in .env that this repo uses (never printed).
read_env() { grep -E "^$1=" .env 2>/dev/null | head -1 | cut -d= -f2- | tr -d "\"' " || true; }
KEYS=()
for name in BORSDATA_API_KEY ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN; do
  v=$(read_env "$name")
  if [[ -n "$v" ]]; then KEYS+=("$name=$v"); fi
done
if [[ ${#KEYS[@]} -eq 0 ]]; then
  echo "check_secrets: no keys in .env; checking only for key-like patterns" >&2
fi

# Plain bash 3.2 (macOS): collect commit ids in a temp file.
list=$(mktemp)
trap 'rm -f "$list"' EXIT
if [[ "${1:-}" == "--all" ]]; then
  git rev-list --all > "$list"
else
  zero=0000000000000000000000000000000000000000
  while read -r _lref lsha _rref rsha; do
    [[ "$lsha" == "$zero" ]] && continue                      # branch deletion
    if [[ "$rsha" == "$zero" ]]; then
      git rev-list "$lsha" --not --remotes >> "$list"
    else
      git rev-list "$rsha..$lsha" >> "$list"
    fi
  done
fi

bad=0
n=0
while read -r c; do
  [[ -z "$c" ]] && continue
  n=$((n + 1))
  for kv in ${KEYS[@]+"${KEYS[@]}"}; do
    name=${kv%%=*}; value=${kv#*=}
    if git grep -q -F -e "$value" "$c" -- 2>/dev/null; then
      echo "check_secrets: commit ${c:0:10} contains the $name value from .env; push refused" >&2
      bad=1
    fi
  done
  if git grep -q -E "sk-ant-[A-Za-z0-9_-]{20,}" "$c" -- 2>/dev/null; then
    echo "check_secrets: commit ${c:0:10} contains an Anthropic-style key (sk-ant-...); push refused" >&2
    bad=1
  fi
  if git grep -q -E "authKey=[A-Za-z0-9_-]{12,}" "$c" -- 2>/dev/null; then
    echo "check_secrets: commit ${c:0:10} contains an unredacted authKey value; push refused" >&2
    bad=1
  fi
  if git ls-tree -r --name-only "$c" | grep -xE '\.env(\..+)?' | grep -qvx '.env.example'; then
    echo "check_secrets: commit ${c:0:10} tracks a .env file; push refused" >&2
    bad=1
  fi
done < "$list"
if [[ $bad -ne 0 ]]; then exit 1; fi
echo "check_secrets: $n commit(s) checked, no secrets found" >&2
