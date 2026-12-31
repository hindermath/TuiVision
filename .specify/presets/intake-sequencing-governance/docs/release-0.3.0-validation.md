# intake-sequencing-governance v0.3.0

DE: Kandidat auf Grundlage von v0.2.14. Die Veröffentlichung und Archivprüfung stehen aus. Die bisherige Freigabe gilt nur für die dort geprüfte Fassung.

EN: Candidate based on v0.2.14. Publication and archive verification are pending. Prior approval covers only the revision examined.

## Geprüfte Vorgängerergebnisse / Verified predecessor outputs

DE: Prüfe vor jedem Wechsel und nach Unterbrechungen erneut die freigegebene Reihenfolge, verbindliche Vorgänger und Ergebnisse. Für geprüfte Übergaben im Manifest requireHandoffs auf true setzen. Binde je abgeschlossenem Ziel eine eigene Ergebnisdatei mit handoffPath relativ zum Repository und handoffSha256 über die Originalbytes. Bei ISG010 anhalten. Die Anzeige des nächsten Ziels erteilt keine Startfreigabe.

EN: Before every transition and after interruptions revalidate approved order, binding predecessors and outputs. Set requireHandoffs to true in the manifest for verified handoffs. Bind a distinct output per completed target using repository-relative handoffPath and handoffSha256 over raw bytes. Stop on ISG010. Showing the next eligible target never authorizes starting it.

- [ ] DE: Auftrag · Repository · Feature · Versuch · Eingabestand · eingesetzte Werkzeuge · Ergebnis · Prüfsumme. Ohne Pflichtmodus bleiben bisherige Manifeste gültig. Angegebene Paare werden immer geprüft. Nach Änderung neue Freigabe einholen, alte Versuche getrennt erhalten. Archivprüfung prüft nur die Struktur der Übergabe.
- [ ] EN: Task · repository · feature · attempt · input revision · tools used · output · digest. Legacy manifests default to false. Supplied pairs are always validated. Seek renewed approval after changes and preserve earlier attempts separately. Archived validation checks handoff structure only.

DE: Für bestehende Serien erst alle abgeschlossenen Ergebnisse prüfen und binden, dann den Pflichtmodus und die geänderte Fassung freigeben. Ein Hashvergleich belegt die Dateigleichheit. Die fachliche Freigabe und die Bindung der Manifestfassung sind getrennt zu prüfen.

EN: For existing series verify and bind every completed output before approving the new revision with required handoffs. Hashes establish file equality. Verify domain approval and the approved manifest revision separately.

```json
{
  "handoffPath": "outputs/import.csv",
  "handoffSha256": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
}
```

DE: Beispiel für die drei Bytes `abc` ohne Zeilenende. Die beiden Felder stehen am abgeschlossenen Ziel, `requireHandoffs` am Manifest.

EN: Example for the three bytes `abc` without a newline. Both fields belong to the completed target, `requireHandoffs` to the manifest.

## Prüfung / Verification

DE: Prüfe `tests/test-documentation-closeout.ps1` und die Paketprüfungen im PR am jeweiligen Commit. Die Textprüfung belegt die ausgelieferten Anweisungen. Eine Prüfung am Produkt, manuelle Bedienung und Plattformfreigaben benötigen eigene Nachweise.

EN: Check `tests/test-documentation-closeout.ps1` and the package checks on the PR commit. Text checks cover the shipped instructions. Product behavior, manual use and platform acceptance require their own evidence.

Documentation Impact = UpdateRequired
