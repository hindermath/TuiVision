---
name: speckit-model-routing-refresh
description: Refresh the local harness model-to-role binding
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: preset:model-routing-governance
---

# Speckit Model Routing Refresh Skill

# Model Routing Refresh

Refresh exactly one local, non-versioned model-routing profile under current
explicit authority. Resolve the script from the repository's top-level
`scripts` directory first and
otherwise from `.specify/presets/model-routing-governance/scripts/`. Detect the
active harness explicitly. All five harnesses have automatic paths in the 0.2.0
candidate. Claude/Copilot require an explicitly supplied local SDK entry;
OpenCode requires an already running loopback server and a selected connected
provider. Follow the adapter guide; never install dependencies or start another
harness as fallback.

DE: Genau eine lokale Bindung nur nach ausdrücklichem Auftrag aktualisieren.
Codex und Antigravity bleiben unverändert. Neue Adapter haben ausdrückliche
Voraussetzungen; fehlende Fähigkeiten oder mehrdeutige Präferenzstufen blockieren.
Neue Adapter wählen geeignete Modelle mehrerer Familien. Exakte Discovery-IDs
können mit `-FrontierModel`/`-FastModel` vorgegeben werden.
Refresh prüft Discovery-Metadaten und schreibt das lokale Profil. Er führt
keinen Modellzugangs-Preflight aus. Ein späterer Runner-Preflight kann ein
Modell aufrufen und Kontingent verbrauchen; dafür gilt die eigene Laufautorität.

EN: Refresh checks discovery metadata and writes the local profile; it does
not execute the model-access preflight. A later runner preflight can call a
model and consume quota, under its own execution authority.

Automatically accept only unique eligible discovered models. Capability checks
precede broad family preferences; exact IDs may use `-FrontierModel`/`-FastModel`.
Missing capabilities, ambiguous tiers, unavailable or cross-provider mappings
fail closed with a proposal. Never write
credentials, machine identifiers, private paths, or repository files. Do not
start Spec Kit, autonomous delivery, commits, pushes, pull requests, or merges.

## Konfiguration und Zugriffsnachweis / Configuration and access evidence

DE: Unterscheide im Feld accessEvidence Profil, Rollenbindung, Anmeldung und tatsächlichen Zugriff. Status und Aktualisierung stellen keine Modellanfrage. NotChecked belegt keinen Zugriff. Prüfe bei Bedarf nur mit gesonderter Freigabe die konkrete Rolle und das Modell im aktuellen Kontext. Halte bei abweichender Bindung, verweigertem Zugriff oder nicht erreichbarem Dienst an und dokumentiere die Ursache ohne Zugangsdaten.

EN: Read accessEvidence separately for profile, role binding, authentication and modelAccess. Status and refresh send no model request. NotChecked proves no access. If needed, use a separately authorized live preflight for the specific role, model and current context. Stop on changed binding, denied access or unavailable service and record the reason without credentials.

## Startnachweis des Runners / Runner start evidence

DE: Lies nur vorhandene Nachweise. Vor dem ersten Arbeitsschritt muss der Runner separat mit
einer erlaubten synthetischen Probe pro Rolle die tatsächlich gestartete Programmdatei,
Version, Arbeitsordner, Lese- und Schreibrechte der benötigten Pfade, Modellbindung,
Rückgabecode und erwartete Antwort belegen. Ein Modellname oder erfolgreicher Login genügt
nicht. Bei Kontextwechsel, geänderter Bindung oder Ablauf die Probe gezielt erneuern. Keine
Zugangsdaten protokollieren.

EN: Read existing evidence only. Before work starts the runner must separately prove the
actual executable, version, working directory, required read and write permissions, model
binding, exit status and expected response with an authorized synthetic probe per role. A
model name or login alone is insufficient. Repeat affected probes on context change, binding
drift or expiry. Record no credentials.

## Nutzungshilfe / Reader help

DE: Stabile Aufgabenrollen an ausdrücklich eingerichtete lokale Profile binden; die Grenzen dieses Releases sichtbar halten. Diese Command-Erklärung ändert keine Berechtigungen oder Voraussetzungen.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-model-routing-governance/blob/main/docs/user-guide.md).

EN: Bind stable task roles to explicitly configured local profiles; keep this release's limits visible. This command explanation changes no authority or prerequisites.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-model-routing-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.
