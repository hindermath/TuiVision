# Projekttransparenz-Vertrag / Project transparency contract

## Zweck / Purpose

Reproduzierbare Projekttransparenz: gleiche Git-Objekte, Konfiguration,
Werkzeugversion und gleicher Stichtag erzeugen gleiche Ergebnisse.
Bestand und Aktivitaet sind keine Qualitaets-, Sicherheits-, Ausbildungs-
oder KI-Produktivitaetsnachweise. Keine Personenranglisten.

Reproducible project transparency: identical Git objects, configuration,
tool version and cutoff produce identical results. Inventory and activity
do not prove quality, security, learner attainment or AI productivity.
Never rank people using lines or commits.

## Quellen und Grenzen / Sources and boundaries

- Git-Quellrevision, Konfiguration, Methodik, Renderer und generierter Abschnitt
  werden gebunden. / Bind Git revision, configuration, methodology, renderer
  and generated section.
- Status prueft Reproduzierbarkeit und Aktualitaet getrennt, ohne Schreiben.
  / Status checks reproducibility and freshness separately, without writes.
- Init und Update verlangen aktuellen Auftrag, Vorschau und sauberen Git-Stand.
  / Init and Update require current authority, preview and a clean worktree.
- Kein Fetch, Tool-Install, Stash, Commit, Push oder Merge durch das Preset.
  / No fetch, tool installation, stash, commit, push or merge by the preset.
- Fehlende oder unvollstaendige Quellen blockieren mit Exitcode 2.
  Drift liefert 1; Erfolg liefert 0. / Missing or incomplete sources block
  with exit 2; drift is 1; success is 0.
- Referenzszenarien sind aus, bis das Projekt sie ausdruecklich aktiviert.
  Sie bleiben Modellrechnungen. / References are off until explicitly enabled;
  they remain model estimates, never measured time savings.
- Historische Eintraege und manuelle Abschnitte erhalten. Pilotkontexte
  ersetzen keine bestehende Statistik. / Preserve history and authored
  sections. Pilot contexts do not replace existing statistics.
- Gemeinsame Ausgaben sequenziell nach Feature-/Implementierungsabschluss
  pflegen. / Serialize shared updates after feature/implementation completion.

## Bedienung / Operation

Nutze die installierten `speckit.statistics-init`,
`speckit.statistics-status` und `speckit.statistics-update` Commands.
Der Konfigurationspfad bestimmt einen getrennten Kontext; darin liegen
`config.json`, `report.md` und `snapshot.json`.
Konfiguration nach Init bewusst pruefen und committen, bevor Update startet.
Die Git-Lieferung erfolgt ausserhalb dieses Presets unter eigener Autoritaet.

Use the installed commands with an explicit context. The configuration
directory contains configuration, report and snapshot. Review and commit the
configuration after Init before running Update. Git delivery is separate and
requires its own authority.

## Messgrenzen / Measurement boundaries

DE: Ergänze den Laufbericht getrennt vom Git-Ledger um Lauf-, Worker-, Schritt- und
Versuchs-ID, Basis-Commit und Hash des uncommitteten Diffs. Trenne Produktarbeit von
generierten Nachweisen. Erfasse Start, Ende, aktive Intervalle, Wartezeiten, Prüfhalt,
Wiederholung mit Ursache und endgültigen Fehler jeweils gesondert. Bilde für die Gesamtdauer
die Vereinigung überlappender Intervalle und weise Worker-Zeit separat aus. Unbekannte
Zeiten bleiben offen. Zähle pro Schritt nur einen Abschluss. Eine Messkopie oder ein Commit
benötigt eigene Befugnis.

EN: In the run report, separately from the Git ledger, record run, worker, step and attempt
IDs, base commit and uncommitted diff digest. Separate product work from generated evidence.
Distinguish start, finish, active intervals, waiting, planned gates, retries with cause and
terminal failure. Use the union of overlapping intervals for total elapsed activity and show
worker time separately. Leave unknown times open. Count one completion per step. A
measurement copy or commit needs distinct authority.

## Nutzungshilfe / Reader help

DE: Reproduzierbare Projekttransparenz aus Git-Daten zeigen, nicht KI-Produktivität messen. Diese Vorlage ist ein auszufüllender Starter, kein bestandener Nachweis. Vorhandene passende Evidence weiterverwenden.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-project-statistics-governance/blob/main/docs/user-guide.md).

EN: Show reproducible project transparency from Git data, not measured AI productivity. This template is a starter to complete, not passed evidence. Reuse suitable existing evidence.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-project-statistics-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.

## Optionale Feature-Läufe / Optional feature runs

DE: Wenn das Projekt Laufzahlen erhebt, führe sie getrennt von Git-Messungen.
Verwende je Lauf, Serie und Feature eine stabile Identität. Zähle kumulativ
gestartet, ausgeführt und abgeschlossen nach geprüften Belegen. Ordne jeder
Ausführung genau einen belegten Modus zu (manuell, autonom seriell, autonom
parallel, gemischt oder unklar). Wiederaufnahme und Kopien zählen einmal.
Prüfe die Quellen vor der Bereinigung. Gib nur freigegebene Summen weiter.

EN: If the project tracks feature runs, keep them separate from Git metrics.
Use a stable identity per run, series and feature. Count reviewed starts,
executions and completions cumulatively. Assign each execution one evidenced
mode (manual, autonomous serial, autonomous parallel, mixed or unknown).
Deduplicate resumes and copies. Check sources before cleanup. Share only
authorized totals.

DE: Prüfe die SHA-256 jedes Belegs am Original. Übernimm je Identität
den höchsten belegten Stand. Kläre widersprüchliche Belege vor der
Auswertung. Ein Abschluss umfasst Start und Ausführung. Bei bloßem Start
bleibt der Modus `unknown`. Nur für Ausführungen muss die Summe der fünf
Modi genau der Zahl der Ausführungen entsprechen. Die optionale Liste
bleibt außerhalb des Git-Ledgers. Die Befehle erfassen sie nicht automatisch.

EN: Verify each evidence SHA-256 against its original. Use the highest
evidenced stage per identity. Resolve conflicting evidence before counting.
Completion includes both start and execution. Use `unknown` for start-only
records. Partition executions alone across the five modes so their sum
equals the execution count. Keep the optional list outside the Git ledger.
The commands do not collect it automatically.

| Modus / Mode | Beleg / Evidence |
| --- | --- |
| `manual` | Schrittweise Steuerung durch die Person, auch mit Assistenz. / Stepwise user control, including assisted work. |
| `serial` | Autonome Ausführung außerhalb einer Kampagne. / Autonomous execution outside a campaign. |
| `parallel` | Belegte Ausführung mit Kampagne und Worker, auch ohne zeitliche Überschneidung. / Evidenced campaign and worker execution, even without overlap. |
| `mixed` | Mehrere Arten während der Ausführung. Vorplanung allein genügt nicht. / Multiple modes in substantive execution. Planning alone does not qualify. |
| `unknown` | Ausführungsart unklar. Fehlende Belege beweisen keine manuelle Steuerung. / Inconclusive mode. Missing evidence does not establish manual control. |
