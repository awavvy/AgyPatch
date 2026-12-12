#!/usr/bin/env python3
"""Antigravity Patcher — dedicated CLI for patching, checking status, and restoring eligibility gates."""
from __future__ import annotations

import argparse
import sys
from typing import Sequence

import manager


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="antigravity_patcher",
        description="Antigravity Patcher: check status, patch eligibility gates, or restore backups.",
    )
    parser.add_argument(
        "action",
        choices=("status", "patch", "restore"),
        nargs="?",
        default="status",
        help="action to perform (default: status)",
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
        sys.platform != "darwin" or args.action != "patch"
    ):
        parser.error("--macos-disable-library-validation is only available for patch on macOS")

    invalid_targets = [target for target in args.targets if target not in manager.TARGETS]
    if invalid_targets:
        parser.error(
            f"invalid target(s): {', '.join(invalid_targets)} "
            f"(choose from: {', '.join(manager.TARGETS)})"
        )

    overrides = {target: getattr(args, f"path_{target}") for target in manager.TARGETS}
    targets = args.targets if args.targets else list(manager.TARGETS)
    print(f"antigravity-patcher - {args.action}")
    return manager.run(
        args.action,
        targets,
        overrides,
        macos_disable_library_validation=args.macos_disable_library_validation,
    )


if __name__ == "__main__":
    raise SystemExit(main())
