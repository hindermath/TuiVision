# TVR01–TVR08 lokal aktiviert / TVR01–TVR08 activated locally

**24.12.2026 · Serienprüfung bestanden (`Ready`).** Alle acht Lastenhefte sind veröffentlicht.
TVR01 benötigt einen separaten Auftrag. Die übrigen sieben Etappen warten auf ihre
Voraussetzungen. Es wurde kein Feature gestartet.

**24 December 2026 · Series review passed (`Ready`).** All eight intakes are published
locally. TVR01 requires separate authority. The other seven stages await their prerequisites.
No feature was started.

[Prüfbericht / Review report](../../../requirements/intakes/series/tvision-realignment/intake-review-report.md) · [Manifest](../../../requirements/intakes/series/tvision-realignment/manifest.json) ·
[Erstellungsakte / Operation](operation.json) · [Serienprotokoll / Series record](series-operation.json)

## Freigabe und Nachweis / Approval and evidence

Die Freigabe gilt für den [Vorschlag](proposal.json) mit SHA-256
`14a2218b00dae8e18f5ace38f53ea9149fdfd875b0ea8f0a47cf3fcf222a552a`. Alle 32 Dateien wurden vor der Serienprüfung exakt übernommen.
Danach aktualisierte der Projektgenerator ausschließlich den Hinweis zum nächsten
Schritt in Pflichtenheft und Reihenfolge. Die Erstellungsakte nennt beide Prüfsummen
je Übersicht. Die Dateien unter `staging` zeigen den freigegebenen Ausgangsstand.

Approval covers the proposal with the digest above. All 32 files matched at activation.
After review the project generator updated only the next step in the index and order view.
The operation records both digests per view. Staging preserves the approved inputs.

[Prüfsummen / Checksums](SHA256SUMS) · [Ursprüngliche Prüfsummen / Original checksums](preparation/SHA256SUMS.original)

Die ursprüngliche Liste bezieht sich auf den Stand vor der Freigabe. Die damaligen
Protokolle und die Anleitung (`README.md.txt`) liegen unter `preparation`.
Der Vorschlag und die Dateien unter `staging` sind unverändert.

The original list refers to preparation. Earlier records and instructions
(`README.md.txt`) are in `preparation`. The proposal and staged files remain unchanged.

## Dateien und Belege / Files and receipts

Ein Lastenheft beschreibt die fachlichen Anforderungen (FR) und ihre Abnahmekriterien
(AC). Jeder Erstellungsbeleg verknüpft Auftrag, Quellen, Entscheidungen und Prüfsumme.
Die Rolle beschreibt den Beitrag zur Serie. TVR01 ist der einzige Einstieg.
[Serienvorschlag](series-proposal.json), [Abhängigkeiten](../../../requirements/intakes/series/tvision-realignment/dependency-map.md)
und [Manifest](../../../requirements/intakes/series/tvision-realignment/manifest.json) zeigen Reihenfolge, Prüfbedingungen und Zielpfade.

An intake describes requirements (FR) and acceptance criteria (AC). A receipt links
each intake to its sources, decisions and digest. Roles describe contributions to the
series. TVR01 is the only starting point. The series proposal, dependencies and manifest
show the order, prerequisites and destination paths.

| Lastenheft / Intake | Thema / Topic | Rolle / Role | FR | AC | Beleg / Receipt |
| --- | --- | --- | ---: | ---: | --- |
| [TVR01](../../../requirements/intakes/active/Lastenheft_Tvision-Konformitaetsprofil.md) | Produktvertrag und tvision-Konformitätsprofil / Product contract and tvision conformance profile | Root | 10 | 7 | [Beleg / Receipt 1](../../../specs/intake-authoring-receipts/Lastenheft_Tvision-Konformitaetsprofil.json) |
| [TVR02](../../../requirements/intakes/active/Lastenheft_Tvision-Host-Terminalbetrieb.md) | Host-Terminalbetrieb und Eingabegrundlage / Host terminal lifecycle and input foundation | Foundation | 9 | 6 | [Beleg / Receipt 2](../../../specs/intake-authoring-receipts/Lastenheft_Tvision-Host-Terminalbetrieb.json) |
| [TVR03](../../../requirements/intakes/active/Lastenheft_Tvision-Tvdemo-Kern.md) | Interaktiver tvdemo-Kern und Framework-Kernsemantik / Interactive tvdemo core and framework core semantics | Pilot | 9 | 8 | [Beleg / Receipt 3](../../../specs/intake-authoring-receipts/Lastenheft_Tvision-Tvdemo-Kern.json) |
| [TVR04](../../../requirements/intakes/active/Lastenheft_Tvision-Views-Desktop-Darstellung.md) | Vollständige View-, Desktop-, Menü- und Darstellungsverträge / Complete view, desktop, menu, and display contracts | Framework | 8 | 6 | [Beleg / Receipt 4](../../../specs/intake-authoring-receipts/Lastenheft_Tvision-Views-Desktop-Darstellung.json) |
| [TVR05](../../../requirements/intakes/active/Lastenheft_Tvision-Dialoge-Controls.md) | Dialoge, Formulare und Standardcontrols / Dialogs, forms, and standard controls | Framework | 7 | 5 | [Beleg / Receipt 5](../../../specs/intake-authoring-receipts/Lastenheft_Tvision-Dialoge-Controls.json) |
| [TVR06](../../../requirements/intakes/active/Lastenheft_Tvision-Editor-Dateien.md) | Editor-, Datei- und Textanwendungen / Editor, file, and text applications | Framework | 9 | 8 | [Beleg / Receipt 6](../../../specs/intake-authoring-receipts/Lastenheft_Tvision-Editor-Dateien.json) |
| [TVR07](../../../requirements/intakes/active/Lastenheft_Tvision-Ressourcen-Hilfe.md) | Ressourcen, Hilfe und gezielte Formatmigration / Resources, help, and targeted format migration | Framework | 8 | 5 | [Beleg / Receipt 7](../../../specs/intake-authoring-receipts/Lastenheft_Tvision-Ressourcen-Hilfe.json) |
| [TVR08](../../../requirements/intakes/active/Lastenheft_Tvision-Gesamtabnahme.md) | Erweiterte Referenzanwendung und Gesamtabnahme / Extended reference application and overall acceptance | Closure | 9 | 8 | [Beleg / Receipt 8](../../../specs/intake-authoring-receipts/Lastenheft_Tvision-Gesamtabnahme.json) |
