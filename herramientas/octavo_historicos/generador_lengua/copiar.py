import re, shutil, unicodedata, json, sys
from pathlib import Path
SRC = Path(r"C:\Users\Usuario\Desktop\PLANIFICACION 8tvo\Lengua 1 - Material para familias")
DST = Path(r"C:\wks_homeschool\educacionhogar\planificaciones\bibliografia\lengua")
def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"[¿?¡!«»\"'(),.]", "", s)
    return re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_")
m = {"libro": [], "fichas": [], "diag": [], "claves": []}
(DST / "libro").mkdir(parents=True, exist_ok=True)
(DST / "fichas").mkdir(exist_ok=True)
(DST / "diagnosticos" / "claves").mkdir(parents=True, exist_ok=True)
shutil.copy2(SRC / "01 Planificación" / "Planificación anual de Lengua 7.° - 1.°.pdf", DST / "Planificacion_anual_Lengua_1.pdf")
for f in sorted((SRC / "02 Libro por capítulos").glob("*.pdf")):
    mm = re.match(r"(\d\d) - (.*?) \(págs?\. (\d+)-(\d+)\)\.pdf$", f.name)
    num, titulo, a, b = mm.group(1), mm.group(2), int(mm.group(3)), int(mm.group(4))
    corto = titulo.split(" - ")[-1] if " - " in titulo else titulo
    nombre = f"LL_{num}_{slug(corto)}.pdf"
    shutil.copy2(f, DST / "libro" / nombre)
    m["libro"].append({"num": num, "titulo": titulo, "desde": a, "hasta": b, "archivo": "libro/" + nombre, "bytes": f.stat().st_size})
for f in sorted((SRC / "03 Fichas semanales").glob("*.pdf")):
    n = int(re.match(r"Semana (\d+)", f.name).group(1))
    nombre = f"Ficha_semana_{n:02d}.pdf"
    shutil.copy2(f, DST / "fichas" / nombre)
    m["fichas"].append({"semana": n, "archivo": "fichas/" + nombre, "bytes": f.stat().st_size})
for f in sorted((SRC / "04 Diagnósticos").glob("Diagnóstico *.pdf")):
    n = int(re.match(r"Diagnóstico (\d)", f.name).group(1))
    nombre = f"Diagnostico_{n}.pdf"
    shutil.copy2(f, DST / "diagnosticos" / nombre)
    m["diag"].append({"n": n, "nombre": f.stem, "archivo": "diagnosticos/" + nombre, "bytes": f.stat().st_size})
for f in sorted((SRC / "04 Diagnósticos" / "Claves (para quien corrige)").glob("*.pdf")):
    n = int(re.match(r"Diagnóstico (\d)", f.name).group(1))
    nombre = f"Diagnostico_{n}_Clave.pdf"
    shutil.copy2(f, DST / "diagnosticos" / "claves" / nombre)
    m["claves"].append({"n": n, "archivo": "diagnosticos/claves/" + nombre, "bytes": f.stat().st_size})
json.dump(m, open(Path(sys.argv[1]), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({k: len(v) for k, v in m.items()})
for x in m["libro"]: print(x["archivo"], x["desde"], x["hasta"])
