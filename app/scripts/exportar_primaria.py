"""Exporta las planificaciones de primaria a JSON (una por grado) para cargarlas en D1.

Importa los módulos de herramientas/generador_primaria/<grado>/ (grado.py y uno por materia) SIN modificarlos
ni escribir nada en esa carpeta (no se genera __pycache__), y vuelca:

  app/seed/primaria/<grado>.json    datos del grado, sus libros, descargas y materias (unidades, semanas, evaluaciones)
  app/seed/primaria/conteos.json    conteos calculados directo de los .py, para la verificación automática

Uso (desde app/):  python -I scripts/exportar_primaria.py [grado ...]     (sin argumentos: todos los grados)
"""
import importlib
import json
import posixpath
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no escribir __pycache__ dentro de herramientas/
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

APP = Path(__file__).resolve().parent.parent
REPO = APP.parent
GEN = REPO / "herramientas" / "generador_primaria"
SITIO = REPO / "planificaciones"
SALIDA = APP / "seed" / "primaria"
GRADOS = ["segundo", "cuarto", "quinto", "sexto", "septimo"]
ORDEN = {"segundo": 2, "cuarto": 4, "quinto": 5, "sexto": 6, "septimo": 7}
CACHE = json.loads((GEN / "videos_cache.json").read_text(encoding="utf-8"))

# Claves de semana que generar.py muestra. Las demás (vocab y ejercicios de Inglés 5.º) solo sirven para armar los PDF.
CLAVES_SEMANA = {"titulo", "tema", "libro", "leer", "recordar", "actividades", "carpeta", "videos", "biblia", "imagen", "audios"}


def externo(f):
    return f.startswith("http")


def ruta_r2(bib, archivo):
    """'bibliografia/primaria/quinto/' + '../comun/X.pdf' → 'bibliografia/primaria/comun/X.pdf'."""
    return posixpath.normpath(posixpath.join(bib, archivo))


def bytes_de(ruta):
    p = SITIO / ruta
    return p.stat().st_size if p.exists() else None


def cargar(grado):
    """Importa grado.py y las materias de un grado. Devuelve (módulo grado, [módulos de materia])."""
    carpeta = str(GEN / grado)
    sys.path.insert(0, carpeta)
    for nombre in ["grado"] + [m for m in list(sys.modules) if getattr(sys.modules[m], "__file__", "") and
                               str(Path(sys.modules[m].__file__).parent).startswith(str(GEN))]:
        sys.modules.pop(nombre, None)  # cada grado usa los mismos nombres de módulo
    g = importlib.import_module("grado")
    mods = [importlib.import_module(mt["archivo"].removesuffix(".html")) for mt in g.MATERIAS]
    sys.path.remove(carpeta)
    return g, mods


def descarga(bib, d):
    f, etiqueta, titulo, detalle = d
    if externo(f):
        return {"url_externa": f, "etiqueta": etiqueta, "titulo": titulo, "detalle": detalle}
    ruta = ruta_r2(bib, f)
    return {"ruta": ruta, "etiqueta": etiqueta, "titulo": titulo, "detalle": detalle, "bytes": bytes_de(ruta)}


def video(vid):
    info = CACHE.get(vid)
    if info is None:
        raise SystemExit(f"El video {vid} no está en videos_cache.json (correr verificar.py)")
    return {"id": vid, "titulo": info["titulo"], "canal": info["canal"]}


def semana(s):
    sobrantes = set(s) - CLAVES_SEMANA - {"vocab", "ejercicios"}
    if sobrantes:
        raise SystemExit(f"Claves de semana desconocidas: {sobrantes}")
    b = s["biblia"]
    return {
        "titulo": s["titulo"],
        "tema": s["tema"],
        "libro": [list(x) for x in s["libro"]],
        "leer": list(s["leer"]),
        "recordar": list(s["recordar"]) if s.get("recordar") else None,
        "actividades": list(s["actividades"]),
        "carpeta": list(s["carpeta"]),
        "videos": [video(v) for v in s.get("videos") or []],
        "audios": [{"titulo": t, "url": u, "detalle": d} for t, u, d in s.get("audios") or []],
        "imagen": dict(zip(["archivo", "alt", "pie"], s["imagen"])) if s.get("imagen") else None,
        "biblia": {"ref": b["ref"], "titulo": b["titulo"], "texto": list(b["texto"]), "conversar": b["conversar"]},
    }


def materia(g, tarjeta, m, orden):
    M, S, EV = m.MATERIA, m.SEMANAS, m.EVALUACIONES
    bib = g.BIB
    return {
        "clave": M["clave"],
        "orden": orden,
        "nombre": M["nombre"],
        "icono": M["icono"],
        "titulo": M["titulo"],
        "hero_h1": M["hero_h1"],
        "hero_p": M["hero_p"],
        "deco": M["deco"],
        "paleta": [list(p) for p in M["paleta"]],
        "intro_texto": list(M["intro_texto"]),
        "rutina": M.get("rutina"),
        "anteojos": list(M["anteojos"]),
        "notas": list(M["notas"]) if M.get("notas") else None,
        "descargas_texto": M.get("descargas_texto"),
        "descargas": [descarga(bib, d) for d in M["descargas"]] if "descargas" in M else None,
        "anexo": ({k: (list(map(list, v)) if k == "nav" else v) for k, v in M["anexo"].items()} if M.get("anexo") else None),
        "tarjeta": {"descripcion": tarjeta["desc"], "color": tarjeta["color"], "suave": tarjeta["suave"],
                    "disponible": (SITIO / g.CARPETA / tarjeta["archivo"]).exists()},
        "unidades": [{"id": U["id"], "titulo": U["titulo"], "corto": U["corto"], "resumen": U["resumen"],
                      "versiculo": list(U["versiculo"]), "semanas": list(U["semanas"])} for U in M["unidades"]],
        "semanas": {str(n): semana(s) for n, s in sorted(S.items())},
        "evaluaciones": {str(n): {"n": ev["n"], "tipo": ev["tipo"], "titulo": ev["titulo"], "semanas": list(ev["semanas"]),
                                  "consignas": list(ev["consignas"]), "claves": list(ev["claves"])}
                         for n, ev in sorted(EV.items())},
    }


def libros(g):
    out = []
    for clave, (arch, nombre, desfase, *modo) in g.LIBROS.items():
        modo = modo[0] if modo else ("pdf" if clave in ("TR", "BC") else "impresa")  # generar.py: TR y BC citan la página del PDF
        item = {"clave": clave, "titulo": nombre, "desfase": desfase, "modo": modo}
        item.update({"url_externa": arch} if externo(arch) else {"ruta": ruta_r2(g.BIB, arch)})
        out.append(item)
    return out


def conteos(mods):
    """Conteos tomados directamente de los módulos .py (independientes de la transformación de arriba)."""
    out = {}
    for m in mods:
        M, S = m.MATERIA, m.SEMANAS
        out[M["clave"]] = {
            "unidades": len(M["unidades"]),
            "semanas": len(S),
            "videos": sum(len(s.get("videos") or []) for s in S.values()),
            "libros": sum(len(s["libro"]) for s in S.values()),
            "evaluaciones": len(m.EVALUACIONES),
            "biblia": sum(1 for s in S.values() if s.get("biblia")),
        }
    return out


def exportar(grado):
    g, mods = cargar(grado)
    datos = {
        "id": grado,
        "orden": ORDEN[grado],
        "nombre": g.GRADO,
        "carpeta": g.CARPETA,
        "bib": g.BIB,
        "deco": g.DECO,
        "fuentes": getattr(g, "FUENTES", None),
        "cuaderno": getattr(g, "CUADERNO", "carpeta"),
        "notas_def": g.NOTAS_DEF,
        "libros": libros(g),
        "descargas": [descarga(g.BIB, d) for d in g.DESCARGAS],
        "materias": [materia(g, t, m, i + 1) for i, (t, m) in enumerate(zip(g.MATERIAS, mods))],
    }
    SALIDA.mkdir(parents=True, exist_ok=True)
    (SALIDA / f"{grado}.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"seed/primaria/{grado}.json · {len(datos['materias'])} materias")
    return conteos(mods)


if __name__ == "__main__":
    grados = sys.argv[1:] or GRADOS
    archivo_conteos = SALIDA / "conteos.json"
    todos = json.loads(archivo_conteos.read_text(encoding="utf-8")) if archivo_conteos.exists() else {}
    for gr in grados:
        if gr not in GRADOS:
            raise SystemExit(f"Grado desconocido: {gr}")
        todos[gr] = exportar(gr)
    archivo_conteos.write_text(json.dumps(dict(sorted(todos.items(), key=lambda kv: ORDEN[kv[0]])), ensure_ascii=False, indent=1) + "\n",
                               encoding="utf-8", newline="\n")
