# Dokumentation je Feature / Documentation per feature

## Deutsch

Ein Worker bearbeitet einen Auftrag in einer eigenen Arbeitskopie. Der
Koordinator verarbeitet nur aktuelle Nachweise. Prüfe vor dem Start `requiredDocumentationWrites` gegen `documentationWrites`.
Verwende in jedem Projekt und neben dem Koordinator den zugehörigen
Autonomous-Prüfer mit `documentation-links`. Der Koordinator verwendet den Validator aus seiner
eigenen vertrauenswürdigen Installation.

1. Beginne mit der [Manifestvorlage](../templates/parallel-campaign-template.json).
   Trage pro Worker, bei [Serien](worker-series.md) pro Schritt, die geplanten
   Schreibpfade in `documentationWrites` ein. Verwende etwa
   `["README.md", "docs/start.md"]` oder `[]` ohne geplante Dokumentänderung.
   Nenne vollständige relative Dateipfade ohne Platzhalter, Links oder
   übergeordnete Ordner. Der Koordinator führt Arbeiten am gleichen Pfad im selben Repository
   nacheinander aus. Ein Eintrag erteilt keine Schreibrechte. Prüfe das
   Manifest mit [Validate](getting-started.md), bevor du Start freigibst.
2. Prüfe beim Planen und erneut am fertigen Unterschied zum Start-Commit
   Einstieg, Anleitungen, Verweise, Beispiele, Sprachpartner und gemeinsame
   Dokumente. Der Start-Commit ist der vom Koordinator übergebene
   `{baseCommit}`. Halte pro Änderung im eigenen Feature-Ordner in
   `documentation-impact.json` eine Entscheidung fest. `UpdateRequired`
   verlangt aktuelle Dokumente, `GeneratedUpdate` auch Quelle und Erzeuger.
   `NoUpdateRequired` begründet den Verzicht. `FollowUp` benennt
   Verantwortung, Risiko, Frist, Auslöser, Nachweis und Auftragsgrenze.
   Sicherheits-, Bedien- und inkompatible Änderungen brauchen dann eine
   ausdrückliche Risikoannahme. Erfasse geänderte und geprüfte Dokumente,
   Prüfungen und Ergebnisse gemäß Autonomous 1.2.
3. Binde den Nachweis über die SHA-256-Prüfsumme der unveränderten Dateibytes
   im Autonomous-Zustand als `documentationImpact.sha256` mit `Verified`
   und im [Ergebnis 1.2](../templates/parallel-worker-result-template.json)
   als `documentationImpactSha256`. Bei Serien zählt die gesamte Änderung
   seit dem Start einschließlich früherer Ergebnisse. Nur den aktuellen
   Zustand und den aktuellen Nachweis auslassen. Frühere Dokumentstände
   und Nachweise bleiben unverändert. Plane für spätere Überarbeitungen
   ein neues Feature mit neuem Ausgangsstand.
4. Lies mit Status die `documentationReview`. Bei Resume bleiben gültige
   Schritte erhalten. Fehlende, veränderte oder widersprüchliche Belege
   sperren die Übergabe oder den Abschluss. Stelle geprüfte Bytes wieder
   her oder plane die betroffenen Arbeiten mit neuem Auftrag. Ersetze nie
   nur die Prüfsumme. Wiederhole die [Konsolidierung](consolidation-and-recovery.md)
   erst nach Klärung. Vergleiche gemeinsame Dokumente, relative Verweise
   und die Leserpfade im zusammengeführten Projekt. Die technische Prüfung
   erfasst Dateipfade und Prüfsummen. Fachliche Richtigkeit, Sprungmarken,
   externe Ziele und persönliche Abnahme prüfst du separat.

## English

A worker processes an assignment in its own worktree. The coordinator accepts
current evidence only. Check `requiredDocumentationWrites` against `documentationWrites`.
Use the matching Autonomous validator with `documentation-links` enabled
in each project and beside the coordinator. The coordinator uses the
validator from its own trusted installation.

1. Start with the [manifest template](../templates/parallel-campaign-template.json).
   Declare `documentationWrites` for each worker or each [series](worker-series.md)
   step. Use `["README.md", "docs/start.md"]` or `[]` for no planned
   documentation changes. Use exact relative file paths without patterns,
   links or parent segments. The coordinator serializes work on matching
   paths in one repository. A declaration grants no write permission. Run
   [Validate](getting-started.md) before authorizing Start.
2. Review entry points, guides, links, examples, language partners and
   shared documents during planning and against the final diff from the
   coordinator's `{baseCommit}`. Record one decision per change in the
   feature's `documentation-impact.json`. Use `UpdateRequired` for updated
   documents or `GeneratedUpdate` with source and renderer.
   Explain `NoUpdateRequired`. For `FollowUp` give owner, risk, deadline,
   trigger, evidence and scope boundary. Security, usage and breaking
   changes also require explicit risk acceptance for deferral. Record
   changed and reviewed documents, checks and results under Autonomous 1.2.
3. Bind the SHA-256 digest of the original record bytes to
   `documentationImpact.sha256` with `Verified` in Autonomous state and to
   `documentationImpactSha256` in [result 1.2](../templates/parallel-worker-result-template.json).
   Series use the cumulative diff including earlier results. Exclude only the
   current state and record. Preserve earlier documents and evidence. Plan
   later revisions as a new feature with a new base.
4. Read `documentationReview` with Status. Resume retains valid steps.
   Missing, stale or contradictory evidence blocks handoff or completion.
   Restore the reviewed bytes or replan affected work with new authority.
   Never just replace a digest. Retry [consolidation](consolidation-and-recovery.md)
   after resolution. Compare shared documents, relative links and reader
   paths in the integrated project. Technical checks cover file paths and
   hashes. Review semantic accuracy, anchors, external targets and personal
   acceptance separately.

## Dokumente vor der Übergabe / Documents before handoff

DE: Vergleiche bei Planung und Abschluss alle Leserwege mit dem Gesamtdiff seit dem
gebundenen Start. Je betroffenem Pfad genau ein Eigentümer in `affectedDocuments`. Ein
Eintrag in `reviewedDocuments` ist nur eine Prüfung. Geänderte Quelle separat als
`UpdateRequired` führen. Für `GeneratedUpdate` nur Ausgaben angeben, die Quelle in
`generatedSource.path` referenzieren. Nach dem Rendern Ausgabe neu lesen, Hash und relative
Ziele prüfen. Fehlende, ignorierte oder doppelt zugeordnete Pflichtdateien sperren die
Übergabe.

Prüfe Beispiele vom dokumentierten Startordner aus mit den ausgelieferten Dateien.
Vergleiche Ergebnis, Fehler, Korrektur und Ende. Protokolliere die beobachteten Werte. Nutze
vor jeder Übergabe dieselbe vertrauenswürdige 1.2-Prüfung wie beim Abschluss. Bei Korrektur
nur betroffene Prüfungen und Abhängigkeiten in einer neuen, separat autorisierten Kopie
unabhängig wiederholen. Originalstatus und Quittungen erhalten. Neue ID mit Vorgänger-ID,
Hash, Basis, Umfang und Anlass verknüpfen.

EN: At planning and closeout check reader paths against the cumulative diff from the bound
base. Assign one owner per affected path in `affectedDocuments`. Listing a file in
`reviewedDocuments` only records inspection. Give each edited source its own
`UpdateRequired` decision. List only outputs under `GeneratedUpdate` and reference the
source in `generatedSource.path`. Reopen rendered files, verify hashes and relative targets.
Missing, ignored or multiply assigned required files block handoff.

Exercise examples from the documented starting directory against shipped files. Record
observed success, error, correction and exit. Before each handoff use the same trusted 1.2
check as at closeout. For corrections independently repeat affected checks and their
dependants in a fresh, separately authorized copy. Preserve the original status and
receipts. Link the new ID to the former ID, digest, base, scope and reason.
