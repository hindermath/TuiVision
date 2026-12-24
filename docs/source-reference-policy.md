# Quellenreferenz-Policy / Source Reference Policy

<!-- source-reference-policy:begin -->
## Drei Achsen und fünf Rollen / Three axes and five roles

1. Akzeptierte TuiVision-Anforderungen, Spezifikationen, öffentliche Verträge
   und Tests sind die Norm für aktuelle Produktsemantik.
2. `magiblot/tvision` wird am freigegebenen Commit
   `af3a4295a88502aef39fc7e2b238c7d078d34688` und Tree
   `54d17f6848523c81c0225273e05324f6a201095c` zuerst als moderne
   Designreferenz geprüft. Es ist keine semantische Norm.
3. Borland-Dokumentation und `tv203s/` erklären historische Absicht,
   ursprüngliches Verhalten und Kompatibilitätsgrenzen.
4. Free Vision und Terminal.GUI sind unabhängige Vergleichsmeinungen.
5. `TVDEMOS/`, `TVFM/` und TuiVision-Beispiele sind Consumer-Evidence.

*Accepted TuiVision contracts define current product semantics. The pinned
Magiblot revision is reviewed first for modern design ideas but is not
normative. Borland and `tv203s/` define historical intent. Free Vision and
Terminal.GUI remain independent comparisons, while demos and examples provide
consumer evidence.*

## Verbindlicher Workflow / Required workflow

Bei materiell historisch berührten Änderungen gilt: aktuellen TuiVision-
Vertrag lesen; relevante Magiblot-Dateien am Pin prüfen; passende `tv203s`-
Implementierungen und erforderliche Header prüfen; Consumer und unabhängige
Implementierungen nur bei materieller Relevanz hinzuziehen; danach genau eine
Entscheidung dokumentieren: `AdoptModernization`,
`PreserveHistoricalIntent`, `IntentionalTuiVisionDeviation` oder `N/A`.

*For materially history-related changes, read the current TuiVision contract,
review relevant Magiblot files at the approved pin, review matching `tv203s`
implementations and required headers, consult consumers or independent
implementations when material, and record exactly one named disposition.*

## Konflikte, Provenienz und Gültigkeit / Conflicts, provenance, and validity

Quellenrang allein löst keinen Konflikt. Ein bestehender TuiVision-Vertrag gilt
bis zu seiner ausdrücklich genehmigten Änderung. Magiblot darf die moderne
Implementierungsform inspirieren, erzwingt aber keine C++-Vererbung, kein
Speicherlayout und keine Quelltextform. Materielle historische Abweichungen
werden sichtbar begründet.

Externe Checkouts bleiben außerhalb des verfolgten Repositorys. Gespeichert
werden nur Pin, Tree, geprüfte Pfade, Hashes, eigene Kurzfassungen und
Permalinks. Kopie, Übersetzung oder Vendorisierung externer Quellen ist nicht
Teil dieser Policy. Der Lizenzkontext ist `MultipartNotRepositoryWideMIT` und
wird nicht pauschal als repositoryweites MIT dargestellt.

Die Policy gilt `Prospective`. Abgeschlossene Evidence wird nicht rückwirkend
geöffnet. Re-Evaluation erfolgt nur bei `ChangedTuiVisionProductContract`,
`NewApprovedMagiblotPin` oder `MateriallyNewConsumerEvidence`. Ein neuer Pin
benötigt einen getrennten read-only Provenienz- und Delta-Review; bewegliche
Branches sind keine Evidence.

*Source rank alone never resolves a conflict. External checkouts stay outside
the tracked repository, source copying is excluded, and the multipart license
context is not simplified to repository-wide MIT. The policy is prospective;
only a changed product contract, a newly approved pin, or materially new
consumer evidence triggers re-evaluation.*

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

## Maschinenlesbare Norm / Machine-readable contract

`requirements/source-reference-policy.json` ist die kanonische
maschinenlesbare Fassung. Die Bash- und PowerShell-Einstiege unter `scripts/`
prüfen diese Datei und alle verpflichtenden Governance-Flächen fail-closed.

*The JSON policy is the canonical machine-readable form. The Bash and
PowerShell entry points validate it and every required governance surface
fail-closed.*
