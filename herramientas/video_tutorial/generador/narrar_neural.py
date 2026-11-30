"""Genera la narración con voces neurales de Microsoft (edge-tts, no oficial).

Uso:  python narrar_neural.py [voz] [velocidad]
      voz por defecto: es-AR-TomasNeural (hombre, Argentina)
      otras: es-AR-ElenaNeural, es-MX-JorgeNeural, es-MX-DaliaNeural
      velocidad: por ejemplo "-5%" o "+0%"
Escribe audio/voz_XX.wav (48 kHz) para que armar.sh los use.
Requiere: pip install edge-tts, y ffmpeg.
"""
import asyncio
import json
import subprocess
import sys
from pathlib import Path

import edge_tts

AQUI = Path(__file__).resolve().parent
FFMPEG = Path.home() / "AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.1-full_build/bin/ffmpeg.exe"
VOZ = sys.argv[1] if len(sys.argv) > 1 else "es-AR-TomasNeural"
VELOCIDAD = sys.argv[2] if len(sys.argv) > 2 else "-4%"


async def main() -> None:
    escenas = json.loads((AQUI / "escenas.json").read_text(encoding="utf-8"))
    salida = AQUI / "audio"
    salida.mkdir(exist_ok=True)
    print(f"Voz: {VOZ} ({VELOCIDAD})")
    for e in escenas:
        mp3 = salida / f"voz_{e['id']}.mp3"
        await edge_tts.Communicate(e["voz"], VOZ, rate=VELOCIDAD).save(str(mp3))
        wav = salida / f"voz_{e['id']}.wav"
        subprocess.run([str(FFMPEG), "-loglevel", "error", "-y", "-i", str(mp3), "-ar", "48000", str(wav)], check=True)
        mp3.unlink()
        print("ok", wav.name)


asyncio.run(main())
