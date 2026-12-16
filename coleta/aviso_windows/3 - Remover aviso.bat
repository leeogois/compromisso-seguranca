@echo off
rem Remove o aviso diario do Painel de Seguranca
schtasks /Delete /TN "Painel Seguranca - perguntar atualizacao" /F
rmdir /S /Q "%LOCALAPPDATA%\PainelSeguranca" 2>nul
echo Aviso removido.
pause
