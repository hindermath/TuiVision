# Intake Review Checklist

## Single Intake

- [ ] Identity, audience, goal, scope, and non-goals are explicit.
- [ ] Assumed prior knowledge is explicit; Spec Kit experience is not silently
      assumed for first-time learner audiences.
- [ ] Technical and workflow terms are explained on first use at the declared
      readability level and in the project language order.
- [ ] Dependencies, status, decisions, and next actions are understandable as
      ordered text and do not rely only on colour, diagrams, or visual position.
- [ ] Requirements are atomic, testable, and free of conflicting modal terms.
- [ ] Acceptance criteria and validation evidence are measurable.
- [ ] Dependencies, ordering, authority, delivery, risks, and follow-ups are explicit.
- [ ] Security, privacy, accessibility, platform, and supply-chain applicability is decided.
- [ ] References and embedded Specify/Autonomous prompts match the normative text.
- [ ] No credentials, secrets, unnecessary personal data, or binary content is present.

## Series

- [ ] Schema-2.0 documentation language is explicit and independent of
      implementation language and locale.
- [ ] Naming profile, four portable roles, six collection paths, canonical
      index, bounded aliases, and computed inventory agree.
- [ ] Every active intake occurs once in the configured Series with a current
      normalized SHA-256; exactly one candidate is `Eligible` in an active delivery series, none in a `Completed` series.
- [ ] IDs, order, dependency graph, handoffs, and future-scope boundaries are consistent.
- [ ] Schema 1.1 binds the repository-relative request path and normalized SHA-256.
- [ ] Every target occurs exactly once in `orderedTargetPaths`.
- [ ] Declared roots equal the graph's zero-indegree targets.
- [ ] Every non-root has an incoming edge; edges are unique, known, ordered, and acyclic.
- [ ] No unexplained gap, overlap, duplicate ownership, or terminology drift remains.
- [ ] Shared invariants are stated once and consumed consistently.

## Campaign

- [ ] Every `featureInput` exists and has one current target review.
- [ ] Every worker has an applicability row; duplicate intake use reuses semantic review.
- [ ] Manifest DAG, base refs, repositories, runner constraints, and intake ordering agree.
- [ ] Operator exceptions are separate, explicitly owned, dated, justified, and expiring.

## Abgeschlossene Serien / Completed Series

`Completed`-Mitglieder liegen in der konfigurierten Archivsammlung. Noch
nicht abgeschlossene Serienmitglieder liegen in der aktiven Sammlung;
Backlog und History sind keine ausfuehrbaren Serienquellen. Eine laufende
Serie darf archivierte Vorgaenger enthalten. Eine abgeschlossene Serie
behaelt ihre Mitglieder und hat null `Eligible`-Ziele (`eligibleCandidate: N/A`).

`activeIntakeCount` zaehlt die physischen passenden Dateien direkt in der
aktiven Sammlung; das zusaetzliche Feld `activeSeriesTargetCount` zaehlt nur
aktive Serienmitglieder. `seriesTargetCount` umfasst auch archivierte Mitglieder.
`SeriesManifest` erlaubt eigenstaendige aktive Intakes ausserhalb der Serie.
Ein fehlendes leeres Aktivverzeichnis zaehlt dort als null; ein Dateipfad statt
eines Verzeichnisses bleibt ungueltig. `DirectoryStrict` verlangt das aktive
Verzeichnis und gleicht dessen Bestand mit den aktiven Serienmitgliedern ab.

Die Pruefung meldet Status-/Ablagewidersprueche als `RIG017`, verschiebt aber
keine Dateien. Eine Korrektur benoetigt einen eigenen Aenderungsauftrag.

*Completed members belong to the configured archive. Non-completed members
belong to the active collection; backlog and history are not executable
sources. Active series may retain archived predecessors. Completed series
retain all members and expose no eligible candidate. Physical active files,
active series members, and all series members have separate counts.
SeriesManifest permits standalone active intakes and an absent empty active
directory. DirectoryStrict requires that directory and compares its contents
with active series members. RIG017 reports lifecycle mismatches without moving
files or granting repair authority.*

## Physische Pfadgrenzen / Physical path boundaries

DE: Collection-Pfade muessen sich auf unterschiedliche Orte innerhalb des
Repositories aufloesen. Ein aktives Ziel darf auch ueber Symlinks nicht im Archiv
liegen. Unbekannte Serien- oder Zielzustaende sind Fehler. Bestehende Receipt-Ziele
und Repository-Dateiquellen werden vor dem Lesen einschliesslich ihrer
Elternverzeichnisse auf Containment geprueft. Ein Fehler erteilt keine Reparatur-
oder Ausfuehrungsbefugnis und aendert keine historische Evidence.

EN: Collection paths must resolve to distinct in-repository locations. An active
target cannot reside in the archive through a symlink. Unknown series or target
states are errors. Existing receipt targets and repository file sources undergo
containment checks, including parent directories, before reading. A failure
grants no repair/execution authority and changes no historical evidence.

## Konsistenz zwischen Schnittstellen / Consistency across interfaces

DE: Vergleiche pro Anforderung die Voraussetzungen, Grenzwerte, erwarteten Ergebnisse und Korrekturschritte aller betroffenen Schnittstellen. Belege Widersprüche mit beiden Fundstellen. Fehlt ein prüfbares Abnahmekriterium oder ist ein Unterschied ungeklärt, fordere eine fachliche Entscheidung an. Lege keine Regel selbst fest.

EN: Compare prerequisites, boundaries, expected outcomes and recovery steps for each affected interface. Cite both sources of a contradiction. Request a domain decision for an unexplained difference or a missing testable acceptance criterion. Never choose the business rule automatically.

- [ ] DE: Anforderung · Schnittstelle · Eingabe · Soll · Fehler · Wiederholung · Fundstellen · Entscheidung. Schließt ein Weg die Grenze ein und der andere sie aus, ist vor der Freigabe zu klären, ob der Unterschied gewollt ist.
- [ ] EN: Requirement · interface · input · expected result · error · retry · sources · decision. If one path includes the boundary and another excludes it, resolve the difference before approval.

## Gemeinsame Fachregeln / Shared requirements

DE: Nutze für jede gemeinsame Regel eine stabile ID, eine maßgebliche Quelle und deren
freigegebene Version mit SHA-256. Ordne jeder betroffenen Stufe die Regel-ID, den
anwendbaren Fall, den Sollwert und die Nachweisstelle zu. Änderungen machen die betroffenen
Prüfungen bis zur erneuten Bestätigung ungültig. Erhalte frühere Fassungen.

EN: Give each shared rule a stable ID, one authoritative source and its approved version
with SHA-256. Map each applicable step to the rule ID, case, expected value and evidence
location. Changes invalidate affected checks until reconfirmed. Preserve earlier versions.

## Serienabgleich / Series comparison

DE: Erstelle je Regel eine Zeile mit allen betroffenen Stufen als Spalten. Vergleiche
Quelle, Grenzwerte, Fehlerreaktion, Korrektur und Wiederanlauf mit jedem Lastenheft, der
Prüfliste und den eingebetteten Aufträgen. Fehlende, doppelte, übersprungene oder
widersprüchliche Fälle blockieren die Serie. Benenne beide Fundstellen und die kleinste
nötige Nachprüfung. Ein Einzelreview belegt nur die geprüfte Spalte.

EN: Build one row per rule with columns for applicable steps. Compare source, boundaries,
error behavior, correction and restart against every intake, checklist and embedded prompt.
Missing, duplicate, skipped or conflicting cases block the series. Cite both locations and
the smallest necessary recheck. An individual review covers only its column.

## Nutzungshilfe / Reader help

DE: Einen bestehenden Arbeitsauftrag fachlich prüfen, ohne ihn still zu reparieren. Diese Vorlage ist ein auszufüllender Starter, kein bestandener Nachweis. Vorhandene passende Evidence weiterverwenden.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-intake-review-governance/blob/main/docs/user-guide.md).

EN: Assess an existing work request without silently repairing it. This template is a starter to complete, not passed evidence. Reuse suitable existing evidence.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-intake-review-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.
