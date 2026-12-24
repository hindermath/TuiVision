# Freigegebene Entscheidungen / Approved decisions

Die Entscheidungen IAD001 bis IAD016 beschreiben Umfang und Herkunft. IAD016 ersetzt den früheren offenen Status der Modulliste.
Decisions IAD001 through IAD016 record scope and origin. IAD016 supersedes the earlier pending status of the module list.

Quelle: laufendes Gespräch und [freigegebener Planungsbrief](https://chatgpt.com/space/page_f46e6f7b18308191a995aa55dac13bde).
Source: current conversation and approved planning brief.

| ID | Entscheidung DE | Decision EN |
| --- | --- | --- |
| IAD001 | Bedienung und Komponenten/API an tvision angleichen; sinnvolle C#-Anpassungen begründen. | Align interaction and components/API; justify C# adaptations. |
| IAD002 | Gezielte inkompatible API-Änderungen erlauben; Beispiele und Migrationshinweise anpassen. | Allow targeted API breaks; update examples and migration guidance. |
| IAD003 | Ein abgegrenzter tvdemo-Kern ist der erste Abnahmenachweis. | A defined tvdemo core is the first acceptance application. |
| IAD004 | Gezielte Formatänderungen erlauben; Migrationsweg für tatsächlich benötigte Altdateien festlegen. | Allow targeted format changes; define migration for files still needed. |
| IAD005 | Das relevante tvision-Framework in Etappen ist das langfristige Ziel. | The relevant tvision framework in stages is the long-term target. |
| IAD006 | Die Neuausrichtung vorziehen; bisherigen Evidence-Auftrag offen erhalten. | Prioritize realignment; retain the earlier evidence task as open. |
| IAD007 | C# mit gezielten OS-Aufrufen; macOS-first primär, natives Windows und WSL2/Ubuntu sekundär. | C# with targeted OS calls; macOS primary, native Windows and WSL2/Ubuntu secondary. |
| IAD008 | Acht Lastenhefte und Governance-Änderungsvorlagen als prüfbaren Entwurf ausarbeiten. | Author eight intakes and governance change candidates as reviewable drafts. |
| IAD009 | Für Bedienung, Komponenten und API den Originalstand `af3a4295a88502aef39fc7e2b238c7d078d34688` wählen. Terminal.Gui v2.6.0 (`5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118`) zusätzlich für .NET-Technik prüfen. | Use the upstream tvision revision for interaction, components and API. Compare the pinned Terminal.Gui release for .NET platform design. |
| IAD010 | Beide Quellen prüfen und den vollständigen Entwurf aktualisieren. Aktive Projektregeln und historische Audits erhalten. | Check both sources and update the full draft package. Preserve active rules and historical audits. |

## Zusätzlicher Quellenkontext / Additional source context

Der Nutzer bestätigte den vorhandenen tvision-GitHub-Klon als Level-2-Repo auf Mac C.
Die Arbeitskopie bleibt read-only; der Vergleich nutzt Git-Objekte an den beiden tvision-Ständen.
The user confirmed the existing tvision GitHub clone as a Level-2 repository on Mac C.
The checkout remains read-only; comparison uses Git objects at both tvision revisions.

Der frühere Audit ist Kontext und kein bestandener Nachweis für das neue Ziel.
Prior audits provide context, not passed acceptance of the new target.

## Dritte Fassung / Third edition

[Freigegebener Plan / Approved plan](https://chatgpt.com/space/page_68969acdff7c8191bc0cc4f2726e0642)
· [Prüfung der zweiten Fassung / Second edition review](../../../../docs/maintenance/tvision-draft-review/intake-review-report.md)

- IAD011. IR001 bis IR007 in einer dritten Fassung bearbeiten und alle acht Texte erneut prüfen. Keine Aktivierung. / Address the seven findings and review all eight drafts again. No activation.
- IAD012. Die für TVR01 vorgesehene Freigabe der tvdemo-Auswahl liegt mit IAD016 vor. TVR08 prüft alle angenommenen Fälle. / IAD016 records the tvdemo approval planned for TVR01. TVR08 verifies every approved case.
- IAD013. Speicheranzeige an .NET anpassen, Borland-Videomodus ausnehmen, Shell gemäß IAD014 und IAD015 aufnehmen. / Adapt memory reporting to .NET, exclude Borland video mode and include shell access under IAD014 and IAD015.
- IAD014. Für die Shell zuerst `pwsh` wählen. Fehlt es, unter nativem Windows `powershell.exe` und unter macOS oder Unix einschließlich WSL2/Ubuntu `bash` wählen. / Prefer `pwsh`. If missing, use `powershell.exe` on native Windows and `bash` on macOS or Unix including WSL2/Ubuntu.

- IAD015. Die Shell ist für TVR08 vereinbart. TVR01 dokumentiert diese Entscheidung. Damals stand die Freigabe der vollständigen Liste noch aus. / The shell is agreed for TVR08. TVR01 records this decision. The list was pending at that point.

- IAD016. Am 24.12.2026 hat die Produktverantwortung die [gesamte Modulliste](modules.md) der dritten Fassung abgenommen. TVR01 prüft die Bindung an den [Freigabebeleg](module-approval.json). / The product owner approved the complete third-edition list on 24 December 2026. TVR01 verifies the approval record.

Die Genehmigung der Konstitution 1.21.0 und der Projektregeln ist dokumentiert
im [Übernahmenachweis](../../../../docs/maintenance/tvision-governance-adoption.md).
IAD010 und IAD011 beschreiben frühere Arbeitsschritte. Für die Pilotfenster gelten alle neun Quellen des Serieninventars.

IAD010 and IAD011 describe earlier steps. All nine pilot sources in the series inventory apply.
