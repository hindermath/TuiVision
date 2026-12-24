# Architekturvision der Tvision-Angleichung / Tvision alignment architecture vision

Die neue Zielarchitektur folgt dem Konformitätsprofil. Beispiele nutzen die
öffentliche C#-Komponentenoberfläche. Core definiert gemeinsame Werte und Events;
Controls besitzen UI-Lebenszyklus, Fokus und Interaktion; Hostadapter kapseln
Terminal-/OS-Eingabe, Ausgabe und Zustand. Serialisierung verwaltet begrenzte,
versionierte Daten. Die genaue Interfaceform folgt den Implementierungsplänen.

The target follows the conformance profile. Examples use public C# components.
Core defines shared values/events; Controls own UI lifecycle, focus, and interaction;
host adapters encapsulate terminal/OS input, output, and state. Serialization
handles bounded versioned data. Implementation plans determine exact interfaces.

```mermaid
flowchart LR
  A["Anwendung / Application"] --> B["TuiVision Controls"]
  B --> C["Core: Werte und Events / Values and events"]
  B --> D["Hostadapter / Host adapter"]
  D --> E["Terminal und OS / Terminal and OS"]
  B --> F["Versionierte Daten / Versioned data"]
```

Textalternative: Anwendungen nutzen Controls. Controls verwenden Core und
Hostadapter. Nur Hostadapter rufen OS-Funktionen auf. Persistenz ist versioniert.
Text alternative: Applications use Controls, which use Core and host adapters.
Only host adapters call OS functions. Persistence is versioned.

<!-- tvision-alignment:begin -->
## Tvision-Angleichung / Tvision alignment

DE: Das TuiVision-Konformitätsprofil unter `requirements/tvision-conformance-profile.json`
überführt ausgewählte Bedien-, Komponenten- und API-Verträge des freigegebenen
tvision-Pins in neue TuiVision-Produktanforderungen. C#-Anpassungen und gezielte
API-/Formatbrüche benötigen Begründung und Migrationshinweise. macOS ist primär;
natives Windows und WSL2/Ubuntu sind sekundäre Kompatibilitätsumgebungen.
Gezielte OS-Aufrufe werden in C#-Plattformadaptern gekapselt; keine native
tvision-Pflichtbibliothek. Der tvdemo-Kern wird vor der breiten Angleichung
abgenommen. Die neue Reihe hat Vorrang, der Evidence-Folgeauftrag bleibt offen.

EN: The TuiVision conformance profile imports selected interaction, component,
and API contracts from the approved tvision pin as new TuiVision requirements.
Justify C# adaptations and targeted API/format breaks and document migration.
macOS is primary; native Windows and WSL2/Ubuntu provide secondary compatibility.
Encapsulate targeted OS calls in C# platform adapters without a required native
tvision library. Accept the tvdemo core before broad alignment. The new series
takes priority while the evidence follow-up remains open.

DE: Historische Serien, Receipts und Nachweise bleiben unverändert. Jede neue
Etappe prüft relevante offene Findings und verwendet TuiVision.sln, die fünf
70-Prozent-Coverage-Gates sowie die anwendbare WCAG-2.2-AA-/DocFX-A11Y-Prüfbasis.
Keine Aktivierung, Implementierung, Statistikmessung oder Remote-Aktion wird
allein durch diese Guidance autorisiert.

EN: Preserve historical series, receipts, and evidence. Each new stage checks
relevant open findings and uses TuiVision.sln, five 70-percent coverage gates,
and applicable WCAG 2.2 AA/DocFX checks. Guidance alone grants no activation,
implementation, statistics measurement, or remote authority.

DE: Bedienung und API folgen den ausgewählten Verträgen von `af3a4295a88502aef39fc7e2b238c7d078d34688`.
EN: The selected interaction and API contracts use this tvision revision.

DE: Terminal.Gui v2.6.0 (Commit `5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118`,
Tree `15570a1bea3ac58f7d97ea0cba977bcca15e29c5`) dient dem technischen Vergleich der
.NET-Plattformanbindung. Treiberwahl und Größenwechsel am Zielhost belegen.
Audit 029 zu v1.9.0 bleibt historisch. Keine Übernahme als Produkt-API oder Laufzeitabhängigkeit.

EN: Use the pinned Terminal.Gui v2.6.0 revision for .NET platform comparison.
Verify driver selection and resize on each target host. Keep audit 029 on v1.9.0
as history. This does not import a product API or a runtime dependency.
<!-- tvision-alignment:end -->

## Historische Architekturaufzeichnungen / Historical architecture records

Die folgenden Welle-2-Aufzeichnungen dokumentieren den damaligen Scope. Deren
Auslassungen begrenzen die neue Reihe nicht automatisch.
The following Wave 2 records document earlier scope and do not automatically
limit the new series.

### Architekturvision Welle 2 / Architecture Vision Wave 2

## Kontext

Welle 2 portiert elf historische Controls- und Dialog-Beispiele als verwaltete
C#-Beispielprojekte. Die Beispiele zeigen vorhandene Framework-Bausteine in
laufbaren Anwendungen und ergaenzen nur dort Framework-Code, wo die historische
Beispielabsicht sonst nicht beweisbar ist.

Wave 2 ports eleven historical controls and dialogs examples as managed C#
example projects. The examples show existing framework building blocks in
runnable applications and only add framework code where the historical example
purpose cannot otherwise be proven.

## Kontextdiagramm

```text
                +-------------------------------+
                | examples/                     |
                | Clipboard ... TProgB          |
                +---------------+---------------+
                                |
                                v
+-------------------+   +-------+--------+   +----------------------+
| TuiVision.Core    |   | TuiVision      |   | TuiVision            |
| geometry/events   |   | .Controls      |   | .Serialization       |
+-------------------+   | dialogs/widgets|   | dlgdsn fixtures      |
                        +-------+--------+   +----------------------+
                                |
                                v
                +---------------+---------------+
                | tests/TuiVision.Examples      |
                | .SmokeTests                   |
                +---------------+---------------+
                                |
                                v
                +---------------+---------------+
                | docs/guides/examples/         |
                | DE-first / EN-second guides   |
                +-------------------------------+

Runtime launch also consumes TuiVision.Compatibility and
TuiVision.Drivers.Console for managed console execution.
```

## In Scope

- Eleven wave-2 examples: `clipboard`, `demo`, `dlgdsn`, `dyntxt`, `inplis`,
  `listvi`, `progba`, `sdlg`, `sdlg2`, `tcombo`, and `tprogb`.
- Deterministic in-process smoke tests for every wave-2 example.
- DE-first and EN-second learner guides at CEFR-B2 level.
- Lightweight architecture, security, A11Y, coverage, and statistics evidence.
- Managed `TScrollGroup` as reusable foundation for `sdlg` and `sdlg2`.

## Out Of Scope

- Editor, help, stream, terminal-emulation, runtime mouse, and real charset
  effect acceptance.
- File-content read/write/save/delete/overwrite behavior inside standard-dialog
  acceptance.
- Wave-3, wave-4, wave-5, or wave-6 examples.
- Native bindings or a one-to-one recreation of historical build helper files.

## 012 Interactive Showcase Impact

Die interaktive Showcase-Stufe `012-interactive-wave2-demos` fuegt keine neue
Framework-Schicht hinzu. Die elf vorhandenen Wave-2-Beispiele erhalten
beispiel-lokale Command-IDs, Menueeintraege, sichtbare Zweck-/Feedback-Texte
und deterministische Event-Queues fuer Smoke-Tests. Direkte Hilfsmethoden aus
011 bleiben als Setup oder ergaenzende Assertions erhalten, sind aber nicht
mehr der primaere Akzeptanzpfad.

The interactive showcase stage `012-interactive-wave2-demos` adds no new
framework layer. The eleven existing Wave 2 examples receive example-local
command IDs, menu entries, visible purpose/feedback text, and deterministic
event queues for smoke tests. Direct helpers from 011 remain as setup or
supplemental assertions, but they are no longer the primary acceptance path.

## 013 Visual Remediation Impact

013 fuegt keine neue oeffentliche Framework-Schicht hinzu. Die neue
`examples/Shared/Wave2Runtime.cs`-Datei wird nur in die elf Beispielprojekte
gelinkt und bleibt beispielinterne Runtime-Hilfe fuer Statuszeile,
Beschreibungspfad und absolute Buffer-Regionen. Die Architekturgrenze bleibt:
Beispiele nutzen vorhandene Controls; `src/`-Framework-APIs werden nicht
ausgeweitet.

013 adds no new public framework layer. The new
`examples/Shared/Wave2Runtime.cs` file is linked only into the eleven example
projects and remains example-internal runtime glue for status line,
description path, and absolute buffer regions. The architecture boundary
remains: examples use existing controls; `src/` framework APIs are not
expanded.
