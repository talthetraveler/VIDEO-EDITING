@echo off
rem LIVE EDIT - double-click to watch Claude edit at http://localhost:4410
cd /d "%~dp0system"
powershell -NoProfile -Command "try { Invoke-WebRequest -UseBasicParsing http://localhost:4410/ -TimeoutSec 2 | Out-Null; exit 0 } catch { exit 1 }"
if errorlevel 1 (
  start "Live Edit server - keep this window open" /min node studio\live\server.mjs
  timeout /t 2 /nobreak >nul
)
start "" http://localhost:4410
