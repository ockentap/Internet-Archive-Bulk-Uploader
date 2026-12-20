# Internet Archive Bulk Uploader

![Internet Archive bulk-upload banner](assets/banner.png)

Bulk uploader for archive.org with a **browser GUI** for non-technical users and a **command-line
interface** for scripting. Pick a folder, sign in once, and the tool uploads what is not on the item
yet, then verifies every file by MD5.

## Browser GUI (easiest)

```bash
python3 bulk-upload.py --gui                 # opens your browser automatically
```

Or double-click a launcher: `start-gui.bat` (Windows), `start-gui.command` (macOS),
`start-gui.sh` (Linux).

The script starts a small local web server on `127.0.0.1` (random port, one-time token in the URL)
and opens the page in your default browser. There you can:

- sign in with your archive.org email and password (hidden prompt, saved once to `ia.ini`)
- enter the item identifier and pick a folder with the native folder picker
- optionally set metadata, upload workers (1–5) and force re-upload
- watch live progress, per-file verification and the final result, with a link to the item

A plain `.html` file cannot run uploads or write `ia.ini` by itself (browser sandbox), so the page
is served by the local app — the same approach VentoyPlugson uses. The packaged executable starts
this GUI directly when launched with no arguments.

## Standalone executables (no Python needed)

CI builds a standalone executable per OS on every tag (`v*`) or manual run —
see `.github/workflows/build-executables.yml` and download the artifact from the Actions/Releases
page:

- Windows: `IA-Bulk-Uploader.exe`
- Linux: `IA-Bulk-Uploader`
- macOS: `IA Bulk Uploader.app`

Build locally on the target OS:

```bash
python3 -m pip install pyinstaller
python3 packaging/build.py        # output in dist/
```

The executables are unsigned, so Windows SmartScreen ("More info → Run anyway") and macOS
Gatekeeper (right-click → Open) will ask for confirmation the first time.

## Requirements (running from source)

- Python 3.10+ (Windows, macOS and Linux)
- An archive.org account (email + password)

Dependencies are vendored in `vendor/` — nothing to install.

## Sign-in

On the first interactive run (CLI or GUI) the tool handles the archive.org login for you:

- It asks for your archive.org email and password (the password prompt is hidden).
- It saves them the same way `ia configure` does — the same `internetarchive.configure()` call,
  writing `~/.config/internetarchive/ia.ini`, which the `ia` CLI and this tool both read.
- If the `ia` CLI is not installed, it downloads it automatically into `~/.venvs/ia`
  (pinned to the vendored `internetarchive` version). On Linux/macOS it also links it at
  `~/.local/bin/ia`; on Windows the binary is `~/.venvs/ia/Scripts/ia.exe`.
- The password is never put on a command line, in the environment, in shell history or in logs.
- Later runs reuse the saved login. Unattended `--yes` runs never prompt — sign in interactively
  once first, or export `IA_ACCESS_KEY_ID` / `IA_SECRET_ACCESS_KEY`.

## Command line

```bash
python3 bulk-upload.py --gui                 # browser GUI (non-technical users)
python3 bulk-upload.py                       # interactive: pick identifier + directory
python3 bulk-upload.py my-item /path/files   # start from a given identifier/directory
python3 bulk-upload.py my-item /path --yes   # no prompts (cron, unattended; needs saved credentials)
python3 bulk-upload.py my-item /path --yes --workers 3   # 3 parallel uploads (1-5)
```

![Terminal output](assets/terminal.png)

State lives next to the `ia` CLI config in `~/.config/internetarchive/`: `identifiers.json`, `metadata.json`, `upload_log.db`.

## Behaviour

- **Resumable** — re-running skips files already on the item (SQLite upload log, shared by CLI and GUI).
- **Parallel workers** — `--workers N` (or the prompt / GUI selector), 1–5, default 1.
  Gains are sublinear: measured ~1.6–2× aggregate throughput at 3 workers vs 1
  (2 MiB files), and 5 workers can be slower than 3. The biggest win is many small
  files, where per-file round-trip overhead overlaps. Default stays 1.
- **Verification** — size + MD5 per file, after archive.org finishes indexing (waits up to 15 min).
- **Metadata** — title, description, creator, date, subject, language.
- **Pre-configured launcher** — optionally writes `<identifier>.py`, which runs that identifier/directory with `--yes` (and the chosen worker count, if it is not 1).
- **Force upload** — clears the local log and skips the IA sync so everything is really re-uploaded.
- **Exit codes** — non-zero when upload or verification fails.

## Notes

- Identifiers: 5–101 characters, `a-z A-Z 0-9 _ . -`, no spaces.
- Missing `vendor/`: `python3 -m pip install --target=vendor questionary internetarchive tqdm`

Provided as-is, no warranty.
