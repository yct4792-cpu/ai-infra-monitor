#!/usr/bin/env bash
# Weekly publish of AI Infra Monitor: file this week's company briefs, build, push.
# Usage: bash tools/weekly.sh editions/YYYY-MM-DD.json [push|-]
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ED="$1"; MODE="${2:-push}"
ok=0; fail=0
for f in "$ROOT"/briefs/incoming/*.json; do
  [ -e "$f" ] || continue
  out=$(python3 -I "$ROOT/tools/validate_co.py" "$f")
  if printf '%s' "$out" | grep -q '^OK'; then
    read -r T W < <(python3 -I -c "import json,sys;d=json.load(open(sys.argv[1]));print(d['ticker'],d['week_of'])" "$f")
    mkdir -p "$ROOT/briefs/$T"; mv "$f" "$ROOT/briefs/$T/$W.json"; ok=$((ok+1))
  else
    echo "$out"; fail=$((fail+1))
  fi
done
echo "briefs filed: $ok, failed (left in briefs/incoming): $fail"
set -e
[ -f "$ROOT/market/latest.json" ] && python3 -I "$ROOT/tools/apply_market.py" "$ED" || echo "no market data file: prices left as written"
bash "$ROOT/tools/update.sh" "$ED" "$MODE"
[ "$MODE" = "-" ] || echo "weekly published $(basename "$ED" .json): $ok briefs ($(ls "$ROOT"/briefs/*/*.json 2>/dev/null | xargs -r grep -l '"depth": *"short"' | wc -l) short in all weeks)"
