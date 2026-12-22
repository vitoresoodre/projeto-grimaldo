# Mostra o que falta instalar neste computador. Nao instala nada.
# Uso: powershell -NoProfile -ExecutionPolicy Bypass -File scripts/verificar.ps1
# (Sem acentos de proposito: o PowerShell do Windows le este arquivo em outra codificacao.)

# Programas recem-instalados so aparecem apos reler o PATH do Windows.
$env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')

function Test-Program($Name, $Arguments) {
    if (-not (Get-Command $Name -ErrorAction SilentlyContinue)) { return $false }
    # Executa de verdade: o Windows novo traz um "python" falso que so abre a loja.
    try { & $Name $Arguments 2>$null | Out-Null; return ($LASTEXITCODE -eq 0) } catch { return $false }
}

$python = Test-Program 'python' @('-c', 'import sys; sys.exit(sys.version_info < (3, 9))')
$itens = [ordered]@{
    'winget'      = Test-Program 'winget' @('--version')
    'git'         = Test-Program 'git' @('--version')
    'python'      = $python
    'ffmpeg'      = (Test-Program 'ffmpeg' @('-version')) -and (Test-Program 'ffprobe' @('-version'))
    'visual-c'    = Test-Path "$env:SystemRoot\System32\msvcp140.dll"
    'transcritor' = $python -and (Test-Program 'python' @('-c', 'import faster_whisper'))
}
$falta = 0
foreach ($i in $itens.GetEnumerator()) {
    if ($i.Value) { "OK     $($i.Key)" } else { "FALTA  $($i.Key)"; $falta++ }
}
exit $falta
