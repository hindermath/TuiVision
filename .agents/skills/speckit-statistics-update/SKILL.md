---
name: speckit-statistics-update
description: Projektstatistik update / Project statistics update
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: preset:project-statistics-governance
---

# Speckit Statistics Update Skill

# Statistik update / Statistics update

DE: Verwende das ausdruecklich benannte Repository und den Kontext.
Default: `docs/project-statistics/config.json`. Pilotkontexte sind getrennt.
Nur mit aktuellem ausdruecklichem Auftrag. Zuerst Vorschau; bestehende Quellen und manuelle Abschnitte erhalten.
Auf macOS/Linux:
`bash .specify/presets/project-statistics-governance/scripts/project-statistics.sh update --repo . --config <config>`
Auf Windows:
`pwsh -NoProfile -File .specify/presets/project-statistics-governance/scripts/project-statistics.ps1 -Action Update -Repo . -Config <config>`

EN: Use the explicitly named repository and configuration. Do not shorten the
installed script paths. Require current explicit write authority and preview first; preserve existing sources and authored sections.
Report reproducibility separately from freshness, source revision, cutoff,
coverage and exact exit code. Missing tools or sources block; never install
tools, fetch history, stash, commit, push, merge or grant human approvals.
Reference estimates remain opt-in and are not measured AI productivity.
Follow the resolved `project-statistics-contract`.

## Messgrenzen / Measurement boundaries

DE: Ergänze den Laufbericht getrennt vom Git-Ledger um Lauf-, Worker-, Schritt- und
Versuchs-ID, Basis-Commit und Hash des uncommitteten Diffs. Trenne Produktarbeit von
generierten Nachweisen. Erfasse Start, Ende, aktive Intervalle, Wartezeiten, Prüfhalt,
Wiederholung mit Ursache und endgültigen Fehler jeweils gesondert. Bilde für die Gesamtdauer
die Vereinigung überlappender Intervalle und weise Worker-Zeit separat aus. Unbekannte
Zeiten bleiben offen. Zähle pro Schritt nur einen Abschluss. Eine Messkopie oder ein Commit
benötigt eigene Befugnis.

EN: In the run report, separately from the Git ledger, record run, worker, step and attempt
IDs, base commit and uncommitted diff digest. Separate product work from generated evidence.
Distinguish start, finish, active intervals, waiting, planned gates, retries with cause and
terminal failure. Use the union of overlapping intervals for total elapsed activity and show
worker time separately. Leave unknown times open. Count one completion per step. A
measurement copy or commit needs distinct authority.

## Nutzungshilfe / Reader help

DE: Reproduzierbare Projekttransparenz aus Git-Daten zeigen, nicht KI-Produktivität messen. Diese Command-Erklärung ändert keine Berechtigungen oder Voraussetzungen.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-project-statistics-governance/blob/main/docs/user-guide.md).

EN: Show reproducible project transparency from Git data, not measured AI productivity. This command explanation changes no authority or prerequisites.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-project-statistics-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.
