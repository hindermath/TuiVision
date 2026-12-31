# Model Routing Governance

[Anleitung auf Deutsch](docs/user-guide.md) · [English overview](README.EN.md) · [English guide](docs/user-guide.EN.md)

Kläre, welche Aufgabe ein Modell übernehmen soll und ob der Zugriff geprüft ist.

<a id="preset-start"></a>

## Einstieg / Getting started

**v0.3.2** · Spec Kit `>=0.8.3` · Priorität / Priority **61**

1. Öffne den Hauptordner deines Spec-Kit-Projekts mit `.specify`. Prüfe den Pfad mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.
2. Prüfe mit `specify preset list`, was bereits installiert ist. Wenn das Preset aufgelistet ist, vergleiche die Ausgabe von `specify preset info model-routing-governance` mit der [Paketbeschreibung](preset.yml).
3. Fehlt das Preset, prüfe die Voraussetzungen und das freigegebene Archiv vor der [Installation](#preset-install). Ist es vorhanden, beginne mit dem [Beispiel](docs/user-guide.md#example).

[Release-Ziel v0.3.2](https://github.com/hindermath/spec-kit-preset-model-routing-governance/releases/tag/v0.3.2) · [Versionshinweise v0.3.2](docs/release-0.3.2-validation.md) · [Früherer Nachweis v0.1.6](docs/release-0.1.6-validation.md)

Installiere v0.3.2 erst, wenn die Version und ihr geprüftes Archiv auf der Release-Seite verfügbar sind.

Install v0.3.2 only once the release page lists this version and its verified archive.

**English**

Find out which task a model should handle and whether access has been checked. Start in the project folder containing `.specify`. Check `specify preset list` before installing. [Follow the English instructions](README.EN.md) or [try the example](docs/user-guide.EN.md#example).

## Technische Referenz / Technical reference

Versionsangaben zu früheren Änderungen gelten für den jeweils genannten Stand. Das Paket und die installierte Version können voneinander abweichen.

Earlier changes apply to the versions named there. Your installation may differ from this package.

[CI-Exitcodes / CI exit codes](docs/ci-exit-code-integrity.md)

[Normale Runner-Ausfuehrung / Production runner integration](docs/execution-integration.md)

[Gekoppelte Testbasis / Paired validation basis](docs/validation-basis.md)

[Diagnose, Feature-Fixture, Cleanup und lesende Rollen / Validation hardening](docs/validation-hardening.md)

[Lesende Fast-Profile / Read-only fast-profile compatibility](docs/fast-read-only-compatibility.md)

<!-- current-package: 0.3.2 -->

**Konfiguration und Zugriffsnachweis / Configuration and access evidence**

Unterscheide im Feld accessEvidence Profil, Rollenbindung, Anmeldung und tatsächlichen Zugriff. Status und Aktualisierung stellen keine Modellanfrage. NotChecked belegt keinen Zugriff. Prüfe bei Bedarf nur mit gesonderter Freigabe die konkrete Rolle und das Modell im aktuellen Kontext. Halte bei abweichender Bindung, verweigertem Zugriff oder nicht erreichbarem Dienst an und dokumentiere die Ursache ohne Zugangsdaten.

<span lang="en">Read accessEvidence separately for profile, role binding, authentication and modelAccess. Status and refresh send no model request. NotChecked proves no access. If needed, use a separately authorized live preflight for the specific role, model and current context. Stop on changed binding, denied access or unavailable service and record the reason without credentials.</span>

DE: Das Installationsbeispiel gilt nach bestätigter Veröffentlichung.

EN: Use the installation example after publication is verified.

Paketkennung: **v0.3.2**. Dieses Dokument beschreibt das versionierte Paket.
Den tatsächlichen Veröffentlichungsstatus belegt die
[GitHub-Release-Seite](https://github.com/hindermath/spec-kit-preset-model-routing-governance/releases).
Der [Versionsnachweis](docs/release-0.3.2-validation.md) beschreibt die
Trennung von Profil und Zugriff. Die Veröffentlichung ist separat zu prüfen.

*Package identity: v0.3.2. This document describes the versioned package.
The GitHub release page records actual publication. The version record explains
local access evidence. Verify publication separately.*

**Leserpfad / Reader path:** [Deutsch](docs/user-guide.md) · [English](docs/user-guide.EN.md).

Historischer Nachweis / Historical record:
[Release 0.1.6](docs/release-0.1.6-validation.md).
Er gilt nur für seinen damaligen Umfang. / It applies only to its recorded scope.

## Deutsch

### Einstieg und Ablauf / Getting Started and Workflow

Voraussetzung: initialisiertes Zielprojekt, Spec Kit `>=0.8.3`, PowerShell 7
und ein benannter Harness, also die lokale Agenten-Integration. Beginne nach
Installation mit `$speckit-model-routing-status`. Falls eine Bindung fehlt
oder veraltet ist, Vorschlag prüfen, genau einen lokalen Refresh ausdrücklich
genehmigen und danach Status wiederholen. `Blocked` ist kein Auftrag zum
Anbieterwechsel; ein Feature-Lauf benötigt einen eigenen Auftrag.

*Prerequisites: an initialized target project, Spec Kit >=0.8.3, PowerShell 7
and an identified local harness. After installation start with status. Inspect
missing/stale binding proposals, explicitly authorize one local refresh, then
repeat status. Blocked is not provider-switch authority; feature execution
needs a separate instruction.*

Das [Manifest](preset.yml) registriert eigene Commands und separate
Policy-/Profilvorlagen, keine automatischen Plan-/Tasks-Wrapper.
Vorlagen sind Startpunkte, keine installierte persönliche Modellliste.
Das separate Agent-Guidance-Addendum wird nicht allein durch Registrierung
in jede Agenten-Datei übernommen. Modelle, Reasoning und Verfügbarkeit
bleiben lokal; Zugangsdaten nie in Git aufnehmen.

*The [manifest](preset.yml) registers standalone commands and policy/profile
starters, not automatic Plan/Tasks wrappers. Templates are not an installed
personal model inventory. Registering the separate agent-guidance addendum
does not prove inclusion in every agent file. Models, reasoning and
availability stay local; never commit credentials.*

Kleinere Prioritätszahlen haben höhere Auflösungspriorität. Andere Presets
oder Projekt-Overrides können gleichnamige Starter ersetzen. Priorität ist
keine Ausführungsreihenfolge; die stärkste deklarierte Routing-Rolle folgt
einer eigenen fachlichen Regel. Eigene Kombinationen separat prüfen.

*Lower numbers mean higher resolution precedence. Presets or local overrides
may replace same-name starters. Priority is not execution order; strongest-role
routing is a separate rule. Validate custom combinations separately.*

Leserpfad / Reader path: [Installation](#installation) → [Rollen](#rollen) →
[Harness-Fähigkeiten](#harness-fähigkeiten) → [Aufrufe](#aufrufe) →
[English](#english). Fehlende Tools oder mehrdeutige Discovery klären, keinen
Fallback erfinden. / Resolve reported tool/discovery blockers without guessing.

Neue Adapter / New adapters: [Deutsch](docs/automatic-discovery.md) · [English](docs/automatic-discovery.EN.md). Plattformneutraler manueller Live-Smoke-Test / platform-neutral manual live smoke test: [Deutsch](docs/live-smoke-test.md) · [English](docs/live-smoke-test.EN.md). Die Adapter gehören zum Paket. Installation und lokale Bindungsänderungen benötigen einen eigenen Auftrag. / The adapters are part of the package. Installation and local binding changes require separate authorization.

Read-only Installationsprüfung / Read-only installation checks:

```bash
specify preset info model-routing-governance
specify preset resolve model-routing-policy-template
specify preset resolve model-routing-profiles-template
```

`model-routing-governance` ordnet Spec-Kit-Arbeiten stabilen Rollen zu und
bindet diese Rollen auf jedem Rechner an tatsächlich verfügbare Modelle. Das
Preset ist öffentlich optional und wird mit Priorität `61` nach Agent Parity
(`60`) und vor Intake Authoring (`64`) installiert.

Das Remote-Repository enthält keine persönliche Modellliste. Berechtigungen,
Abonnements und Modellverfügbarkeit unterscheiden sich zwischen Rechnern und
Konten. Deshalb werden nur Rollen, Adapter und Auswahlregeln versioniert. Die
konkrete Bindung liegt lokal außerhalb des Projekt-Repositories.

### Rollen

| Rolle | Zweck |
|---|---|
| `frontier-reasoning` | Spezifikation, Klärung, Planung und Analyse |
| `long-running-implementation` | lange Implementierungsphasen |
| `coding-review` | Reviews und Retrospektiven |
| `fast-mechanical` | Status-, Read- und Next-Abfragen |
| `script-only` | deterministische Prüfungen ohne Modell |

### Harness-Fähigkeiten

Die Policy nennt Adapter-Kategorien; eine Kategorie ist kein Nachweis einer
implementierten Funktion. In diesem Paket gilt:

| Harness | Tatsächlich vorhandener Pfad / Implemented path |
|---|---|
| Codex | Strukturierte Metadaten und automatische Profile / structured metadata and automatic profiles |
| Antigravity (`agy`) | Namenskatalog und heuristische Zuordnung / name catalogue and heuristic mapping |
| Claude | SDK-Modellliste und automatische Profile / SDK model list and automatic profiles |
| Copilot | SDK-Modellliste mit Policy-Prüfung / SDK model list with policy checks |
| OpenCode | Lokale Server-Metadaten, expliziter Provider / local server metadata, explicit provider |

*Policy categories do not prove implemented capabilities. All five harnesses have automatic paths in this package. New adapters have explicit prerequisites and conservative selection rules; see the adapter guide.*

Codex verwendet die vorhandenen Default-/Beschreibungshinweise; Antigravity
verwendet vorhandene Namensmuster und vorgegebene Effort-Werte. Das sind
Heuristiken, kein unabhängiger Qualitäts-, Zugangs- oder Fähigkeitsnachweis.
Codex und Antigravity behalten diese Implementierung unverändert. Die neuen Adapter sind in [Automatische Adapter](docs/automatic-discovery.md) mit Voraussetzungen und Grenzen beschrieben.

*Codex uses existing default/description hints; Antigravity uses existing name
patterns and preset effort values. These are heuristics, not independent
quality, access or capability evidence. Codex and Antigravity retain that implementation unchanged. See [automatic adapters](docs/automatic-discovery.EN.md) for the new paths.*

- `Enumerate`: strukturierte Modelle und Reasoning-Stufen, beispielsweise
  Codex `model/list`.
- `EnumerateNames`: Modellnamenliste plus Validierung, beispielsweise
  `agy models`.
- `ValidateCandidate`: ausdrücklich konfigurierte Kandidaten einzeln prüfen.
- `ConfiguredOnly`: keine belastbare Discovery; nur vorhandene Konfiguration
  verwenden.

Die letzten beiden Kategorien bleiben reservierte Policy-Begriffe. Die drei
neuen Adapter verwenden `Enumerate` mit den dokumentierten Voraussetzungen.
Fehlende Voraussetzungen blockieren; kein automatischer Anbieterwechsel.

*The last two categories remain reserved policy concepts. The three new
adapters use Enumerate with documented prerequisites. Missing prerequisites
block discovery without a provider switch.*

Die neuen Adapter verwenden Fähigkeitsfilter und deklarierte Präferenzstufen
für Claude-, GPT-, o-Serien- und Gemini-Modelle. Sonstige geeignete Modelle
können eindeutig oder über `-FrontierModel`/`-FastModel` gewählt werden.
Mehrdeutige Stufen und fehlende Fähigkeiten blockieren. Ein Modell darf mehrere
Rollen übernehmen. Keine stille Ersatzwahl bei Fehlern und kein Anbieterwechsel.

*New adapters use capability filters and declared preference tiers for Claude,
GPT, o-series and Gemini. Other capable models can be selected uniquely or with
exact model parameters. Ambiguous tiers and missing capabilities block. One
model may serve multiple roles. No silent error fallback or provider switch.*

### Aufrufe

```text
$speckit-model-routing-status
$speckit-model-routing-refresh
```

Der zweite Befehl aktualisiert beispielsweise eine lokale Codex-Bindung erst
nach ausdrücklicher Autorisierung.

Das Statuskommando ist read-only. Refresh schreibt ausschließlich die lokale
Konfigurationsdatei. Beide Commands erteilen keine Spec-Kit-, Git- oder
Remote-Autorität.

Status und Refresh lesen Discovery-Metadaten. Refresh führt den in Profilen
beschriebenen Modellzugangs-Preflight nicht aus. Ein späterer Runner-Preflight
kann trotz read-only-Sandbox Modellkontingent verbrauchen. Die eigenen
Ausführungs- und Kontingentgrenzen des Laufs gelten weiterhin.

*Status and refresh read discovery metadata. Refresh does not execute the
model-access preflight described in generated profiles. A later runner preflight
can consume model quota even in a read-only sandbox; applicable run and quota
authority remains required.*

## English

`model-routing-governance` maps Spec Kit work to stable roles and binds those
roles to models that are actually available on each machine. The public preset
is optional and uses priority `61`, after Agent Parity (`60`) and before Intake
Authoring (`64`).

The remote repository never stores personal model availability. Only roles,
adapters, and selection rules are versioned. Concrete bindings remain local.
Structured enumeration, name-only enumeration, candidate validation, and
configured-only adapters are reported honestly. Missing capabilities and
ambiguous mappings fail closed. New adapters support broad role selection;
Codex and Antigravity remain unchanged. No provider switch happens silently.

The second command in the invocation block refreshes, for example, a local
Codex binding only after explicit authorization.

<a id="preset-install"></a>

## Installation

DE: Installation des versionierten Pakets; vorhandene Voraussetzungen zuerst prüfen.

EN: Install the versioned package after checking its prerequisites.

```bash
specify preset add --from https://github.com/hindermath/spec-kit-preset-model-routing-governance/archive/refs/tags/v0.3.2.zip --priority 61
```

License: MIT.

## Einsatz und Feldtests / Practical use and field testing

- **Praktischer Einsatz** — [TinyCalc][practice-1] und [Show-CommandTui400][practice-2] führen v0.2.9 als aktiviert.
- **Feldtest** — [Szenario A][practice-field] (`Partial`) mit C# auf macOS 27.2, .NET SDK 11.0.100, `LocalImplementation`. Der Runner speicherte das Ergebnis der lesenden Analyse beim erneuten Versuch.
- **Kontinuierliche Verbesserung** — Nach unvollständiger Befehlserzeugung soll vor dem Start auch die Erreichbarkeit der Modelle geprüft werden. [Gegenproben im Runbook][practice-next-de]
- **Aussagegrenzen** — Die Register belegen die Installation. Szenario A nennt keine getestete Preset-Version. Die vollständige Zuordnung aller Modelle bleibt offen.

- **Practical use** — [TinyCalc][practice-1] and [Show-CommandTui400][practice-2] list v0.2.9 as enabled.
- **Field testing** — [Scenario A][practice-field] (`Partial`) with C# on macOS 27.2, .NET SDK 11.0.100, `LocalImplementation`. The runner saved the read-only analysis result on retry.
- **Continuous improvement** — After incomplete command generation, preflight should also check model availability. [Runbook follow-up checks][practice-next-en]
- **Evidence boundaries** — The registries establish installation. Scenario A does not identify the tested preset version. The full model routing matrix remains open.

[practice-1]: https://github.com/hindermath/TinyCalc/blob/ccdd4c7e485866bc1f71e9214739cac19cf354e2/.specify/presets/.registry
[practice-2]: https://github.com/hindermath/Show-CommandTui400/blob/23ea9610ebe285dbbf437d86482b57db2714759b/.specify/presets/.registry
[practice-field]: https://github.com/hindermath/home-baseline/blob/13e2a2aea8d8a602f99ba8fcbbebb72129aa4f6b/docs/runbooks/preset-e2e/evidence/scenario-a-mac-b-csharp.md#evidence-model-phase
[practice-next-de]: https://github.com/hindermath/home-baseline/blob/aee99015dae1104203b55abf166aa67f89993fd1/docs/runbooks/preset-e2e/README.md#gegenproben-aus-dem-gemeinsamen-ac-lauf
[practice-next-en]: https://github.com/hindermath/home-baseline/blob/aee99015dae1104203b55abf166aa67f89993fd1/docs/runbooks/preset-e2e/README.md#follow-up-checks-from-the-joint-ac-run
