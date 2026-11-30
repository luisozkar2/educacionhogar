"""Busca videos en YouTube (página de resultados) y devuelve id, título, canal y duración.

Uso: python buscar_videos.py "consulta 1" "consulta 2" ...
"""
import json
import re
import sys
import urllib.parse
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)", "Accept-Language": "es-AR,es;q=0.9"}


def buscar(q, n=6):
    url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(q)
    html = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20).read().decode("utf-8", "ignore")
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", html)
    if not m:
        return []
    data = json.loads(m.group(1))
    out = []

    def recorrer(o):
        if isinstance(o, dict):
            if "videoRenderer" in o:
                v = o["videoRenderer"]
                titulo = "".join(r.get("text", "") for r in v.get("title", {}).get("runs", []))
                canal = "".join(r.get("text", "") for r in v.get("ownerText", {}).get("runs", []))
                dur = v.get("lengthText", {}).get("simpleText", "")
                out.append((v["videoId"], titulo, canal, dur))
            for x in o.values():
                recorrer(x)
        elif isinstance(o, list):
            for x in o:
                recorrer(x)

    recorrer(data)
    return out[:n]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    for q in sys.argv[1:]:
        print(f"## {q}")
        for vid, t, c, d in buscar(q):
            print(f"   {vid} | {d:>6} | {c[:28]:28} | {t[:90]}")
