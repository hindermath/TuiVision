# Parallel Autonomous Run Governance

[Anleitung auf Deutsch](docs/user-guide.md) · [English overview](README.EN.md) · [English guide](docs/user-guide.EN.md)

Koordiniere unabhängige Arbeiten und prüfe vor dem Zusammenführen, ob sie zusammenpassen.

<a id="preset-start"></a>

## Einstieg / Getting started

**v0.5.1** · Spec Kit `>=0.8.3` · Priorität / Priority **80**

1. Öffne den Hauptordner deines Spec-Kit-Projekts mit `.specify`. Prüfe den Pfad mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.
2. Prüfe mit `specify preset list`, was bereits installiert ist. Wenn das Preset aufgelistet ist, vergleiche die Ausgabe von `specify preset info parallel-autonomous-run-governance` mit der [Paketbeschreibung](preset.yml). Jedes Arbeitsprojekt braucht Autonomous Run ab 0.7.0. Prüfe die [Voraussetzungen](docs/getting-started.md).
3. Fehlt das Preset, prüfe die Voraussetzungen und das freigegebene Archiv vor der [Installation](#preset-install). Ist es vorhanden, beginne mit dem [Beispiel](docs/user-guide.md#example).

[Veröffentlichung](https://github.com/hindermath/spec-kit-preset-parallel-autonomous-run-governance/releases) · [Versionshinweise v0.5.1](docs/release-0.5.1-validation.md) · [Früherer Nachweis v0.2.8](docs/release-0.2.8-validation.md)

Installiere v0.5.1 erst, wenn die Version und ihr geprüftes Archiv auf der Release-Seite verfügbar sind.

Install v0.5.1 only once the release page lists this version and its verified archive.

**English**

Coordinate independent tasks and check that their results fit together before combining them. Start in the project folder containing `.specify`. Check `specify preset list` before installing. Each worker project needs Autonomous Run 0.7.1 or later. Check the [prerequisites](docs/getting-started.md). [Follow the English instructions](README.EN.md) or [try the example](docs/user-guide.EN.md#example).

## Technische Referenz / Technical reference

Versionsangaben zu früheren Änderungen gelten für den jeweils genannten Stand. Das Paket und die installierte Version können voneinander abweichen.

Earlier changes apply to the versions named there. Your installation may differ from this package.

DE: Ab 0.4.0 je Worker oder Serienschritt `documentationWrites` angeben und [Dokumentationsnachweise prüfen](docs/documentation-impact.md).

EN: From 0.4.0 declare `documentationWrites` per worker or series step and [verify documentation evidence](docs/documentation-impact.md).

Ab 0.3.0 kann ein Worker mehrere Aufträge nacheinander im selben Arbeitsordner bearbeiten. [Serien einrichten und fortsetzen](docs/worker-series.md).

From 0.3.0 a worker can process ordered requests in the same worktree. [Configure and resume a series](docs/worker-series.md).

[Optionale Laufstatistik / Optional run statistics](templates/parallel-autonomous-evidence-template.md#optionale-laufstatistik--optional-run-statistics)

<!-- current-package: 0.5.1 -->

Paketkennung: **v0.5.1**. [Vorbereitung und Veröffentlichungsgrenze](docs/release-0.5.1-validation.md). Die Release-Seite und der externe Archivnachweis belegen die Veröffentlichung, nicht dieser Vorbereitungsstand. Frühere Versionsnachweise unten bleiben historisch.

<span lang="en">Package identity: v0.5.1. The release page and external archive evidence prove publication, not this preparation snapshot. Earlier version records below remain historical.</span>

[Release-Abschluss und Verbesserungsprofil / Publication closeout and improvement profile](docs/release-0.2.8-validation.md).

Der unten verlinkte Basispaket-Nachweis bleibt historisch; dieses Paket nimmt die Quellenkorrekturen als neue Version auf.

<span lang="en">The linked base-package evidence remains historical; this package includes the source corrections as a new version.</span>

**Leserpfad / Reader path:** [Deutsch: Einstieg, Begriffe und Fehlerhilfe](docs/user-guide.md) · [English: start, terms and troubleshooting](docs/user-guide.EN.md).

Historisches Basispaket **v0.2.8**. Der [Release-Stand](https://github.com/hindermath/spec-kit-preset-parallel-autonomous-run-governance/releases) wird getrennt geprüft; ein Commit auf main ist noch keine Veröffentlichung oder Installation.

*Historical base package v0.2.8. The release page records actual publication separately; a main-branch commit is not publication or installation.*


Patch **0.2.8** liefert die verbesserte zweisprachige Einstiegs- und
Kompositionsdokumentation. Verhalten und Berechtigungsgrenzen bleiben erhalten.
[Release-Nachweis / Release record](docs/release-0.2.8-validation.md).

*Patch 0.2.8 packages the improved bilingual getting-started and composition
guide. Behavior and authority boundaries remain unchanged.*

Permission-bounded coordination for several isolated autonomous Spec Kit runs.

Version `0.5.1` | Priority `80` | Spec Kit `>=0.8.3`

Das aktuelle Beispiel verbindet Autonomous Run 0.7.1 mit Parallel Autonomous Run 0.5.1. Frühere Versionspaare belegen nur den damaligen Stand.

The current example pairs Autonomous Run 0.7.1 with Parallel Autonomous Run 0.5.1.

Historical note: version 0.2.6 aligned its installation examples with
Autonomous Run Governance 0.3.6. The historical documentation example uses
Autonomous 0.4.6 with Parallel 0.2.8, not a newly claimed live field test.
Version 0.3.0 adds optional local series. Authority and model routing remain unchanged.
Required worker preset: `autonomous-run-governance >=0.7.0`

Schema 1.2 optionally binds worker scheduling to a current campaign intake
review. Older schemas and `required: false` retain the prior behavior.

Version 0.2.5 publishes the agent-neutral `model-routing.json` contract for
composition with Model Routing Governance; campaign behavior is unchanged.

Version 0.2.4 requires workers and consolidation to preserve the accepted
project learner and accessibility contract. Runner, provider, and model
defaults cannot weaken audience, language, readability, terminology,
prior-knowledge, or text-first requirements.

## Deutsch

### Vorlagenwahl und Komposition / Template Choice and Composition

Das [Manifest](preset.yml) liefert eigene Kampagnen-Commands und Starter.
Installation erstellt kein Manifest, Worktrees oder Worker. Leite das
Kampagnenmanifest bewusst aus `parallel-campaign-template` ab und validiere
es mit lokalen Runner-Profilen. Ein Starter ist kein gültiger Startauftrag.

*The [manifest](preset.yml) supplies standalone campaign commands/starters.
Installation creates no manifest, worktrees or workers. Deliberately derive
the manifest from parallel-campaign-template and validate it with local
runner profiles. A starter is not a valid execution instruction.*

Beispiel: Zwei unabhängig begründete Features als zwei Worker vorschlagen.
Repositories, Intakes, Abhängigkeiten und Liefermodus deklarieren, `Validate`
prüfen, danach `Start` ausdrücklich genehmigen. Gemeinsame Writer oder
bindende Abhängigkeiten können Parallelität begrenzen. Platzhalter im Beispiel
unten durch freigegebene echte Pfade ersetzen; kein Beispiel ist Feld-Evidence.

*Example: propose two independently justified features as two workers.
Declare repositories, intakes, dependencies and delivery mode, Validate, then
explicitly approve Start. Shared writers/binding dependencies may limit
parallelism. Replace placeholders below with authorized paths; examples are
not field evidence.*

Priorität 80 ersetzt nicht die aktivierte Preset-7-Abhängigkeit jedes Workers.
Kleinere Zahlen haben höhere Auflösungspriorität; andere Presets oder
Projekt-Overrides können gleichnamige Starter ersetzen. Eigene Kombinationen
prüfen. Priorität erteilt weder Scheduling- noch Merge-Autorität. Fehlende
Abhängigkeiten beheben, nicht den Schutzschalter deaktivieren.

*Priority 80 does not replace each worker's enabled Preset 7 dependency.
Lower numbers mean higher precedence; presets/overrides may replace same-name
starters. Check custom combinations. Priority grants neither scheduling nor
merge authority. Resolve missing dependencies instead of disabling protection.*

### Wofuer ist dieses Preset gedacht?

Preset 8 koordiniert mehrere autonome Worker als eine nachvollziehbare
Kampagne. Es stellt Isolation, begrenzte Parallelitaet, dauerhaften Zustand,
Stop/Status/Resume, Handoffs, providerneutrales Rollen-Routing und geordnete
Konsolidierung bereit.

Es fuehrt nicht selbst den Spec-Kit-Einzellauf aus. Jeder reale Worker
verwendet dafuer Preset 7. Installation startet keine Kampagne und erteilt
keine Commit-, Push-, Merge-, Bypass-, Secret- oder Provider-Rechte.

### Abhaengigkeit zu Preset 7

```mermaid
flowchart TD
    O["Ausdruecklicher Kampagnenauftrag"] --> P8["Preset 8: Koordinator"]
    P8 --> W1["Worker 1: eigener Branch und Worktree"]
    P8 --> W2["Worker 2: eigener Branch und Worktree"]
    P8 --> W3["Worker 3: eigener Branch und Worktree"]
    W1 --> P7A["Preset 7: autonomer Einzellauf"]
    W2 --> P7B["Preset 7: autonomer Einzellauf"]
    W3 --> P7C["Preset 7: autonomer Einzellauf"]
    P7A --> R["Worker-Ergebnisse und Evidence"]
    P7B --> R
    P7C --> R
    R --> C["Preset 8: Konsolidierung und Closeout"]
```

**Textalternative DE:** Preset 8 nimmt einen ausdruecklichen Kampagnenauftrag
an und erstellt fuer jeden Worker einen eigenen Branch und Worktree. Jeder
Worker fuehrt seinen autonomen Einzellauf unter Preset 7 aus. Preset 8 sammelt
nur validierte Worker-Ergebnisse und fuehrt danach die deklarierte
Konsolidierung und den Closeout aus.

**Text alternative EN:** Preset 8 accepts an explicit campaign instruction and
creates one branch and worktree per worker. Each worker executes its autonomous
single run under Preset 7. Preset 8 collects validated worker results and then
performs declared consolidation and closeout.

### Verbindliche Voraussetzung

Fuer regulaere Kampagnen gilt:

- Preset 7 ist in **jedem** Worker-Repository installiert und aktiviert.
- Mindestversion ist `autonomous-run-governance >=0.7.0`.
- Der Standardmanifestwert ist `requireAutonomousPreset: true`.
- Fehlende, deaktivierte oder zu alte Installationen stoppen den Preflight,
  bevor ein Worker startet.
- `requireAutonomousPreset: false` ist nur fuer interne isolierte
  Test-Fixtures vorgesehen und kein unterstuetzter Produktionsmodus.

<a id="preset-install"></a>

### In fuenf Minuten vorbereiten

1. Nach Freigabe des Archivs Preset 7, danach Preset 8 installieren.

   ```bash
   # Je Arbeitsprojekt / In each worker project
   specify preset add --from https://github.com/hindermath/spec-kit-preset-autonomous-run-governance/archive/refs/tags/v0.7.0.zip --priority 70
   # Im Koordinatorprojekt / In the coordinator project
   specify preset add --from https://github.com/hindermath/spec-kit-preset-parallel-autonomous-run-governance/archive/refs/tags/v0.5.1.zip --priority 80
   ```

2. Beide Presets pruefen:

   ```bash
   specify preset info autonomous-run-governance
   specify preset info parallel-autonomous-run-governance
   specify preset resolve parallel-campaign-template
   ```

3. Manifest und lokale Runner-Konfiguration aus den Templates ableiten.

4. Kampagne vor jedem Start validieren:

   ```bash
   bash .specify/presets/parallel-autonomous-run-governance/scripts/orchestrate-parallel-autonomous-runs.sh \
     -Action Validate \
     -Manifest specs/NNN-campaign/parallel-campaign.json \
     -RunnerConfig ~/.config/spec-kit/parallel-runner-profiles.json
   ```

5. Erst danach den Start ausdruecklich delegieren.

### Handbuch

| Kapitel | Inhalt |
|---|---|
| [Dokumentationsstart](docs/README.md) | Rollenbasierter Wegweiser |
| [Erste Kampagne](docs/getting-started.md) | Installation, Preflight und sicherer Start |
| [Topologien und Scheduling](docs/topologies-and-scheduling.md) | Vier Topologien, DAG, Handoffs und Parallelitaet |
| [Manifest und Runner](docs/manifest-and-runners.md) | Schema, Profile, Agenten und Isolation |
| [Lebenszyklus und Operationen](docs/lifecycle-and-operations.md) | Status, Stop und Resume |
| [Konsolidierung und Recovery](docs/consolidation-and-recovery.md) | Provider-Gates, Teil-Merge und Fortsetzung |
| [Post-Merge-Closeout](docs/post-merge-closeout.md) | Sync, Aktionen und `Completed` |
| [Fehlersuche](docs/troubleshooting.md) | Blocker und sichere Reaktion |
| [Kompatibilitaet](docs/compatibility.md) | Versionen, Schemas und Upgrade |
| [Feldnachweise](docs/field-evidence/README.md) | Smoke- und 24-Worker-Feldtest |

## English

### What is this preset for?

Preset 8 coordinates several autonomous workers as one auditable campaign. It
provides isolation, bounded concurrency, durable state, stop/status/resume,
handoffs, and ordered consolidation.

It does not execute the single Spec Kit run itself. Every real worker uses
Preset 7 for that lifecycle. Installation starts no campaign and grants no
commit, push, merge, bypass, secret, or provider authority.

### Binding prerequisite

For regular campaigns:

- Preset 7 is installed and enabled in **every** worker repository.
- The minimum is `autonomous-run-governance >=0.7.0`.
- The default manifest sets `requireAutonomousPreset: true`.
- Missing, disabled, or outdated installations fail preflight before any
  worker starts.
- `requireAutonomousPreset: false` is reserved for isolated internal fixtures
  and is not a supported production mode.

### Five-minute preparation

Install Preset 7 at priority `70`, then Preset 8 at priority `80`. Verify both
with `specify preset info`, derive the campaign and local runner files from the
templates, and run coordinator action `Validate` before explicitly delegating
`Start`.

### Manual

| Chapter | Subject |
|---|---|
| [Documentation home](docs/README.md) | Role-based documentation map |
| [First campaign](docs/getting-started.md) | Installation, preflight, and safe start |
| [Topologies and scheduling](docs/topologies-and-scheduling.md) | Four topologies, DAG, handoffs, and concurrency |
| [Manifest and runners](docs/manifest-and-runners.md) | Schema, profiles, agents, and isolation |
| [Lifecycle and operations](docs/lifecycle-and-operations.md) | Status, stop, and resume |
| [Consolidation and recovery](docs/consolidation-and-recovery.md) | Provider gates, partial merge, and continuation |
| [Post-merge closeout](docs/post-merge-closeout.md) | Sync, actions, and `Completed` |
| [Troubleshooting](docs/troubleshooting.md) | Blockers and safe response |
| [Compatibility](docs/compatibility.md) | Versions, schemas, and upgrade |
| [Field evidence](docs/field-evidence/README.md) | Smoke and 24-worker field test |

## Safety summary

- Maximum supported concurrency is three.
- Every worker owns a separate branch and worktree.
- Runner arguments execute as arrays without shell evaluation.
- Fail-closed campaigns require each worker profile to bind its declared stable
  routing role to an explicit local model, reasoning effort, and preflight.
- Status exposes no secrets, environment values, or executable arguments.
- Stop is cooperative and grants no process-kill authority.
- Alternative solutions require named human selection.
- `MergeAndSync` uses an all-ready barrier and resumable checkpoints.
- Child workers publish; only the coordinator performs ordered consolidation.
- `Completed` requires merge, synchronization, post-merge actions, and final
  validation.

## License

MIT

## Optionale Feature-Prüfung / Optional feature gate

Falls das vertrauenswürdige Projektprofil `security-scan-governance` aktiviert,
vor der Implementierung `speckit.security-scan-status` aufrufen. Bei fehlendem
Preset anhalten. Nach den Funktionstests jedes Features, auch bei
`LocalImplementation`, den aktuellen Stand über `speckit.security-scan` erfassen.
Den Befehl `speckit.security-scan-review` als Pflichtprüfung mit den Tokens
`Test-FeatureEvidence` und `review` deklarieren. Nur ein aktuelles `Pass`
erlaubt Abschluss und abhängige Übergabe. Ergebnis außerhalb des Prüfumfangs
unveränderlich ablegen und über `handoffPath` und `handoffSha256` referenzieren.
Vor Fortsetzung Vorgänger, Prüfsumme, Gültigkeit und Ausgangsstand prüfen.
Bei Änderungen und vor dem Merge den gemeinsamen PR-Stand neu bewerten.
Kein Admin-Bypass für technische Befunde. Ohne aktiviertes Profil bleiben
bestehende Regeln unverändert.
Bei ausstehenden Nachweisen nur abhängige Worker pausieren. Unabhängige
Serien dürfen fortfahren. Übergreifende Integritäts- und Sicherheitsstopps
bleiben verbindlich. Im Worker-Beleg die Prüfsumme mitführen und bei
Konsolidierung das Gesamtergebnis erneut prüfen.

When the trusted project profile enables `security-scan-governance`, run
`speckit.security-scan-status` before implementation. Stop if the preset is
missing. After functional tests for every feature, including
`LocalImplementation`, request the current subject via `speckit.security-scan`.
Declare `speckit.security-scan-review` as a required gate with command tokens
`Test-FeatureEvidence` and `review`. Only a current `Pass` permits completion
and dependent handoff. Store the immutable review outside the subject and
reference it through `handoffPath` and `handoffSha256`. On resume check
predecessor, digest, expiry and starting state. Reassess the combined PR
head after changes and before merge. No admin bypass for technical findings.
Existing rules remain unchanged without this profile.
Pause descendants for pending receipts. Independent series may continue.
Campaign-wide integrity and security stops still apply. Carry the digest
in worker evidence and check the combined result at consolidation.

## Einsatz und Feldtests / Practical use and field testing

- **Praktischer Einsatz** — [Show-CommandTui400][practice-1] und [absdd-image-sandbox][practice-2] führen v0.2.13 als aktiviert.
- **Feldtest** — [Szenario A][practice-field] (`NotCovered`) mit C# auf macOS 27.2, .NET SDK 11.0.100, `LocalImplementation`. Die Einzelserie prüfte keine Kampagnensteuerung. [Frühere Kampagne][practice-history] mit v0.1.2 auf macOS 26.5.2. Alle 24 Worker in sechs Sprachen erreichten `ReadyForMerge`.
- **Kontinuierliche Verbesserung** — Zwei gleichzeitige Einzelserien reichen dafür nicht aus. Das Runbook trennt die Kampagnenprüfung deshalb ab. [Gegenproben im Runbook][practice-next-de]
- **Aussagegrenzen** — Die Register belegen die Installation. Szenario A nennt keine getestete Preset-Version. Der frühere Versuch belegt höchstens drei gleichzeitige Worker.

- **Practical use** — [Show-CommandTui400][practice-1] and [absdd-image-sandbox][practice-2] list v0.2.13 as enabled.
- **Field testing** — [Scenario A][practice-field] (`NotCovered`) with C# on macOS 27.2, .NET SDK 11.0.100, `LocalImplementation`. The single series did not exercise campaign control. [Earlier campaign][practice-history] with v0.1.2 on macOS 26.5.2. All 24 workers across six languages reached `ReadyForMerge`.
- **Continuous improvement** — Two concurrent series cannot establish campaign control. The runbook gives it a separate check. [Runbook follow-up checks][practice-next-en]
- **Evidence boundaries** — The registries establish installation. Scenario A does not identify the tested preset version. The earlier campaign demonstrated at most three concurrent workers.

[practice-1]: https://github.com/hindermath/Show-CommandTui400/blob/23ea9610ebe285dbbf437d86482b57db2714759b/.specify/presets/.registry
[practice-2]: https://github.com/hindermath/absdd-image-sandbox/blob/6b9d216d52f3e45bab8395c3b4827d6807e79c5e/.specify/presets/.registry
[practice-field]: https://github.com/hindermath/home-baseline/blob/13e2a2aea8d8a602f99ba8fcbbebb72129aa4f6b/docs/runbooks/preset-e2e/evidence/scenario-a-mac-b-csharp.md#evidence-coverage-limits
[practice-history]: https://github.com/hindermath/spec-kit-preset-parallel-autonomous-run-governance/blob/b8c68196fdbbdd5efb571d3cb29326b5ab218541/docs/field-evidence/secure-casetracker-native-field-2026-07-18.md#ergebnis--result
[practice-next-de]: https://github.com/hindermath/home-baseline/blob/aee99015dae1104203b55abf166aa67f89993fd1/docs/runbooks/preset-e2e/README.md#gegenproben-aus-dem-gemeinsamen-ac-lauf
[practice-next-en]: https://github.com/hindermath/home-baseline/blob/aee99015dae1104203b55abf166aa67f89993fd1/docs/runbooks/preset-e2e/README.md#follow-up-checks-from-the-joint-ac-run
