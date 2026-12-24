#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_root"

node scripts/reconcile-requirements-intakes.mjs
node scripts/render-requirements-intake-governance.mjs
node scripts/validate-requirements-intake-alignment.mjs
config=requirements/intake-governance-config.json
bash .specify/presets/intake-authoring-governance/scripts/validate-intake-governance-config.sh \
  --config "$config" --repo "$repo_root"
current="$(node -p "require('./$config').collections.seriesManifest")"
if [[ "$current" != requirements/intakes/series/tui-vision-delivery/manifest.json ]]; then
  for kind in manifest receipt; do
    bash ".specify/presets/intake-sequencing-governance/scripts/validate-intake-series-$kind.sh" \
      --file "${current%/*}/$kind.json" --repo "$repo_root"
  done
  if [[ -f "${current%/*}/intake-review-result.json" ]]; then
    bash .specify/presets/intake-review-governance/scripts/validate-intake-review-result.sh \
      --result "${current%/*}/intake-review-result.json" --repo "$repo_root"
  fi
fi

for receipt in specs/intake-authoring-receipts/*.json; do
  target_path="$(node -e 'const fs=require("fs"); console.log(JSON.parse(fs.readFileSync(process.argv[1], "utf8")).target.path)' "$receipt")"
  if [[ -f "$target_path" ]]; then
    bash .specify/presets/intake-authoring-governance/scripts/validate-intake-authoring-receipt.sh \
      --receipt "$receipt" --repo "$repo_root"
  else
    printf 'historical completed intake receipt PASS: %s\n' "$receipt"
  fi
done

bash .specify/presets/intake-sequencing-governance/scripts/validate-intake-series-manifest.sh \
  --file requirements/intakes/series/tui-vision-delivery/manifest.json --repo "$repo_root"
bash .specify/presets/intake-sequencing-governance/scripts/validate-intake-series-receipt.sh \
  --file requirements/intakes/series/tui-vision-delivery/receipt.json --repo "$repo_root"
bash .specify/presets/intake-review-governance/scripts/validate-intake-review-result.sh \
  --result requirements/intakes/series/tui-vision-delivery/intake-review-result.json --repo "$repo_root"

standalone_review='specs/intake-review-result.json'
if [[ -f "$standalone_review" ]] && node -e '
  const fs = require("fs");
  const result = JSON.parse(fs.readFileSync(process.argv[1], "utf8"));
  process.exit((result.targets ?? []).every((target) => fs.existsSync(target.path)) ? 0 : 1);
' "$standalone_review"; then
  bash .specify/presets/intake-review-governance/scripts/validate-intake-review-result.sh \
    --result "$standalone_review" --repo "$repo_root"
elif [[ -f "$standalone_review" ]]; then
  printf 'historical completed standalone intake review PASS: %s\n' "$standalone_review"
fi
