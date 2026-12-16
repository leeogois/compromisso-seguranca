# Pergunta 1x por dia (ao entrar ou desbloquear o notebook) se quer atualizar o Painel de Segurança.
$dir  = Join-Path $env:LOCALAPPDATA 'PainelSeguranca'
New-Item -ItemType Directory -Force -Path $dir | Out-Null
$flag = Join-Path $dir 'ultima_pergunta.txt'
$hoje = (Get-Date).ToString('yyyy-MM-dd')
if ((Test-Path $flag) -and ((Get-Content $flag -Raw).Trim() -eq $hoje)) { exit }
Set-Content -Path $flag -Value $hoje

Add-Type -AssemblyName System.Windows.Forms
$msg = "Quer atualizar o Painel de Compromissos de Segurança agora?`n`n" +
       "A atualização roda no app do Claude e leva de 20 a 40 minutos.`n" +
       "Deixe o notebook ligado enquanto isso."
$r = [System.Windows.Forms.MessageBox]::Show($msg, 'Painel de Segurança', 'YesNo', 'Question',
       'Button1', [System.Windows.Forms.MessageBoxOptions]::DefaultDesktopOnly)
if ($r -ne 'Yes') { exit }

$pedido = "Execute agora a tarefa agendada 'Atualizar painel de compromissos de segurança'."
Set-Clipboard -Value $pedido

$atalho = Get-ChildItem -Path "$env:APPDATA\Microsoft\Windows\Start Menu\Programs",
                              "$env:ProgramData\Microsoft\Windows\Start Menu\Programs" `
            -Recurse -Filter 'Claude*.lnk' -ErrorAction SilentlyContinue | Select-Object -First 1
if ($atalho) { Start-Process $atalho.FullName } else { Start-Process 'claude://' }

[System.Windows.Forms.MessageBox]::Show(
  "Abri o app do Claude.`n`nO pedido já está copiado: abra uma conversa, cole com Ctrl+V e envie.`n`n" +
  "Ou, na tela de Tarefas agendadas, clique em 'Executar agora' na tarefa 'Atualizar painel de compromissos de segurança'.",
  'Painel de Segurança', 'OK', 'Information', 'Button1',
  [System.Windows.Forms.MessageBoxOptions]::DefaultDesktopOnly) | Out-Null
