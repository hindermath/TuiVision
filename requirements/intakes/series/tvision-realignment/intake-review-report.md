# Prüfung der aktivierten Serie TVR01–TVR08 / Review of the activated series

**24.12.2026 · Ready · 8 von 8 Lastenheften geprüft.** Die Serie ist lokal aktiviert.
TVR01 ist der einzige mögliche Einstieg (`Eligible`). Dafür ist ein eigener Auftrag
nötig. TVR02 bis TVR08 warten auf ihre Voraussetzungen (`Pending`). Kein Feature läuft.

**24 December 2026 · Ready · 8 of 8 intakes reviewed.** The series is active locally.
Only TVR01 is eligible for a separate instruction. TVR02 through TVR08 are pending.
This review started no feature.

[Prüfauftrag / Review request](intake-review-request.json) ·
[Ergebnis / Result](intake-review-result.json) ·
[Serienbeleg / Series receipt](receipt.json) ·
[Aktivierungsbeleg / Activation record](../../../../specs/intake-authoring-operations/d79a0724-5aa9-451e-9d5c-4520ba354a9f/operation.json)

## Befund / Findings

Es gibt keine kritischen, hohen, mittleren oder niedrigen Befunde, keine akzeptierten
Risiken und keine offenen Fragen. Geprüft wurde eine Serie ohne parallele Arbeitsaufträge.
Das Ergebnis ersetzt für die aktiven Texte die [Prüfung der dritten Fassung](../../../../docs/maintenance/tvision-draft-review-v3/intake-review-report.md).
Die frühere Prüfung bleibt als Nachweis zum Entwurf erhalten.

No critical, high, medium or low findings, accepted risks or open questions remain.
This series review covers no campaign workers. It supersedes the draft review for the
published files. The earlier assessment remains available as draft evidence.

## Umfang und Reihenfolge / Scope and order

Die [Modulliste](modules.md) ist durch [IAD016](module-approval.json) abgenommen.
Alle 18 Einträge und drei Plattformfälle stimmen mit der Vorlage überein. Sieben
Punkte bilden die Abnahme ab (TVR01 FR-010 und AC-006, TVR06 FR-009 und AC-008,
TVR08 FR-002, AC-006 und AC-007). Die übrigen 115 sind inhaltlich unverändert.
FR steht für Anforderung, AC für Abnahmekriterium. Insgesamt sind es 69 und 53.

IAD016 records approval of the module list. All 18 entries and three platform cases
match the approved source. Seven clauses reflect that approval. The other 115 retain
their meaning. FR denotes a requirement and AC an acceptance criterion, 69 and 53 in total.

| Etappe / Stage | FR / AC | Geprüfte Abgrenzung | Scope checked |
| --- | ---: | --- | --- |
| [TVR01](../../active/Lastenheft_Tvision-Konformitaetsprofil.md) | 10 / 7 | Ordnet 48 Vertragszeilen zu und prüft die bereits abgenommene Modulliste anhand von IAD016. | Maps 48 contracts and checks the approved module list against IAD016. |
| [TVR02](../../active/Lastenheft_Tvision-Host-Terminalbetrieb.md) | 9 / 6 | Kapselt Betriebssystemaufrufe in C# und trennt reale Terminalprüfungen von Simulationen. | Keeps OS calls in C# adapters and separates real terminal checks from simulations. |
| [TVR03](../../active/Lastenheft_Tvision-Tvdemo-Kern.md) | 9 / 8 | Verlangt About, Kalender und Ereignisanzeige. Alle Pflichtfälle müssen vor TVR04 bestanden und abgenommen sein. | Requires About, calendar and event viewer. All required cases must pass and be accepted before TVR04. |
| [TVR04](../../active/Lastenheft_Tvision-Views-Desktop-Darstellung.md) | 8 / 6 | Prüft Fokus, Ereignisse und Unicode-Zellen. Fensteranordnung nutzt geeignete Testfenster. | Checks focus, events and Unicode cells. Window layout uses suitable test windows. |
| [TVR05](../../active/Lastenheft_Tvision-Dialoge-Controls.md) | 7 / 5 | Trennt Bestätigen, Abbruch und ungültige Eingaben. Tastatur und verständliche Fehlermeldungen gehören zur Abnahme. | Separates confirmation, cancellation and invalid input. Acceptance includes keyboard access and clear errors. |
| [TVR06](../../active/Lastenheft_Tvision-Editor-Dateien.md) | 9 / 8 | Trennt den lesenden Dateibetrachter von TvEdit. Fehler und abgelehntes Überschreiben schützen die vorhandenen Daten. | Separates the read-only viewer from TvEdit. Failures and declined overwrites must preserve existing data. |
| [TVR07](../../active/Lastenheft_Tvision-Ressourcen-Hilfe.md) | 8 / 5 | Verlangt geprüfte Migrationswege für benötigte Altdateien, sichere Ablehnung fehlerhafter Daten und Kontexthilfe. | Requires tested migration paths for needed legacy files, safe rejection of invalid input and context help. |
| [TVR08](../../active/Lastenheft_Tvision-Gesamtabnahme.md) | 9 / 8 | Führt alle aufgenommenen Funktionen zusammen. Prüft echte Dateifenster, Rückkehr aus der Shell und die drei Hostprofile. | Integrates all included functions. Checks real file windows, shell return and the three host profiles. |

Das [Manifest](manifest.json) und der [Ablauf mit Textalternative](dependency-map.md)
stimmen überein. TVR01 bis TVR05 bauen aufeinander auf. TVR06 und TVR07 benötigen
jeweils TVR05. Ihre Reihenfolge ist eine Empfehlung. TVR08 benötigt beide.
Die acht verbindlichen Abhängigkeiten bilden keinen Kreis. Der separate Auftrag
zu Feature 046 bleibt offen und nachrangig. Die zehn früheren Serienmitglieder
bleiben abgeschlossen.

The manifest and order guide agree. TVR01 through TVR05 form a sequence.
Both TVR06 and TVR07 require TVR05. Their relative order is a preference.
TVR08 requires both. The eight mandatory dependencies contain no cycle.
The separate Feature 046 task remains open at lower priority. The ten historical
members remain complete.

## Nachweise und Grenzen / Evidence and limits

Der [Vorschlag](../../../../specs/intake-authoring-operations/d79a0724-5aa9-451e-9d5c-4520ba354a9f/proposal.json) mit SHA-256 `14a2218b00dae8e18f5ace38f53ea9149fdfd875b0ea8f0a47cf3fcf222a552a`
umfasst 32 Dateien. Alle stimmten bei der Übernahme bytegenau überein. Nach dem
Review wechselte in beiden erzeugten Übersichten nur der Hinweis zu TVR01.
Jeder Erstellungsbeleg bindet 17 Quellen und 16 Entscheidungen. Die acht
Lastenhefte verweisen auf ihre eigenen Zielpfade und verlangen gesonderte Aufträge.

The approved digest binds 32 files. Every file matched at publication. After review
only the TVR01 instruction in the two generated views changed. Each receipt binds
17 sources and 16 decisions. The prompts target their own intake and require separate authority.

NIST SSDF und CWE Top 25 gelten für Quellen, Pfade, Eingaben und Berechtigungen.
Der [gemeinsame Vertrag](common-contract.md) begründet die Anwendbarkeit weiterer
Standards. Für WCAG 2.2 AA wurden Gliederung, Verweise und Textalternativen geprüft.
Die Texte führen Fachbegriffe ein und erklären die Reihenfolge auf Deutsch und Englisch.
Produktabnahme, reale Terminaltests auf macOS, Windows und WSL2/Ubuntu, Testabdeckung
und Prüfungen mit assistiver Technik gehören zu späteren Etappen.

NIST SSDF and CWE Top 25 apply to sources, paths, inputs and permissions.
The shared contract explains other standards and exclusions. WCAG 2.2 AA document
checks covered headings, links and text alternatives. The intakes explain terms and
order in German and English. Product acceptance, real terminal tests on macOS, Windows
and WSL2/Ubuntu, test coverage and assistive technology checks belong to later stages.
