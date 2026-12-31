# Dokumentationsprüfung auf allen Agentenflächen / Documentation review across agent surfaces

## Deutsch

Eine Agentenfläche ist eine Datei, aus der ein KI-Werkzeug Anweisungen liest.
Prüfe für jede Änderung die Dokumentation bei der Planung und erneut am
endgültigen Diff, also dem Vergleich mit dem Ausgangsstand. Folge den Wegen
vom Einstieg zu Anleitungen, Beispielen, Vorlagen und Übersetzungen. Prüfe
auch die tatsächlich verwendeten Befehle nach Installation oder Aktualisierung.

### Erst das Beispiel prüfen

Nutze Python 3.9 oder neuer ohne Zusatzpakete. Unter Windows verwende
`python` statt `python3`. Starte im Quellpaket den folgenden Lesetest.
Er prüft die drei Dateien des [Beispielinventars](../tests/fixtures/parity/surfaces.json).

```sh
python3 -B scripts/check-documentation-parity.py tests/fixtures/parity/surfaces.json
```

Erwartet wird `PASS: 3 geprüfte Dateien / files checked` mit Rückgabewert 0.
Das Beispiel prüft nur die mitgelieferten Dateien. Für das eigene Projekt
lege nach Sichtung der gepflegten Dateien eine eigene `surfaces.json` im
Projektstamm an. Verwende relative Pfade mit Schrägstrichen. Nach Installation
im üblichen Preset-Verzeichnis starte dort den folgenden Befehl.

```sh
python3 -B .specify/presets/agent-parity-governance/scripts/check-documentation-parity.py surfaces.json
```

### Inventar und Grenzen

1. Erfasse in `surfaces` alle gepflegten Anweisungen (`kind` = `guidance`),
   Vorlagen (`template`) und erzeugten Befehle (`command`) mit ihrem jeweiligen
   `path`. Übernimm jeweils genau einmal den Abschnitt zwischen den Markierungen
   `documentation-review:start` und `documentation-review:end` einschließlich
   der Markierungen aus dem [Agentenzusatz](../templates/agent-file-addendum.md).
2. Bewahre lokale Ergänzungen außerhalb des Abschnitts. Begründe absichtliche
   Abweichungen als `deviation` mit `reason`, `owner` und `trigger` für die
   erneute Prüfung. Keine Abweichung hebt die gemeinsame Pflicht auf.
3. Nenne für jeden Befehl unter `template` den deklarierten Vorlagenpfad und
   unter `expected` eine getrennte, geprüfte Ausgabe aus der vollständigen
   Zusammensetzung einschließlich lokaler Ergänzungen. Sichere diese vor
   Änderungen. Kopiere nie den ungeprüften Iststand als Referenz. Binde die
   Referenz mit `templateSha256` an die geprüfte Vorlage. Diese Prüfsumme
   kennzeichnet den gesamten Vorlagentext. Berechne sie wie unten für die
   tatsächlich verwendete Datei. Prüfe die Herkunft vor der Übernahme.
4. Bei Fehler 1 prüfe den genannten Pfad oder die Referenz. Fehler 2 bedeutet
   falsche Befehlsargumente. Prüfe die Vorschau und erzeuge Ausgaben erst nach
   Freigabe aus der Quelle neu. Wiederhole die Prüfung am endgültigen Diff.

### Prüfsumme / Checksum

```sh
python3 -c "import hashlib,pathlib; print(hashlib.sha256(pathlib.Path('template.md').read_text(encoding='utf-8-sig').encode('utf-8')).hexdigest())"
```

Der Prüfer liest UTF-8 und vereinheitlicht Zeilenenden sowie eine optionale
Anfangsmarkierung (BOM). Er schreibt nichts und startet keine Agenten.
Er prüft deklarierte Dateien, gemeinsame Abschnitte und die ganze Ausgabe.
Menschen prüfen die Vollständigkeit des Inventars, die Herkunft der Referenz
und die fachliche Richtigkeit. Die Prüfung ersetzt keine Freigabe.

### Gemeinsamer Nachweis

Verwende den vorhandenen Dokumentationsnachweis. Version 1.2 ergänzt 1.1 um
die sortierten `changedPaths` und `changeSetSha256` auf oberster Ebene.
Verknüpfe je `changeId` genau eine Entscheidung mit `planningReview`,
`finalReview`, `affectedDocuments`, `reviewedDocuments`, `validationResults`,
`exampleVerification` und `languageParity`. Wiederhole die Prüfung bei
weiteren Änderungen. Die inhaltliche Nachweisprüfung bleibt beim zuständigen
Dokumentationsverfahren.

- `UpdateRequired` — Betroffene Dokumente gemeinsam ändern und prüfen.
- `NoUpdateRequired` — Geprüfte Bereiche nennen und begründen, warum sie stimmen.
- `GeneratedUpdate` — Quelle ändern, mit dem dokumentierten Werkzeug neu
  erzeugen und Ausgaben prüfen.
- `FollowUp` — Nur außerhalb des akzeptierten Umfangs. Zuständigkeit, Frist,
  Restrisiko, Umfangsgrenze, Prüfanlass und Nachweis nennen. Für Sicherheit,
  Bedienung oder inkompatible Änderungen die ausdrückliche Risikoannahme belegen.

## English

An agent surface is a file an AI tool reads for instructions. Review
documentation for every change at planning and again against the final diff,
the comparison with the starting point. Trace entry points through guides,
examples, templates and translations. Check resolved commands after installation
or updates as well.

### Try the example first

Use Python 3.9 or later without extra packages. On Windows use `python` in
place of `python3`. Run this read-only check from the source package. It
checks three files in the [example inventory](../tests/fixtures/parity/surfaces.json).

```sh
python3 -B scripts/check-documentation-parity.py tests/fixtures/parity/surfaces.json
```

Expect `PASS: 3 geprüfte Dateien / files checked` and exit code 0. This covers
only the example. Review your maintained files and prepare your own
`surfaces.json` in the project root using relative paths with forward slashes.
After installation in the usual preset directory run this from that root.

```sh
python3 -B .specify/presets/agent-parity-governance/scripts/check-documentation-parity.py surfaces.json
```

### Inventory and limits

1. In `surfaces` list all maintained instructions (`kind` = `guidance`),
   templates (`template`) and generated commands (`command`) with their
   respective `path`. Include the section from `documentation-review:start`
   through `documentation-review:end` from the [agent addendum](../templates/agent-file-addendum.md)
   exactly once in each file, including both markers.
2. Keep local extensions outside this section. Document intentional deviations
   in `deviation` with `reason`, `owner` and review `trigger`. The shared review
   remains mandatory.
3. For each command give the declared template path in `template`. Use a
   separate approved rendering of the full composition including local
   additions as `expected`. Back it up. Never copy unverified actual output
   as the reference. Bind the reference to the reviewed template using
   `templateSha256`, a checksum of the entire template text. Run the
   checksum example above with the actual template path and verify its origin.
4. On exit 1 check the reported file or reference. Exit 2 indicates incorrect
   arguments. Preview changes and regenerate from source only after approval.
   Repeat the check against the final diff.

The checker reads UTF-8, normalizing line endings and an optional byte order
mark (BOM). It writes nothing and launches no agents. It checks declared
files, shared sections and full output. People check inventory completeness,
reference provenance and accuracy. A passing check grants no approval.

### Shared evidence

Use the existing documentation record. Version 1.2 extends 1.1 with sorted
`changedPaths` and `changeSetSha256` at the root. Link exactly one decision
per `changeId` to `planningReview`, `finalReview`, `affectedDocuments`,
`reviewedDocuments`, `validationResults`, `exampleVerification` and
`languageParity`. Repeat the review on further changes. The documentation
workflow remains responsible for validating the evidence.

- `UpdateRequired` — Update and check affected documents together.
- `NoUpdateRequired` — Name reviewed areas and explain why they remain accurate.
- `GeneratedUpdate` — Update the source, regenerate with the documented tool
  and check outputs.
- `FollowUp` — Only outside accepted scope. Give owner, due date, residual
  risk, scope boundary, review trigger and evidence. For security, usage or
  breaking changes include explicit risk acceptance.

## Dokumente vor der Übergabe / Documents before handoff

DE: Vergleiche bei Planung und Abschluss alle Leserwege mit dem Gesamtdiff seit dem
gebundenen Start. Je betroffenem Pfad genau ein Eigentümer in `affectedDocuments`. Ein
Eintrag in `reviewedDocuments` ist nur eine Prüfung. Geänderte Quelle separat als
`UpdateRequired` führen. Für `GeneratedUpdate` nur Ausgaben angeben, die Quelle in
`generatedSource.path` referenzieren. Nach dem Rendern Ausgabe neu lesen, Hash und relative
Ziele prüfen. Fehlende, ignorierte oder doppelt zugeordnete Pflichtdateien sperren die
Übergabe.

Prüfe Beispiele vom dokumentierten Startordner aus mit den ausgelieferten Dateien.
Vergleiche Ergebnis, Fehler, Korrektur und Ende. Protokolliere die beobachteten Werte. Nutze
vor jeder Übergabe dieselbe vertrauenswürdige 1.2-Prüfung wie beim Abschluss. Bei Korrektur
nur betroffene Prüfungen und Abhängigkeiten in einer neuen, separat autorisierten Kopie
unabhängig wiederholen. Originalstatus und Quittungen erhalten. Neue ID mit Vorgänger-ID,
Hash, Basis, Umfang und Anlass verknüpfen.

EN: At planning and closeout check reader paths against the cumulative diff from the bound
base. Assign one owner per affected path in `affectedDocuments`. Listing a file in
`reviewedDocuments` only records inspection. Give each edited source its own
`UpdateRequired` decision. List only outputs under `GeneratedUpdate` and reference the
source in `generatedSource.path`. Reopen rendered files, verify hashes and relative targets.
Missing, ignored or multiply assigned required files block handoff.

Exercise examples from the documented starting directory against shipped files. Record
observed success, error, correction and exit. Before each handoff use the same trusted 1.2
check as at closeout. For corrections independently repeat affected checks and their
dependants in a fresh, separately authorized copy. Preserve the original status and
receipts. Link the new ID to the former ID, digest, base, scope and reason.
