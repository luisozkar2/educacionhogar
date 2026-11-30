"""Genera Lengua1_Plataforma.html a partir de la planificación anual (texto), los enlaces y los PDF copiados."""
import html
import json
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
REPO = Path(r"C:\wks_homeschool\educacionhogar\planificaciones")
PLAN = (AQUI / "plan.txt").read_text(encoding="utf-8").splitlines()
LINKS = json.loads((AQUI / "links.json").read_text(encoding="utf-8"))
ARCH = json.loads((AQUI / "archivos.json").read_text(encoding="utf-8"))
BASE = "bibliografia/lengua/"
e = lambda s: html.escape(s, quote=True)


def tam(b):
    return f"{b / 1048576:.1f} MB".replace(".", ",") if b >= 1048576 else f"{round(b / 1024)} KB"


def ind(l):
    return len(l) - len(l.lstrip(" "))


def unir(a, b):
    if a.endswith("-") and b[:1].isdigit():
        return a + b
    return (a + " " + b).strip()


def es_continuacion(prev, linea):
    t = linea.strip()
    return bool(t) and (t[0].islower() or t[0].isdigit() or t[0] == "(" or not re.search(r"[.:;)?»\"”]$", prev.strip()))


# ---------------------------------------------------------------- parseo
inicio = next(i for i, l in enumerate(PLAN) if l.startswith("BLOQUE I "))
fin = next(i for i, l in enumerate(PLAN) if l.startswith("Si preferís 30 semanas"))
nota30 = " ".join(x.strip() for x in PLAN[fin + 1:] if x.strip())

unidades, semana, campo, prop, intro_u = [], None, None, None, None
links_iter = iter(LINKS)
proximo = next(links_iter)

for raw in PLAN[inicio:fin]:
    if not raw.strip():
        continue
    i, t = ind(raw), raw.strip()
    mu = re.match(r"^(BLOQUE I+|CIERRE DEL AÑO) — (.*)$", t) if i == 0 else None
    mw = re.match(r"^Semana (\d+) — (.*)$", t) if i == 0 else None
    if mu:
        unidades.append({"titulo": mu.group(1), "sub": mu.group(2), "semanas": [], "intro": []})
        semana = None
        continue
    if mw:
        semana = {"n": int(mw.group(1)), "titulo": mw.group(2), "libro": "", "libro_items": [], "gram": None,
                  "videos": [], "cierre": "", "cierre_items": [], "propuestas": [], "diag": None, "proyecto": ""}
        unidades[-1]["semanas"].append(semana)
        campo, prop = None, None
        continue
    if semana is None:  # texto de introducción de la unidad (proyecto final)
        unidades[-1]["intro"].append((i, t))
        continue
    mk = re.match(r"^(Libro|Gramática|Ortografía|Videos?|Cierre(?: \(trabajo práctico\))?|Proyecto|Diagnóstico (\d)[^:]*):\s*(.*)$", t) if i == 4 else None
    if mk:
        clave, resto = mk.group(1), mk.group(3)
        prop = None
        if clave == "Libro":
            campo, semana["libro"] = "libro", resto
        elif clave in ("Gramática", "Ortografía"):
            campo, semana["gram"] = "gram", [clave, resto[:1].upper() + resto[1:]]
        elif clave.startswith("Video"):
            campo = "videos"
            if resto:
                raise SystemExit(f"video en la misma línea: {t}")
        elif clave.startswith("Cierre"):
            campo, semana["cierre"] = "cierre", resto
            semana["cierre_tp"] = "trabajo práctico" in clave
        elif clave == "Proyecto":
            campo, semana["proyecto"] = "proyecto", resto
        else:
            campo, semana["diag"] = "diag", int(mk.group(2))
        continue
    mp = re.match(r"^Propuesta (\d) — (.*)$", t)
    if mp:
        prop = {"titulo": mp.group(2), "pasos": []}
        semana["propuestas"].append(prop)
        continue
    if prop is not None:
        ms = re.match(r"^(\d+)\. (.*)$", t)
        if ms and i <= 8:
            prop["pasos"].append(ms.group(2))
        else:
            prop["pasos"][-1] = unir(prop["pasos"][-1], t)
        continue
    if campo == "videos" and i >= 8:
        if proximo and t.startswith(proximo["texto"]):
            semana["videos"].append({"titulo": proximo["texto"], "uri": proximo["uri"], "resto": t[len(proximo["texto"]):]})
            proximo = next(links_iter, None)
        else:
            semana["videos"][-1]["resto"] = unir(semana["videos"][-1]["resto"], t)
        continue
    if i == 4:  # continuación del campo
        if campo == "libro":
            semana["libro"] = unir(semana["libro"], t)
        elif campo == "gram":
            semana["gram"][1] = unir(semana["gram"][1], t)
        elif campo == "cierre":
            semana["cierre"] = unir(semana["cierre"], t)
        elif campo == "proyecto":
            semana["proyecto"] = unir(semana["proyecto"], t)
        elif campo == "diag":
            pass
        else:
            raise SystemExit(f"línea sin campo: {t}")
        continue
    if i >= 8:
        lista = semana["libro_items"] if campo == "libro" else semana["cierre_items"] if campo == "cierre" else None
        if lista is None:
            raise SystemExit(f"ítem sin lista ({campo}): {t}")
        if lista and es_continuacion(lista[-1], t):
            lista[-1] = unir(lista[-1], t)
        else:
            lista.append(t)
        continue
    raise SystemExit(f"no reconocida: {raw!r}")

assert proximo is None, "quedaron enlaces sin usar"
semanas = [s for u in unidades for s in u["semanas"]]
assert [s["n"] for s in semanas] == list(range(1, 33)), [s["n"] for s in semanas]

for s in semanas:
    for v in s["videos"]:
        m = re.match(r"^\s*—\s*(.+?), (\d+:\d\d)(.*)$", v["resto"])
        assert m, v
        v["canal"], v["dur"] = m.group(1), m.group(2)
        nota = m.group(3).strip()
        nota = re.sub(r"^\((.*)\)$", r"\1", nota).lstrip(". ").strip()
        v["nota"] = nota[:1].upper() + nota[1:] if nota else ""

# calendario
cal = []
for l in PLAN:
    m = re.match(r"^(\d+)\s{2,}(.+?)\s{2,}(.+)$", l)
    if m and 1 <= int(m.group(1)) <= 32 and len(cal) < 32:
        cal.append((int(m.group(1)), m.group(2), m.group(3)))
assert len(cal) == 32

# diagnósticos: "Evalúa"
DIAG_TXT = AQUI / "diag"
evalua = {}
for d in ARCH["diag"]:
    txt = (DIAG_TXT / (d["nombre"] + ".txt")).read_text(encoding="utf-8")
    m = re.search(r"Evalúa:(.*?)\n\s*\n", txt, re.S)
    evalua[d["n"]] = " ".join(m.group(1).split())
    m2 = re.search(r"Semanas (\d+) a (\d+)", txt)
    d["rango"] = (int(m2.group(1)), int(m2.group(2)))

# ---------------------------------------------------------------- capítulos por página
CAPS = ARCH["libro"]


def capitulos(texto):
    paginas = []
    for a, b in re.findall(r"págs?\.\s*(\d+)(?:\s*-\s*(\d+))?", texto):
        paginas += [int(a)] + ([int(b)] if b else [])
    vistos = []
    for p in paginas:
        for c in CAPS:
            if c["desde"] <= p <= c["hasta"] and c not in vistos:
                vistos.append(c)
    return vistos


def nombre_cap(c):
    t = c["titulo"]
    if " - " in t:
        bloque, nom = t.split(" - ", 1)
        return f"{bloque}: {nom}"
    return t


def lista_caps(cs):
    if not cs:
        return ""
    li = "".join(
        f'<li><a href="{BASE}{c["archivo"]}" target="_blank" rel="noopener"><b>LL</b> · {e(nombre_cap(c))}'
        f'<small>Págs. {c["desde"]}-{c["hasta"]} · PDF · {tam(c["bytes"])}</small></a></li>' for c in cs)
    return f'<ul class="descargas">{li}</ul>\n'


# ---------------------------------------------------------------- HTML de cada parte
def video(v):
    u = v["uri"]
    vid = re.search(r"v=([\w-]+)", u).group(1)
    card = (f'<a class="video" href="{e(u)}" target="_blank" rel="noopener"><span class="vthumb" '
            f'style="background-image:url(https://img.youtube.com/vi/{vid}/mqdefault.jpg)"><b>▶</b></span>'
            f'<span class="vtxt" data-url="{e(u)}"><small>{e(v["canal"])} · {v["dur"]}</small>{e(v["titulo"])}</span></a>')
    nota = f'<br><em>{e(v["nota"])}</em>' if v["nota"] else ""
    return f"<p>{card}{nota}</p>\n"


def seccion(id_, titulo, cuerpo):
    return f'<section id="{id_}" class="level3">\n<h3>{titulo}</h3>\n{cuerpo}</section>\n'


def semana_html(s):
    n = s["n"]
    ficha = next(f for f in ARCH["fichas"] if f["semana"] == n)
    filas = []
    if s["libro"] or s["libro_items"]:
        filas.append(("Lectura y teoría", " · ".join(x for x in [s["libro"]] + s["libro_items"] if x)))
    if s["gram"]:
        filas.append(s["gram"])
    if s["proyecto"]:
        filas.append(("Proyecto", s["proyecto"]))
    cierre_txt = s["cierre"] or ""
    if s["diag"]:
        cierre_txt = (cierre_txt + " " if cierre_txt else "") + f"Al terminar la semana: Diagnóstico {s['diag']}."
    if cierre_txt:
        filas.append(("Cierre", cierre_txt))
    filas.append(("Videos", f"{len(s['videos'])} video{'s' if len(s['videos']) != 1 else ''}" if s["videos"] else "—"))
    tabla = "<table>\n<tbody>\n" + "".join(
        f'<tr class="{"odd" if k % 2 == 0 else "even"}">\n<td><strong>{e(a)}</strong></td>\n<td>{e(b)}</td>\n</tr>\n'
        for k, (a, b) in enumerate(filas)) + "</tbody>\n</table>\n"

    out = f'<section id="s{n}" class="level2">\n<h2>Semana {n} · {e(s["titulo"])}</h2>\n{tabla}'
    if s["libro"] or s["libro_items"]:
        cuerpo = (f"<p>{e(s['libro'])}</p>\n" if s["libro"] else "")
        if s["libro_items"]:
            cuerpo += "<ul>\n" + "".join(f"<li>{e(x)}</li>\n" for x in s["libro_items"]) + "</ul>\n"
        cs = capitulos(" ".join([s["libro"]] + s["libro_items"]))
        if cs:
            cuerpo += "<p>Abrí el capítulo del libro (los números de página son los del libro impreso):</p>\n" + lista_caps(cs)
        out += seccion(f"para-leer-s{n}", "📖 Para leer", cuerpo)
    if s["gram"]:
        tipo, txt = s["gram"]
        cs = capitulos(txt)
        cuerpo = f"<p>{e(txt)}</p>\n" + (lista_caps(cs) if cs else "")
        out += seccion(f"{'gramatica' if tipo == 'Gramática' else 'ortografia'}-s{n}", f"✍️ {tipo}", cuerpo)
    if s["videos"]:
        titulo = "🎬 Videos recomendados" if len(s["videos"]) > 1 else "🎬 Video recomendado"
        out += seccion(f"videos-s{n}", titulo, "".join(video(v) for v in s["videos"]))
    if s["cierre"] or s["proyecto"]:
        cuerpo = ""
        if s["proyecto"]:
            cuerpo += f"<p><strong>Proyecto «Mi antología»:</strong> {e(s['proyecto'])}</p>\n"
        if s["cierre"]:
            etiqueta = "Trabajo práctico" if s.get("cierre_tp") else "Cierre"
            cuerpo += f"<p><strong>{etiqueta}:</strong> {e(s['cierre'])}</p>\n"
        if s["cierre_items"]:
            cuerpo += "<ul>\n" + "".join(f"<li>{e(x)}</li>\n" for x in s["cierre_items"]) + "</ul>\n"
        if s["propuestas"]:
            cuerpo += "<p>Elegí <strong>una</strong> de las dos propuestas. Las que son para hacer en grupo se pueden hacer con un familiar o grabadas.</p>\n"
            for k, p in enumerate(s["propuestas"], 1):
                cuerpo += f"<h4>Propuesta {k} · {e(p['titulo'])}</h4>\n<ol>\n" + "".join(f"<li>{e(x)}</li>\n" for x in p["pasos"]) + "</ol>\n"
        icono = "🗂️ Proyecto y cierre" if s["proyecto"] and s["cierre"] else "🗂️ Proyecto" if s["proyecto"] else "✏️ Cierre de la semana"
        out += seccion(f"cierre-s{n}", icono, cuerpo)
    ficha_li = (f'<ul class="descargas"><li><a href="{BASE}{ficha["archivo"]}" target="_blank" rel="noopener"><b>Ficha</b> · '
                f'Semana {n}: {e(s["titulo"])}<small>Para imprimir{", con los videos en código QR" if s["videos"] else ""} · PDF · {tam(ficha["bytes"])}</small></a></li></ul>\n')
    out += seccion(f"ficha-s{n}", "🖨️ Ficha de la semana", ficha_li)
    return out + "</section>\n"


def diag_html(n):
    d = next(x for x in ARCH["diag"] if x["n"] == n)
    a, b = d["rango"]
    return (f'<section id="p{n}" class="level2 prueba">\n<h2 class="prueba">📝 Diagnóstico {n} · Semanas {a} a {b}</h2>\n'
            f"<p><strong>Evalúa:</strong> {e(evalua[n])}</p>\n"
            f"<p>Es una evaluación corta para hacer al terminar la semana {s_fin(n)}. Imprimila y resolvela en la carpeta, "
            f"sin mirar el libro. La clave de corrección está al final, en «Claves de corrección», y dice qué páginas "
            f"repasar si algo sale mal.</p>\n"
            f'<ul class="descargas"><li><a href="{BASE}{d["archivo"]}" target="_blank" rel="noopener"><b>Diagnóstico {n}</b> · '
            f'Semanas {a} a {b}<small>Para imprimir · PDF · {tam(d["bytes"])}</small></a></li></ul>\n</section>\n')


def s_fin(n):
    return next(s["n"] for s in semanas if s["diag"] == n)


# ---------------------------------------------------------------- unidades
UNIDADES = [
    {"id": "u1", "color": "u1", "corto": "Bloque I · Literatura", "h1": "Bloque I · Ámbito de la literatura",
     "bq": "<em>Mitos y leyendas, cuentos fantásticos, de terror y realistas, microrrelatos, policiales, poesía, "
           "fábulas y teatro: leer, disfrutar y escribir literatura.</em> <strong>Libro:</strong> Bloque I, "
           "capítulos 1 a 6 (págs. 12-112). <strong>Gramática:</strong> sílaba y acento, clases de palabras y "
           "puntuación. <strong>Cierre:</strong> evaluación del bloque en la semana 15."},
    {"id": "u2", "color": "u2", "corto": "Bloque II · Estudio y ciudadanía", "h1": "Bloque II · Ámbitos del estudio y de la formación ciudadana",
     "bq": "<em>Textos para aprender y para informarse: el texto expositivo, la exposición oral, la noticia, la "
           "divulgación científica, la reseña y el texto normativo.</em> <strong>Libro:</strong> Bloque II, "
           "capítulos 1 a 6 (págs. 113-164). <strong>Gramática:</strong> la oración simple y sus "
           "construcciones. <strong>Cierre:</strong> evaluación del bloque en la semana 25."},
    {"id": "u3", "color": "u3", "corto": "Ortografía y proyecto final", "h1": "Cierre del año · Ortografía y proyecto final",
     "bq": None},
]
u3 = unidades[2]
items_proy = [t for i, t in u3["intro"] if i >= 4]
parrafos = [t for i, t in u3["intro"] if i == 0]
intro_proy = parrafos[0].split("Durante")[0].strip()  # "Proyecto final: "Mi antología"."
UNIDADES[2]["bq"] = ("<em>Cada semana suma una ficha de ortografía, que se aplica a corregir los textos del año.</em> "
                     "<strong>Proyecto final «Mi antología»:</strong> el alumno junta, corrige y pasa en limpio lo mejor "
                     "que escribió en el año: " + e(", ".join(x.rstrip(",.") for x in items_proy)) +
                     ". <strong>Libro:</strong> Bloque III, capítulo 3, Ortografía y normativa (págs. 208-223).")

cuerpo_unidades = ""
nav = ""
for u, U in zip(unidades, UNIDADES):
    cuerpo_unidades += (f'<section id="{U["id"]}" class="level1 unidad" data-color="{U["color"]}">\n'
                        f'<h1 class="unidad" data-color="{U["color"]}">{e(U["h1"])}</h1>\n<blockquote>\n<p>{U["bq"]}</p>\n</blockquote>\n')
    nav += f'<a class="nav-u" href="#{U["id"]}"><b>{U["id"].upper()}</b> {e(U["corto"])}</a>\n'
    for s in u["semanas"]:
        if s["n"] == 32:
            continue
        cuerpo_unidades += semana_html(s)
        nav += f'<a class="nav-s" href="#s{s["n"]}"><i>{s["n"]}</i>{e(s["titulo"])}</a>\n'
        if s["diag"]:
            cuerpo_unidades += diag_html(s["diag"])
            nav += f'<a class="nav-s nav-x" href="#p{s["diag"]}">📝 Diagnóstico {s["diag"]}</a>\n'
    cuerpo_unidades += "</section>\n"

# unidad final: semana 32 + claves
s32 = semanas[-1]
claves_li = "".join(
    f'<li><a href="{BASE}{c["archivo"]}" target="_blank" rel="noopener"><b>Clave</b> · Diagnóstico {c["n"]} '
    f'(semanas {next(d for d in ARCH["diag"] if d["n"] == c["n"])["rango"][0]} a {next(d for d in ARCH["diag"] if d["n"] == c["n"])["rango"][1]})'
    f'<small>Respuestas y «Si falla, repasar» · PDF · {tam(c["bytes"])}</small></a></li>' for c in ARCH["claves"])
cuerpo_unidades += (
    '<section id="final" class="level1 unidad" data-color="u5">\n<h1 class="unidad" data-color="u5">Evaluación final y claves</h1>\n'
    "<blockquote>\n<p><em>La evaluación final integradora del año y las claves de corrección de los diagnósticos "
    "para el adulto que acompaña.</em></p>\n</blockquote>\n" + semana_html(s32) +
    '<section id="claves" class="level2 claves">\n<h2 class="claves">🔑 Claves de corrección (para el adulto que acompaña)</h2>\n'
    "<p>Cada clave tiene las respuestas esperadas de su diagnóstico y una tabla <strong>«Si falla, repasar»</strong>, "
    "que indica qué tema, qué páginas del libro y qué semana conviene volver a ver según los ítems que salieron mal. "
    "En las preguntas abiertas hay más de una respuesta posible: se valora que el alumno justifique con el texto.</p>\n"
    f'<ul class="descargas">{claves_li}</ul>\n</section>\n</section>\n')
nav += ('<a class="nav-u" href="#final">Evaluación final y claves</a>\n'
        '<a class="nav-s" href="#s32"><i>32</i>Evaluación final</a>\n'
        '<a class="nav-s nav-x" href="#claves">🔑 Claves de corrección (para el adulto que acompaña)</a>\n')

# ---------------------------------------------------------------- introducción
cal_rows = "".join(
    f'<tr class="{"odd" if k % 2 == 0 else "even"}">\n<td><a href="#s{n}">{n}</a></td>\n<td>{e(t)}</td>\n<td>{e(c)}</td>\n</tr>\n'
    for k, (n, t, c) in enumerate(cal))
total_desc = sum(c["bytes"] for c in CAPS) + (REPO / BASE / "Planificacion_anual_Lengua_1.pdf").stat().st_size
desc_li = (f'<li><a href="{BASE}Planificacion_anual_Lengua_1.pdf" download><b>Planificación</b> · Planificación anual de Lengua 1'
           f'<small>Las 32 semanas, con los talleres completos · PDF · {tam((REPO / BASE / "Planificacion_anual_Lengua_1.pdf").stat().st_size)}</small></a></li>\n')
desc_li += "".join(
    f'<li><a href="{BASE}{c["archivo"]}" download><b>LL</b> · {e(nombre_cap(c))}<small>Págs. {c["desde"]}-{c["hasta"]} · PDF · {tam(c["bytes"])}</small></a></li>\n'
    for c in CAPS)
n_desc = len(CAPS) + 1

intro = f"""<section id="intro" class="level2">
<h2>Bienvenidos a Lengua</h2>
<p>Este año vamos a <strong>leer mucho y escribir todavía más</strong>: mitos y leyendas, cuentos fantásticos,
de terror y realistas, microrrelatos, policiales, poemas, fábulas y obras de teatro. También vamos a trabajar con
los textos que usamos para estudiar y para informarnos: textos expositivos, noticias, artículos de divulgación,
reseñas y reglamentos. Y en el camino vamos a descubrir <strong>cómo funciona nuestra lengua</strong>: las clases
de palabras, la oración y la ortografía.</p>
<p>Trabajamos con el libro <em>Lengua y Literatura 1, Prácticas del Lenguaje 7.°/1.°</em> (Serie Llaves,
Editorial Mandioca). Todos sus capítulos se pueden descargar más abajo, y en cada semana está el enlace al capítulo
que corresponde.</p>
<section id="cómo-está-organizada-cada-semana" class="level3">
<h3>Cómo está organizada cada semana</h3>
<ul>
<li><strong>📖 Para leer:</strong> la lectura y la teoría del libro, con las páginas exactas. Los números de página
son los del libro impreso: cada capítulo en PDF dice qué páginas tiene.</li>
<li><strong>✍️ Gramática u ortografía:</strong> un tema corto de la última parte del libro.</li>
<li><strong>🎬 Videos:</strong> de uno a tres videos de YouTube para repasar.</li>
<li><strong>✏️ Cierre:</strong> una guía del libro, un <strong>taller de producción</strong> (trae dos propuestas y
el alumno elige una) o una evaluación.</li>
<li><strong>🖨️ Ficha de la semana:</strong> una hoja para imprimir con todo lo anterior y los videos en código QR.</li>
</ul>
<p>Cada cuatro semanas hay un <strong>diagnóstico</strong> corto (después de las semanas 4, 8, 12, 19, 23 y 29), y
hay evaluaciones de bloque en las semanas <strong>15</strong> y <strong>25</strong> y una evaluación final en la
semana <strong>32</strong>. Desde la semana 26, el alumno arma su proyecto final: <strong>«Mi antología»</strong>,
con lo mejor que escribió en el año.</p>
</section>
<section id="mapa-del-año" class="level3">
<h3>Mapa del año</h3>
<table>
<thead>
<tr class="header">
<th>Semana</th>
<th>Tema</th>
<th>Cierre</th>
</tr>
</thead>
<tbody>
{cal_rows}</tbody>
</table>
</section>
<section id="notas-bibliográficas" class="level3">
<h3>Notas bibliográficas</h3>
<ul>
<li><strong>LL</strong> · <em>Lengua y Literatura 1, Prácticas del Lenguaje 7.°/1.°</em>. Serie Llaves. Buenos
Aires: Editorial Mandioca. Bloque I: ámbito de la literatura; Bloque II: ámbitos del estudio y de la formación
ciudadana; Bloque III: gramática y ortografía. Las páginas citadas son <strong>las del libro impreso</strong>,
no las del visor de PDF.</li>
<li><strong>Fichas semanales</strong> · Una por semana, para imprimir. Resumen lo que hay que leer, el tema de
gramática, los videos (con código QR para el celular) y el cierre.</li>
<li><strong>Diagnósticos</strong> · Seis evaluaciones cortas con textos escritos especialmente para ellas. Sus
claves de corrección están al final de la plataforma.</li>
<li><strong>Videos</strong> · Son públicos en YouTube. <strong>Conviene que el adulto que acompaña los mire
antes</strong>. Algunos canales son de España y dicen «complemento» donde en la Argentina decimos «objeto», o
«llanas» donde decimos «graves».</li>
<li><strong>Si preferís 30 semanas</strong> · {e(nota30.replace("Uní", "Uní", 1))}</li>
</ul>
</section>
<section id="descargas" class="level3">
<h3>📥 Descargar la bibliografía</h3>
<p>Acá están la planificación anual y todos los capítulos del libro. Podés bajarlos de a uno o todos juntos con el
botón. Si el navegador pregunta si permitís <strong>descargar varios archivos</strong>, respondé que sí. Las
fichas semanales y los diagnósticos están en cada semana.</p>
<ul class="descargas">
{desc_li}</ul>
<button type="button" class="btn-descargas" id="btn-descargas">📥 Descargar todo ({n_desc} archivos · {round(total_desc / 1048576)} MB)</button>
</section>
</section>
"""

# ---------------------------------------------------------------- plantilla (de Historia)
H = (REPO / "Historia1_Plataforma.html").read_text(encoding="utf-8")
css = H[H.index("<style>"):H.index("</style>") + len("</style>")]
js = H[H.rindex("<script>"):H.rindex("</script>") + len("</script>")]
PALETA_H = css[css.index("  --u1:"):css.index("  --acc:")]
PALETA_L = ("  --u1:#d23f7a; --u1s:#fdeaf2;\n  --u2:#2f6fd6; --u2s:#e7effd;\n  --u3:#139a8c; --u3s:#e3f6f3;\n"
            "  --u4:#6a4bc4; --u4s:#efeafc;\n  --u5:#e0782f; --u5s:#fff1e6;\n")
css = css.replace(PALETA_H, PALETA_L)
cabecera = H[:H.index("<style>")].replace("<title>Historia 1 · Del Paleolítico al Feudalismo</title>",
                                          "<title>Lengua 1 · Leer, escribir y descubrir</title>")
assert "Lengua 1" in cabecera
arriba = H[H.index('<a class="arriba"'):H.index("<script>", H.index('<a class="arriba"'))]

pagina = f"""{cabecera}{css}
</head>
<body>
<button id="burger" aria-label="Menú" onclick="document.body.classList.toggle('menu')">☰</button>
<div id="mtop">📖 Lengua 1</div>
<div id="progress"><div></div></div>
<nav id="side">
  <div class="logo"><span>📖</span><div><b>Lengua 1</b><small>Prácticas del Lenguaje</small></div></div>
  <a href="octavo.html">📚 Todas las materias</a>
  <a href="#top">⬆️ Portada</a>
  <a class="nav-s nav-x" href="#intro">Bienvenidos a Lengua</a>
  <a class="nav-s nav-x" href="#descargas">📥 Descargar bibliografía</a>
{nav}</nav>
<main>
  <header class="hero" id="top">
    <div class="deco">📖✒️💬</div>
    <div class="wrap">
      <span class="chip">1.º año · NES · CABA</span>
      <h1>Leer, escribir y descubrir</h1>
      <p>Mitos, cuentos, poesía, teatro, noticias y reseñas: un año para leer con ganas, escribir con claridad y conocer cómo funciona nuestra lengua.</p>
      <div class="stats">
        <div><b>3</b>bloques</div><div><b>32</b>semanas</div><div><b>{sum(len(s["videos"]) for s in semanas)}</b>videos</div><div><b>6</b>diagnósticos</div>
      </div>
    </div>
  </header>
  <div class="wrap">
  {intro}
{cuerpo_unidades}
  </div>
</main>
{arriba}{js}
</body>
</html>
"""
(REPO / "Lengua1_Plataforma.html").write_text(pagina, encoding="utf-8", newline="\n")
print("semanas", len(semanas), "videos", sum(len(s["videos"]) for s in semanas),
      "propuestas", sum(len(s["propuestas"]) for s in semanas), "bytes", len(pagina.encode()))
for s in semanas:
    print(s["n"], len(s["videos"]), "vid", len(s["propuestas"]), "prop", "diag" if s["diag"] else "",
          [c["num"] for c in capitulos(" ".join([s["libro"]] + s["libro_items"]))],
          [c["num"] for c in capitulos(s["gram"][1])] if s["gram"] else "")
