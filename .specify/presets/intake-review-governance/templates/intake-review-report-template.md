# Intake Review Report

## Identity

- Review ID:
- Mode:
- Policy:
- Outcome:
- Reviewed targets and normalized hashes:

## Findings

| ID | Severity | Category | Target | Disposition | Evidence |
|---|---|---|---|---|---|

## Questions And Decisions

| ID | Owner | Decision or answer | Evidence | Date |
|---|---|---|---|---|

## Coverage

Record individual dimensions, series relations, and campaign worker
applicability separately. Repeated worker use of one intake is not a repeated
semantic review.

## Residual Risk

`ReadyWithAcceptedRisks` requires a human owner, rationale, acceptance date,
evidence, and re-evaluation trigger for every Medium or Low risk. Autonomous
agents cannot accept risk.
Accepted results mark closed findings `Resolved` or `Remediated` and residual
findings `AcceptedRisk`; each residual finding has one matching risk entry with
the same ID and severity.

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
