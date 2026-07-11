#!/usr/bin/env bash
set -eu

MODE="${1:---check}"
ARCH="$(uname -m 2>/dev/null || true)"
OS="$(uname -o 2>/dev/null || uname -s 2>/dev/null || true)"
HAS_ANDROID=0
HAS_TERMUX=0
HAS_PROOT=0
[ -d /system/bin ] && HAS_ANDROID=1 || true
[ -n "${TERMUX_VERSION:-}" ] && HAS_TERMUX=1 || true
command -v termux-battery-status >/dev/null 2>&1 && HAS_TERMUX=1 || true
command -v proot-distro >/dev/null 2>&1 && HAS_PROOT=1 || true

case "$MODE" in
  --help|-h)
    printf 'Usage: %s [--check|--dry-run|--help]\n' "$0"
    printf '%s\n' '--check    Read-only environment detection.'
    printf '%s\n' '--dry-run  Show planned checks without changing files.'
    printf '%s\n' '--help     Show this help.'
    ;;
  --check)
    printf 'Hermes Home Agent installation check\n'
    printf 'architecture=%s\n' "${ARCH:-unknown}"
    printf 'os=%s\n' "${OS:-unknown}"
    printf 'android=%s\n' "$HAS_ANDROID"
    printf 'termux_api=%s\n' "$HAS_TERMUX"
    printf 'proot_distro=%s\n' "$HAS_PROOT"
    printf 'This command is read-only.\n'
    ;;
  --dry-run)
    printf 'Dry run only: no files, packages or Hermes settings will be changed.\n'
    printf 'Expected architecture: aarch64\n'
    printf 'Expected placeholders: YOUR_TELEGRAM_BOT_TOKEN, YOUR_BACKUP_DIRECTORY\n'
    ;;
  *)
    printf 'Usage: %s [--check|--dry-run]\n' "$0" >&2
    exit 2
    ;;
esac
