# model-routing-governance v0.3.0

DE: Kandidat auf Grundlage von v0.2.9. Die Veröffentlichung und Archivprüfung stehen aus. Die bisherige Freigabe gilt nur für die dort geprüfte Fassung.

EN: Candidate based on v0.2.9. Publication and archive verification are pending. Prior approval covers only the revision examined.

## Konfiguration und Zugriffsnachweis / Configuration and access evidence

DE: Unterscheide im Feld accessEvidence Profil, Rollenbindung, Anmeldung und tatsächlichen Zugriff. Status und Aktualisierung stellen keine Modellanfrage. NotChecked belegt keinen Zugriff. Prüfe bei Bedarf nur mit gesonderter Freigabe die konkrete Rolle und das Modell im aktuellen Kontext. Halte bei abweichender Bindung, verweigertem Zugriff oder nicht erreichbarem Dienst an und dokumentiere die Ursache ohne Zugangsdaten.

EN: Read accessEvidence separately for profile, role binding, authentication and modelAccess. Status and refresh send no model request. NotChecked proves no access. If needed, use a separately authorized live preflight for the specific role, model and current context. Stop on changed binding, denied access or unavailable service and record the reason without credentials.

- [ ] DE: Eine erfolgreiche Anmeldung belegt keinen Modellzugriff. Vermerke bei kostenpflichtigen Anfragen Umfang und Freigabe vorab. Nach einem Bindungswechsel ist ein alter Nachweis ungültig.
- [ ] EN: Successful sign-in cannot prove model access. Record scope and approval before any billable request. A binding change invalidates prior evidence.

DE: `profile` übernimmt den bisherigen Status. Nur bei `Aligned` gilt die lokale Rollenbindung als abgeglichen. In allen anderen Fällen bleibt `roleBinding` auf `Unverified`. `authentication` und `modelAccess` bleiben im lokalen Bericht `NotChecked`. Die bisherigen Exitcodes bleiben erhalten.

EN: `profile` mirrors the existing status. Only `Aligned` confirms local role mapping. Otherwise `roleBinding` is `Unverified`. Local `authentication` and `modelAccess` remain `NotChecked`. Exit codes are unchanged.

## Prüfung / Verification

DE: Prüfe `tests/test-documentation-closeout.ps1` und die Paketprüfungen im PR am jeweiligen Commit. Die Textprüfung belegt die ausgelieferten Anweisungen. Eine Prüfung am Produkt, manuelle Bedienung und Plattformfreigaben benötigen eigene Nachweise.

EN: Check `tests/test-documentation-closeout.ps1` and the package checks on the PR commit. Text checks cover the shipped instructions. Product behavior, manual use and platform acceptance require their own evidence.

Documentation Impact = UpdateRequired
