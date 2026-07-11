#!/usr/bin/env python3
"""Read-only battery report template for Termux:API."""
from __future__ import annotations

import json
import subprocess

COMMAND = "/data/data/com.termux/files/usr/bin/termux-battery-status"


def main() -> int:
    try:
        result = subprocess.run([COMMAND], capture_output=True, text=True, timeout=15, check=False)
        data = json.loads(result.stdout) if result.returncode == 0 else {}
    except (OSError, subprocess.TimeoutExpired, json.JSONDecodeError):
        data = {}
    if not isinstance(data, dict) or not data:
        print("⚠️ Данные Termux:API временно недоступны")
        return 0
    temperature = data.get("temperature", "нет данных")
    if isinstance(temperature, float):
        temperature = f"{temperature:.1f}".replace(".", ",")
    print("🔋 Xiaomi Mi 11 — батарея")
    print(f"🔋 Заряд: {data.get('percentage', 'нет данных')} %")
    print(f"🌡 Температура: {temperature} °C")
    print(f"⚡ Питание: {data.get('plugged', 'нет данных')}")
    print(f"❤️ Состояние: {data.get('health', 'неизвестно')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
