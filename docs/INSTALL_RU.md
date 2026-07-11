# Установка

Инструкция создаёт чистую локальную установку. Она не предполагает копирование рабочей директории Hermes в Git-репозиторий.

## Требования

- Android-смартфон с поддерживаемым Termux;
- Termux:Boot для необязательного автозапуска;
- Debian, созданный через `proot-distro`;
- Python 3 и стандартные shell-инструменты;
- Hermes Agent, установленный по официальной документации;
- отдельный Telegram-бот;
- интернет для проверок внешних сервисов.

## Termux

Установите Termux и при необходимости Termux:API. Сначала проверьте Android-команды вручную, затем добавляйте launcher автозапуска.

## Debian

Создайте и войдите в Debian через `proot-distro`. Установите Hermes Agent внутри Debian. Проект не предполагает systemd: используйте фактический launcher вашей среды.

## Локальная конфигурация

```bash
cp .env.example .env
chmod 600 .env
```

Замените шаблоны только локально. `.env` нельзя добавлять в Git.

## Telegram

Создайте отдельного бота, храните токен в `.env` и задайте явный allowlist. Не включайте allow-all. Подробности — в [настройках Telegram](INSTALL.md#telegram).

## Ручные проверки

```bash
python3 scripts/home-status.py
python3 scripts/battery-status.py
python3 scripts/nodes-status.py
python3 scripts/system-watch.py
bash scripts/backup.sh --check
```

## Cron

Используйте cron Hermes с `no_agent=true` для детерминированных скриптов. Сначала убедитесь, что штатные запуски тихие, а ошибки понятны.
