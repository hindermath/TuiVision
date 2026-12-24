# Tvision-Konformitätsprofil / Tvision conformance profile

Die maschinenlesbare Norm ist `requirements/tvision-conformance-profile.json`.
Das Inventar unter `requirements/tvision-conformance-inventory.json` erfasst
Familien, Referenzheader, bisherige Vertragszeilen und aktuelle TuiVision-Typen.
Die deklarative Bestandsaufnahme ist keine bestandene Member-/Runtime-Abnahme.

The JSON profile is normative. Its inventory captures families, reference
headers, historical contracts, and current TuiVision types. The declarative
catalog is not passed member/runtime acceptance.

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

## Vergleich und bewusste Abweichungen / Comparison and deliberate adaptations

Jede Familienzeile nennt Pin/Pfade, übernommenen Zweck, TuiVision-Vertrag,
C#-Anpassung, Consumer, Test und reale Abnahmegrenze. FormSession darf nur als
nicht kollidierende C#-Erweiterung bestehen. Terminalemulation und Fontfixtures
sind keine Belege für Hostbetrieb oder tvision-Parität. Unzugeordnete Familien
blockieren die Gesamtabnahme.

Each family records pin/paths, adopted purpose, TuiVision contract, C# adaptation,
consumer, test, and real acceptance boundary. FormSession may remain only as a
non-conflicting C# extension. Terminal emulation and font fixtures prove neither
host operation nor parity. Unassigned families block overall acceptance.

## Hostbetrieb / Host operation

Ein Tastendruck erreicht den Plattformadapter als Bytefolge oder Konsolenereignis.
Der Adapter prüft die Eingabe und meldet genau ein logisches Ereignis an den
Anwendungszyklus. Das aktive Fenster entscheidet über den Befehl. Die Ausgabe
zeichnet die betroffenen Zellen. Bei Größenänderung zählt die nutzbare Fläche.
Gleiche Messwerte erzeugen keinen zweiten Größenwechsel. Bei Abbruch stellt der
Adapter die tatsächlich geänderten Modi wieder her. Auch bei einem Fehler während
des Starts muss dieser Weg erreichbar sein.

A platform adapter validates a key sequence or console record and sends one
logical event to the application loop. The active window handles the command.
Output updates the affected cells. Report a resize only when usable dimensions
change. Restore modified modes on cancellation and partial startup failure.

Der Leitfaden zu v2.6.0 und `DriverRegistry.GetDefaultDriver` weichen bei
Windows voneinander ab. Deshalb den realen Eingabepfad, die Größenmessung und
den Rückfallpfad je Umgebung protokollieren. Die Wahl der C#-Typen bleibt offen.

The v2.6.0 guide and registry differ on Windows defaults. Record the observed
input path, size measurement and fallback per host. C# type design remains open.
