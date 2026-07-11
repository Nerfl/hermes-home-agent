#!/usr/bin/env bash
set -eu

MODE="${1:---check}"
BACKUP_DIRECTORY="${BACKUP_DIRECTORY:-YOUR_BACKUP_DIRECTORY}"
case "$MODE" in
  --check)
    if [ "$BACKUP_DIRECTORY" = "YOUR_BACKUP_DIRECTORY" ]; then
      printf '%s\n' '⚠️ Configure BACKUP_DIRECTORY locally before using backups.'
    elif [ -d "$BACKUP_DIRECTORY" ]; then
      printf '💾 Backup directory is available: %s\n' "$BACKUP_DIRECTORY"
    else
      printf '%s\n' '⚠️ Backup directory was not found.'
    fi
    printf '%s\n' 'Read-only check; no archive was created or deleted.'
    ;;
  --dry-run)
    printf '%s\n' 'Dry run: an explicit local allowlist would be required.'
    printf '%s\n' 'No archive or configuration would be changed.'
    ;;
  *)
    printf 'Usage: %s [--check|--dry-run]\n' "$0" >&2
    exit 2
    ;;
esac
