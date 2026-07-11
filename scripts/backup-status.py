#!/usr/bin/env python3
"""Read-only status for a private local backup directory."""
from __future__ import annotations

import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

PATTERN = re.compile(r"^hermes-backup-(\d{4}-\d{2}-\d{2}-\d{6})-UTC\.tar\.gz$")


def main() -> int:
    directory = Path(os.environ.get("BACKUP_DIRECTORY", "YOUR_BACKUP_DIRECTORY"))
    if not directory.is_dir():
        print("💾 Резервная директория не найдена")
        return 0
    valid = []
    for path in directory.iterdir():
        match = PATTERN.fullmatch(path.name)
        if not match or not path.is_file():
            continue
        check = subprocess.run(["tar", "-tzf", str(path)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
        if check.returncode == 0:
            created = datetime.strptime(match.group(1), "%Y-%m-%d-%H%M%S").replace(tzinfo=timezone.utc)
            valid.append((created, path))
    if not valid:
        print("⚠️ Исправная резервная копия не найдена")
        return 0
    created, path = max(valid)
    print(f"✅ Последняя копия: {created.strftime('%d.%m.%Y в %H:%M UTC')}")
    print(f"📦 Размер: {path.stat().st_size} байт")
    print("✅ Проверка: архив исправен")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
