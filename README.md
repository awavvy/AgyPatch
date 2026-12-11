<div align="center">

# ⚡ <a href="https://github.com/awavvy">awavvy</a><a href="https://github.com/awavvy/AgyPatch">/AgyPatch</a>

**Утилита для проверки статуса, патчинга и безопасного отката проверок доступности (*eligibility gates*) в приложениях Antigravity.**

<p>
  <a href="https://github.com/awavvy/AgyPatch/releases/latest">
    <img src="https://img.shields.io/github/v/release/awavvy/AgyPatch?style=for-the-badge&logo=github&logoColor=black&color=00FF66&labelColor=003311" alt="Релиз" />
  </a>
  <a href="https://github.com/awavvy/AgyPatch/releases">
    <img src="https://img.shields.io/github/downloads/awavvy/AgyPatch/total?style=for-the-badge&logo=icloud&logoColor=black&color=00FF66&labelColor=003311" alt="Скачивания" />
  </a>
  <img src="https://img.shields.io/badge/WINDOWS-10%20%2F%2011-00FF66?style=for-the-badge&logo=windows&logoColor=black&labelColor=003311" alt="Windows" />
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/ЛИЦЕНЗИЯ-MIT-00FF66?style=for-the-badge&logo=opensourceinitiative&logoColor=black&labelColor=003311" alt="MIT" />
  </a>
</p>

<br />

<img src="./assets/preview.png" alt="AgyPatch — FastFetch-шапка и интерактивное меню" width="820" />

</div>

---

> [!IMPORTANT]
> **Официальный источник:** скачивайте `AgyPatch-*.exe` только со [страницы релизов](https://github.com/awavvy/AgyPatch/releases/latest) этого репозитория.  
> При запуске утилита запрашивает права администратора (**UAC**), а перед изменением файлов автоматически создаёт резервные копии `.agybak`.

---

## ⚙️ Возможности

- 🖥️ **FastFetch-шапка** — отображает оригинальный логотип Antigravity и актуальный статус всех компонентов сразу при запуске.
- 🎛️ **Интерактивное меню** — удобное управление с клавиатуры: стрелки `↑` / `↓`, подтверждение `Enter`, выход `Esc` / `q`.
- ⚡ **Пакетный режим (`Пропатчить всё`)** — одновременная обработка всех найденных приложений в один шаг.
- 🛡️ **Безопасный откат (`.agybak`)** — перед патчингом сохраняется резервная копия оригинала, из которой можно в любой момент вернуть исходный файл.

---

## 🎯 Поддерживаемые цели

| Компонент | Описание | Статус |
|---|---|---|
| **Agy IDE** | Десктопное приложение Antigravity IDE | 🟢 Поддерживается |
| **Agy 2.0 (Manager)** | Менеджер Antigravity 2.0 | 🟢 Поддерживается |
| **Antigravity CLI** | Консольный интерфейс | 🟢 Поддерживается |
| **Antigravity Ext.** | Расширение для VS Code | 🟢 Поддерживается |

---

## 🚀 Установка и запуск

1. Перейдите на [страницу последнего релиза](https://github.com/awavvy/AgyPatch/releases/latest) и скачайте `AgyPatch-*.exe`.
2. *(При необходимости)* Откройте **Свойства** файла → поставьте галочку **Разблокировать**.
3. Запустите `AgyPatch.exe` и подтвердите запрос прав администратора.
4. Выберите нужное действие в меню с помощью стрелок `↑` / `↓` и нажмите `Enter`.

> [!WARNING]
> **Реакция антивирусов:** Windows Defender или другие антивирусы могут реагировать на неподписанный `.exe`, изменяющий файлы программ. При необходимости добавьте файл в исключения.

---

## ❓ Частые вопросы

<details>
<summary><b>Как откатить изменения обратно?</b></summary>

Запустите `AgyPatch.exe` и выберите пункт отката в меню — утилита восстановит оригинальные файлы из резервных копий `.agybak`. Не удаляйте `.agybak`, если планируете делать откат.

</details>

<details>
<summary><b>Утилита не видит установленный Antigravity</b></summary>

Убедитесь, что `AgyPatch.exe` запущен с правами администратора, а приложения установлены по стандартным путям. Если проблема сохраняется — откройте [Issue](https://github.com/awavvy/AgyPatch/issues).

</details>

---

<div align="center">
  Если утилита оказалась полезной — поставьте ⭐ репозиторию!<br />
  Распространяется по лицензии <a href="LICENSE">MIT</a>
</div>