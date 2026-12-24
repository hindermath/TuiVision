# Konformitätsinventar / Conformance inventory

Status: DraftForApproval. Basis: TuiVision `35455b3ef7999d03fa50794a08eda526f2df489f`.
Status: DraftForApproval. Baseline is the named TuiVision commit.

## Umfang und Grenze / Scope and limit

Erfasst sind **75 Header** aus dem gepinnten tvision-Git-Tree,
**149 getrackte C#-Dateien**, **236 öffentliche Typdeklarationen**
und **48 historische Vertragszeilen**. Jede Zeile besitzt einen Lieferabschnitt.
Die Typenerkennung ist ein lexikalischer Katalog, keine vollständige semantische
API-Analyse. Eine Headerzuordnung beweist noch keine Member- oder Verhaltensgleichheit.
Etappe 1 muss die Member-Verträge vor Umsetzung vervollständigen und prüfen.

The catalog contains 75 pinned headers, 149 tracked
C# files, 236 public type declarations,
and 48 historical contract rows, each with a stage owner. Declaration extraction
is lexical, not a full semantic API analysis. Header coverage does not prove
member or behavior equivalence. Stage 1 must refine member contracts before implementation.

Die [JSON-Datei](conformance-inventory.json) enthält alle Zeilen mit Pfaden,
Quellidentitäten und bisherigen Evidence-Pointern. Alte Belege sind als historische,
für das neue Ziel nicht erneut geprüfte Referenzen gekennzeichnet.
The JSON contains all rows, source identities, and earlier proof pointers. Earlier
proof is historical reference, not revalidated acceptance of the new target.

## Abgleich mit Audit 030 / Comparison with audit 030

`priorAuditSources` bewahrt die 50 ursprünglichen Pfade samt Hashes und Links.
`currentAuditPathComparison` ordnet jedem davon dieselbe ID am neuen Stand zu.
14 Dateien haben andere Inhalte. Die 75 Header unter `include/tvision/` wurden
neu eingelesen. Bei 19 änderte sich der Inhalt. Die Namensliste umfasst auch
Vorwärtsdeklarationen und interne Typen. Unterschiede im Erkennungsverfahren
begründen keinen API-Bruch. `include/pch.h` ist ein Build-Hilfsmittel außerhalb
dieses Verzeichnisses. Die [Quellenprüfung](reference-review.md) erläutert
`upstreamDelta`, `pilotSources` und `terminalGuiSources`.

The 50 preserved audit entries have separate current counterparts, 14 with
different content. Of the 75 recatalogued headers under `include/tvision/`,
19 changed. Lexical names include forward declarations and internal types.
Extraction changes do not prove an API break. The precompiled header helper
sits outside this scope. See the review for commits, pilot and driver sources.

## Fachliche Familien / Functional families

| ID | Familie / Family | Eigentümer / Owner |
| --- | --- | --- |
| F01 | Basistypen, Geometrie, Collections / Base types, geometry, collections | TVR04 |
| F02 | Views, Hierarchie, Fokus, Lebensdauer / Views, hierarchy, focus, lifetime | TVR04 |
| F03 | Application, Desktop, Fenster, Modalität / Application, desktop, windows, modality | TVR04 |
| F04 | Events, Befehle, Keyboard, Maus / Events, commands, keyboard, mouse | TVR02 |
| F05 | Menüs und Status / Menus and status | TVR04 |
| F06 | Dialoge, Datenübernahme, Standardcontrols / Dialogs, data transfer, standard controls | TVR05 |
| F07 | Validierung, Listen, Baum-/Textcontrols / Validation, lists, tree/text controls | TVR05 |
| F08 | Datei-/Verzeichnisdialoge / File/directory dialogs | TVR05 |
| F09 | Farbauswahl und Palette / Color selection and palette | TVR05 |
| F10 | Editor, Text, Undo, Clipboard / Editor, text, undo, clipboard | TVR06 |
| F11 | Ressourcen, Streams, Registrierung, Lokalisierung / Resources, streams, registration, localization | TVR07 |
| F12 | Hilfethemen, Compiler, Kontext / Help topics, compiler, context | TVR07 |
| F13 | Darstellung, Zellen, Unicode, Flächen / Rendering, cells, Unicode, surfaces | TVR04 |
| F14 | Hostbetrieb, Fähigkeiten, Fehler, Cleanup / Host lifecycle, capabilities, errors, cleanup | TVR02 |
| F15 | Barrierefreiheit und Consumer-Nachweise / Accessibility and consumer proof | TVR08 |
| F16 | Erweiterte Referenzanwendung und Gesamtinventar / Extended reference app and complete inventory | TVR08 |

## Vorgeschlagene Entscheidungen / Proposed dispositions

Historisch relevante Zeilen übernehmen grundsätzlich das Verhalten des
genehmigten tvision-Pins mit begründeten C#-Anpassungen. C041 ersetzt die bisherige
pauschale native Auslassung durch die freigegebene OS-Interop-Grenze.
C038 bleibt eine TuiVision-Emulationserweiterung außerhalb des Paritätsnachweises.
C043–C045 behalten die zusätzlichen A11Y-Pflichten. C046–C048 werden um reale
Hostbedienung und API-Aufbauvergleich erweitert.

Historical rows generally adopt the approved tvision behavior with justified C#
adaptations. C041 replaces blanket native omission with the approved OS-interop
boundary. C038 remains a TuiVision emulator extension outside parity proof.
C043–C045 retain accessibility duties. C046–C048 add real-host and API-construction
comparison.

Die übrigen Dateizeilen markieren geplante Vertragsarbeit, keinen heutigen
Implementierungsmangel und keinen bestandenen Test. Für C++-Kompatibilitätsheader
wird keine C++-Quell- oder Speicherlayoutkompatibilität zugesagt.
Other file rows mark planned contract work, not current defects or passed tests.
C++ compatibility headers do not create a C++ source or layout compatibility promise.

## Dritte Fassung / Third edition

Neun Pilotquellen einschließlich `evntview.cpp` und `evntview.h` belegen die
Fensterfunktionen. Dies ergänzt das bisherige Inventar in diesem Entwurf.
Die 48 Zuständigkeiten bleiben unverändert. Der [Modulvorschlag](modules.md)
beschreibt zusätzliche Anwendungsfälle, die TVR01 erst zur Freigabe vorlegt.

Nine pilot sources now include both Event Viewer files. This draft supplements
the existing inventory and preserves all 48 owners. TVR01 will submit the
additional application scenarios in the module proposal for approval.
