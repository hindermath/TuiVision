# Abgenommene Modulliste TVR-3 / Approved module list TVR-3

Am 24.12.2026 hat die Produktverantwortung die vollständige Liste der dritten
Fassung abgenommen. Der [Beleg IAD016](module-approval.json) bindet den
damaligen Vorschlag über seine Prüfsumme. Die Zeilen und Prüffälle bleiben
erhalten. Diese Entscheidung betrifft den Umfang der Anwendung.
Über die Aktivierung der Lastenhefte und die Ausführung wird getrennt entschieden.

The product owner approved the complete third-edition list on 24 December 2026.
The IAD016 record binds that proposal by its hash. The rows and test cases
remain unchanged. Approval covers module scope only. Intake activation and
execution require separate decisions.

TVR01 dokumentiert pro Zeile Entscheidung, Grund, Quellstelle, Etappe und
Prüffall. Die .NET-Speicherkennzahl wird dort konkretisiert. Der historische
Borland-Videomodus bleibt ausgeschlossen. TVR08 prüft alle aufgenommenen
Funktionen einschließlich der Shell gegen diese Liste.

TVR01 records each decision, reason, source, stage and check and specifies
the .NET memory metric. Historical Borland video mode stays excluded.
TVR08 verifies every included function, including the shell, against this list.

Die Quellpfade beziehen sich auf [tvdemo am festen Stand](https://github.com/magiblot/tvision/tree/af3a4295a88502aef39fc7e2b238c7d078d34688/examples/tvdemo).
Die Etappen bezeichnen die Verantwortung für das Verhalten.
Die gemeinsame Anwendung wird in TVR08 abgenommen. Die Beispiele beschreiben beobachtbare Prüfungen.

Source paths refer to the linked revision. Stages identify owners for behavior.
TVR08 accepts the integrated application. The cases below describe observable checks.

| Funktion / Function | Etappe / Stage | Quelle / Source | Prüffall DE | Check EN |
| --- | --- | --- | --- | --- |
| Menü, Statuszeile, Desktop / Menu, status, desktop | TVR03 | tvdemo1.cpp, tvdemo3.cpp | Befehl über Menü und Taste genau einmal auslösen. | Invoke a command exactly once by menu and by key. |
| About | TVR03 | tvdemo2.cpp | Schließen gibt den Fokus zurück. | Closing restores focus. |
| Kalender / Calendar | TVR03 | calendar.cpp | Dezember und Januar mit Maus und Tastatur wechseln. | Cross the year boundary by mouse and keyboard. |
| Ereignisanzeige / Event Viewer | TVR03 | evntview.cpp | Ausgabe pausieren und im selben Fenster fortsetzen. | Pause and resume output in one window. |
| Uhr / Clock | TVR04 | gadgets.cpp | Uhr aktualisiert sich ohne Tastendruck. | Clock updates without input. |
| Speicher / Memory | TVR04 | gadgets.cpp | Eine .NET-Messgröße mit Einheit und Bedeutung anzeigen. | Label a .NET metric with its unit and meaning. |
| Hintergrund / Background | TVR04 | backgrnd.cpp | Anwenden ändert das Zeichen und lässt den Dialog offen. | Apply changes the character and keeps the dialog open. |
| Rechner / Calculator | TVR05 | calc.cpp | Dieselbe Rechnung mit Tasten und Schaltflächen ausführen. | Compare the same calculation using keys and buttons. |
| ASCII-Tabelle / ASCII table | TVR05 | ascii.cpp | Die Auswahl des Zeichens A zeigt den Wert 65. | Selecting A shows 65. |
| Puzzle | TVR05 | puzzle.cpp | Einen gültigen Zug und einen ungültigen Versuch unterscheiden. | Distinguish a valid move from an invalid attempt. |
| Maus / Mouse | TVR05 | mousedlg.cpp | Doppelklickzeit ändern und mit Abbruch zurücksetzen. | Change the double-click delay and cancel to restore it. |
| Farben / Colors | TVR05 | tvdemo2.cpp | Eine Farbänderung bestätigen und eine zweite verwerfen. | Apply a color change and cancel a second one. |
| Verzeichniswechsel / Change directory | TVR05 | tvdemo2.cpp | Gültiges Testverzeichnis wählen, ungültiges ablehnen. | Accept a test directory and reject an invalid path. |
| Dateibetrachter / File viewer | TVR06 | fileview.cpp | Zweimal F3, zwei Dateien nur lesen, Fenster kacheln und staffeln. | Open two files read-only with F3, then tile and cascade. |
| Kontexthilfe / Context help | TVR07 | tvdemo1.cpp | F1 öffnet die zum Fokus passende Hilfe. | F1 opens help for the focused control. |
| Desktop sichern und laden / Save and restore desktop | TVR07 | tvdemo1.cpp, fileview.cpp | Nach dem Laden den aktuellen Inhalt der referenzierten Datei anzeigen. | Reload current contents from the referenced file. |
| Shell, vereinbart / Shell, agreed | TVR08 | tvdemo3.cpp, ../../source/tvision/tapplica.cpp | Die unten beschriebenen Wechsel am realen System prüfen. | Check the transitions below on real hosts. |
| Videomodus / Video mode | TVR01 | tvdemo3.cpp | Historischen Borland-Modus begründet ausschließen. | Record the exclusion of the historical Borland mode. |

## Shell öffnen / Open shell

Eine Shell ist ein interaktives Befehlsprogramm. Nur nach ausdrücklicher Auswahl im Menü darf die Anwendung eine Sitzung im selben
Terminal starten. Das Menü nennt das Programm. Keine Befehle aus Dokumenten,
keine höheren Rechte und keine Programmsuche in unkontrollierten Ordnern.
Die Sitzung besitzt die Rechte der aufrufenden Person. Bei einer Sperre oder
einem Startfehler keine andere Shell starten. Nur das Fehlen des bevorzugten
Programms erlaubt den angegebenen Ersatz.

A shell is an interactive command interpreter. Only after an explicit menu action may the application open a session in the same terminal.
Show the chosen program. Never pass document commands, elevate privileges
or search untrusted folders. The session runs with the caller's rights.
Only absence permits fallback. A policy denial or startup error must stop it.

| System | Vorrang / Preferred | Falls nicht installiert / If absent |
| --- | --- | --- |
| macOS | `pwsh` | `bash` |
| Windows nativ / Native Windows | `pwsh.exe` | Windows PowerShell (`powershell.exe`) |
| WSL2/Ubuntu und sonstiges Unix / WSL2/Ubuntu and other Unix | `pwsh` | `bash` |

WSL2 verwendet die Linux-Installation. Daraus folgt keine weitere
Plattformzusage. Je Zielsystem den normalen Start und die Ausweichlösung
getrennt prüfen. Wenn beide fehlen, bleibt die Aktion mit Erklärung
deaktiviert. Bei Startfehler bleibt die Anwendung bedienbar. Vor dem Start
die Eingabe pausieren und die Terminalmodi freigeben. Die Ereignisanzeige
darf keine Shell-Eingaben erfassen. Nach `exit` die Größe neu messen, die
Ansicht neu zeichnen und Fokus und ungespeicherten Text erhalten.
Einen Größenwechsel während der Sitzung mitprüfen. Die einheitliche Rückkehr
ist eine bewusste Abweichung vom Unix-Stopp des Originals.

WSL2 uses Linux programs. This creates no wider platform promise. Check
primary and fallback launches separately per host. If neither is installed,
disable the command and explain why. Restore application control on failure.
Pause input and release terminal modes before launch. The viewer must never
capture shell input. After `exit`, measure the terminal again, redraw and
preserve focus and unsaved text. Include a resize during the session.
Uniform return intentionally differs from the original Unix suspension.
