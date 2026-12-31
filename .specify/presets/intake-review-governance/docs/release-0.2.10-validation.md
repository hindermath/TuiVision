# intake-review-governance v0.2.10

DE: Kandidat auf Grundlage von v0.2.9. Die Veröffentlichung und Archivprüfung stehen aus. Die bisherige Freigabe gilt nur für die dort geprüfte Fassung.

EN: Candidate based on v0.2.9. Publication and archive verification are pending. Prior approval covers only the revision examined.

## Konsistenz zwischen Schnittstellen / Consistency across interfaces

DE: Vergleiche pro Anforderung die Voraussetzungen, Grenzwerte, erwarteten Ergebnisse und Korrekturschritte aller betroffenen Schnittstellen. Belege Widersprüche mit beiden Fundstellen. Fehlt ein prüfbares Abnahmekriterium oder ist ein Unterschied ungeklärt, fordere eine fachliche Entscheidung an. Lege keine Regel selbst fest.

EN: Compare prerequisites, boundaries, expected outcomes and recovery steps for each affected interface. Cite both sources of a contradiction. Request a domain decision for an unexplained difference or a missing testable acceptance criterion. Never choose the business rule automatically.

- [ ] DE: Anforderung · Schnittstelle · Eingabe · Soll · Fehler · Wiederholung · Fundstellen · Entscheidung. Schließt ein Weg die Grenze ein und der andere sie aus, ist vor der Freigabe zu klären, ob der Unterschied gewollt ist.
- [ ] EN: Requirement · interface · input · expected result · error · retry · sources · decision. If one path includes the boundary and another excludes it, resolve the difference before approval.

## Prüfung / Verification

DE: Prüfe `tests/test-documentation-closeout.ps1` und die Paketprüfungen im PR am jeweiligen Commit. Die Textprüfung belegt die ausgelieferten Anweisungen. Eine Prüfung am Produkt, manuelle Bedienung und Plattformfreigaben benötigen eigene Nachweise.

EN: Check `tests/test-documentation-closeout.ps1` and the package checks on the PR commit. Text checks cover the shipped instructions. Product behavior, manual use and platform acceptance require their own evidence.

Documentation Impact = UpdateRequired
