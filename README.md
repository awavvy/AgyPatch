<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,50:312e81,100:4f46e5&height=180&section=header&text=AgyPatch&fontSize=56&fontColor=f8fafc&animation=fadeIn&fontAlignY=38&desc=Eligibility%20Gates%20Manager%20for%20Antigravity&descAlignY=62&descSize=16" width="100%" />

<p>
  <a href="https://github.com/awavvy/AgyPatch/releases/latest">
    <img src="https://img.shields.io/github/v/release/awavvy/AgyPatch?style=for-the-badge&color=6366f1&labelColor=0f172a" alt="Latest Release" />
  </a>
  <a href="https://github.com/awavvy/AgyPatch/releases">
    <img src="https://img.shields.io/github/downloads/awavvy/AgyPatch/total?style=for-the-badge&color=8b5cf6&labelColor=0f172a" alt="Downloads" />
  </a>
  <img src="https://img.shields.io/badge/Windows-10%20%2F%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white&labelColor=0f172a" alt="Windows" />
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge&labelColor=0f172a" alt="MIT License" />
  </a>
</p>

<p>
  <a href="#-быстрый-старт"><b>Быстрый старт</b></a> •
  <a href="#-возможности"><b>Возможности</b></a> •
  <a href="#-поддерживаемые-цели"><b>Цели</b></a> •
  <a href="#-частые-вопросы"><b>FAQ</b></a> •
  <a href="#-english"><b>English</b></a>
</p>

</div>

---

**AgyPatch** — консольная утилита для Windows, позволяющая проверять статус, патчить и безопасно откатывать проверки доступности (*eligibility gates*) в приложениях **Antigravity**.

> [!NOTE]
> Утилита автоматически запрашивает права администратора (**UAC**) при запуске, а перед любым изменением создаёт резервную копию `.agybak` для быстрого отката.

---

## ✨ Возможности

- 🖥️ **FastFetch-шапка** — фирменный логотип Antigravity и наглядный статус всех найденных компонентов сразу при запуске.
- 🎛️ **Удобное управление** — интерактивное меню с навигацией стрелками (`↑` / `↓`), подтверждением (`Enter`) и выходом (`Esc` / `q`).
- ⚡ **Пакетный режим** — пункт **«Пропатчить всё»** обрабатывает все обнаруженные приложения за один проход.
- 🛡️ **Безопасный откат** — оригинальные файлы сохраняются с расширением `.agybak`, чтобы вы могли вернуть исходное состояние в любой момент.

```text
   ___                 ___       __       __
  / _ | ___ ___ __    / _ \___ _/ /______/ /
 / __ |/ _ `/ // /   / ___/ _ `/ __/ __/ _ \
/_/ |_|\_, /\_, /   /_/   \_,_/\__/\__/_//_/
      /___//___/
───────────────────────────────────────────────
  > Agy IDE             [ DETECTED ]
  > Agy 2.0 (Manager)   [ DETECTED ]
  > Antigravity CLI     [ DETECTED ]
  > Antigravity Ext.    [ DETECTED ]
───────────────────────────────────────────────
  [↑/↓] Навигация   [Enter] Выбор   [Esc/q] Выход
```

---

## 🎯 Поддерживаемые цели

| Компонент | Назначение | Статус |
|---|---|---|
| **Agy IDE** | Десктопное приложение Antigravity IDE | ✅ Поддерживается |
| **Agy 2.0 (Manager)** | Менеджер Antigravity 2.0 | ✅ Поддерживается |
| **Antigravity CLI** | Консольный интерфейс | ✅ Поддерживается |
| **Antigravity Ext.** | Расширение для VS Code | ✅ Поддерживается |

---

## 🚀 Быстрый старт

1. Скачайте актуальный `AgyPatch-*.exe` со [страницы релизов](https://github.com/awavvy/AgyPatch/releases/latest).
2. *(При необходимости)* Откройте **Свойства** файла и поставьте галочку **Разблокировать**.
3. Запустите `AgyPatch.exe` и подтвердите запрос прав администратора.
4. Выберите нужный компонент (или **«Пропатчить всё»**) и нажмите `Enter`.

> [!WARNING]
> Если Windows Defender или другой антивирус блокирует неподписанный `.exe`, добавьте файл в исключения. Скачивайте утилиту только из [официальных релизов](https://github.com/awavvy/AgyPatch/releases) этого репозитория.

---

## ❓ Частые вопросы

<details>
<summary><b>Как откатить изменения обратно?</b></summary>

Запустите `AgyPatch.exe` и выберите режим отката в интерактивном меню — утилита автоматически восстановит оригинальные файлы из резервных копий `.agybak`. Не удаляйте `.agybak` файлы, если планируете делать откат.

</details>

<details>
<summary><b>Утилита не находит установленный Antigravity</b></summary>

Убедитесь, что `AgyPatch.exe` запущен от имени администратора, а целевые приложения установлены по стандартным путям. Если проблема сохраняется — откройте [Issue](https://github.com/awavvy/AgyPatch/issues).

</details>

---

## 🇬🇧 English

<details>
<summary><b>Click to expand English documentation</b></summary>

**AgyPatch** is a Windows CLI utility for checking status, patching, and safely rolling back eligibility gates in **Antigravity** applications.

### Key Features
- **FastFetch-style header** displaying the Antigravity logo and live status of all detected components.
- **Interactive menu** with keyboard navigation (`↑` / `↓`, `Enter`, `Esc`/`q`).
- **Batch mode** (*Patch All*) to process all detected targets at once.
- **Safe rollback** using `.agybak` backups created automatically before patching.

### Supported Targets
- **Agy IDE** — Antigravity IDE desktop app
- **Agy 2.0 (Manager)** — Antigravity 2.0 Manager
- **Antigravity CLI** — Command-line interface
- **Antigravity Ext.** — VS Code Extension

### Quick Start
1. Download the latest `AgyPatch-*.exe` from [Releases](https://github.com/awavvy/AgyPatch/releases/latest).
2. Run `AgyPatch.exe` and accept the Administrator (UAC) prompt.
3. Select a target or **Patch All** using `↑` / `↓` and press `Enter`.

</details>

---

<div align="center">

Если проект оказался полезным — поставьте ⭐ репозиторию!  
Распространяется по лицензии [MIT](LICENSE).

</div>