## Parallele autonome Lauf-Governance / Parallel Autonomous Run Governance

For schema-1.2 campaigns, enforce an active `intakeReview` gate before creating
worktrees. One semantic target review may cover byte-equivalent repeated worker
inputs, but every worker still needs an applicability row.

### Deutsch / German

- Eine Kampagne koordiniert bestehende autonome Einzellaeufe und ersetzt nicht
  deren Zustands-, Evidenz- oder Berechtigungsvertraege.
- Je Kampagne und Worker unveraenderliche UUIDs sowie getrennte Branches und
  Worktrees verwenden.
- Das deklarierte Parallelitaetslimit niemals ueberschreiten.
- Runner als Executable plus Argument-Array ohne Shell-Auswertung ausfuehren.
- Worker-spezifische Runner-Profile duerfen das Kampagnenprofil ueberschreiben.
- Ihre stabile Routing-Rolle muss zur Worker- oder Kampagnenrolle passen.
- Bei `fail-closed` Modell, Reasoning-Aufwand und read-only Preflight
  verbindlich pruefen. Bei Abweichung den Worker vor Prozessstart blockieren.
- Bei normalen Worker-Fehlern unabhaengige Worker bis zur sicheren Grenze
  weiterlaufen lassen; abhaengige Nachfolger ohne Handoff blockieren.
- Alternative Loesungen brauchen vor der Konsolidierung eine menschliche
  Auswahl.
- Vor jedem Merge Providerzustand, exakten Head, Reviews und Check-Policy
  pruefen. Teilmerges checkpointen und bei Resume nicht wiederholen.
- Post-Merge-Aktionen duerfen nur aus dem geprueften Kampagnenmanifest stammen.
- Installation erteilt keine Ausfuehrungs-, Remote-, Merge-, Bypass-,
  Abbruch-, Secret- oder Provider-Administrationsberechtigung.

### Englisch / English

- Treat a campaign as coordination over existing autonomous single runs, not as
  a replacement for their state, evidence, or permission contracts.
- Use one immutable campaign ID and one immutable run ID per worker.
- Give every worker a separate branch and Git worktree.
- Never exceed the campaign concurrency limit.
- Execute runner profiles as executable plus argument array; never use shell
  evaluation for manifest content.
- Let unrelated workers reach a safe boundary after an ordinary worker failure.
  Block pipeline descendants whose required handoff is missing.
- Stop new scheduling after a campaign-integrity, security, permission, or
  evidence-integrity failure.
- Alternative solutions require explicit human selection before consolidation.
- `MergeAndSync` campaigns publish workers first, then cross the all-ready
  barrier before the first merge.
- Allow per-worker runner profiles with campaign fallback. Report model and
  reasoning only when explicitly declared. Require the profile's stable routing
  role to match the worker or campaign role.
- For `fail-closed`, require model, reasoning effort, and a successful read-only
  preflight before starting the worker. Never select a silent fallback profile.
- Before every merge, validate provider state, exact head, current reviews, and
  check policy. Checkpoint partial merges and do not repeat verified merges.
- Execute post-merge actions only when they are declared in the reviewed
  campaign manifest.
- Installation grants no autonomous execution, remote write, merge, bypass,
  cancellation, secret, or provider-administration authority.
- Every worker inherits the accepted project's learner and accessibility
  policy. Consolidation must prove that audience, language order, readability,
  first-use terminology, prior-knowledge limits, and text-first dependency,
  status, decision, and next-action information were preserved. Campaign
  coordination must not replace these rules with provider-specific defaults.

## Optionale lokale Serie / Optional local series

Je Schritt `runId`, `featureInput`, `normalizedSha256`, `handoffPath` und
gegebenenfalls `handoffFiles` sowie `resourceKey` angeben. Vorgänger,
Versuch, Status, Werkzeug, Ergebnis und Rohprüfwerte getrennt belegen.
In `LocalImplementation` bleiben alle Schritte im selben Arbeitsordner.
Persönliche Abnahme, Veröffentlichung und Bereinigung separat entscheiden.

Per step supply `runId`, `featureInput`, `normalizedSha256`, `handoffPath`
and optional `handoffFiles` and `resourceKey`. Record predecessor, attempt,
status, tool, result and raw digests separately. In `LocalImplementation`
all steps share one worktree. Keep human acceptance, publication and cleanup
separate.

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
