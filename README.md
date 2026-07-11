# Hermes Home Agent

> Give your old Android phone a second life as a reliable personal AI agent.

[![Latest Release](https://img.shields.io/github/v/release/Nerfl/hermes-home-agent?display_name=tag&sort=semver)](https://github.com/Nerfl/hermes-home-agent/releases/latest) [![MIT License](https://img.shields.io/github/license/Nerfl/hermes-home-agent)](https://github.com/Nerfl/hermes-home-agent/blob/main/LICENSE) [![Validate public project](https://github.com/Nerfl/hermes-home-agent/actions/workflows/validate.yml/badge.svg)](https://github.com/Nerfl/hermes-home-agent/actions/workflows/validate.yml) [![Security check](https://github.com/Nerfl/hermes-home-agent/actions/workflows/security-check.yml/badge.svg)](https://github.com/Nerfl/hermes-home-agent/actions/workflows/security-check.yml) [![Android](https://img.shields.io/badge/Android-3DDC84?logo=android&logoColor=white)](#architecture) [![Termux](https://img.shields.io/badge/Termux-000000)](#quick-start) [![Debian](https://img.shields.io/badge/Debian-A81D33?logo=debian&logoColor=white)](#architecture) [![ARM64](https://img.shields.io/badge/ARM64-aarch64-0091BD)](#architecture)

![Hermes Home Agent running on Android with Termux, Debian and Telegram](docs/images/hermes-home-agent-cover.png)

**Русская версия: [README_RU.md](README_RU.md)**

```text
Old Android Phone
        → Always-On AI Agent
        → Telegram Control
        → Monitoring
        → Backups
        → Automation
```

## Why Hermes Home Agent?

A capable old phone can become a quiet home computer. Hermes Home Agent combines Android tools with a Debian userland and Hermes Agent so one device can provide useful reports, safe notifications and repeatable automation.

This repository is a clean public template. It does not contain a live installation, credentials or private infrastructure. Replace `YOUR_*` placeholders only in local files.

## Features

| Area | Current public scope |
|---|---|
| Platform | Android, Termux, Termux:Boot and Debian through `proot-distro` |
| Agent | Hermes Gateway running without systemd |
| Control | Telegram with an explicit allowlist |
| Device | Battery, temperature, power and health through Termux:API |
| Host | Memory and storage reports |
| Network | Internet check and VPN exit-country check |
| Services | Generic TCP-port monitoring for configured servers |
| Backups | Local archive creation and integrity checks |
| Automation | Hermes cron jobs with `no_agent=true` |
| Notifications | Quiet when healthy; alert and recovery messages when state changes |
| Language | Russian user-facing reports |

## Architecture

```mermaid
flowchart TD
    A[Android phone] --> B[Termux]
    B --> C[Termux:Boot]
    C --> D[Debian via proot-distro]
    D --> E[Hermes Agent]
    E --> F[Telegram]
    D --> G[Read-only monitors]
    G --> H[Local backups]
```

## Screenshots

These real demonstration reports show the public, read-only monitoring views without private infrastructure details.

<table>
<tr>
<td align="center" width="50%"><a href="docs/images/screenshots/home-dashboard.png"><img src="docs/images/screenshots/home-dashboard.png" alt="Home Dashboard" width="100%"></a><br><strong>Home Dashboard</strong><br><sub>Gateway, resources, VPN availability, backups and monitoring at a glance.</sub></td>
<td align="center" width="50%"><a href="docs/images/screenshots/infrastructure-monitoring.png"><img src="docs/images/screenshots/infrastructure-monitoring.png" alt="Infrastructure Monitoring" width="100%"></a><br><strong>Infrastructure Monitoring</strong><br><sub>Location-level availability and latency for monitored TCP services.</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="docs/images/screenshots/device-health.png"><img src="docs/images/screenshots/device-health.png" alt="Device Health" width="100%"></a><br><strong>Device Health</strong><br><sub>Battery, temperature, memory, storage, connectivity and Gateway status.</sub></td>
<td align="center" width="50%"><a href="docs/images/screenshots/automation-backups.png"><img src="docs/images/screenshots/automation-backups.png" alt="Automation and Backups" width="100%"></a><br><strong>Automation &amp; Backups</strong><br><sub>Scheduled backup validation and quiet monitoring intervals.</sub></td>
</tr>
</table>

See [docs/SCREENSHOTS.md](docs/SCREENSHOTS.md) for the documentation index.

## Quick Start

```bash
cp .env.example .env
chmod 600 .env
python3 scripts/home-status.py
python3 scripts/battery-status.py
python3 scripts/nodes-status.py
```

The examples intentionally use placeholders. Configure local values before connecting Telegram or remote servers.

## Installation

Read the complete guides in this order:

1. [Installation](docs/INSTALL.md)
2. [Architecture](docs/ARCHITECTURE.md)
3. [Termux setup](docs/INSTALL.md#termux)
4. [Telegram setup](docs/INSTALL.md#telegram)
5. [Security](docs/SECURITY.md)

The public `scripts/install.sh` supports `--check` and `--dry-run`, but it is not run automatically by this repository.

## Commands

```bash
python3 scripts/home-status.py
python3 scripts/battery-status.py
python3 scripts/nodes-status.py
python3 scripts/system-watch.py
bash scripts/backup.sh --check
bash scripts/install.sh --check
bash scripts/install.sh --dry-run
```

## Telegram control

Use a separate bot and an explicit allowlist. Keep `TELEGRAM_BOT_TOKEN` only in a local `.env` file. Ordinary report users should not be administrators.

## Backups

Backups are local, explicit and private. Validate archives without printing their contents. Never commit archives or backup directories.

## Monitoring

The public templates cover memory, storage, battery, temperature, Internet reachability, VPN country, generic TCP nodes and backup freshness. Scheduled checks should be deterministic and use `no_agent=true` when running through Hermes cron.

## Project structure

```text
scripts/      Clean standalone monitoring templates
skills/       Public instructions for Hermes skills
examples/     Sanitized configuration examples
docs/         Installation, security and project history
tests/        Public-tree checks
.github/      CI validation and security workflows
```

## Roadmap

See [ROADMAP.md](ROADMAP.md). Planned items are clearly marked as future work and are not presented as current features.

## Thanks

Thanks to the Android, Termux, Debian, Hermes Agent, Telegram and open-source communities.

If this project helps you, please consider giving it a star on GitHub after publication.

## License

MIT License. See [LICENSE](LICENSE).
