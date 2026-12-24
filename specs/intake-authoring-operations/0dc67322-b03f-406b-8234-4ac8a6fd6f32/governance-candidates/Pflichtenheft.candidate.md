# Pflichtenheft: TuiVision

## Zweck / Purpose

TuiVision ist eine moderne, idiomatische C#/.NET-11-Umsetzung der im
Konformitätsprofil vereinbarten tvision-Bedien-, Komponenten- und API-Verträge. Historische Quellen erklären Absicht und Verträge, werden aber
nicht mechanisch kopiert. Das Framework verwendet C# mit gekapselten, begründeten OS-Aufrufen,
ist plattformbewusst, testbar, dokumentiert und für Lernende zugänglich.

*TuiVision is a modern, idiomatic C#/.NET 11 implementation of the tvision
interaction, component, and API contracts agreed in its conformance profile. Historical sources explain intent and contracts but are not copied
mechanically. The framework uses C# with justified encapsulated OS calls and remains platform-aware, testable,
documented, and accessible to learners.*

## Normative Baseline / Normative Baseline

Die vor der Intake-Konsolidierung gültige vollständige Fassung ist bytegleich
archiviert:

- `requirements/baseline/Pflichtenheft.pre-intake-split.2026-07-26.md`

Ihre 167 atomisierten Checklist-Aussagen, Evidence und Restlücken sind hier
klassifiziert:

- `specs/requirements-reconciliation-20260726/requirements-coverage.json`
- `specs/requirements-reconciliation-20260726/reconciliation-report.md`

Die Baseline wird nicht mehr als parallele Fortschrittsliste bearbeitet.
Produktfortschritt folgt ausschließlich aus Feature-Evidence,
Intake-Receipts und dem Serien-Lifecycle.

<!-- source-reference-policy:begin -->
## Drei-Achsen-Quellenpolicy / Three-Axis Source Reference Policy

Aktuelle TuiVision-Anforderungen, Spezifikationen, Public Contracts und Tests
sind die Produktnorm. Bei historisch berührten Änderungen wird
`magiblot/tvision` zuerst als moderne, nicht normative Designreferenz am Commit
`af3a4295a88502aef39fc7e2b238c7d078d34688` und Tree
`54d17f6848523c81c0225273e05324f6a201095c` geprüft; Borland und `tv203s/`
bestimmen historische Absicht. Vergleichs- und Consumer-Evidence bleiben
eigenständige Rollen. Die Entscheidung lautet genau `AdoptModernization`,
`PreserveHistoricalIntent`, `IntentionalTuiVisionDeviation` oder `N/A`.

Quellenrang allein löst keinen Konflikt. Externe Checkouts und Quellkopien
bleiben außerhalb des Repositorys; der Lizenzstatus lautet
`MultipartNotRepositoryWideMIT`. Die Policy gilt `Prospective`; nur geänderte
TuiVision-Verträge, ein neuer freigegebener Magiblot-Pin oder materiell neue
Consumer-Evidence lösen eine Re-Evaluation aus. Bewegliche Branches sind keine
Evidence.

*Current TuiVision contracts remain normative. The exact Magiblot pin is
reviewed first for modern design without replacing historical or consumer
evidence. The no-copy policy applies prospectively with three closed triggers.*

### TuiVision-Konformitätsprofil / TuiVision conformance profile

Das Profil `requirements/tvision-conformance-profile.json` überführt ausgewählte
Verhaltens-, Komponenten- und API-Verträge des freigegebenen Pins in eigene
TuiVision-Anforderungen. Der externe Quellbestand bleibt als Ganzes nicht normativ.
Geänderte Produktverträge lösen eine Neubewertung bisher akzeptierter Abweichungen
im betroffenen Umfang aus. Begründete C#-Anpassungen bleiben möglich.

The profile imports selected pinned behavior, component, and API contracts as
TuiVision requirements without making all upstream source normative. Changed
product contracts trigger reassessment of earlier deviations in the affected
scope. Justified C# adaptations remain possible.

DE: Terminal.Gui v2.6.0 (Commit `5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118`,
Tree `15570a1bea3ac58f7d97ea0cba977bcca15e29c5`) dient dem technischen Vergleich der
.NET-Plattformanbindung. Treiberwahl und Größenwechsel am Zielhost belegen.
Audit 029 zu v1.9.0 bleibt historisch. Keine Übernahme als Produkt-API oder Laufzeitabhängigkeit.

EN: Use the pinned Terminal.Gui v2.6.0 revision for .NET platform comparison.
Verify driver selection and resize on each target host. Keep audit 029 on v1.9.0
as history. This does not import a product API or a runtime dependency.
<!-- source-reference-policy:end -->

## Verbindliche Produktregeln / Binding Product Rules

- C# 15/.NET 11, idiomatische C#-Architektur, gekapselte OS-Aufrufe und keine native tvision-Pflichtbibliothek.
- Historische Quellen unter `tv203s/`, `TVDEMOS/` und `TVFM/` bleiben
  read-only Referenzen.
- Öffentliche APIs besitzen vollständige XML-Dokumentation.
- Nicht triviale Logik wird auf didaktischen Kommentarwert geprüft.
- Pflichtgates umfassen Release-Build, Tests, fünf Assembly-scharfe
  Coverage-Schwellen, Formatierung, DocFX/A11Y und relevante Plattformgates.
- Lernmaterial ist German-first/English-second auf CEFR-B2-Niveau und
  text-first nach `Programmierung #include<everyone>`.
- Runtime-, API-, Paket- oder Scope-Änderungen benötigen einen autorisierten
  aktiven Intake und vollständigen Spec-Kit-Zyklus.

## Priorisierte Abarbeitung / Prioritized delivery

>>> NAECHSTER SCHRITT <<<
Die veröffentlichte neue Reihe seriengebunden prüfen; erst danach das erste
Ziel gemäß Intake Review und ausdrücklichem Feature-Auftrag starten.
Review the published new series; start its first target only after Intake Review
and explicit feature authority.

Die neue Reihe `tvision-realignment` besitzt Vorrang. Ihr kanonisches Manifest ist
`requirements/intakes/series/tvision-realignment/manifest.json`.
The new series takes priority; its canonical manifest is the named path.

## Bisherige Delivery und offener Evidence-Auftrag / Earlier delivery and open evidence task

- Aktive Intakes: `requirements/intakes/active/`
- Abgeschlossene Serie / Completed series:
  `requirements/intakes/series/tui-vision-delivery/manifest.json`
- Lesbare Reihenfolge: `Lastenheft_Abarbeitungsreihenfolge.md`
- Abgeschlossene Intakes: `requirements/intakes/archive/`
- Nicht blockierender Backlog: `requirements/intakes/backlog/`

Die zehnteilige Serie `tui-vision-delivery` sowie der unabhängige
Evidence-Qualitätsaudit in Feature 047 sind abgeschlossen. Der weiterhin offene
Follow-up-Intake ist
`requirements/intakes/active/Lastenheft_25_Feature046-Evidence-Provenance-Closure.md`.
Er bleibt als nachrangiger offener Auftrag für `EQA002`, `EQA004` und `EQA010` erhalten; die Folge-Intakes für
die übrigen Findings werden erst nach dem jeweils abgeschlossenen Vorgänger
angelegt. Diese Reihenfolge autorisiert keinen impliziten Specify-,
Implementierungs- oder Remote-Schritt.

*The ten-part `tui-vision-delivery` series and the independent evidence-quality
audit in Feature 047 are complete. The retained open follow-up intake is
`requirements/intakes/active/Lastenheft_25_Feature046-Evidence-Provenance-Closure.md`.
It remains a lower-priority open task for `EQA002`, `EQA004`, and `EQA010`; later finding intakes are
created only after their predecessor is complete. This ordering grants no
implicit specification, implementation, or remote authority.*

## Änderungskontrolle / Change Control

Aktive Lastenhefte werden nur mit den Intake-Authoring-Befehlen geändert.
Reihenfolge, Abhängigkeiten und Lifecycle werden nur über Intake Sequencing
gepflegt. Die Root-Indizes sind erzeugte Ansichten und keine unabhängigen
Entscheidungsquellen.
