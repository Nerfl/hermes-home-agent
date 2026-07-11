#!/usr/bin/env python3
"""Quiet public watch template.

A real deployment can persist state and connect stdout to a local notifier.
This template intentionally reports only sanitized local checks.
"""
from __future__ import annotations

import shutil


def main() -> int:
    usage = shutil.disk_usage("/")
    percent = usage.used / usage.total * 100 if usage.total else 100
    if percent >= 90:
        print("🚨 Хранилище Xiaomi Mi 11 заполнено критически")
    elif percent >= 80:
        print("⚠️ На Xiaomi Mi 11 заканчивается свободное место")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
