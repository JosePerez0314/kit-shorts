@echo off
rem Doble clic aqui para instalar Kit Shorts en Windows.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0instalar.ps1"
if errorlevel 1 pause
