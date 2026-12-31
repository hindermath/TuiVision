<!-- 1.21.0 to 1.21.1 (patch). DE: Versionsangaben der 15 Presets aktualisiert. Lokale Regeln bleiben erhalten.
EN: Refreshed version references for the 15 presets. Local rules are preserved. -->
<!-- Local amendment 2026-12-24 · 1.20.0 -> 1.21.0 (MINOR)
DE: Das lokale Konformitätsprofil und die Plattformpflichten ergänzen die
übernommenen Regeln. Constitution Governance v0.2.2 ermöglicht die Übernahme.
EN: The local conformance profile and platform duties extend the inherited
rules. Constitution Governance v0.2.2 supports adoption of the existing pair.
-->
<!-- fleet-propagation:2026-12 -->
<!-- 1.19.0 to 1.20.0. DE: Gemeinsame Sicherheitsregeln, 28 Projektumgebungen und 15 Presets.
EN: Shared security rules, 28 project environments and 15 presets. Local addenda retained. -->
<!-- Mermaid/report Sync Impact 2026-09-13: 1.18.3 -> 1.19.0 (minor: new mandatory governance).
Added: Mermaid and feature completion reports. Removed: none. Updated: agent guidance, intake profile,
spec/plan/tasks templates and completion-report-template.md. No deferred placeholders. /
Neue Pflichten, keine entfernten Regeln; abhaengige Vorlagen synchron gepflegt. -->
<!--
Historical Sync Impact Report (superseded by the 2026-09-13 Mermaid/report amendment)
Version change: 1.18.2 -> 1.18.3
Modified principles:
- Spec Kit preset governance: pin autonomous-run-governance v0.4.4 and require exact staged-candidate validation.
- None
Added sections:
- None
Removed sections:
- None
Templates requiring updates:
- ✅ .specify/templates/constitution-template.md
- ✅ .specify/templates/plan-template.md
- ✅ .specify/templates/spec-template.md
- ✅ .specify/templates/supply-chain-evidence-template.md
- ✅ .specify/templates/tasks-template.md
Runtime guidance requiring updates:
- ✅ AGENTS.md
- ✅ CLAUDE.md
- ✅ GEMINI.md
- ✅ .github/copilot-instructions.md
- ✅ .specify/memory/constitution.md (mirror)
Follow-up TODOs:
- None
-->

# Constitution v1.21.1

# home-baseline Constitution

## Beschreibung / Description

Diese Verfassung definiert die verbindlichen Prinzipien und Standards für alle home-baseline Workspaces.

*This constitution defines the non-negotiable principles and standards for all home-baseline workspaces.*

Leitspruch: `Programmierung #include<everyone>`.

*Guiding motto: `Programmierung #include<everyone>`.*

## Core Principles

### I. Security-First (NON-NEGOTIABLE)

Every file tracked in any workspace repository MUST be safe to publish.
The `.gitignore` in every workspace uses a **whitelist model**: everything is
excluded by default (`/*`, `/.*`), and only explicitly listed safe entries are
allowed.

Non-negotiable rules:
- Credential files (`.env*`, `*.key`, `*.pem`, `*secret*`, `.aws/`, `.ssh/`,
  `.kube/`, `.docker/`, `.gnupg/`) MUST never be tracked.
- The sensitive root-level content of AI agent state directories MUST never
  be tracked: `.claude/` (history, sessions, cache), `.codex/` (auth, SQLite
  DBs), `.gemini/` (oauth_creds.json, google_accounts.json), `.junie/`
  (history, logs), `.opencode/`.
- **Surgical subdirectory exception**: A specific subdirectory within an
  otherwise-blocked agent directory MAY be tracked if and only if it contains
  exclusively tool-definition files (no credentials, no session data). The
  `.gitignore` MUST use the block-then-allow pattern:
  ```
  !.claude/
  .claude/*
  !.claude/commands/
  ```
  Currently allowed subdirectories: `.claude/commands/` and `.agents/skills/`
  (Spec-Kit command definitions only).
- Every workspace MUST have a `pre-push` hook installed that blocks pushes
  containing secret-like filenames or credential patterns (tokens matching
  `ghp_*`, `sk-*`, `AKIA*`, `AIza*`, PEM private-key headers).
- `scripts/scan-agent-secrets.sh --fail-on-high` MUST be run before pushing
  any change that touches hook or scanner logic.

**Rationale**: Accidental secret exposure in a private repo is a critical security
incident. Automated prevention at push time is the last reliable gate. The
surgical subdirectory exception enables Spec-Kit tool definitions to be
synchronized across devices without exposing any credentials.

### II. Cross-Platform Parity & Documentation

Every critical script MUST exist in two variants:
- Bash (`.sh`) for macOS/Linux
- PowerShell Core 7+ (`.ps1`) for Windows

Both variants MUST provide identical functionality and produce equivalent output.
A new script is not considered complete until:
1. Both variants exist and pass manual verification.
2. A corresponding Unix man-page is provided for the Bash variant (stored in `docs/man/`).
3. Complete bilingual comment-based help is provided for the PowerShell variant.
4. PowerShell scripts MUST also be available as Cmdlets (Advanced Functions) using the `Verb-Noun` naming convention (e.g., `New-HBWorkspace`).
5. Help switches (`-h`, `--help`) point to the man-page or internal help.

All files MUST be committed together in the same commit.

**Rationale**: The workspace is used on macOS and Windows. Bash-only or PowerShell-only scripts create a second-class experience. Professional documentation ensures maintainability and ease of use across platforms.

### III. Bootstrap Automation

New workspaces MUST be created exclusively via the bootstrap scripts:
- `bash ~/scripts/bootstrap-workspace.sh <WorkspaceName>` (macOS/Linux)
- `pwsh ~/scripts/bootstrap-workspace.ps1 -WorkspaceName <Name>` (Windows)

Manual `git init` + `gh repo create` outside the bootstrap flow is prohibited
for new workspaces. The bootstrap script is the single authoritative source of
the correct workspace setup sequence.

Workspace removal MUST be performed exclusively via the teardown scripts:
- `bash ~/scripts/teardown-workspace.sh <WorkspaceName>` (macOS/Linux)
- `pwsh ~/scripts/teardown-workspace.ps1 -WorkspaceName <Name>` (Windows)
- or the alias: `bash ~/scripts/bootstrap-workspace.sh --teardown <WorkspaceName>`

Manual `rm -rf` without teardown is prohibited because it orphans remote
repositories, `~/README.md` table entries, `~/.gitignore` entries, and
`~/.gitconfig` `[includeIf]` blocks.

`~/README.md` MUST be updated (automatically or manually) whenever a new
workspace is added. The workspace table anchor `<!-- workspace-table-end -->`
MUST be preserved.

**Rationale**: Consistency across all workspaces — same `.gitignore` whitelist,
same scripts, same hooks — can only be guaranteed by a single automated flow.

### IV. Workspace Isolation

Each workspace directory under `~/` is an **independent Git repository**.
Git submodules MUST NOT be used. Sub-repositories inside a workspace are
detected by the bootstrap script and excluded via `.gitignore` entries.

The `home-baseline` repo tracks the following categories of files (all others
are excluded by the whitelist `.gitignore`):

| Category | Tracked paths |
|----------|--------------|
| Infrastructure scripts | `scripts/` |
| Documentation | `README.md`, `.gitignore`, `.gitconfig`, `docs/` |
| AI agent guidance | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md` |
| Spec-Kit tooling | `.specify/` (config, templates, memory/constitution), `.agents/skills/`, `.github/agents/`, `.github/prompts/` |
| Agent Spec-Kit commands | `.claude/commands/`, `.agents/skills/` |

Rules:
- Changes to `home-baseline` scripts do NOT auto-propagate to child workspaces;
  workspaces sync manually by re-running the relevant script or copying updates.
- Each workspace owns its own `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, and
  `.github/copilot-instructions.md`.
- Adding a new tracked category MUST be accompanied by a constitution amendment
  (PATCH or MINOR depending on scope).

**Rationale**: Submodules create fragile cross-repo coupling. Independent repos
give each workspace its own clean history and deployment lifecycle. Tracking
AI agent guidance files and Spec-Kit tooling ensures consistent development
environments across all devices.

### V. Manual-First Verification

`home-baseline` uses a blended verification model: manual verification remains
mandatory for script changes, and lightweight automated CI/CD guardrails on
GitHub MAY complement it. GitLab release automation is also maintained in this
repository as reusable baseline logic and MUST be validated through real
project pipelines before it is treated as production-ready. Verification MUST
follow the safe-mode-first rule:

- Bootstrap changes: always test with `--dry-run` (Bash) / `-WhatIf` (PowerShell)
  before running for real.
- Hook changes: reinstall with `bash scripts/install-hooks.sh` after every edit
  under `scripts/hooks/`, then verify behaviour manually.
- Scanner changes: run `bash scripts/scan-agent-secrets.sh --fail-on-high .`
  and confirm expected exit codes before committing.

Automated test tooling MUST NOT be added to this repository unless a formal
decision is made and documented in this constitution (Governance section).

**Rationale**: The scripts are low-churn infrastructure. Manual dry-runs and
real pipeline validation catch the most relevant operational risks with less
maintenance overhead than a broad scripted test framework.

### VI. Observability & Continuous Measurement

Every repository — including `home-baseline` and every Level-2 workspace — MUST maintain a living statistics ledger at `docs/project-statistics.md`.

Mandatory content and update rules:

- **Fortschreibungsprotokoll**: chronological table (oldest entry first, newest last) recording cumulative lines, active days, and commit count at each milestone.
- **Gesamtstatistik**: always the final top-level section; includes compact ASCII-only diagrams (artefakt mix, phase volume, speedup factors, manual-reference comparison).
- **Update triggers**: after each completed Spec-Kit implementation phase, after each merged feature, or when explicitly requested.
- **Reference baselines**:
  - Manual reference: `80` lines/workday (conservative) — project-specific Thorsten-Solo baseline documented consistently in `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, and `.github/copilot-instructions.md`.
  - Default C#/.NET Thorsten-Solo baseline: `125` lines/workday unless a repository documents and justifies a different project-specific value. `home-baseline` itself keeps `100` lines/workday as the scripting-infrastructure Thorsten-Solo reference.
  - TVöD workday: `7.8 h` (`7h 48m`). Month: `21.5` workdays. Vacation: 30 days until end of 2026, 31 days from 2027 onwards.
- **Acceleration factor** = blended repository speedup — delivery density against manual reference, **not** stopwatch time.
- **Diagram format**: compact ASCII-only; each diagram followed by a CEFR-B2 bilingual explanation (DE + EN).
- **Consistency rule**: When statistics methodology or shared guidance changes, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, and `.github/copilot-instructions.md` MUST be updated together in the same commit. The same shared rules MUST also be propagated to the relevant project templates and `.specify/memory/constitution.md`.

The bootstrap scripts (`bootstrap-project.sh` / `.ps1`) MUST create an initial `docs/project-statistics.md` stub at project creation time. `docs/` MUST be whitelisted in every project `.gitignore`.

**Rationale**: Blended speedup metrics are educational for developers and apprentices. They make the productivity impact of AI-assisted workflows visible and comparable across projects. A living ledger that accumulates over the project lifetime is the only reliable source of this data.

### VII. Programmierung #include<everyone> — Inclusion & Accessibility By Default

`Programmierung #include<everyone>` is a binding repository-wide principle, not a slogan.
All user-facing artefacts MUST be designed and reviewed for inclusive use:

- CLI output
- Documentation and Markdown
- HTML and generated websites
- Graphical user interfaces
- Generated templates and scaffolding

Mandatory rules:
- WCAG 2.2 Level AA is the default accessibility baseline wherever the criteria are applicable.
- User-facing artefacts MUST remain usable with keyboard-only interaction, screen readers, Braille displays, and text browsers.
- Text-first fallbacks MUST be preferred for status reporting, diagrams, and operational guidance.
- Learning, usage, governance, and Spec Kit content in Home Baseline, the
  ABS-DD sandbox, TuiVision, TinyPl0, TinyCalc, and InventarWorkerService MUST
  be understandable from the first training year for IT specialist
  apprentices, management assistants for IT system management, and management
  assistants for digitalisation management.
- Dependencies, states, and decisions MUST have a complete textual explanation;
  diagrams, colour, and spatial arrangement may supplement but never replace it.
- Accessibility review is part of completion, not post-processing.

**Rationale**: Inclusive delivery improves quality for everyone, reduces retrofit work, and makes the repositories usable in real assistive-technology workflows from the start.

### VIII. DE-First / EN-Second Bilingual Delivery

German is the canonical first language for user-facing documentation and governance in this workspace family; English follows directly after it.

Mandatory rules:
- Headings MUST follow the `DE / EN` pattern unless the heading is a proper noun or tool name.
- Learner-facing and user-facing documentation MUST be maintained bilingually at approximately CEFR-B2 readability.
- Technical terms MUST be explained briefly in context when they first appear.
- Prior Spec Kit experience MUST NOT be assumed. Commands, artefacts, status
  values, and transitions MUST be introduced when first used.
- Large normative documents MAY use a synchronized `.EN.md` companion file when inline bilingual maintenance would become unreadable.
- Changes that materially affect user-facing guidance MUST update both language tracks in the same change.

**Rationale**: DE-first / EN-second delivery reflects the actual audience while keeping the content usable for mixed-language teams, apprentices, and external review.

### IX. Four-Agent Guidance Parity & Template Synchronization

Shared AI-agent guidance in this workspace family is only valid when the four maintained agent surfaces stay aligned:

- `AGENTS.md` for Codex/Codex-like agents
- `CLAUDE.md`
- `GEMINI.md`
- `.github/copilot-instructions.md`

Mandatory rules:
- Shared operational rules MUST NOT be updated in only one of the four files.
- Any intentional deviation MUST be documented explicitly in the same change.
- The corresponding project templates and `.specify/memory/constitution.md` MUST be updated in the same change whenever a shared principle changes.
- Runtime guidance references in governance text MUST name all four maintained agent surfaces.

**Rationale**: Divergent agent instructions create silent process drift. Atomic parity keeps different AI tools aligned and makes future project bootstraps inherit the same governance baseline.

### X. Level-2 Project Environment Addenda

Level-2 project constitutions MUST preserve the shared policy layer and add a
project-local environment addendum or a clearly applicable entry in the shared
Level-2 environment registry instead of relying on a generic copy.

Mandatory rules:
- Each Level-2 `constitution.md` MUST document the local runtime, build system,
  test framework, documentation/A11Y toolchain, statistics baseline, and
  repository-specific agent surfaces.
- The shared Level-2 Project Environment Registry in this constitution is the
  canonical cross-repository index for those project environments.
- Project-specific addenda MUST enrich the shared constitution; they MUST NOT
  weaken Security-First, A11Y, bilingual, statistics, or four-agent parity
  requirements.
- When a project-specific runtime or tooling baseline changes, this registry,
  the local `constitution.md`, `.specify/memory/constitution.md`, and affected
  agent guidance files MUST be reviewed together.
- Level-0 and Level-1 constitutions define shared policy. Level-2 constitutions
  define the same policy plus the concrete project environment. A Level-2
  repository MUST treat its registry row as binding local context for Spec-Kit
  plans, generated tasks, and agent runtime decisions.

**Rationale**: A generic constitution is not sufficient for real project work.
Agentic tools need the binding shared rules and the local build/test/runtime
context in the same policy surface so generated plans do not drift away from
the actual project environment.

### XI. Memory-Safe Languages (MSL) Preference for Level-2 Projects

Level-2 project repositories SHOULD select a memory-safe language (MSL) as
their primary implementation runtime whenever the target platform allows it.
This is a recommendation, not a hard block: legacy, embedded, and retro-
hardware targets that cannot be built with an MSL toolchain remain explicitly
permitted when their Level-2 `constitution.md` documents a short justification.

Mandatory rules:
- The `Runtime / Language` column of every Level-2 registry row is the
  authoritative primary-language declaration for that project.
- When the declared primary language is **not** on the MSL allow-list below,
  the Level-2 `constitution.md` MUST include a short written justification
  (target hardware, legacy C API, retro platform, interoperability
  requirement, safety-certified non-MSL toolchain, etc.). The justification
  MUST name the constraint, not merely restate the fact.
- The Spec-Kit `speckit.constitution` skill and `speckit.specify` SHOULD emit
  a non-blocking advisory warning when a repository's primary implementation
  language is not an MSL. The warning MUST NOT prevent constitution creation,
  amendment, or repository bootstrap.
- Adding a new non-MSL Level-2 project is allowed with justification. Removing
  the MSL preference itself requires a MAJOR constitution amendment.

**MSL allow-list** (baseline: NSA "Software Memory Safety", Nov 2022; CISA
"The Case for Memory Safe Roadmaps", Dec 2023; extended with obvious
CLR/JVM/BEAM and functional peers of the NSA/CISA-listed languages):

| Family | Memory-safe languages |
|---|---|
| Systems / compiled | Rust, Swift |
| .NET / CLR | C#, F#, VB.NET |
| JVM | Java, Kotlin, Scala, Clojure, Groovy |
| Google-originated | Go, Dart |
| Dynamic / scripting | Python, Ruby, JavaScript, TypeScript, PHP (Zend ≥ 7), Lua |
| Functional | Haskell, OCaml, Elm, PureScript |
| BEAM (actor VM) | Erlang, Elixir, Gleam |
| Safety-critical / formally verified | Ada, SPARK |

**Explicitly NOT memory-safe** (primary use requires justification):
C, C++, classic Objective-C, Assembly (6502, ARM, x86, RISC-V, Z80, …),
the `cc65` C89 toolchain, Zig (pre-1.0, only partial runtime checks), Nim
(manual-memory mode), D without the default GC.

**Current registry status**:
- All `RiderProjects/*` entries (C# / .NET 9–10) — MSL ✓
- `DataGripProjects/InventarDb` (C# / .NET integration context) — MSL ✓
- `C64Projects/cc65` (C / 6502 assembler targeting Commodore 64) —
  **not MSL**; justification: the target platform is 8-bit retro hardware
  with no MSL toolchain available, and the repository's purpose is parity
  with the historical cc65 reference. Justification to be documented inline
  in its Level-2 `constitution.md`.

**Rationale**: Since 2022/2023 NSA and CISA have identified the transition to
memory-safe languages as the single highest-leverage mitigation against the
most common CVE classes (buffer overflows, use-after-free, double-free, type
confusion, out-of-bounds reads). Encoding the preference at workspace level
keeps new Level-2 projects actively choosing memory safety instead of drifting
into unsafe defaults, while preserving deliberate room for legacy, embedded,
and hardware-bound repositories.

### XII. Secure Code Generation (ISO 27001/27002 A.8.28)

AI-generated code MUST follow the established secure-coding best practices of
the target language and framework. LLMs do not reliably produce secure code by
default; explicit enforcement at the governance level is required.

Mandatory rules:
- Generated code MUST avoid known vulnerability classes from the OWASP Top 10
  and the language-specific CWE lists relevant to the project runtime.
- Language-specific secure-coding standards MUST be applied (see
  `.specify/templates/secure-coding-language-rules-template.md` for the
  detailed checklist):
  - **C / C89 (cc65)**: bounds checking on all buffer operations, no `gets()`,
    no unchecked `sprintf()`/`strcpy()`, integer overflow guards, CERT C Coding
    Standard where applicable.
  - **C# / .NET**: parameterised queries, output encoding against XSS,
    anti-forgery tokens for forms, policy-based authorisation, secure
    deserialisation defaults, `HttpClient` timeout/SSRF review, Microsoft
    Secure Coding Guidelines.
  - **Rust**: isolate and justify `unsafe`, avoid panic paths from untrusted
    input, validate deserialised data, use reviewed cryptography, and run
    `cargo audit` or equivalent advisory scanning.
  - **Go**: propagate `context`, set HTTP server/client timeouts, prevent SSRF,
    use `crypto/rand`, constrain file paths, and run `govulncheck` or
    equivalent.
  - **Swift**: avoid force unwraps on untrusted data, validate decoded input,
    use Keychain/CryptoKit/platform TLS defaults, and constrain file URLs.
  - **Java / Kotlin**: validate DTOs, parameterise persistence access, restrict
    deserialisation, enforce framework authentication, authorisation, CSRF,
    CORS, and session settings.
  - **Python**: validate boundary input, avoid unsafe deserialisation and
    dynamic execution, constrain subprocess/file access, keep TLS verification
    enabled, and run dependency auditing.
  - **TypeScript / JavaScript**: validate runtime input, prevent XSS,
    prototype pollution and SSRF, avoid dynamic code execution, review auth,
    cookie and CSP settings, and audit lock files.
  - **SQL**: parameterised statements only, least-privilege access patterns,
    no dynamic SQL from untrusted input.
  - **Bash**: quoted variable expansions (`"$var"`), no `eval` on untrusted
    input, `--` end-of-options sentinel for external commands, CERT Shell
    Scripting guidelines.
  - **PowerShell**: `Set-StrictMode -Version Latest`, validated parameters,
    no `Invoke-Expression` on untrusted input, PowerShell security best
    practices.
- Cryptographic choices MUST use current, recommended algorithms and
  key lengths (e.g., AES-256, RSA >= 3072 bit, SHA-256+, Ed25519).
  Deprecated algorithms (MD5, SHA-1 for signatures, DES, RC4) MUST NOT be
  used unless interfacing with legacy systems — and then only with an
  explicit risk acknowledgement in the code comment and PR.
- Error handling MUST NOT expose internal state, stack traces, or connection
  strings to end users.
- Dependencies added by AI-generated code MUST be from actively maintained
  sources with no known critical CVEs at the time of addition.
- Code reviews (human or automated) MUST include a security perspective
  for any change that touches input handling, authentication, authorisation,
  cryptography, or file/network I/O.

**Rationale**: ISO 27002:2022 control A.8.28 (Secure coding) requires that
secure coding principles are applied to software development. LLMs routinely
generate code with buffer overflows, injection vulnerabilities, insecure
defaults, and deprecated cryptographic choices. Making secure coding an
explicit constitutional requirement ensures that AI-assisted development
produces code that is defensible under increasing cyber threat levels and
compatible with ISO 27001/27002 certification requirements.

Mandatory security documentation (Principle XII extensions):
- Every Level-2 project MUST maintain a **Security Checklist**
  (`security-checklist-template.md`) for code reviews touching security-relevant
  code. The checklist MUST cover the general section and all language-specific
  sections applicable to the project.
- Every Level-2 project MUST maintain a **Dependency Audit**
  (`dependency-audit-template.md`) that is updated before each release and at
  least monthly. The audit MUST cover CVE status, license compliance, registry
  verification, lock-file status, and supply-chain risks.
- Every Level-2 project SHOULD maintain **Security Quality Scenarios**
  (`security-quality-scenarios-template.md`) following iSAQB CPSA-F quality
  attribute scenario methodology to make security requirements testable and
  measurable.
- Secure-code reviews MUST use the matching checklist chapters from
  `docs/secure-development/` as the reusable review and hardening baseline
  when the checklist scope applies. The filled project evidence remains in
  `docs/security/` or the active Spec-Kit artefacts.
- Templates for these documents are located in `.specify/templates/` and
  project-specific instances are maintained in `docs/security/`.

### XIII. Secure Software Architecture (ISO 27001/27002 A.8.27)

AI-generated and human-written software architecture MUST follow established
secure-architecture principles. Secure code (Principle XII) without a secure
architecture is insufficient — both levels must work together to achieve
resilient systems. This principle aligns with ISO 27002:2022 control A.8.27
(Secure system architecture and engineering principles) and with the
iSAQB CPSA curriculum's treatment of security as a first-class quality
attribute.

Mandatory architectural principles:
- **Trust boundaries**: Every system MUST define explicit trust boundaries.
  All input crossing a trust boundary (user input, external API responses,
  file content, environment variables from untrusted sources) MUST be
  validated and sanitised before processing. Internal components behind the
  same trust boundary MAY trust each other.
- **Defense in depth**: Security MUST NOT depend on a single control. At least
  two independent layers MUST protect critical assets (e.g., input validation
  at the API gateway AND parameterised queries at the data-access layer).
- **Principle of least privilege**: Every component, service, user, and
  process MUST operate with the minimum permissions required for its function.
  Database connections MUST use role-specific accounts with restricted
  grants, not administrative credentials. File-system access MUST be scoped
  to required directories.
- **Fail-safe defaults**: Access MUST be denied by default and granted
  explicitly. Error paths MUST fall back to a secure state (deny access,
  close connection, return generic error) rather than an open or permissive
  state.
- **Attack surface reduction**: Unused endpoints, services, ports, and
  features MUST be disabled or removed. Public APIs MUST expose only the
  minimum required interface. Debug endpoints, verbose error output, and
  diagnostic tools MUST NOT be accessible in production configurations.
- **Separation of concerns**: Authentication, authorisation, logging, and
  input validation MUST be implemented as cross-cutting architectural
  concerns (middleware, filters, interceptors, decorators), not scattered
  ad-hoc across business logic. Security-relevant decisions MUST be
  centralised, not duplicated.
- **Secure configuration management**: Secrets (connection strings, API keys,
  tokens) MUST be stored in platform-appropriate secret stores (e.g., Azure
  Key Vault, macOS Keychain, environment-variable injection from CI/CD
  secrets), never in source code, configuration files tracked in Git, or
  hard-coded constants.
- **Dependency and supply-chain security**: All third-party dependencies MUST
  be sourced from verified package registries. Lock files (`packages.lock.json`,
  `package-lock.json`, `Cargo.lock`) SHOULD be committed. Known-vulnerable
  dependencies MUST be updated or replaced before release.

Language-specific architectural guidance:
- **C# / .NET**: Use ASP.NET Core middleware pipelines for authentication,
  authorisation, CORS, and anti-forgery. Prefer dependency injection for
  all security-relevant services. Use `IDataProtectionProvider` for
  encryption at rest. Configure HTTPS-only transport via `UseHttpsRedirection`.
- **C / C89 (cc65)**: Isolate external input handling in dedicated modules
  with bounds-checked buffer APIs. Minimise global mutable state. Use
  `const` annotations for read-only data.
- **SQL**: Enforce least-privilege at the schema level (separate read/write
  roles). Use stored procedures or parameterised views as API boundaries.
  Row-level security where the DBMS supports it.
- **Bash / PowerShell**: Treat all positional arguments and environment
  variables as untrusted at script entry. Validate and sanitise before
  passing to subprocesses. Use `--` sentinel to prevent option injection.

**Rationale**: ISO 27002:2022 control A.8.27 requires that organisations
establish, document, maintain, and apply secure architecture and engineering
principles to any information system development. The iSAQB CPSA Foundation
curriculum identifies security (confidentiality, integrity, availability) as
a mandatory quality attribute that must be addressed at the architecture
level, not just at the code level. Principles XII and XIII together form a
complete secure-development approach: XII ensures safe tactical code patterns,
XIII ensures the strategic system structure is defensible. In an environment
of increasing cyber threats, neither layer alone provides sufficient
resilience.

Mandatory security documentation (Principle XIII extensions):
- Every Level-2 project MUST maintain a **Threat Model**
  (`threat-model-template.md`) using the STRIDE methodology. The model MUST
  identify trust boundaries, assess risks per STRIDE category, document
  mitigations, and track residual risks.
- Security-relevant architectural decisions MUST be recorded as **Security
  Architecture Decision Records (S-ADR)** (`adr-template.md`) with context,
  decision, rationale, alternatives considered, consequences, and a
  compliance evidence table mapping to Constitution principles.
- Every Level-2 project MUST maintain an **arc42 Section 8 Security
  Cross-Cutting Concepts** document (`arc42-security-template.md`) covering
  authentication strategy, authorisation model, encryption (in-transit and
  at-rest), input validation, error handling, logging/audit trail, dependency
  management, and deployment security.
- Secure-architecture reviews MUST use the matching checklist chapters from
  `docs/secure-development/` as the reusable review and hardening baseline
  when the checklist scope applies. The filled project evidence remains in
  `docs/security/` or the active Spec-Kit artefacts.
- Templates for these documents are located in `.specify/templates/` and
  project-specific instances are maintained in `docs/security/`.
- S-ADRs are stored as individual files in `docs/security/adr/`.

### XIV. Secure Development Standards & Applicability Matrix

The following standards matrix defines which secure-development and
software-architecture standards are mandatory, recommended, or dependent on
the project type. Every Level-2 feature, plan, task list, review, and release
MUST use this matrix to determine which standards apply.

The generic secure-development guide in `docs/secure-development/` is the
reusable training, review, and hardening baseline for Level-2 work. Spec-Kit
runs MUST consider the relevant guideline, individual checklist, and compendium
items as review context. The guide does not replace project-specific evidence
in `docs/security/`; it defines the shared assessment logic, checklist context,
and `N/A` rationale expectations.

| Standard / guide | Priority | Applies when | Minimum expectation |
|---|---|---|---|
| NIST SSDF (SP 800-218) | MUST | All Level-2 projects | Secure SDLC work covers prepare, protect, produce, and respond practices |
| CWE Top 25 | MUST | All Level-2 projects | Relevant weaknesses are checked during design, implementation, review, and remediation |
| OWASP ASVS | MUST | Web, API, HTTP, or authentication-bearing services | Select and document an ASVS level and verification scope |
| SBOM | MUST | Release-capable or distributable artefacts | Generate machine-readable component inventory per release |
| AI-SBOM / G7 SBOM for AI Minimum Elements | Project-type-dependent | AI models, AI services, training or embedding datasets, inference infrastructure, or AI runtime components are part of the released or operated system | Assess AI-SBOM applicability; when applicable, record the seven G7/BSI clusters: metadata, system-level properties, models, datasets, infrastructure, security properties, and key performance indicators |
| VEX | MUST | Known vulnerabilities in shipped or evaluated components | Record whether the project is affected, not affected, mitigated, or under investigation |
| SLSA | SHOULD | CI/CD-built or published artefacts | Target build provenance and integrity controls; at least L1 where feasible |
| OWASP SAMM | SHOULD | Long-lived Level-1 and Level-2 workspaces/projects | Periodic self-assessment with prioritized improvement actions |
| CAPEC | SHOULD | Threat modeling of material attack paths | Reference relevant attack patterns for high-risk flows and abuse cases |
| NIST Zero Trust (SP 800-207) | Project-type-dependent | Distributed, service-based, cloud, remote-managed, or multi-device systems | Explicit applicability decision with controls or justified N/A |
| OWASP Cheat Sheet Series / Proactive Controls | SHOULD | All developer-facing projects | Use as day-to-day implementation guidance below the constitution |
| OpenSSF Scorecard | Project-type-dependent | Public OSS repositories or high-impact external dependencies | Review repository/dependency security posture before adoption or release |

Mandatory rules:
- Every Level-2 feature specification, plan, task list, PR, and release note
  MUST identify the applicable entries from this matrix and mark all other
  ambiguous entries as `N/A` with a short justification. Silent omission is
  not allowed.
- `NIST SSDF` and `CWE Top 25` are never `N/A` for Level-2 work.
- Where a standard applies, the implementation evidence MUST be reflected in
  the relevant artefacts: `spec.md`, `plan.md`, `tasks.md`, `docs/security/`,
  S-ADRs, release assets, or CI/CD configuration as appropriate.
- The default evidence location for Level-2 projects is `docs/security/` using
  the canonical filenames and templates defined in `.specify/templates/`.
  A repository MAY use an equivalent governance location only when
  `docs/security/` would be structurally inappropriate; in that case the
  alternative location MUST be explicitly linked from `docs/security/README.md`
  or equivalent repository-local index documentation.
- Level-1 workspaces SHOULD also prefer `docs/security/` for security-governance
  evidence. If a workspace uses another governance document or directory, the
  chosen location MUST be stated in its local security index.

**Rationale**: Secure-development standards are often partially remembered and
selectively applied. A binding applicability matrix keeps teams, agents, and
future templates aligned on what is always required, what is recommended, and
what depends on project shape rather than personal preference.

### XV. Secure SDLC & Verification Standards

Level-2 projects MUST integrate modern secure-development and verification
standards into the full software lifecycle, not only into final code review.

Mandatory rules:
- All Level-2 projects MUST align their secure-development lifecycle with
  `NIST SP 800-218` (Secure Software Development Framework, SSDF). Security
  work MUST cover preparation, source/build protection, secure production of
  software, and vulnerability response/improvement.
- All Level-2 projects MUST use the current `CWE Top 25` as a root-cause and
  prioritization lens for architecture, implementation, review checklists, and
  remediation planning. When a relevant Top-25 weakness applies, the chosen
  mitigations SHOULD be named in the checklist, threat model, ADR, or PR.
- Web, API, HTTP, and authentication-bearing services MUST select an `OWASP
  ASVS` verification level:
  - `ASVS Level 1` for simple or internal web applications with limited risk.
  - `ASVS Level 2` for authenticated, multi-user, privileged, internet-facing,
    or data-bearing services.
  - `ASVS Level 3` only when the project has explicit high-assurance,
    high-impact, or regulatory security requirements.
- Web/API projects MUST record the selected ASVS level and verification scope
  in `docs/security/` (for example as an ASVS verification matrix or
  equivalent repository-local format).
- Web/API projects MUST maintain an ASVS evidence document using
  `asvs-verification-template.md` or an equivalent repository-local format that
  captures scope, selected level, covered controls, gaps, and follow-up work.
- `OWASP Cheat Sheet Series` and `OWASP Proactive Controls` SHOULD be used as
  day-to-day implementation guidance wherever language/framework standards do
  not already provide stricter or more specific rules.

**Rationale**: SSDF provides the process frame, CWE Top 25 provides defect
prioritization, ASVS provides application verification depth, and OWASP cheat
sheets provide tactical implementation help. Together they reduce the gap
between abstract policy and day-to-day engineering decisions.

### XVI. Supply-Chain Transparency & Build Integrity

Secure development MUST include transparency about what is shipped and how it
was produced.

Mandatory rules:
- Every release-capable or distributable project at ALL workspace levels
  (Level-0, Level-1, Level-2) MUST generate a machine-readable `SBOM` for
  each released artefact set. SBOM generation is mandatory regardless of
  whether the SBOM is published externally. The SBOM MAY be stored as a
  release asset and/or in `docs/security/`. This reflects the forthcoming
  requirements of the EU Cyber Resilience Act (CRA) and established industry
  best practice.
- Projects that include AI models, AI services, training or embedding
  datasets, inference infrastructure, or AI runtime components in a released
  artefact or operated system MUST assess whether an `AI-SBOM` is applicable.
  When applicable, the supply-chain evidence MUST at minimum cover the seven
  G7/BSI AI-SBOM clusters: metadata, system-level properties, models, datasets,
  infrastructure, security properties, and key performance indicators. The
  evidence MAY remain internal unless release, customer, regulatory, or sector
  requirements demand publication.
- AI tools used only for development assistance (for example code generation,
  documentation, review, testing, or local agent workflows) do not by
  themselves require a product `AI-SBOM`. In that case, record `AI-SBOM` as
  `N/A` with a short toolchain rationale when supply-chain evidence is being
  maintained. If no AI component is part of the released or operated system,
  record `N/A` with a short rationale rather than omitting the decision.
- When a released or evaluated component has a known vulnerability that is
  relevant to consumers or reviewers, the project MUST publish or record a
  `VEX`-style status statement indicating whether the product is affected,
  not affected, mitigated, or still under investigation.
- Projects with CI/CD-built or published artefacts SHOULD target `SLSA`
  controls for build integrity and provenance. At minimum, scripted/automated
  builds and provenance evidence SHOULD exist where tooling makes this
  practical; publicly consumed artefacts SHOULD aim for `SLSA L2` or better
  over time.
- Public OSS repositories and the adoption of high-impact external
  dependencies SHOULD consider `OpenSSF Scorecard` findings (or an equivalent
  source of repository security posture evidence) before release or adoption.
- Dependency tracking SHOULD use automated tooling in preference to manual
  static documentation. Preferred approaches:
  - **Automated update PRs**: Renovatebot or Dependabot SHOULD be configured
    to open PRs automatically for outdated or vulnerable dependencies. This is
    established best practice for all projects regardless of level.
  - **Continuous SBOM/CVE tracking**: Tools such as Dependency Track (which
    accepts SBOM artefacts from CI pipelines and continuously monitors CVE
    status and license compliance) SHOULD be preferred over periodic manual
    audits wherever the project's hosting infrastructure supports it.
  - Static dependency audit documents (`dependency-audit-template.md`) serve
    as supplementary evidence for release decisions, exceptions, and risk
    acceptance — not as a replacement for automated tooling.
- Dependency, SBOM, VEX, provenance, and Scorecard evidence MUST feed into the
  repository's dependency audit and release review process.
- Release-capable projects MUST maintain a supply-chain evidence document using
  `supply-chain-evidence-template.md` or an equivalent repository-local format.
  That document MUST reference the current SBOM, VEX decisions, provenance or
  SLSA status, AI-SBOM applicability where relevant, and any relevant OpenSSF
  Scorecard observations.

**Rationale**: A project can follow secure coding rules and still ship opaque
or tampered artefacts. SBOM, VEX, SLSA, and Scorecard address transparency,
integrity, and supplier trustworthiness across the software supply chain.
The G7/BSI AI-SBOM minimum elements extend that transparency to AI-specific
dependencies such as models, datasets, and inference infrastructure. They are
not a direct legal obligation by themselves, but they are a useful target
architecture for systems that ship or operate AI components.
Automated tooling (Renovatebot/Dependabot, Dependency Track) dramatically
reduces the manual overhead of dependency management and removes the gap
between policy and enforcement that static documentation cannot close.

### XVII. Threat Modeling & Attack Pattern Coverage

Threat modeling MUST describe both what the system values and how it can be
attacked.

Mandatory rules:
- Every Level-2 threat model MUST include an **asset inventory with a CIA
  matrix** (Confidentiality/Integrity/Availability, rated High/Medium/Low/Not
  applicable). The CIA rating determines protection requirements and informs
  STRIDE prioritisation: assets rated High in Confidentiality or Integrity
  MUST be addressed with at least Defense-in-Depth controls (Principle XIII).
- Every Level-2 threat model MUST use `STRIDE` as the base categorization
  scheme, as already required by Principle XIII.
- Threat models SHOULD reference relevant `CAPEC` attack patterns for the
  highest-risk trust boundaries, abuse cases, or externally reachable flows.
  The goal is not exhaustive mapping, but explicit coverage of realistic
  attacker techniques.
- Threat models MUST be updated when authentication, authorization,
  privilege boundaries, deployment topology, externally reachable endpoints,
  sensitive data flows, or third-party integrations materially change.
- Security-relevant mitigations and residual risks identified through STRIDE
  or CAPEC analysis SHOULD be reflected in S-ADRs, checklists, and tasks.
- Threat-model evidence SHOULD capture CAPEC references directly in the threat
  model document, not only in ADRs or tasks, so the attacker-technique mapping
  stays reviewable in one place.

**Rationale**: STRIDE is strong for systematic coverage of threat categories;
CAPEC complements it by adding attacker behavior and attack-pattern language.
Using both helps avoid sterile threat models that classify risks but fail to
anticipate realistic exploitation paths.

### XVIII. Zero Trust, Cloud Autonomy & Security Program Maturity

Secure architecture is not static; it must account for modern distributed
access patterns, cloud autonomy dependencies, and continuous improvement over
time.

Mandatory rules:
- Distributed, service-based, cloud, remote-managed, multi-device, or
  identity-federated systems MUST explicitly evaluate the applicability of
  `NIST SP 800-207` (Zero Trust Architecture). The architecture documentation
  MUST record either the relevant zero-trust controls or a justified `N/A`
  decision.
- Where zero-trust principles apply, systems MUST NOT rely on implicit trust
  based solely on network location. User, workload, and device access SHOULD
  be authenticated and authorized before access to protected resources, and
  policy decisions SHOULD be observable in logging or audit evidence.
- Long-lived Level-1 workspaces and Level-2 projects SHOULD perform periodic
  `OWASP SAMM` self-assessments and maintain a short, prioritized improvement
  backlog or assessment note in `docs/security/` or equivalent governance
  documentation.
- Findings from incidents, audits, dependency reviews, and SAMM assessments
  SHOULD feed back into templates, checklists, security docs, and AI-agent
  guidance files so improvements become structural rather than one-off fixes.
- Systems where Zero Trust applicability is material SHOULD maintain a
  dedicated applicability note using `zero-trust-applicability-template.md` or
  an equivalent repository-local format.
- Cloud-service selection, cloud operation, SaaS/PaaS/IaaS, managed services,
  container/artifact hosting, or provider-dependent deployments MUST explicitly
  evaluate `BSI C3A` (Criteria enabling Cloud Computing Autonomy)
  applicability. The architecture documentation MUST record `Applicable`,
  `N/A`, or `Open` with service-selection evidence, provider-dependency
  review, available audit or assurance evidence, autonomy and lock-in risks,
  and exit or portability concerns where applicable.
- Cloud use limited to generic development infrastructure, such as GitHub or
  GitLab repository hosting without a released or operated cloud runtime, MAY
  be documented as `N/A` with a short toolchain rationale.
- Cloud-service selection, cloud operation, SaaS/PaaS/IaaS, managed services,
  container/artifact hosting, or provider-dependent deployments SHOULD
  explicitly evaluate `BSI C5` assurance relevance. The architecture or
  security documentation SHOULD record `Applicable`, `N/A`, or `Open` with
  C5 report/testat status, assurance scope, shared-responsibility gaps,
  provider and subprocessor dependencies, data location, logging, backup, and
  incident evidence where applicable.
- Cloud use limited to generic development infrastructure MAY be documented as
  `N/A` for C5 with the same short toolchain rationale used for C3A.
- Repositories performing periodic SAMM reviews SHOULD maintain their current
  assessment snapshot and follow-up actions using `samm-assessment-template.md`
  or an equivalent repository-local format.

**Rationale**: Zero Trust addresses the realities of remote access, services,
and cloud deployment; C3A adds transparency for self-determined cloud use and
provider dependency; C5 adds cloud assurance and auditability; SAMM addresses
the maturity of the development program itself. Together they keep security
architecture and security process moving forward instead of freezing at a
one-time baseline.

### XIX. EU Cyber Resilience Act (CRA) & Regulatory Applicability Awareness

Software placed on the EU market is subject to the Cyber Resilience Act
(Regulation (EU) 2024/2847), which establishes mandatory cybersecurity
requirements for products with digital elements. This principle requires
that all workspace projects maintain awareness of CRA applicability and,
where relevant, related regulatory scopes such as NIS2, the EU AI Act, DORA,
or sector-specific/customer obligations.

Mandatory rules:
- All projects MUST record a lightweight regulatory applicability decision
  when release, market placement, customer handover, cloud operation, AI
  runtime/product components, financial-sector ICT dependencies, or regulated
  customers/supply chains are in scope. The default evidence path is
  `docs/security/regulatory-applicability.md` using
  `regulatory-applicability-template.md`.
- Private training, learning, and reference projects MAY record NIS2, CRA,
  EU AI Act, and DORA as `N/A` when no regulated service, regulated customer,
  EU-market product, AI runtime/product component, financial-sector ICT
  dependency, or regulated supply-chain role exists. The `N/A` rationale MUST
  be explicit; silent omission is not allowed.
- All projects MUST assess whether their software qualifies as a "product
  with digital elements" under the CRA (commercial sale, licensing, or
  free distribution for economic purposes within the EU market). Even
  open-source projects distributed for economic benefit may fall in scope.
- CRA-scoped projects MUST generate SBOMs for each released version (see
  Principle XVI — this requirement applies at all levels for this reason).
- CRA-scoped projects MUST implement a documented vulnerability disclosure
  and handling process. Actively exploited vulnerabilities MUST be reported
  to relevant authorities within 24 hours and patched within established
  deadlines per the CRA.
- CRA-scoped projects MUST document their conformity assessment approach
  (self-assessment for most products; third-party assessment for critical
  or important products under Annex III/IV of the CRA).
- Projects with AI runtime components MUST record whether the EU AI Act, CRA,
  or sector-specific rules create additional transparency, supply-chain, or
  security obligations. The G7/BSI AI-SBOM minimum elements do not create
  direct legal obligations by themselves, but AI components delivered,
  embedded, or relied on at runtime SHOULD use them as target architecture.
- All projects SHOULD align security practices with CRA principles
  regardless of formal scope applicability, as the CRA reflects emerging
  industry baseline expectations for secure software development:
  secure-by-design, secure-by-default, vulnerability management, lifecycle
  transparency, and SBOM availability.
- The CRA applicability decision MUST be recorded in `docs/security/` or
  equivalent governance documentation (e.g., as a note in the supply-chain
  evidence document or a dedicated S-ADR).
- NIS2, DORA, EU AI Act, and sector-specific/customer obligations MUST NOT be
  treated as automatically applicable to private learning projects; they are
  scoped through the regulatory applicability record and followed up only when
  the project context makes them relevant.

**Rationale**: The EU Cyber Resilience Act (in force since December 2024,
with compliance deadlines phased through 2027) is the most significant
EU regulatory development in software security since GDPR. It codifies
many existing best practices — SBOM, vulnerability disclosure, secure
development lifecycle, security-by-design — as legal obligations for
software placed on the EU market. AI-SBOM awareness complements that record
for systems that include AI components, especially where the EU AI Act,
CRA, or sector-specific rules already touch transparency and dependency
management. Recording CRA applicability and aligning practices proactively
reduces legal and reputational risk and builds on the security work already
required by Principles XII–XIX.

### XX. General Architecture Governance (iSAQB / arc42)

Software architecture MUST be treated as an explicit, reviewable work product
whenever a change affects structure, interfaces, quality attributes, runtime
behavior, deployment, long-term maintainability, or technical debt. This
general architecture governance is separate from, and complementary to, the
secure-architecture rules in Principle XIII.

Mandatory rules:
- Architecture work SHOULD follow lightweight iSAQB/CPSA-F method discipline
  and arc42-compatible documentation where this improves reviewability.
- Architecturally significant decisions MUST be documented as architecture
  decision records under `docs/architecture/adr/`, unless the feature plan
  records a justified `N/A` decision.
- Architecture goals, system context, building blocks, runtime views,
  deployment constraints, and interface boundaries MUST be documented when
  they materially affect acceptance, maintenance, onboarding, or later change
  decisions.
- Quality attributes MUST be expressed as concrete scenarios with stimulus,
  environment, response, and measurable outcome. Generic claims such as
  "fast", "robust", or "maintainable" are not sufficient on their own.
- Architecture risks, accepted trade-offs, and technical debt MUST be recorded
  with owner, impact, mitigation, and review trigger when they remain after a
  feature is completed.
- The default architecture evidence location is `docs/architecture/`.
  Templates are maintained in `.specify/templates/`:
  `architecture-vision-template.md`, `context-view-template.md`,
  `building-block-view-template.md`, `runtime-view-template.md`,
  `deployment-view-template.md`, `quality-scenarios-template.md`,
  `architecture-decision-template.md`, and
  `architecture-risks-template.md`.
- If a feature affects security-relevant architecture, Principle XIII and the
  security evidence under `docs/security/` MUST also be applied. General
  architecture ADRs and security ADRs MAY cross-reference each other but MUST
  keep their evidence locations explicit.
- Spec-Kit `spec.md`, `plan.md`, and `tasks.md` MUST record whether
  architecture evidence is required. Silent omission is not allowed; `N/A`
  decisions require a short rationale.

**Rationale**: Security architecture alone does not cover all architectural
work. TuiVision and the Level-2 workspace family also need visible reasoning
about module boundaries, runtime behavior, documentation structure, quality
attributes, and accepted technical debt. Lightweight iSAQB/arc42 evidence
keeps these decisions reviewable without forcing heavyweight documentation for
small changes.

<!-- source-reference-policy:begin -->
### XXI. Drei-Achsen-Quellenpolicy / Three-Axis Source Reference Policy

Akzeptierte TuiVision-Anforderungen, Spezifikationen, Public Contracts und
Tests bestimmen die aktuelle Produktsemantik. `magiblot/tvision` MUSS bei
historisch beruehrten Aenderungen zuerst als moderne, nicht normative
Designreferenz am Commit `af3a4295a88502aef39fc7e2b238c7d078d34688`
und Tree `54d17f6848523c81c0225273e05324f6a201095c` geprueft werden. Borland-
Dokumentation und `tv203s/` bestimmen historische Absicht und
Kompatibilitaetsgrenzen; Free Vision und Terminal.GUI sind unabhaengige
Vergleiche, waehrend `TVDEMOS`, `TVFM` und Beispiele Consumer-Evidence sind.

Die Pruefreihenfolge endet mit genau einer Entscheidung:
`AdoptModernization`, `PreserveHistoricalIntent`,
`IntentionalTuiVisionDeviation` oder `N/A`. Quellenrang allein loest keinen
Konflikt. Ein bestehender TuiVision-Vertrag bleibt bis zur genehmigten
Aenderung bindend; Magiblot erzwingt keine C++-Vererbung, Speicherstruktur oder
Quelltextform. Materielle historische Abweichungen brauchen sichtbare
Begruendung.

Externe Checkouts bleiben ausserhalb des verfolgten Repositorys. Quellkopie,
Uebersetzung und Vendorisierung sind ausgeschlossen; gespeichert werden nur
Pin, Tree, gepruefte Pfade, Hashes, eigene Kurzfassungen und Permalinks. Der
Lizenzstatus lautet `MultipartNotRepositoryWideMIT`. Die Policy gilt
`Prospective`; Re-Evaluation erfolgt nur bei geaendertem TuiVision-
Produktvertrag, neuem freigegebenem Magiblot-Pin oder materiell neuer Consumer-
Evidence. Bewegliche Branches sind keine Evidence; ein neuer Pin benoetigt
einen getrennten read-only Provenienz- und Delta-Review.

*Accepted TuiVision contracts define current product semantics. The exact
Magiblot pin is reviewed first for modern design but is not normative. Borland
and `tv203s/` define historical intent. The workflow records one named
disposition, preserves the external no-copy and multipart-license boundary,
and applies prospectively with three closed re-evaluation triggers.*

### TuiVision-Konformitätsprofil / TuiVision conformance profile

Das Profil `requirements/tvision-conformance-profile.json` überführt ausgewählte
Verhaltens-, Komponenten- und API-Verträge des freigegebenen Pins in eigene
TuiVision-Anforderungen. Der externe Quellbestand bleibt als Ganzes nicht normativ.
Geänderte Produktverträge lösen eine Neubewertung bisher akzeptierter Abweichungen
im betroffenen Umfang aus. Begründete C#-Anpassungen bleiben möglich.

The profile imports selected pinned behavior, component, and API contracts as
TuiVision requirements without making all upstream source normative. Changed
product contracts trigger reassessment of earlier deviations in the affected
scope. Justified C# adaptations remain possible.

DE: Terminal.Gui v2.6.0 (Commit `5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118`,
Tree `15570a1bea3ac58f7d97ea0cba977bcca15e29c5`) dient dem technischen Vergleich der
.NET-Plattformanbindung. Treiberwahl und Größenwechsel am Zielhost belegen.
Audit 029 zu v1.9.0 bleibt historisch. Keine Übernahme als Produkt-API oder Laufzeitabhängigkeit.

EN: Use the pinned Terminal.Gui v2.6.0 revision for .NET platform comparison.
Verify driver selection and resize on each target host. Keep audit 029 on v1.9.0
as history. This does not import a product API or a runtime dependency.
<!-- source-reference-policy:end -->

## Level-2 Project Environment Registry / Level-2-Projektumgebungsregister

This registry consolidates the constitution-relevant Level-2 project facts
extracted from the project-local `.specify/memory/constitution.md` files.
Spec-Kit planning and agent-generated work MUST use the matching row as binding
project context.

| Level-2 Project | Runtime / Language | Build & Test Baseline | Docs / A11Y Baseline | Statistics Baseline | Agent Surfaces |
|---|---|---|---|---|---|
| `C64Projects/cc65` | C/C89-oriented host tools, 6502 assembler/runtime libraries, C64 and 8-bit target support | GNU `make`; `make`, `make test`, `make check`, `make checkstyle`, `make -C targettest SYS=c64` | `doc/`, `samples/`, generated `html/`; DE-first/EN-second additions where local scope allows; no color-only meaning | Manual conservative `80` lines/workday; no C# default unless a justified Thorsten-Solo baseline is documented | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, Spec-Kit command/prompt surfaces |
| `CLionProjects/tvision` | C++14 Turbo Vision framework and library preserving Borland-compatible APIs across Unix, Windows, and DOS targets | `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DTV_BUILD_TESTS=ON`; `cmake --build build` builds the library, examples, and GoogleTest run target | Preserve the upstream English README and examples; local governance additions are DE-first/EN-second where scope permits; terminal interactions remain keyboard- and text-usable with no color-only meaning | Manual conservative `80`; a project-specific C++ Thorsten-Solo baseline MUST be documented before acceleration claims | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, Spec-Kit command/prompt surfaces |
| `container-images/absdd-image-sandbox` | Python helper scripts plus Bash/PowerShell automation for a Docker/Podman Compose agent-sandbox image | `podman compose config --no-interpolate`; `podman compose build --pull`; `podman compose up -d`; `uvx pre-commit run --all-files`; SBOM scripts under `scripts/` | README, compliance plan, `docs/security/`, audit-log guidance, SBOM notes, and CLI output remain text-first and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; no C#/.NET default | `AGENTS.md`, `COMPLIANCE-PLAN_RL-SE-001.md`, `.gitlab/` review surfaces, container/security docs, and local hook surfaces |
| `DataGripProjects/InventarDb` | Database/schema artefacts with C#/.NET Framework integration context where documented | Repository-specific DataGrip/database validation plus homogeneity checks after agent-guidance changes | SQL, documentation, generated templates, and reports remain text-first, bilingual where user-facing, and WCAG 2.2 AA-oriented where applicable | Manual conservative `80` lines/workday; C#/.NET integration work uses `125` lines/workday unless justified otherwise | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, Spec-Kit surfaces |
| `RiderProjects/AgentOperationsCockpit` | .NET 10 / C# 14 target for the public Agent Operations Cockpit; currently a requirements and governance scaffold without an approved product solution | Until the product scaffold exists: intake, series, review, receipt, public-readiness, and homogeneity validation; then `dotnet restore/build/test` on the single approved solution | Requirements, Spec-Kit artefacts, and user/developer documentation remain DE-first/EN-second at CEFR B2 and follow WCAG 2.2 AA where applicable | Manual conservative `80`; C#/.NET Thorsten-Solo `125` lines/workday unless the repo documents a justified deviation | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.agents/`, `.claude/`, `.opencode/`, and Spec-Kit surfaces |
| `RiderProjects/InventarWorkerService` | .NET 10 / C# 14 multi-project inventory solution: worker/API, harvester, Terminal UI, shared libraries, SQLite/MongoDB/PostgreSQL | `dotnet restore/build/test` on `InventarWorkerService.sln`; MSTest unit/integration tests; Playwright setup when required | DocFX output and learner-facing docs require text-oriented A11Y review; generated `api/` and `_site/` remain build artefacts | Manual conservative `80`; repo-specific Thorsten-Solo `100` lines/workday unless all agent files change it | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, Spec-Kit surfaces |
| `RiderProjects/TinyCalc` | .NET 10 / C# spreadsheet and Terminal.Gui TUI port; Pascal reference artefacts for behaviour parity | `dotnet restore/build/test MicroCalc.sln`; xUnit suites; non-interactive TUI smoke mode | DocFX changes require text-oriented A11Y smoke review; documentation and didactic comments stay DE-first/EN-second at CEFR B2 | Manual conservative `80`; Thorsten-Solo `125` lines/workday for this Pascal-derived C#/.NET port | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, Spec-Kit surfaces |
| `RiderProjects/Show-CommandTui400` | Concept-stage PowerShell 7 terminal command prompting; macOS/Linux/Windows; managed C#14 (MSL for own code), host .NET10/net10.0, Terminal.Gui2.5.0 explicit dotnet driver, minimum PowerShell7.6.4; native/runtime trust boundaries separate | Until product scaffold exists: secret scan, homogeneity, exact preset-matrix validation, statistics renderer and PowerShell analysis; product build/test commands remain open | DE-first/EN-second product docs, intakes and shared guidance at approximately CEFR B2; explain terms on first use; keyboard, screenreader, Braille/text access and WCAG 2.2 AA where applicable | Conservative `80`; Thorsten-Solo `125` after evidenced C# selection; delivery density is no time/quality measure | Five synchronized agent-guidance files; agy, opencode, claude, copilot, codex; canonical fifteen-preset profile; no implementation authority from setup |
| `RiderProjects/TinyPl0` | .NET 10 / C# 14 compiler, VM, CLI, and Terminal.Gui IDE for PL/0 | `dotnet restore/build/test`; coverage collection; `scripts/update-golden-code.sh` for intentional compiler-output changes | Learner-facing compiler docs, examples, generated API docs, and IDE flows follow DE-first/EN-second and WCAG 2.2 AA-oriented review | Manual conservative `80`; C#/.NET Thorsten-Solo `125` unless all agent files justify a deviation | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.codex` prompt/rule surfaces, Spec-Kit surfaces; `.codex` credentials/logs/history/SQLite state are forbidden |
| `RiderProjects/TuiVision` | .NET 11 / C# 15 tvision-aligned terminal UI framework; C# host adapters with encapsulated native OS calls; macOS-first, native Windows and WSL2/Ubuntu secondary | `dotnet restore/build/test TuiVision.sln`; MSTest suites; Coverlet coverage gates for core assemblies; `dotnet format` where configured | DocFX regeneration requires Playwright + axe and lynx-oriented A11Y smoke review for generated documentation | Manual conservative `80`; C#/.NET Thorsten-Solo `125` unless all agent files justify a deviation | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.github/agents/copilot-instructions.md`, Spec-Kit surfaces |
| `SecureCaseTrackerProjects/SecureCaseTracker-CSharp` | C#/.NET SecureCaseTracker language implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then `dotnet restore/build/test` on the project solution | `docs/security/`, Spec-Kit artefacts, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; C#/.NET Thorsten-Solo `125` unless the repo documents a justified deviation | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureCaseTrackerProjects/SecureCaseTracker-Go` | Go SecureCaseTracker language implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then `go test ./...` and `go vet ./...` | `docs/security/`, Spec-Kit artefacts, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; project-specific Go Thorsten-Solo baseline MUST be documented before acceleration claims | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureCaseTrackerProjects/SecureCaseTracker-Java` | Java SecureCaseTracker language implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then Maven/Gradle build and test commands selected by the repo | `docs/security/`, Spec-Kit artefacts, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; project-specific Java Thorsten-Solo baseline MUST be documented before acceleration claims | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureCaseTrackerProjects/SecureCaseTracker-Python` | Python SecureCaseTracker language implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then `python -m pytest` plus dependency/security audit selected by the repo | `docs/security/`, Spec-Kit artefacts, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; project-specific Python Thorsten-Solo baseline MUST be documented before acceleration claims | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureCaseTrackerProjects/SecureCaseTracker-Rust` | Rust SecureCaseTracker language implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then `cargo fmt --check`, `cargo clippy`, `cargo test`, and dependency audit selected by the repo | `docs/security/`, Spec-Kit artefacts, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; project-specific Rust Thorsten-Solo baseline MUST be documented before acceleration claims | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureCaseTrackerProjects/SecureCaseTracker-Swift` | Swift SecureCaseTracker language implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then `swift build` and `swift test` | `docs/security/`, Spec-Kit artefacts, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; project-specific Swift Thorsten-Solo baseline MUST be documented before acceleration claims | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureOrderDeskProjects/SecureOrderDesk-CSharp` | C#/.NET Secure OrderDesk implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then `dotnet restore/build/test` on the project solution | `docs/security/`, Spec-Kit artefacts, relational-data guidance, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; C#/.NET Thorsten-Solo `125` unless the repo documents a justified deviation | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureOrderDeskProjects/SecureOrderDesk-Go` | Go Secure OrderDesk implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then `go test ./...` and `go vet ./...` | `docs/security/`, Spec-Kit artefacts, relational-data guidance, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; project-specific Go Thorsten-Solo baseline MUST be documented before acceleration claims | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureOrderDeskProjects/SecureOrderDesk-Java` | Java Secure OrderDesk implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then Maven/Gradle build and test commands selected by the repo | `docs/security/`, Spec-Kit artefacts, relational-data guidance, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; project-specific Java Thorsten-Solo baseline MUST be documented before acceleration claims | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureOrderDeskProjects/SecureOrderDesk-Python` | Python Secure OrderDesk implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then `python -m pytest` plus dependency/security audit selected by the repo | `docs/security/`, Spec-Kit artefacts, relational-data guidance, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; project-specific Python Thorsten-Solo baseline MUST be documented before acceleration claims | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureOrderDeskProjects/SecureOrderDesk-Rust` | Rust Secure OrderDesk implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then `cargo fmt --check`, `cargo clippy`, `cargo test`, and dependency audit selected by the repo | `docs/security/`, Spec-Kit artefacts, relational-data guidance, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; project-specific Rust Thorsten-Solo baseline MUST be documented before acceleration claims | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureOrderDeskProjects/SecureOrderDesk-Swift` | Swift Secure OrderDesk implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then `swift build` and `swift test` | `docs/security/`, Spec-Kit artefacts, relational-data guidance, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; project-specific Swift Thorsten-Solo baseline MUST be documented before acceleration claims | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureServiceHarvesterProjects/SecureServiceHarvester-CSharp` | C#/.NET Secure ServiceHarvester implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then `dotnet restore/build/test` on the project solution | `docs/security/`, Spec-Kit artefacts, service/collector guidance, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; C#/.NET Thorsten-Solo `125` unless the repo documents a justified deviation | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureServiceHarvesterProjects/SecureServiceHarvester-Go` | Go Secure ServiceHarvester implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then `go test ./...` and `go vet ./...` | `docs/security/`, Spec-Kit artefacts, service/collector guidance, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; project-specific Go Thorsten-Solo baseline MUST be documented before acceleration claims | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureServiceHarvesterProjects/SecureServiceHarvester-Java` | Java Secure ServiceHarvester implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then Maven/Gradle build and test commands selected by the repo | `docs/security/`, Spec-Kit artefacts, service/collector guidance, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; project-specific Java Thorsten-Solo baseline MUST be documented before acceleration claims | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureServiceHarvesterProjects/SecureServiceHarvester-Python` | Python Secure ServiceHarvester implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then `python -m pytest` plus dependency/security audit selected by the repo | `docs/security/`, Spec-Kit artefacts, service/collector guidance, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; project-specific Python Thorsten-Solo baseline MUST be documented before acceleration claims | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureServiceHarvesterProjects/SecureServiceHarvester-Rust` | Rust Secure ServiceHarvester implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then `cargo fmt --check`, `cargo clippy`, `cargo test`, and dependency audit selected by the repo | `docs/security/`, Spec-Kit artefacts, service/collector guidance, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; project-specific Rust Thorsten-Solo baseline MUST be documented before acceleration claims | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |
| `SecureServiceHarvesterProjects/SecureServiceHarvester-Swift` | Swift Secure ServiceHarvester implementation target; currently Spec-Kit/security documentation scaffold | Until runtime scaffold exists: Spec-Kit/GSDB docs review; then `swift build` and `swift test` | `docs/security/`, Spec-Kit artefacts, service/collector guidance, and user-facing docs remain DE-first/EN-second and WCAG 2.2 AA-oriented where applicable | Manual conservative `80`; project-specific Swift Thorsten-Solo baseline MUST be documented before acceleration claims | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.opencode/command/`, Spec-Kit surfaces |

## Script & Code Conventions

Coding style rules that apply to all scripts in this repository:

- **Bash shebang & safety flags**: `#!/usr/bin/env bash` + `set -euo pipefail`
- **PowerShell header**: `#Requires -Version 7` + `Set-StrictMode -Version Latest`
  \+ `$ErrorActionPreference = 'Stop'`
- **Indentation**: 2 spaces in Bash, 4 spaces in PowerShell
- **Filenames**: kebab-case (e.g., `bootstrap-workspace.sh`)
- **PowerShell parameters**: PascalCase (e.g., `-WorkspaceName`, `-WhatIf`)
- **PowerShell naming**: Use the standard `Verb-Noun` pattern for functions and Cmdlets (e.g., `New-HBWorkspace`, `Set-HBSettings`).
- **Bash variables**: lowercase_underscore (e.g., `repo_name`)
- **Documentation**:
  - Bash scripts MUST have a corresponding man-page in `docs/man/` (section 1).
  - PowerShell scripts MUST include complete comment-based help (`.SYNOPSIS`, `.DESCRIPTION`, etc.).
  - Both MUST be bilingual (DE / EN) or consistent with existing script headers.
- **User-facing messages**: German primary (`Fehler:`, `Verzeichnis nicht gefunden`);
  English is acceptable in code comments
- **Visual output**: box-drawing characters (╔, ║, ╚, ✓, →) for structured console blocks
- **End-of-options sentinel**: Bash scripts that accept positional arguments MUST support `--` to terminate option parsing, allowing names that start with `-` (e.g., `teardown-workspace.sh -- -myworkspace`)

## Commit & Pull Request Standards

- **Commit message format**: Conventional Commits — `chore:`, `docs:`, `feat:`, `fix:`
  followed by a short imperative subject line
- **Co-authored-by trailer**: Every commit MUST include:
  ```
  Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>
  ```
- **PR description MUST include**:
  - Which scripts or docs are affected
  - Manual verification commands run (with `--dry-run` / `-WhatIf` output)
  - Sample console output when user-visible output changes
  - Explicit security risk statement for any change touching hook or scanner logic
- **Lastenheft rename on feature completion**: When a feature's implementation is fully merged, the corresponding `Lastenheft_*.md` MUST be renamed via `bash scripts/rename-lastenheft.sh <LH-file> <branch-name>` (macOS/Linux) or `pwsh scripts/rename-lastenheft.ps1 -File <LH-file> -BranchName <branch-name>` (Windows). This stamps the feature branch name onto the filename and marks the Lastenheft as archived. The rename commit MUST be included in the final tasks.md as the last step of the Polish phase.

## Übernommene Pflichten / Inherited obligations

Die folgenden Abschnitte halten die Dokumentationsregeln des Elternprojekts
und die einschlägigen Pflichten der installierten Erweiterungen im Wortlaut fest.
Für TuiVision gelten die fünf im Projektregister genannten Agentdateien.
Eine Änderung dieser Texte erfordert eine neue Prüfung der Quellenbindung.

The following sections retain the parent documentation rules and applicable
installed requirements. The project registry identifies the five maintained
agent files. Recheck provenance after changes to these rules.

### Dokumentation und Zuständigkeit / Documentation and ownership

Für jede Änderung genau eine Dokumentationsentscheidung festhalten. Zielgruppe,
zuständige Quelle und Prüfnachweis nennen. Generierte Inhalte aus ihrer Quelle
erstellen. Offene Arbeiten mit Verantwortlichen, Frist und Restrisiko festhalten.

Every technical or professional change MUST record exactly one documentation
impact decision: `UpdateRequired`, `NoUpdateRequired`, `GeneratedUpdate`, or
`FollowUp`.

Mandatory rules:
- `UpdateRequired` updates every affected current document in the same change.
- `NoUpdateRequired` records a short, evidence-based rationale.
- `GeneratedUpdate` changes the canonical source and runs the documented
  renderer; generated output is never edited as an independent source.
- `FollowUp` is allowed only when immediate work exceeds the accepted scope.
  It MUST name owner, residual risk, due date, re-evaluation trigger, evidence,
  and the scope boundary. Security, usage, or breaking-change documentation
  additionally requires explicit accepted-risk evidence.
- Level 0 owns shared policy and reusable workflow contracts. Level 1 owns
  workspace-wide composition. Level 2 owns product/runtime truth. Repositories
  MUST preserve these ownership boundaries instead of copying every document
  everywhere.
- Specs, plans, tasks, checklists, pull-request evidence, and affected agent
  guidance MUST carry the same decision. Semantic truth remains a reviewer
  responsibility; deterministic validators prove only structure, paths,
  hashes, markers, and required evidence fields.
- The decision record MUST identify affected audiences and reader paths,
  canonical source and owner, navigation impact, document class, language
  strategy and partner, platform/example proof, distribution class, Home-sync
  need, evidence, and re-evaluation trigger.
- Entry documentation MUST use progressive disclosure: purpose, prerequisites,
  safety boundaries, and one safe next action precede deeper references. Large
  documents MUST use synchronized language partners when one bilingual file
  harms orientation or maintainability.
- Distribution decisions MUST distinguish `homeRuntime`, `sourceOnly`, and
  `machineLocal`. The Home Runtime is a manifest-bound operational selection,
  not the complete home directory or a second Level 0 source.
- The bilingual learner reference is `docs/documentation-governance.md`.

**Rationale**: Documentation becomes unreliable when its maintenance is left
to memory or isolated agent instructions. One explicit decision across policy,
workflow, review, and evidence keeps documentation aligned with repository
reality without demanding unnecessary text changes.

### Barrierefreiheit, Sprache und Zugänglichkeit / a11y-governance

**Bilingual delivery (DE first, EN after)**

- Shared guidance and learner-facing documentation use the order
  `German first, English second`.
- All user-facing headings MUST follow the bilingual format `DE / EN`.
  Tool names and proper nouns are language-neutral exceptions.
- For large normative documents, a synchronised `*.EN.md` companion file
  is acceptable instead of inline bilingual text — both versions must
  stay in sync in the same change.
- Maintain full orthographic correctness for German: keep all umlauts
  (ä, ö, ü, Ä, Ö, Ü) and `ß`. Never substitute ASCII fallbacks
  (`fur` for `für`, `nao` for `não`, `loeschen` for `löschen`).

**Readability target (CEFR-B2)**

- Aim for `CEFR Level B2` readability in user-facing prose: short
  sentences, common vocabulary first, avoid unnecessary jargon.
- Define every domain-specific term on first use.
- Add a short CEFR-B2 explanation in German first and English second
  below every ASCII diagram, table that needs interpretation, or graphic
  that conveys meaning.
- Each project MUST declare the audience and assumed prior knowledge for
  learner-facing material. A project that targets first-time Spec Kit users
  MUST define Spec Kit and workflow-specific terms at first use.
- Dependency, status, decision, and next-action information MUST remain
  understandable as ordered text. Diagrams may support that text, but cannot
  be the only source of meaning.

**Didactic inline-code comments**

- New or changed non-trivial logic MUST be reviewed for didactic
  inline-code-comment value when learning comprehension or maintainability
  is affected.
- Comments explain the `why`, trade-off, boundary condition, historical
  deviation, or proof limit. They do not repeat the obvious `what` of the
  code.
- Normal comment intensity is 1 to 3 lines before a non-trivial block.
  Avoid blanket comment flooding.
- Didactic explanation blocks stay `German first, English second` and
  CEFR-B2 oriented when they are learner-facing.

**Code-block language tagging**

- Every code block MUST carry a language tag (` ```bash `,
  ` ```powershell `, ` ```text ` for ASCII art / dialogues / directory
  trees).
- Bare ` ``` ` without a language tag violates `WCAG 4.1.1` (parsing) and
  is not allowed.

**Agent-file parity**

- Shared accessibility guidance MUST stay aligned across the project's
  declared agent guidance surfaces. Common examples include `AGENTS.md`,
  `CLAUDE.md`, `GEMINI.md`, and `.github/copilot-instructions.md`.
  Document any intentional deviation in the same change.


### Übereinstimmende Agentenregeln / agent-parity-governance

**Maintained agent surfaces**

Each project MUST declare its maintained agent guidance surfaces in the
local constitution or equivalent governance document. Common surfaces
include:

- `AGENTS.md`
- `CLAUDE.md`
- `GEMINI.md`
- `.github/copilot-instructions.md`
- `.cursorrules`
- `.windsurfrules`
- `JUNIE.md`
- other project-specific instruction files

This preset does not require any specific vendor or agent mix. Only
surfaces declared by the project are mandatory for that project.

**Mandatory rules**

- Shared operational rules MUST NOT be updated in only one of the
  maintained agent files.
- Any intentional deviation between surfaces MUST be documented
  explicitly in the same change that introduces it (where it deviates
  and why).
- Shared rules MUST also be propagated to:
  - the relevant project templates under `.specify/templates/`
  - `.specify/memory/constitution.md`
- Runtime guidance text MUST name all maintained agent surfaces — never
  list only one or two.

**Spec-Kit model routing**

Spec-Kit model routing guidance is part of shared agent guidance. It MUST
stay agent-neutral and MUST NOT pin provider-specific model names in
feature artifacts.

- `spec.md`, `plan.md`, `tasks.md`, and individual feature specs MUST NOT
  encode model names as requirements.
- Each agent SHOULD map the routing guidance to its currently available
  models.
- Specification, clarification, planning, task generation, and analysis
  SHOULD use the strongest available frontier reasoning/coding model.
- Complete long-running implementation runs SHOULD use the strongest
  available long-running agent model, unless maximum judgment quality is
  more important than runtime stability.
- Focused review and CI fixes SHOULD use a coding-optimized model.
- Trivial cleanup, formatting, or low-risk mechanical edits MAY use a
  fast small coding model.
- Stable routing roles are `frontier-reasoning`,
  `long-running-implementation`, `coding-review`, `fast-mechanical`, and
  `script-only`. Installed presets MUST declare their command mapping in
  `model-routing.json`; the strongest applicable wrapper role wins.
- A non-parallel autonomous run MUST change models only at a validated phase
  boundary through a new process and SHA-256-bound handoff.
- Explicit local runner profiles MUST fail closed. Missing profile, model,
  reasoning effort, or successful preflight MUST result in `Blocked` without automatic
  fallback.

**Atomic change discipline**

A single pull request or commit that touches shared agent guidance MUST
include all maintained surfaces. Splitting parity changes across multiple
commits is allowed only if the splitting itself is part of an explicit
migration plan recorded in the change.


### Sichere Architektur / architecture-governance

**Architectural security principles**

AI-generated and human-written architecture MUST follow these principles
together — secure code without secure architecture is not sufficient.

- **Trust boundaries**: define explicit boundaries; validate and sanitise
  every input crossing one.
- **Defense in depth**: at least two independent security layers protect
  every critical asset.
- **Least privilege**: every component, service, and process operates with
  the minimum permissions it needs.
- **Fail-safe defaults**: deny by default, grant explicitly; error paths
  fall back into a safe state.
- **Attack surface reduction**: disable or remove unused endpoints,
  services, and debug features before release.
- **Separation of concerns**: implement authentication, authorisation,
  logging, and input validation as cross-cutting concerns rather than
  scattering them ad hoc.
- **Secure configuration**: store secrets in platform-appropriate secret
  stores (Azure Key Vault, AWS Secrets Manager, macOS Keychain, Windows
  Credential Manager). Never in source code or in Git-tracked config.
- **Supply-chain security**: dependencies from verified registries; commit
  lock files; replace known-vulnerable dependencies before release.

**Threat modeling and risk**

- Threat modeling MUST use `STRIDE` (Spoofing, Tampering, Repudiation,
  Information disclosure, Denial of service, Elevation of privilege) as
  the base framework.
- Threats MUST be mapped against the `CIA` triad (Confidentiality,
  Integrity, Availability) impact.
- For the highest-risk attack paths, reference relevant `CAPEC` patterns.
- Each identified threat MUST have an explicit mitigation, an accepted-risk
  rationale, or a deferral with a re-evaluation trigger.

**Architecture documentation**

- Architecturally significant decisions MUST be captured as
  `Security Architecture Decision Records` (S-ADRs) — see `adr-template`.
- Each project SHOULD maintain an `arc42` Section 8 security
  cross-cutting concepts document — see `arc42-security-template`,
  covering authentication, authorisation, encryption in transit and at
  rest, input validation, error handling, logging, dependencies, and
  deployment security.
- Long-lived projects SHOULD record security quality attribute scenarios
  using the `iSAQB CPSA-F` quality scenario method — see
  `security-quality-scenarios-template`.

**Zero Trust and SAMM**

- `Zero Trust` (NIST SP 800-207) applicability MUST be evaluated explicitly
  for distributed, service-based, cloud-near, or remotely managed systems.
- Long-lived projects and workspaces SHOULD use `OWASP SAMM` to inform
  improvement plans across Governance, Design, Implementation,
  Verification, and Operations.

**Cloud autonomy and digital sovereignty**

- `BSI C3A` (Criteria enabling Cloud Computing Autonomy) applicability MUST
  be evaluated explicitly when a project selects, operates, or materially
  depends on cloud services, including SaaS, PaaS, IaaS, managed services,
  container registries, artifact hosting, or provider-dependent deployments.
- C3A is a guiding transparency framework for self-determined cloud use,
  not a direct legal obligation by itself. Record the decision as
  `Applicable`, `N/A`, or `Open` using
  `cloud-autonomy-applicability-template`.
- When applicable, architecture evidence MUST identify cloud-service
  selection rationale, provider dependencies, available audit or assurance
  evidence, autonomy and lock-in risks, exit or portability concerns, and
  links to related S-ADRs, Zero Trust notes, or C5/C3A evidence.
- Cloud use limited to generic development infrastructure (for example
  GitHub/GitLab hosting without released or operated cloud runtime) MAY be
  documented as `N/A` with a short toolchain rationale.


### Plattformübergreifende Werkzeuge / cross-platform-governance

**Mandate**

Every script-shaped tool MUST work natively on macOS, Linux, and
Windows. Bash-only or PowerShell-only tooling creates a second-class
experience that silently excludes contributors and operators.

**Required pairing**

Each critical script MUST exist in two variants:

- Bash 3.x+ as `*.sh` for macOS and Linux (target `bash` so that
  default macOS Bash 3.2 still works unless a higher version is
  documented)
- PowerShell Core 7+ as `*.ps1` for Windows (and as a portable
  alternative on macOS/Linux)

Both variants MUST provide identical functionality and produce
equivalent output.

**Definition of done**

A script is not complete until all of the following are in place — and
all artefacts MUST be committed in the same change:

1. Both variants exist and pass manual verification on at least one
   target OS each.
2. A corresponding Unix man-page is provided for the Bash variant
   (default location `docs/man/<name>.1`).
3. Complete bilingual (DE first, EN second) comment-based help is
   provided for the PowerShell variant
   (`<#  .SYNOPSIS … #>` block).
4. The PowerShell script is also exposed as a Cmdlet (Advanced
   Function) using the `Verb-Noun` naming convention with an approved
   PowerShell verb (e.g. `New-HBWorkspace`, not
   `Create-HBWorkspace`).
5. Help switches `-h` / `--help` (Bash) and `-Help` / `Get-Help`
   (PowerShell) point to the man-page or internal help.

**Implementation discipline**

- Bash scripts SHOULD use `set -euo pipefail` (or document a
  justification).
- Bash scripts MUST quote all variable expansions (`"$var"`,
  `"${arr[@]}"`) and avoid `eval` on untrusted input.
- Bash scripts MUST NOT depend on Bash 4+ features unless the project
  documents Bash 4 as a hard requirement (default macOS Bash is 3.2).
- PowerShell scripts MUST set `Set-StrictMode -Version Latest`.
- PowerShell subprocess calls SHOULD use `-NoProfile` to avoid loading
  user profiles that interfere with non-interactive runs.
- File paths SHOULD use forward slashes where possible; PowerShell
  scripts MUST handle the empty-string `$env:HOME` on Windows
  explicitly (use `if ($env:HOME) { $env:HOME } else { $env:USERPROFILE }`).
- Both variants MUST behave identically in dry-run mode (`--dry-run`
  for Bash, `-WhatIf` for PowerShell).


### Architekturentscheidungen / isaqb-architecture-governance

**Mandate**

Software architecture MUST be treated as an explicit design artefact when
changes affect structure, interfaces, quality attributes, runtime
behavior, deployment, or long-term maintainability. Implementation work
without visible architecture reasoning creates hidden coupling and
unreviewed technical debt.

**General Architecture Principles**

- Architecture work SHOULD follow iSAQB/CPSA-F method discipline and use
  lightweight arc42-compatible documentation where useful.
- Architecturally significant decisions MUST be documented as ADRs.
- Quality attributes MUST be expressed as concrete scenarios, not only as
  generic terms such as "fast", "maintainable", or "scalable".
- System context, building blocks, runtime behavior, and deployment
  constraints MUST be documented when they materially affect the design.
- Architecture risks and technical debt MUST be recorded with owner,
  impact, mitigation, and review trigger.
- Architecture documentation MUST stay proportional: enough to support
  review, maintenance, onboarding, and later change decisions.


### Sichere Entwicklung / security-governance

**Secure code generation**

- AI-generated and human-written code MUST follow the secure-coding best
  practices of the target language and framework.
- AI-generated code MUST avoid known vulnerability classes from the OWASP
  Top 10 and the language-specific subset of `CWE Top 25` relevant to the
  project runtime.
- Apply language-specific secure-coding standards (see
  `secure-coding-language-rules-template`):
  - C / C89: bounds checking, no `gets()`, no unchecked `sprintf()`/`strcpy()`,
    integer overflow guards, CERT C.
  - C# / .NET: parameterised queries, output encoding, anti-forgery tokens,
    policy-based authorisation, secure deserialisation, Microsoft Secure
    Coding Guidelines.
  - Rust: isolate `unsafe`, avoid panic paths from untrusted input, validate
    deserialised data, use reviewed crypto and dependency-audit tooling.
  - Go: set HTTP timeouts, propagate `context`, prevent SSRF, use
    `crypto/rand`, and run `govulncheck` or equivalent.
  - Swift: avoid force unwraps on untrusted data, validate decoded input, use
    Keychain/CryptoKit/platform TLS defaults, and constrain file URLs.
  - Java / Kotlin: validate DTOs, parameterise persistence access, restrict
    deserialisation, enforce framework auth/CSRF/CORS/session settings.
  - Python: validate boundary input, avoid unsafe deserialisation and dynamic
    execution, constrain subprocess/file access, run dependency auditing.
  - TypeScript / JavaScript: validate runtime input, prevent XSS/prototype
    pollution/SSRF, avoid dynamic code execution, audit lock files.
  - SQL: parameterised statements only, least-privilege accounts, no dynamic
    SQL from untrusted input.
  - Bash: quoted variables, no `eval` on untrusted input, `--` end-of-options.
  - PowerShell: `Set-StrictMode -Version Latest`, validated parameters, no
    `Invoke-Expression` on untrusted input.
- Cryptographic choices MUST use current algorithms (AES-256, RSA ≥ 3072,
  SHA-256+, Ed25519). Deprecated algorithms (MD5, SHA-1 for signatures, DES,
  RC4) require an explicit risk acknowledgement.
- Error handling MUST NOT expose internal state, stack traces, or connection
  strings to end users.
- Dependencies added by AI-generated code MUST be from actively maintained
  sources with no known critical CVEs at the time of addition.

**Standards applicability**

- Determine which of `NIST SSDF` (SP 800-218), `CWE Top 25`, `OWASP ASVS`,
  `SBOM`, `AI-SBOM`, `VEX`, `SLSA`, `OWASP Cheat Sheet Series`, `OWASP Proactive
  Controls`, and `OpenSSF Scorecard` apply to this project.
- `NIST SSDF` and `CWE Top 25` are never `N/A` for production-bound work.
- Web, API, HTTP, and authentication-bearing services MUST select an
  `OWASP ASVS` verification level (1, 2, or 3) and record it.
- Any `N/A` classification MUST be documented with a short justification.
  Silent omission is not allowed.

**Mandatory security documentation**

- Every project subject to this preset MUST maintain:
  - a Security Checklist (`security-checklist-template`),
  - a Dependency Audit (`dependency-audit-template`),
  - and, where applicable, an MSL applicability record
    (`msl-applicability-template`).
- Web/API projects MUST additionally maintain an ASVS verification document
  (`asvs-verification-template`).
- Release-capable or distributable projects MUST maintain a Supply-Chain
  Evidence document (`supply-chain-evidence-template`) covering SBOM, AI-SBOM
  applicability where relevant, VEX, SLSA, and where applicable OpenSSF
  Scorecard observations.
- Default evidence location: `docs/security/`.

**Supply-chain transparency**

- Every release-capable or distributable project MUST generate a
  machine-readable `SBOM` for each released artefact set, regardless of
  whether the SBOM is published externally.
- Projects that include AI models, AI services, training or embedding
  datasets, inference infrastructure, or AI runtime components in a released
  artefact or operated system MUST assess whether an `AI-SBOM` is applicable.
  When applicable, the supply-chain evidence MUST cover the seven G7/BSI
  AI-SBOM clusters: metadata, system-level properties, models, datasets,
  infrastructure, security properties, and key performance indicators.
- AI tools used only for development assistance do not by themselves require a
  product `AI-SBOM`; record `AI-SBOM` as `N/A` with a short toolchain rationale
  when supply-chain evidence is maintained.
- Where shipped or evaluated components have known vulnerabilities, the
  project MUST record a `VEX`-style status statement (affected, not affected,
  mitigated, under investigation).
- CI/CD-built or published artefacts SHOULD target `SLSA` controls (at least
  L1 where feasible, aiming for L2+ over time).
- Public OSS repositories and high-impact external dependencies SHOULD
  consider `OpenSSF Scorecard` findings.
- Dependency tracking SHOULD prefer automated tooling (Renovatebot/Dependabot
  for update PRs, Dependency Track for continuous SBOM/CVE monitoring) over
  manual static documentation.

**EU Cyber Resilience Act (CRA) awareness**

- Every project MUST assess whether its software qualifies as a "product with
  digital elements" under the EU Cyber Resilience Act (Regulation (EU)
  2024/2847).
- CRA-scoped projects MUST record:
  - the applicability decision and conformity assessment approach
    (normal products, Annex III class I/II and Annex IV require distinct
    routes under Article 32; class I is not always third-party assessment),
  - SBOM availability per released version,
  - a documented vulnerability disclosure and handling process with the
    24-hour reporting expectation for actively exploited vulnerabilities,
  - alignment with secure-by-design and secure-by-default principles.
- All projects SHOULD align practices with CRA principles regardless of
  formal scope, because the CRA reflects emerging baseline expectations.
- Projects with AI runtime components SHOULD record whether the EU AI Act,
  CRA, or sector-specific rules create additional transparency, supply-chain,
  or security obligations. The G7/BSI AI-SBOM minimum elements do not create
  direct legal obligations by themselves, but SHOULD be used as target
  architecture for systems that ship or operate AI components.
- The CRA applicability decision MUST be recorded in `docs/security/`
  (default: `cra-applicability-template`) or equivalent governance
  documentation, including for `N/A` decisions.


## Governance

This constitution supersedes all other practices documented in `AGENTS.md`,
`CLAUDE.md`, `GEMINI.md`, and `.github/copilot-instructions.md` where they
conflict. Those files provide runtime guidance for AI agents; this constitution
defines non-negotiable structural rules.

**Amendment procedure**:
1. Propose the change in a PR; describe the principle being added, changed, or removed.
2. Update `LAST_AMENDED_DATE` to the PR merge date.
3. Increment `CONSTITUTION_VERSION` following semantic versioning:
   - MAJOR: backward-incompatible principle removal or redefinition
   - MINOR: new principle or section added / materially expanded guidance
   - PATCH: clarifications, wording fixes, non-semantic refinements
4. Propagate any principle changes to dependent templates
   (`.specify/templates/plan-template.md`, `spec-template.md`, `tasks-template.md`,
   relevant `scripts/templates/*`, and `.specify/memory/constitution.md`)
   and AI agent guidance files, committing all changes atomically.
5. All PRs and AI-assisted sessions MUST verify compliance with the current
   version of this constitution before committing code or scripts.

**Version policy**: Constitution version is independent of any software release
version. It tracks the governance document's own evolution.

**Compliance review**: Any change to `scripts/hooks/pre-push` or
`scripts/scan-agent-secrets.*` MUST explicitly state in the PR which security
rule (Principle I) it affects and include scanner output confirming no regressions.
Any expansion of the surgical subdirectory exception (Principle I) MUST include
a security justification confirming no credentials are present in the newly
allowed path.

**Spec Kit preset governance**: The standard governance preset set for this
workspace family consists of:

| Preset | Version | Priority | Scope |
|---|---:|---:|---|
| `constitution-governance` | `v0.2.2` | `5` | constitution creation, review and updates with trusted parent provenance |
| `security-governance` | `v0.7.7` | `10` | secure development, MSL, language-specific secure coding, SSDF, ASVS, SBOM/VEX/SLSA, AI-SBOM, CRA/regulatory applicability |
| `secure-development-assurance-governance` | `v0.1.13` | `15` | source-bound security evidence and review gates |
| `architecture-governance` | `v0.6.8` | `20` | secure architecture, STRIDE/CAPEC, Zero Trust, SAMM, S-ADR, BSI C3A cloud autonomy, BSI C5 cloud assurance |
| `isaqb-architecture-governance` | `v0.2.7` | `30` | general iSAQB/arc42 architecture governance |
| `a11y-governance` | `v0.4.10` | `40` | WCAG 2.2 AA, bilingual DE/EN, CEFR B2, inclusive artefacts, didactic inline-code-comment review |
| `cross-platform-governance` | `v0.2.9` | `50` | Bash/PowerShell parity, macOS/Linux/Windows script governance |
| `agent-parity-governance` | `v0.6.1` | `60` | synchronized agent guidance, fleet-completion evidence, and agent-neutral Spec-Kit model routing |
| `model-routing-governance` | `v0.3.2` | `61` | local model discovery and role mapping |
| `intake-authoring-governance` | `v0.3.17` | `64` | bounded intake creation and maintenance |
| `intake-review-governance` | `v0.2.12` | `65` | intake review and acceptance gates |
| `intake-sequencing-governance` | `v0.4.1` | `66` | intake ordering and dependencies |
| `autonomous-run-governance` | `v0.7.1` | `70` | permission-bounded delivery plus optional policy-driven intake gate |
| `parallel-autonomous-run-governance` | `v0.5.1` | `80` | isolated bounded campaigns plus optional schema-1.2 campaign intake gate |
| `project-statistics-governance` | `v0.1.8` | `90` | reproducible project statistics |

Architecture v0.6.8 separates C5 Type 1 point-in-time evidence from Type 2
period effectiveness and Unknown. Its C3A v1.0 index retains all 30 groups,
exact selected C/AC IDs and SI interpretation; missing evidence is Open.
It records external assurance, not an audit or certification.

The coordinated Intake validators share the same configuration contract:
Active with an Active member may have no additional Eligible candidate (N/A);
Ready still needs exactly one. Empty Idle requires no targets, roots or
dependencies; DirectoryStrict additionally requires an empty active inventory.
Nested Git checkouts own their index; ordinary duplicates remain blocked.
Historical evidence is preserved; installation grants no execution authority.

`intake-authoring-governance` v0.3.17 at priority `64`,
`intake-review-governance` v0.2.12 at priority `65`, and
`intake-sequencing-governance` v0.4.1 at priority `66` are installed on canonical targets. Model Routing discovers harness capabilities
locally and binds stable roles to an explicitly selected model without
committing machine-specific model names. Unknown or ambiguous mappings fail
closed. Authoring creates exactly one Markdown intake and
one normalized-hash-bound receipt from explicitly named ordered UTF-8 sources.
It asks at most five material questions per pass, protects existing targets,
uses `LocalImplementation` when remote authority is absent, and starts no
downstream command. `ReadyForReview` is authoring evidence, not review
acceptance.

When Intake Review is explicitly activated by project or campaign policy, only
`Ready` and human-approved `ReadyWithAcceptedRisks` pass. Critical/High
findings, unanswered material questions, stale hashes, missing series
relations, or missing worker coverage block. Review and status are read-only;
repair requires explicit target-mutation authority.
Series mode requires request and result schema 1.1. The result binds the
repository-relative request path and its normalized SHA-256; exact target
roles, order, roots, edge references, predecessor coverage, and acyclicity are
validated together. Ambiguous predecessor relations produce
`NeedsClarification` and MUST NOT be guessed.

DE: Level 0 und die kanonischen Level-1/2-Ziele verwenden verbindlich
`constitution-fifteen-governance-presets`. Neue Ziele erben dieses Profil.
Die Klasse `preset` ist ausgenommen. Ältere Profile bleiben für historische
Prüfungen verfügbar. Auf Level 1/2 benötigen Verfassungsbefehle einen
vertrauenswürdigen Level-0-Quellklon.

EN: Level 0 and canonical Level 1/2 targets MUST use
`constitution-fifteen-governance-presets`. New targets inherit this profile.
Exclude the `preset` class. Older profiles remain available for historical
verification. Constitution commands on Levels 1/2 require a trusted
Level 0 source checkout.
Learning-series repositories may author and review intakes, but no learner
Spec-Kit run starts without explicit authorization.

`autonomous-run-governance` is installed as part of the mandatory fifteen-preset
governance matrix. Installation does not authorize an autonomous run.
`LocalImplementation` is its safe default; installation grants no remote write, merge, bypass,
cancellation, secret, or provider-administration authority.
Before an authorized commit, the exact staged candidate MUST pass the delivery-set validator in staged mode with a complete intended-path inventory. Historical whitespace allowances apply only to newly added files whose index bytes match the approved raw SHA-256; every other staged diff error remains blocking.
Its feature-local run state is validated at phase boundaries. A deliberate
`PausedByUser` state requires `speckit.autonomous-resume`; a cooperative stop
grants no process-kill or delivery authority, and interrupted operations must be
revalidated before continuation. After preset or governance drift, resume must
compare current mandatory correctness, security, permission, and
evidence-integrity rules with accepted Plan, Tasks, and checklists. Applicable
missing rules receive only a minimal in-place amendment plus readiness and
Analyze reruns; accepted scope and efficiency-only guidance remain unchanged.
The readable generated-skill heading `Deliver` is not a run-state value;
remote closeout persists only `Publish`, `Review`, or `MergeAndSync`.

`parallel-autonomous-run-governance` is also installed by default, but starting
a campaign remains explicitly delegable work. It grants no worker additional
remote, merge, bypass, cancellation, secret, or provider-administration
authority. Its validated concurrency ceiling is three. Schema `1.2` adds an
optional `intakeReview` gate, while schema `1.1` supports
per-worker runner profiles with agent-neutral model metadata, exact-head and
review-aware provider preflights, resumable partial consolidation, cooperative
stop during consolidation, and manifest-declared idempotent post-merge actions.
Schema `1.0` artifacts remain readable, but their legacy merge form is not
executed without migration to the provider-gated `1.1` contract. Every real
worker repository MUST have enabled `autonomous-run-governance >=0.2.2`.
Preset 7 at priority `70` owns the worker lifecycle, evidence, and authority
contract; Preset 8 at priority `80` owns campaign coordination. A missing,
disabled, or outdated Preset 7 MUST fail preflight before any worker starts.
`requireAutonomousPreset: false` is limited to isolated internal fixtures and
MUST NOT be documented or used as a production campaign mode.

All fifteen governance presets MUST produce or require audit-ready Spec-Kit run evidence for applicable checks. Each relevant checkpoint records applicability as `Applicable`, `N/A`, or `Open` and implementation separately as `Fulfilled`, `Partly Fulfilled`, `Not Fulfilled`, or `Not Assessed`, plus rationale, evidence path, owner, reviewer, residual risk, re-evaluation trigger, and follow-up. `N/A` keeps implementation at `Not Assessed` and always needs a rationale.

The central secure-development baseline is versioned by `docs/secure-development/baseline-manifest.json`. Its twelve individual checklists and 157 stable CL IDs are canonical; the compendium is generated and MUST pass `build-secure-development-docs.*` check mode. Reusable templates are separate from project evidence under `docs/security/secure-development/<date>-<scope>/`. Secure-development teaching starts with the first repository access and coding task and follows the year 1 to year 3 learning path. Registry-based baseline-only propagation MUST NOT modify Lastenhefte, project evidence, or start Spec Kit.

The executable source of truth for preset installation is
`scripts/config/spec-kit-constitution-governance-presets.json`. This constitution mirrors the
same preset IDs, versions, priorities, and scope for governance review. Any
preset version or priority change MUST update the central matrix first, then the
matching compact overview in `README.md`, `.specify/memory/constitution.md`, the
four agent guidance files, `scripts/templates/speckit-workflow-section.md`, and
the matching agent templates under `scripts/templates/` in the same change.
The deprecated compatibility matrix
`scripts/config/spec-kit-autonomous-governance-presets.json` MUST remain
identical to the legacy eight-preset matrix `scripts/config/spec-kit-governance-presets.json` until it is removed in a later
breaking cleanup.

All fifteen presets are published as standalone repositories under
`https://github.com/hindermath/spec-kit-preset-*`. The original six have been
listed in the `github/spec-kit` community preset catalog since 2026-05-04;
`autonomous-run-governance` v0.2.2 was verified there on 2026-07-17.
The fifteen-preset matrix applies to all canonical fleet repositories.
Fleet evidence MUST
cover installation, exact matrix validation, commit, push, and remote
synchronization for every target repository.

Repositories assigned `intake-review-nine-governance-presets` MUST instead
match the explicit nine-preset matrix exactly. Repositories assigned
`intake-authoring-ten-governance-presets` MUST match the explicit ten-preset
matrix with Authoring at `64` and Review at `65`. Repositories assigned
`intake-sequencing-eleven-governance-presets` MUST match the explicit
eleven-preset matrix with Sequencing at `66`. Unknown profile names fail
closed; selecting any profile installs governance but grants no authoring,
review, execution, repair, remote, merge, or learner-run authority.
Repositories assigned `model-routing-twelve-governance-presets` additionally
install Model Routing at `61`. That preset may update only the machine-local,
ignored routing profile after explicit authority; it never commits concrete
provider model names or grants provider, execution, or delivery authority.

Use `install-spec-kit-governance-presets.*` for normal installation so versions
and priorities stay centralized in the matrix. Community catalog and direct
single ZIP installs remain valid for diagnostics or smoke tests. Commit
`.specify/presets/` and all generated agent-command updates when presets are
project policy. Do not commit `.specify/presets/.cache/`. Preset updates MUST be
verified with `specify preset list`, at least one `specify preset info`, and
where relevant `specify preset resolve`.

Die veroeffentlichten `hindermath/spec-kit-preset-*`-Repositories sind die
alleinigen Produktquellen. Entwicklung erfolgt in ihren eigenen Git-Klonen
unter `~/SpecKitPresetProjects/`; Home Baseline verwaltet Profile,
Release-Bezuege und Projektintegrationen. Quellenbereinigung aendert keine
bestehende Preset-Installation. Ueber weitere Verteilung des 13. Presets
entscheidet Thorsten separat; auch Katalogaufnahme erteilt keine Rollout-Rechte.

The published preset repositories are the sole product sources. Develop,
test, and release changes in their own Git working clones under
`~/SpecKitPresetProjects/`. Home Baseline maintains profiles, pinned release
references, and project integrations. Source cleanup preserves all existing
installations. Thorsten decides further distribution of the thirteenth preset
separately; catalog acceptance does not authorise rollout. Preset-rule changes
MUST review whether `constitution.md`, `.specify/memory/constitution.md`,
`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, and
the relevant templates under `scripts/templates/` need matching updates.
Community/catalog coordination is tracked in `github/spec-kit#2362`.

<!-- tuivision-intake-review -->
**TuiVision · Intake Review**

DE: Vor Feature-Erstellung ist mit `intake-review-governance` (Priorität 65)
ein zum aktuellen Hash passendes `Ready` oder ein von einem Menschen
verantwortetes `ReadyWithAcceptedRisks` erforderlich. Review und Status sind
lesend. Reparaturen erfordern einen eigenen Auftrag. Bei Änderungen von Inhalt
oder Regeln vor Wiederaufnahme erneut prüfen. Das optionale Kampagnen-Gate
in Schema 1.2 prüft vor dem ersten Worktree jedes Lastenheft, alle Worker,
den Abhängigkeitsgraphen und die Ausnahmen des Betreibers.

EN: Before feature creation, the current intake must have a
hash-matching `Ready` result or a human-owned `ReadyWithAcceptedRisks` result.
Review and status are read-only. Repair requires explicit mutation authority.
Revalidate on resume after content or governance drift. When enabled, the
schema 1.2 campaign gate checks every distinct intake, all workers, the
dependency graph and operator exceptions before creating any worktree.

**Runtime guidance**: Use `AGENTS.md` / `CLAUDE.md` / `GEMINI.md` /
`.github/copilot-instructions.md` for per-agent operational guidance. This
constitution is the authoritative policy layer above all agent-specific files.

**Version**: 1.21.1 | **Ratified**: 2026-03-31 | **Last Amended**: 2026-12-31

## Level-2 Project Environment Addendum / Level-2-Projektumgebung

- Projekt / Project: TuiVision .NET terminal UI framework and Turbo Vision port.
- Laufzeit und Sprache / Runtime and language: .NET 11 / C# 15, framework libraries under src/, C# host adapters with encapsulated native OS calls, compatibility, controls, serialization, and examples.
- Build und Tests / Build and tests: dotnet restore/build/test; MSTest suites; coverlet coverage gates for core assemblies; dotnet format where configured.
- Doku und A11Y / Docs and A11Y: DocFX regeneration requires Playwright + axe and lynx-oriented A11Y smoke review for generated documentation.
- Statistik / Statistics: manual conservative baseline 80 lines/workday; C#/.NET Thorsten-Solo baseline 125 lines/workday unless all agent files document a justified deviation.
- Agentenflaechen / Agent surfaces: AGENTS.md, CLAUDE.md, GEMINI.md, .github/copilot-instructions.md, .github/agents/copilot-instructions.md, and Spec-Kit surfaces stay synchronized for shared rules.

<!-- statistics-profile-2-governance:begin -->
## Statistikprofil 2 / Statistics Profile 2

Das Repository verwendet Statistikmethodik 2 mit reproduzierbarer JSON-Konfiguration, ASCII-only-Diagrammen, exakten Werten und bilingualer Textalternative. Der generierte Block in `docs/project-statistics.md` bleibt der letzte Top-Level-Abschnitt. Belastbare Phasenslots bleiben stabil; fehlen sie, wird Monatsvolumen gezeigt. Historische Profil-1-Inhalte werden archiviert und nicht umgeschrieben.

*The repository uses Statistics Methodology 2 with reproducible JSON configuration, ASCII-only charts, exact values, and bilingual text alternatives. The generated block in `docs/project-statistics.md` remains the final top-level section. Verified phase slots stay stable; otherwise monthly volume is shown. Historical Profile 1 content is archived and not rewritten.*
<!-- statistics-profile-2-governance:end -->

<!-- BEGIN spec-kit-diagrams-completion -->
## Mermaid und Spec-Kit-Abschlussbericht / Mermaid and Spec Kit completion report

Neue Lastenhefte enthalten bei hilfreichen Abläufen, Zuständen oder Abhängigkeiten
lesbaren Mermaid-Quelltext im Markdown und eine gleichwertige Textalternative.
Bei einfachen Inhalten die Nichtanwendung kurz begründen. Diagramme bilden die
verbindlichen Text-/Manifestquellen ab; Farbe allein trägt keine Bedeutung.
Nach jedem vollständig abgeschlossenen Spec-Kit-Feature-Lauf den vollständigen
Ergebnisbericht im Chat anzeigen und im Feature-Verzeichnis als
`completion-report.md` versionieren. Einzelne Planungs-/Status-/Review-Kommandos
lösen keinen solchen Bericht aus; blockierte oder pausierte Läufe als
Zwischenbericht kennzeichnen. Vorlage: `.specify/templates/completion-report-template.md`;
Regel: `docs/spec-kit-diagrams-and-completion-reports.md`.
Ergebnis, Tests, Dokumentation, Git-gebundene Umfangszahlen, Verlauf und Restpunkte
belegen. Programmlogik von generierter Evidence, Git-Wandzeit von aktiver
Arbeitszeit und bestandene von ausgefallenen Prüfungen unterscheiden. Finale
Merge-/Sync-Evidence im Chat und bestehenden Closeout-Nachweis ergänzen; keine
zusätzlichen Commits allein für selbstreferenzielle Berichts-/Statistikwerte.
Diese Projektregel und lokale Vorlagen bei Spec-Kit-Updates erhalten.

*New intakes use readable Mermaid Markdown and equivalent text alternatives for
useful workflows, states or dependencies; justify omission for simple content.
Diagrams reflect authoritative text/manifests and never rely on color alone.
After each completed feature run, show the full outcome report in chat and
version completion-report.md in the feature directory using the shared template
and rule above. Individual planning/status/review commands do not trigger it;
paused/blocked runs receive interim reports. Evidence outcomes, tests, docs,
Git-bound counts, delivery history and remaining work. Distinguish code from
volume generated as evidence, elapsed from active time, and passed from failed
checks. Add final merge/sync proof in chat and existing closeout evidence, without
commits solely for self-referential counts or IDs. Preserve local rules/templates
across Spec Kit updates.*
<!-- END spec-kit-diagrams-completion -->

<!-- tvision-alignment:begin -->
## Tvision-Angleichung / Tvision alignment

DE: Das TuiVision-Konformitätsprofil unter `requirements/tvision-conformance-profile.json`
überführt ausgewählte Bedien-, Komponenten- und API-Verträge des freigegebenen
tvision-Pins in neue TuiVision-Produktanforderungen. C#-Anpassungen und gezielte
API-/Formatbrüche benötigen Begründung und Migrationshinweise. macOS ist primär;
natives Windows und WSL2/Ubuntu sind sekundäre Kompatibilitätsumgebungen.
Gezielte OS-Aufrufe werden in C#-Plattformadaptern gekapselt; keine native
tvision-Pflichtbibliothek. Der tvdemo-Kern wird vor der breiten Angleichung
abgenommen. Die neue Reihe hat Vorrang, der Evidence-Folgeauftrag bleibt offen.

EN: The TuiVision conformance profile imports selected interaction, component,
and API contracts from the approved tvision pin as new TuiVision requirements.
Justify C# adaptations and targeted API/format breaks and document migration.
macOS is primary; native Windows and WSL2/Ubuntu provide secondary compatibility.
Encapsulate targeted OS calls in C# platform adapters without a required native
tvision library. Accept the tvdemo core before broad alignment. The new series
takes priority while the evidence follow-up remains open.

DE: Historische Serien, Receipts und Nachweise bleiben unverändert. Jede neue
Etappe prüft relevante offene Findings und verwendet TuiVision.sln, die fünf
70-Prozent-Coverage-Gates sowie die anwendbare WCAG-2.2-AA-/DocFX-A11Y-Prüfbasis.
Keine Aktivierung, Implementierung, Statistikmessung oder Remote-Aktion wird
allein durch diese Guidance autorisiert.

EN: Preserve historical series, receipts, and evidence. Each new stage checks
relevant open findings and uses TuiVision.sln, five 70-percent coverage gates,
and applicable WCAG 2.2 AA/DocFX checks. Guidance alone grants no activation,
implementation, statistics measurement, or remote authority.
<!-- tvision-alignment:end -->

<!-- constitution-governance: eyJhZGRlbmRhIjpbeyJmaWxlIjoidGVtcGxhdGVzL2NvbnN0aXR1dGlvbi1hZGRlbmR1bS5tZCIsIm1hbmlmZXN0U2hhMjU2IjoiNmQ5NWUzYTBhNzkzMjIyNjAzMDQwM2QyM2M1YTFlNjFmMjg2NGRjNjZiZjQyZDAzM2E0YTg5MDc1OTRlN2QyZSIsInByZXNldElkIjoiYTExeS1nb3Zlcm5hbmNlIiwic2hhMjU2IjoiNjg1YThkN2NhMzVlNDY1Y2M2YjcxNGNlNDE2NzE2N2ViODI1NGRhYzg4MWU5YTA0OTlkZDM0ZGM5OTEzMTk3NiJ9LHsiZmlsZSI6InRlbXBsYXRlcy9jb25zdGl0dXRpb24tYWRkZW5kdW0ubWQiLCJtYW5pZmVzdFNoYTI1NiI6IjBlOGNhMGEyNGM2MDhkN2IxMTMxZTRlZDVlOGQ3OGU4MDliODJkY2E1YzA5MzliYTBhNTczMGYwMzM4NjRiZGUiLCJwcmVzZXRJZCI6ImFnZW50LXBhcml0eS1nb3Zlcm5hbmNlIiwic2hhMjU2IjoiYjRiMDM3MTRjYWUzZTVmMWIzNzI2YzhlNDA2NmY4NjRmYjhjMGM1MGFmZTcyNTdiZDM3OWRjM2IwZTgyMTBlMSJ9LHsiZmlsZSI6InRlbXBsYXRlcy9jb25zdGl0dXRpb24tYWRkZW5kdW0ubWQiLCJtYW5pZmVzdFNoYTI1NiI6IjViMTM2YWVhZjA4MjYxODU4MjkzOTRmODI5Nzc1MTcwMmI5MDE2NzM0NDNkM2Y5YzY3Y2RkMjQ2NDNlOTNjNjMiLCJwcmVzZXRJZCI6ImFyY2hpdGVjdHVyZS1nb3Zlcm5hbmNlIiwic2hhMjU2IjoiYzllYmJhNzZiMmNjZTE2YmVkZDlkODc1OGNhMmEzOGVkOGEyYzllZDlmNDUyODViNjI4ZWM3Njk3YTk2OTcyZCJ9LHsiZmlsZSI6InRlbXBsYXRlcy9jb25zdGl0dXRpb24tYWRkZW5kdW0ubWQiLCJtYW5pZmVzdFNoYTI1NiI6ImE0OWRhMDQyNWYwOTdhMGQ2Y2VlMTkyYWRkNjM2ZjYwZjgxM2NmZGY1NDFjODJjNjg4ZTU4NTY0YTBjN2U0MTgiLCJwcmVzZXRJZCI6ImF1dG9ub21vdXMtcnVuLWdvdmVybmFuY2UiLCJzaGEyNTYiOiJhYWQwYWMxNzQ3ZmJjN2Q4YWFkZGFhODIyN2U0NTNhMTIwZTQ1YWVkOTEzNDQwMTY0NDA5YjQyNzAxZGM2YWRkIn0seyJmaWxlIjoidGVtcGxhdGVzL2NvbnN0aXR1dGlvbi1hZGRlbmR1bS5tZCIsIm1hbmlmZXN0U2hhMjU2IjoiMGQyZmZlODA1MjI5YmZhMmM0M2VlZmIyMDUzMWM5ZGExOWI5Nzg4NDIxOTVlMTJhOWUyYzY0NWUxMDZiZThlMSIsInByZXNldElkIjoiY3Jvc3MtcGxhdGZvcm0tZ292ZXJuYW5jZSIsInNoYTI1NiI6IjQwM2M0OTQyNzExYmFmZjUzMjE2MTcyMjU4NzBmYjhjYzUzZjZjOGYxM2Y4ZjU1NTQzODI1NTZhOTZkYmMwOTQifSx7ImZpbGUiOiJ0ZW1wbGF0ZXMvY29uc3RpdHV0aW9uLWFkZGVuZHVtLm1kIiwibWFuaWZlc3RTaGEyNTYiOiJhYTQxOTJmMjllYzkwZGY5YzI4OTgzNmU1NDUxNWNkNzc2MDk0ZWVlMmM3NGY3MGMyMWRkNjBmYTQ4MjhiOWYxIiwicHJlc2V0SWQiOiJpc2FxYi1hcmNoaXRlY3R1cmUtZ292ZXJuYW5jZSIsInNoYTI1NiI6ImQ4MjY5N2Y4MTRjNmE5MTc0ODVhMDhiN2MyODVjYjA5N2IwMjQzZWI1ZGNkYmQ3MTY5ZjhkZDI4Mzc2MzllZGYifSx7ImZpbGUiOiJ0ZW1wbGF0ZXMvY29uc3RpdHV0aW9uLWFkZGVuZHVtLm1kIiwibWFuaWZlc3RTaGEyNTYiOiIxNDYwMzlhZDgxMTNiOGQzNDhhY2I0MTk3ZWFkMzgzNDE5ZmQ4ZjJiNGRiMzEwY2NkYzhlYTNlYWI0OTE3MzYyIiwicHJlc2V0SWQiOiJwcm9qZWN0LXN0YXRpc3RpY3MtZ292ZXJuYW5jZSIsInNoYTI1NiI6IjUzZTk1NGQ1ZWVhYWUzMDFmNWM4YmIxMGY0MzY0NmNjNzI2MjUyNGY4NzBmOTMxODVmNjllZjg2YmI4YWQ2ZGYifSx7ImZpbGUiOiJ0ZW1wbGF0ZXMvY29uc3RpdHV0aW9uLWFkZGVuZHVtLm1kIiwibWFuaWZlc3RTaGEyNTYiOiJlYmExZTQ4NTM5ZmYzY2JlMWQwNzEwYmQ3ZGIxZmRiMTdkMjljMThjZTYzZTc3ZWRiMGMyNmQ1NTZlYTVlMmFhIiwicHJlc2V0SWQiOiJzZWN1cml0eS1nb3Zlcm5hbmNlIiwic2hhMjU2IjoiOWY3ZTlmMzZkZGI0MzZlOGQzMWY5ZTdkMzAyYTA5MzJlMjFiZWVjNDkwNGI4MmEyZjViNDY5M2ZjN2Y2OTg3MiJ9XSwiY29udGV4dFNoYTI1NiI6IjEyOTAyODc5ZjZiYzFjYWFkYTMzMTY0NTgxNzFjOGJkNGE4NWUxNTUyYTFiYmQ0ODhmMjI0NTJkNDhjN2JiYmQiLCJsZXZlbCI6MiwicGFyZW50Ijp7ImNvbW1pdCI6ImVhNzZhMDhhYmJjNDk4MTJmMWE4MGU3MDQzOTYxMDkwNmRkNmNiMDciLCJzaGEyNTYiOiJjN2Q0ZGMzNWJkY2M2NWMzNTM4NzU3MzNkY2M2NmJjZmJlNzBkNDY2YWIxYjc0MGY5YjE1NjEwNGU2ZDIyYzQzIn0sInByb2plY3ROYW1lIjoiVHVpVmlzaW9uIiwicmVnaXN0cmF0aW9uIjp7ImNhbm9uaWNhbExldmVsMFJvb3QiOiIvVXNlcnMvdGhvcnN0ZW5oaW5kZXJtYW5uL2hvbWUtYmFzZWxpbmUtc291cmNlIiwiY2Fub25pY2FsUmVwb3NpdG9yeSI6Ii9Vc2Vycy90aG9yc3RlbmhpbmRlcm1hbm4vUmlkZXJQcm9qZWN0cy9UdWlWaXNpb24iLCJsZXZlbDBJZGVudGl0eSI6WzE2Nzc3MjMyLDE0NjE1NDhdLCJwYXJlbnRJZGVudGl0eSI6WzE2Nzc3MjMyLDEyOTM5OTNdLCJwYXJlbnRSb3dTaGEyNTYiOiIzM2NmODNhOTJiOTdlZTgwY2UwNjZhMzUyMGZjMjE3NTQ3ODNkODU5NzYyZjg4Njg5MjRjY2I5MDYxMjA4ZDBhIiwicmVnaXN0ZXJlZFJvd1NoYTI1NiI6IjE4OGUxN2ZlODk0YjdiMjI2NWJmYjEyZTRmZmM0M2YwMTg2MzlkYTYxZjVlODFiOGZlZGIwNWQwN2ZkN2ExYTkiLCJyZWdpc3RyeUNvbW1pdCI6IjhmOWRlNjI4ZTJjOWE5N2Q4N2U1NWU3YzAwNjcyOGYwY2FhZjZjNjgiLCJyZWdpc3RyeVBhdGgiOiIvVXNlcnMvdGhvcnN0ZW5oaW5kZXJtYW5uL2hvbWUtYmFzZWxpbmUtc291cmNlL3NjcmlwdHMvY29uZmlnL2FnZW50aWMtd29ya3NwYWNlLWZsZWV0Lmpzb24iLCJyZWdpc3RyeVNoYTI1NiI6IjcxNzRjMWM5ODNjZWU1NGJmMGQ3OWRiOTgyZTU3OWNlM2YwMWRiYTc3NGI4YmMxYmJlMmMxYWVmZjM3MmNiNGYiLCJyZXBvc2l0b3J5SWQiOiJ0dWktdmlzaW9uIiwidmFsaWRhdGVkT3JpZ2luIjoiaHR0cHM6Ly9naXRodWIuY29tL2hpbmRlcm1hdGgvVHVpVmlzaW9uLmdpdCIsInZhbGlkYXRlZFBhcmVudE9yaWdpbiI6Imh0dHBzOi8vZ2l0aHViLmNvbS9oaW5kZXJtYXRoL3JpZGVyLWJhc2VsaW5lLmdpdCIsInZhbGlkYXRlZFVwc3RyZWFtIjpudWxsLCJ3b3Jrc3BhY2VJZGVudGl0eSI6WzE2Nzc3MjMyLDc5MTcyN10sIndvcmtzcGFjZVJvb3QiOiIvVXNlcnMvdGhvcnN0ZW5oaW5kZXJtYW5uIn0sInJlcG9zaXRvcnlNb2RlIjoiTWFuYWdlZEhpZXJhcmNoeSIsInNjaGVtYVZlcnNpb24iOiIxLjAifQ -->
