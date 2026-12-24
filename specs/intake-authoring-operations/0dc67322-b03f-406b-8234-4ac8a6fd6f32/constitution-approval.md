# Freigabevorlage für 1.21.0 / Approval record for 1.21.0

**Freigabe ausstehend.** [Volltext](governance-candidates/constitution.md) ·
[Zweite Kopie](governance-candidates/.specify/memory/constitution.md) ·
[Prüfergebnis](constitution-adoption-preview.json) · [Inhaltsprüfung](constitution-content-check.json)

Die Entscheidung gilt ausschließlich der einmaligen Übernahme des bestehenden
Paars 1.20.0 in `constitution.md` und `.specify/memory/constitution.md`.
Beide Kopien sind identisch. Bei Anwendung ergänzt das Preset automatisch
den Herkunftsvermerk. Deshalb weicht die spätere Dateiprüfsumme vom
Kandidaten ab. Die Lastenhefte bleiben gesperrt. Der übrige Governance-Patch,
Commit, Push und Produktentwicklung sind separat zu entscheiden.

**Approval pending.** Only the two named 1.20.0 copies are in scope.
Both match. The preset adds provenance on application, so the resulting
file hash will differ from the candidate hash. Intakes remain blocked.
The rest of the patch, commits, publication and product work are separate.

## Inhalt der Entscheidung / Decision scope

- MINOR 1.21.0 ergänzt die lokale Produktanforderung um ausgewählte Bedien-,
  Komponenten- und API-Verträge aus tvision `af3a429`. Terminal.Gui v2.6.0
  liefert einen technischen Vergleich für .NET. Das erste Ziel ist der
  abgegrenzte tvdemo-Kern.
- .NET 11 und C# 15, macOS zuerst, natives Windows und WSL2/Ubuntu als
  Kompatibilitätsprüfungen. Gezielte API- und Formatänderungen benötigen
  Begründung und Migrationshinweise.
- Alle lokalen Pflichtzeilen bleiben erhalten. Acht fehlende Elternzeilen und
  57 Zeilen aus sechs Ergänzungen wurden aufgenommen. Der Entwurf führt
  Constitution Governance v0.1.6 mit Priorität 5. Das Ratifikationsdatum bleibt.

The minor amendment adds selected tvision interaction, component and API
contracts. Terminal.Gui v2.6.0 informs platform design. The tvdemo pilot
comes first. Use .NET 11 and C# 15 on macOS, with native Windows and
WSL2/Ubuntu compatibility checks. Document targeted API and format changes.
Keep local mandatory lines and ratification date. Restore eight parent lines
and 57 lines from six addenda. Record v0.1.6 at priority 5.

## Exakter Freigabestand / Exact approval binding

| Bezug / Binding | Wert / Value |
| --- | --- |
| TuiVision HEAD | `35455b3ef7999d03fa50794a08eda526f2df489f` |
| Bestehendes Paar / Existing pair | `2e88572740c33f3f4df4c565c87f62a3f86f9b3459eec99d4c35eb9038221f95` |
| Kandidat / Candidate | `a379878f4cd01983b806689eca0c2eea7922e2742cac33390f6b497b252570c2` |
| Vorschau / Preview | `fb99b9dcab2f2f710e67be477d5bde4760a640c9dbbcc681b0e67e06fe8cc732` |
| Kontext / Context | `12902879f6bc1caada3316458171c8bd4a85e1552a1bbd488f22452d48c7bbbd` |

PowerShell und Bash ergaben `Pass` mit leeren Änderungs- und Fehlerlisten.
Bei geändertem Commit, Projektpfad, Kontext, Elternstand oder anderen
Bindungen die Vorschau erneuern und erneut freigeben. Die [Kontextvorlage](constitution-context.template.json)
enthält anstelle des maschinenspezifischen Pfades `__PARENT_PATH__`.
Für die Wiederholung in einer temporären Kopie durch den absoluten Pfad
der registrierten Level-1-Konstitution ersetzen, UTF-8 ohne BOM und LF erhalten.
Den Kontextprüfwert vergleichen. Nur `update --adopt-legacy` mit dem Ist-Prüfwert,
Kandidaten und den separat gewählten vertrauenswürdigen Wurzeln vorprüfen.

Both shells returned `Pass` without issues or changes. Recompute and obtain
fresh approval if any binding changes. Replace the parent placeholder in a
temporary copy with the absolute registered Level 1 constitution path.
Keep UTF-8 without BOM and LF, then compare the context digest. Preview with
`update --adopt-legacy` using the current digest, candidate and separately
selected trusted roots. No application has been authorized.
