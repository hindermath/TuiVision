---
name: speckit-intake-review
description: Review one intake, an ordered series, or a campaign before Spec Kit execution.
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: preset:intake-review-governance
---

# Speckit Intake Review Skill

## User Input

```text
$ARGUMENTS
```

Review targets are read-only. Determine `Single`, `Series`, or `Campaign` from
explicit input; do not infer a broader scope merely because related files
exist. Use the installed policy and checklist.

1. Reject missing, binary, or non-UTF-8 targets. Compute normalized SHA-256 by
   removing one UTF-8 BOM, converting CRLF and CR to LF, and changing nothing
   else. Record an optional Git blob when available.
2. Review identity, audience, goal, scope, non-goals, atomic requirements,
   measurable acceptance, dependencies, order, security/privacy/A11Y/platform,
   evidence, delivery authority, risks, references, prompt alignment, and
   secret or unnecessary-personal-data exposure.
   When project policy declares learner-facing material, also verify assumed
   prior knowledge, first-use explanations for technical and Spec Kit terms,
   the language/readability contract, and text-first dependencies, status,
   decisions, and next actions.
3. For a series, additionally review IDs, DAG, gaps, overlap, terminology,
   invariants, handoffs, future scope, and authority. Use schema 1.1, declare
   every root, order every target exactly once, and bind the request path and
   normalized hash in the result.
4. For a campaign, prove every `featureInput`, one semantic review per unique
   intake, every worker applicability row, repository/language/stack fit,
   manifest DAG/base/handoff agreement, and separately governed operator
   exceptions.
5. When `requirements/intake-governance-config.json` is in scope, validate
   schema 2.0 first. Review explicit BCP-47 documentation language, resolved
   naming profile, four portable roles, collection paths, bounded legacy
   aliases, computed inventory, canonical index, hashes, receipts, references,
   and the distinction between `Eligible` and delivery authority.
6. In interactive mode ask at most five material questions per pass, exactly
   one at a time. In batch mode record blockers and do not guess.
7. Assign stable finding IDs, severity, category, owner, evidence, disposition,
   and re-evaluation trigger. Outcomes are exactly `Ready`,
   `ReadyWithAcceptedRisks`, `NeedsClarification`, `NeedsRemediation`, or
   `Rejected`.
8. Critical or High findings block. `ReadyWithAcceptedRisks` permits only
   Medium/Low risks with human owner, rationale, acceptance date, evidence, and
   re-evaluation trigger. An autonomous agent never accepts risk.
9. Write the machine-readable result and readable report outside the reviewed
   target files, then validate the result with the installed Bash or PowerShell
   validator. Supersede older results explicitly; never silently overwrite
   their audit meaning.

Finish with outcome, target and worker counts, findings by severity, accepted
risks, open questions, result path, and exact next action. Do not start Specify
or an autonomous run implicitly.

## Konsistenz zwischen Schnittstellen / Consistency across interfaces

DE: Vergleiche pro Anforderung die Voraussetzungen, Grenzwerte, erwarteten Ergebnisse und Korrekturschritte aller betroffenen Schnittstellen. Belege Widersprüche mit beiden Fundstellen. Fehlt ein prüfbares Abnahmekriterium oder ist ein Unterschied ungeklärt, fordere eine fachliche Entscheidung an. Lege keine Regel selbst fest.

EN: Compare prerequisites, boundaries, expected outcomes and recovery steps for each affected interface. Cite both sources of a contradiction. Request a domain decision for an unexplained difference or a missing testable acceptance criterion. Never choose the business rule automatically.

## Gemeinsame Fachregeln / Shared requirements

DE: Nutze für jede gemeinsame Regel eine stabile ID, eine maßgebliche Quelle und deren
freigegebene Version mit SHA-256. Ordne jeder betroffenen Stufe die Regel-ID, den
anwendbaren Fall, den Sollwert und die Nachweisstelle zu. Änderungen machen die betroffenen
Prüfungen bis zur erneuten Bestätigung ungültig. Erhalte frühere Fassungen.

EN: Give each shared rule a stable ID, one authoritative source and its approved version
with SHA-256. Map each applicable step to the rule ID, case, expected value and evidence
location. Changes invalidate affected checks until reconfirmed. Preserve earlier versions.

## Serienabgleich / Series comparison

DE: Erstelle je Regel eine Zeile mit allen betroffenen Stufen als Spalten. Vergleiche
Quelle, Grenzwerte, Fehlerreaktion, Korrektur und Wiederanlauf mit jedem Lastenheft, der
Prüfliste und den eingebetteten Aufträgen. Fehlende, doppelte, übersprungene oder
widersprüchliche Fälle blockieren die Serie. Benenne beide Fundstellen und die kleinste
nötige Nachprüfung. Ein Einzelreview belegt nur die geprüfte Spalte.

EN: Build one row per rule with columns for applicable steps. Compare source, boundaries,
error behavior, correction and restart against every intake, checklist and embedded prompt.
Missing, duplicate, skipped or conflicting cases block the series. Cite both locations and
the smallest necessary recheck. An individual review covers only its column.

## Nutzungshilfe / Reader help

DE: Einen bestehenden Arbeitsauftrag fachlich prüfen, ohne ihn still zu reparieren. Diese Command-Erklärung ändert keine Berechtigungen oder Voraussetzungen.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-intake-review-governance/blob/main/docs/user-guide.md).

EN: Assess an existing work request without silently repairing it. This command explanation changes no authority or prerequisites.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-intake-review-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.
