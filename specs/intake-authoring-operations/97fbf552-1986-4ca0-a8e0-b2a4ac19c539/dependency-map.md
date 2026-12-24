# Reihenfolge und Abhängigkeiten / Order and dependencies

Dies ist ein Vorschlag, kein aktives Serienmanifest. Die [JSON-Vorlage](series-proposal.json)
ist maßgeblich für die vorgeschlagenen Kanten.
This proposal is not an active series manifest; the JSON is the source for proposed edges.

```mermaid
flowchart LR
  A["1 Zielprofil / Target"] --> B["2 Host"]
  B --> C["3 tvdemo-Kern / Core"]
  C --> D["4 Views und Darstellung / Display"]
  D --> E["5 Dialoge und Controls"]
  E --> F["6 Editor"]
  E --> G["7 Ressourcen und Hilfe / Resources"]
  F --> H["8 Gesamtabnahme / Acceptance"]
  G --> H
```

Textalternative: 1 legt den Vertrag fest. 2 baut darauf den Hostbetrieb auf.
3 benötigt 2 und liefert den ersten sichtbaren Nachweis. Erst dessen Abnahme
öffnet 4. 5 benötigt 4. 6 und 7 benötigen 5. Ihre gegenseitige Reihenfolge ist
nur eine bevorzugte Anzeigeordnung. 8 benötigt 6 und 7. Wenn ein konkreter
Editor-Consumer Ressourcen benötigt, muss die harte Zusatzkante vor dem Lauf
ausdrücklich in einem aktualisierten Serienvorschlag festgelegt werden.

Text alternative: 1 defines the contract; 2 provides host operation; 3 uses 2 and
provides the first visible proof. Its acceptance opens 4; 5 requires 4. Both 6 and
7 require 5, with only a preferred display order between them. 8 requires 6 and 7.
A consumer-specific resource prerequisite for the editor requires an explicit
updated series proposal before that work starts.

## Neue Priorität / New priority

Die neue Reihe wird vor dem aktiven Evidence-Provenienzabschluss bearbeitet.
Der alte Auftrag bleibt offen; sein Status wird nicht in Completed umgedeutet.
Die historische zehnteilige Serie wird nicht erweitert oder neu geöffnet.
The new series takes priority over the active evidence-provenance task, which
stays open. Do not mark it Completed or reopen/extend the historical ten-part series.

## Review und Ausführung / Review and execution

Nach exakter Authoring-Veröffentlichung folgt ein seriengebundener Intake-Review.
Specify/Implementierung benötigen die dann passenden Freigaben und Voraussetzungen.
Dokumentationserstellung allein startet keine Arbeit an den acht Features.
After exact authoring publication, perform series-bound intake review. Specify
and implementation need their own matching gates and authority. Drafting alone
starts none of the eight features.

## Abnahme zwischen Etappen / Acceptance between stages

TVR01 benötigt die freigegebene Modulliste. Erst nach bestandener Abnahme
aller Pflichtfälle von TVR03 darf TVR04 beginnen. Testfenster in TVR04
benötigen keinen Dateibetrachter. TVR08 wiederholt den Test bei freigegebenem
Dateibetrachter mit echten Dateifenstern. Die Shell bleibt außerhalb des Piloten.

TVR01 requires the approved module list. TVR04 can begin only after all
mandatory pilot cases pass. Its test windows require no file viewer. TVR08
repeats the test with real file windows if approved. The shell stays outside
the pilot.
