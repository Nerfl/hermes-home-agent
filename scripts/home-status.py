#!/usr/bin/env python3
"""Small public host report with safe local defaults."""
from __future__ import annotations

import os
import shutil


def fmt(value: int) -> str:
    amount = float(value)
    units = ("Б", "КиБ", "МиБ", "ГиБ", "ТиБ")
    index = 0
    while amount >= 1024 and index < len(units) - 1:
        amount /= 1024
        index += 1
    return f"{amount:.1f}".replace(".", ",") + f" {units[index]}"


def main() -> int:
    usage = shutil.disk_usage("/")
    percent = usage.used / usage.total * 100 if usage.total else 0
    print("🏠 Hermes Home — состояние системы")
    print(f"💾 Хранилище: занято {fmt(usage.used)} из {fmt(usage.total)} ({percent:.1f}%)".replace(".", ","))
    print(f"Свободно: {fmt(usage.free)}")
    print(f"🌍 VPN: ожидается {os.environ.get('EXPECTED_VPN_COUNTRY', 'NL')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
