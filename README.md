<div align="center">

# ⚡ <a href="https://github.com/awavvy">awavvy</a><a href="https://github.com/awavvy/AgyPatch">/AgyPatch</a>

<p>
  <a href="https://github.com/awavvy/AgyPatch/releases/latest"><img src="https://img.shields.io/github/v/release/awavvy/AgyPatch?style=for-the-badge&color=6366f1" alt="Release" /></a>
  <img src="https://img.shields.io/badge/platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt="Windows" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-22c55e?style=for-the-badge" alt="License" /></a>
</p>

**Утилита для проверки статуса, патчинга и отката проверок доступности (*eligibility gates*) в приложениях Antigravity.**

[📥 Скачать последний релиз](https://github.com/awavvy/AgyPatch/releases/latest) • [🇬🇧 English](#-english)

</div>

---

> [!CAUTION]
> ### ФЕЙКИ
> Оригинальный **AgyPatch** распространяется **только** в этом репозитории: [`github.com/awavvy/AgyPatch`](https://github.com/awavvy/AgyPatch).  
> Если вы скачали сборку со стороннего сайта, форума или Telegram-канала без ссылки на этот репозиторий — вы делаете это на свой страх и риск.

> [!IMPORTANT]
> Перед запуском убедитесь, что вы скачиваете `AgyPatch-v1.00.exe` со [страницы релизов](https://github.com/awavvy/AgyPatch/releases/latest).  
> Утилита работает с системными/приложенческими файлами Antigravity и **автоматически запрашивает права администратора** при запуске.

> [!WARNING]
> ### АНТИВИРУСЫ
> Некоторые антивирусы (включая Windows Defender) могут реагировать на неподписанные `.exe` утилиты, которые модифицируют файлы других программ.  
> Если файл был удалён или помещён в карантин — добавьте папку с `AgyPatch-v1.00.exe` в исключения антивируса.

---

## ⚙️ Использование

1. Скачайте `AgyPatch-v1.00.exe` со [страницы последнего релиза](https://github.com/awavvy/AgyPatch/releases/latest).
2. *(Опционально)* Нажмите ПКМ по файлу → **Свойства** → поставьте галочку **Разблокировать**, если она есть.
3. Запустите `AgyPatch-v1.00.exe` (подтвердите запрос **UAC / прав администратора**).
4. В интерактивном меню используйте клавиши:
   - `↑` / `↓` — выбор цели или действия
   - `Enter` — выполнить действие (пропатчить / откатить)
   - `Esc` или `q` — выход

---

## 🎯 Поддерживаемые цели и возможности

- **FastFetch-шапка** — отображает оригинальный логотип Antigravity и актуальный статус всех компонентов в реальном времени.
- **Пакетный режим (`Пропатчить всё`)** — одновременная обработка всех найденных приложений в один клик.
- **Безопасный откат (`.agybak`)** — перед изменением каждого файла создаётся резервная копия `.agybak`, из которой можно в любой момент вернуть оригинал.

| Цель | Описание |
|---|---|
| **Agy IDE** | Десктопное приложение Antigravity IDE |
| **Agy 2.0 (Manager)** | Менеджер Antigravity 2.0 |
| **Antigravity CLI** | Консольный интерфейс |
| **Antigravity Ext.** | Расширение для VS Code |

---

## ☑️ Частые вопросы (FAQ)

### Приложение не видит установленный Antigravity
- Убедитесь, что вы запускаете `AgyPatch-v1.00.exe` с правами администратора.
- Проверьте, что целевое приложение (IDE / CLI / Extension) установлено по стандартному пути.

### Как вернуть всё как было?
- Запустите `AgyPatch-v1.00.exe` и выберите **откат** в меню — утилита восстановит оригинальные файлы из резервных копий `.agybak`.
- Не удаляйте файлы `.agybak`, если планируете делать откат.

### Нашли баг или есть предложение?
- Создайте тему в разделе [Issues](https://github.com/awavvy/AgyPatch/issues).

---

## 🇬🇧 English

<details>
<summary>Click to expand English documentation</summary>

### Overview

**AgyPatch** is a CLI utility for checking status, patching, and rolling back eligibility gates in **Antigravity** applications.

### Features

- **FastFetch-style header** with the original Antigravity logo and live status of all components.
- **Interactive menu** with arrow-key navigation (`↑` / `↓`, `Enter`, `Esc`/`q`).
- **Batch mode** (*Patch All*) to process all detected applications at once.
- **Safe rollback**: creates a `.agybak` backup before patching so you can restore the original file anytime.

### Supported Targets

| Target | Description |
|---|---|
| **Agy IDE** | Antigravity IDE desktop application |
| **Agy 2.0 (Manager)** | Antigravity 2.0 Manager |
| **Antigravity CLI** | Command-line interface |
| **Antigravity Ext.** | VS Code Extension |

### Usage

1. Download `AgyPatch-v1.00.exe` from the [Releases](https://github.com/awavvy/AgyPatch/releases/latest) page.
2. Run `AgyPatch-v1.00.exe` (accept the Administrator / UAC prompt).
3. Navigate with `↑` / `↓`, press `Enter` to patch or roll back, and `Esc`/`q` to exit.

</details>

---

## ⭐ Поддержка проекта

Если утилита оказалась полезной — поставьте ⭐ этому репозиторию (справа сверху).

## ⚖️ Лицензирование

Проект распространяется на условиях лицензии [MIT](LICENSE).