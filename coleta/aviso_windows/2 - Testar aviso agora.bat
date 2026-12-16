@echo off
rem Mostra a pergunta agora, para testar (apaga o registro de hoje antes)
del "%LOCALAPPDATA%\PainelSeguranca\ultima_pergunta.txt" 2>nul
powershell -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "%LOCALAPPDATA%\PainelSeguranca\pergunta_painel.ps1"
