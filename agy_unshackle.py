#!/usr/bin/env python3
"""AgyUnshackle — dedicated Antigravity eligibility gate patcher with interactive menu."""
from __future__ import annotations

import argparse
import os
import sys
from typing import Sequence

import manager

APP_NAME = "AgyUnshackle"

TARGET_LABELS: dict[str, str] = {
    "ide": "Agy IDE",
    "manager": "Agy 2.0 (Manager)",
    "cli": "Antigravity CLI",
    "extension": "Antigravity Extension",
}

MENU_TARGETS: tuple[str, ...] = ("ide", "manager", "cli", "extension")


def _enable_windows_ansi() -> None:
    if os.name == "nt":
        os.system("")


def _print_banner(paths: dict[str, str | None], statuses: dict[str, str]) -> None:
    print("\n" + "=" * 56)
    print(f"  {APP_NAME} — Antigravity Gate Patcher")
    print("=" * 56)
    for target in MENU_TARGETS:
        label = TARGET_LABELS[target]
        status = statuses.get(target, "unknown")
        found = "found" if paths.get(target) else "not found"
        print(f"  {label:<24} [{status}] ({found})")
    print("-" * 56)


def _prompt_choice(title: str, options: list[tuple[str, str]]) -> str | None:
    print(f"\n{title}")
    for idx, (_, label) in enumerate(options, start=1):
        print(f"  {idx}. {label}")
    print("  0. Exit")
    while True:
        try:
            raw = input("\nSelect option [0-{}]: ".format(len(options))).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return None
        if raw == "0":
            return None
        if raw.isdigit():
            choice = int(raw)
            if 1 <= choice <= len(options):
                return options[choice - 1][0]
        print("Invalid choice, try again.")


def interactive_menu(
    overrides: dict[str, str | None],
    macos_disable_library_validation: bool = False,
) -> int:
    _enable_windows_ansi()
    while True:
        paths, statuses = manager.scan(overrides)
        _print_banner(paths, statuses)

        target_options: list[tuple[str, str]] = [
            (t, f"{TARGET_LABELS[t]} ({statuses.get(t, 'unknown')})")
            for t in MENU_TARGETS
        ]
        target_options.append(("all", "All applications"))

        selected_target = _prompt_choice("Choose application:", target_options)
        if selected_target is None:
            return 0

        action_options: list[tuple[str, str]] = [
            ("patch", "Patch (unlock eligibility gate)"),
            ("restore", "Restore (revert from .agybak backup)"),
            ("status", "Status (check signature)"),
        ]
        selected_action = _prompt_choice(
            f"Choose action for {TARGET_LABELS.get(selected_target, 'All')}:",
            action_options,
        )
        if selected_action is None:
            return 0

        targets = list(MENU_TARGETS) if selected_target == "all" else [selected_target]
        print()
        manager.run(
            selected_action,
            targets,
            overrides,
            macos_disable_library_validation=macos_disable_library_validation,
        )
        try:
            input("\nPress Enter to return to menu...")
        except (EOFError, KeyboardInterrupt):
            print()
            return 0


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="agy_unshackle",
        description=f"{APP_NAME}: interactive & CLI patcher for Antigravity eligibility gates.",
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
        return interactive_menu(
            overrides,
            macos_disable_library_validation=args.macos_disable_library_validation,
        )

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
