# TVR01–TVR08 zur Aktivierungsfreigabe / Approval for TVR01–TVR08

**Vorbereitet, inaktiv.** Die acht Lastenhefte bilden eine Serie mit der Kennung
`0dc67322-b03f-406b-8234-200000000001`. Das Verzeichnis `staging` enthält Kopien für die spätere Übernahme.
Die Statuswerte darin beschreiben den vorgesehenen Zustand. Die aktuelle
[Erstellungsakte](operation.json) zeigt `Proposed`, also einen Vorschlag ohne Aktivierungsfreigabe.

**Prepared and inactive.** The eight intakes form one series. The identifier above
names it. Files under `staging` show the planned state. The operation record
is still a proposal. Publication has not been approved.

## Freigabe / Approval

Die SHA-256-Prüfsumme ist der Fingerabdruck des [Vorschlags](proposal.json).
Er benennt alle 32 Zieldateien und bindet auch die bisherigen Inhalte der sechs
zu ersetzenden Dateien. Jede Änderung erfordert einen erneuten Abgleich vor der Übernahme.
Die [Vorschau](staging/Pflichtenheft.vorschau.md) hat einen eigenen Namen, damit nur der Index im Projektstamm als aktuell gilt. Bei der Übernahme gilt die Zuordnung von `stagedPath` zu `path` im Vorschlag.
Die [Prüfsummenliste](SHA256SUMS) erfasst zusätzlich die Begleitdateien dieses Pakets.

The SHA-256 digest identifies the exact proposal. It covers all 32 destination
files and the original contents of the six replacements. Recheck any change before
publication. The index preview has a distinct name to keep a single current index. Use the proposal’s `stagedPath` to `path` mapping.
The checksum list also covers this package's supporting records.

> Ich gebe die lokale Aktivierung der acht Lastenhefte TVR01–TVR08 gemäß Vorschlag
> SHA-256 `14a2218b00dae8e18f5ace38f53ea9149fdfd875b0ea8f0a47cf3fcf222a552a` frei.
> Bitte gemeinsam aktivieren und prüfen. Keinen Featurelauf starten.

> I approve local activation of all eight intakes under the proposal digest above.
> Activate and verify them together. Do not start a feature.

## Dateien und Belege / Files and receipts

Ein Lastenheft beschreibt die fachlichen Anforderungen (FR) und ihre Abnahmekriterien
(AC). Jeder Erstellungsbeleg verknüpft Auftrag, Quellen, Entscheidungen und Prüfsumme.
Die Rolle beschreibt den Beitrag zur Serie. TVR01 ist der einzige Einstieg.
[Serienvorschlag](series-proposal.json), [Abhängigkeiten](staging/requirements/intakes/series/tvision-realignment/dependency-map.md)
und [Manifest](staging/requirements/intakes/series/tvision-realignment/manifest.json) zeigen Reihenfolge, Prüfbedingungen und Zielpfade.

An intake describes requirements (FR) and acceptance criteria (AC). A receipt links
each intake to its sources, decisions and digest. Roles describe contributions to the
series. TVR01 is the only starting point. The series proposal, dependencies and manifest
show the order, prerequisites and destination paths.

| Lastenheft / Intake | Thema / Topic | Rolle / Role | FR | AC | Beleg / Receipt |
| --- | --- | --- | ---: | ---: | --- |
| [TVR01](staging/requirements/intakes/active/Lastenheft_Tvision-Konformitaetsprofil.md) | Produktvertrag und tvision-Konformitätsprofil / Product contract and tvision conformance profile | Root | 10 | 7 | [Beleg / Receipt 1](staging/specs/intake-authoring-receipts/Lastenheft_Tvision-Konformitaetsprofil.json) |
| [TVR02](staging/requirements/intakes/active/Lastenheft_Tvision-Host-Terminalbetrieb.md) | Host-Terminalbetrieb und Eingabegrundlage / Host terminal lifecycle and input foundation | Foundation | 9 | 6 | [Beleg / Receipt 2](staging/specs/intake-authoring-receipts/Lastenheft_Tvision-Host-Terminalbetrieb.json) |
| [TVR03](staging/requirements/intakes/active/Lastenheft_Tvision-Tvdemo-Kern.md) | Interaktiver tvdemo-Kern und Framework-Kernsemantik / Interactive tvdemo core and framework core semantics | Pilot | 9 | 8 | [Beleg / Receipt 3](staging/specs/intake-authoring-receipts/Lastenheft_Tvision-Tvdemo-Kern.json) |
| [TVR04](staging/requirements/intakes/active/Lastenheft_Tvision-Views-Desktop-Darstellung.md) | Vollständige View-, Desktop-, Menü- und Darstellungsverträge / Complete view, desktop, menu, and display contracts | Framework | 8 | 6 | [Beleg / Receipt 4](staging/specs/intake-authoring-receipts/Lastenheft_Tvision-Views-Desktop-Darstellung.json) |
| [TVR05](staging/requirements/intakes/active/Lastenheft_Tvision-Dialoge-Controls.md) | Dialoge, Formulare und Standardcontrols / Dialogs, forms, and standard controls | Framework | 7 | 5 | [Beleg / Receipt 5](staging/specs/intake-authoring-receipts/Lastenheft_Tvision-Dialoge-Controls.json) |
| [TVR06](staging/requirements/intakes/active/Lastenheft_Tvision-Editor-Dateien.md) | Editor-, Datei- und Textanwendungen / Editor, file, and text applications | Framework | 9 | 8 | [Beleg / Receipt 6](staging/specs/intake-authoring-receipts/Lastenheft_Tvision-Editor-Dateien.json) |
| [TVR07](staging/requirements/intakes/active/Lastenheft_Tvision-Ressourcen-Hilfe.md) | Ressourcen, Hilfe und gezielte Formatmigration / Resources, help, and targeted format migration | Framework | 8 | 5 | [Beleg / Receipt 7](staging/specs/intake-authoring-receipts/Lastenheft_Tvision-Ressourcen-Hilfe.json) |
| [TVR08](staging/requirements/intakes/active/Lastenheft_Tvision-Gesamtabnahme.md) | Erweiterte Referenzanwendung und Gesamtabnahme / Extended reference application and overall acceptance | Closure | 9 | 8 | [Beleg / Receipt 8](staging/specs/intake-authoring-receipts/Lastenheft_Tvision-Gesamtabnahme.json) |

## Umfang und Grenzen / Scope and limits

- Die [Modulliste TVR-3](staging/requirements/intakes/series/tvision-realignment/modules.md) ist durch [IAD016](staging/requirements/intakes/series/tvision-realignment/module-approval.json)
  abgenommen. Die 18 Einträge und die drei Plattformfälle blieben erhalten.
  TVR01 weist die Entscheidung nach. Die Shell gehört zu TVR08.
- Gegenüber der dritten Fassung betreffen die Anpassungen der Anforderungen und
  Prüffälle TVR01 FR-010 und AC-006, TVR06 FR-009 und AC-008 sowie TVR08 FR-002,
  AC-006 und AC-007. Die übrigen 115 Punkte bleiben inhaltlich gleich.
- Nach Freigabe gemeinsam 26 Dateien anlegen und sechs aktualisieren.
  Betroffen sind die Review-Regel, die Intake-Konfiguration, Inventar und Profil
  sowie die beiden erzeugten Übersichten im Projektstamm. Die zehn abgeschlossenen
  Aufträge bleiben im Archiv. Der bisherige Einzelauftrag bleibt offen.
- Vor der Übernahme alle Ausgangsstände, Belege und Prüfsummen abgleichen.
  Bei Abweichungen stoppen. Keine Teilserie veröffentlichen.
  Kein Commit, Push, Featurestart oder automatischer Folgelauf ist freigegeben.

The [approved module list](staging/requirements/intakes/series/tvision-realignment/modules.md) keeps all 18 entries and three platform
cases. TVR01 records approval and TVR08 includes shell access. Seven clauses listed above
reflect approval. The other 115 retain their meaning. Local activation would add 26 files
and update six, covering review policy, intake configuration, inventory, profile and two
generated views. Keep ten completed items archived and the existing standalone task open.
Check all original files, receipts and hashes first. Stop on drift. Never publish part
of the series. No commit, push, feature or automatic follow-up is authorized.

## Prüfung und spätere Übergabe / Checks and later handoff

In einer isolierten Arbeitskopie wurden die Zielpfade, alle acht Belege, das
[Serienprotokoll](series-operation.json), der [Serienbeleg](staging/requirements/intakes/series/tvision-realignment/receipt.json)
und die erzeugten Übersichten abgeglichen. Die lokale Prüfung des GitHub-Workflows
bestätigte 20 eindeutige Belege einschließlich der bestehenden Aufträge.
Bash und PowerShell erkannten auch absichtlich geänderte Kopien von TVR01 und
Manifest. Es gibt acht verbindliche Abhängigkeiten. TVR06 vor TVR07 ist eine Empfehlung.
Jeder Beleg nennt 17 Quellen, zusammen 24 verschiedene Dateien, und 16 Entscheidungen.
Es gibt keine offenen Fragen zur Erstellung.

Für NIST SSDF und CWE Top 25 wurden Pfade, Herkunft und Freigabegrenzen geprüft.
Der [gemeinsame Vertrag](staging/requirements/intakes/series/tvision-realignment/common-contract.md) erklärt weitere Standards
und begründet Ausnahmen. Für WCAG 2.2 AA wurden Überschriften, Linkziele und
Textalternativen geprüft. Laufzeit-, Plattform- und assistive Tests stehen noch aus.

The isolated checkout verified destination bindings, all eight receipts, sequencing
records and generated views. The local workflow check confirmed 20 unique receipts
including existing work. Both shells rejected changed copies of TVR01 and the manifest.
Eight dependencies are mandatory. TVR06 before TVR07 is a preference. Each receipt lists
17 sources and 16 decisions, with 24 distinct sources overall and no open authoring questions.
Path, provenance and approval checks support NIST SSDF and CWE Top 25. The common contract
records applicability. WCAG 2.2 AA checks covered headings, link targets and text alternatives.
Runtime, platform and assistive testing remain open.

Der frühere Inhaltsreview betrifft nur Entwurf 3. Erst nach Aktivierung folgt eine
eigene Prüfung der acht endgültigen Dateien mit dem [Serienauftrag](staging/requirements/intakes/series/tvision-realignment/intake-review-request.json).
Der folgende Befehl wurde hier nicht ausgeführt.

The earlier review covers draft 3 only. After activation the eight final files require
a separate series review using the linked request. This command has not run.

```text
$speckit-intake-review requirements/intakes/series/tvision-realignment/intake-review-request.json
```
