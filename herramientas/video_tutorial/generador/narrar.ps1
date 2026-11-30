# Genera un WAV por escena con una voz en español (voces de Windows / OneCore).
# Uso: powershell -File narrar.ps1 [-Listar] [-NombreVoz Raul|Sabina]
param([switch]$Listar, [string]$NombreVoz = "Raul")
$ErrorActionPreference = 'Stop'
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null = [Windows.Media.SpeechSynthesis.SpeechSynthesizer, Windows.Media.SpeechSynthesis, ContentType = WindowsRuntime]
$null = [Windows.Storage.Streams.DataReader, Windows.Storage.Streams, ContentType = WindowsRuntime]
$asTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function Esperar($op, [Type]$tipo) { $t = $asTask.MakeGenericMethod($tipo).Invoke($null, @($op)); $t.Wait(-1) | Out-Null; $t.Result }

$voces = [Windows.Media.SpeechSynthesis.SpeechSynthesizer]::AllVoices
if ($Listar) { $voces | ForEach-Object { "$($_.DisplayName) | $($_.Language) | $($_.Gender)" }; exit }
$voz = $voces | Where-Object { $_.DisplayName -like "*$NombreVoz*" -and $_.Language -like "es-*" } | Select-Object -First 1
if (-not $voz) { $voz = $voces | Where-Object { $_.Language -eq "es-MX" } | Select-Object -First 1 }
if (-not $voz) { $voz = $voces | Where-Object { $_.Language -like 'es-*' } | Select-Object -First 1 }
if (-not $voz) { throw 'No hay ninguna voz en español instalada.' }
"Voz: $($voz.DisplayName) ($($voz.Language))"

$s = New-Object Windows.Media.SpeechSynthesis.SpeechSynthesizer
$s.Voice = $voz
try { $s.Options.SpeakingRate = 0.95 } catch {}
$escenas = Get-Content (Join-Path $aqui 'escenas.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$dir = Join-Path $aqui 'audio'; New-Item -ItemType Directory -Force $dir | Out-Null
foreach ($e in $escenas) {
  $stream = Esperar ($s.SynthesizeTextToStreamAsync($e.voz)) ([Windows.Media.SpeechSynthesis.SpeechSynthesisStream])
  $reader = New-Object Windows.Storage.Streams.DataReader($stream.GetInputStreamAt(0))
  $n = Esperar ($reader.LoadAsync([uint32]$stream.Size)) ([uint32])
  $bytes = New-Object byte[] $n; $reader.ReadBytes($bytes)
  [IO.File]::WriteAllBytes((Join-Path $dir "voz_$($e.id).wav"), $bytes)
  "ok voz_$($e.id).wav"
}
