"""Busca imágenes en Wikimedia Commons. Uso: python buscar_imagenes.py "consulta 1" "consulta 2" ..."""
import json
import time
import sys
import urllib.parse
import urllib.error
import urllib.request

UA = {"User-Agent": "PlanificacionQuinto/1.0 (material educativo)"}


def buscar(q, n=6):
    params = {"action": "query", "format": "json", "generator": "search", "gsrnamespace": "6", "gsrsearch": q,
              "gsrlimit": str(n), "prop": "imageinfo", "iiprop": "size|mime"}
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    for intento in range(5):
        try:
            data = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20))
            break
        except urllib.error.HTTPError as e:
            if e.code != 429:
                return []
            time.sleep(10 * (intento + 1))
        except Exception:
            time.sleep(5)
    else:
        return []
    time.sleep(2)
    pages = sorted(data.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
    out = []
    for p in pages:
        ii = (p.get("imageinfo") or [{}])[0]
        if ii.get("mime", "").startswith("image/") and ii.get("mime") != "image/svg+xml" or "svg" in ii.get("mime", ""):
            out.append((p["title"].replace("File:", "").replace("Archivo:", ""), ii.get("width"), ii.get("height"), ii.get("mime")))
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    for q in sys.argv[1:]:
        print(f"## {q}")
        for t, w, h, m in buscar(q):
            print(f"   {w}x{h} {m.split('/')[-1]:5} | {t}")
