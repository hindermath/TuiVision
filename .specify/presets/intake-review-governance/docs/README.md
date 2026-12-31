# Intake Review Governance – Dokumentation / Documentation

[Anleitung mit Beispiel](user-guide.md) · [English guide with example](user-guide.EN.md) · [Installation](../README.md#preset-start)

Prüfe den Auftrag und die Abhängigkeiten. Begründe offene Punkte. Eine Korrektur braucht einen eigenen Auftrag.

Check the request and its dependencies. Explain open issues. Get separate approval for corrections.

## Technische Einzelheiten / Technical details

Die README erklärt Installation und Befehle. Das Ablaufhandbuch beschreibt Prüfformen, Ergebnisse, Prüfsummen, Grenzen einer Korrektur und die Verantwortung für Risiken. Die Checkliste legt die Prüffragen fest. Seit 0.2.0 prüft das Preset bei Serien auch Startpunkte, Reihenfolge und Abhängigkeiten. Seit 0.2.1 nennt es die Rollen in `model-routing.json`.

The preset README provides installation and command examples. The installed
runbook template defines modes, outcomes, hash normalization, repair limits,
risk ownership, and Preset 7/8 consumer gates. The checklist is the normative
review-dimension inventory.

Version 0.2.0 added the binding Series graph contract: schema-1.1 request
evidence, explicit roots, exact target ordering, edge integrity, and cycle
detection with Bash/PowerShell parity. Version 0.2.1 added the agent-neutral
`model-routing.json` contract without changing those review semantics.

- [Abgeschlossene Serien / Completed series](completed-series-lifecycle.md): Vertrag, Tests und Release-Nachweis / contract, tests and release evidence.
