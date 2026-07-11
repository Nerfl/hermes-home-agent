#!/usr/bin/env bash
set -eu

MODE="${1:---dry-run}"
TARGET="${HERMES_HOME:-}"

case "$MODE" in
  --help|-h)
    printf 'Usage: %s [--dry-run|--help]\n' "$0"
    printf '%s\n' '--dry-run  Show safety checks without deleting anything.'
    printf '%s\n' '--help     Show this help.'
    ;;
  --dry-run)
    printf '%s\n' 'Hermes Home Agent public template never removes files automatically.'
    if [ -z "$TARGET" ] || [ "$TARGET" = "/" ]; then
      printf '%s\n' 'Path guard: no safe target path was supplied; nothing can be removed.'
    else
      printf 'Path guard: target is %s; no action will be performed.\n' "$TARGET"
    fi
    printf '%s\n' 'No action was performed.'
    ;;
  *)
    printf 'Usage: %s [--dry-run|--help]\n' "$0" >&2
    exit 2
    ;;
esac
