# Security

Use this checklist before local deployment and again before publication:

- separate bot and explicit Telegram allowlist;
- no allow-all access;
- `.env` with mode `600`;
- no secrets in command-line arguments;
- no private files copied into the repository;
- read-only monitors by default;
- short timeouts and bounded retries;
- archive validation without printing archive members;
- no logs, sessions, memories or state in Git;
- full Git-history review before publication;
- credential rotation after any exposure.

The public tree intentionally uses placeholders and document-only IP ranges. See `SECURITY.md` for the publication policy.
