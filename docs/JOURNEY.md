# Project journey

This project started with a simple idea: give a Xiaomi Mi 11 a useful second life as a home AI experiment.

## Termux and Termux:Boot

Termux provided the Android-side shell. Termux:Boot later provided the place for a carefully tested launcher after manual startup was understood.

## Debian and the systemd limitation

Debian through `proot-distro` gave the project a predictable Linux userland. Because the environment did not provide the expected systemd service model, the Gateway was launched through the external Android-to-Debian chain instead.

## Hermes Gateway and Telegram

Hermes became the agent layer, and Telegram became the practical remote interface. Authorization problems made the security lesson clear: use an explicit allowlist, keep administrators separate and never enable allow-all access.

## Personality and memory

A home agent needs a consistent personality and useful context, but private `SOUL.md`, `USER.md`, memory and sessions must never be copied into a public repository. The public examples show only generic principles.

## Monitoring

Battery monitoring grew from Termux:API data. System monitoring added memory, storage, Internet reachability and VPN-route checks. Server monitoring became a generic TCP checker with placeholders instead of private infrastructure.

## Local backups and daily reports

Local Hermes backups and archive validation protect the working setup. A consolidated daily report brings Gateway, nodes, storage, memory, VPN and battery information into one place. Quiet `no_agent=true` jobs avoid an LLM call for routine checks.

## Access hardening and Russian reports

Telegram access was tightened with a small allowlist. User-facing reports were then translated into Russian while technical identifiers remained intact.

## Security audit

The project was audited for permissions, network exposure, Telegram authorization, backup contents and secret-like references. The public version is deliberately rebuilt from sanitized templates rather than copied from the live installation.

This is an honest snapshot of the working ideas, not a claim that every roadmap feature already exists.
