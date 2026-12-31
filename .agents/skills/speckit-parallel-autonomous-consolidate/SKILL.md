---
name: speckit-parallel-autonomous-consolidate
description: Consolidate campaign results under explicit current authority.
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: preset:parallel-autonomous-run-governance
---

# Speckit Parallel Autonomous Consolidate Skill

For `AlternativeSolutions`, require a named human-selected worker and reject
automatic scoring or merging of several candidates.

For `MergeAndSync`, require every eligible worker to be `ReadyForMerge` with an
exact reviewed head, passing required checks, no actionable review thread, and
current explicit merge authority. Cross the all-ready barrier before the first
merge. Use a provider-bound preflight contract for open/not-draft state, exact
head, mergeability, current change requests and threads, and check policy.
Revalidate all remaining direct or stacked PR bases after every merge.

Checkpoint every verified merge. On resume, skip verified merged workers and
adopt an externally merged exact head. Drift becomes `NeedsRevalidation`.
Honor cooperative stop between operations. Execute only manifest-declared,
idempotent post-merge actions. Set `Completed` only after merge,
synchronization, post-merge work, and final validation all succeed. Never
claim cross-repository atomicity.

*DE: Teilmerges sind fortsetzbar. Worker-Handoffs duerfen keine
Post-Merge-Kommandos definieren.*

## Nutzungshilfe / Reader help

DE: Mehrere autorisierte Feature-Läufe mit getrennten Arbeitskopien koordinieren. Diese Command-Erklärung ändert keine Berechtigungen oder Voraussetzungen.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-parallel-autonomous-run-governance/blob/main/docs/user-guide.md).

EN: Coordinate multiple authorized feature runs with isolated working copies. This command explanation changes no authority or prerequisites.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-parallel-autonomous-run-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.

## Optionale Feature-Prüfung / Optional feature gate

Falls das vertrauenswürdige Projektprofil `security-scan-governance` aktiviert,
vor der Implementierung `speckit.security-scan-status` aufrufen. Bei fehlendem
Preset anhalten. Nach den Funktionstests jedes Features, auch bei
`LocalImplementation`, den aktuellen Stand über `speckit.security-scan` erfassen.
Den Befehl `speckit.security-scan-review` als Pflichtprüfung mit den Tokens
`Test-FeatureEvidence` und `review` deklarieren. Nur ein aktuelles `Pass`
erlaubt Abschluss und abhängige Übergabe. Ergebnis außerhalb des Prüfumfangs
unveränderlich ablegen und über `handoffPath` und `handoffSha256` referenzieren.
Vor Fortsetzung Vorgänger, Prüfsumme, Gültigkeit und Ausgangsstand prüfen.
Bei Änderungen und vor dem Merge den gemeinsamen PR-Stand neu bewerten.
Kein Admin-Bypass für technische Befunde. Ohne aktiviertes Profil bleiben
bestehende Regeln unverändert.
Bei ausstehenden Nachweisen nur abhängige Worker pausieren. Unabhängige
Serien dürfen fortfahren. Übergreifende Integritäts- und Sicherheitsstopps
bleiben verbindlich. Im Worker-Beleg die Prüfsumme mitführen und bei
Konsolidierung das Gesamtergebnis erneut prüfen.

When the trusted project profile enables `security-scan-governance`, run
`speckit.security-scan-status` before implementation. Stop if the preset is
missing. After functional tests for every feature, including
`LocalImplementation`, request the current subject via `speckit.security-scan`.
Declare `speckit.security-scan-review` as a required gate with command tokens
`Test-FeatureEvidence` and `review`. Only a current `Pass` permits completion
and dependent handoff. Store the immutable review outside the subject and
reference it through `handoffPath` and `handoffSha256`. On resume check
predecessor, digest, expiry and starting state. Reassess the combined PR
head after changes and before merge. No admin bypass for technical findings.
Existing rules remain unchanged without this profile.
Pause descendants for pending receipts. Independent series may continue.
Campaign-wide integrity and security stops still apply. Carry the digest
in worker evidence and check the combined result at consolidation.

## Dokumentationsprüfung / Documentation review

DE: Vor dem Start je Worker oder Serienschritt `documentationWrites` angeben.
Gleiche Pfade nacheinander bearbeiten. Je Feature `documentation-impact.json`
bei der Planung und am fertigen Diff prüfen. Entscheidung, betroffene und
geprüfte Dokumente, Tests und offene Aufgaben festhalten. Ergebnis 1.2 über
`documentationImpactSha256` binden. Bei Resume gültige Versuche erhalten.
Vor Übergabe und Konsolidierung gemeinsame Dateien und Verweise erneut prüfen.
Bei fehlenden, widersprüchlichen oder veralteten Belegen anhalten.

EN: Declare `documentationWrites` per worker or series step before launch.
Serialize overlapping paths. Review each feature's `documentation-impact.json`
during planning and against the final diff. Record the decision, changed and
reviewed documents, checks and follow-ups. Bind result 1.2 using
`documentationImpactSha256`. Preserve valid attempts on resume. Recheck
shared files and references before handoff and consolidation. Stop on
missing, contradictory or stale evidence.
