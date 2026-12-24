#!/usr/bin/env bash
# DE: Nur im separaten DocFX-Export verwenden. Die verwalteten Quellen bleiben unverändert.
# EN: Only for the disposable DocFX export. The managed sources remain unchanged.
set -euo pipefail

# DE: Nur versionierte Inhalte, ohne Zugangsdaten oder lokale Ausgaben.
# EN: Include only tracked content, without credentials or local output.
stage="$(mktemp -d)"
trap 'rm -rf -- "$stage"' EXIT
revision="$(git rev-parse --verify HEAD)"
git archive --format=tar "$revision" | tar -xf - -C "$stage"
cd "$stage"

# DE: Die Berichte verweisen auf Belege außerhalb der DocFX-Site. Nur im Export
# auf den gleichen Git-Stand verlinken. Lokale Dokumentationslinks bleiben lokal.
# EN: Link evidence outside the DocFX site to the same revision in the export
# only. Keep links between documentation pages local.
repo_url="https://github.com/hindermath/TuiVision/blob/$revision"
for page in docs/maintenance/tvision-draft-review{,-v3}/intake-review-report.md; do
  sed -e "s|](\.\./\.\./\.\./|]($repo_url/|g" \
      -e "s|](intake-review-|]($repo_url/${page%/*}/intake-review-|g" "$page" > "$page.tmp"
  mv "$page.tmp" "$page"
done
page=docs/maintenance/tvision-governance-adoption.md
sed -e "s|](\.\./\.\./|]($repo_url/|g" "$page" > "$page.tmp"
mv "$page.tmp" "$page"

# DE: DocFX braucht Dateiziele. Der Sammelband verlinkt alle zwölf Checklisten.
# EN: DocFX needs file targets. The compendium links all twelve checklists.
source_url='https://github.com/hindermath/home-baseline/blob/259eb5e782c87fe73b4cf6d529ec5db6112ada06'
for page in docs/secure-development/{README,praxisleitfaden-sichere-entwicklung,praxisleitfaden-sichere-entwicklung.en}.md; do
  sed -e 's|](checklisten/)|](Checklistensammelband_Sichere-Entwicklung.md)|g' \
      -e 's|](mitgeltende-dokumente/)|](mitgeltende-dokumente/README.md)|g' "$page" > "$page.tmp"
  mv "$page.tmp" "$page"
done
for page in docs/man/{resolve-model-routing,maintain-agentic-workspace}.1.md; do
  sed -e "s|](\.\./\.\./\.specify/presets/model-routing-governance/docs/automatic-discovery|]($source_url/.specify/presets/model-routing-governance/docs/automatic-discovery|g" \
      -e "s|](\.\./maintenance/container-delegation-2026-09-20.md)|]($source_url/docs/maintenance/container-delegation-2026-09-20.md)|g" "$page" > "$page.tmp"
  mv "$page.tmp" "$page"
done

# DE: Den gepinnten DocFX-Aufruf im Export ausführen und nur die fertige Site übernehmen.
# EN: Run the pinned DocFX command in the export and return only the finished site.
"$@"
cd - >/dev/null
mkdir -p _site
cp -R "$stage/_site/." _site/
