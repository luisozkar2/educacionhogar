#!/usr/bin/env bash
# Une cada captura con su narración y arma el MP4 final.
# Uso: bash armar.sh <salida.mp4>
set -euo pipefail
FB="/c/Users/Usuario/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.1-full_build/bin"
cd "$(dirname "$0")"
mkdir -p seg
: > seg/lista.txt
ANTES=0.5; DESPUES=1.0; F=0.35
for img in frames/escena_*.png; do
  id=$(basename "$img" .png); id=${id#escena_}
  wav="audio/voz_$id.wav"
  dur_voz=$("$FB/ffprobe" -v error -show_entries format=duration -of csv=p=0 "$wav")
  dur=$(awk -v a=$ANTES -v d=$dur_voz -v b=$DESPUES 'BEGIN{printf "%.3f", a+d+b}')
  fo=$(awk -v d=$dur -v f=$F 'BEGIN{printf "%.3f", d-f}')
  "$FB/ffmpeg" -loglevel error -y -loop 1 -framerate 30 -i "$img" -i "$wav" \
    -filter_complex "[0:v]scale=1920:1080,format=yuv420p,fade=t=in:st=0:d=$F,fade=t=out:st=$fo:d=$F[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,adelay=500:all=1,apad[a]" \
    -map "[v]" -map "[a]" -t "$dur" -c:v libx264 -preset medium -crf 20 -tune stillimage -r 30 -c:a aac -b:a 160k "seg/$id.mp4"
  echo "file '$id.mp4'" >> seg/lista.txt
  echo "escena $id: ${dur}s"
done
"$FB/ffmpeg" -loglevel error -y -f concat -safe 0 -i seg/lista.txt -c copy -movflags +faststart "$1"
"$FB/ffprobe" -v error -show_entries format=duration,size -of default=nw=1 "$1"
