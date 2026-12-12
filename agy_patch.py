#!/usr/bin/env python3
"""AgyPatch — Antigravity eligibility gate patcher with FastFetch-style UI and arrow-key menu."""
from __future__ import annotations

import argparse
import contextlib
import ctypes
import io
import os
import platform
import sys
from typing import Sequence

import manager

APP_NAME = "AgyPatch"
APP_VERSION = "1.00"

TARGET_LABELS: dict[str, str] = {
    "ide": "Agy IDE",
    "manager": "Agy 2.0 (Manager)",
    "cli": "Antigravity CLI",
    "extension": "Antigravity Ext.",
}

MENU_TARGETS: tuple[str, ...] = ("ide", "manager", "cli", "extension")

# ANSI colors
RESET = "\x1b[0m"
BOLD = "\x1b[1m"
DIM = "\x1b[2m"
CYAN = "\x1b[36m"
GREEN = "\x1b[32m"
YELLOW = "\x1b[33m"
RED = "\x1b[31m"

ANTIGRAVITY_LOGO: tuple[str, ...] = (
    "          \x1b[38;2;218;138;38m▄\x1b[0m\x1b[38;2;234;123;47m▄\x1b[0m\x1b[38;2;211;93;50m▄\x1b[0m         ",
    "        \x1b[38;2;130;118;41m\x1b[48;2;184;191;72m▀\x1b[0m\x1b[38;2;215;175;52m\x1b[48;2;191;178;75m▀\x1b[0m\x1b[38;2;224;156;55m\x1b[48;2;202;161;78m▀\x1b[0m\x1b[38;2;232;133;59m\x1b[48;2;214;142;79m▀\x1b[0m\x1b[38;2;239;112;61m\x1b[48;2;225;122;77m▀\x1b[0m\x1b[38;2;243;94;62m\x1b[48;2;236;103;74m▀\x1b[0m\x1b[38;2;240;88;68m▄\x1b[0m       ",
    "       \x1b[38;2;158;199;88m\x1b[48;2;133;192;107m▀\x1b[0m\x1b[38;2;157;189;95m\x1b[48;2;128;184;119m▀\x1b[0m\x1b[38;2;161;179;101m\x1b[48;2;132;176;130m▀\x1b[0m\x1b[38;2;173;165;105m\x1b[48;2;142;165;137m▀\x1b[0m\x1b[38;2;189;150;105m\x1b[48;2;159;153;138m▀\x1b[0m\x1b[38;2;204;130;100m\x1b[48;2;176;138;131m▀\x1b[0m\x1b[38;2;220;113;92m\x1b[48;2;196;122;120m▀\x1b[0m\x1b[38;2;232;98;84m\x1b[48;2;213;108;108m▀\x1b[0m\x1b[38;2;212;79;73m\x1b[48;2;224;93;93m▀\x1b[0m      ",
    "      \x1b[38;2;126;200;121m\x1b[48;2;99;183;136m▀\x1b[0m\x1b[38;2;109;185;130m\x1b[48;2;89;176;155m▀\x1b[0m\x1b[38;2;103;177;146m\x1b[48;2;83;169;173m▀\x1b[0m\x1b[38;2;105;170;159m\x1b[48;2;84;163;188m▀\x1b[0m\x1b[38;2;112;161;167m\x1b[48;2;90;157;197m▀\x1b[0m\x1b[38;2;128;154;170m\x1b[48;2;103;152;200m▀\x1b[0m\x1b[38;2;146;143;163m\x1b[48;2;118;145;195m▀\x1b[0m\x1b[38;2;168;131;153m\x1b[48;2;138;137;186m▀\x1b[0m\x1b[38;2;188;118;138m\x1b[48;2;159;127;172m▀\x1b[0m\x1b[38;2;205;105;122m\x1b[48;2;179;117;154m▀\x1b[0m\x1b[38;2;203;111;142m▄\x1b[0m     ",
    "     \x1b[38;2;73;163;158m▄\x1b[0m\x1b[38;2;82;175;161m\x1b[48;2;70;165;184m▀\x1b[0m\x1b[38;2;76;167;181m\x1b[48;2;66;158;203m▀\x1b[0m\x1b[38;2;71;160;198m\x1b[48;2;64;153;219m▀\x1b[0m\x1b[38;2;71;155;211m\x1b[48;2;62;148;230m▀\x1b[0m\x1b[38;2;75;151;220m\x1b[48;2;63;144;236m▀\x1b[0m\x1b[38;2;83;149;224m\x1b[48;2;68;143;239m▀\x1b[0m\x1b[38;2;94;144;221m\x1b[48;2;77;142;239m▀\x1b[0m\x1b[38;2;111;140;214m\x1b[48;2;88;140;233m▀\x1b[0m\x1b[38;2;129;134;202m\x1b[48;2;105;138;226m▀\x1b[0m\x1b[38;2;150;128;187m\x1b[48;2;122;135;214m▀\x1b[0m\x1b[38;2;167;119;170m\x1b[48;2;141;131;201m▀\x1b[0m     ",
    "     \x1b[38;2;61;160;185m\x1b[48;2;58;156;207m▀\x1b[0m\x1b[38;2;63;157;207m\x1b[48;2;59;151;223m▀\x1b[0m\x1b[38;2;60;151;222m\x1b[48;2;57;145;235m▀\x1b[0m\x1b[38;2;58;146;234m\x1b[48;2;56;141;244m▀\x1b[0m\x1b[38;2;58;142;242m\x1b[48;2;45;104;177m▀\x1b[0m\x1b[38;2;56;139;247m▀\x1b[0m\x1b[38;2;58;138;249m▀\x1b[0m\x1b[38;2;65;140;249m▀\x1b[0m\x1b[38;2;73;140;246m\x1b[48;2;61;133;236m▀\x1b[0m\x1b[38;2;85;140;241m\x1b[48;2;71;139;249m▀\x1b[0m\x1b[38;2;100;140;234m\x1b[48;2;82;141;246m▀\x1b[0m\x1b[38;2;116;138;225m\x1b[48;2;97;142;241m▀\x1b[0m\x1b[38;2;132;135;214m\x1b[48;2;109;141;230m▀\x1b[0m    ",
    "    \x1b[38;2;50;135;181m\x1b[48;2;56;151;220m▀\x1b[0m\x1b[38;2;57;151;224m\x1b[48;2;57;147;235m▀\x1b[0m\x1b[38;2;56;145;235m\x1b[48;2;56;142;243m▀\x1b[0m\x1b[38;2;55;141;245m▀\x1b[0m      \x1b[38;2;51;106;187m▀\x1b[0m\x1b[38;2;70;140;253m\x1b[48;2;64;142;248m▀\x1b[0m\x1b[38;2;81;141;249m\x1b[48;2;69;140;252m▀\x1b[0m\x1b[38;2;94;145;246m\x1b[48;2;80;143;251m▀\x1b[0m\x1b[38;2;94;148;248m▄\x1b[0m   ",
    "   \x1b[38;2;66;153;230m▄\x1b[0m\x1b[38;2;60;150;234m\x1b[48;2;63;148;243m▀\x1b[0m\x1b[38;2;58;144;243m\x1b[48;2;58;143;248m▀\x1b[0m\x1b[38;2;55;143;250m▀\x1b[0m         \x1b[38;2;62;139;254m▀\x1b[0m\x1b[38;2;69;141;254m\x1b[48;2;62;139;255m▀\x1b[0m\x1b[38;2;79;144;253m\x1b[48;2;69;142;253m▀\x1b[0m\x1b[38;2;76;137;234m▄\x1b[0m  ",
    " \x1b[38;2;58;104;146m▄\x1b[0m\x1b[38;2;76;156;226m\x1b[48;2;82;159;242m▀\x1b[0m\x1b[38;2;71;153;242m\x1b[48;2;72;150;248m▀\x1b[0m\x1b[38;2;64;146;248m\x1b[48;2;52;112;188m▀\x1b[0m            \x1b[38;2;57;139;248m▀\x1b[0m\x1b[38;2;62;139;255m\x1b[48;2;57;138;252m▀\x1b[0m\x1b[38;2;69;142;254m\x1b[48;2;62;141;255m▀\x1b[0m\x1b[38;2;71;144;253m▄\x1b[0m ",
    " \x1b[38;2;97;167;244m▀\x1b[0m\x1b[38;2;82;156;248m▀\x1b[0m                \x1b[38;2;56;132;226m▀\x1b[0m\x1b[38;2;66;143;254m▀\x1b[0m\x1b[38;2;77;148;252m▀\x1b[0m",
)

STATUS_TRANSLATIONS: dict[str, str] = {
    "patched": "пропатчен",
    "unpatched": "не пропатчен",
    "not found": "не найден",
    "unknown": "неизвестно",
    "error": "ошибка",
}


def _enable_windows_ansi() -> None:
    if os.name != "nt":
        return
    try:
        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleCP(65001)
        kernel32.SetConsoleOutputCP(65001)
        kernel32.SetConsoleTitleW(f"{APP_NAME} v{APP_VERSION}")
        handle = kernel32.GetStdHandle(-11)  # STD_OUTPUT_HANDLE
        mode = ctypes.c_uint32()
        if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            kernel32.SetConsoleMode(handle, mode.value | 0x0004)  # ENABLE_VIRTUAL_TERMINAL_PROCESSING
    except Exception:
        os.system("")


def _clear_screen() -> None:
    if sys.stdout.isatty():
        sys.stdout.write("\x1b[2J\x1b[H")
        sys.stdout.flush()


def _is_admin() -> bool:
    if os.name != "nt":
        return os.geteuid() == 0
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def _ensure_windows_admin() -> bool:
    """Ensure the process has administrator privileges on Windows, requesting UAC elevation if needed."""
    if os.name != "nt" or _is_admin():
        return True
    params = " ".join(f'"{arg}"' for arg in sys.argv) if getattr(sys, "frozen", False) else " ".join(
        f'"{arg}"' for arg in (os.path.abspath(__file__), *sys.argv[1:])
    )
    rc = ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, params, None, 1)
    if rc > 32:
        raise SystemExit(0)
    print(f"  {RED}{BOLD}[!]{RESET} Требуются права администратора для работы {APP_NAME}.")
    return False


def _status_color(status: str) -> str:
    label = STATUS_TRANSLATIONS.get(status, status)
    if status == "patched":
        return f"{GREEN}{label}{RESET}"
    if status == "unpatched":
        return f"{YELLOW}{label}{RESET}"
    if status in ("not found", "unknown", "error"):
        return f"{RED}{label}{RESET}"
    return f"{CYAN}{label}{RESET}"


def _print_fastfetch_header(statuses: dict[str, str]) -> None:
    info_lines: list[str] = [
        f"{BOLD}{CYAN}{APP_NAME} v{APP_VERSION}{RESET} {DIM}— патчер Antigravity{RESET}",
        f"{DIM}{'-' * 42}{RESET}",
        f"{BOLD}{'Система:':<20}{RESET}{platform.system()} {platform.release()} ({platform.machine()})",
        f"{BOLD}{'Python:':<20}{RESET}{platform.python_version()}",
    ]
    for target in MENU_TARGETS:
        label = TARGET_LABELS[target]
        status = statuses.get(target, "unknown")
        info_lines.append(f"{BOLD}{label + ':':<20}{RESET}{_status_color(status)}")

    total_rows = max(len(ANTIGRAVITY_LOGO), len(info_lines))
    print()
    for i in range(total_rows):
        logo_part = ANTIGRAVITY_LOGO[i] if i < len(ANTIGRAVITY_LOGO) else " " * 22
        info_part = info_lines[i] if i < len(info_lines) else ""
        print(f"  {logo_part}   {info_part}")
    print()


def _read_key() -> str:
    """Read a single keypress: 'UP', 'DOWN', 'ENTER', 'ESC', or character."""
    if os.name == "nt":
        import msvcrt

        ch = msvcrt.getwch()
        if ch in ("\x00", "\xe0"):
            ext = msvcrt.getwch()
            if ext == "H":
                return "UP"
            if ext == "P":
                return "DOWN"
            return ""
        if ch in ("\r", "\n"):
            return "ENTER"
        if ch == "\x1b":
            return "ESC"
        if ch == "\x03":
            raise KeyboardInterrupt
        return ch

    import termios
    import tty

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        ch = sys.stdin.read(1)
        if ch == "\x1b":
            next_ch = sys.stdin.read(1)
            if next_ch == "[":
                arrow = sys.stdin.read(1)
                if arrow == "A":
                    return "UP"
                if arrow == "B":
                    return "DOWN"
            return "ESC"
        if ch in ("\r", "\n"):
            return "ENTER"
        if ch == "\x03":
            raise KeyboardInterrupt
        return ch
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


def _prompt_arrow_choice(
    title: str,
    options: list[tuple[str, str]],
    statuses: dict[str, str],
) -> str | None:
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        print(f"\n{title}")
        for idx, (_, label) in enumerate(options, start=1):
            print(f"  {idx}. {label}")
        print("  0. Выход")
        try:
            raw = input(f"\nВыбор [0-{len(options)}]: ").strip()
        except (EOFError, KeyboardInterrupt):
            return None
        if raw.isdigit() and 1 <= int(raw) <= len(options):
            return options[int(raw) - 1][0]
        return None

    selected = 0
    while True:
        _clear_screen()
        _print_fastfetch_header(statuses)
        print(f"  {BOLD}{title}{RESET} {DIM}(↑/↓ — выбор, Enter — подтвердить, Esc/q — выход){RESET}\n")
        for idx, (_, label) in enumerate(options):
            if idx == selected:
                print(f"  {CYAN}{BOLD}>{RESET} {BOLD}{label}{RESET}")
            else:
                print(f"    {label}")

        try:
            key = _read_key()
        except (EOFError, KeyboardInterrupt):
            return None

        if key == "UP":
            selected = (selected - 1) % len(options)
        elif key == "DOWN":
            selected = (selected + 1) % len(options)
        elif key == "ENTER":
            return options[selected][0]
        elif key in ("ESC", "q", "Q"):
            return None


def _show_detailed_status(
    targets: list[str],
    paths: dict[str, str | None],
    statuses: dict[str, str],
) -> None:
    for target in targets:
        label = TARGET_LABELS.get(target, target)
        path = paths.get(target)
        status = statuses.get(target, "unknown")
        print(f"  {BOLD}{label}{RESET}")
        print(f"    Статус: {_status_color(status)}")
        if path:
            bak_exists = os.path.exists(path + manager.BAK)
            bak_text = f"{GREEN}есть{RESET}" if bak_exists else f"{DIM}нет{RESET}"
            print(f"    Файл:   {DIM}{path}{RESET}")
            print(f"    Бэкап:  {bak_text}")
        else:
            print(f"    Файл:   {RED}не найден на этом ПК{RESET}")
        print()


def _run_action_ru(
    action: str,
    target: str,
    overrides: dict[str, str | None],
    macos_disable_library_validation: bool,
) -> None:
    label = TARGET_LABELS.get(target, target)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = manager.run(
            action,
            [target],
            overrides,
            macos_disable_library_validation=macos_disable_library_validation,
        )
    raw = buf.getvalue()
    lower = raw.lower()

    print(f"  {BOLD}{label}{RESET}")
    if rc == 0:
        if "already patched" in lower:
            print(f"    {GREEN}Уже пропатчен — изменения не требуются.{RESET}")
        elif action == "patch":
            print(f"    {GREEN}Патч успешно применён!{RESET}")
        elif action == "restore":
            if "not patched" in lower:
                print(f"    {YELLOW}Файл не пропатчен — откат не требуется.{RESET}")
            else:
                print(f"    {GREEN}Оригинальный файл восстановлен из бэкапа.{RESET}")
    else:
        if "permission denied" in lower or "errno 13" in lower:
            print(f"    {RED}Нет прав на запись в файл.{RESET}")
            print(f"    {DIM}Закройте приложение Antigravity и запустите AgyPatch от имени администратора.{RESET}")
        elif "in use" in lower or "sharing violation" in lower or "lock violation" in lower:
            print(f"    {RED}Файл сейчас используется.{RESET}")
            print(f"    {DIM}Полностью закройте Antigravity (включая фоновые процессы) и повторите.{RESET}")
        elif "signature not found" in lower:
            print(f"    {RED}Сигнатура не найдена (неподдерживаемая версия файла).{RESET}")
        elif "no backup" in lower or "backup" in lower and "not found" in lower:
            print(f"    {RED}Резервная копия (.agybak) не найдена — откат невозможен.{RESET}")
        else:
            print(f"    {RED}Не удалось выполнить операцию.{RESET}")
            for line in raw.splitlines():
                stripped = line.strip()
                if stripped and not stripped.startswith("==="):
                    print(f"    {DIM}{stripped}{RESET}")
    print()


def interactive_menu(
    overrides: dict[str, str | None],
    macos_disable_library_validation: bool = False,
) -> int:
    _enable_windows_ansi()
    while True:
        paths, statuses = manager.scan(overrides)

        target_options: list[tuple[str, str]] = [
            (t, f"{TARGET_LABELS[t]:<20} [{_status_color(statuses.get(t, 'unknown'))}]")
            for t in MENU_TARGETS
        ]
        target_options.append(("patch_all", f"{GREEN}Пропатчить всё{RESET}       {DIM}(все найденные приложения){RESET}"))
        target_options.append(("exit", "Выход"))

        selected_target = _prompt_arrow_choice("Выберите приложение:", target_options, statuses)
        if selected_target is None or selected_target == "exit":
            _clear_screen()
            return 0

        if selected_target == "patch_all":
            selected_action = "patch"
            targets = list(MENU_TARGETS)
        else:
            action_options: list[tuple[str, str]] = [
                ("patch",   "Установить патч   — снять ограничение"),
                ("restore", "Откатить патч     — вернуть оригинал из бэкапа"),
                ("status",  "Проверить статус  — путь, бэкап и состояние"),
                ("back",    "Назад"),
            ]
            selected_action = _prompt_arrow_choice(
                f"Действие для {TARGET_LABELS[selected_target]}:",
                action_options,
                statuses,
            )
            if selected_action is None or selected_action == "back":
                continue
            targets = [selected_target]

        _clear_screen()
        _print_fastfetch_header(statuses)

        if selected_action == "status":
            _show_detailed_status(targets, paths, statuses)
        elif selected_target != "patch_all" and not paths.get(selected_target):
            label = TARGET_LABELS.get(selected_target, selected_target)
            print(f"  {RED}{BOLD}[!]{RESET} {label} не найден на этом ПК.")
            print(f"  {DIM}Установите приложение или укажите путь вручную: --path-{selected_target} <путь>{RESET}")
        else:
            found_targets = [t for t in targets if paths.get(t)]
            if not found_targets:
                print(f"  {RED}{BOLD}[!]{RESET} Ни одно из приложений Antigravity не найдено на этом ПК.")
            else:
                for t in found_targets:
                    _run_action_ru(
                        selected_action,
                        t,
                        overrides,
                        macos_disable_library_validation=macos_disable_library_validation,
                    )

        try:
            input(f"\n  {DIM}Нажмите Enter, чтобы вернуться в меню...{RESET}")
        except (EOFError, KeyboardInterrupt):
            print()
            return 0


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="AgyPatch",
        description=f"{APP_NAME}: interactive & CLI patcher for Antigravity eligibility gates.",
    )
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"{APP_NAME} {APP_VERSION}",
    )
    parser.add_argument(
        "action",
        choices=("menu", "status", "patch", "restore"),
        nargs="?",
        default=None,
        help="action to perform (default: interactive menu)",
    )
    parser.add_argument(
        "targets",
        nargs="*",
        default=[],
        metavar="{" + ",".join(manager.TARGETS) + "}",
        help="which apps to act on (default: all)",
    )
    for target in manager.TARGETS:
        parser.add_argument(f"--path-{target}", help=f"explicit path for {target}")
    parser.add_argument(
        "--macos-disable-library-validation",
        action="store_true",
        help=(
            "allow an Electron app's main executable to load other/unsigned libraries "
            "after ad-hoc signing (macOS patch only)"
        ),
    )
    args = parser.parse_args(argv)

    if args.macos_disable_library_validation and (
        sys.platform != "darwin" or args.action not in (None, "menu", "patch")
    ):
        parser.error("--macos-disable-library-validation is only available for patch/menu on macOS")

    invalid_targets = [target for target in args.targets if target not in manager.TARGETS]
    if invalid_targets:
        parser.error(
            f"invalid target(s): {', '.join(invalid_targets)} "
            f"(choose from: {', '.join(manager.TARGETS)})"
        )

    overrides = {target: getattr(args, f"path_{target}") for target in manager.TARGETS}

    if args.action in (None, "menu"):
        if not _ensure_windows_admin():
            return 1
        return interactive_menu(
            overrides,
            macos_disable_library_validation=args.macos_disable_library_validation,
        )

    if args.action in ("patch", "restore") and not _ensure_windows_admin():
        return 1

    targets = args.targets if args.targets else list(manager.TARGETS)
    print(f"{APP_NAME} - {args.action}")
    return manager.run(
        args.action,
        targets,
        overrides,
        macos_disable_library_validation=args.macos_disable_library_validation,
    )


if __name__ == "__main__":
    raise SystemExit(main())
