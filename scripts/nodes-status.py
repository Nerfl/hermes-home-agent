#!/usr/bin/env python3
"""Generic read-only TCP monitor using sanitized local server configuration."""
from __future__ import annotations

import json
import os
import socket
from pathlib import Path

CONFIG = Path(os.environ.get("SERVERS_CONFIG", "examples/servers.example.json"))


def main() -> int:
    try:
        servers = json.loads(CONFIG.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        print("⚠️ Конфигурация серверов не найдена")
        return 0
    for server in servers if isinstance(servers, list) else []:
        name = server.get("name", "без имени")
        host = server.get("host")
        port = server.get("port")
        if not isinstance(host, str) or not isinstance(port, int):
            print(f"⚠️ Пропущен шаблон сервера: {name}")
            continue
        try:
            with socket.create_connection((host, port), timeout=5):
                print(f"🟢 Доступен: {name}")
        except OSError:
            print(f"🔴 Недоступен: {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
