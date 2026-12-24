# Bedrohungsmodell / Threat Model

STRIDE-Basis: untrusted repository and parent text enters a privileged local
authoring workflow. Protected assets are the repository tree, Git index,
Home Runtime, credentials, parent rule integrity and published archives.

| Boundary | Threat | Control | Residual risk |
|---|---|---|---|
| Altbestand / Legacy pair | Entfernte Bindung / Removed provenance (CAPEC-151) | Registriertes Level 2, gleiche Kopien an HEAD, Historienprüfung, lokale Pflichtzeilen und Commit-gebundene Vorschau / Registered Level 2, matching copies at HEAD, history check, local MUST lines and commit-bound preview | Umgeschriebene Historie und Bedeutung manuell prüfen / Review history rewrites and meaning manually |
| Candidate to constitution pair | Tampering or traversal (CAPEC-126) | Target-, operation- and state-bound approval SHA-256, fixed targets, no shell interpolation | Semantic review of approved rules remains necessary |
| Parent file to child rules | Spoofed provenance (CAPEC-151) | Operator-selected Level-0 checkout and workspace root, trusted owner/ancestor and device/inode binding for selected roots, exact registry path and Git top-level, parent commit and byte hash; Git uses a validated absolute executable on both platforms; Windows holds no-delete handles for selected roots during validation; the complete verified registry state, parent row and remotes are preview-bound; inherited rules derive from verified bytes | Remote names are mutable local metadata; operator selection and semantic review require human judgment |
| Installed preset to constitution | Omitted or substituted addendum (CAPEC-151) | Fail-closed manifest parsing including indented roots, manifest and addendum hash binding, verbatim MUST-line checks | Unsupported YAML needs clarification; other normative language requires semantic review |
| Repository to host | Symlink, directory-swap or lower-trust Windows ACL escape (CAPEC-17) | POSIX descriptor-relative reads and writes with no-follow component walk; Windows no-delete parent handles for reads and selected roots, stable file identity, and owner/DACL checks | Same-principal concurrent changes can still cause a blocked operation or retained lock |
| Repository to Git | Option or executable substitution (CAPEC-88) | Absolute protected Git executable; argv array without a shell; allowlisted provenance subcommands, fixed committed paths and SHA-bound parent commit; no textconv or external diff in committed reads | Operator must select the intended Git installation and trusted roots |
| Process to source tree | Partial write or denial of service | Restricted temp files, lock, rollback from in-memory originals with restored-pair verification, pre-read and aggregate size limits | A hard process crash may leave a lock or half-written pair |
| Markdown to normative rule set | Inactive mandatory rules through renderer differentials | Reject blockquotes, raw HTML including list containers, malformed comments, multiline links and reference definitions, nested list fences, strikethrough, tabs, split or encoded MUST, MUST inside code and ambiguous indented MUST lines; code spans cannot supply document structure; bounded lines and linear code-span scanning | Unsupported Markdown needs clarification and semantic review remains necessary |
| Provenance to Markdown | Comment breakout and injected rule text | Base64url-encoded canonical JSON marker with bound hashes | Semantic review of approved candidate still required |
| Package to installation | Supply-chain substitution | SHA-pinned actions, read-only POSIX build with descriptor-relative exclusive SBOM write, artifact download under a fresh runner-temporary directory, isolated publish verifier, exact asset allowlist, canonical SBOM and checksum manifest comparison, exact event tag and remote tag-object comparison, ZIP hash and attestation | GitHub availability and CI identity remain external |
| Pull request to CI capacity | Nonterminating contributor code | Per-PR cancellation of superseded runs and explicit validation/CodeQL job timeouts | A single current run can still consume its bounded runner time |

Security review must validate every control against the exact release head.
This document states a threat model, not an assurance certificate.
