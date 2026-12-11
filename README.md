# AgyPatch

<p>
  <a href="https://github.com/awavvy/AgyPatch/releases/latest"><img src="https://img.shields.io/github/v/release/awavvy/AgyPatch?style=flat-square&color=6366f1" alt="Release" /></a>
  <img src="https://img.shields.io/badge/platform-Windows-0078D6?style=flat-square&logo=windows&logoColor=white" alt="Windows" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-22c55e?style=flat-square" alt="License" /></a>
</p>

**English** | [Русский](#-русский)

Utility for checking status, patching, and rolling back eligibility gates in **Antigravity** applications.

### Features

- **FastFetch-style header** with the original Antigravity logo and live status of all components.
- **Interactive menu** with arrow-key navigation (↑ / ↓, Enter, Esc/q).
- **Batch mode** (*Patch All*) to process all detected applications at once.
- **Safe rollback**: creates a .agybak backup before patching so you can restore the original file anytime.

### Supported Targets

| Target | Description |
|---|---|
| **Agy IDE** | Antigravity IDE desktop application |
| **Agy 2.0 (Manager)** | Antigravity 2.0 Manager |
| **Antigravity CLI** | Command-line interface |
| **Antigravity Ext.** | VS Code Extension |

### Usage

1. Download AgyPatch-v1.00.exe from the [Releases](https://github.com/awavvy/AgyPatch/releases/latest) page.
2. Run AgyPatch-v1.00.exe (the utility will request Administrator privileges and open the interactive menu).
3. Use arrow keys to select a target or **Patch All**, or restore from .agybak if needed.

---

## 🇷🇺 Русский

Утилита для проверки статуса, патчинга и отката проверок доступности (*eligibility gates*) в приложениях **Antigravity**.

### Возможности

- **FastFetch-шапка** с оригинальным логотипом Antigravity и текущим статусом всех компонентов.
- **Интерактивное меню** с навигацией стрелочками (↑ / ↓, Enter, Esc/q).
- **Пакетный режим** (*Пропатчить всё*) для одновременной обработки всех найденных приложений.
- **Безопасный откат**: перед патчингом создаётся резервная копия .agybak, из которой можно вернуть оригинальный файл.

### Поддерживаемые цели

| Цель | Описание |
|---|---|
| **Agy IDE** | Десктопное приложение Antigravity IDE |
| **Agy 2.0 (Manager)** | Менеджер Antigravity 2.0 |
| **Antigravity CLI** | Консольный интерфейс |
| **Antigravity Ext.** | Расширение для VS Code |

### Запуск

1. Скачайте AgyPatch-v1.00.exe со страницы [Releases](https://github.com/awavvy/AgyPatch/releases/latest).
2. Запустите AgyPatch-v1.00.exe (утилита запросит права администратора и откроет интерактивное меню).

---

> [!WARNING]
> **Disclaimer / Дисклеймер:** This software is provided "as is", without warranty of any kind. Use at your own risk. / Программное обеспечение предоставляется «как есть». Используйте на свой страх и риск.