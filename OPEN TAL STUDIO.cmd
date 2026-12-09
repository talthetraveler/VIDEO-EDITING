@echo off
rem TAL STUDIO - double-click to open your editor at http://localhost:4400
cd /d "%~dp0system"
powershell -NoProfile -Command "try { Invoke-WebRequest -UseBasicParsing http://localhost:4400/api/status -TimeoutSec 2 | Out-Null; exit 0 } catch { exit 1 }"
if errorlevel 1 (
  start "Tal Studio server - keep this window open" /min node studio\server.mjs
  timeout /t 2 /nobreak >nul
)
start "" http://localhost:4400
