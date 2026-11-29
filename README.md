# Лабораторная работа 1. Сбор параметров ОС

## Описание

Скрипт `my_script.py` определяет, в какой операционной системе он запущен
(Windows, Linux или macOS), собирает параметры этой ОС и записывает результат
в файл `system_info.json`.

Используются только стандартные модули Python (`platform`, `os`, `sys`,
`socket`, `shutil`, `locale`, `time`, `json`, `ctypes`, `pathlib`, `datetime`).
Внешние модули не нужны. Стандартные утилиты ОС (`systeminfo`, `uname`,
`sw_vers` и т. п.) не вызываются.

## Запуск

```
python my_script.py
```

## Собираемые параметры

| Группа | Параметр | Описание |
|---|---|---|
| — | `collected_at` | дата и время сбора |
| `os` | `name`, `system`, `release`, `version`, `build` | название, версия и сборка ОС |
| `hardware` | `architecture`, `processor`, `cpu_count` | архитектура, процессор, число логических ядер |
| `hardware` | `total_ram_bytes` | объём оперативной памяти |
| `hardware.disk` | `path`, `total_bytes`, `used_bytes`, `free_bytes` | размер и занятость системного диска |
| `network` | `hostname` | имя компьютера |
| `user` | `username`, `home_dir` | имя пользователя и домашний каталог |
| `settings` | `locale`, `timezone`, `utc_offset_seconds`, `file_system_encoding` | локаль, часовой пояс, кодировка ФС |
| `python` | `version`, `implementation`, `executable` | версия и путь интерпретатора |

## Результат

Файл `system_info.json` создаётся в папке со скриптом.
