# Dritte Fassung der acht Lastenhefte / Third review of eight drafts

**Fachlich aktivierbar.** Der Status `Ready` gilt für den Inhalt der
[dritten Fassung](../../../specs/intake-authoring-operations/97fbf552-1986-4ca0-a8e0-b2a4ac19c539/README.md).
Alle sieben früheren Befunde sind behoben. Die acht Aufträge bleiben gesperrt.
Dieser Bericht erteilt keine Freigabe für Veröffentlichung oder Umsetzung.

**Content ready for activation.** The result covers the third draft only.
All seven earlier findings are resolved. All eight requests remain blocked.
This review grants no publication or implementation authority.

## Entscheidung zur Modulliste / Module decision

Die [Modulliste](../../../specs/intake-authoring-operations/97fbf552-1986-4ca0-a8e0-b2a4ac19c539/modules.md)
ist ein Vorschlag. TVR01 muss sie zur Freigabe vorlegen. Diese spätere
Entscheidung ist eine Bedingung für den Abschluss von TVR01. Sie ist keine
Voraussetzung für die Prüfung der Entwürfe. Die Pilotfunktionen und die
Shell in TVR08 stehen fest. Damit ist die frühere Frage Q01 beantwortet.

The module list is proposed. TVR01 submits it for approval before closing
that stage. This later decision does not block draft review. Pilot scope and
the TVR08 shell are settled, resolving Q01.

| System | Bevorzugt / Preferred | Wenn nicht installiert / If absent |
| --- | --- | --- |
| macOS | `pwsh` | `bash` |
| Windows nativ / Native Windows | `pwsh.exe` | `powershell.exe` |
| WSL2/Ubuntu | `pwsh` | `bash` |

Bei gesperrtem Start darf die Anwendung keine andere Shell öffnen. Fehlen
beide Programme, erklärt sie die deaktivierte Aktion. Nach `exit` prüft
TVR08 die Terminalgröße, den Fokus und den ungespeicherten Text.

A denied launch cannot trigger another shell. Explain the disabled action if
both programs are missing. After exit check terminal size, focus and unsaved text.

## Einzelprüfung / Individual review

FR steht für Anforderung, AC für Abnahmekriterium. Insgesamt wurden 69
Anforderungen und 53 Kriterien auf Deutsch und Englisch geprüft.
IR007 betrifft alle acht Texte. Der Einstieg erklärt Kennung, Sperre und
Arbeitsablauf. Die Etappen erklären ihre Fachbegriffe und verlinken das
[Glossar](../../../specs/intake-authoring-operations/97fbf552-1986-4ca0-a8e0-b2a4ac19c539/terms.md).

FR means requirement and AC means acceptance criterion. The review covered
69 requirements and 53 criteria in both languages. IR007 applies across all
eight drafts. Each explains the identifier, blocked state, workflow and
stage-specific terms, with a link to the glossary.

| Entwurf / Draft | FR / AC | Ergebnis DE | Result EN |
| --- | --- | --- | --- |
| [TVR01](../../../specs/intake-authoring-operations/97fbf552-1986-4ca0-a8e0-b2a4ac19c539/staging/intakes/Lastenheft_Tvision-Konformitaetsprofil.md) | 10 / 7 | IR003, IR006. TVR01 muss die vollständige Liste zur Entscheidung vorlegen. Ohne dokumentierte Freigabe mit Datum, Version und Prüfsumme bleibt TVR01 offen. | Submit the full list. TVR01 cannot close without dated approval, version and hash. |
| [TVR02](../../../specs/intake-authoring-operations/97fbf552-1986-4ca0-a8e0-b2a4ac19c539/staging/intakes/Lastenheft_Tvision-Host-Terminalbetrieb.md) | 9 / 6 | IR005. Beide Sprachen begrenzen direkte Systemaufrufe auf die C#-Adapter. AC-006 verlangt die Prüfung der Aufrufstellen. | Both languages restrict direct OS calls to C# adapters. AC-006 checks call sites. |
| [TVR03](../../../specs/intake-authoring-operations/97fbf552-1986-4ca0-a8e0-b2a4ac19c539/staging/intakes/Lastenheft_Tvision-Tvdemo-Kern.md) | 9 / 8 | IR001, IR004. Pflichtfälle müssen bestehen. Kalendergröße bleibt fest. Kacheln und Staffeln sind im Pilot gesperrt. Wiederholter Aufruf pausiert die Ereignisanzeige und setzt sie fort. | Mandatory cases must pass. Calendar size stays fixed. Tile and Cascade stay disabled. Repeat calls pause and resume the viewer. |
| [TVR04](../../../specs/intake-authoring-operations/97fbf552-1986-4ca0-a8e0-b2a4ac19c539/staging/intakes/Lastenheft_Tvision-Views-Desktop-Darstellung.md) | 8 / 6 | IR004, IR006. FR-007 grenzt die fünf Familien ein. Geeignete Testfenster prüfen die Anordnung unabhängig vom späteren Dateibetrachter. | FR-007 identifies five families. Eligible test windows verify layout independently of the later file viewer. |
| [TVR05](../../../specs/intake-authoring-operations/97fbf552-1986-4ca0-a8e0-b2a4ac19c539/staging/intakes/Lastenheft_Tvision-Dialoge-Controls.md) | 7 / 5 | AC-002 vergleicht Anfangswert, Bestätigung, Abbruch und ungültige Eingabe. C023 bleibt bei TVR06. | AC-002 compares initial value, OK, cancel and invalid input. TVR06 owns C023. |
| [TVR06](../../../specs/intake-authoring-operations/97fbf552-1986-4ca0-a8e0-b2a4ac19c539/staging/intakes/Lastenheft_Tvision-Editor-Dateien.md) | 9 / 8 | IR002, IR006. C023 und C024 decken Überschreibkonflikte und Schließen ab. Auch bei teilweisem Schreibfehler müssen bisherige Zieldatei und bearbeiteter Text erhalten bleiben. | C023 and C024 cover overwriting and closing. A failure during saving must preserve both the previous file and pending edits. |
| [TVR07](../../../specs/intake-authoring-operations/97fbf552-1986-4ca0-a8e0-b2a4ac19c539/staging/intakes/Lastenheft_Tvision-Ressourcen-Hilfe.md) | 8 / 5 | IR006. C025 bis C030 sind zugeordnet. AC-003 verbietet auch die teilweise Übernahme fehlerhafter Daten. | C025–C030 have an owner. AC-003 also prevents partial acceptance of invalid data. |
| [TVR08](../../../specs/intake-authoring-operations/97fbf552-1986-4ca0-a8e0-b2a4ac19c539/staging/intakes/Lastenheft_Tvision-Gesamtabnahme.md) | 9 / 8 | IR001, IR003, IR004, IR006. Die exakte Liste aus TVR01, die verpflichtende Shell und die drei Hostprotokolle sind prüfbar. C038 bleibt von realer Hostbedienung getrennt. | Verify the exact TVR01 list, mandatory shell and three host records. Keep C038 separate from actual terminal use. |

## Prüfung der Serie / Series checks

- TVR01 ist der einzige Einstieg. TVR02 benötigt TVR01, der Pilot TVR03 benötigt TVR02. Erst der bestandene Pilot öffnet TVR04, danach folgt TVR05. TVR06 und TVR07 benötigen jeweils TVR05 und können in beliebiger Reihenfolge abschließen. TVR08 benötigt beide. Acht verbindliche Abhängigkeiten und eine Empfehlung stimmen mit den Texten überein.
- Die Prüfung bestätigte 48 eindeutige Vertragszuständigkeiten und 16 Familien. Die 75 Header, 50 Auditpfade und neun Pilotquellen wurden mit den Git-Objekten von `af3a429` verglichen. Das Entwurfsinventar ergänzt die beiden Dateien der Ereignisanzeige. Das aktive Profil bindet weiterhin den bisherigen Bestand.
- Die 29 Paketprüfsummen stimmen. PowerShell und Bash bestätigen den Entwurf und das Prüfergebnis. Die Projektprüfung erfasst 167 historische Anforderungen, zehn abgeschlossene Serienmitglieder, einen getrennten offenen Auftrag und null ausführbare Serienziele. In getrennten Kopien wurden 14 unzulässige Änderungen am Entwurfsstatus und 19 weitere Serienfehler erkannt.
- Für NIST SSDF und CWE Top 25 wurden Eingabegrenzen, Rechte, Dateischutz und die Rückkehr aus der Shell geprüft. Die [gemeinsamen Regeln](../../../specs/intake-authoring-operations/97fbf552-1986-4ca0-a8e0-b2a4ac19c539/common-contract.md) begründen die Anwendbarkeit weiterer Standards. Keine Zugangsdaten oder unnötigen persönlichen Daten in den acht Texten festgestellt. WCAG 2.2 AA wurde anhand von Textalternativen, Tastaturwegen und Fokusregeln betrachtet.
- Der lokale Release-Build im separaten Klon und 1.074 Lösungstests bestanden. Die abschließende Klarstellung zur Shell und zur offenen Listenfreigabe wurde anschließend mit den Serienprüfungen kontrolliert. Der Produktcode blieb unverändert. Kein NuGet-Audit, keine neue Messung der Testabdeckung, kein DocFX-Lauf und keine reale Shell-, Plattform- oder Hilfsmittelabnahme.

TVR01 is the only root. TVR02 precedes the pilot. Pilot acceptance gates
TVR04, followed by TVR05. TVR06 and TVR07 depend on TVR05 and may finish
in either order. Both gate TVR08. Eight mandatory dependencies and one
preference match the texts. All 48 owners and 16 families match. Git checks
covered 75 headers, 50 audit paths and nine pilot sources. The draft adds
two viewer files. The active profile still binds the previous inventory.

All 29 package checksums match. Both shells validated the draft and review.
Checks covered 167 historical requirements, ten completed items, one separate
follow-up and zero executable series items. Tests rejected 14 draft mutations
and 19 other invalid series cases. NIST SSDF and CWE Top 25 checks covered
input, permissions, files and shell return. The eight texts disclosed no
credentials or unnecessary personal data. WCAG 2.2 AA review covered text
alternatives, keyboard access and focus rules.

The isolated local Release build and 1,074 solution tests passed. Series
checks covered the final shell and pending-list clarification afterwards.
Product code was unchanged. No NuGet audit, coverage measurement, DocFX run
or actual shell, platform or assistive technology acceptance was performed.

## Prüfbasis und nächster Schritt / Evidence and next step

[Prüfauftrag / Request](intake-review-request.json) ·
[Ergebnis / Result](intake-review-result.json) ·
[Vorherige Prüfung / Previous review](../tvision-draft-review/intake-review-report.md)

`b77b5ddb-f993-43f5-8932-bf2a990b98d6` · Series · Schema 1.1 ·
`level2-lastenheft` · 8 Ziele / targets · 0 Worker.
Die dritte Prüfung ersetzt die frühere Bewertung für die neuen Texte.
Keine offenen Befunde aller vier Schweregrade, keine offenen Prüffragen,
keine akzeptierten Risiken. Vor Aktivierung die endgültigen Pfade, das
ergänzte Inventar mit Profilprüfsumme, die Belege und den exakten Vorschlag
zur Freigabe vorbereiten. Nach Veröffentlichung die Serie an den endgültigen
Pfaden prüfen. Ein Featurestart benötigt einen eigenen Auftrag.

This review supersedes the earlier assessment for the new texts. No open
findings at any severity, open review questions or accepted risks. Prepare
final paths, the extended inventory and profile digest, receipts and the
exact proposal for approval. Review the published series at its final paths.
Feature work needs separate authorization.
