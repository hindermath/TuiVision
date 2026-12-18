# build-site(1)

## Aufruf / Usage

```bash
bash docfx-templates/build-site.sh dotnet tool run docfx -- docfx.json --warningsAsErrors
```

DE: Nach `dotnet tool restore` im Projektstamm ausführen. Die CI erstellt die
Website aus dem letzten Commit (HEAD). Lokale Änderungen bleiben außen vor.
Der temporäre Git-Export löst Verzeichnislinks und Links zu gemeinsamen
Quellen auf. Nur die generierte Website wird nach `_site/` kopiert.
Bei Fehlern endet der Aufruf mit einem Fehlercode. Anschließend die
Barrierefreiheit mit `cd tests/web-a11y && npm ci && npm test` prüfen.

EN: Run from the repository root after `dotnet tool restore`. CI builds the
website from the latest commit (HEAD). Local edits are excluded. The
temporary Git export resolves directory links and shared source links.
Only the generated site is copied to `_site/`. Errors cause a nonzero exit.
Then check accessibility with `cd tests/web-a11y && npm ci && npm test`.
