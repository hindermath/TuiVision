# Acht Lastenhefte zur tvision-Angleichung / Eight tvision alignment drafts

**Noch nicht aktivierbar.** Drei Befunde mit hoher und vier mit mittlerer
Priorität sind offen. Kein kritischer oder niedriger Befund. Es wurden keine
Risiken akzeptiert. Keiner der acht Entwürfe wurde geändert oder aktiviert.

**Not ready for activation.** Three high and four medium findings remain open.
There are no critical or low findings. No risk was accepted. All eight drafts
remain unchanged and inactive.

## Prüfstand / Review scope

Die Prüfung vom 24.12.2026 betrifft die zweite Entwurfsfassung.
`NeedsRemediation` bedeutet, dass zuerst die Texte zu überarbeiten sind.
Die Prüfung bindet die acht Entwurfspfade und ihre Prüfsummen. Eine Prüfsumme
erkennt nachträgliche Änderungen. Eine spätere Änderung von Pfad oder Inhalt
erfordert eine neue Prüfung der endgültigen Serie.

The 24 December 2026 review covers the second draft edition.
`NeedsRemediation` means the texts need revision first. This review binds
eight draft paths and content hashes. Hashes detect later changes. Review
the final series again after any change to a path or content.

- [Prüfauftrag und Reihenfolge / Request and order](intake-review-request.json)
- [Ergebnis, Prüfsummen und Zuständigkeiten / Result, hashes and owners](intake-review-result.json)
- [Gemeinsamer Vertrag / Shared contract](../../../specs/intake-authoring-operations/0dc67322-b03f-406b-8234-4ac8a6fd6f32/common-contract.md)
- [Konformitätsprofil / Conformance profile](../../../requirements/tvision-conformance-profile.json)
- [Vertragsinventar / Contract inventory](../../../requirements/tvision-conformance-inventory.json)

`3a068377-250c-4ff9-b877-08d4489d5b23` · Series · `level2-lastenheft` ·
Schema 1.1 · Intake Review 0.2.9 · 8 Entwürfe / drafts · 0 Worker.
Die Prüfung ersetzt keine frühere Freigabe. Keine Kampagne mit verteilten
Aufträgen. Die fünfstelligen Kürzel TVR01 bis TVR08 bezeichnen die Etappen.
FR bezeichnet eine Anforderung, AC eine Bedingung für die Abnahme.

This review supersedes no earlier approval. No campaign or worker tasks apply.
TVR01 through TVR08 identify stages. FR denotes a requirement and AC an
acceptance criterion.

## Was die Aktivierung blockiert / What blocks activation

### IR001 · Hoch / High · TVR03 und TVR08

TVR03 FR-007 verlangt reale Bedienung. AC-004 lässt bestandene oder offen
dokumentierte Prüfungen zu. AC-005 verlangt die Pilotabnahme vor TVR04.
Damit ist unklar, ob etwa ein fehlender realer macOS-Lauf nur protokolliert
werden muss oder den Übergang sperrt. TVR08 AC-003 und AC-005 brauchen
dieselbe Unterscheidung.

**Korrekturvorschlag.** Pro Pflichtfall die Ergebnisse „bestanden“,
„fehlgeschlagen“ und „offen“ festlegen. Nur bestandene Pflichtfälle zählen
zur Abnahme. Reale macOS-Bedienung und die vereinbarten Prüfungen auf
nativem Windows und WSL2/Ubuntu getrennt belegen. Eine dokumentierte
Plattformgrenze genügt nur dort, wo der Vertrag ausdrücklich eine geprüfte
Alternative zulässt. Fehlende Pflichtbelege sperren die Abnahme. Ein
Zwischenbericht bleibt möglich. Die Pilotentscheidung mit Bezug auf die
Prüfprotokolle vor TVR04 festhalten.

TVR03 FR-007 requires real interaction. AC-004 also allows a documented gap,
while AC-005 requires acceptance before TVR04. Specify which cases are
mandatory. Record pass, fail or pending separately. Only passed mandatory
cases count. Require real macOS interaction and separate Windows and WSL2
results. Allow a tested alternative only when the contract permits it.
Missing mandatory results allow an interim report but block acceptance.
Record the pilot decision before TVR04 and use the same rule for TVR08.

### IR002 · Hoch / High · TVR06

AC-002 schützt „fremde Originaldateien“. Die gerade bearbeitete Datei und
der ungespeicherte Text werden damit bei Schreibfehlern nicht ausdrücklich
geschützt. FR-004 verlangt ein Angebot zum Speichern. Was nach einem
fehlgeschlagenen Speichern beim Schließen geschieht, bleibt offen.
[Der bestehende Editor](../../../src/TuiVision.Controls/TFileEditor.cs)
unterscheidet bereits externe Änderungen und das Ersetzen anderer Dateien
in `GetPendingConflict`. Das Inventar ordnet C023 und C024 TVR06 zu.

**Korrekturvorschlag.** Eine Testdatei öffnen, bearbeiten und von außen
ändern. Ohne ausdrückliche Zustimmung darf Speichern die externe Fassung
nicht ersetzen. Bei Abbruch und simuliertem Schreibfehler nach Teilfortschritt
müssen die bisherige Zieldatei und der bearbeitete Text erhalten bleiben.
Der Editor bleibt offen und zeigt den Text weiter als geändert an. Auch
„Speichern unter“ auf ein bestehendes Ziel prüfen. Nur erfolgreiches
Speichern oder bewusstes Verwerfen erlaubt den Abschluss. Die technische
Umsetzung bleibt dem Plan überlassen.

AC-002 protects unrelated originals. Explicitly protect the actual target
and unsaved text as well. Test external modification, declined overwrite,
save-as to an existing target and failure partway through saving. Preserve
the previous file and keep the editor open with unsaved edits marked as
modified. Close only after successful saving or explicit discard. The
existing editor distinguishes both conflict kinds. This is a requirements
gap, not a finding from a runtime test.

### IR003 · Hoch / High · TVR01 und TVR08

TVR08 FR-002 schließt einen unbestimmten Restumfang aus. Das Profil benennt
nur die sechs Bestandteile des Piloten. F16 benennt die erweiterte Anwendung,
aber weder die zusätzlichen Module noch die Entscheidung über ihre Auswahl.
AC-005 wiederholt den Pilotfall und prüft damit kein zusätzliches Modul.

**Offene Produktentscheidung Q01.** Welche weiteren Module sind verbindlich,
oder soll TVR01 die Auswahl zur Freigabe vorlegen? Empfohlen ist die zweite
Variante. Dafür bereits im Lastenheft TVR01 eine verbindliche Liste mit
Modul, Ein- oder Ausschluss, Grund, Verantwortlichkeit und mindestens einem
beobachtbaren Bedienfall je aufgenommenem Modul verlangen. Die Freigabe der
Liste gehört dann zur Abnahme von TVR01. TVR08 muss jeden aufgenommenen
Fall nachweisen. Dies hält die Auswahl offen, ohne den Umfang später der
ausführenden KI zu überlassen.

TVR08 FR-002 excludes undefined scope, yet the profile lists only six pilot
elements. F16 names the extended application without specifying modules or
a selection decision. AC-005 repeats the pilot. Q01 asks which additional
modules are mandatory or whether TVR01 should propose the selection for
approval. We recommend the latter. Require an approved TVR01 list with
inclusion decisions, reasons, owners and an observable scenario for each
included module. Verify every included scenario in TVR08.

## Weitere Korrekturen / Further corrections

### IR004 · Mittel / Medium · TVR03

FR-002/003/008 und AC-001/002/006 brauchen erwartete Ergebnisse je Fenster.
Am geprüften Originalstand `af3a429` gelten folgende Unterschiede.

- Der [Kalender](https://github.com/magiblot/tvision/blob/af3a4295a88502aef39fc7e2b238c7d078d34688/examples/tvdemo/calendar.cpp#L267-L279) erlaubt Verschieben und Schließen. Größenänderung und Zoom sind ausgeschaltet. Ein Wechsel der Terminalgröße ist ein eigener Test.
- Die [Monatspfeile](https://github.com/magiblot/tvision/blob/af3a4295a88502aef39fc7e2b238c7d078d34688/examples/tvdemo/calendar.cpp#L205-L231) sind anklickbare Ziele. Auf der Tastatur gelten Plus oder Pfeil abwärts sowie Minus oder Pfeil aufwärts. AC-006 sollte Mausziele ausdrücklich von Links-/Rechtstasten unterscheiden.
- [Tile und Cascade](https://github.com/magiblot/tvision/blob/af3a4295a88502aef39fc7e2b238c7d078d34688/examples/tvdemo/tvdemo3.cpp#L122-L148) ordnen geeignete Fenster neben- oder hintereinander an. Mit Kalender und Ereignisanzeige allein bleiben beide Befehle deaktiviert. Das ist der erwartete Pilotfall. Einen positiven Fall mit geeigneten Fenstern in TVR04 prüfen.
- Der [zweite Aufruf](https://github.com/magiblot/tvision/blob/af3a4295a88502aef39fc7e2b238c7d078d34688/examples/tvdemo/tvdemo2.cpp#L203-L217) der Ereignisanzeige [pausiert die Ausgabe](https://github.com/magiblot/tvision/blob/af3a4295a88502aef39fc7e2b238c7d078d34688/examples/tvdemo/evntview.cpp#L60-L99). Die Zahl der Fenster bleibt gleich. Beim nächsten Aufruf geht die Ausgabe weiter. Mit künstlichen Eingaben prüfen. Im Inventar fehlen unter `pilotSources` die Dateien `evntview.cpp` und `evntview.h`. Beide bei einer Überarbeitung ergänzen und die Prüfsummen nachführen.

Für die historischen Fensterregeln wurden
[tdesktop.cc](../../../tv203s/contrib/tvision/classes/tdesktop.cc),
[twindow.cc](../../../tv203s/contrib/tvision/classes/twindow.cc) und
[views.h](../../../tv203s/contrib/tvision/include/tv/views.h) lesend verglichen.
Empfohlene Zuordnung ist `AdoptModernization` für die ausgewählten Abläufe.

Specify the expected result per window. Calendar allows move and close,
with zoom and window resizing disabled. Test terminal resize separately.
Month arrows are mouse targets. Keyboard input uses plus or Down and minus
or Up. With only these two pilot windows, Tile and Cascade stay disabled.
Check a positive arrangement case in TVR04. Reopening Event Viewer pauses
and resumes output in the same window. Test with synthetic input and add
both viewer source files to the pilot inventory. Historical window rules
were checked read-only. Adopt the selected modern behavior.

### IR005 · Mittel / Medium · TVR02

FR-007 sagt „soll keine“, auf Englisch jedoch „must not“. In beiden
Sprachen müssen direkte Betriebssystemaufrufe außerhalb der C#-Plattformadapter
ausgeschlossen sein. Die Grenze im Anwendungscode prüfen. Terminal.Gui
v2.6.0 bleibt eine technische Vergleichsquelle.

FR-007 makes the adapter boundary a recommendation in German and mandatory
in English. Require and verify the same boundary in both languages.
Terminal.Gui v2.6.0 remains a technical reference.

### IR006 · Mittel / Medium · TVR01, TVR04, TVR06, TVR07 und TVR08

Die 48 historischen Verträge sind im Inventar zugeordnet. Die Zeilen
„Vertragsbezug“ in den Entwürfen zeigen aber nur Ausschnitte. TVR04 FR-007
kann dadurch als Auftrag für alle noch fehlenden Familien gelesen werden.
Auf die eigenen Familien begrenzen. Die folgenden Verweise als Zuständigkeit
oder als Nutzung eines fremden Teilergebnisses kennzeichnen.

All 48 historical contracts have owners. Draft references show only subsets.
Limit TVR04 FR-007 to its assigned families. Distinguish ownership from
consumption of another stage's work.

| Etappe / Stage | Im eigenen Verweis fehlend / Missing from own reference | Abgrenzung / Boundary |
| --- | --- | --- |
| TVR04 | C001–C018 | Pilot nutzt einen Teil, TVR04 vervollständigt ihn. / Pilot uses a subset, TVR04 completes it. |
| TVR06 | C023 | TVR05 stellt die Auswahl bereit, TVR06 prüft Speicherkonflikte. / TVR05 supplies selection, TVR06 handles save conflicts. |
| TVR07 | C025–C027 | Hilfe, Ressourcen und Verlauf von der Bedienung trennen. / Separate help, resources and history from control behavior. |
| TVR08 | C038 | Terminalemulation bleibt eine Erweiterung außerhalb der Gleichheitsprüfung. / Emulation remains an extension outside parity proof. |

### IR007 · Mittel / Medium · Alle acht / All eight

Die Zielgruppe beginnt im ersten Ausbildungsjahr. Schon im Kopf stehen
`Intake-ID` und `PromptState`. Später folgen etwa „Evidence“, „Fallback“,
„Clipping“, „Roundtrip“, `spec.md` und `tasks.md`. Der gemeinsame Vertrag
erklärt einzelne Begriffe, aber keinen durchgehenden Einstieg. Vor dem
ersten Gebrauch knapp erläutern, wie Auftrag, Prüfbeleg, Sperre und Freigabe
zusammenhängen. Fachbegriffe der jeweiligen Etappe dort erklären, wo sie
gebraucht werden. Die zweisprachigen Textalternativen zu den Diagrammen
beibehalten.

First-year apprentices encounter workflow and technical terms before they
are explained. Introduce the work request, evidence, blocked state and approval
before use. Explain each stage's terms when they first appear. Keep the
bilingual text alternatives.

## Einzelprüfung / Individual coverage

| Entwurf / Draft | FR / AC | Einschätzung DE | Assessment EN |
| --- | --- | --- | --- |
| [TVR01 Profil / Profile](../../../specs/intake-authoring-operations/0dc67322-b03f-406b-8234-4ac8a6fd6f32/staging/intakes/Lastenheft_Tvision-Konformitaetsprofil.md) | 9 / 5 | Die drei Vergleichsachsen sind klar. AC-003 auf die übernommenen Regeln beziehen. Die ursprünglichen Kandidaten bleiben historisch. | The three axes are clear. Check AC-003 against adopted rules and preserve the original candidates as history. |
| [TVR02 Terminal / Host](../../../specs/intake-authoring-operations/0dc67322-b03f-406b-8234-4ac8a6fd6f32/staging/intakes/Lastenheft_Tvision-Host-Terminalbetrieb.md) | 9 / 5 | Start, Abbruch, Rückfall und die Folge 80×25 → 100×30 sind prüfbar. Die Grenze zum Betriebssystem vereinheitlichen. | Startup, cancellation, fallback and resize are testable. Unify the OS boundary. |
| [TVR03 Pilot](../../../specs/intake-authoring-operations/0dc67322-b03f-406b-8234-4ac8a6fd6f32/staging/intakes/Lastenheft_Tvision-Tvdemo-Kern.md) | 8 / 7 | Die Schaltjahre 2000 und 2100 und die Fokusrückgabe sind konkret. Fensterfälle und Abnahme ergänzen. | Leap years and focus return are specific. Complete window cases and acceptance rules. |
| [TVR04 Darstellung / Display](../../../specs/intake-authoring-operations/0dc67322-b03f-406b-8234-4ac8a6fd6f32/staging/intakes/Lastenheft_Tvision-Views-Desktop-Darstellung.md) | 8 / 5 | Zellbreite und Standardfarbe sind messbar. Die Prüfung sichtbarer Fensteranordnung und Zuständigkeiten präzisieren. | Cell width and default color are measurable. Specify arrangement and ownership. |
| [TVR05 Dialoge / Dialogs](../../../specs/intake-authoring-operations/0dc67322-b03f-406b-8234-4ac8a6fd6f32/staging/intakes/Lastenheft_Tvision-Dialoge-Controls.md) | 7 / 5 | Die leere Farbliste ist gut prüfbar. Beim Ausarbeiten von AC-002 die Daten vor und nach OK, Abbruch und ungültiger Eingabe je Fall vergleichen. | The empty color list is testable. Refine AC-002 by comparing data before and after OK, cancellation and invalid input. |
| [TVR06 Editor](../../../specs/intake-authoring-operations/0dc67322-b03f-406b-8234-4ac8a6fd6f32/staging/intakes/Lastenheft_Tvision-Editor-Dateien.md) | 7 / 5 | Die Wortgrenzen sind konkret. Auswahl, Konfliktentscheidung und Erhalt des Textes getrennt abnehmen. | Word boundaries are specific. Check selection, conflict decisions and text preservation separately. |
| [TVR07 Ressourcen / Resources](../../../specs/intake-authoring-operations/0dc67322-b03f-406b-8234-4ac8a6fd6f32/staging/intakes/Lastenheft_Tvision-Ressourcen-Hilfe.md) | 8 / 5 | Die Migration ist auf benötigte Dateien begrenzt. Bei AC-003 zusätzlich zeigen, dass nach Ablehnung kein Teilzustand zurückbleibt. | Migration is limited to needed files. For AC-003 also show that rejection leaves no partial state. |
| [TVR08 Abnahme / Acceptance](../../../specs/intake-authoring-operations/0dc67322-b03f-406b-8234-4ac8a6fd6f32/staging/intakes/Lastenheft_Tvision-Gesamtabnahme.md) | 8 / 5 | Die drei Hostprotokolle sind sinnvoll. Zusätzliche Module und das Bestehen aller Pflichtfälle eindeutig binden. | Separate host records are useful. Bind additional modules and required outcomes. |

## Abhängigkeiten und Nachweise / Dependencies and evidence

TVR01 ist der einzige Einstieg. TVR02 benötigt TVR01, TVR03 benötigt
TVR02. Erst der abgenommene Pilot öffnet TVR04, danach folgt TVR05.
TVR06 und TVR07 benötigen jeweils TVR05 und dürfen in beliebiger Reihenfolge
abschließen. TVR08 benötigt beide. Die Anzeige von TVR06 vor TVR07 ist eine
Empfehlung. Braucht der Editor zuvor Ressourcen aus TVR07, müssen Vorschlag
und Prüfung vorab angepasst werden. Die bisherige Zehnerreihe ist abgeschlossen.
Der separate Nachweisauftrag bleibt offen und nachrangig.

TVR01 is the only root. TVR02 follows TVR01 and TVR03 follows TVR02.
Pilot acceptance gates TVR04, followed by TVR05. Both TVR06 and TVR07
require TVR05. Either can finish first. TVR08 requires both. Review a new
dependency before work if the editor needs TVR07 resources first. The ten
previous stages remain complete. The separate evidence task stays open at
lower priority.

- 64 Anforderungen und 42 Abnahmekriterien in beiden Sprachen geprüft.
  Die acht verbindlichen Abhängigkeiten und die eine Empfehlung stimmen
  mit der vorgesehenen Reihenfolge überein. Alle 16 Familien sind zugeordnet.
  Die acht Entwürfe haben jeweils zwei gesperrte Befehle.
- Alle 63 Prüfsummen des Pakets stimmen. Die Git-Dateiidentitäten von
  75 Headern, 50 Auditpfaden und sieben Pilotquellen stimmen mit dem
  festgelegten tvision-Stand überein. Der Bestand umfasst alle 149 in Git
  geführten C#-Dateien unter `src`. Die 14 geänderten Auditdateien und 19
  geänderten Header sind im Inventar ausgewiesen.
- PowerShell und Bash bestätigen die Konfiguration, das Entwurfspaket auf
  Ebene von Vorgang und Serie sowie die Bindung dieses Prüfergebnisses.
  Die Strukturprüfung bestätigt die Zuordnung der Texte. Das fachliche
  Urteil bleibt `NeedsRemediation`.
- NIST SSDF und CWE Top 25 wurden für Eingabegrenzen, Dateischutz und
  Rückkehr zum Terminal berücksichtigt. Weitere Anwendbarkeit und begründete
  Ausnahmen stehen im gemeinsamen Vertrag. Keine Zugangsdaten oder unnötigen
  Personendaten in den acht Texten festgestellt. WCAG 2.2 AA wurde anhand
  der Textalternativen, Tastaturwege, Fokusregeln und Nachweispflichten
  geprüft. Keine Laufzeit-, Plattform-, Hilfsmittel- oder Releaseabnahme.

The review covered 64 requirements and 42 acceptance criteria in both
languages. Eight mandatory dependencies, one preference, 16 families and
two blocked prompts per draft were checked. All 63 package checksums match.
The pinned Git entries match 75 headers, 50 audit paths and seven pilot
sources. The inventory includes all 149 tracked C# files under `src` and
records 14 changed audit files and 19 changed headers. PowerShell and Bash
validated configuration, operation, series proposal and the binding of this
review. Structural validation leaves the content outcome unchanged.

NIST SSDF and CWE Top 25 informed the input, file protection and terminal
restoration checks. The shared contract records other standards and justified
exclusions. No credentials or unnecessary personal data were identified in
the eight texts. WCAG 2.2 AA review covered text alternatives, keyboard
paths, focus and evidence requirements. No runtime, host, assistive technology
or release acceptance was performed.

## Nächster Schritt / Next action

Die Entwürfe anhand IR001 bis IR007 überarbeiten und gemeinsam erneut prüfen.
Erst danach die endgültigen Links, Erstellungsbelege und Prüfsummen für eine
gesonderte Freigabe vorbereiten. Nach Veröffentlichung ist eine neue
Serienprüfung an den endgültigen Pfaden erforderlich. Dieser Bericht erteilt
keine Befugnis zur Umsetzung.

Revise IR001 through IR007 and review the drafts together again. Then prepare
final links, creation receipts and hashes for separate approval. Review the
published series at its final paths before any separately authorized feature work.
