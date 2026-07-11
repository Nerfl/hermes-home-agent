# Public backup-status skill

Run `python3 scripts/backup-status.py` to inspect a local backup directory without creating or deleting archives.

Validate archives silently with `tar -tzf`, show only metadata and a generic validation result, and never print archive members.
