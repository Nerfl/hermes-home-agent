# Installation

This guide creates a clean local deployment. It never asks you to copy a live Hermes home directory into a repository.

## Prerequisites

- Android phone with a supported Termux installation;
- Termux:Boot for optional autostart;
- Debian created with `proot-distro`;
- Python 3 and standard shell tools;
- Hermes Agent installed according to its official documentation;
- a separate Telegram bot;
- network access for the parts that check external services.

## Termux

Install Termux and, if battery reporting is needed, Termux:API. Test the Android commands manually before adding any boot launcher.

## Debian

Create and enter a Debian container using `proot-distro`. Install Hermes Agent inside Debian. This project does not assume systemd; use the actual launcher available in your environment.

## Local configuration

```bash
cp .env.example .env
chmod 600 .env
```

Replace placeholders locally. Never commit `.env`.

## Telegram

Create a separate bot, keep its token in `.env`, and configure an explicit allowlist. Do not enable allow-all access. See [Telegram setup](INSTALL.md#telegram).

## Manual tests

```bash
python3 scripts/home-status.py
python3 scripts/battery-status.py
python3 scripts/nodes-status.py
python3 scripts/system-watch.py
bash scripts/backup.sh --check
```

## Telegram

Only after local tests pass, connect the bot to Hermes. Keep report users separate from administrators.

## Cron

Use Hermes cron with `no_agent=true` for deterministic scripts. Schedule only after confirming that normal runs are quiet and failures are understandable.
