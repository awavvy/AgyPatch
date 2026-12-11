<div align="center">

# <a href="https://github.com/awavvy">awavvy</a><a href="https://github.com/awavvy/AgyPatch">/AgyPatch</a>

Утилита для проверки статуса, патчинга и безопасного отката проверок доступности (*eligibility gates*) в приложениях **Antigravity**.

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

<img src="https://raw.githubusercontent.com/awavvy/AgyPatch/main/assets/preview.png?v=2" alt="AgyPatch — интерфейс" width="660" />

</div>

---

> [!IMPORTANT]
> **Официальный источник:** скачивайте `AgyPatch-*.exe` только со [страницы релизов](https://github.com/awavvy/AgyPatch/releases/latest) этого репозитория.  
> Утилита запрашивает права администратора (**UAC**) при запуске, а перед изменением файлов создаёт резервные копии `.agybak`.

---

## Возможности

- **FastFetch-шапка** — логотип Antigravity, информация о системе и статус каждого компонента сразу при запуске.
- **Интерактивное меню** — навигация стрелками `↑` / `↓`, выбор `Enter`, выход `Esc` / `q`.
- **Пакетный режим (`Пропатчить всё`)** — одновременная обработка всех найденных приложений.
- **Безопасный откат (`.agybak`)** — сохранение резервной копии оригинального файла перед патчингом.

---

## Поддерживаемые цели

| Компонент | Описание | Статус |
|---|---|---|
| **Agy IDE** | Десктопное приложение Antigravity IDE | Поддерживается |
| **Agy 2.0 (Manager)** | Менеджер Antigravity 2.0 | Поддерживается |
| **Antigravity CLI** | Консольный интерфейс | Поддерживается |
| **Antigravity Ext.** | Расширение для VS Code | Поддерживается |

---

## Установка и запуск

1. Скачайте актуальный `AgyPatch-*.exe` со [страницы последнего релиза](https://github.com/awavvy/AgyPatch/releases/latest).
2. *(При необходимости)* Откройте **Свойства** файла → поставьте галочку **Разблокировать**.
3. Запустите `AgyPatch.exe` и подтвердите запрос прав администратора.
4. Выберите нужную цель (или **Пропатчить всё**) с помощью `↑` / `↓` и нажмите `Enter`.

<div align="center">
  <a href="https://github.com/awavvy/AgyPatch/releases/latest">
    <img src="https://img.shields.io/badge/СКАЧАТЬ_ПОСЛЕДНИЙ_РЕЛИЗ-AGYPATCH.EXE-00FF66?style=for-the-badge&logo=githubactions&logoColor=black&labelColor=003311" alt="Скачать" />
  </a>
</div>

> [!WARNING]
> **Антивирусы:** Windows Defender или другие антивирусы могут реагировать на неподписанный `.exe`, модифицирующий файлы программ. При необходимости добавьте файл в исключения.

---

## Частые вопросы

<details>
<summary><b>Как откатить изменения обратно?</b></summary>

Запустите `AgyPatch.exe` и выберите пункт отката в меню — утилита восстановит оригинальные файлы из резервных копий `.agybak`. Не удаляйте `.agybak`, если планируете делать откат.

</details>

<details>
<summary><b>Утилита не видит установленный Antigravity</b></summary>

Убедитесь, что `AgyPatch.exe` запущен от имени администратора, а приложения установлены по стандартным путям. Если проблема сохраняется — откройте [Issue](https://github.com/awavvy/AgyPatch/issues).

</details>

---

<div align="center">
  Распространяется по лицензии <a href="LICENSE">MIT</a>
</div>