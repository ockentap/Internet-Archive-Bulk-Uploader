@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 bulk-upload.py --gui
    if errorlevel 1 pause
    goto :eof
)
where python >nul 2>nul
if %errorlevel%==0 (
    python bulk-upload.py --gui
    if errorlevel 1 pause
    goto :eof
)
echo Python 3.10+ is required to run the uploader from source:
echo   https://www.python.org/downloads/
echo Or download the prebuilt executable from the Releases page.
pause
