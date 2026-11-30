"""Verifica imágenes (Wikimedia) y videos (oEmbed de YouTube) de una materia y guarda los títulos.

Uso: python -I verificar.py <grado> <materia>   (ej.: python -I verificar.py quinto sociales)
Escribe videos_cache.json con {id: {"titulo", "canal"}} (lo usa generar.py).
"""
import importlib
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CACHE = AQUI / "videos_cache.json"
UA = {"User-Agent": "PlanificacionQuinto/1.0 (material educativo)"}


def imagen_existe(nombre):
    url = "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(nombre.replace(" ", "_")) + "?width=300"
    req = urllib.request.Request(url, headers=UA, method="HEAD")
    try:
        return urllib.request.urlopen(req, timeout=20).status == 200
    except Exception:
        return False


def video(vid):
    url = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(f"https://www.youtube.com/watch?v={vid}")
    try:
        d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20))
        return {"titulo": d["title"], "canal": d["author_name"]}
    except Exception:
        return None


def main(clave):
    m = importlib.import_module(clave)
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    malas_img, malos_vid = [], []
    for n, s in sorted(m.SEMANAS.items()):
        if s.get("imagen") and not imagen_existe(s["imagen"][0]):
            malas_img.append((n, s["imagen"][0]))
        for vid in s.get("videos", []):
            if vid not in cache:
                info = video(vid)
                if info:
                    cache[vid] = info
                else:
                    malos_vid.append((n, vid))
    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Imágenes que no existen: {len(malas_img)}")
    for n, f in malas_img:
        print(f"   semana {n}: {f}")
    print(f"Videos que no existen o no se pueden incrustar: {len(malos_vid)}")
    for n, v in malos_vid:
        print(f"   semana {n}: {v}")
    print("Videos verificados:")
    for n, s in sorted(m.SEMANAS.items()):
        for vid in s.get("videos", []):
            if vid in cache:
                print(f"   {n:>2} {vid} | {cache[vid]['canal'][:24]:24} | {cache[vid]['titulo'][:80]}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.path.insert(0, str(AQUI / sys.argv[1]))
    main(sys.argv[2])
