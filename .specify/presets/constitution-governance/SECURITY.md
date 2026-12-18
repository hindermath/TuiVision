# Sicherheit / Security

## Meldung / Reporting

Bitte Sicherheitsluecken vertraulich ueber die GitHub-Funktion **Report a
vulnerability** dieses Repositories melden. Keine Exploit-Details in
oeffentliche Issues schreiben. / Please report vulnerabilities privately using
GitHub's **Report a vulnerability** feature. Do not post exploit details in
public issues.

## Vertrauensgrenzen / Trust boundaries

Repository-Inhalte, Parent-Dateien, Kandidaten, Dateinamen und installierte
Preset-Payloads sind nicht vertrauenswuerdig. Vorschau, Review und Status
schreiben nicht. Apply ist durch expliziten Kandidaten-Hash, erneute Pruefung
der aktuellen Dateien und eine lokale Sperre begrenzt. Ein Prozessabbruch kann
eine Sperre hinterlassen; dann ist eine manuelle Pruefung erforderlich.

Repository content, parent files, candidates, paths and installed preset
payloads are untrusted. Preview, Review and Status do not write. Apply is
bounded by the approved candidate hash, rechecking current bytes and a local
lock. A crashed process may leave a lock requiring manual inspection.

## Umfang / Scope

Das Preset fuehrt keine Verfassung als Programm aus, prueft keine
Rechtskonformitaet und gewaehrt keine Git-, Home- oder Rollout-Autoritaet.
The preset does not execute constitution text, certify legal compliance or
grant Git, Home or rollout authority.
