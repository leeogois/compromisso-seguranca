# Instala o aviso "Quer atualizar o painel?" ao entrar ou desbloquear o Windows (só para este usuário).
$dir = Join-Path $env:LOCALAPPDATA 'PainelSeguranca'
New-Item -ItemType Directory -Force -Path $dir | Out-Null
Copy-Item -Path (Join-Path $PSScriptRoot 'pergunta_painel.ps1') -Destination $dir -Force
$script = Join-Path $dir 'pergunta_painel.ps1'
$user = "$env:USERDOMAIN\$env:USERNAME"

$acao = New-ScheduledTaskAction -Execute 'powershell.exe' `
  -Argument "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$script`""
$aoEntrar = New-ScheduledTaskTrigger -AtLogOn -User $user
$aoEntrar.Delay = 'PT1M'
$cls = Get-CimClass -Namespace 'ROOT\Microsoft\Windows\TaskScheduler' -ClassName 'MSFT_TaskSessionStateChangeTrigger'
$aoDesbloquear = New-CimInstance -CimClass $cls -ClientOnly
$aoDesbloquear.StateChange = 8      # desbloqueio da sessão (volta da suspensão/tela bloqueada)
$aoDesbloquear.UserId = $user
$aoDesbloquear.Delay = 'PT30S'
$aoDesbloquear.Enabled = $true
$conf = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable
$quem = New-ScheduledTaskPrincipal -UserId $user -LogonType Interactive -RunLevel Limited

Register-ScheduledTask -TaskName 'Painel Seguranca - perguntar atualizacao' -Action $acao `
  -Trigger @($aoEntrar, $aoDesbloquear) -Settings $conf -Principal $quem -Force | Out-Null
Write-Host ''
Write-Host 'Pronto! A pergunta vai aparecer 1 vez por dia, ao entrar ou desbloquear o notebook.' -ForegroundColor Green
