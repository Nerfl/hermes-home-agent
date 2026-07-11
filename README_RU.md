# Hermes Home Agent

> Дайте старому Android-смартфону вторую жизнь как надёжному персональному AI-агенту.

**Английская версия: [README.md](README.md)**

![Hermes Home Agent — домашний ИИ-агент на Android, Termux, Debian и Telegram](docs/images/hermes-home-agent-cover.png)

```text
Старый Android-смартфон
        → Круглосуточный AI-агент
        → Управление через Telegram
        → Мониторинг
        → Резервные копии
        → Автоматизация
```

## Почему Hermes Home Agent?

Хороший старый смартфон может стать тихим домашним компьютером. Hermes Home Agent объединяет инструменты Android, Debian-среду и Hermes Agent, чтобы одно устройство могло формировать отчёты, отправлять безопасные уведомления и выполнять повторяемую автоматизацию.

Это чистый публичный шаблон. В нём нет рабочей установки, credentials или частной инфраструктуры. Значения `YOUR_*` заменяются только в локальных файлах.

## Возможности текущей версии

| Область | Что действительно поддерживается |
|---|---|
| Платформа | Android, Termux, Termux:Boot и Debian через `proot-distro` |
| Агент | Hermes Gateway без systemd |
| Управление | Telegram с явным allowlist |
| Устройство | Заряд, температура, питание и состояние батареи через Termux:API |
| Система | Отчёты о памяти и хранилище |
| Сеть | Проверка интернета и страны VPN-маршрута |
| Сервисы | Универсальная проверка TCP-портов настроенных серверов |
| Резервные копии | Локальное создание и проверка архивов |
| Автоматизация | Cron-задачи Hermes с `no_agent=true` |
| Уведомления | Тишина при норме, сообщения при проблеме и восстановлении |
| Язык | Русскоязычные пользовательские отчёты |

## Архитектура

```text
Android
  ↓
Termux
  ↓
Termux:Boot
  ↓
Debian через proot-distro
  ↓
Hermes Agent
  ↓
Telegram
```

## Скриншоты

Эти реальные демонстрационные отчёты показывают публичные read-only-представления мониторинга без деталей частной инфраструктуры.

<table>
<tr>
<td align="center" width="50%"><a href="docs/images/screenshots/home-dashboard.png"><img src="docs/images/screenshots/home-dashboard.png" alt="Общая панель" width="100%"></a><br><strong>Общая панель</strong><br><sub>Gateway, ресурсы, VPN, резервные копии и мониторинг в одном отчёте.</sub></td>
<td align="center" width="50%"><a href="docs/images/screenshots/infrastructure-monitoring.png"><img src="docs/images/screenshots/infrastructure-monitoring.png" alt="Мониторинг инфраструктуры" width="100%"></a><br><strong>Мониторинг инфраструктуры</strong><br><sub>Доступность и задержка TCP-сервисов по локациям.</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="docs/images/screenshots/device-health.png"><img src="docs/images/screenshots/device-health.png" alt="Состояние устройства" width="100%"></a><br><strong>Состояние устройства</strong><br><sub>Батарея, температура, память, хранилище, интернет и Gateway.</sub></td>
<td align="center" width="50%"><a href="docs/images/screenshots/automation-backups.png"><img src="docs/images/screenshots/automation-backups.png" alt="Автоматизация и резервные копии" width="100%"></a><br><strong>Автоматизация и резервные копии</strong><br><sub>Плановая проверка архивов и тихий мониторинг по расписанию.</sub></td>
</tr>
</table>

Подробности — в [docs/SCREENSHOTS.md](docs/SCREENSHOTS.md).

## Быстрый старт

```bash
cp .env.example .env
chmod 600 .env
python3 scripts/home-status.py
python3 scripts/battery-status.py
python3 scripts/nodes-status.py
```

Примеры намеренно используют шаблоны. Перед подключением Telegram или удалённых серверов настройте локальные значения.

## Установка

Читайте инструкции в таком порядке:

1. [Установка](docs/INSTALL_RU.md)
2. [Архитектура](docs/ARCHITECTURE.md)
3. [Telegram](docs/INSTALL_RU.md#telegram)
4. [Мониторинг](docs/FEATURES.md)
5. [Безопасность](docs/SECURITY.md)

Публичный `scripts/install.sh` поддерживает `--check` и `--dry-run`, но автоматически не запускается.

## Команды

```bash
python3 scripts/home-status.py
python3 scripts/battery-status.py
python3 scripts/nodes-status.py
python3 scripts/system-watch.py
bash scripts/backup.sh --check
bash scripts/install.sh --check
bash scripts/install.sh --dry-run
```

## Telegram

Используйте отдельного бота и явный allowlist. Храните `TELEGRAM_BOT_TOKEN` только в локальном `.env` с правами `600`. Обычным пользователям отчётов не нужны административные права.

## Резервные копии

Резервные копии должны быть локальными, явными и приватными. Проверяйте архивы, не печатая их содержимое. Не добавляйте архивы и каталоги backup в Git.

## Мониторинг

Публичные шаблоны охватывают память, хранилище, батарею, температуру, доступность интернета, страну VPN, TCP-ноды и актуальность резервной копии. Плановые проверки должны быть детерминированными и использовать `no_agent=true` при запуске через Hermes cron.

## Структура проекта

```text
scripts/      Очищенные самостоятельные скрипты мониторинга
skills/       Публичные инструкции для навыков Hermes
examples/     Санитизированные примеры конфигурации
docs/         Установка, безопасность и история проекта
tests/        Проверки публичного дерева
.github/      CI-проверки и security workflow
```

## Планы развития

Будущие функции перечислены в [ROADMAP.md](ROADMAP.md) и не выдаются за уже работающие.

## Благодарности

Спасибо сообществам Android, Termux, Debian, Hermes Agent, Telegram и open-source.

Если проект окажется полезен, после публикации поставьте ему звезду на GitHub.

## Лицензия

MIT License. Подробности — в [LICENSE](LICENSE).
