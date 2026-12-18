#!/usr/bin/env bash
# Wartet Workspace/Toolchain und führt Stage B sicher aus. / Maintains the workspace/toolchain and safely runs Stage B.
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
SOURCE_ROOT="$(cd -- "${SCRIPT_DIR}/.." && pwd -P)"
HOME_DIR="${HOME}"
ORIGINAL_ARGS=("$@")
ARGUMENT_COUNT=$#
REGISTRY=""
PRESET_PROFILE_CATALOG="${SOURCE_ROOT}/scripts/config/spec-kit-preset-profiles.json"
FLEET_ENGINE="${SOURCE_ROOT}/scripts/lib/agentic_workspace_fleet.py"
FLEET_MANIFEST="${SOURCE_ROOT}/scripts/config/agentic-workspace-fleet.json"
LOCAL_APPROVAL_CONTRACT=""
STORAGE_MAINTAINER="${SOURCE_ROOT}/scripts/maintain-workspace-storage.sh"
STORAGE_POLICY="${SOURCE_ROOT}/scripts/config/workspace-storage-maintenance.json"

CHECK_ONLY=0
DRY_RUN=0
CI_GATE=0
STAGE_B_ACTION=""
SCRIPTS_ONLY=0
REPAIR_DRIFT=0
INCLUDE_OPTIONAL=0
ALLOW_ADMIN_PROMPTS=0
CLEANUP_PROFILE="safe"
CLEANUP_PROFILE_EXPLICIT=0
CONFIRM_DEEP_CLEANUP=0
UI_MODE="auto"
UI_SELECTOR_COUNT=0
MAINTENANCE_OPTION_SEEN=0
EVENT_STREAM=""
REQUESTED_RUN_ID=""
EVENT_SEQUENCE=0
STARTED_EVENT_PHASES=" "
TUI_CONTRACT_VERSION="1"
FINDINGS=0
REPAIR_APPLIED=0
PREVIEW_DRIFT=0
OPERATIONAL_FAILURE=0
NON_BLOCKING_WARNINGS=0
LOCK_DIR=""
LOG_FILE=""
REPORT_FILE=""
TOOLCHAIN_RESULT_FILE=""
STORAGE_RESULT_FILE=""
STORAGE_PREVIEW_RESULT_FILE=""
MODEL_ROUTING_RESULT_FILE=""
RUN_ID=""
CURRENT_STAGE="startup"
FINALIZED=0
PRESET_WORKTREE_REPO=""
PRESET_WORKTREE_PATH=""
PRESET_WORKTREE_ROOT=""
PRESET_WORKTREE_LEASE=""
PRESET_VALIDATION_TARGET=""
PRESET_VALIDATION_ISOLATED=0
LEASE_RECOVERY_READY=1

usage() {
  cat <<'USAGE'
Verwendung / Usage: maintain-agentic-workspace.sh [OPTIONEN]

Ohne Optionen startet an einem interaktiven Terminal die TUI mit Vorschau als
Standard. Umgeleitete Aufrufe behalten den bisherigen Headless-Ablauf. Vor
jeder Mutation schliesst die Remote-Freshness-Barriere alle Fetch-Versuche ab.

Without options, an interactive terminal starts the TUI with dry-run selected.
Redirected invocations preserve the existing headless flow. The Remote
Freshness Barrier completes every fetch attempt before any mutation.

  --tui              Erweiterte TUI starten; bei fehlender Fähigkeit linear
                     Start enhanced TUI; fall back to the plain assistant
  --plain-ui         Lineare, textorientierte Auswahl starten
                     Start the line-oriented text assistant
  --no-tui           Wartungs-Engine ohne interaktive Oberfläche starten
                     Start the maintenance engine without an interactive UI
  --check-only       Nur pruefen und fetchen; keine Pulls oder Paketupdates
                     Check and fetch only; no pulls or package updates
  --dry-run          Schreibende Schritte als Vorschau ausgeben
                     Preview mutating steps
  --ci-gate          Lokalen, profilgebundenen CI-Gate ausführen
                     Run the local profile-bound CI gate
  --stage-b-action ACTION
                     Stage-B Preflight, Validate, Deliver, Resume oder Verify
                     Stage-B preflight, validation, delivery, resume, or verify
                     Vorschau zeigt den vollstaendigen Live-Plan ohne Writes;
                     preview prints the complete live plan with zero writes
                     Preflight ohne Vorschau publiziert nur lokalen Plan/State;
                     without preview publishes local plan/state only (Pending)
  --scripts-only     Nur Repositories, Home-Sync, Registry und Propagation
                     Repositories, home sync, registry, and propagation only
  --repair-drift     Wartungspaket-Drift lokal reparieren; nie committen/pushen
                     Repair maintenance-package drift locally; never commit/push
  --include-optional Auch optionale Maschinenpakete installieren
                     Install optional machine packages too
  --cleanup-profile safe|deep|none
                     Storage-Bereinigung; Standard safe, scripts-only none
                     Storage cleanup; default safe, scripts-only none
  --confirm-deep-cleanup
                     Deep-Bereinigung fuer einen echten Lauf bestaetigen
                     Confirm deep cleanup for an update run
  --allow-admin-prompts
                     Administratorabfragen nur fuer diesen Lauf erlauben
                     Allow administrator prompts for this run only
  --manifest PFAD    Alternatives Desired-State-Manifest
                     Alternative desired-state manifest
  --local-approval-contract PATH
                     Lokale Sandbox-Freigabe unter .home-baseline/evidence
                     Local sandbox approval under .home-baseline/evidence
  --home-dir PFAD    Alternatives Home-Verzeichnis (Tests/zweites Profil)
                     Alternative home directory (tests/second profile)
  -h, --help         Diese Hilfe anzeigen / Show this help

Exit-Codes: 0 = aktuell/erfolgreich, 1 = Drift gefunden, 2 = Betriebsfehler,
3 = Drift repariert; lokale Repo-Aenderungen muessen geprueft und separat
committet/gepusht werden.
USAGE
}

die() {
  printf 'Fehler / Error: %s\n' "$*" >&2
  exit 2
}

info() { printf '\n==> %s\n' "$*"; }
ok() { printf 'OK: %s\n' "$*"; }
warn() { printf 'WARN: %s\n' "$*" >&2; }

resolve_stage_b_python() {
  local kernel="" candidate=""
  local -a candidates=()
  kernel="$(uname -s 2>/dev/null || printf 'unknown')"
  case "$kernel" in
    MINGW*|MSYS*|CYGWIN*) candidates=(python python3) ;;
    *) candidates=(python3 python) ;;
  esac
  for candidate in "${candidates[@]}"; do
    if command -v "$candidate" >/dev/null 2>&1; then
      # Keep the command name so Git Bash applies its native-executable path
      # conversion to Stage-B arguments on Windows. Returning command -v's
      # /c/... path causes the hosted Windows Python launch to fail silently.
      printf '%s\n' "$candidate"
      return 0
    fi
  done
  return 1
}

ask_yes_no() {
  local prompt="$1" answer=""
  printf '%s' "$prompt"
  IFS= read -r answer || answer=""
  case "$answer" in
    [yY]|[jJ]) return 0 ;;
    *) return 1 ;;
  esac
}

run_plain_ui() {
  local choice="" mode="dry-run" scripts_only=0 include_optional=0 repair_drift=0
  local cleanup_profile="safe" confirm_deep_cleanup=0
  local -a engine_args display_args
  printf 'Agentischer Workspace: Wartung / Agentic workspace maintenance\n'
  printf 'Die Vorschau zeigt geplante Änderungen und nimmt keine Änderung vor.\n'
  printf 'The dry-run shows planned changes and does not modify the workspace.\n'
  printf '1) Vorschau / Dry-run [Standard / default]\n'
  printf '2) Nur prüfen / Check-only\n'
  printf '3) Aktualisieren / Update\n'
  printf 'Auswahl / Selection [1]: '
  IFS= read -r choice || choice=""
  case "$choice" in
    2) mode="check-only" ;;
    3) mode="update" ;;
    *) mode="dry-run" ;;
  esac
  ask_yes_no 'Nur Skripte? / Scripts only? [y/N]: ' && scripts_only=1
  if [ "$scripts_only" -eq 0 ]; then
    ask_yes_no 'Optionale Werkzeuge? / Optional tools? [y/N]: ' && include_optional=1
    printf 'Storage-Bereinigung / storage cleanup:\n'
    printf '1) Safe [Standard / default]\n'
    printf '2) Keine / None\n'
    printf '3) Deep\n'
    printf 'Auswahl / Selection [1]: '
    IFS= read -r choice || choice=""
    case "$choice" in
      2) cleanup_profile="none" ;;
      3) cleanup_profile="deep" ;;
      *) cleanup_profile="safe" ;;
    esac
  else
    cleanup_profile="none"
  fi
  if [ "$mode" = "update" ]; then
    ask_yes_no 'Wartungspaket-Drift lokal reparieren? / Repair maintenance-package drift locally? [y/N]: ' \
      && repair_drift=1
    if [ "$cleanup_profile" = "deep" ]; then
      if ask_yes_no 'Deep-Bereinigung ausdruecklich bestaetigen? / Explicitly confirm deep cleanup? [y/N]: '; then
        confirm_deep_cleanup=1
      else
        printf 'Vor dem Engine-Start abgebrochen. / Cancelled before engine start.\n'
        return 130
      fi
    fi
    if ! ask_yes_no 'Schreibenden Lauf einmal starten? / Start one mutating run? [y/N]: '; then
      printf 'Vor dem Engine-Start abgebrochen. / Cancelled before engine start.\n'
      return 130
    fi
  fi

  engine_args=(--no-tui)
  case "$mode" in
    check-only) engine_args+=(--check-only) ;;
    dry-run) engine_args+=(--dry-run) ;;
  esac
  [ "$scripts_only" -eq 1 ] && engine_args+=(--scripts-only)
  [ "$include_optional" -eq 1 ] && engine_args+=(--include-optional)
  [ "$repair_drift" -eq 1 ] && engine_args+=(--repair-drift)
  engine_args+=(--cleanup-profile "$cleanup_profile")
  [ "$confirm_deep_cleanup" -eq 1 ] && engine_args+=(--confirm-deep-cleanup)
  engine_args+=(--home-dir "$HOME_DIR")

  display_args=(bash "$SCRIPT_DIR/maintain-agentic-workspace.sh" "${engine_args[@]}")
  printf 'Befehl / command:'
  printf ' %q' "${display_args[@]}"
  printf '\n'
  exec bash "$SCRIPT_DIR/maintain-agentic-workspace.sh" "${engine_args[@]}"
}

tui_platform_id() {
  local os_name architecture
  case "$(uname -s)" in
    Darwin) os_name="macos" ;;
    Linux) os_name="linux" ;;
    *) return 1 ;;
  esac
  case "$(uname -m)" in
    arm64|aarch64) architecture="arm64" ;;
    x86_64|amd64) architecture="x64" ;;
    *) return 1 ;;
  esac
  printf '%s-%s\n' "$os_name" "$architecture"
}

tui_source_fingerprint() {
  python3 - "$SOURCE_ROOT" "$TUI_CONTRACT_VERSION" <<'PY'
import hashlib
import pathlib
import sys

root = pathlib.Path(sys.argv[1]).resolve()
contract = sys.argv[2]
patterns = (
    "scripts/lib/maintenance-tui/NuGet.config",
    "scripts/lib/maintenance-tui/src/HomeBaseline.MaintenanceTui/**/*.cs",
    "scripts/lib/maintenance-tui/src/HomeBaseline.MaintenanceTui/*.csproj",
    "scripts/lib/maintenance-tui/src/HomeBaseline.MaintenanceTui/packages.lock.json",
    "scripts/lib/maintenance-tui/tests/HomeBaseline.MaintenanceTui.Tests/packages.lock.json",
)
paths = set()
for pattern in patterns:
    paths.update(path for path in root.glob(pattern) if path.is_file())
digest = hashlib.sha256()
digest.update(f"contract:{contract}\n".encode())
for path in sorted(paths, key=lambda item: item.relative_to(root).as_posix()):
    relative = path.relative_to(root).as_posix()
    content = path.read_bytes()
    digest.update(f"path:{relative}\nlength:{len(content)}\n".encode())
    digest.update(content)
    digest.update(b"\n")
print(digest.hexdigest())
PY
}

tui_cache_is_complete() {
  local cache_dir="$1" fingerprint="$2" platform="$3"
  [ -f "${cache_dir}/HomeBaseline.MaintenanceTui.dll" ] \
    && [ -f "${cache_dir}/cache.json" ] \
    && python3 - "${cache_dir}/cache.json" "$fingerprint" "$platform" <<'PY'
import json
import sys

try:
    metadata = json.load(open(sys.argv[1], encoding="utf-8"))
except (OSError, UnicodeError, json.JSONDecodeError):
    raise SystemExit(1)
valid = (
    metadata.get("schemaVersion") == 1
    and metadata.get("fingerprint") == sys.argv[2]
    and metadata.get("platform") == sys.argv[3]
)
raise SystemExit(0 if valid else 1)
PY
}

run_enhanced_ui() {
  local project platform fingerprint cache_parent cache_dir entry metadata sdk_version runtimes temporary=""
  local build_lock acquired=0 attempt=0
  if [ ! -t 0 ] || [ ! -t 1 ] || [ "${TERM:-}" = "dumb" ]; then
    warn "Erweiterte TUI nicht verfügbar; lineare Ausgabe wird verwendet / enhanced TUI unavailable; using plain output"
    run_plain_ui
    return $?
  fi
  sdk_version=''
  if command -v dotnet >/dev/null 2>&1; then
    sdk_version="$(dotnet --version 2>/dev/null)" || sdk_version=''
  fi
  if [[ "$sdk_version" != 11.* && "$sdk_version" != 10.* ]]; then
    warn ".NET SDK 11 oder 10 fehlt; lineare Ausgabe wird verwendet / .NET SDK 11 or 10 is missing; using plain output"
    run_plain_ui
    return $?
  fi
  runtimes="$(dotnet --list-runtimes 2>/dev/null)" || runtimes=''
  if [[ ! "$runtimes" =~ (^|[[:space:]])Microsoft\.NETCore\.App[[:space:]]10\.0\. ]]; then
    warn ".NET-10-Laufzeit fehlt; lineare Ausgabe wird verwendet / .NET 10 runtime is missing; using plain output"
    run_plain_ui
    return $?
  fi
  project="${SOURCE_ROOT}/scripts/lib/maintenance-tui/src/HomeBaseline.MaintenanceTui/HomeBaseline.MaintenanceTui.csproj"
  platform="$(tui_platform_id)" || {
    warn "Plattform wird nicht unterstützt / platform is unsupported"
    run_plain_ui
    return $?
  }
  fingerprint="$(tui_source_fingerprint)" || {
    warn "TUI-Quellen konnten nicht geprüft werden / TUI sources could not be fingerprinted"
    run_plain_ui
    return $?
  }
  cache_parent="${HOME_DIR}/.home-baseline/cache/maintenance-tui/${platform}"
  cache_dir="${cache_parent}/${fingerprint}"
  entry="${cache_dir}/HomeBaseline.MaintenanceTui.dll"
  metadata="${cache_dir}/cache.json"
  if ! tui_cache_is_complete "$cache_dir" "$fingerprint" "$platform"; then
    if ! mkdir -p -- "$cache_parent"; then
      warn "TUI-Cache ist nicht beschreibbar; lineare Ausgabe wird verwendet / TUI cache is not writable; using plain output"
      run_plain_ui
      return $?
    fi
    build_lock="${cache_parent}/${fingerprint}.lock"
    while [ "$attempt" -lt 100 ]; do
      if mkdir -- "$build_lock" 2>/dev/null; then
        acquired=1
        break
      fi
      if tui_cache_is_complete "$cache_dir" "$fingerprint" "$platform"; then
        break
      fi
      attempt=$((attempt + 1))
      sleep 0.1
    done
    if tui_cache_is_complete "$cache_dir" "$fingerprint" "$platform"; then
      [ "$acquired" -eq 0 ] || rmdir -- "$build_lock" 2>/dev/null || true
    elif [ "$acquired" -ne 1 ]; then
      warn "TUI-Build-Lock blieb belegt; lineare Ausgabe wird verwendet / TUI build lock remained busy; using plain output"
      run_plain_ui
      return $?
    fi
  fi
  if ! tui_cache_is_complete "$cache_dir" "$fingerprint" "$platform"; then
    [ ! -e "$cache_dir" ] || rm -rf -- "$cache_dir"
    if ! temporary="$(mktemp -d "${cache_parent}/.build.XXXXXX")"; then
      warn "Temporärer TUI-Buildpfad ist nicht verfügbar; lineare Ausgabe wird verwendet / temporary TUI build path is unavailable; using plain output"
      run_plain_ui
      return $?
    fi
    if ! dotnet restore "$project" --locked-mode >/dev/null \
        || ! dotnet publish "$project" --configuration Release --no-restore \
          --output "${temporary}/publish" >/dev/null; then
      rm -rf -- "$temporary"
      rmdir -- "$build_lock" 2>/dev/null || true
      warn "TUI-Build fehlgeschlagen; lineare Ausgabe wird verwendet / TUI build failed; using plain output"
      run_plain_ui
      return $?
    fi
    printf '{"schemaVersion":1,"fingerprint":"%s","platform":"%s"}\n' \
      "$fingerprint" "$platform" > "${temporary}/publish/cache.json"
    if ! mv -- "${temporary}/publish" "$cache_dir" 2>/dev/null; then
      rm -rf -- "$temporary"
      [ -f "$entry" ] && [ -f "$metadata" ] || {
        warn "TUI-Cache konnte nicht atomar veröffentlicht werden / TUI cache could not be published atomically"
        rmdir -- "$build_lock" 2>/dev/null || true
        run_plain_ui
        return $?
      }
    else
      rmdir -- "$temporary" 2>/dev/null || true
    fi
    rmdir -- "$build_lock" 2>/dev/null || true
  fi
  if ! tui_cache_is_complete "$cache_dir" "$fingerprint" "$platform"; then
    warn "TUI-Cache ist unvollständig; lineare Ausgabe wird verwendet / TUI cache is incomplete; using plain output"
    run_plain_ui
    return $?
  fi
  exec dotnet "$entry" \
    --wrapper "$SCRIPT_DIR/maintain-agentic-workspace.sh" \
    --home-dir "$HOME_DIR"
}

emit_event() {
  local event_type="$1" status="$2" phase_id="$3" target_id="$4"
  local message_de="$5" message_en="$6" details_json="{}"
  [ "$#" -lt 7 ] || details_json="$7"
  [ -n "$EVENT_STREAM" ] || return 0
  local next_sequence=$((EVENT_SEQUENCE + 1))
  local -a arguments
  arguments=(
    python3 "$FLEET_ENGINE" event
    --event-stream "$EVENT_STREAM"
    --run-id "$RUN_ID"
    --sequence "$next_sequence"
    --event-type "$event_type"
    --status "$status"
    --message-de "$message_de"
    --message-en "$message_en"
    --details-json "$details_json"
  )
  [ -n "$phase_id" ] && arguments+=(--phase-id "$phase_id")
  [ -n "$target_id" ] && arguments+=(--target-id "$target_id")
  # Nur persistierte Ereignisse belegen eine Sequenznummer.
  # Only persisted events consume a sequence number.
  if "${arguments[@]}"; then
    EVENT_SEQUENCE="$next_sequence"
  else
    warn "Ereignis konnte nicht geschrieben werden / event could not be written"
  fi
}

event_status() {
  case "$1" in
    Passed) printf 'PASSED' ;;
    Warning|DeferredAdminRequired) printf 'WARNING' ;;
    Blocked) printf 'BLOCKED' ;;
    Skipped) printf 'SKIPPED' ;;
    Failed|Interrupted) printf 'FAILED' ;;
    *) printf 'PARTIAL' ;;
  esac
}

start_event_phase() {
  local phase_id="$1" message_de="$2" message_en="$3"
  case "$STARTED_EVENT_PHASES" in
    *" ${phase_id} "*) return 0 ;;
  esac
  STARTED_EVENT_PHASES="${STARTED_EVENT_PHASES}${phase_id} "
  emit_event phase-started RUNNING "$phase_id" "" "$message_de" "$message_en"
}

run_home_sync_check() {
  local status=0
  set +e
  HOME="$HOME_DIR" bash "${SOURCE_ROOT}/scripts/sync-home.sh" --check-only --no-pull
  status=$?
  set -e
  case "$status" in
    0) ok "Lokale Home-Baseline ist manifestkonform / local home baseline matches manifest" ;;
    1)
      warn "Lokale Home-Baseline hat Drift oder Konflikte / local home baseline has drift or conflicts"
      FINDINGS=$((FINDINGS + 1))
      ;;
    *) die "sync-home Check fehlgeschlagen / check failed" ;;
  esac
}

release_resources() {
  cleanup_preset_validation_target || true
  if [ -n "$LOCK_DIR" ] && [ -d "$LOCK_DIR" ]; then
    rm -rf -- "$LOCK_DIR"
  fi
  if [ -n "$LOG_FILE" ]; then
    printf '\nLog / log: %s\n' "$LOG_FILE"
  fi
}

cleanup_preset_validation_target() {
  local status=0
  if [ -n "$PRESET_WORKTREE_LEASE" ]; then
    python3 "$FLEET_ENGINE" lease-release \
      --state-root "$STATE_DIR" \
      --lease "$PRESET_WORKTREE_LEASE" \
      --run-id "$RUN_ID" || status=$?
    if [ "$status" -ne 0 ]; then
      warn "Preset-Worktree bleibt wegen mehrdeutiger Lease-Evidence erhalten / retained because lease evidence is ambiguous"
    fi
  fi
  PRESET_WORKTREE_REPO=""
  PRESET_WORKTREE_PATH=""
  PRESET_WORKTREE_ROOT=""
  PRESET_WORKTREE_LEASE=""
  PRESET_VALIDATION_TARGET=""
  PRESET_VALIDATION_ISOLATED=0
  return "$status"
}

completion_event_details() {
  local report_file="$1" exit_code="$2" fallback_status="$3"
  python3 - "$report_file" "$exit_code" "$fallback_status" <<'PY'
import json
import sys

# Ein frueher Abbruch darf das EXIT-Trap nicht an einem noch fehlenden Report hindern.
# An early failure must not prevent the EXIT trap when the report is not ready yet.
try:
    with open(sys.argv[1], encoding="utf-8") as report_stream:
        report = json.load(report_stream)
    if not isinstance(report, dict):
        report = {}
except (OSError, UnicodeError, json.JSONDecodeError):
    report = {}
artifacts = report.get("artifacts", {})
log_path = artifacts.get("logPath") if isinstance(artifacts, dict) else None
print(json.dumps(
    {
        "reportPath": sys.argv[1],
        "logPath": log_path or "N/A",
        "exitCode": int(sys.argv[2]),
        "overallStatus": report.get("overallStatus") or sys.argv[3],
    },
    ensure_ascii=False,
    separators=(",", ":"),
))
PY
}

finalize_run() {
  local status="$1" exit_code="$2" summary="$3" next_action="$4"
  local signal_name="${5:-N/A}"
  [ "$FINALIZED" -eq 0 ] || return 0
  FINALIZED=1
  if [ -f "$REPORT_FILE" ]; then
    python3 "$FLEET_ENGINE" finalize \
      --report "$REPORT_FILE" \
      --stage-id "$CURRENT_STAGE" \
      --status "$status" \
      --exit-code "$exit_code" \
      --signal "$signal_name" \
      --summary "$summary" \
      --next-action "$next_action" || true
  fi
  start_event_phase "final" "Abschlussprüfung gestartet." "Final check started."
  local completion_status completion_details
  completion_status="$(event_status "$status")"
  completion_details="$(completion_event_details "$REPORT_FILE" "$exit_code" "$completion_status")"
  emit_event run-completed "$completion_status" "final" "" \
    "Wartung abgeschlossen." "Maintenance completed." "$completion_details"
  printf 'ABSCHLUSS / FINAL\t%s\t%s\t%s\t%s\n' \
    "$status" "$CURRENT_STAGE" "$exit_code" "$next_action"
}

handle_exit() {
  local exit_code=$?
  trap - EXIT INT TERM
  if [ "$FINALIZED" -eq 0 ]; then
    if [ "$exit_code" -eq 0 ]; then
      finalize_run Passed 0 \
        "Wartung abgeschlossen / maintenance completed" "N/A"
    else
      finalize_run Failed "$exit_code" \
        "Ungefangener Stufenfehler / unhandled stage failure" \
        "Letzte Stufe und Log prüfen / review last stage and log."
    fi
  fi
  release_resources
  exit "$exit_code"
}

handle_signal() {
  local signal_name="$1" exit_code="$2"
  trap - EXIT INT TERM
  finalize_run Interrupted "$exit_code" \
    "Signalabbruch / INTERRUPTED by signal" \
    "Lauf ab letzter Stufe erneut starten / rerun from the last stage." \
    "$signal_name"
  release_resources
  exit "$exit_code"
}

while [ $# -gt 0 ]; do
  case "${1:-}" in
    --tui) UI_MODE="enhanced"; UI_SELECTOR_COUNT=$((UI_SELECTOR_COUNT + 1)) ;;
    --plain-ui) UI_MODE="plain"; UI_SELECTOR_COUNT=$((UI_SELECTOR_COUNT + 1)) ;;
    --no-tui) UI_MODE="headless"; UI_SELECTOR_COUNT=$((UI_SELECTOR_COUNT + 1)) ;;
    --check-only) CHECK_ONLY=1; MAINTENANCE_OPTION_SEEN=1 ;;
    --dry-run) DRY_RUN=1; MAINTENANCE_OPTION_SEEN=1 ;;
    --ci-gate) CI_GATE=1 ;;
    --stage-b-action)
      [ $# -ge 2 ] || die "--stage-b-action benoetigt einen Wert / requires a value"
      case "$2" in
        preflight|validate|deliver|resume|verify) STAGE_B_ACTION="$2" ;;
        *) die "Ungueltige Stage-B-Aktion / invalid Stage-B action: $2" ;;
      esac
      shift
      ;;
    --scripts-only) SCRIPTS_ONLY=1; MAINTENANCE_OPTION_SEEN=1 ;;
    --repair-drift) REPAIR_DRIFT=1; MAINTENANCE_OPTION_SEEN=1 ;;
    --include-optional) INCLUDE_OPTIONAL=1; MAINTENANCE_OPTION_SEEN=1 ;;
    --allow-admin-prompts) ALLOW_ADMIN_PROMPTS=1; MAINTENANCE_OPTION_SEEN=1 ;;
    --cleanup-profile)
      [ $# -ge 2 ] || die "--cleanup-profile benoetigt einen Wert / requires a value"
      CLEANUP_PROFILE="$2"
      CLEANUP_PROFILE_EXPLICIT=1
      MAINTENANCE_OPTION_SEEN=1
      shift
      ;;
    --confirm-deep-cleanup)
      CONFIRM_DEEP_CLEANUP=1
      MAINTENANCE_OPTION_SEEN=1
      ;;
    --manifest)
      [ $# -ge 2 ] || die "--manifest benoetigt einen Pfad / requires a path"
      FLEET_MANIFEST="$2"
      MAINTENANCE_OPTION_SEEN=1
      shift
      ;;
    --local-approval-contract)
      [ $# -ge 2 ] && [ -n "$2" ] && [ "${2#-}" = "$2" ] || die "--local-approval-contract benoetigt einen Pfad / requires a path"
      LOCAL_APPROVAL_CONTRACT="$2"
      MAINTENANCE_OPTION_SEEN=1
      shift
      ;;
    --home-dir)
      [ $# -ge 2 ] || die "--home-dir benoetigt einen Pfad / requires a path"
      HOME_DIR="$2"
      shift
      ;;
    --event-stream)
      [ $# -ge 2 ] || die "--event-stream benoetigt einen Pfad / requires a path"
      EVENT_STREAM="$2"
      shift
      ;;
    --run-id)
      [ $# -ge 2 ] || die "--run-id benoetigt eine UUID / requires a UUID"
      REQUESTED_RUN_ID="$2"
      shift
      ;;
    -h|--help) usage; exit 0 ;;
    --) shift; break ;;
    --*) die "Unbekannte Option / unknown option: $1" ;;
    *) die "Unerwartetes Argument / unexpected argument: $1" ;;
  esac
  shift
done

if [ -n "$LOCAL_APPROVAL_CONTRACT" ] && { [ -n "$STAGE_B_ACTION" ] || [ "$CI_GATE" -eq 1 ]; }; then
  die "Lokale Sandbox-Freigabe ist nur fuer Flottenwartung zulaessig / local sandbox approval is only for fleet maintenance"
fi
if [ -n "$STAGE_B_ACTION" ]; then
  # Keep this adapter below the trust boundary: use one argument-array process;
  # never reconstruct a shell command, and preview cannot open the write gate.
  if [ "$CHECK_ONLY" -eq 1 ] || [ "$CI_GATE" -eq 1 ] || [ "$SCRIPTS_ONLY" -eq 1 ] \
      || [ "$REPAIR_DRIFT" -eq 1 ] || [ "$INCLUDE_OPTIONAL" -eq 1 ] \
      || [ "$ALLOW_ADMIN_PROMPTS" -eq 1 ] || [ "$CLEANUP_PROFILE_EXPLICIT" -eq 1 ] \
      || [ "$CONFIRM_DEEP_CLEANUP" -eq 1 ] || [ "$UI_SELECTOR_COUNT" -gt 0 ] \
      || [ -n "$EVENT_STREAM" ]; then
    die "--stage-b-action darf nicht mit Wartungsoptionen kombiniert werden / cannot be combined with maintenance options"
  fi
  # DE: Stage B braucht die angenommenen Level-0-Vertraege, keine Projektkopien.
  # EN: Stage B needs the accepted Level-0 contracts, not project-local copies.
  source "$SCRIPT_DIR/lib/resolve-home-baseline-source.sh"
  # DE: Bei leerem HOME darf das aktuelle Verzeichnis nicht als Home gelten.
  # EN: An empty HOME must not make the current directory the Home exclusion.
  if [ -z "${HOME:-}" ] && _is_hb_source_repository "$SOURCE_ROOT"; then
    stage_b_source="$SOURCE_ROOT"
  else
    stage_b_source="$(resolve_hb_source_repository "${BASH_SOURCE[0]}")" \
      || die "Stage B benoetigt die Level-0-Quelle / Stage B requires the Level-0 source"
  fi
  stage_b_engine="$stage_b_source/scripts/lib/agentic_workspace_fleet.py"
  [ -f "$stage_b_engine" ] \
    || die "Stage-B-Kern fehlt in Level 0 / Stage B engine missing in Level 0"
  stage_b_arguments=(
    stage-b
    --action "$STAGE_B_ACTION"
    --repository-root "$stage_b_source"
  )
  stage_b_run_id="${HB_STAGE_B_RUN_ID:-${REQUESTED_RUN_ID:-}}"
  [ -z "$stage_b_run_id" ] || stage_b_arguments+=(--run-id "$stage_b_run_id")
  stage_b_arguments+=(
    --delivery-mode "${HB_STAGE_B_DELIVERY_MODE:-MergeAndSync}"
    --wave-id "${HB_STAGE_B_WAVE_ID:-N/A}"
    --repository-id "${HB_STAGE_B_REPOSITORY_ID:-N/A}"
    --profile-id "${HB_STAGE_B_PROFILE_ID:-N/A}"
  )
  [ "$DRY_RUN" -eq 1 ] && stage_b_arguments+=(--dry-run)
  STAGE_B_PYTHON="$(resolve_stage_b_python)" \
    || die "Python 3 fuer Stage B nicht gefunden / Python 3 for Stage B not found"
  exec "$STAGE_B_PYTHON" "$stage_b_engine" "${stage_b_arguments[@]}"
fi

if [ "$CI_GATE" -eq 1 ]; then
  if [ "$CHECK_ONLY" -eq 1 ] || [ "$SCRIPTS_ONLY" -eq 1 ] || [ "$REPAIR_DRIFT" -eq 1 ] \
      || [ "$INCLUDE_OPTIONAL" -eq 1 ] || [ "$ALLOW_ADMIN_PROMPTS" -eq 1 ] \
      || [ "$CLEANUP_PROFILE_EXPLICIT" -eq 1 ] || [ "$CONFIRM_DEEP_CLEANUP" -eq 1 ] \
      || [ "$UI_SELECTOR_COUNT" -gt 0 ] || [ -n "$EVENT_STREAM" ] || [ -n "$REQUESTED_RUN_ID" ]; then
    die "--ci-gate ist nur mit --dry-run kombinierbar / may only be combined with --dry-run"
  fi
  ci_arguments=(
    ci-gate
    --repository-root "$SOURCE_ROOT"
    --profiles "${HB_CI_PROFILES:-${SOURCE_ROOT}/scripts/config/ci-budget-profiles.json}"
    --path-contracts "${HB_CI_PATH_CONTRACTS:-${SOURCE_ROOT}/scripts/config/ci-budget-path-contracts.json}"
    --workflow-template "${HB_CI_WORKFLOW_TEMPLATE:-${SOURCE_ROOT}/scripts/templates/ci-budget-governance/private-governance-minimal-gate.yml}"
  )
  [ -n "${HB_CI_REPOSITORY_ID:-}" ] && ci_arguments+=(--repository-id "$HB_CI_REPOSITORY_ID")
  if [ -n "${HB_CI_FIXTURE_HEAD:-}" ]; then
    [ "$DRY_RUN" -eq 1 ] || die "HB_CI_FIXTURE_HEAD ist nur in der CI-Vorschau erlaubt / is preview-only"
    ci_arguments+=(--fixture-head "$HB_CI_FIXTURE_HEAD")
  fi
  [ -n "${HB_CI_EVIDENCE_ROOT:-}" ] && ci_arguments+=(--evidence-root "$HB_CI_EVIDENCE_ROOT")
  [ "$DRY_RUN" -eq 1 ] && ci_arguments+=(--dry-run)
  exec python3 "$FLEET_ENGINE" "${ci_arguments[@]}"
fi

if [ "$UI_SELECTOR_COUNT" -gt 1 ]; then
  die "--tui, --plain-ui und --no-tui sind gegenseitig ausgeschlossen / are mutually exclusive"
fi
if { [ "$UI_MODE" = "enhanced" ] || [ "$UI_MODE" = "plain" ]; } \
    && [ "$MAINTENANCE_OPTION_SEEN" -eq 1 ]; then
  die "Interaktive UI-Auswahl darf keine Wartungsoption vorwegnehmen / interactive UI selectors cannot include maintenance options"
fi
if { [ -n "$EVENT_STREAM" ] || [ -n "$REQUESTED_RUN_ID" ]; } && [ "$UI_MODE" != "headless" ]; then
  die "Interne Ereignisparameter erfordern --no-tui / internal event parameters require --no-tui"
fi
if [ "$CHECK_ONLY" -eq 1 ] && [ "$DRY_RUN" -eq 1 ]; then
  die "--check-only und / and --dry-run sind nicht kombinierbar / cannot be combined"
fi
if [ "$REPAIR_DRIFT" -eq 1 ] && { [ "$CHECK_ONLY" -eq 1 ] || [ "$DRY_RUN" -eq 1 ]; }; then
  die "--repair-drift ist nur im echten Lauf erlaubt / is only allowed in an actual run"
fi
if [ "$INCLUDE_OPTIONAL" -eq 1 ] && [ "$SCRIPTS_ONLY" -eq 1 ]; then
  die "--include-optional passt nicht zu / cannot be combined with --scripts-only"
fi
case "$CLEANUP_PROFILE" in
  safe|deep|none) ;;
  *) die "Unbekanntes Storage-Profil / unknown storage profile: $CLEANUP_PROFILE" ;;
esac
if [ "$SCRIPTS_ONLY" -eq 1 ]; then
  if [ "$CLEANUP_PROFILE_EXPLICIT" -eq 1 ] && [ "$CLEANUP_PROFILE" != "none" ]; then
    die "--scripts-only erlaubt nur --cleanup-profile none / only allows profile none"
  fi
  CLEANUP_PROFILE="none"
fi
if [ "$CLEANUP_PROFILE" = "deep" ] && [ "$CHECK_ONLY" -eq 0 ] \
    && [ "$DRY_RUN" -eq 0 ] && [ "$CONFIRM_DEEP_CLEANUP" -ne 1 ]; then
  die "Deep-Bereinigung benoetigt --confirm-deep-cleanup / deep cleanup requires confirmation"
fi

for tool in git python3 tee; do
  command -v "$tool" >/dev/null 2>&1 || die "$tool ist erforderlich / is required"
done
[ -f "$FLEET_ENGINE" ] || die "Fleet-Vertragskern fehlt / fleet contract engine missing: $FLEET_ENGINE"

case "$(uname -s)" in
  Darwin|Linux) ;;
  *) die "Dieses Skript unterstuetzt macOS/Linux; unter Windows .ps1 verwenden / use .ps1 on Windows" ;;
esac

mkdir -p -- "$HOME_DIR"
HOME_DIR="$(cd -- "$HOME_DIR" && pwd -P)"
REGISTRY="${HOME_DIR}/.home-baseline/level2-repository-registry.json"
EXECUTION_CONTRACT="${SOURCE_ROOT}/scripts/config/maintenance-execution-contexts.json"
CONTAINER_EXECUTION=0
DOMAIN_REGISTRY="$REGISTRY"

# A stale copy in ~/scripts must delegate before it updates that directory.
if [ "$SCRIPT_DIR" = "${HOME_DIR}/scripts" ]; then
  # shellcheck source=scripts/lib/resolve-home-baseline-source.sh
  source "${SCRIPT_DIR}/lib/resolve-home-baseline-source.sh"
  source_repository="$(resolve_hb_source_repository "${BASH_SOURCE[0]}" 1)"
  repo_script="${source_repository}/scripts/maintain-agentic-workspace.sh"
  [ -f "$repo_script" ] || die "Kanonisches Wartungsskript fehlt / canonical maintenance script missing"
  # Bash 3.2 behandelt eine leere Array-Expansion unter nounset nicht sicher.
  # Bash 3.2 cannot safely expand an empty array while nounset is active.
  if [ "$ARGUMENT_COUNT" -eq 0 ]; then
    exec bash "$repo_script"
  fi
  exec bash "$repo_script" "${ORIGINAL_ARGS[@]}"
fi

if [ "$UI_MODE" = "enhanced" ] \
    || { [ "$UI_MODE" = "auto" ] && [ "$ARGUMENT_COUNT" -eq 0 ] && [ -t 0 ] && [ -t 1 ]; }; then
  run_enhanced_ui
  exit $?
fi
if [ "$UI_MODE" = "plain" ]; then
  run_plain_ui
  exit $?
fi

# Erst der Engine-Lauf braucht den Flottenvertrag; UI-Abbruch und Home-
# Delegation muessen ohne lokale Level-0-Manifeste funktionieren.
# Only engine execution needs the fleet contract; UI cancellation and Home
# delegation must work without a local copy of Level-0 manifests.
if [ -z "$LOCAL_APPROVAL_CONTRACT" ]; then
  CONTAINER_EXECUTION="$(python3 "$FLEET_ENGINE" execution-required --manifest "$FLEET_MANIFEST" --contract "$EXECUTION_CONTRACT")"
fi

[ -f "$STORAGE_MAINTAINER" ] || die "Storage-Wartung fehlt / storage maintainer missing: $STORAGE_MAINTAINER"
[ -f "$STORAGE_POLICY" ] || die "Storage-Policy fehlt / storage policy missing: $STORAGE_POLICY"

STATE_DIR="${HOME_DIR}/.home-baseline"
PRESET_WORKTREE_LEASE_DIR="${STATE_DIR}/preset-validation-leases"
PRESET_WORKTREE_STATE_DIR="${STATE_DIR}/preset-validation-worktrees"
LOCK_DIR="${STATE_DIR}/locks/agentic-workspace-maintenance.lock"
LOG_DIR="${STATE_DIR}/logs"
REPORT_DIR="${STATE_DIR}/reports"
umask 077
mkdir -p -- "$(dirname -- "$LOCK_DIR")" "$LOG_DIR" "$REPORT_DIR"
chmod 700 "$(dirname -- "$LOCK_DIR")" "$LOG_DIR" "$REPORT_DIR"
if ! mkdir -- "$LOCK_DIR" 2>/dev/null; then
  holder="$(cat "$LOCK_DIR/pid" 2>/dev/null || printf 'unbekannt / unknown')"
  die "Wartung laeuft bereits (PID ${holder}) / maintenance already running"
fi
printf '%s\n' "$$" > "$LOCK_DIR/pid"
trap handle_exit EXIT
trap 'handle_signal INT 130' INT
trap 'handle_signal TERM 143' TERM

LOG_FILE="${LOG_DIR}/agentic-workspace-$(date +%Y%m%d-%H%M%S).log"
(set -o noclobber; : > "$LOG_FILE") \
  || die "Logdatei existiert bereits oder ist unsicher / log file already exists or is unsafe"
chmod 600 "$LOG_FILE"
RUN_ID="${REQUESTED_RUN_ID:-$(python3 -c 'import uuid; print(uuid.uuid4())')}"
python3 -c 'import sys, uuid; uuid.UUID(sys.argv[1])' "$RUN_ID" \
  || die "Run-ID ist keine gültige UUID / run ID is not a valid UUID"
if [ -n "$EVENT_STREAM" ]; then
  EVENT_STREAM="$(
    python3 - "$HOME_DIR" "$EVENT_STREAM" <<'PY'
import pathlib
import sys

home = pathlib.Path(sys.argv[1]).absolute()
path = pathlib.Path(sys.argv[2]).absolute()
allowed = (home / ".home-baseline" / "events").absolute()
path.relative_to(allowed)
print(path)
PY
  )" || die "Event-Pfad liegt außerhalb des privaten Evidence-Verzeichnisses / event path is outside private evidence"
fi
REPORT_FILE="${REPORT_DIR}/agentic-workspace-${RUN_ID}.json"
TOOLCHAIN_RESULT_FILE="${REPORT_DIR}/agentic-toolchain-${RUN_ID}.json"
STORAGE_RESULT_FILE="${REPORT_DIR}/workspace-storage-${RUN_ID}.json"
STORAGE_PREVIEW_RESULT_FILE="${REPORT_DIR}/workspace-storage-preview-${RUN_ID}.json"
exec > >(tee -a "$LOG_FILE") 2>&1

if [ -n "$LOCAL_APPROVAL_CONTRACT" ]; then
  verified_contract="${REPORT_DIR}/sandbox-approval-${RUN_ID}.json"
  verified_approval="$(python3 "${SOURCE_ROOT}/scripts/lib/maintenance_execution_context.py" prepare-local-approval \
    --canonical "$EXECUTION_CONTRACT" --candidate "$LOCAL_APPROVAL_CONTRACT" \
    --home-dir "$HOME_DIR")"
  (set -o noclobber; printf '%s\n' "$verified_approval" > "$verified_contract")
  EXECUTION_CONTRACT="$verified_contract"
  CONTAINER_EXECUTION="$(python3 "$FLEET_ENGINE" execution-required --manifest "$FLEET_MANIFEST" --contract "$EXECUTION_CONTRACT")"
fi

mode="update"
[ "$CHECK_ONLY" -eq 1 ] && mode="check-only"
[ "$DRY_RUN" -eq 1 ] && mode="dry-run"
[ "$SCRIPTS_ONLY" -eq 1 ] && mode="${mode}, scripts-only"
printf 'Agentic workspace maintenance\n'
printf 'Mode / Modus: %s\n' "$mode"
printf 'Level-0: %s\n' "$SOURCE_ROOT"
printf 'Home: %s\n' "$HOME_DIR"
printf 'Storage-Profil / cleanup profile: %s\n' "$CLEANUP_PROFILE"
printf 'Run-ID: %s\n' "$RUN_ID"
emit_event run-started RUNNING "" "" \
  "Wartung gestartet." "Maintenance started." \
  "$(printf '{"mode":"%s"}' "$mode")"

record_stage() {
  local stage_id="$1" status="$2" exit_code="$3" summary="$4" next_action="${5:-N/A}"
  local toolchain_results="${6:-}"
  local storage_results="${7:-}"
  local -a arguments
  [ -f "$REPORT_FILE" ] || return 0
  arguments=(
    python3 "$FLEET_ENGINE" stage
    --report "$REPORT_FILE" \
    --stage-id "$stage_id" \
    --status "$status" \
    --exit-code "$exit_code" \
    --summary "$summary" \
    --next-action "$next_action"
  )
  [ -n "$toolchain_results" ] && arguments+=(--toolchain-results "$toolchain_results")
  [ -n "$storage_results" ] && arguments+=(--storage-results "$storage_results")
  "${arguments[@]}"
  start_event_phase "$stage_id" \
    "Phase ${stage_id} gestartet." "Phase ${stage_id} started."
  emit_event phase-completed "$(event_status "$status")" "$stage_id" "" \
    "Phase abgeschlossen: ${stage_id}." "Phase completed: ${stage_id}." \
    "$(printf '{"exitCode":%s}' "$exit_code")"
}

run_fleet_contract() {
  local fleet_mode="update" status=0
  local -a execution_arguments=()
  [ "$CONTAINER_EXECUTION" -eq 1 ] && execution_arguments+=(--execution-contract "$EXECUTION_CONTRACT")
  [ "$CHECK_ONLY" -eq 1 ] && fleet_mode="check-only"
  [ "$DRY_RUN" -eq 1 ] && fleet_mode="dry-run"
  python3 "$FLEET_ENGINE" fleet \
    --manifest "$FLEET_MANIFEST" \
    --home-dir "$HOME_DIR" \
    --mode "$fleet_mode" \
    --report "$REPORT_FILE" \
    --log "$LOG_FILE" \
    --run-id "$RUN_ID" \
    --level0-dir "$SOURCE_ROOT" ${execution_arguments[@]+"${execution_arguments[@]}"} || status=$?
  return "$status"
}

git_counts() {
  local repo="$1" upstream="$2"
  git -C "$repo" rev-list --left-right --count "HEAD...${upstream}"
}

check_repository() {
  local repo="$1" label="$2" allow_repair_dirty="${3:-0}"
  local branch upstream counts ahead behind

  [ -d "$repo/.git" ] || {
    warn "$label ist kein Git-Repository / is not a Git repository: $repo"
    FINDINGS=$((FINDINGS + 1))
    return 1
  }

  branch="$(git -C "$repo" symbolic-ref --quiet --short HEAD || true)"
  if [ -z "$branch" ]; then
    warn "$label hat einen detached HEAD / has a detached HEAD: $repo"
    FINDINGS=$((FINDINGS + 1))
    return 1
  fi
  upstream="$(git -C "$repo" rev-parse --abbrev-ref --symbolic-full-name '@{upstream}' 2>/dev/null || true)"
  if [ -z "$upstream" ]; then
    warn "$label hat keinen Upstream / has no upstream: $repo ($branch)"
    FINDINGS=$((FINDINGS + 1))
    return 1
  fi

  if [ -n "$(git -C "$repo" status --porcelain=v1 --untracked-files=all)" ] && [ "$allow_repair_dirty" -ne 1 ]; then
    warn "$label ist nicht sauber / is dirty: $repo"
    FINDINGS=$((FINDINGS + 1))
    return 1
  fi

  git -C "$repo" fetch --prune
  counts="$(git_counts "$repo" "$upstream")"
  read -r ahead behind <<< "$counts"

  if [ "$ahead" -gt 0 ]; then
    warn "$label ist ${ahead} Commit(s) voraus; kein automatischer Push / is ahead; no automatic push: $repo"
    FINDINGS=$((FINDINGS + 1))
    return 1
  fi
  if [ "$behind" -gt 0 ]; then
    if [ "$CHECK_ONLY" -eq 1 ]; then
      warn "$label ist ${behind} Commit(s) zurueck / is behind: $repo"
      FINDINGS=$((FINDINGS + 1))
      return 1
    elif [ "$DRY_RUN" -eq 1 ]; then
      printf '[DRY-RUN] git -C %q pull --ff-only\n' "$repo"
      return 0
    fi
    git -C "$repo" pull --ff-only
  fi

  counts="$(git_counts "$repo" "$upstream")"
  read -r ahead behind <<< "$counts"
  if [ "$ahead" -ne 0 ] || [ "$behind" -ne 0 ]; then
    warn "$label ist nach der Wartung nicht synchron / is not synchronized: $repo (${ahead}/${behind})"
    FINDINGS=$((FINDINGS + 1))
    return 1
  fi
  ok "$label: $repo ($branch, 0/0)"
}

discover_repositories() {
  local -a execution_arguments=()
  [ "$CONTAINER_EXECUTION" -eq 1 ] && execution_arguments+=(--exclude-execution-contract "$EXECUTION_CONTRACT")
  python3 "$FLEET_ENGINE" canonical-repositories \
    --manifest "$FLEET_MANIFEST" \
    --home-dir "$HOME_DIR" \
    --existing-only ${execution_arguments[@]+"${execution_arguments[@]}"}
}

run_container_phase() {
  [ "$CONTAINER_EXECUTION" -eq 1 ] || return 0
  local phase="$1" execution_mode="update" status=0
  local -a arguments
  [ "$CHECK_ONLY" -eq 1 ] && execution_mode="check-only"
  [ "$DRY_RUN" -eq 1 ] && execution_mode="dry-run"
  arguments=(python3 "${SOURCE_ROOT}/scripts/lib/maintenance_execution_context.py"
    --contract "$EXECUTION_CONTRACT" --manifest "$FLEET_MANIFEST"
    --home-dir "$HOME_DIR" --source "$SOURCE_ROOT" --registry "$REGISTRY"
    --report "$REPORT_FILE" --mode "$execution_mode" --phase "$phase" --cleanup-profile "$CLEANUP_PROFILE")
  [ "$REPAIR_DRIFT" -eq 1 ] && arguments+=(--repair-drift)
  [ "$CONFIRM_DEEP_CLEANUP" -eq 1 ] && arguments+=(--confirm-deep-cleanup)
  if [ "$phase" = "host-registry" ]; then
    DOMAIN_REGISTRY="${REPORT_DIR}/host-registry-${RUN_ID}.json"
    arguments+=(--output "$DOMAIN_REGISTRY")
  fi
  "${arguments[@]}" || status=$?
  if [ "$status" -eq 3 ]; then
    REPAIR_APPLIED=1
    return 0
  fi
  if [ "$status" -ne 0 ]; then
    FINDINGS=$((FINDINGS + 1))
    [ "$status" -ge 2 ] && OPERATIONAL_FAILURE=1
    warn "Container-Phase blockiert / container phase blocked: ${phase}"
    return 1
  fi
  return 0
}

ensure_registry() {
  local register_script="${SOURCE_ROOT}/scripts/register-level2-repository.sh"
  local level repo preview_output registry_drift=0
  [ -f "$register_script" ] || die "Registry-Skript fehlt / missing: $register_script"
  run_container_phase registry || return 1

  while IFS=$'\t' read -r level repo; do
    [ -n "$repo" ] || continue
    if [ "$CHECK_ONLY" -eq 1 ] || [ "$DRY_RUN" -eq 1 ]; then
      preview_output="$(HOME="$HOME_DIR" bash "$register_script" --repo "$repo" --level "$level" --registry "$REGISTRY" --source maintenance-discovery --dry-run)"
      printf '%s\n' "$preview_output"
      [[ "$preview_output" =~ \[dry-run\][[:space:]]+(added|updated): ]] && registry_drift=1
    else
      HOME="$HOME_DIR" bash "$register_script" --repo "$repo" --level "$level" --registry "$REGISTRY" --source maintenance-discovery
    fi
  done < <(discover_repositories)

  if [ ! -f "$REGISTRY" ]; then
    warn "Registry fehlt und keine Level-1-Wurzel wurde eingetragen / registry is missing and no Level-1 root was registered"
    FINDINGS=$((FINDINGS + 1))
    return 1
  fi
  if [ "$registry_drift" -eq 1 ]; then
    warn "Registry-Drift gefunden / registry drift found"
    FINDINGS=$((FINDINGS + 1))
    return 1
  fi
}

run_propagation_check() {
  local propagation="${SOURCE_ROOT}/scripts/propagate-agentic-toolchain-maintenance.sh"
  HOME="$HOME_DIR" bash "$propagation" --home-dir "$HOME_DIR" --registry "$DOMAIN_REGISTRY" --check-only
}

handle_propagation() {
  local propagation="${SOURCE_ROOT}/scripts/propagate-agentic-toolchain-maintenance.sh"
  local status=0 preview_output=""
  [ -f "$propagation" ] || die "Propagationsskript fehlt / missing: $propagation"
  run_container_phase propagation || return 0

  if [ "$DRY_RUN" -eq 1 ]; then
    preview_output="$(HOME="$HOME_DIR" bash "$propagation" --home-dir "$HOME_DIR" --registry "$DOMAIN_REGISTRY" --dry-run)" || status=$?
    printf '%s\n' "$preview_output"
    if [ "$status" -ne 0 ]; then
      FINDINGS=$((FINDINGS + 1))
    elif grep -Eq 'repositories\.drifted:[[:space:]]+[1-9][0-9]*' <<< "$preview_output"; then
      PREVIEW_DRIFT=1
    fi
    return
  fi

  run_propagation_check || status=$?
  case "$status" in
    0) ok "Wartungspaket ist homogen / maintenance package is homogeneous" ;;
    1)
      if [ "$CHECK_ONLY" -eq 1 ] || [ "$REPAIR_DRIFT" -ne 1 ]; then
        warn "Wartungspaket-Drift gefunden; fuer Reparatur --repair-drift verwenden / use --repair-drift to repair"
        FINDINGS=$((FINDINGS + 1))
        return
      fi
      HOME="$HOME_DIR" bash "$propagation" --home-dir "$HOME_DIR" --registry "$DOMAIN_REGISTRY" --dry-run
      HOME="$HOME_DIR" bash "$propagation" --home-dir "$HOME_DIR" --registry "$DOMAIN_REGISTRY"
      run_propagation_check
      REPAIR_APPLIED=1
      ;;
    *) die "Propagation konnte nicht sicher geprueft werden / could not be checked safely" ;;
  esac
}

preset_config_for_profile() {
  python3 "$FLEET_ENGINE" profile \
    --catalog "$PRESET_PROFILE_CATALOG" \
    --source-root "$SOURCE_ROOT" \
    --profile "$1" \
    --field path
}

discover_preset_targets() {
  python3 - "$HOME_DIR" "$DOMAIN_REGISTRY" "$SOURCE_ROOT" <<'PY'
import json
import pathlib
import sys

home = pathlib.Path(sys.argv[1]).resolve()
registry_path = pathlib.Path(sys.argv[2])
source = pathlib.Path(sys.argv[3]).resolve()
data = json.loads(registry_path.read_text(encoding="utf-8"))
default_profile = data.get("defaultPresetProfile", "constitution-fifteen-governance-presets")
# A reviewed Level-0 opt-in must not silently raise the fleet-wide default.
level0_profile = data.get("level0PresetProfile", default_profile)
if not isinstance(level0_profile, str) or not level0_profile.strip():
    raise SystemExit("Invalid Level-0 preset profile")
print(f"0\t{source}\t{level0_profile}")
for entry in data.get("repositories", []):
    raw = entry.get("path")
    profile = entry.get("presetProfile", default_profile)
    if not isinstance(raw, str) or not raw or not isinstance(profile, str) or not profile:
        raise SystemExit("Invalid repository preset-profile entry")
    path = (home / raw).resolve()
    try:
        path.relative_to(home)
    except ValueError as exc:
        raise SystemExit(f"Repository outside home: {path}") from exc
    if not (path / ".git").exists():
        raise SystemExit(f"Registered Git repository missing: {path}")
    print(f"{entry.get('level', '?')}\t{path}\t{profile}")
PY
}

resolve_default_remote_ref() {
  local repo="$1"
  python3 "$FLEET_ENGINE" default-ref --repository "$repo"
}

prepare_preset_validation_target() {
  local repo="$1"
  local default_ref current_commit default_commit lease_id

  cleanup_preset_validation_target || return 1
  PRESET_VALIDATION_TARGET="$repo"

  # Level-0 validates the executing source checkout so pending source changes
  # remain visible. Registered repositories are checked against origin/HEAD.
  if [ "$repo" = "$SOURCE_ROOT" ]; then
    [ -d "$repo/.specify" ]
    return
  fi

  default_ref="$(resolve_default_remote_ref "$repo")" || {
    warn "Kanonischer origin-Default-Branch ist nicht eindeutig / canonical origin default branch is ambiguous: $repo"
    return 1
  }
  current_commit="$(git -C "$repo" rev-parse HEAD 2>/dev/null || true)"
  default_commit="$(git -C "$repo" rev-parse "$default_ref" 2>/dev/null || true)"

  if [ -d "$repo/.specify" ] && [ -n "$current_commit" ] && [ "$current_commit" = "$default_commit" ]; then
    return
  fi
  if ! git -C "$repo" cat-file -e "${default_ref}:.specify/presets/.registry" 2>/dev/null; then
    warn "Spec Kit ist auch auf ${default_ref} nicht initialisiert / is not initialized on the canonical default ref: $repo"
    return 1
  fi

  lease_id="$(python3 -c 'import uuid; print(uuid.uuid4())')"
  PRESET_WORKTREE_ROOT="${PRESET_WORKTREE_STATE_DIR}/${lease_id}"
  PRESET_WORKTREE_PATH="${PRESET_WORKTREE_ROOT}/worktree"
  PRESET_WORKTREE_LEASE="${PRESET_WORKTREE_LEASE_DIR}/${lease_id}.json"
  PRESET_WORKTREE_REPO="$repo"
  if ! python3 "$FLEET_ENGINE" lease-create \
      --state-root "$STATE_DIR" \
      --lease "$PRESET_WORKTREE_LEASE" \
      --run-id "$RUN_ID" \
      --owner-pid "$$" \
      --repository "$repo" \
      --remote-ref "$default_ref" \
      --commit "$default_commit" \
      --worktree "$PRESET_WORKTREE_PATH"; then
    cleanup_preset_validation_target || true
    warn "Preset-Worktree-Lease konnte nicht erstellt werden / could not create lease: $repo"
    return 1
  fi
  if ! git -C "$repo" worktree add --detach "$PRESET_WORKTREE_PATH" "$default_ref" >/dev/null; then
    cleanup_preset_validation_target || true
    warn "Temporärer Preset-Prüf-Worktree konnte nicht erstellt werden / temporary preset validation worktree failed: $repo"
    return 1
  fi
  PRESET_VALIDATION_TARGET="$PRESET_WORKTREE_PATH"
  PRESET_VALIDATION_ISOLATED=1
  info "Preset-Profil wird isoliert auf ${default_ref} geprüft / validating preset profile on canonical ref"
}

handle_preset_profiles() {
  local installer="${SOURCE_ROOT}/scripts/install-spec-kit-governance-presets.sh"
  local level repo profile config status target isolated
  [ -f "$installer" ] || die "Preset-Installer fehlt / missing: $installer"
  [ -f "$PRESET_PROFILE_CATALOG" ] || die "Preset-Profilkatalog fehlt / missing: $PRESET_PROFILE_CATALOG"
  run_container_phase preset-profiles || return 0

  while IFS=$'\t' read -r level repo profile; do
    [ -n "$repo" ] || continue
    if [ "$profile" = "none" ]; then
      continue
    fi
    config="$(preset_config_for_profile "$profile")"
    [ -f "$config" ] || die "Preset-Matrix fehlt / missing: $config"
    info "Preset-Profil Level-${level}: ${repo} -> ${profile}"
    if ! prepare_preset_validation_target "$repo"; then
      FINDINGS=$((FINDINGS + 1))
      cleanup_preset_validation_target
      continue
    fi
    target="$PRESET_VALIDATION_TARGET"
    isolated="$PRESET_VALIDATION_ISOLATED"

    if [ "$DRY_RUN" -eq 1 ]; then
      HOME="$HOME_DIR" bash "$installer" --repo "$target" --preset-config "$config" --dry-run
      cleanup_preset_validation_target
      continue
    fi

    status=0
    HOME="$HOME_DIR" bash "$installer" --repo "$target" --preset-config "$config" --check-only || status=$?
    cleanup_preset_validation_target
    if [ "$status" -eq 0 ]; then
      continue
    fi
    if [ "$isolated" -eq 1 ]; then
      warn "Preset-Profil-Drift auf dem kanonischen Default-Branch erfordert einen eigenen Branch/PR / requires a dedicated branch/PR: $repo"
      FINDINGS=$((FINDINGS + 1))
      continue
    fi
    if [ "$CHECK_ONLY" -eq 1 ] || [ "$REPAIR_DRIFT" -ne 1 ]; then
      warn "Preset-Profil-Drift gefunden / preset profile drift found: $repo"
      FINDINGS=$((FINDINGS + 1))
      continue
    fi
    HOME="$HOME_DIR" bash "$installer" --repo "$repo" --preset-config "$config" --force
    REPAIR_APPLIED=1
  done < <(discover_preset_targets)
}

CURRENT_STAGE="fleet"
start_event_phase "fleet" "Flottenprüfung gestartet." "Fleet check started."
info "Verwaiste eigene Preset-Worktrees prüfen / Check owned orphaned preset worktrees"
if ! python3 "$FLEET_ENGINE" lease-recover \
    --state-root "$STATE_DIR" \
    --lease-dir "$PRESET_WORKTREE_LEASE_DIR"; then
  LEASE_RECOVERY_READY=0
  FINDINGS=$((FINDINGS + 1))
  warn "Mehrdeutige Lease-Evidence blockiert mutierende Folgephasen / ambiguous lease evidence blocks later mutations"
fi
info "Soll-Flotte pruefen und sicher warten / Check and safely maintain desired fleet"
fleet_status=0
run_fleet_contract || fleet_status=$?
case "$fleet_status" in
  0)
    emit_event phase-completed PASSED "fleet" "" \
      "Flottenprüfung abgeschlossen." "Fleet check completed." '{"exitCode":0}'
    ;;
  1)
    emit_event phase-completed BLOCKED "fleet" "" \
      "Flottenprüfung mit Befund abgeschlossen." "Fleet check completed with findings." '{"exitCode":1}'
    FINDINGS=$((FINDINGS + 1))
    ;;
  *) record_stage "fleet" "Failed" 2 "Fleet-Vertrag fehlgeschlagen / fleet contract failed" \
       "Manifest und Log pruefen / review manifest and log"; exit 2 ;;
esac
fleet_ready="$(
  python3 - "$REPORT_FILE" <<'PY'
import json
import sys
report = json.load(open(sys.argv[1], encoding="utf-8"))
print("1" if report.get("mutationBarrier", {}).get("fleetReady") is True else "0")
PY
)"
level0_result="$(
  python3 - "$REPORT_FILE" <<'PY'
import json
import sys
report = json.load(open(sys.argv[1], encoding="utf-8"))
row = next((item for item in report.get("targets", []) if item.get("targetId") == "level0"), {})
print("Passed" if row.get("result") == "Pass" else "Blocked")
PY
)"
start_event_phase "level0" "Level-0-Auswertung gestartet." "Level 0 evaluation started."
record_stage "level0" "$level0_result" "$([ "$level0_result" = "Passed" ] && printf 0 || printf 1)" \
  "Level-0-Pruefung / Level-0 check" "Branch und Upstream pruefen / review branch and upstream"

home_result="Skipped"
if { [ "$fleet_ready" -eq 1 ] && [ "$LEASE_RECOVERY_READY" -eq 1 ]; } || [ "$CHECK_ONLY" -eq 1 ]; then
  start_event_phase "home-sync" "Home-Sync gestartet." "Home sync started."
  info "Lokale Home-Baseline synchronisieren / Synchronize local home baseline"
  findings_before="$FINDINGS"
  if [ "$CHECK_ONLY" -eq 1 ]; then
    run_home_sync_check
  elif [ "$DRY_RUN" -eq 1 ]; then
    HOME="$HOME_DIR" bash "${SOURCE_ROOT}/scripts/sync-home.sh" --dry-run --no-pull
  else
    HOME="$HOME_DIR" bash "${SOURCE_ROOT}/scripts/sync-home.sh" --no-pull
  fi
  if [ "$FINDINGS" -gt "$findings_before" ]; then
    home_result="Blocked"
  else
    home_result="Passed"
  fi
fi
record_stage "home-sync" "$home_result" "$([ "$home_result" = "Blocked" ] && printf 1 || printf 0)" \
  "Home-Sync / home sync" "$([ "$home_result" = "Skipped" ] && printf 'Nach Level-0-Freigabe erneut ausfuehren / rerun after Level-0 passes' || printf 'N/A')"

CURRENT_STAGE="registry"
start_event_phase "registry" "Registry-Prüfung gestartet." "Registry check started."
info "Level-1/Level-2 Registry pruefen / Check Level-1/Level-2 registry"
findings_before="$FINDINGS"
ensure_registry || true
registry_safe=0
registry_status=2
if [ -f "$REGISTRY" ]; then
  registry_status=0
  python3 "$FLEET_ENGINE" registry --manifest "$FLEET_MANIFEST" --registry "$REGISTRY" || registry_status=$?
  [ "$registry_status" -eq 0 ] && registry_safe=1
  [ "$registry_status" -eq 0 ] || FINDINGS=$((FINDINGS + 1))
fi
if ! run_container_phase host-registry; then
  registry_safe=0
fi
if [ "$FINDINGS" -gt "$findings_before" ] || [ "$registry_safe" -ne 1 ]; then
  record_stage "registry" "Blocked" 1 "Registry-Pruefung mit Befund / registry check has findings" \
    "Registry-Befund beheben / resolve registry finding"
else
  record_stage "registry" "Passed" 0 "Registry-Pruefung abgeschlossen / registry check completed"
fi

if { { [ "$fleet_ready" -eq 1 ] && [ "$LEASE_RECOVERY_READY" -eq 1 ]; } || [ "$CHECK_ONLY" -eq 1 ]; } \
    && { [ "$FINDINGS" -eq 0 ] || [ "$CHECK_ONLY" -eq 1 ]; } \
    && [ "$registry_safe" -eq 1 ] \
    && [ "$LEASE_RECOVERY_READY" -eq 1 ]; then
  CURRENT_STAGE="propagation"
  start_event_phase "propagation" "Propagationsprüfung gestartet." "Propagation check started."
  info "Kanonisches Wartungspaket pruefen / Check canonical maintenance package"
  findings_before="$FINDINGS"
  handle_propagation
  if [ "$FINDINGS" -gt "$findings_before" ]; then
    record_stage "propagation" "Blocked" 1 "Wartungspaket-Drift / maintenance package drift" \
      "Drift separat pruefen / review drift separately"
  elif [ "$DRY_RUN" -eq 1 ] && [ "$PREVIEW_DRIFT" -eq 1 ]; then
    record_stage "propagation" "Warning" 1 "Wartungspaket-Drift vorhergesagt / maintenance package drift predicted" \
      "Mit --repair-drift lokal reparieren / repair locally with --repair-drift"
  else
    record_stage "propagation" "Passed" 0 "Wartungspaket geprueft / maintenance package checked"
  fi
else
  record_stage "propagation" "Skipped" 0 "Propagation wegen Vorbedingung uebersprungen / skipped by prerequisite" \
    "Blockierende Vorbedingung beheben / resolve blocking prerequisite"
fi

if { { [ "$fleet_ready" -eq 1 ] && [ "$LEASE_RECOVERY_READY" -eq 1 ]; } || [ "$CHECK_ONLY" -eq 1 ]; } \
    && { [ "$FINDINGS" -eq 0 ] || [ "$CHECK_ONLY" -eq 1 ]; } \
    && [ "$registry_safe" -eq 1 ] \
    && [ "$LEASE_RECOVERY_READY" -eq 1 ]; then
  CURRENT_STAGE="preset-profiles"
  start_event_phase "preset-profiles" "Preset-Profilprüfung gestartet." "Preset profile check started."
  info "Registry-gesteuerte Preset-Profile pruefen / Check registry-controlled preset profiles"
  findings_before="$FINDINGS"
  handle_preset_profiles
  if [ "$FINDINGS" -gt "$findings_before" ]; then
    record_stage "preset-profiles" "Blocked" 1 "Preset-Profil-Befund / preset profile finding" \
      "Preset-Drift separat beheben / resolve preset drift separately"
  else
    record_stage "preset-profiles" "Passed" 0 "Preset-Profile geprueft / preset profiles checked"
  fi
else
  record_stage "preset-profiles" "Skipped" 0 "Preset-Pruefung wegen Vorbedingung uebersprungen / skipped by prerequisite" \
    "Blockierende Vorbedingung beheben / resolve blocking prerequisite"
fi

if { { [ "$fleet_ready" -eq 1 ] && [ "$LEASE_RECOVERY_READY" -eq 1 ]; } || [ "$CHECK_ONLY" -eq 1 ]; } \
    && { [ "$FINDINGS" -eq 0 ] || [ "$CHECK_ONLY" -eq 1 ]; } \
    && [ "$SCRIPTS_ONLY" -eq 0 ]; then
  CURRENT_STAGE="toolchain"
  start_event_phase "toolchain" "Toolchain-Wartung gestartet." "Toolchain maintenance started."
  info "Maschinen-Toolchain pflegen / Maintain machine toolchain"
  maintenance=(
    bash "${SOURCE_ROOT}/scripts/maintain-agentic-brew-apps.sh"
    --result-file "$TOOLCHAIN_RESULT_FILE"
  )
  if [ "$CHECK_ONLY" -eq 1 ]; then
    maintenance+=(--compare-only)
  elif [ "$DRY_RUN" -eq 1 ]; then
    maintenance+=(--dry-run)
  fi
  optional_deferred=0
  if [ "$INCLUDE_OPTIONAL" -eq 1 ]; then
    if [ "$ALLOW_ADMIN_PROMPTS" -eq 1 ]; then
      maintenance+=(--include-optional)
    else
      optional_deferred=1
      warn "DEFERRED_ADMIN_REQUIRED: optionale Pakete benoetigen aktuelle Admin-Prompt-Autoritaet"
      warn "DEFERRED_ADMIN_REQUIRED: optional packages require current admin-prompt authority"
    fi
  fi
  deferred_linux=0
  if [ "$(uname -s)" = "Linux" ] && [ "$ALLOW_ADMIN_PROMPTS" -ne 1 ] \
      && [ "$CHECK_ONLY" -eq 0 ] && [ "$DRY_RUN" -eq 0 ]; then
    deferred_linux=1
    maintenance+=(--compare-only)
  elif [ "$ALLOW_ADMIN_PROMPTS" -eq 1 ]; then
    maintenance+=(--allow-admin-prompts)
  fi
  toolchain_status=0
  "${maintenance[@]}" || toolchain_status=$?
  if [ "$toolchain_status" -eq 0 ] && [ "$optional_deferred" -eq 0 ]; then
    record_stage "toolchain" "Passed" 0 \
      "Toolchain-Wartung abgeschlossen / toolchain maintenance completed" \
      "N/A" "$TOOLCHAIN_RESULT_FILE"
  elif [ "$toolchain_status" -ge 2 ]; then
    OPERATIONAL_FAILURE=1
    record_stage "toolchain" "Failed" 2 \
      "Toolchain-Vertrag fehlgeschlagen / toolchain contract failed" \
      "Toolchain-Log und Registry prüfen / review toolchain log and registry." \
      "$([ -f "$TOOLCHAIN_RESULT_FILE" ] && printf '%s' "$TOOLCHAIN_RESULT_FILE" || true)"
  elif [ "$deferred_linux" -eq 1 ] || [ "$optional_deferred" -eq 1 ]; then
    warn "DEFERRED_ADMIN_REQUIRED: Linux-Toolchain-Drift wurde nur geprüft."
    warn "DEFERRED_ADMIN_REQUIRED: Linux toolchain drift was compared only."
    FINDINGS=$((FINDINGS + 1))
    record_stage "toolchain" "DeferredAdminRequired" 1 "DEFERRED_ADMIN_REQUIRED" \
      "Mit aktueller Autoritaet erneut ausfuehren / rerun with current authority" \
      "$TOOLCHAIN_RESULT_FILE"
  elif [ "$toolchain_status" -eq 1 ]; then
    FINDINGS=$((FINDINGS + 1))
    record_stage "toolchain" "Blocked" 1 \
      "Required-Toolchain-Drift bleibt offen / required toolchain drift remains" \
      "Toolchain-Befunde beheben / resolve toolchain findings." \
      "$TOOLCHAIN_RESULT_FILE"
  fi
else
  record_stage "toolchain" "Skipped" 0 "Toolchain durch Modus oder Vorbedingung uebersprungen / skipped by mode or prerequisite"
fi

if { { [ "$fleet_ready" -eq 1 ] && [ "$LEASE_RECOVERY_READY" -eq 1 ]; } || [ "$CHECK_ONLY" -eq 1 ]; } \
    && { [ "$FINDINGS" -eq 0 ] || [ "$CHECK_ONLY" -eq 1 ]; } \
    && [ "$SCRIPTS_ONLY" -eq 0 ]; then
  CURRENT_STAGE="model-routing"
  start_event_phase "model-routing" "Lokale Modell-Routing-Prüfung gestartet." "Local model-routing check started."
  MODEL_ROUTING_RESULT_FILE="${HOME_DIR}/.home-baseline/model-routing-status-${RUN_ID}.json"
  mkdir -p -- "$(dirname -- "$MODEL_ROUTING_RESULT_FILE")"
  routing_status=0
  pwsh -NoLogo -NoProfile -File "${SOURCE_ROOT}/scripts/resolve-model-routing.ps1" \
    -Action Status -Harness Auto -RoutingRoot "${SOURCE_ROOT}/.specify/presets" \
    -OutputFormat Json >"$MODEL_ROUTING_RESULT_FILE" || routing_status=$?
  if [ "$routing_status" -eq 0 ]; then
    record_stage "model-routing" "Passed" 0 \
      "Lokale Modellbindungen aktuell / local model bindings current" "N/A"
  else
    FINDINGS=$((FINDINGS + 1))
    record_stage "model-routing" "Blocked" 1 \
      "Lokales Modell-Routing benötigt eine ausdrückliche Aktualisierung / local model routing requires explicit refresh" \
      "speckit.model-routing-refresh mit lokaler Autorität ausführen / run with local authority"
  fi
else
  record_stage "model-routing" "Skipped" 0 \
    "Modell-Routing durch Modus oder Vorbedingung übersprungen / skipped by mode or prerequisite"
fi

# Storage maintenance has its own Git, path, symlink, process, and provider
# barriers. Once the registry contract is valid, unrelated fleet/toolchain
# findings must not prevent this independent disk-safety stage.
if [ "$registry_safe" -eq 1 ] \
    && [ "$SCRIPTS_ONLY" -eq 0 ] && [ "$CLEANUP_PROFILE" != "none" ]; then
  CURRENT_STAGE="storage-cleanup"
  start_event_phase "storage-cleanup" \
    "Storage-Inventur gestartet." "Storage inventory started."
  info "Workspace-Speicher pflegen / Maintain workspace storage"
  storage_status=0
  run_container_phase storage-cleanup || true
  storage_arguments=(
    bash "$STORAGE_MAINTAINER"
    --home-dir "$HOME_DIR"
    --registry "$DOMAIN_REGISTRY"
    --policy "$STORAGE_POLICY"
    --run-id "$RUN_ID"
    --profile "$CLEANUP_PROFILE"
  )
  if [ "$CHECK_ONLY" -eq 0 ] && [ "$DRY_RUN" -eq 0 ]; then
    storage_preview_status=0
    "${storage_arguments[@]}" --result-file "$STORAGE_PREVIEW_RESULT_FILE" --dry-run \
      || storage_preview_status=$?
    if [ "$storage_preview_status" -ge 2 ]; then
      storage_status=2
      STORAGE_RESULT_FILE="$STORAGE_PREVIEW_RESULT_FILE"
    else
      IFS=$'\t' read -r preview_pressure preview_eligible preview_warning_count < <(
        python3 - "$STORAGE_PREVIEW_RESULT_FILE" <<'PY'
import json
import sys

with open(sys.argv[1], encoding="utf-8") as stream:
    report = json.load(stream)
print(
    str(bool(report.get("pressureMode", False))).lower(),
    int(report.get("eligibleBytes", 0)),
    len(report.get("warnings", [])),
    sep="\t",
)
PY
      )
      emit_event phase-progress RUNNING "storage-cleanup" "" \
        "Storage-Vorschau: Profil ${CLEANUP_PROFILE}, Pressure ${preview_pressure}, ${preview_eligible} Bytes bereinigbar." \
        "Storage preview: profile ${CLEANUP_PROFILE}, pressure ${preview_pressure}, ${preview_eligible} reclaimable bytes." \
        "$(printf '{\"profile\":\"%s\",\"pressureMode\":%s,\"eligibleBytes\":%s,\"warningCount\":%s,\"preview\":true}' \
          "$CLEANUP_PROFILE" "$preview_pressure" "$preview_eligible" "$preview_warning_count")"
      update_arguments=("${storage_arguments[@]}" --result-file "$STORAGE_RESULT_FILE")
      [ "$CONFIRM_DEEP_CLEANUP" -eq 1 ] && update_arguments+=(--confirm-deep-cleanup)
      "${update_arguments[@]}" || storage_status=$?
    fi
  else
    storage_arguments+=(--result-file "$STORAGE_RESULT_FILE")
    [ "$CHECK_ONLY" -eq 1 ] && storage_arguments+=(--check-only)
    [ "$DRY_RUN" -eq 1 ] && storage_arguments+=(--dry-run)
    "${storage_arguments[@]}" || storage_status=$?
  fi
  if [ "$storage_status" -ge 2 ]; then
    OPERATIONAL_FAILURE=1
    record_stage "storage-cleanup" "Failed" 2 \
      "Storage-Vertrag fehlgeschlagen / storage contract failed" \
      "Storage-Bericht, Policy und Register prüfen / review storage report, policy, and registry" \
      "" "$STORAGE_RESULT_FILE"
  else
    IFS=$'\t' read -r storage_overall storage_pressure storage_eligible storage_freed storage_warning_count < <(
      python3 - "$STORAGE_RESULT_FILE" <<'PY'
import json
import sys

with open(sys.argv[1], encoding="utf-8") as stream:
    report = json.load(stream)
print(
    report["overallStatus"],
    str(bool(report.get("pressureMode", False))).lower(),
    int(report.get("eligibleBytes", 0)),
    int(report.get("freedBytes", 0)),
    len(report.get("warnings", [])),
    sep="\t",
)
PY
    )
    emit_event phase-progress \
      "$([ "$storage_overall" = "SUCCESS_WITH_WARNINGS" ] && printf WARNING || printf RUNNING)" \
      "storage-cleanup" "" \
      "Storage abgeschlossen: Profil ${CLEANUP_PROFILE}, Pressure ${storage_pressure}, ${storage_eligible} Bytes Kandidaten, ${storage_freed} Bytes freigegeben." \
      "Storage completed: profile ${CLEANUP_PROFILE}, pressure ${storage_pressure}, ${storage_eligible} candidate bytes, ${storage_freed} bytes reclaimed." \
      "$(printf '{\"profile\":\"%s\",\"pressureMode\":%s,\"eligibleBytes\":%s,\"freedBytes\":%s,\"warningCount\":%s}' \
        "$CLEANUP_PROFILE" "$storage_pressure" "$storage_eligible" "$storage_freed" "$storage_warning_count")"
    if [ "$storage_overall" = "SUCCESS_WITH_WARNINGS" ]; then
      NON_BLOCKING_WARNINGS=$((NON_BLOCKING_WARNINGS + 1))
      record_stage "storage-cleanup" "Warning" 0 \
        "Storage-Wartung mit Provider-Warnungen / storage maintenance completed with provider warnings" \
        "Storage-Bericht prüfen / review the storage report" "" "$STORAGE_RESULT_FILE"
    else
      record_stage "storage-cleanup" "Passed" 0 \
        "Storage-Wartung abgeschlossen / storage maintenance completed" \
        "N/A" "" "$STORAGE_RESULT_FILE"
    fi
  fi
else
  record_stage "storage-cleanup" "Skipped" 0 \
    "Storage-Wartung durch Profil, Modus oder Vorbedingung übersprungen / skipped by profile, mode, or prerequisite"
fi

if [ "$FINDINGS" -eq 0 ]; then
  CURRENT_STAGE="verification"
  start_event_phase "final" "Abschlussprüfung gestartet." "Final verification started."
  info "Abschlusspruefung / Final verification"
  if [ "$DRY_RUN" -eq 1 ]; then
    findings_before="$FINDINGS"
    run_home_sync_check || true
    if [ "$FINDINGS" -gt "$findings_before" ]; then
      record_stage "home-sync" "Blocked" 1 "Home-Sync-Drift vorhergesagt / home sync drift predicted" \
        "Echten Home-Sync nach dem Merge ausfuehren / run actual home sync after merge"
    fi
  else
    run_home_sync_check
    run_propagation_check
  fi
  check_repository "$SOURCE_ROOT" "Level-0" || true
  while IFS=$'\t' read -r level repo; do
    [ -n "$repo" ] || continue
    check_repository "$repo" "Level-${level}" "$REPAIR_APPLIED" || true
  done < <(discover_repositories)
  if [ "$DRY_RUN" -eq 1 ] && [ "$PREVIEW_DRIFT" -eq 1 ]; then
    FINDINGS=$((FINDINGS + 1))
  fi
fi

CURRENT_STAGE="final"
if [ "$OPERATIONAL_FAILURE" -gt 0 ]; then
  finalize_run Failed 2 \
    "Wartung mit Betriebsfehler beendet / maintenance ended with an operational failure" \
    "Letzte Stufe und Log prüfen / review last stage and log."
  warn "Wartung mit Betriebsfehler beendet / maintenance ended with an operational failure"
  printf 'Report / Bericht: %s\n' "$REPORT_FILE"
  exit 2
fi
if [ "$FINDINGS" -gt 0 ]; then
  finalize_run Blocked 1 \
    "Wartung mit offenen Befunden / maintenance has open findings" \
    "Befunde im Bericht beheben / resolve report findings"
  warn "Wartung mit ${FINDINGS} offenem Befund beendet / maintenance ended with open finding(s)"
  printf 'Report / Bericht: %s\n' "$REPORT_FILE"
  exit 1
fi
if [ "$REPAIR_APPLIED" -eq 1 ]; then
  finalize_run Warning 3 \
    "Drift lokal repariert / drift repaired locally" \
    "Aenderungen separat pruefen / review changes separately"
  warn "Drift wurde lokal repariert. Betroffene Repositories separat pruefen, committen und pushen."
  warn "Drift was repaired locally. Review, commit, and push affected repositories separately."
  exit 3
fi
if [ "$NON_BLOCKING_WARNINGS" -gt 0 ]; then
  finalize_run Warning 0 \
    "Wartung mit nicht blockierenden Warnungen abgeschlossen / maintenance completed with non-blocking warnings" \
    "Storage-Bericht prüfen / review the storage report"
  warn "Wartung mit nicht blockierenden Storage-Warnungen abgeschlossen / completed with non-blocking storage warnings"
  printf 'Report / Bericht: %s\n' "$REPORT_FILE"
  exit 0
fi

finalize_run Passed 0 "Wartung abgeschlossen / maintenance completed" "N/A"
ok "Wartung abgeschlossen / maintenance completed"
printf 'Report / Bericht: %s\n' "$REPORT_FILE"
