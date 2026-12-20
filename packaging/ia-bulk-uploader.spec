# -*- mode: python ; coding: utf-8 -*-
"""PyInstaller spec for a standalone Internet Archive Bulk Uploader executable.

Build on each target OS (PyInstaller does not cross-compile):
    python packaging/build.py
Outputs to dist/: IA-Bulk-Uploader.exe (Windows), IA-Bulk-Uploader (Linux),
IA Bulk Uploader.app (macOS). With no arguments the executable starts the
browser GUI directly.
"""
import sys
from pathlib import Path
from PyInstaller.utils.hooks import collect_submodules, collect_data_files

ROOT = Path(SPECPATH).resolve().parent
VENDOR = ROOT / "vendor"
if str(VENDOR) not in sys.path:
    sys.path.insert(0, str(VENDOR))

hiddenimports = []
for pkg in ("questionary", "prompt_toolkit", "internetarchive", "tqdm",
            "requests", "urllib3", "certifi", "idna", "charset_normalizer"):
    try:
        hiddenimports += collect_submodules(pkg)
    except Exception:
        pass

datas = [(str(ROOT / "gui.html"), ".")]
for pkg in ("certifi",):
    try:
        datas += collect_data_files(pkg)
    except Exception:
        pass

a = Analysis(
    [str(ROOT / "bulk-upload.py")],
    pathex=[str(VENDOR), str(ROOT)],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="IA-Bulk-Uploader",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
if sys.platform == "darwin":
    app = BUNDLE(
        exe,
        name="IA Bulk Uploader.app",
        icon=None,
        bundle_identifier="io.github.ockentap.ia-bulk-uploader",
        info_plist={"NSHighResolutionCapable": True},
    )
