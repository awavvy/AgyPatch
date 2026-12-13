#!/usr/bin/env python3
"""AgyPatch — автономная утилита для патчинга и отката ограничений Antigravity на Windows."""

import argparse
import ctypes
import errno
import functools
import glob
import mmap
import os
import platform
import re
import shutil
import struct
import sys
import tempfile
import winreg
from concurrent.futures import ThreadPoolExecutor

APP_NAME = "AgyPatch"
APP_VERSION = "1.00"
APP_AUTHOR = "awavvy"

BAK = ".agybak"
IO_CHUNK = 1024 * 1024
PE_SCN_MEM_EXECUTE = 0x20000000
PE_ARCH_MAP = {0x8664: "x64", 0xAA64: "arm64"}

TARGETS = ("ide", "manager", "cli", "extension")
TARGET_LABELS = {
    "ide": "Agy IDE",
    "manager": "Agy 2.0 (Manager)",
    "cli": "Antigravity CLI",
    "extension": "Antigravity Ext.",
}

STATUS_PATCHED = "пропатчен"
STATUS_UNPATCHED = "не пропатчен"
STATUS_NOT_FOUND = "не найден"
STATUS_UNKNOWN = "неизвестно"

RESET = "\x1b[0m"
BOLD = "\x1b[1m"
DIM = "\x1b[2m"
CYAN = "\x1b[36m"
GREEN = "\x1b[32m"
YELLOW = "\x1b[33m"
RED = "\x1b[31m"

ANTIGRAVITY_LOGO = (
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


class SignatureNotFound(LookupError):
    """Сигнатура не найдена в файле."""


class SignatureAmbiguous(LookupError):
    """Найдено несколько совпадений сигнатуры, безопасный патч невозможен."""


def _msg(color, prefix, text):
    print(f"  {color}{BOLD}[{prefix}]{RESET} {text}")


def _ok(text):
    _msg(GREEN, "OK", text)


def _info(text):
    _msg(CYAN, "..", text)


def _warn(text):
    _msg(RED, "!", text)


def _enable_console():
    try:
        k32 = ctypes.windll.kernel32
        k32.SetConsoleCP(65001)
        k32.SetConsoleOutputCP(65001)
        k32.SetConsoleTitleW(f"{APP_NAME} v{APP_VERSION}")
        handle = k32.GetStdHandle(-11)
        mode = ctypes.c_uint32()
        if k32.GetConsoleMode(handle, ctypes.byref(mode)):
            k32.SetConsoleMode(handle, mode.value | 0x0004)
    except OSError:
        os.system("")


def _clear_screen():
    if sys.stdout.isatty():
        sys.stdout.write("\x1b[2J\x1b[H")
        sys.stdout.flush()


def _is_admin():
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except OSError:
        return False


def _ensure_admin():
    if _is_admin():
        return True
    if getattr(sys, "frozen", False):
        params = " ".join(f'"{a}"' for a in sys.argv[1:])
    else:
        params = " ".join(f'"{a}"' for a in (os.path.abspath(__file__), *sys.argv[1:]))
    rc = ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, params, None, 1)
    if rc > 32:
        raise SystemExit(0)
    _warn(f"Требуются права администратора для работы {APP_NAME}.")
    return False


def _files_equal(first, second):
    with open(first, "rb") as fa, open(second, "rb") as fb:
        while True:
            chunk = fa.read(IO_CHUNK)
            if chunk != fb.read(IO_CHUNK):
                return False
            if not chunk:
                return True


def _is_locked(path, app_name):
    try:
        with open(path, "r+b"):
            return False
    except OSError as exc:
        winerror = getattr(exc, "winerror", None)
        if exc.errno == errno.ETXTBSY or winerror in (32, 33):
            _warn(f"Файл {os.path.basename(path)} занят — полностью закройте {app_name} и повторите.")
        elif exc.errno in (errno.EACCES, errno.EPERM):
            _warn(f"Нет прав на запись в {os.path.basename(path)} — запустите {APP_NAME} от имени администратора.")
        else:
            _warn(f"Не удалось открыть файл для записи: {exc}")
        return True


def _mapped(path):
    class _MappedCtx:
        def __init__(self, file_path):
            self.file_path = file_path
            self.fh = None
            self.mm = None

        def __enter__(self):
            self.fh = open(self.file_path, "rb")
            size = os.path.getsize(self.file_path)
            if size == 0:
                return b""
            self.mm = mmap.mmap(self.fh.fileno(), 0, access=mmap.ACCESS_READ)
            return self.mm

        def __exit__(self, *_):
            if self.mm is not None:
                self.mm.close()
            if self.fh is not None:
                self.fh.close()

    return _MappedCtx(path)


def _pe_info(path):
    """Возвращает исполняемые диапазоны PE-файла и архитектуру (x64/arm64)."""
    file_size = os.path.getsize(path)
    with open(path, "rb") as fh:
        def read_exact(off, size):
            fh.seek(off)
            buf = fh.read(size)
            if len(buf) != size:
                raise ValueError("Повреждённый заголовок PE")
            return buf

        if read_exact(0, 2) != b"MZ":
            raise ValueError("Файл не является PE-исполняемым")
        pe_off = struct.unpack("<I", read_exact(0x3C, 4))[0]
        if read_exact(pe_off, 4) != b"PE\0\0":
            raise ValueError("Неверная сигнатура PE")
        coff = read_exact(pe_off + 4, 20)
        arch = PE_ARCH_MAP.get(struct.unpack_from("<H", coff, 0)[0])
        sec_count = struct.unpack_from("<H", coff, 2)[0]
        opt_size = struct.unpack_from("<H", coff, 16)[0]
        sec_table = pe_off + 24 + opt_size
        raw_ranges = []
        for idx in range(sec_count):
            sec = read_exact(sec_table + idx * 40, 40)
            raw_size, raw_off = struct.unpack_from("<II", sec, 16)
            chars = struct.unpack_from("<I", sec, 36)[0]
            if chars & PE_SCN_MEM_EXECUTE:
                start = max(0, raw_off)
                end = min(file_size, raw_off + raw_size)
                if start < end:
                    raw_ranges.append((start, end))
        merged = []
        for start, end in sorted(raw_ranges):
            if merged and start <= merged[-1][1]:
                merged[-1] = (merged[-1][0], max(merged[-1][1], end))
            else:
                merged.append((start, end))
        return tuple(merged), arch


def _unique_match(pattern, data, ranges, label, accept=None):
    found = None
    for start, end in ranges:
        pos = start
        while pos < end:
            m = pattern.search(data, pos, end)
            if not m:
                break
            next_pos = max(m.end(), m.start() + 1)
            if accept is not None and not accept(data, m, start, end):
                pos = next_pos
                continue
            if found is not None:
                raise SignatureAmbiguous(f"Сигнатура «{label}» не уникальна — патч отменён")
            found = m
            pos = next_pos
    return found


class Gate:
    """Сигнатура и байтовая замена для конкретной архитектуры."""

    def __init__(self, sig, patched, fix, offset=0, desc="", arch=None, accept=None):
        self.sig = re.compile(sig, re.S)
        self.patched = re.compile(patched, re.S)
        self.fix = fix
        self.offset = offset
        self.desc = desc
        self.arch = arch
        self.accept = accept

    def find(self, data, ranges=None):
        search_ranges = ranges or ((0, len(data)),)
        orig = _unique_match(self.sig, data, search_ranges, "оригинал", self.accept)
        done = _unique_match(self.patched, data, search_ranges, "патч", self.accept)
        if orig and done:
            raise SignatureAmbiguous("Найдены одновременно и оригинальная, и патченная сигнатуры")
        if done:
            return STATUS_PATCHED, done.start() + self.offset
        if orig:
            return STATUS_UNPATCHED, orig.start() + self.offset
        raise SignatureNotFound("Сигнатура не найдена (неподдерживаемая версия файла)")


class MultiGate:
    """Набор сигнатур для разных архитектур (x64 / arm64)."""

    def __init__(self, *gates, desc=""):
        self.gates = gates
        self.desc = desc

    def resolve(self, data, ranges=None, arch=None):
        matches = []
        for gate in self.gates:
            if arch is not None and gate.arch is not None and gate.arch != arch:
                continue
            try:
                kind, off = gate.find(data, ranges)
                matches.append((kind, off, gate))
            except SignatureNotFound:
                pass
        if len(matches) > 1:
            raise SignatureAmbiguous("Совпало несколько архитектурных сигнатур")
        if matches:
            return matches[0]
        raise SignatureNotFound("Подходящая сигнатура не найдена (неподдерживаемая версия файла)")


def _cli_arm64_context(data, match, start, _end):
    off = match.start()
    if off - 8 < start:
        return False
    cbnz_x1, cbz_x0 = struct.unpack_from("<II", data, off - 8)
    return (cbnz_x1 & 0xFF00001F) == 0xB5000001 and (cbz_x0 & 0xFF00001F) == 0xB4000000


CLI_GATE = MultiGate(
    Gate(
        rb"\x48\x85\xc9\x0f\x84....\x80\x79\x08\x00\x0f\x85....\x48\x89\xc8\xe8...."
        rb"\x48\x8b\x0c\x24\x48\x89\x8c\x24\x98\x00\x00\x00"
        rb"\x48\x8b\x4c\x24\x08\x48\x89\x4c\x24\x58",
        rb"\x48\x85\xc9\x0f\x84....\x48\x85\xc9\x90\x0f\x85....\x48\x89\xc8\xe8...."
        rb"\x48\x8b\x0c\x24\x48\x89\x8c\x24\x98\x00\x00\x00"
        rb"\x48\x8b\x4c\x24\x08\x48\x89\x4c\x24\x58",
        b"\x48\x85\xc9\x90",
        offset=9,
        desc="eligibility screen off (x64)",
        arch="x64",
    ),
    Gate(
        rb"\x02\x20\x40\x39[\x02\x22\x42\x62\x82\xa2\xc2\xe2].[\x00-\x07]\x37"
        rb"...[\x94-\x97]\xe0\x4b\x00\xf9\xe1\x2b\x00\xf9\xe0\x03\x7c\xb2",
        rb"\x22\x00\x80\x52[\x02\x22\x42\x62\x82\xa2\xc2\xe2].[\x00-\x07]\x37"
        rb"...[\x94-\x97]\xe0\x4b\x00\xf9\xe1\x2b\x00\xf9\xe0\x03\x7c\xb2",
        b"\x22\x00\x80\x52",
        desc="eligibility screen off (arm64)",
        arch="arm64",
        accept=_cli_arm64_context,
    ),
    desc="eligibility screen off",
)

MANAGER_GATE_ARM64 = Gate(
    rb"\x03\x20\x40\x39[\x03\x23\x43\x63\x83\xa3\xc3\xe3]."
    rb"[\x00-\x07]\x36\xe3\x13\x48\xa9\x03\x10\x06\xa9",
    rb"\x23\x00\x80\x52\x03\x20\x00\x39\xe3\x13\x48\xa9\x03\x10\x06\xa9",
    b"\x23\x00\x80\x52\x03\x20\x00\x39",
    desc="hasValidAuth=true (arm64)",
    arch="arm64",
)

MANAGER_GATE = MultiGate(
    Gate(
        rb"\x80\x78\x08\x00\x74.\x48\x8b\x54\x24\x78\x48\x89\x50\x60",
        rb"\xc6\x40\x08\x01\x90\x90\x48\x8b\x54\x24\x78\x48\x89\x50\x60",
        b"\xc6\x40\x08\x01\x90\x90",
        desc="hasValidAuth=true",
        arch="x64",
    ),
    MANAGER_GATE_ARM64,
    desc="hasValidAuth=true",
)

EXTENSION_GATE = MultiGate(
    Gate(
        rb"\x80\x78\x08\x00\x74.\x48\x8b\x54\x24\x70\x48\x89\x50\x60",
        rb"\xc6\x40\x08\x01\x90\x90\x48\x8b\x54\x24\x70\x48\x89\x50\x60",
        b"\xc6\x40\x08\x01\x90\x90",
        desc="hub hasValidAuth=true",
        arch="x64",
    ),
    MANAGER_GATE_ARM64,
    desc="hub hasValidAuth=true",
)

BINARY_GATES = (CLI_GATE, MANAGER_GATE, EXTENSION_GATE)

IDE_RE = re.compile(rb"(resetIsTierGCPTos\(\),)this\.[A-Za-z_$0-9]+\.isGoogleInternal")
IDE_DONE_RE = re.compile(re.escape(b"resetIsTierGCPTos(),true"))


@functools.lru_cache(maxsize=1)
def _reg_install_dirs():
    dirs = []
    reg_paths = (
        (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Uninstall"),
        (winreg.HKEY_LOCAL_MACHINE, r"Software\Microsoft\Windows\CurrentVersion\Uninstall"),
        (winreg.HKEY_LOCAL_MACHINE, r"Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"),
    )
    for hive, subkey_path in reg_paths:
        try:
            with winreg.OpenKey(hive, subkey_path) as key:
                count = winreg.QueryInfoKey(key)[0]
                for idx in range(count):
                    try:
                        with winreg.OpenKey(key, winreg.EnumKey(key, idx)) as sub:
                            name = str(winreg.QueryValueEx(sub, "DisplayName")[0]).lower()
                            if "antigravity" in name:
                                loc = winreg.QueryValueEx(sub, "InstallLocation")[0]
                                if loc:
                                    dirs.append(loc)
                    except OSError:
                        continue
        except OSError:
            continue
    return dirs


@functools.lru_cache(maxsize=1)
def _roots():
    candidates = []
    for var in ("LOCALAPPDATA", "ProgramW6432", "PROGRAMFILES", "PROGRAMFILES(X86)", "ProgramData", "APPDATA"):
        base = os.environ.get(var)
        if base:
            candidates.extend((base, os.path.join(base, "Programs")))
    userprofile = os.environ.get("USERPROFILE", "")
    candidates.extend((
        os.path.join(userprofile, "scoop", "apps"),
        os.path.join(os.environ.get("SCOOP", ""), "apps"),
    ))
    candidates.extend(_reg_install_dirs())

    seen = set()
    roots = []
    for c in candidates:
        if c and os.path.isdir(c):
            key = os.path.normcase(os.path.realpath(c))
            if key not in seen:
                seen.add(key)
                roots.append(c)
    return roots


def _dedup_newest(paths):
    existing = sorted((p for p in paths if os.path.exists(p)), key=os.path.getmtime, reverse=True)
    seen = set()
    result = []
    for p in existing:
        key = os.path.normcase(os.path.realpath(p))
        if key not in seen:
            seen.add(key)
            result.append(p)
    return result


def _find_marker(rel):
    hits = []
    for root in _roots():
        hits.extend(glob.glob(os.path.join(root, "*ntigravity*", rel)))
        hits.extend(glob.glob(os.path.join(root, "*ntigravity*", "*", rel)))
        direct = os.path.join(root, rel)
        if os.path.isfile(direct):
            hits.append(direct)
    return _dedup_newest(hits)


def _resolve_target(target, override=None):
    if override:
        return override if os.path.isfile(override) else None
    if target == "ide":
        hits = _find_marker(os.path.join("resources", "app", "out", "main.js"))
        return hits[0] if hits else None
    if target == "manager":
        hits = _find_marker(os.path.join("resources", "bin", "language_server.exe"))
        return hits[0] if hits else None
    if target == "cli":
        candidates = []
        which = shutil.which("agy")
        if which:
            candidates.append(which)
        for root in _roots():
            candidates.extend(glob.glob(os.path.join(root, "agy", "bin", "agy.exe")))
            candidates.extend(glob.glob(os.path.join(root, "agy", "*", "bin", "agy.exe")))
            candidates.extend(glob.glob(os.path.join(root, "agy*", "agy.exe")))
        hits = _dedup_newest(candidates)
        return hits[0] if hits else None
    if target == "extension":
        hits = _dedup_newest([os.path.join(os.path.expanduser("~"), ".gemini", "bin", "agy.exe")])
        return hits[0] if hits else None
    return None


def _binary_backup_matches(path, bak):
    try:
        bak_ranges, bak_arch = _pe_info(bak)
        cur_ranges, cur_arch = _pe_info(path)
        if bak_ranges != cur_ranges or bak_arch != cur_arch:
            return False
        replacements = []
        with _mapped(bak) as b_data, _mapped(path) as c_data:
            if len(b_data) != len(c_data):
                return False
            for gate in BINARY_GATES:
                try:
                    b_kind, b_off, _ = gate.resolve(b_data, bak_ranges, bak_arch)
                    c_kind, c_off, c_gate = gate.resolve(c_data, cur_ranges, cur_arch)
                except LookupError:
                    continue
                if b_kind == STATUS_UNPATCHED and c_kind == STATUS_PATCHED and b_off == c_off:
                    replacements.append((c_off, c_gate.fix))
            if not replacements:
                return False
            expected = bytearray(b_data)
            for off, fix in replacements:
                expected[off : off + len(fix)] = fix
            return expected == c_data
    except (LookupError, OSError, ValueError):
        return False


def _has_any_binary_patch(path):
    return any(_gate_status(path, g) == STATUS_PATCHED for g in BINARY_GATES)


def _make_backup(path, binary=False):
    bak = path + BAK
    if os.path.exists(bak):
        if _files_equal(path, bak):
            if not binary or not _has_any_binary_patch(bak):
                return bak
            raise OSError("В бэкапе уже содержится патч — сначала восстановите оригинал")
        if binary and _binary_backup_matches(path, bak):
            return bak
    if binary and _has_any_binary_patch(path):
        raise OSError("Не найден чистый бэкап для уже пропатченного файла")
    if os.path.exists(bak):
        _info(f"Обновление устаревшего бэкапа -> {os.path.basename(bak)}")
    else:
        _info(f"Создание бэкапа -> {os.path.basename(bak)}")
    shutil.copy2(path, bak)
    if not _files_equal(path, bak):
        raise OSError("Не удалось проверить целостность бэкапа")
    return bak


def _gate_status(path, gate):
    try:
        ranges, arch = _pe_info(path)
        with _mapped(path) as data:
            return gate.resolve(data, ranges, arch)[0]
    except (LookupError, OSError, ValueError):
        return STATUS_UNKNOWN


def _ide_state(data):
    ranges = ((0, len(data)),)
    orig = _unique_match(IDE_RE, data, ranges, "оригинал IDE")
    done = _unique_match(IDE_DONE_RE, data, ranges, "патч IDE")
    if orig and done:
        raise SignatureAmbiguous("Найдены одновременно и оригинальная, и патченная сигнатуры IDE")
    if orig:
        return STATUS_UNPATCHED
    if done:
        return STATUS_PATCHED
    raise SignatureNotFound("Сигнатура IDE не найдена (неподдерживаемая версия)")


def _ide_status(path):
    try:
        with _mapped(path) as data:
            return _ide_state(data)
    except (LookupError, OSError, ValueError):
        return STATUS_UNKNOWN


def target_status(target, path):
    if not path:
        return STATUS_NOT_FOUND
    if target == "ide":
        return _ide_status(path)
    gate = {"cli": CLI_GATE, "manager": MANAGER_GATE, "extension": EXTENSION_GATE}[target]
    return _gate_status(path, gate)


def _patch_binary(path, gate, app_name):
    if _is_locked(path, app_name):
        return False
    try:
        ranges, arch = _pe_info(path)
        with _mapped(path) as data:
            kind, offset, matched = gate.resolve(data, ranges, arch)
    except (LookupError, OSError, ValueError) as exc:
        _warn(str(exc))
        return False

    if kind == STATUS_PATCHED:
        _ok(f"{app_name}: уже пропатчен.")
        return True

    try:
        bak = _make_backup(path, binary=True)
    except OSError as exc:
        _warn(f"{app_name}: ошибка бэкапа — {exc}")
        return False

    with tempfile.TemporaryDirectory(prefix="agypatch-") as tmp:
        before = os.path.join(tmp, "before")
        shutil.copy2(path, before)
        if not _files_equal(before, bak) and not _binary_backup_matches(before, bak):
            _warn(f"{app_name}: файл изменился во время создания бэкапа")
            return False

        write_started = False
        try:
            with open(path, "r+b") as fh:
                with mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ) as mm:
                    cur_kind, cur_off, cur_gate = gate.resolve(mm, ranges, arch)
                if cur_kind != STATUS_UNPATCHED or cur_off != offset or cur_gate is not matched:
                    raise OSError("Файл изменился перед записью патча")
                fh.seek(offset)
                write_started = True
                fh.write(matched.fix)
                fh.flush()
                os.fsync(fh.fileno())
            with _mapped(path) as data:
                if gate.resolve(data, ranges, arch) != (STATUS_PATCHED, offset, matched):
                    raise OSError("Проверка после записи не пройдена")
        except (OSError, LookupError, ValueError) as exc:
            if write_started:
                try:
                    shutil.copy2(before, path)
                except OSError:
                    _warn(f"{app_name}: сбой записи и автоматического отката — восстановите {os.path.basename(bak)} вручную")
                    return False
            _warn(f"{app_name}: не удалось применить патч ({exc})")
            return False

    _ok(f"{app_name}: патч успешно применён ({matched.desc} @ 0x{offset:x}).")
    return True


def _patch_ide(path):
    app_name = TARGET_LABELS["ide"]
    if _is_locked(path, app_name):
        return False
    with open(path, "rb") as fh:
        data = fh.read()
    try:
        kind = _ide_state(data)
    except LookupError as exc:
        _warn(str(exc))
        return False
    if kind == STATUS_PATCHED:
        _ok(f"{app_name}: уже пропатчен.")
        return True

    match = IDE_RE.search(data)
    offset = match.end(1)
    try:
        bak = _make_backup(path)
    except OSError as exc:
        _warn(f"{app_name}: ошибка бэкапа — {exc}")
        return False

    try:
        patched, count = IDE_RE.subn(rb"\1true", data, count=1)
        if count != 1:
            raise OSError("Не удалось выполнить замену сигнатуры IDE")
        with open(path, "wb") as fh:
            fh.write(patched)
            fh.flush()
            os.fsync(fh.fileno())
        with _mapped(path) as verified:
            if _ide_state(verified) != STATUS_PATCHED:
                raise OSError("Проверка IDE после записи не пройдена")
    except (OSError, LookupError) as exc:
        try:
            shutil.copy2(bak, path)
        except OSError:
            _warn(f"{app_name}: ошибка записи и отката — восстановите {os.path.basename(bak)} вручную")
            return False
        _warn(f"{app_name}: ошибка патчинга ({exc})")
        return False

    for base in (
        os.path.expandvars(r"%USERPROFILE%\scoop\persist\antigravity-ide\data\user-data"),
        os.path.expandvars(r"%APPDATA%\Antigravity IDE"),
    ):
        for sub in ("CachedData", os.path.join("Code Cache", "js")):
            cache_dir = os.path.join(base, sub)
            if os.path.isdir(cache_dir):
                shutil.rmtree(cache_dir, ignore_errors=True)

    _ok(f"{app_name}: патч успешно применён (isGoogleInternal=true @ 0x{offset:x}).")
    return True


def patch_target(target, path):
    label = TARGET_LABELS[target]
    if target == "ide":
        return _patch_ide(path)
    gate = {"cli": CLI_GATE, "manager": MANAGER_GATE, "extension": EXTENSION_GATE}[target]
    return _patch_binary(path, gate, label)


def restore_target(target, path):
    label = TARGET_LABELS[target]
    bak = path + BAK
    if not os.path.exists(bak):
        _warn(f"{label}: резервная копия ({os.path.basename(bak)}) не найдена — откат невозможен.")
        return False
    if target_status(target, path) != STATUS_PATCHED:
        _info(f"{label}: файл не пропатчен — откат не требуется.")
        return True
    if _is_locked(path, label):
        return False
    if target_status(target, bak) != STATUS_UNPATCHED:
        _warn(f"{label}: резервная копия повреждена или не является оригиналом.")
        return False
    try:
        shutil.copy2(bak, path)
    except OSError as exc:
        _warn(f"{label}: не удалось восстановить файл ({exc})")
        return False
    if target_status(target, path) != STATUS_UNPATCHED:
        _warn(f"{label}: проверка после отката не пройдена.")
        return False
    _ok(f"{label}: оригинальный файл успешно восстановлен из бэкапа.")
    return True


def scan_all(overrides):
    _reg_install_dirs.cache_clear()
    _roots.cache_clear()

    def scan_one(t):
        p = _resolve_target(t, overrides.get(t))
        return t, p, target_status(t, p)

    paths = {}
    statuses = {}
    with ThreadPoolExecutor(max_workers=len(TARGETS)) as pool:
        for t, p, st in pool.map(scan_one, TARGETS):
            paths[t] = p
            statuses[t] = st
    return paths, statuses


def _color_status(status):
    if status == STATUS_PATCHED:
        return f"{GREEN}{status}{RESET}"
    if status == STATUS_UNPATCHED:
        return f"{YELLOW}{status}{RESET}"
    if status in (STATUS_NOT_FOUND, STATUS_UNKNOWN):
        return f"{RED}{status}{RESET}"
    return f"{CYAN}{status}{RESET}"


def _print_fastfetch_header(statuses):
    info_lines = [
        f"{BOLD}{CYAN}{APP_NAME} v{APP_VERSION}{RESET} {DIM}— патчер Antigravity{RESET}",
        f"{DIM}{'-' * 42}{RESET}",
        f"{BOLD}{'Система:':<20}{RESET}{platform.system()} {platform.release()} ({platform.machine()})",
        f"{BOLD}{'Python:':<20}{RESET}{platform.python_version()}",
    ]
    for target in TARGETS:
        label = TARGET_LABELS[target]
        info_lines.append(f"{BOLD}{label + ':':<20}{RESET}{_color_status(statuses.get(target, STATUS_UNKNOWN))}")

    rows = max(len(ANTIGRAVITY_LOGO), len(info_lines))
    print()
    for i in range(rows):
        logo_part = ANTIGRAVITY_LOGO[i] if i < len(ANTIGRAVITY_LOGO) else " " * 22
        info_part = info_lines[i] if i < len(info_lines) else ""
        print(f"  {logo_part}   {info_part}")
    print()


def _read_key():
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


def _prompt_menu(title, options, statuses):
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


def _show_detailed_status(targets, paths, statuses):
    for t in targets:
        label = TARGET_LABELS[t]
        path = paths.get(t)
        print(f"  {BOLD}{label}{RESET}")
        print(f"    Статус: {_color_status(statuses.get(t, STATUS_UNKNOWN))}")
        if path:
            bak_exists = os.path.exists(path + BAK)
            bak_text = f"{GREEN}есть{RESET}" if bak_exists else f"{DIM}нет{RESET}"
            print(f"    Файл:   {DIM}{path}{RESET}")
            print(f"    Бэкап:  {bak_text}")
        else:
            print(f"    Файл:   {RED}не найден на этом ПК{RESET}")
        print()


def interactive_menu(overrides):
    _enable_console()
    while True:
        paths, statuses = scan_all(overrides)

        target_options = [
            (t, f"{TARGET_LABELS[t]:<20} [{_color_status(statuses.get(t, STATUS_UNKNOWN))}]")
            for t in TARGETS
        ]
        target_options.append(("patch_all", f"{GREEN}Пропатчить всё{RESET}       {DIM}(все найденные приложения){RESET}"))
        target_options.append(("exit", "Выход"))

        selected = _prompt_menu("Выберите приложение:", target_options, statuses)
        if selected is None or selected == "exit":
            _clear_screen()
            return 0

        if selected == "patch_all":
            action = "patch"
            chosen = list(TARGETS)
        else:
            action_options = [
                ("patch", "Установить патч   — снять ограничение"),
                ("restore", "Откатить патч     — вернуть оригинал из бэкапа"),
                ("status", "Проверить статус  — путь, бэкап и состояние"),
                ("back", "Назад"),
            ]
            action = _prompt_menu(f"Действие для {TARGET_LABELS[selected]}:", action_options, statuses)
            if action is None or action == "back":
                continue
            chosen = [selected]

        _clear_screen()
        _print_fastfetch_header(statuses)

        if action == "status":
            _show_detailed_status(chosen, paths, statuses)
        elif selected != "patch_all" and not paths.get(selected):
            _warn(f"{TARGET_LABELS[selected]} не найден на этом ПК.")
            _info(f"Установите приложение или укажите путь вручную: --path-{selected} <путь>")
        else:
            found = [t for t in chosen if paths.get(t)]
            if not found:
                _warn("Ни одно из приложений Antigravity не найдено на этом ПК.")
            else:
                for t in found:
                    if action == "patch":
                        patch_target(t, paths[t])
                    elif action == "restore":
                        restore_target(t, paths[t])

        try:
            input(f"\n  {DIM}Нажмите Enter, чтобы вернуться в меню...{RESET}")
        except (EOFError, KeyboardInterrupt):
            print()
            return 0


def run_cli(action, targets, overrides):
    paths, statuses = scan_all(overrides)
    if action == "status":
        _print_fastfetch_header(statuses)
        _show_detailed_status(targets, paths, statuses)
        return 0

    rc = 0
    for t in targets:
        path = paths.get(t)
        if not path:
            _warn(f"{TARGET_LABELS[t]}: не найден (укажите --path-{t})")
            continue
        ok = patch_target(t, path) if action == "patch" else restore_target(t, path)
        if not ok:
            rc = 1
    return rc


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog=APP_NAME,
        description=f"{APP_NAME} v{APP_VERSION}: патчер ограничений Antigravity (by {APP_AUTHOR}).",
    )
    parser.add_argument("-v", "--version", action="version", version=f"{APP_NAME} {APP_VERSION}")
    parser.add_argument("action", choices=("menu", "status", "patch", "restore"), nargs="?", default=None)
    parser.add_argument("targets", nargs="*", default=[], metavar="{" + ",".join(TARGETS) + "}")
    for t in TARGETS:
        parser.add_argument(f"--path-{t}", help=f"явный путь для {TARGET_LABELS[t]}")
    args = parser.parse_args(argv)

    invalid = [t for t in args.targets if t not in TARGETS]
    if invalid:
        parser.error(f"Неизвестная цель: {', '.join(invalid)} (доступно: {', '.join(TARGETS)})")

    overrides = {t: getattr(args, f"path_{t}") for t in TARGETS}

    if args.action in (None, "menu"):
        if not _ensure_admin():
            return 1
        return interactive_menu(overrides)

    if args.action in ("patch", "restore") and not _ensure_admin():
        return 1

    targets = args.targets if args.targets else list(TARGETS)
    return run_cli(args.action, targets, overrides)


if __name__ == "__main__":
    raise SystemExit(main())
