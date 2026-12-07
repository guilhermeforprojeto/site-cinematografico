# Instala a skill /site-cinematografico no Claude Code (para todos os projetos).
# Uso: powershell -ExecutionPolicy Bypass -File instalar.ps1            -> %USERPROFILE%\.claude\skills\site-cinematografico
#      powershell -ExecutionPolicy Bypass -File instalar.ps1 -Projeto   -> .\.claude\skills\site-cinematografico
param([switch]$Projeto)
$ErrorActionPreference = "Stop"

$origem = Join-Path $PSScriptRoot "skills\site-cinematografico\SKILL.md"
if (-not (Test-Path $origem)) { Write-Host "Nao achei skills\site-cinematografico\SKILL.md. Rode a partir do repositorio clonado."; exit 1 }

if ($Projeto) { $destino = Join-Path (Get-Location) ".claude\skills\site-cinematografico" }
else { $destino = Join-Path $env:USERPROFILE ".claude\skills\site-cinematografico" }

New-Item -ItemType Directory -Force -Path $destino | Out-Null
Copy-Item $origem (Join-Path $destino "SKILL.md") -Force
Write-Host "Skill instalada em $destino"
Write-Host "Abra o Claude Code no seu projeto e digite: /site-cinematografico"
