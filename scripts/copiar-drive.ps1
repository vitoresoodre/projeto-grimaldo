# Copia o projeto para a pasta do Google Drive escolhida pelo autor.
# So acrescenta e atualiza: nunca apaga nada no Drive. ASCII de proposito (PowerShell 5.1).
# Uso: powershell -NoProfile -ExecutionPolicy Bypass -File scripts/copiar-drive.ps1 -Destino "G:\Meu Drive\Projeto Grimaldo"
param([Parameter(Mandatory = $true)][string]$Destino)
$origem = (Split-Path -Parent $PSScriptRoot).TrimEnd('\')
$Destino = $Destino.TrimEnd('\')
$pai = Split-Path -Parent $Destino
if (-not $pai -or -not (Test-Path -LiteralPath $pai)) { Write-Output "FALTA: a pasta $pai nao existe. O Google Drive esta aberto?"; exit 1 }
if (($Destino + '\').StartsWith($origem + '\', [StringComparison]::OrdinalIgnoreCase)) { Write-Output 'ERRO: o destino fica dentro do projeto.'; exit 1 }
robocopy $origem $Destino /E /XO /R:2 /W:2 /XD .git __pycache__ /XF .env settings.local.json /NFL /NDL /NJH /NJS /NP | Out-Null
# No robocopy, codigos abaixo de 8 significam sucesso.
if ($LASTEXITCODE -ge 8) { Write-Output "ERRO: a copia falhou (codigo $LASTEXITCODE)."; exit 1 }
Write-Output "OK: copia atualizada em $Destino"
exit 0
