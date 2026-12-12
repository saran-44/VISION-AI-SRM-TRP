@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Create the project environment and install dependencies first.
  exit /b 1
)
".venv\Scripts\python.exe" -m vision_ai run
