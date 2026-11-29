"""Лабораторная работа 1.

Скрипт определяет ОС, собирает её параметры (только стандартные модули Python,
без вызова утилит ОС) и записывает результат в JSON-файл.

Запуск: python my_script.py
"""

import ctypes
import json
import locale
import os
import platform
import shutil
import socket
import sys
import time
from datetime import datetime
from pathlib import Path

OUTPUT_FILE = Path(__file__).resolve().parent / "system_info.json"


def detect_os() -> str:
    """Возвращает 'Windows', 'Linux' или 'macOS'."""
    system = platform.system()
    if system == "Darwin":
        return "macOS"
    if system in ("Windows", "Linux"):
        return system
    raise RuntimeError(f"Неподдерживаемая ОС: {system}")


def get_total_ram(os_name: str):
    """Объём оперативной памяти в байтах (без утилит ОС)."""
    try:
        if os_name == "Windows":
            class MemoryStatus(ctypes.Structure):
                _fields_ = [
                    ("dwLength", ctypes.c_ulong),
                    ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong),
                    ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong),
                    ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong),
                    ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("sullAvailExtendedVirtual", ctypes.c_ulonglong),
                ]

            status = MemoryStatus()
            status.dwLength = ctypes.sizeof(MemoryStatus)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status))
            return status.ullTotalPhys
        return os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES")
    except Exception:
        return None


def get_disk_info() -> dict:
    root = os.path.abspath(os.sep)
    usage = shutil.disk_usage(root)
    return {
        "path": root,
        "total_bytes": usage.total,
        "used_bytes": usage.used,
        "free_bytes": usage.free,
    }


def collect_info(os_name: str) -> dict:
    if os_name == "macOS":
        os_version = platform.mac_ver()[0]
    elif os_name == "Windows":
        os_version = platform.win32_ver()[1]
    else:
        os_version = platform.release()

    return {
        "collected_at": datetime.now().isoformat(timespec="seconds"),
        "os": {
            "name": os_name,
            "system": platform.system(),
            "release": platform.release(),
            "version": os_version,
            "build": platform.version(),
        },
        "hardware": {
            "architecture": platform.machine(),
            "processor": platform.processor(),
            "cpu_count": os.cpu_count(),
            "total_ram_bytes": get_total_ram(os_name),
            "disk": get_disk_info(),
        },
        "network": {
            "hostname": socket.gethostname(),
        },
        "user": {
            "username": os.path.basename(os.path.expanduser("~")),
            "home_dir": str(Path.home()),
        },
        "settings": {
            "locale": locale.getlocale()[0],
            "timezone": time.tzname[0],
            "utc_offset_seconds": -time.timezone,
            "file_system_encoding": sys.getfilesystemencoding(),
        },
        "python": {
            "version": platform.python_version(),
            "implementation": platform.python_implementation(),
            "executable": sys.executable,
        },
    }


def main() -> None:
    os_name = detect_os()
    print(f"Обнаружена ОС: {os_name}")

    info = collect_info(os_name)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(info, f, ensure_ascii=False, indent=4)

    print(f"Результат записан в файл: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
