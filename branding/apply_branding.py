#!/usr/bin/env python3
"""Apply ElasriDask branding to a RustDesk source tree.

Usage: python3 apply_branding.py <rustdesk_source_dir>
Configuration is read from branding/config.json (next to this script).
"""
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CFG = json.loads((HERE / "config.json").read_text(encoding="utf-8"))
APP = CFG["app_name"]
COMPANY = CFG["company"]
DESC = CFG["description"]


def edit(path: Path, pairs):
    text = path.read_text(encoding="utf-8")
    for pattern, repl in pairs:
        new, n = re.subn(pattern, repl, text)
        if n == 0:
            sys.exit(f"[branding] pattern not found in {path}: {pattern}")
        text = new
    path.write_text(text, encoding="utf-8")
    print(f"[branding] patched {path}")


def copy(src: str, dst: Path):
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / src, dst)
    print(f"[branding] {src} -> {dst}")


def main(root: Path):
    # 1. Application name (install folder, service name, window titles, UI texts)
    edit(
        root / "libs/hbb_common/src/config.rs",
        [(r'(APP_NAME:\s*RwLock<String>\s*=\s*RwLock::new\()"RustDesk"', rf'\1"{APP}"')],
    )

    # 2. Windows executable metadata (Properties > Details)
    rc = root / "flutter/windows/runner/Runner.rc"
    edit(
        rc,
        [
            (r'VALUE "CompanyName", "[^"]*"', f'VALUE "CompanyName", "{COMPANY}"'),
            (r'VALUE "FileDescription", "[^"]*"', f'VALUE "FileDescription", "{DESC}"'),
            (r'VALUE "LegalCopyright", "[^"]*"',
             f'VALUE "LegalCopyright", "{APP} - based on RustDesk (AGPL-3.0)"'),
            (r'VALUE "ProductName", "[^"]*"', f'VALUE "ProductName", "{APP}"'),
        ],
    )

    # 3. Icons and logos
    copy("icon.ico", root / "res/icon.ico")
    copy("tray-icon.ico", root / "res/tray-icon.ico")
    copy("icon.png", root / "res/icon.png")
    for name in ["32x32.png", "64x64.png", "128x128.png", "128x128@2x.png"]:
        copy(name, root / "res" / name)
    copy("icon.ico", root / "flutter/windows/runner/resources/app_icon.ico")
    copy("logo.svg", root / "flutter/assets/icon.svg")
    copy("icon.png", root / "flutter/assets/icon.png")
    copy("icon.ico", root / "flutter/assets/icon.ico")
    copy("logo.png", root / "flutter/assets/logo.png")

    print(f"[branding] done: {APP}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]).resolve())
