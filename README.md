<div align="center">

```text
    ___                 ____        __       __
   /   | ____ ___  __  / __ \____ _/ /______/ /_
  / /| |/ __ `/ / / / / /_/ / __ `/ __/ ___/ __ \
 / ___ / /_/ / /_/ / / ____/ /_/ / /_/ /__/ / / /
/_/  |_\__, /\__, / /_/    \__,_/\__/\___/_/ /_/
      /____//____/
```

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=18&duration=2600&pause=900&color=6366F1&center=true&vcenter=true&random=false&width=640&lines=%24+agypatch+--check+%22Eligibility+Gates%22;%24+targets+--scan+%22IDE+%E2%80%A2+Manager+%E2%80%A2+CLI+%E2%80%A2+Ext%22;%24+backup+--mode+%22Safe+.agybak+Rollback%22;%24+status+--system+%22WINDOWS+10+%2F+11+%E2%80%A2+READY%22" alt="AgyPatch Terminal" />

<p>
  <a href="https://github.com/awavvy/AgyPatch/releases/latest"><img src="https://img.shields.io/github/v/release/awavvy/AgyPatch?style=for-the-badge&logo=github&logoColor=white&color=6366F1&labelColor=1E1B4B" alt="Release" /></a>
  <a href="https://github.com/awavvy/AgyPatch/releases"><img src="https://img.shields.io/github/downloads/awavvy/AgyPatch/total?style=for-the-badge&logo=icloud&logoColor=white&color=6366F1&labelColor=1E1B4B" alt="Downloads" /></a>
  <img src="https://img.shields.io/badge/PLATFORM-WINDOWS%2010%2F11-6366F1?style=for-the-badge&logo=windows&logoColor=white&labelColor=1E1B4B" alt="Platform" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/LICENSE-MIT-6366F1?style=for-the-badge&logo=opensourceinitiative&logoColor=white&labelColor=1E1B4B" alt="License" /></a>
</p>

<p>
  <a href="#-возможности">Возможности</a> •
  <a href="#-поддерживаемые-цели">Цели</a> •
  <a href="#-запуск">Запуск</a> •
  <a href="#-частые-вопросы">FAQ</a> •
  <a href="#-english">English</a>
</p>

</div>

---

```bash
$ agypatch --sysinfo
┌──────────────────────┬─────────────────────────────────────────────────────────┐
│ Parameter            │ Details                                                 │
├──────────────────────┼─────────────────────────────────────────────────────────┤
│ Utility              │ awavvy // AgyPatch — Eligibility Gates Manager          │
│ Core Function        │ Проверка статуса, патчинг и откат eligibility gates     │
│ Interface            │ FastFetch-шапка + интерактивное меню (↑ / ↓, Enter)     │
│ Safety               │ Автоматический бэкап .agybak перед изменением файлов    │
│ Privileges           │ Запрос прав администратора (UAC) при запуске            │
└──────────────────────┴─────────────────────────────────────────────────────────┘
```

---

### ⚡ Возможности

```bash
$ agypatch --features --list
> [FASTFETCH UI]   Фирменная шапка с логотипом Antigravity и статусом компонентов
> [NAVIGATION]     Интерактивное меню: стрелки ↑ / ↓, подтверждение Enter, выход Esc / q
> [BATCH MODE]     Режим «Пропатчить всё» для одновременной обработки всех целей
> [SAFE ROLLBACK]  Резервная копия .agybak для мгновенного возврата оригинала
```

---

### 🎯 Поддерживаемые цели

| Компонент | Описание | Статус |
|---|---|---|
| **Agy IDE** | Десктопное приложение Antigravity IDE | `SUPPORTED` |
| **Agy 2.0 (Manager)** | Менеджер Antigravity 2.0 | `SUPPORTED` |
| **Antigravity CLI** | Консольный интерфейс командной строки | `SUPPORTED` |
| **Antigravity Ext.** | Расширение для Visual Studio Code | `SUPPORTED` |

---

### 🚀 Запуск

```bash
# 1. Скачайте актуальный AgyPatch-*.exe со страницы релизов
# 2. Запустите AgyPatch.exe (подтвердите запрос прав администратора / UAC)
# 3. Выберите нужную цель или «Пропатчить всё» в интерактивном меню
```

<div align="center">
  <a href="https://github.com/awavvy/AgyPatch/releases/latest">
    <img src="https://img.shields.io/badge/DOWNLOAD_LATEST-AGYPATCH.EXE-6366F1?style=for-the-badge&logo=githubactions&logoColor=white&labelColor=1E1B4B" alt="Download" />
  </a>
</div>

> [!WARNING]
> **Антивирусы и безопасность:** Windows Defender или другие антивирусы могут реагировать на неподписанный `.exe`, модифицирующий файлы приложений. Скачивайте утилиту **только** из [официальных релизов](https://github.com/awavvy/AgyPatch/releases) и при необходимости добавьте файл в исключения.

---

### ❓ Частые вопросы

<details>
<summary><b>Как откатить изменения обратно?</b></summary>

Запустите `AgyPatch.exe` и выберите пункт отката в меню — утилита восстановит оригинальные файлы из резервных копий `.agybak`. Не удаляйте `.agybak`, если планируете делать откат.

</details>

<details>
<summary><b>Приложение не видит установленный Antigravity</b></summary>

Убедитесь, что `AgyPatch.exe` запущен от имени администратора, а приложения Antigravity установлены по стандартным путям. При необходимости создайте [Issue](https://github.com/awavvy/AgyPatch/issues).

</details>

---

### 🇬🇧 English

<details>
<summary><b>Click to expand English documentation</b></summary>

**AgyPatch** is a Windows CLI utility for checking status, patching, and safely rolling back eligibility gates in **Antigravity** applications.

- **FastFetch-style header** with the Antigravity logo and live status of all components.
- **Interactive menu** (`↑` / `↓`, `Enter`, `Esc` / `q`).
- **Batch mode** (*Patch All*) to process all detected targets at once.
- **Safe rollback** via `.agybak` backups created before patching.

**Supported Targets:** `Agy IDE` • `Agy 2.0 (Manager)` • `Antigravity CLI` • `Antigravity Ext.`

**Quick Start:** Download `AgyPatch-*.exe` from [Releases](https://github.com/awavvy/AgyPatch/releases/latest) and run `AgyPatch.exe` as Administrator.

</details>

---

<div align="center">
  <sub>Распространяется по лицензии <a href="LICENSE">MIT</a> • Если утилита оказалась полезной, поставьте ⭐ репозиторию</sub>
  <br /><br />
  <code>// Session closed: awavvy@agypatch:~$ exit 0</code>
</div>