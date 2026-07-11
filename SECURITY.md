# Security Policy

Hermes Home Agent is a personal automation template. Treat every deployment as a real security project.

## Never publish

- `.env` or any file containing real values;
- `auth.json`, OAuth credentials or Codex data;
- an unredacted `config.yaml`;
- `rclone.conf`;
- backup archives, logs, session files, state, memory or caches;
- Telegram Bot Tokens, API keys, passwords, `SECRET_KEY` values, webhook secrets or private keys;
- real Telegram IDs, domains, server names, IP addresses or node ports.

## Safe defaults

- Use a separate Telegram bot for this project.
- Keep the Telegram allowlist explicit and minimal.
- Store secret files with permissions `600`.
- Use placeholders such as `YOUR_TELEGRAM_BOT_TOKEN`, `YOUR_NODE_HOST` and `YOUR_DOMAIN`.
- Review the full Git history before publication.
- Rotate credentials immediately if they were ever committed.
- Keep monitoring read-only and scheduled checks deterministic.

## Reporting

Do not place secrets, tokens or real private configuration in Issues or Pull Requests. Rotate first, then report the issue without including the sensitive value.
