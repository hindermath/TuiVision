---
name: speckit-intake-series-update
description: Update one intake series with explicit authority and preserved lineage.
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: preset:intake-sequencing-governance
---

# Speckit Intake Series Update Skill

## User Input

```text
$ARGUMENTS
```

Update exactly one active series. Current explicit update authority is required.

1. Validate the accepted manifest and receipt before proposing changes.
2. Present exact target, order, root, edge, lifecycle, and evidence differences.
3. Refuse ambiguous facts and unrelated intake-content changes.
4. Archive the prior manifest and receipt byte-identically.
5. Prepare successor manifest, receipt, operation journal, and order document.
6. Bind the successor through `supersedes`, prior hashes, archive paths, and
   current authority evidence.
7. Run both validators before atomic publication.
8. Do not perform Intake Review or start downstream work.

Finish with changed cardinalities, archive evidence, validation results, and
exactly `$speckit-intake-series-status` as the next action.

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
