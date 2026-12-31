# cross-platform-governance v0.2.7

DE: Kandidat auf Grundlage von v0.2.6. Die Veröffentlichung und Archivprüfung stehen aus. Die bisherige Freigabe gilt nur für die dort geprüfte Fassung.

EN: Candidate based on v0.2.6. Publication and archive verification are pending. Prior approval covers only the revision examined.

## Start aus dem ausgelieferten Paket / Packaged startup

DE: Übernimm die Beispiele aus dem fertigen Handbuch. Starte das ausgelieferte Paket je unterstützter Umgebung mit frischem Benutzerprofil aus einem anderen Ordner, auch mit Leerzeichen im Pfad. Belege Startordner, aufgelöste Laufzeit, geladene Komponenten, Soll- und Istausgabe, Fehlerkorrektur und Beenden. Ein fehlgeschlagener Start bleibt ein Fehler.

EN: Copy examples from the final manual. In each supported environment launch the delivered package under a fresh user profile from an unrelated working directory, including a path with spaces. Record the resolved runtime, loaded components, expected and actual output, recovery and exit. Failure to start is a failure.

- [ ] DE: Paketprüfsumme · Plattform · Shell · Verzeichniswechsel · Befehl · Start · Ergebnis · Exitcode. Fehlt bei unverändertem Starter eine Bibliothek, muss die Startprüfung fehlschlagen. Danach mit vollständigem Paket wiederholen.
- [ ] EN: Package digest · platform · shell · directory change · command · launch · output · exit code. Removing a required library in a test copy must fail startup even with an unchanged launcher. Repeat with the complete package.

## Prüfung / Verification

DE: Prüfe `tests/test-documentation-closeout.ps1` und die Paketprüfungen im PR am jeweiligen Commit. Die Textprüfung belegt die ausgelieferten Anweisungen. Eine Prüfung am Produkt, manuelle Bedienung und Plattformfreigaben benötigen eigene Nachweise.

EN: Check `tests/test-documentation-closeout.ps1` and the package checks on the PR commit. Text checks cover the shipped instructions. Product behavior, manual use and platform acceptance require their own evidence.

Documentation Impact = UpdateRequired
