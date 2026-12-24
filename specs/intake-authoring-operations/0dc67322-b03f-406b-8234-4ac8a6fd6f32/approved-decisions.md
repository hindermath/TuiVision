# Freigegebene Entscheidungen / Approved decisions

Status: Dokumentationsauftrag freigegeben; Veröffentlichung und Implementierung nicht erteilt.
Status: Documentation authoring approved; publication and implementation not granted.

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
