@echo off
if not exist "A:\CLAUDE WORK\repos\thumbnails-maker\node_modules\electron\dist\electron.exe" (echo The hard drive A: is not connected. & pause & exit /b)
cd /d "A:\CLAUDE WORK\repos\thumbnails-maker"
start "" "node_modules\electron\dist\electron.exe" .
