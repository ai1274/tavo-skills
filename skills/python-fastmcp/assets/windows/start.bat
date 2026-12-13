@echo off
setlocal EnableExtensions DisableDelayedExpansion
pushd "%~dp0" || exit /b 1
".venv\Scripts\python.exe" "main.py"
set "rc=%errorlevel%"
popd
if not "%rc%"=="0" (
    >&2 echo Backend exited with code %rc%. Check the startup instructions in the project README.
    pause 1>&2
)
exit /b %rc%
