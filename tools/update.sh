#!/usr/bin/env bash
# Publish one daily edition of AI Infra Monitor.
# Usage: bash tools/update.sh editions/YYYY-MM-DD.json [push|-]
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ED="$1"; MODE="${2:-push}"
ID=$(python3 -I -c "import json,sys;print(json.load(open(sys.argv[1]))['id'])" "$ED")
[ "$(realpath "$ED")" = "$(realpath "$ROOT/editions/$ID.json" 2>/dev/null || echo x)" ] || cp "$ED" "$ROOT/editions/$ID.json"
python3 -I "$ROOT/tools/build.py"
if [ -d /home/claude/jt/node_modules/jsdom ]; then node "$ROOT/tools/check_page.js" "$ROOT/docs/index.html"; fi
[ "$MODE" = "-" ] && { echo "built $ID, not pushed"; exit 0; }
cd "$ROOT"
git add -A
git -c user.name="yct4792-cpu" -c user.email="yct4792-cpu@users.noreply.github.com" commit -q -m "Edition $ID" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
git push -q origin HEAD:main
echo "published $ID"
