---
name: speckit-parallel-autonomous-status
description: Inspect a parallel autonomous campaign without changing it.
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: preset:parallel-autonomous-run-governance
---

# Speckit Parallel Autonomous Status Skill

Read the campaign manifest, state, runtime result files, Git worktrees, and
referenced autonomous states. Report queued, running, completed, failed,
blocked, interrupted, and ready workers; observed concurrency; missing or stale
evidence; stop state; selection state; runner profile and explicitly declared
stable routing role, non-secret model metadata, reasoning effort, and preflight
result; attempt counts; consolidation checkpoints;
post-merge actions; and the next exact action.

Status is read-only. A running marker without a trustworthy live process or
result is `Interrupted`, never success.

Support machine-readable JSON and accessible text. Never expose executable
arguments, environment values, credentials, or undeclared provider settings.

*DE: Status ist read-only und bietet JSON sowie barrierearmen Text. Fehlende
Pflichtbindungen werden als `Blocked`, nicht als stiller Standard angezeigt.*

## Nutzungshilfe / Reader help

DE: Mehrere autorisierte Feature-Läufe mit getrennten Arbeitskopien koordinieren. Diese Command-Erklärung ändert keine Berechtigungen oder Voraussetzungen.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-parallel-autonomous-run-governance/blob/main/docs/user-guide.md).

EN: Coordinate multiple authorized feature runs with isolated working copies. This command explanation changes no authority or prerequisites.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-parallel-autonomous-run-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.

## Lokale Serien / Local series

Bei `workers[].series` die Reihenfolge im zugeordneten Arbeitsordner wahren.
Pro Schritt Eingabe, Versuch, Ergebnis und unveränderte Übergaben prüfen.
Stop hält vor dem nächsten Start an. Resume erhält frühere Versuche.
Technischer Abschluss erteilt keine Commit- oder Veröffentlichungsrechte.

For `workers[].series` keep the declared order in the assigned worktree.
Verify input, attempt, result and unchanged handoffs per step. Stop pauses
before another start. Resume retains past attempts. Technical completion
grants no commit or publication authority.

DE: `documentationReview` und die Prüfsumme je Feature prüfen. Bei Drift keinen Abschluss melden.

EN: Check `documentationReview` and each feature digest. Do not report completion on drift.
