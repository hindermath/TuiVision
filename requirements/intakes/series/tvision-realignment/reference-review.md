# Quellenwechsel und Abnahmefälle / Reference changes and acceptance cases

**Quellenvergleich vom 24.12.2026.** Der [Produktvertrag](common-contract.md) leitet
Bedienung, Komponenten und öffentliche Schnittstellen aus ausgewählten Verträgen
von tvision ab. Terminal.Gui liefert Vergleichsbeispiele für die .NET-Anbindung.
Die Fälle unten beschreiben zukünftige Prüfungen. Die Quellen wurden gelesen,
die Programme wurden hier nicht ausgeführt.

**Source comparison of 24 December 2026.** Selected tvision contracts guide interaction,
components and public interfaces. Terminal.Gui informs .NET platform design.
These are future checks based on a source review. Neither program was run.

## Herkunft / Provenance

Ein Pin benennt einen festen Commit. Der Tree bezeichnet dessen Dateibaum.
Ein Blob identifiziert den Inhalt einer einzelnen Datei. Das
[Inventar](../../../tvision-conformance-inventory.json) enthält dauerhafte Links und Git-IDs.
Ein späterer Abruf eines Branches ändert diese Auswahl nicht.

A pin selects a fixed commit. A tree identifies its files and a blob identifies
one file’s content. The inventory stores stable links and Git identifiers.

| Quelle / Source | Commit | Tree |
| --- | --- | --- |
| [Audit 030](https://github.com/magiblot/tvision/commit/57b6f56b38e0ee75240a80a10ee0e11470c24693) | `57b6f56b38e0ee75240a80a10ee0e11470c24693` | `96dd03873955689ff0a79f6c8107a8148fe1ebd6` |
| [tvision](https://github.com/magiblot/tvision/commit/af3a4295a88502aef39fc7e2b238c7d078d34688) | `af3a4295a88502aef39fc7e2b238c7d078d34688` | `54d17f6848523c81c0225273e05324f6a201095c` |
| [Terminal.Gui v2.6.0](https://github.com/tui-cs/Terminal.Gui/releases/tag/v2.6.0) | `5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118` | `15570a1bea3ac58f7d97ea0cba977bcca15e29c5` |

Der lokale Fork `hindermath/tvision` auf Mac C enthält den Originalstand.
Der Vergleich liest die Git-Objekte des Originals. Der Fork hat eigene Änderungen,
auch in `source/platform/dispbuff.cpp` und `source/tvision/tgroup.cpp`.
`COPYRIGHT` ist an beiden Originalständen bytegleich (SHA-256
`66220baeb9761b723fba913b74cf8257621a65c38cadb941fbb5bc181104b548`). Der mehrteilige Lizenzkontext bleibt erhalten.
Für Terminal.Gui wurde das annotierte Tag-Objekt `6c107fd9334e02f21f1b44d78dc1a64b857a6908`
über GitHub zum Commit aufgelöst. Die 20 Einträge in `terminalGuiSources`
umfassen Lizenzdatei, Leitfaden, Treiber, Anwendungsanbindung und Testbeispiele.
Audit 029 zu v1.9.0 bleibt unverändert. Es werden weder Quelltexte noch Pakete eingebunden.

The local fork includes the original revision and its own display and group changes.
Comparison uses the upstream Git objects. COPYRIGHT is unchanged and the multipart
license context remains. The annotated Terminal.Gui tag resolves to the commit above.
The 20 paths include the license file, guide, drivers, app integration and test examples.
Audit 029 retains v1.9.0. No external source or dependency is included.

## 30 Änderungen im Original / 30 upstream changes

Der [Vergleich](https://github.com/magiblot/tvision/compare/57b6f56b38e0ee75240a80a10ee0e11470c24693...af3a4295a88502aef39fc7e2b238c7d078d34688)
umfasst 65 Dateien. Die Tabelle gruppiert alle Commits nach ihrem wichtigsten
Beitrag. `upstreamDelta` nennt jeweils die betroffenen Pfade. `context` und
`build` ändern allein keinen Produktvertrag. In TVR01 werden alte und neue
Funktionen je Vertrag abgeglichen. In TVR08 zählt die reale Bedienung.

The comparison covers 65 files. Every commit has one primary group and a file
list in the inventory. Context and build changes alone create no product duties.
TVR01 maps contracts and TVR08 verifies actual interaction.

| Gruppe / Group | Commits | Wirkung DE | Effect EN |
| --- | --- | --- | --- |
| TVR02 | [9aff5ac](https://github.com/magiblot/tvision/commit/9aff5ac394115a0b69a4582daecabde86b8c6b6a), [f09bd13](https://github.com/magiblot/tvision/commit/f09bd134a3dc2623dbc63f9435ac92c5d33753af), [af3a429](https://github.com/magiblot/tvision/commit/af3a4295a88502aef39fc7e2b238c7d078d34688) | Rad links/rechts unterscheiden. Terminalfähigkeiten beim Start ohne zyklische Abhängigkeit ermitteln. | Distinguish wheel directions. Avoid circular dependencies while detecting capabilities. |
| TVR03 | [e72d695](https://github.com/magiblot/tvision/commit/e72d695f46b352dd4350f3ff02bdc211aa2305c9) | Monatspfeile mit der Tastatur abgleichen. Februar 2000 und 2100 trennen. Die vier Hauptdateien von tvdemo blieben gleich. | Check arrow clicks against keys and both leap-year cases. The four main demo files did not change. |
| TVR04 | [d726902](https://github.com/magiblot/tvision/commit/d726902b8601a1c3f06d21b63696068930d10921), [556c5b4](https://github.com/magiblot/tvision/commit/556c5b46383de8caf70a7f117f712d91a89cc163), [1f10395](https://github.com/magiblot/tvision/commit/1f10395c4e09fbe0878c30aba0d29cd55b2354b3) | Zellzeichen, Folgeposition, Farbe und Cursor prüfen. | Check cell characters, trailing position, color and caret. |
| TVR04 | [9fc49ef](https://github.com/magiblot/tvision/commit/9fc49efbab156ea87cfd0217fe01837dc4c723e3), [c72414e](https://github.com/magiblot/tvision/commit/c72414e4efa6746f054f222078d92652248467de), [4fbaf79](https://github.com/magiblot/tvision/commit/4fbaf798008a6e9307aa747371920362f06fcd95), [b9272ab](https://github.com/magiblot/tvision/commit/b9272ab740455e2acd1dfab0908c00f9be1f28fc) | Zeichenfolgen vergleichen, Bereichsgrenzen und Fehler beim Formatieren festlegen. C++-Spezifika bleiben intern. | Review string ordering, range limits and formatting failures. C++ details stay internal. |
| TVR05 | [b4831e2](https://github.com/magiblot/tvision/commit/b4831e2ca16652db327fb7cc964f1c8c2d512524) | Bei leerer Farbliste ungültige Auswahl und Meldung verhindern. | Avoid invalid selection and notification on empty color lists. |
| TVR06 | [7b21b22](https://github.com/magiblot/tvision/commit/7b21b2217a13f20f89df33b093c66e81ab7f0b0f) | Wortanfänge nach Leerraum prüfen. Die beiden neuen Hilfsmethoden sind privat. | Check word starts after whitespace. The two new helpers are private. |
| TVR07 | [b5fc1e5](https://github.com/magiblot/tvision/commit/b5fc1e50dcc2da062d72f43eb3662894d25aaf30) | Statuskürzel mit vollständiger Taste laden. Keine pauschale Formatmigration. | Load full status keys. No blanket format migration. |
| context | [0566657](https://github.com/magiblot/tvision/commit/0566657eb51d7c472a091e431c9e8b74af4d894d), [c078450](https://github.com/magiblot/tvision/commit/c078450cee3ae0caaeba34c87d5e2b1a89be7359), [4939aed](https://github.com/magiblot/tvision/commit/4939aedc861b7101b7bba1c52c5a28306614fed1), [7916942](https://github.com/magiblot/tvision/commit/791694296929509f81e79434d497646eadb13397), [8df03a8](https://github.com/magiblot/tvision/commit/8df03a8a092fbae4e099cc92d187100e0167d51c) | macOS-Tests, C++-Speicherverwaltung, Lesbarkeit, Demo-Deklarationen und Hilfetext als Kontext. | macOS testing, C++ ownership, readability, demo declarations and help text provide context. |
| build | [eb1279a](https://github.com/magiblot/tvision/commit/eb1279af6d1cb3fa2ae6d13bbc62e11c5459eb61), [4f603da](https://github.com/magiblot/tvision/commit/4f603dab61b0f2906d62cfd19e5f1c9af3f676b8), [f52490f](https://github.com/magiblot/tvision/commit/f52490fb42871f99ed8459b3169a27717dbdf851), [6402631](https://github.com/magiblot/tvision/commit/640263136daa67b96a90c9bf6eb8816216ff76a3), [6746799](https://github.com/magiblot/tvision/commit/6746799fbebf4bca92eef28c25a913bcd58cc589), [39bc6de](https://github.com/magiblot/tvision/commit/39bc6deea87ccf47d8eb856402c78f1e40b3a1c9), [beaa976](https://github.com/magiblot/tvision/commit/beaa976c87f8e417de7242e9b064314b8c0e94c9), [6031c8b](https://github.com/magiblot/tvision/commit/6031c8bc43618541878bbba3f993df0607694fa7), [f2e877b](https://github.com/magiblot/tvision/commit/f2e877b16f63d6d8d7ff5034b49a4d60a561ecdf), [c52099e](https://github.com/magiblot/tvision/commit/c52099e4a289953cf6ae24e775de89a771888000), [4ebc188](https://github.com/magiblot/tvision/commit/4ebc188ac88c6dc1bd2d8f122e918f68236d10ee) | Build, Compiler, DOS, Automatisierung und README betreffen das Original. | Build, compiler, DOS, automation and README changes apply upstream. |

**Beispiel für die API in TVR04.** `TCellChar` heißt jetzt `TScreenCharacter`,
`TColorDesired` heißt `TColor`. `TColorDefault` bezeichnet die Terminalvorgabe.
`TScreenCell` verbindet Zeichen und Attribute. Bei `A界B` mit zwei Zellen für
das mittlere Zeichen beginnt B in der vierten Zelle. Die sichtbare Position und
die Unterscheidung zwischen Standardfarbe und Schwarz werden geprüft. Welche
C#-Typen diese Eigenschaften ausdrücken, entscheidet die API-Zuordnung in TVR01.

**TVR04 API example.** The renamed character and color types and the new default
color inform the contract. B occupies the fourth cell when the middle character
uses two. Test position and default versus black. TVR01 maps this behavior to C#.

## Terminal.Gui und der Host / Terminal.Gui and the host

**Abweichung bei Windows.** Der [Leitfaden](https://github.com/tui-cs/Terminal.Gui/blob/5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118/docfx/docs/drivers.md#L37)
nennt den Windows-Treiber als Standard. [ApplicationImpl.Driver](https://github.com/tui-cs/Terminal.Gui/blob/5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118/Terminal.Gui/App/ApplicationImpl.Driver.cs) prüft
zuerst die explizite Auswahl und die Konfiguration. Ohne Vorgabe liefert
[DriverRegistry](https://github.com/tui-cs/Terminal.Gui/blob/5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118/Terminal.Gui/Drivers/DriverRegistry.cs) im Windows-Zweig ANSI. Die Windows-Factory erbt
über [ComponentFactoryImpl](https://github.com/tui-cs/Terminal.Gui/blob/5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118/Terminal.Gui/Drivers/ComponentFactoryImpl.cs) den [SizeMonitorImpl](https://github.com/tui-cs/Terminal.Gui/blob/5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118/Terminal.Gui/Drivers/SizeMonitorImpl.cs), der die
Größe abfragt. Native Tasteneingabe belegt deshalb keine bestimmte Art der
Größenmessung. Im Prüfprotokoll stehen beide Pfade getrennt.

**Windows discrepancy.** The guide names the Windows driver. Explicit selection
and configuration take priority. Without an override the registry returns ANSI
on Windows. The Windows factory inherits a size monitor that polls output.
Record input and resize mechanisms independently. Source inspection alone
cannot identify the path taken in a particular terminal session.

| Fall / Case | Vergleich DE | Comparison EN |
| --- | --- | --- |
| macOS · [UnixRawModeHelper](https://github.com/tui-cs/Terminal.Gui/blob/5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118/Terminal.Gui/Drivers/UnixHelpers/UnixRawModeHelper.cs) | Direkter Eingabemodus ohne Warten auf eine ganze Zeile. Vorherigen Zustand sichern, nach Fehler und erneutem Aufräumen vergleichen. | Read without line buffering. Save the original state and compare it after failure and repeated cleanup. |
| WSL2/Ubuntu · [AnsiInput](https://github.com/tui-cs/Terminal.Gui/blob/5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118/Terminal.Gui/Drivers/AnsiDriver/AnsiInput.cs), [AnsiSizeMonitor](https://github.com/tui-cs/Terminal.Gui/blob/5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118/Terminal.Gui/Drivers/AnsiDriver/AnsiSizeMonitor.cs) | Geteilte Eingabefolgen, ausbleibende Antwort und wiederholte Größenmeldung prüfen. | Exercise split sequences, missing replies and repeated size notifications. |
| Windows · [WindowsInput](https://github.com/tui-cs/Terminal.Gui/blob/5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118/Terminal.Gui/Drivers/WindowsDriver/WindowsInput.cs), [WindowsOutput](https://github.com/tui-cs/Terminal.Gui/blob/5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118/Terminal.Gui/Drivers/WindowsDriver/WindowsOutput.cs) | Native Konsoleneingaben gegen ANSI abgrenzen. Nur den tatsächlich geprüften Pfad bestätigen. | Distinguish native console input from ANSI. Report only the tested path. |
| .NET · [NetInput](https://github.com/tui-cs/Terminal.Gui/blob/5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118/Terminal.Gui/Drivers/DotNetDriver/NetInput.cs), [MainLoopCoordinator](https://github.com/tui-cs/Terminal.Gui/blob/5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118/Terminal.Gui/App/MainLoop/MainLoopCoordinator.cs) | `Console.ReadKey` mit dem bisherigen `TProgram.Run` vergleichen. Eingabeprüfung und Anwendungsbefehle getrennt beobachten. | Compare Console.ReadKey with the current loop. Observe input validation and application commands separately. |

In TuiVision verwaltet `src/TuiVision.Controls/TProgram.cs` heute Konsolenmodi
und den Eingabezyklus. TVR02 verlangt, dass der Hostadapter auch bei Teilstart
und Abbruch die tatsächlich geänderten Modi wiederherstellt. Ein simulierter
Test deckt die Ereignisfolge ab. Die echte Rückkehr zum Terminal erfordert
einen Lauf am Zielhost. TVR03 wiederholt die Prüfung mit Kalender und About.

TProgram currently owns console modes and input processing. TVR02 requires
restoration even after partial startup or cancellation. Simulated events and
real host recovery require separate evidence. TVR03 repeats this with the pilot.

## Historische Absicht / Historical intent

Unter `tv203s/contrib/tvision/` wurden `classes/tprogram.cc`, `tdrawbuf.cc`,
`tcolorit.cc`, `teditor.cc`, `tstatusl.cc` und passende Deklarationen in
`include/tv/` (u. a. `drawbuf.h`, `editors.h`, `statsitm.h`) lesend verglichen.
Die Absicht bleibt erhalten, etwa die Verbindung von Text, Taste und Befehl.
Für den aktuellen Stand werden die Taste typgerecht gelesen und Zellbreiten
explizit behandelt. Die frühere 16-Bit-Darstellung definiert kein neues
Dateiformat. Für die .NET-Treiberwahl gibt es dort keine direkte Entsprechung.

Historical program, drawing, color, editor and status sources and headers were
read only. Preserve the association of label, key and command. Use the full
key type and explicit cell widths. Old 16-bit representations impose no new
file format. The historical framework has no direct .NET driver selection.

## Pilotfenster / Pilot windows

Die [Kalenderpfeile](https://github.com/magiblot/tvision/blob/af3a4295a88502aef39fc7e2b238c7d078d34688/examples/tvdemo/calendar.cpp#L205-L231)
sind Mausziele. Das Fenster lässt sich verschieben und schließen, seine Größe
bleibt fest. Der [Menübefehl für die Ereignisanzeige](https://github.com/magiblot/tvision/blob/af3a4295a88502aef39fc7e2b238c7d078d34688/examples/tvdemo/tvdemo2.cpp#L203-L217)
schaltet bei Wiederholung die [Ausgabe](https://github.com/magiblot/tvision/blob/af3a4295a88502aef39fc7e2b238c7d078d34688/examples/tvdemo/evntview.cpp#L60-L99)
um. Keines der beiden Fenster erlaubt die automatische Anordnung.
[Die Menüfreigabe](https://github.com/magiblot/tvision/blob/af3a4295a88502aef39fc7e2b238c7d078d34688/examples/tvdemo/tvdemo3.cpp#L122-L148)
benötigt mindestens ein geeignetes Fenster. Der Desktop ordnet nur sichtbare
geeignete Fenster an. Zwei Dateifenster machen das Ergebnis gut prüfbar.
Die Auswahl folgt den modernen Bedienabläufen (`AdoptModernization`).

Calendar arrows are mouse targets. Its fixed-size window can move and close.
Repeated Event Viewer commands pause and resume output. Neither window
participates in automatic arrangement. One eligible window enables the commands.
Only visible eligible windows participate. Two file windows make the result
easy to observe. The series adopts the modern interaction paths.
