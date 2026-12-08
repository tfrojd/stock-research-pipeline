#!/usr/bin/env bash
# Install the pre-push secret check into this clone's .git/hooks.
set -euo pipefail
root="$(git rev-parse --show-toplevel)"
cat > "$root/.git/hooks/pre-push" <<'HOOK'
#!/usr/bin/env bash
exec "$(git rev-parse --show-toplevel)/scripts/check_secrets.sh" "$@"
HOOK
chmod +x "$root/.git/hooks/pre-push"
echo "installed .git/hooks/pre-push -> scripts/check_secrets.sh"
