#!/usr/bin/env python3
"""Build the standalone IA Bulk Uploader executable for the current OS.

Requires PyInstaller:  python3 -m pip install pyinstaller
Run from anywhere:     python3 packaging/build.py
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "packaging" / "ia-bulk-uploader.spec"


def main() -> int:
    if not shutil.which("pyinstaller"):
        print("PyInstaller is not installed. Run: python3 -m pip install pyinstaller")
        return 1
    cmd = [
        "pyinstaller", "--clean", "--noconfirm",
        "--distpath", str(ROOT / "dist"),
        "--workpath", str(ROOT / "build"),
        str(SPEC),
    ]
    print(" ".join(cmd))
    return subprocess.call(cmd, cwd=str(ROOT))


if __name__ == "__main__":
    sys.exit(main())
