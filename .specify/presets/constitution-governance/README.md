# Constitution Governance / Verfassungs-Governance

Spec Kit Preset v0.1.6 fuer die Erstellung und Pflege von Verfassungen in
Level-0-, Level-1- und Level-2-Repositories. Es funktioniert auch nach der
Registrierung eines extern erstellten Git-Repositories oder Forks. Der
vorhandene Spec-Kit-Befehl `speckit.constitution` ist keine Voraussetzung.

*Spec Kit preset v0.1.6 for creating and maintaining Level 0, 1 and 2
constitutions, including registered external Git repositories and forks. It
does not require the core `speckit.constitution` command.*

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

## Installation / Installation

```bash
specify preset add --from https://github.com/hindermath/spec-kit-preset-constitution-governance/archive/refs/tags/v0.1.6.zip --priority 5
specify preset list
specify preset info constitution-governance
specify preset resolve constitution-governance-draft
```

The tag URL becomes valid only after the release. During development, install
from an isolated source checkout or its candidate archive.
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
   Registry-Zeile, Git-Commit, Repository-Pfad und `origin` ab; bei Forks
   auch `upstream`. Der Level-0-Klon wird vom Bediener gewaehlt, nicht aus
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
   Auf Windows `pwsh -File scripts/constitution-governance.ps1` mit denselben
   Argumenten nutzen.
6. `status` und `review` lesen; Update erfordert zusaetzlich
   `--expected-sha256` des aktuellen Root-Dokuments und eine hoehere Version.

*Collect explicit context, resolve installed addenda, draft a complete
bilingual candidate, preview, approve its candidate and preview hashes, apply, then run Status
and Review. Update additionally requires the existing root hash and a version
increase. The preview hash binds the target repository, operation, current pair,
context, parent and addenda. For Levels 1 and 2, select a trusted Level-0 checkout separately;
its committed fleet registry and the separately selected workspace root bind
the exact repository path, origin and fork
upstream. The scripts do not invoke the core constitution command.*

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
