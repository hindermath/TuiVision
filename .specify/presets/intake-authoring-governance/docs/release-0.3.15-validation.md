# intake-authoring-governance v0.3.15

DE: Kandidat auf Grundlage von v0.3.14. Die Veröffentlichung und Archivprüfung stehen aus. Die bisherige Freigabe gilt nur für die dort geprüfte Fassung.

EN: Candidate based on v0.3.14. Publication and archive verification are pending. Prior approval covers only the revision examined.

## Prüfbare Abnahmekriterien / Observable acceptance criteria

DE: Beschreibe je Bedienweg die nötige Laufzeit, Eingaben, Grenzen, beobachtbare Ergebnisse, Fehler und Korrekturschritte. Benenne Übergabeprodukte und prüfbare Abnahmekriterien mit Beispielen. Frage Einheiten, Genauigkeit und Rundung nur bei fachlichem Bedarf ab. Kläre fehlende Kriterien vor Freigabe. Die Vorbereitung mehrerer Lastenhefte erlaubt keinen Umsetzungsstart.

EN: For each interface specify runtime, inputs, boundaries, observable outcomes, errors and recovery steps. Name deliverables and testable acceptance criteria with examples. Ask about units, precision and rounding only when relevant. Clarify missing criteria before approval. Preparing multiple intakes does not authorize implementation.

- [ ] DE: Voraussetzung · Aktion · erwartetes Ergebnis · Gegenprobe · Korrektur · Nachweis. Beispiel für einen Import mit Pflichtkennung: Eine leere Kennung ergibt einen Zeilenfehler. Nach Korrektur wird der Datensatz genau einmal übernommen.
- [ ] EN: Precondition · action · expected outcome · negative case · recovery · evidence. For an import requiring an identifier, an empty identifier yields a row error. After correction the record is imported exactly once.

## Prüfung / Verification

DE: Prüfe `tests/test-documentation-closeout.ps1` und die Paketprüfungen im PR am jeweiligen Commit. Die Textprüfung belegt die ausgelieferten Anweisungen. Eine Prüfung am Produkt, manuelle Bedienung und Plattformfreigaben benötigen eigene Nachweise.

EN: Check `tests/test-documentation-closeout.ps1` and the package checks on the PR commit. Text checks cover the shipped instructions. Product behavior, manual use and platform acceptance require their own evidence.

Documentation Impact = UpdateRequired
