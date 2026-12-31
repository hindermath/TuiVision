# Constitution Governance

<!-- current-package: 0.2.2 -->

[Anleitung auf Deutsch](docs/user-guide.md) · [English overview](README.EN.md) · [English guide](docs/user-guide.EN.md)

Erstelle oder prüfe die verbindlichen Regeln eines Projekts.

<a id="preset-start"></a>

## Einstieg / Getting started

**v0.2.2** · Spec Kit `>=0.8.3` · Priorität / Priority **5**

1. Öffne den Hauptordner deines Spec-Kit-Projekts mit `.specify`. Prüfe den Pfad mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.
2. Prüfe mit `specify preset list`, was bereits installiert ist. Wenn das Preset aufgelistet ist, vergleiche die Ausgabe von `specify preset info constitution-governance` mit der [Paketbeschreibung](preset.yml). Kläre vor dem Schreiben die Projektebene, die Registrierung und die übergeordneten Regeln.
3. Fehlt das Preset, prüfe die Voraussetzungen und das freigegebene Archiv vor der [Installation](#preset-install). Ist es vorhanden, beginne mit dem [Beispiel](docs/user-guide.md#example).

[Veröffentlichung](https://github.com/hindermath/spec-kit-preset-constitution-governance/releases) · [Versionshinweise v0.2.2](docs/release-0.2.2-validation.md)

Installiere v0.2.2 erst, wenn die Version und ihr geprüftes Archiv auf der Release-Seite verfügbar sind.

Install v0.2.2 only once the release page lists this version and its verified archive.

**English**

Create or check the rules that a project must follow. Start in the project folder containing `.specify`. Check `specify preset list` before installing. Confirm the project level, registration and parent rules before writing. [Follow the English instructions](README.EN.md) or [try the example](docs/user-guide.EN.md#example).

## Technische Referenz / Technical reference

Versionsangaben zu früheren Änderungen gelten für den jeweils genannten Stand. Das Paket und die installierte Version können voneinander abweichen.

Earlier changes apply to the versions named there. Your installation may differ from this package.

Spec Kit Preset v0.2.2 fuer die Erstellung und Pflege von Verfassungen in
Level-0-, Level-1- und Level-2-Repositories. Es funktioniert auch nach der
Registrierung eines extern erstellten Git-Repositories oder Forks. Der
vorhandene Spec-Kit-Befehl `speckit.constitution` ist keine Voraussetzung.

*Spec Kit preset v0.2.2 for creating and maintaining Level 0, 1 and 2
constitutions, including registered external Git repositories and forks. It
does not require the core `speckit.constitution` command.*

## Lokale Registrierung / Local registration (v0.2.0)

DE: Nur für ausdrücklich isolierte Level-1/2-Projekte ohne Git-Remote.
Wähle die vertrauenswürdigen Wurzeln selbst mit `--level0-root` und
`--workspace-root`. Setze im Kontext `repositoryMode` auf `LocalRegistered`,
`repositoryId` auf die eindeutige aktive ID und `registryCommit` auf den
vollständigen geprüften Level-0-Commit. Übergib bei jedem Aufruf zusätzlich
`--local-registered`. Die eingecheckten Zeilen für Ziel und gegebenenfalls
Level-1-Eltern brauchen `registrationMode: LocalRegistered`, eindeutige
relative Pfade und IDs und keine Remote- oder Fork-Angaben. Elternpfad,
Commit und SHA-256 bleiben Pflicht. Bei Drift erneut prüfen und freigeben.
Vorbereitete und nachträglich registrierte Projekte folgen denselben Regeln.
Nie aus einem fehlenden Remote auf diesen Modus schließen. Für Forks
`ExternalRegistered` mit geprüftem `origin` und `upstream` verwenden.

EN: Only for explicitly isolated Level 1/2 projects without Git remotes.
Choose trusted roots independently with `--level0-root` and `--workspace-root`.
Set context `repositoryMode` to `LocalRegistered`, `repositoryId` to the unique
active ID and `registryCommit` to the full reviewed Level 0 commit. Also pass
`--local-registered` on every invocation. Committed target and applicable
Level 1 parent rows need `registrationMode: LocalRegistered`, unique relative
paths and IDs and no remote or fork metadata. Parent path, commit and SHA-256
remain mandatory. Repeat review and approval on drift. Prepared and manually
registered projects follow the same checks. Never infer this mode from a
missing remote. Forks use `ExternalRegistered` with verified `origin` and
`upstream`.

## Bestehendes Level-2-Paar übernehmen / Adopt an existing Level 2 pair

**Ab v0.1.6 · UpdateRequired.** Eine ältere Verfassung kann
vor Einführung des Herkunftsvermerks entstanden sein. Dieser Vermerk verbindet
beide Kopien mit der Registrierung, der Elternfassung und den installierten
Ergänzungen. Die Übernahme ist ein eigener, ausdrücklich gewählter Update-Fall.
Die veröffentlichte Version v0.1.5 kennt diese Option noch nicht.

**Since v0.1.6 · UpdateRequired.** An older pair may predate the
marker that ties both copies to registration, parent and installed addenda.
Adoption is an explicit update mode. The published v0.1.5 lacks this option.

1. Den registrierten Level-2-Klon mit vollständiger Historie prüfen. Beide
   Dateien müssen gleich sein und zu ihrem Git-Stand passen. Ein aktueller
   oder früherer Vermerk an diesen Pfaden sperrt die Übernahme.
2. Beide Texte vergleichen. Der Ersatz muss die Version erhöhen, das
   Ratifikationsdatum und alle aktiven lokalen `MUST`-Zeilen erhalten und
   alle aktuellen Eltern- und Presetpflichten erfüllen. Inhaltlich prüfen,
   ob auch anders formulierte Regeln erhalten sind.
3. In der Vorschau `update --adopt-legacy --expected-sha256 HASH` mit den
   üblichen Pfaden verwenden. `HASH` ist der SHA-256-Prüfwert der vorhandenen
   Dateien. `AdoptLegacy` und `legacyCommit` kennzeichnen die Übernahme.
4. Vor jeder Anwendung den gesamten Entwurf und die spezielle Vorschau
   ausdrücklich freigeben lassen. Die Freigabe bindet zusätzlich den lokalen
   Commit. Beide Freigabeparameter aus dem normalen Update sind erforderlich.
   Danach `status` und `review` prüfen. Keine Dateien löschen oder von Hand markieren.

Check the registered Level 2 repository with full history. Both copies must
match each other and their committed sources. Current or prior markers at
these paths block adoption. Review the full replacement for semantic changes.
It must raise the version, keep the ratification date and active local `MUST`
lines, and meet current inherited and preset requirements. Add `--adopt-legacy`
and `--expected-sha256 HASH` to the usual update preview using the current pair
digest. Review `AdoptLegacy` and `legacyCommit`. Obtain explicit approval of the
candidate and this commit-bound preview before applying with both normal
approval arguments. Check status and review afterwards. Never remove the
pair or add a marker manually.

```powershell
# Schreibfreie Vorschau aus dem Quellrepo / Read-only preview from source
pwsh -NoProfile -File scripts/constitution-governance.ps1 update --adopt-legacy `
  --repo $Repo --context $Context --candidate $Draft --expected-sha256 $CurrentHash `
  --level0-root $Level0 --workspace-root $Workspace
```

## Vertrauensgrenzen / Trust boundaries (v0.1.5)

Der Elternpfad im Kontext ist ein Vergleichswert. Datei- und Git-Zugriffe
verwenden den gewählten Level-0-Klon oder das registrierte Elternverzeichnis.
Der Routing-Test prüft den angegebenen Pfad gegen das aktuelle Projekt.

The context parent path is a claim to verify. File and Git operations use
the selected Level 0 checkout or registered parent directory. The routing
test checks the supplied path against the current project.

## Routing ab v0.1.3 / Routing from v0.1.3

Der Katalog benennt das Preset, verlangt `fail-closed` und verwendet
`frontier-reasoning` als Standardrolle. Der Status bleibt skriptbasiert.
Damit kann Autonomous Run Governance den gesamten Katalog vor dem Start
prüfen. Die vier Befehle behalten ihre bisherigen Rollen.

The catalog now declares its preset ID, fail-closed policy and default
frontier reasoning role. Autonomous Run Governance can validate the full
catalog before execution. The four command roles are unchanged, including
the script-only status command.

<a id="preset-install"></a>

## Installation / Installation

```bash
specify preset add --from https://github.com/hindermath/spec-kit-preset-constitution-governance/archive/refs/tags/v0.2.2.zip --priority 5
specify preset list
specify preset info constitution-governance
specify preset resolve constitution-governance-draft
```

Entwicklung in einer isolierten Quellkopie bleibt eine eigene Variante.

For development, use a separate isolated source checkout.

Der optionale lokale Secret-Scan-Hook wird mit `git config core.hooksPath
.githooks` aktiviert und benoetigt `gitleaks`. / Enable the optional local
secret-scan hook with the same command; it requires `gitleaks`.

## Ablauf / Workflow

1. Kontext aus dem Projekt und der Level-0-Registry erheben. Das
   [Kontextmuster](templates/context-template.json) zeigt die Pflichtfelder.
   Bei Level 1/2 den **vertrauenswuerdigen Level-0-Quellklon** als
   `--level0-root /abs/level0` und den vertrauenswuerdigen gemeinsamen
   Repository-Root als `--workspace-root /abs/workspace` separat angeben.
   Der Validator verlangt den exakten Registry-Pfad und gleicht
   Registry-Zeile, Git-Commit und Repository-Pfad ab. Bei `ExternalRegistered` prüft er auch
   `origin`, bei Forks zusätzlich `upstream`. Für `LocalRegistered` gelten
   die oben beschriebenen Prüfungen ohne Remote. Der Level-0-Klon wird vom Bediener gewaehlt, nicht aus
   der Projekt-Kontextdatei uebernommen. Die Registry liegt unter
   `scripts/config/agentic-workspace-fleet.json`.
2. Die Addenda der installierten Presets mit `specify preset resolve
   constitution-template` lesen. Einen vollstaendigen zweisprachigen Kandidaten
   verfassen. Der Agent entscheidet fachliche Fragen nicht stillschweigend.
3. Kandidaten-Hash bestimmen: `shasum -a 256 draft.md` (Windows:
   `Get-FileHash draft.md -Algorithm SHA256`).
4. Vorschau: `bash .specify/presets/constitution-governance/scripts/constitution-governance.sh
   create --repo /abs/repo --context context.json --candidate draft.md`
   (fuer Level 1/2 mit `--level0-root /abs/level0 --workspace-root /abs/workspace`).
5. Nach ausdruecklicher Freigabe mit `--apply --approved-sha256 KANDIDAT_HASH
   --approved-preview-sha256 VORSCHAU_HASH` ausfuehren. Der zweite Hash aus
   `approvalSha256` bindet Zielrepository, Operation, beide Ausgangsdateien,
   Kontext, Parent, Registry und Addenda der Vorschau.
   Auf Windows `pwsh -File .specify/presets/constitution-governance/scripts/constitution-governance.ps1` mit denselben
   Argumenten nutzen.
6. `status` und `review` lesen; Update erfordert zusaetzlich
   `--expected-sha256` des aktuellen Root-Dokuments und eine hoehere Version.

*Collect explicit context, resolve installed addenda, draft a complete
bilingual candidate, preview, approve its candidate and preview hashes, apply, then run Status
and Review. Update additionally requires the existing root hash and a version
increase. The preview hash binds the target repository, operation, current pair,
context, parent and addenda. For Levels 1 and 2, select a trusted Level-0 checkout separately;
its committed fleet registry and the separately selected workspace root bind
the exact repository path. ExternalRegistered also requires origin and, for forks,
upstream. LocalRegistered uses the checks above without a remote. The scripts do not invoke the core constitution command.*

## Ergebnis / Result

Alle Modi geben JSON Schema 1.0 mit `result` (`Pass`, `NeedsClarification`,
`Blocked`), Operation, Level, Modus, Hashes, geplanten und geaenderten Pfaden
sowie Befunden aus. Exitcode 0 bedeutet `Pass`, 1 einen Befund. Status und
Review bleiben read-only. Der semantische Review erfolgt anhand der
Repo-Regeln und wird vom Agenten mit Quellenverweisen ergaenzt.

*All modes return schema 1.0 JSON. Status and Review are read-only. Semantic
review requires source-backed agent assessment in addition to deterministic
checks. A successful script run does not approve the contents.*

## Grenzen / Boundaries

Unbekannte Ebene, Parent-Quelle oder Regelstarke erfordert menschliche
Klaerung. Eine aktive Charter-Konfiguration sperrt Create und Update.
Der Validator prueft `MUST`-Zeilen der geerbten Verfassung und installierter
Constitution-Addenda sowie deren Hash-Bindung. Fachliche Widersprueche und
andere Regelstaerken benoetigen weiterhin einen semantischen Review. Die
Kontextdatei enthaelt lokale absolute Pfade und gehoert nicht ins Repository.
Der dauerhafte Marker bindet den vollstaendigen Kontext-Hash; Status und Review
melden anschliessende Kontextabweichungen. Geerbte und installierte `MUST`-Regeln
zaehlen nur als aktive Markdown-Zeilen, nicht in Kommentaren oder Code.
Blockzitate und Raw-HTML sind in normativen Verfassungsquellen nicht unterstuetzt;
der Validator meldet `NeedsClarification`. Die Vorschau bindet die komplette
gepruefte Registry samt Commit, Parent-Zeile und validierten Remotes. Unter
Windows sperren unsichere Verzeichnis-ACLs den Schreibvorgang; Rollback nutzt
Originalbytes aus dem Prozess und verifiziert beide wiederhergestellten Dateien.
Mehrzeilige Inline-Code-Spans werden als sichtbarer Text zusammengesetzt;
`MUST` innerhalb eines Code-Spans und eingerueckte `MUST`-Zeilen mit
mehrdeutigem Listen-/Code-Kontext verlangen Klaerung. Nicht unterstuetzte
Manifest-Einrueckung wird abgewiesen, statt Addenda still zu uebergehen.
Manifest-Addenda werden nur aus der dokumentierten YAML-Teilmenge gelesen;
unbekannte Syntax fuehrt zu `NeedsClarification`. Eingabedateien, Git-Quellen
und die gesamte Addenda-Menge besitzen Groessenlimits. Der Provenienzmarker
enthaelt kodiertes, hashgebundenes JSON und kann keine aktiven Markdown-Zeilen
einschleusen.
Links, Referenzdefinitionen, Tab-Einrueckung und Durchstreichungen in normativen Quellen
verlangen ebenfalls Klaerung. Git wird auf beiden Plattformen nur ueber eine
gepruefte absolute Installation gestartet; `CONSTITUTION_GIT` darf nur einen geprüften Standardpfad auswählen.
Windows überprüft den geöffneten Dateihandle und liest direkt darüber.
Git-Provenienzaufrufe sind auf feste Unterbefehle und gebundene Referenzen
begrenzt. POSIX-Dateilesen oeffnet jede Pfadkomponente relativ zu einem
Verzeichnis-Deskriptor ohne Symlink-Folge; unter Windows wird der private
Elternordner waehrend des Lesens durch einen Handle gegen Umbenennung gehalten.
Der SBOM-Generator ist auf den POSIX-Release-Runner begrenzt und schreibt
exklusiv ueber gebundene Verzeichnis-Deskriptoren.
Ein harter Absturz kann eine Sperre oder einen halbfertigen Dateisatz
hinterlassen; dann Status und Dateiintegritaet manuell pruefen. Kein Commit,
Push, Merge, Home Sync, Flottenrollout oder Community-Einreichung folgt aus
der Installation. Siehe [Security](SECURITY.md) und
[Bedrohungsmodell](docs/threat-model.md).
Die CLI-Referenz steht in [der Manpage](docs/constitution-governance.1).
Die [Sicherheits-Anwendbarkeit](docs/security-applicability.md) grenzt
Produkt und Entwicklungsinfrastruktur ab.

*Unknown levels, parent sources and rule strength require human input. An
active Charter configuration blocks writes. Blockquotes and raw HTML are
unsupported in normative constitutions. A hard crash requires manual
inspection. The persisted marker binds the complete context and verified
registration state. Windows apply rejects lower-trust writable directories
and verifies rollback from in-memory originals. Both platforms invoke only an
absolute trusted Git installation; `CONSTITUTION_GIT` may only select an approved standard path.
Windows validates and reads the same file handle. Git provenance calls use fixed subcommands and bound
references. POSIX reads walk directory descriptors without following links;
Windows pins the private parent directory while reading. Normative links,
references, tab indentation and strikethrough require
clarification. The SBOM builder runs on POSIX only. Ambiguous indented MUST rules
and MUST inside code spans need clarification; unsupported manifest indentation
is rejected. Installation grants no delivery authority.*

### Katalogprüfung / Catalog regression

Nur mit einer vertrauenswürdigen Installation des 15er-Profils ausführen.
Der Test startet den installierten PowerShell-Runner im Statusmodus,
prüft alle vier Befehle und entfernt jedes Pflichtfeld einzeln in Testkopien.
Ohne Pfadangabe läuft nur der lokale Vertragstest.

Use only a trusted installation of the fifteen-preset profile. The test
runs the installed PowerShell consumer in status mode, checks all four
commands and removes one required field per disposable copy. Without the
path only the local contract test runs.

```bash
source_dir="$PWD"
cd /path/to/project
CONSTITUTION_PROFILE_ROOT="$PWD/.specify/presets" python3 -m unittest discover -s "$source_dir/tests" -p test_routing.py
```

## Einsatz und Feldtests / Practical use and field testing

- **Praktischer Einsatz** — [TinyCalc][practice-1] und [Show-CommandTui400][practice-2] führen v0.1.5 als aktiviert.
- **Feldtest** — [Szenario A][practice-field] (`NotCovered`) mit C# auf macOS 27.2, .NET SDK 11.0.100, `LocalImplementation`. Der Referenzbericht enthält keinen eigenen Verfassungstest.
- **Kontinuierliche Verbesserung** — Nach Problemen mit lokalen Git-Quellen soll die Bindung an das übergeordnete Projekt separat geprüft werden. [Gegenproben im Runbook][practice-next-de]
- **Aussagegrenzen** — Die Register belegen die Installation. Szenario A nennt keine getestete Preset-Version. Erstellung und Vererbung sind in diesem Bericht unbelegt.

- **Practical use** — [TinyCalc][practice-1] and [Show-CommandTui400][practice-2] list v0.1.5 as enabled.
- **Field testing** — [Scenario A][practice-field] (`NotCovered`) with C# on macOS 27.2, .NET SDK 11.0.100, `LocalImplementation`. The reference report contains no dedicated constitution test.
- **Continuous improvement** — Following local Git origin issues, the next check should verify parent binding separately. [Runbook follow-up checks][practice-next-en]
- **Evidence boundaries** — The registries establish installation. Scenario A does not identify the tested preset version. Creation and inheritance are unverified in this report.

[practice-1]: https://github.com/hindermath/TinyCalc/blob/ccdd4c7e485866bc1f71e9214739cac19cf354e2/.specify/presets/.registry
[practice-2]: https://github.com/hindermath/Show-CommandTui400/blob/23ea9610ebe285dbbf437d86482b57db2714759b/.specify/presets/.registry
[practice-field]: https://github.com/hindermath/home-baseline/blob/13e2a2aea8d8a602f99ba8fcbbebb72129aa4f6b/docs/runbooks/preset-e2e/evidence/scenario-a-mac-b-csharp.md#evidence-coverage-limits
[practice-next-de]: https://github.com/hindermath/home-baseline/blob/aee99015dae1104203b55abf166aa67f89993fd1/docs/runbooks/preset-e2e/README.md#gegenproben-aus-dem-gemeinsamen-ac-lauf
[practice-next-en]: https://github.com/hindermath/home-baseline/blob/aee99015dae1104203b55abf166aa67f89993fd1/docs/runbooks/preset-e2e/README.md#follow-up-checks-from-the-joint-ac-run
