#!/bin/bash
# Double-click launcher for macOS (and Linux file managers that run .command files)
cd "$(dirname "$0")" || exit 1
if command -v python3 >/dev/null 2>&1; then
    exec python3 bulk-upload.py --gui
fi
echo "Python 3.10+ is required to run the uploader from source:"
echo "  https://www.python.org/downloads/"
echo "Or download the prebuilt executable from the Releases page."
read -n 1 -s -r -p "Press any key to close..."
