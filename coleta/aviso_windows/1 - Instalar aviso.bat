@echo off
rem Instala o aviso diario do Painel de Seguranca
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0instalar.ps1"
echo.
pause
