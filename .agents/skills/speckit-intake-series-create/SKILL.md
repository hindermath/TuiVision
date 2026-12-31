---
name: speckit-intake-series-create
description: Create one traceable intake series from explicitly named existing intakes.
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: preset:intake-sequencing-governance
---

# Speckit Intake Series Create Skill

## User Input

```text
$ARGUMENTS
```

Create exactly one new series. Do not change intake content and do not start a
review or feature workflow.

1. Read repository guidance, sequencing policy, and every explicitly named
   target as strict UTF-8.
2. Refuse an existing active series. Never infer an update authority.
3. Present the exact target order, roles, normalized hashes, roots, typed edges,
   binding flags, lifecycle states, and evidence paths before writing.
4. Ask material questions one at a time. Do not guess a dependency, root,
   completion fact, or delivery authority.
5. Prepare manifest, receipt, operation journal, and learner-readable order
   document under repository-owned paths.
   Preserve the project's declared audience, language order, readability,
   first-use terminology, and prior-knowledge boundary. The order document
   must state dependencies, blockers, status, decisions, and next actions as
   text even when it also contains a diagram.
6. Validate paths, hashes, graph, lifecycle, and receipts in Bash and
   PowerShell before publishing any active file.
7. Publish all prepared files atomically. A failure leaves an explicit
   incomplete operation and no partially active series.
8. Finish with series ID, cardinalities, validation results, eligible targets,
   blockers, and exactly `$speckit-intake-series-status` as the next action.

## Geprüfte Vorgängerergebnisse / Verified predecessor outputs

DE: Prüfe vor jedem Wechsel und nach Unterbrechungen erneut die freigegebene Reihenfolge, verbindliche Vorgänger und Ergebnisse. Für geprüfte Übergaben im Manifest requireHandoffs auf true setzen. Binde je abgeschlossenem Ziel eine eigene Ergebnisdatei mit handoffPath relativ zum Repository und handoffSha256 über die Originalbytes. Bei ISG010 anhalten. Die Anzeige des nächsten Ziels erteilt keine Startfreigabe.

EN: Before every transition and after interruptions revalidate approved order, binding predecessors and outputs. Set requireHandoffs to true in the manifest for verified handoffs. Bind a distinct output per completed target using repository-relative handoffPath and handoffSha256 over raw bytes. Stop on ISG010. Showing the next eligible target never authorizes starting it.

## Gemeinsame Fachregeln / Shared requirements

DE: Nutze für jede gemeinsame Regel eine stabile ID, eine maßgebliche Quelle und deren
freigegebene Version mit SHA-256. Ordne jeder betroffenen Stufe die Regel-ID, den
anwendbaren Fall, den Sollwert und die Nachweisstelle zu. Änderungen machen die betroffenen
Prüfungen bis zur erneuten Bestätigung ungültig. Erhalte frühere Fassungen.

EN: Give each shared rule a stable ID, one authoritative source and its approved version
with SHA-256. Map each applicable step to the rule ID, case, expected value and evidence
location. Changes invalidate affected checks until reconfirmed. Preserve earlier versions.

## Übergabe prüfen / Verify handoff

DE: Setze bei autonomen Serien `requireHandoffs` beim Erstellen. Prüfe vor jedem Wechsel
alle direkten Vorgänger, deren aktuelle Übergabedateien, SHA-256, Review- und Ablaufstatus.
Sperre bei Abweichung die abhängigen Schritte. `next` bleibt lesend. Der beauftragte
Koordinator startet den eindeutig zulässigen Nachfolger nach erfolgreicher Prüfung im
freigegebenen Umfang selbst. Bei fehlendem Auftrag nur die nächste Aktion anzeigen.

EN: Set `requireHandoffs` when creating autonomous series. Before each transition check all
direct predecessors, current handoff files, SHA-256, review status and expiry. Hold
dependent steps on drift. `next` remains read-only. The authorized coordinator starts the
unique eligible successor automatically after validation within its mandate. Without
authority show only the next action.

## Nutzungshilfe / Reader help

DE: Abhängigkeiten und Reihenfolge vorhandener Arbeitsaufträge erklären, ohne ihre Arbeit zu starten. Diese Command-Erklärung ändert keine Berechtigungen oder Voraussetzungen.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-intake-sequencing-governance/blob/main/docs/user-guide.md).

EN: Explain dependencies and order of existing work requests without starting their work. This command explanation changes no authority or prerequisites.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-intake-sequencing-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.

DE: Bei gemeinsamen Regeln enthält `sharedRequirements` den relativen `path` und
`normalizedSha256`. Jedes Mitglied bindet denselben Wert in `sharedRequirementsSha256`.
Der Validator prüft die Bindung. Das fachliche Review bleibt erforderlich.

EN: For shared rules set `sharedRequirements` with relative `path` and
`normalizedSha256`. Set each member's `sharedRequirementsSha256` to that digest.
The validator checks this binding. Semantic review remains required.
