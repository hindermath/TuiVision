# Eine Serie pro Worker / One series per worker

DE: Ab 0.4.0 je Worker oder Serienschritt `documentationWrites` angeben und [Dokumentationsnachweise prüfen](documentation-impact.md).

EN: From 0.4.0 declare `documentationWrites` per worker or series step and [verify documentation evidence](documentation-impact.md).

## Deutsch

Ein Worker bearbeitet Aufträge in einem zugeordneten Git-Arbeitsordner
(Worktree). Eine Serie hält diesen Ordner über mehrere Schritte hinweg.
Die unveränderte Standardvorlage startet wie bisher nur ein Feature je Worker.
Für eine Serie mit Koordinator ab 0.4.0 verwende Schema 1.2,
`LocalImplementation` und das aktive Autonomous-Preset. Ältere
Koordinatoren ignorieren zusätzliche Felder. Prüfe deshalb die installierte
Version vor dem Start. Intake Sequencing ist optional.

1. Ergänze im Worker von `parallel-campaign-template.json` das Array
   `series` aus dem Beispiel. Die erste `runId` und `featureInput`
   müssen den Worker-Feldern entsprechen. Jede weitere UUID bezeichnet
   genau einen Schritt der Kampagne. Die Reihenfolge im Array ist bindend.
2. Ersetze beide Musterprüfwerte. `normalizedSha256` ist der SHA-256-Wert
   des UTF-8-Texts nach Entfernen einer führenden Byte-Reihenfolge-Markierung
   und Umwandeln von CRLF und CR zu LF. Eine verpflichtende Intake-Prüfung
   muss alle Serienpfade und Prüfwerte abdecken.
3. Pro Schritt eine eigene unveränderliche Ausgabedatei als `handoffPath`
   und alle weiteren benötigten unveränderlichen Dateien in `handoffFiles`
   angeben. Verwende für veränderliche Quellen eigene Momentaufnahmen.
   Pfade sind relativ zum Worktree, ohne Verweise oder übergeordnete Ordner.
   Pro Datei gelten höchstens 8 MiB. Der Koordinator ermittelt den Rohwert
   `handoffSha256` und die Rohwerte jeder weiteren Datei. Nur deklarierte
   Dateien sind Teil dieses Nachweises.
4. Gleicher `resourceKey` sperrt parallele Nutzung derselben Ressource
   innerhalb der Kampagne. Unabhängige Worker laufen bis `maxConcurrency`
   (eins bis drei). Der Runner erhält den konkreten Eingabepfad als
   `{featureInput}` und im Prompt. Er muss das explizite Ergebnis 1.2 mit
   aktuellem Versuch und eigenem Autonomous-Zustand liefern. Keine Commits,
   kein Wechsel des Arbeitsordners, kein Push.
5. Mit Validate die Angaben prüfen. Erst nach Freigabe Start ausführen.
   Stop lässt laufende Arbeiten auslaufen. Status zeigt je Schritt die
   Versuche. Resume prüft das Manifest, die Runner-Konfiguration, den
   Arbeitsstand, Ergebnisse und Übergaben. Bei Abweichung die Ursache
   klären und den geprüften Stand wiederherstellen. Keine neuen Prüfsummen
   für alte Freigaben eintragen. Das Ergebnis eines gescheiterten Versuchs
   bleibt erhalten. Der nächste Versuch betrifft nur den offenen Schritt.
   Nach inhaltlichen Änderungen eine neue Kampagne freigeben. Technischer
   Abschluss, persönliche Abnahme, Veröffentlichung und Bereinigung sind
   getrennte Entscheidungen.

## Beispiel / Example

```json
{
  "series": [
    {
      "runId": "00000000-0000-0000-0000-000000000001",
      "featureInput": "path/to/intake.md",
      "documentationWrites": [],
      "normalizedSha256": "REPLACE_WITH_FIRST_NORMALIZED_SHA256",
      "handoffPath": "handoffs/first.txt",
      "handoffFiles": ["handoffs/source.txt"]
    },
    {
      "runId": "00000000-0000-0000-0000-000000000002",
      "featureInput": "path/to/second.md",
      "documentationWrites": [],
      "normalizedSha256": "REPLACE_WITH_SECOND_NORMALIZED_SHA256",
      "handoffPath": "handoffs/second.txt",
      "resourceKey": "shared-device"
    }
  ]
}
```

## English

A worker processes requests in its own Git working directory (worktree).
A series keeps this directory across ordered steps. The default template
still runs one feature per worker. Use coordinator 0.4.0 or later, schema
1.2, LocalImplementation and the enabled Autonomous preset. Older
coordinators ignore additional fields, so check the installed version first.
Intake Sequencing is optional.

1. Add the example series array to a worker in the campaign template. Match
   the worker's runId and featureInput to the first step. Each later UUID
   identifies one unique step in this campaign. Array order is binding.
2. Replace both example hashes. The normalized SHA-256 covers UTF-8 text
   after removing one leading byte order mark and converting CRLF and CR
   to LF. Required intake review must cover all series paths and hashes.
3. Declare a distinct immutable handoffPath and list all other required
   immutable files in handoffFiles. Snapshot mutable sources separately.
   Use worktree-relative paths without links or parent segments, up to
   8 MiB per file. The coordinator computes handoffSha256 and the raw hashes
   of all additional files. Evidence covers declared files only.
4. Equal resourceKey values serialize use of a resource within this campaign.
   Independent workers run up to maxConcurrency (one to three). The runner
   receives the actual input as {featureInput} and in its prompt. It must
   return explicit result 1.2 with the current attempt and a unique Autonomous
   state. Do not commit, change worktrees or push.
5. Validate before Start and wait for approval. Stop drains active steps.
   Status shows attempts per step. Resume checks the manifest, runner
   configuration, working state, results and handoffs. Resolve drift and
   restore verified bytes before continuing. Never rehash old approvals.
   Failed attempts remain recorded. Only the unfinished step is retried.
   Approve a new campaign when inputs change. Separate technical completion,
   personal acceptance, publication and cleanup.
