"""Genera Matematica1_Plataforma.html a partir de los PDF de bibliografia/matematica."""
import html
import json
import re
from pathlib import Path

import pymupdf

AQUI = Path(__file__).resolve().parent
REPO = Path(r"C:\wks_homeschool\educacionhogar\planificaciones")
BIB = REPO / "bibliografia" / "matematica"
BASE = "bibliografia/matematica/"
e = lambda s: html.escape(s, quote=True)
limpiar = lambda s: " ".join(s.split())


def tam(b):
    return f"{b / 1048576:.1f} MB".replace(".", ",") if b >= 1048576 else f"{round(b / 1024)} KB"


# ---------------------------------------------------------------- unidades (programa + semana a semana)
CONTENIDOS = {
    1: "A. Números naturales y operaciones; B. Números enteros y recta numérica; C. Adición y sustracción de enteros; D. Multiplicación y división; E. Potenciación de enteros y propiedades; F. Radicación de enteros y propiedades.",
    2: "A. El conjunto de los números racionales (densidad, racional como cociente); B. Aproximación y notación científica; C. Adición y sustracción en Q; D. Multiplicación y división; E. Potenciación en Q; F. Radicación y cálculos combinados.",
    3: "A. Lenguaje simbólico; B. Expresiones algebraicas; C. Ecuaciones con números enteros; D. Ecuaciones con fracciones e inecuaciones, propiedad distributiva.",
    4: "A. Ejes cartesianos y gráficos; B. Funciones y función lineal; C. Función de proporcionalidad directa; D. Función de proporcionalidad inversa.",
    5: "A. Mediatriz de un segmento y circunferencia; B. Posiciones relativas de dos rectas en el plano; C. Sistema sexagesimal; D. Ángulos, clasificación y bisectriz; E. Pares de ángulos especiales; F. Ángulos determinados por dos rectas y una transversal.",
    6: "A. Triángulos y clasificación; B. Propiedades de los triángulos; C. Puntos notables de un triángulo; D. Criterios de igualdad de triángulos; E. Cuadriláteros y clasificación; F. Propiedades de los cuadriláteros; G. Circunferencia y círculo, superficie de figuras.",
    7: "A. Ángulos entre paralelas y una transversal, con ecuaciones; B. Suma de los ángulos de un triángulo; C. Rectas en el plano cartesiano, rectas paralelas y perpendiculares; D. Teorema de Pitágoras, noción de número irracional.",
    8: "A. Poliedros y redondos; B. Superficie; C. Volumen; D. Capacidad y peso; E. Poblaciones y variables; F. Tablas y frecuencias; G. Gráficos; H. Sucesos y probabilidad.",
}
sas = pymupdf.open(BIB / "Planificacion_semana_a_semana.pdf")
SAS = "\n".join(p.get_text() for p in sas)
intro_sas = limpiar(SAS[:SAS.index("Unidad 1:")])
UNI = {}
for u in range(1, 9):
    m = re.search(rf"Unidad {u}: (.+?)\n(.*?)Planificación semanal", SAS, re.S)
    nombre, bloque = limpiar(m.group(1)), m.group(2)
    campo = lambda k: limpiar(re.search(rf"{k}:\s*(.+?)(?=•|$)", bloque, re.S).group(1))
    UNI[u] = {"nombre": nombre, "obj": campo("Objetivos"), "previos": campo("Conocimientos previos"), "res": campo("Resultados esperados")}

# ---------------------------------------------------------------- hojas de ejercitación y solucionario
def ubicar_hojas(pdf):
    d, res = pymupdf.open(pdf), {}
    for p in d:
        for b in p.get_text("blocks"):
            m = re.match(r"\s*Hoja (\d)\.(\d):?\s*(.*)", b[4], re.S)
            if m:
                res[(int(m.group(1)), int(m.group(2)))] = {"pag": p.number + 1, "titulo": limpiar(m.group(3)).split(" Contenidos:")[0]}
    assert len(res) == 32, len(res)
    return res


HOJAS = ubicar_hojas(BIB / "Hojas_de_ejercitacion.pdf")
SOLS = ubicar_hojas(BIB / "Solucionario_hojas.pdf")


# ---------------------------------------------------------------- semanas
def clases(doc):
    filas, x_tema, x_que = [], None, None
    for p in doc:
        renglones = []  # palabras agrupadas por altura (tolerancia de 3 pt)
        for w in sorted(p.get_text("words"), key=lambda w: (w[1], w[0])):
            if renglones and abs(renglones[-1][0] - w[1]) < 3:
                renglones[-1][1].append(w)
            else:
                renglones.append([w[1], [w]])
        numeros, palabras = [], []  # números de clase (con su altura) y palabras de las columnas Tema y Qué
        for _, ws in renglones:
            ws = sorted(ws, key=lambda w: w[0])
            if x_tema is None:
                if ws[0][4] == "Clase" and len(ws) > 1 and ws[1][4] == "Tema":
                    x_tema = ws[1][0] - 4
                    x_que = next(w[0] for w in ws if w[4] == "Qué") - 4
                continue
            col0 = [w for w in ws if w[0] < x_tema]
            if col0 and not col0[0][4].isdigit():
                break
            numeros += [(w[4], (w[1] + w[3]) / 2) for w in col0]
            palabras += [w for w in ws if w[0] >= x_tema]
        if numeros:
            filas = [[n, [], []] for n, _ in numeros]
            for w in palabras:  # cada palabra va con el número de clase más cercano en altura
                yc = (w[1] + w[3]) / 2
                k = min(range(len(numeros)), key=lambda i: abs(numeros[i][1] - yc))
                filas[k][1 if w[0] < x_que else 2].append(w)
            orden = lambda ws: " ".join(w[4] for w in sorted(ws, key=lambda w: (round(w[1]), w[0])))
            return [[n, orden(a), orden(b)] for n, a, b in filas]
    return filas


def videos(doc):
    out = []
    for p in doc:
        links = [(pymupdf.Rect(l["from"]), l["uri"]) for l in p.get_links() if l.get("uri")]
        for b in p.get_text("dict")["blocks"]:
            if b["type"] != 0:
                continue
            lineas = [("".join(s["text"] for s in l["spans"]).strip(), any(s["flags"] & 16 for s in l["spans"])) for l in b["lines"]]
            plano = " ".join(t for t, _ in lineas)
            if "youtube.com/watch" not in plano and "youtu.be/" not in plano:
                continue
            uri = next((u for r, u in links if pymupdf.Rect(b["bbox"]).intersects(r)), None)
            if not uri:
                m = re.search(r"(?:youtube\.com/watch\?v=|youtu\.be/)\s*([\w-]+)", plano)
                uri = "https://www.youtube.com/watch?v=" + m.group(1)
            vid = re.search(r"(?:v=|youtu\.be/)([\w-]{11})", uri).group(1)
            titulo, canal, clase = [], [], ""
            for t, negrita in lineas:
                if not t or "youtube.com" in t or "youtu.be" in t or t == "_":
                    continue
                if re.match(r"Clases? \d", t):
                    clase = t
                elif negrita and not canal:
                    titulo.append(t)
                else:
                    canal.append(t)
            if not titulo:  # sin negrita: primera línea es el título
                titulo, canal = canal[:1], canal[1:]
            out.append({"titulo": limpiar(" ".join(titulo)), "canal": limpiar(" ".join(canal)), "clase": clase, "id": vid})
    return out


SEM = []
for u in range(1, 9):
    for s in range(1, 5):
        f = BIB / "semanas" / f"U{u}_S{s}.pdf"
        d = pymupdf.open(f)
        t = "\n".join(p.get_text() for p in d)
        tit = limpiar(re.search(r"Semana \d+ — (.+?)\nNombre", t, re.S).group(1))
        obj = limpiar(re.search(r"Objetivo:\s*(.+?)\n\s*(?=Libro:|Materiales:|Clase\s)", t, re.S).group(1))
        lib = re.search(r"Libro:\s*(.+?)\n\s*(?=Materiales:|Clase\s)", t, re.S)
        mat = re.search(r"Materiales:\s*(.+?)\n\s*(?=Libro:|Clase\s)", t, re.S)
        lib = limpiar(lib.group(1)).replace("(números del libro impreso)", "(páginas del libro impreso)") if lib else ""
        lib = re.sub(r"^Matemática F2, Pablo Effenberger[.,]\s*", "", lib)
        SEM.append({"u": u, "s": s, "n": (u - 1) * 4 + s, "titulo": tit, "obj": obj, "libro": lib,
                    "mat": limpiar(mat.group(1)) if mat else "", "clases": clases(d), "videos": videos(d),
                    "archivo": f"semanas/U{u}_S{s}.pdf", "bytes": f.stat().st_size})

# ---------------------------------------------------------------- HTML
def video(v):
    u = f"https://www.youtube.com/watch?v={v['id']}"
    peq = " · ".join(x for x in [v["clase"], v["canal"]] if x)
    return (f'<p><a class="video" href="{u}" target="_blank" rel="noopener"><span class="vthumb" '
            f'style="background-image:url(https://img.youtube.com/vi/{v["id"]}/mqdefault.jpg)"><b>▶</b></span>'
            f'<span class="vtxt" data-url="{u}"><small>{e(peq)}</small>{e(v["titulo"])}</span></a></p>\n')


def seccion(id_, titulo, cuerpo):
    return f'<section id="{id_}" class="level3">\n<h3>{titulo}</h3>\n{cuerpo}</section>\n'


def li(href, etiqueta, texto, peq, descargar=False):
    attr = "download" if descargar else 'target="_blank" rel="noopener"'
    return f'<li><a href="{href}" {attr}><b>{etiqueta}</b> · {texto}<small>{peq}</small></a></li>\n'


def semana_html(w):
    u, s, n = w["u"], w["s"], w["n"]
    h = HOJAS[(u, s)]
    filas = [("Objetivo", w["obj"][:1].upper() + w["obj"][1:]), ("Libro", w["libro"] or "Repaso de toda la unidad.")]
    if w["mat"]:
        filas.append(("Materiales", w["mat"]))
    filas.append(("Hoja de ejercitación", f"Hoja {u}.{s}: {h['titulo']}"))
    tabla = "<table>\n<tbody>\n" + "".join(
        f'<tr class="{"odd" if k % 2 == 0 else "even"}">\n<td><strong>{e(a)}</strong></td>\n<td>{e(b)}</td>\n</tr>\n'
        for k, (a, b) in enumerate(filas)) + "</tbody>\n</table>\n"
    out = f'<section id="s{n}" class="level2">\n<h2>Semana {n} · {e(w["titulo"])}</h2>\n{tabla}'
    if w["clases"]:
        out += seccion(f"clases-s{n}", "🗓️ Clase a clase",
                       "<table>\n<thead>\n<tr class=\"header\">\n<th>Clase</th>\n<th>Tema</th>\n<th>Qué vamos a hacer</th>\n</tr>\n</thead>\n<tbody>\n" +
                       "".join(f'<tr class="{"odd" if k % 2 == 0 else "even"}">\n<td>{e(a)}</td>\n<td>{e(b)}</td>\n<td>{e(c)}</td>\n</tr>\n'
                               for k, (a, b, c) in enumerate(w["clases"])) + "</tbody>\n</table>\n")
    cuerpo = ("<p>El material de la semana tiene la explicación del tema con ejemplos, los ejercicios y, en la última "
              "página, el <strong>solucionario</strong> para comprobar las respuestas. Conviene leer la explicación "
              "antes de cada clase y resolver los ejercicios en la carpeta.</p>\n<ul class=\"descargas\">\n" +
              li(BASE + w["archivo"], f"Semana {n}", e(w["titulo"]), f"Unidad {u}, semana {s} de 4 · teoría, ejercicios y solucionario · PDF · {tam(w['bytes'])}") + "</ul>\n")
    if (u, s) == (7, 4):
        a = BIB / "Anexo_Teorema_de_Pitagoras.pdf"
        cuerpo += ("<p>Para ampliar: una guía visual con <strong>tres demostraciones geométricas</strong> del teorema de "
                   "Pitágoras, con figuras para dibujar, recortar y armar.</p>\n<ul class=\"descargas\">\n" +
                   li(BASE + a.name, "Anexo", "Demostración geométrica del teorema de Pitágoras", f"PDF · {tam(a.stat().st_size)}") + "</ul>\n")
    out += seccion(f"teoria-s{n}", "📖 Teoría y ejercicios de la semana", cuerpo)
    if w["videos"]:
        out += seccion(f"videos-s{n}", "🎬 Videos recomendados" if len(w["videos"]) > 1 else "🎬 Video recomendado",
                       "".join(video(v) for v in w["videos"]))
    out += seccion(f"hoja-s{n}", "✏️ Hoja de ejercitación",
                   f"<p>Una carilla con ejercicios nuevos para practicar lo de la semana. Para los gráficos conviene usar hoja "
                   f"cuadriculada. Las respuestas están en el solucionario, al final de la plataforma.</p>\n<ul class=\"descargas\">\n" +
                   li(f"{BASE}Hojas_de_ejercitacion.pdf#page={h['pag']}", f"Hoja {u}.{s}", e(h["titulo"]),
                      f"Se abre en la página {h['pag']} del cuadernillo de hojas · PDF") + "</ul>\n")
    return out + "</section>\n"


COLORES = ["u1", "u2", "u3", "u4"] * 2
cuerpo, nav = "", ""
for u in range(1, 9):
    U = UNI[u]
    cuerpo += (f'<section id="u{u}" class="level1 unidad" data-color="{COLORES[u - 1]}">\n'
               f'<h1 class="unidad" data-color="{COLORES[u - 1]}">Unidad {u} · {e(U["nombre"])}</h1>\n<blockquote>\n'
               f'<p><em>{e(U["obj"][:1].upper() + U["obj"][1:])}</em> <strong>Contenidos:</strong> {e(CONTENIDOS[u])} '
               f'<strong>Conocimientos previos:</strong> {e(U["previos"])} <strong>Resultados esperados:</strong> {e(U["res"])}</p>\n</blockquote>\n')
    nav += f'<a class="nav-u" href="#u{u}"><b>U{u}</b> {e(U["nombre"])}</a>\n'
    for w in [w for w in SEM if w["u"] == u]:
        cuerpo += semana_html(w)
        nav += f'<a class="nav-s" href="#s{w["n"]}"><i>{w["n"]}</i>{e(w["titulo"])}</a>\n'
    cuerpo += "</section>\n"

sol = BIB / "Solucionario_hojas.pdf"
sol_li = li(BASE + sol.name, "Solucionario", "Las 32 hojas completas", f"Respuestas y resolución breve de cada ejercicio · PDF · {tam(sol.stat().st_size)}")
sol_li += "".join(li(f"{BASE}{sol.name}#page={SOLS[k]['pag']}", f"Hoja {k[0]}.{k[1]}", e(HOJAS[k]["titulo"]),
                     f"Se abre en la página {SOLS[k]['pag']} del solucionario") for k in sorted(SOLS))
cuerpo += ('<section id="final" class="level1 unidad" data-color="u5">\n<h1 class="unidad" data-color="u5">Solucionario</h1>\n'
           "<blockquote>\n<p><em>Las respuestas de las hojas de ejercitación, para el adulto que acompaña.</em></p>\n</blockquote>\n"
           '<section id="claves" class="level2 claves">\n<h2 class="claves">🔑 Soluciones de las hojas (para el adulto que acompaña)</h2>\n'
           "<p>El solucionario tiene las respuestas y una resolución breve de cada ejercicio de las 32 hojas. En los ítems "
           "abiertos da un ejemplo posible, y en los gráficos describe cómo debe quedar. Conviene corregir junto con el "
           "alumno y pedirle que explique cómo lo pensó. Los ejercicios del material de cada semana tienen su propio "
           "solucionario en la última página de ese PDF.</p>\n"
           f'<ul class="descargas">\n{sol_li}</ul>\n</section>\n</section>\n')
nav += ('<a class="nav-u" href="#final">Solucionario</a>\n'
        '<a class="nav-s nav-x" href="#claves">🔑 Soluciones de las hojas (para el adulto que acompaña)</a>\n')

def enlaces_semanas(u):
    return ", ".join('<a href="#s%d">%d</a>' % (n, n) for n in range((u - 1) * 4 + 1, u * 4 + 1))


mapa = "".join(
    f'<tr class="{"odd" if k % 2 == 0 else "even"}">\n<td><a href="#u{u}">{u}</a></td>\n<td>{e(UNI[u]["nombre"])}</td>\n'
    f'<td>{e(CONTENIDOS[u])}</td>\n<td>{enlaces_semanas(u)}</td>\n</tr>\n'
    for k, u in enumerate(range(1, 9)))
DESC = [("Programa_Matematica_8.pdf", "Programa", "Programa de Matemática 8.°", "Las 8 unidades con sus contenidos"),
        ("Planificacion_semana_a_semana.pdf", "Planificación", "Semana a semana", "Objetivos de cada unidad y las 160 clases"),
        ("Libro_Matematica_F2_Effenberger.pdf", "Libro", "Matemática F2, Pablo Effenberger", "El libro completo (escaneado)"),
        ("Hojas_de_ejercitacion.pdf", "Hojas", "Hojas de ejercitación semanales", "Las 32 hojas, una por semana"),
        ("Anexo_Teorema_de_Pitagoras.pdf", "Anexo", "Demostración geométrica del teorema de Pitágoras", "Guía visual para la unidad 7")]
desc_li = "".join(li(BASE + f, et, t, f"{d} · PDF · {tam((BIB / f).stat().st_size)}", descargar=True) for f, et, t, d in DESC)
total = sum((BIB / f).stat().st_size for f, *_ in DESC)
n_vid = sum(len(w["videos"]) for w in SEM)

intro = f"""<section id="intro" class="level2">
<h2>Bienvenidos a Matemática</h2>
<p>Este año vamos a <strong>pensar, calcular y resolver</strong>: de los números enteros y racionales al álgebra y
las ecuaciones; de los gráficos y las funciones a la geometría (ángulos, triángulos, cuadriláteros, el teorema de
Pitágoras y los cuerpos), y para cerrar, estadística y probabilidad. En cada tema la idea es la misma:
<strong>entender por qué</strong> funciona cada procedimiento, no solo aplicarlo.</p>
<p>Trabajamos con el libro <em>Matemática F2</em>, de Pablo Effenberger, que se puede descargar más abajo. En cada
semana se indican las páginas (son las del libro impreso).</p>
<section id="cómo-está-organizada-cada-semana" class="level3">
<h3>Cómo está organizado el año</h3>
<p>Son <strong>8 unidades</strong>, y cada una está pensada para <strong>un mes</strong>: 4 semanas de 5 clases
(20 bloques). Se puede trabajar un bloque por día, de lunes a viernes, o tres clases por semana (por ejemplo, lunes
los bloques 1 y 2, miércoles el 3 y el 4, y viernes el 5).</p>
<p>Cada semana tiene:</p>
<ul>
<li><strong>🗓️ Clase a clase:</strong> qué tema se ve en cada una de las 5 clases y qué se hace.</li>
<li><strong>📖 Teoría y ejercicios:</strong> un PDF con la explicación del tema, ejemplos, ejercicios y, en la última
página, su solucionario.</li>
<li><strong>🎬 Videos:</strong> videos cortos de YouTube, indicados para cada clase.</li>
<li><strong>✏️ Hoja de ejercitación:</strong> una carilla con ejercicios nuevos para practicar. Sus respuestas están
en el solucionario, al final de la plataforma.</li>
</ul>
<p>La <strong>cuarta semana</strong> de cada unidad es de integración y evaluación.</p>
</section>
<section id="mapa-del-año" class="level3">
<h3>Mapa del año</h3>
<table>
<thead>
<tr class="header">
<th>Unidad</th>
<th>Título</th>
<th>Contenidos</th>
<th>Semanas</th>
</tr>
</thead>
<tbody>
{mapa}</tbody>
</table>
</section>
<section id="notas-bibliográficas" class="level3">
<h3>Notas bibliográficas</h3>
<ul>
<li><strong>Libro</strong> · Effenberger, Pablo. <em>Matemática F2</em>. Las páginas citadas son <strong>las del
libro impreso</strong>, no las del visor de PDF. El PDF es una copia escaneada.</li>
<li><strong>Material de cada semana</strong> · Explicación, ejemplos, ejercicios y solucionario, alineados con las
clases de la planificación. Los videos aparecen también en código QR para el celular.</li>
<li><strong>Hojas de ejercitación</strong> · Ejercicios de elaboración propia, que no corresponden a actividades del
libro: se pueden reemplazar o completar con las del capítulo. Cada hoja ocupa una carilla.</li>
<li><strong>Videos</strong> · Son públicos en YouTube. <strong>Conviene que el adulto que acompaña los mire
antes</strong>. Algunos son de otros países y usan otros nombres o notaciones: si algo no coincide con lo que dice el
libro, vale la pena conversarlo.</li>
</ul>
</section>
<section id="descargas" class="level3">
<h3>📥 Descargar la bibliografía</h3>
<p>Acá están el programa, la planificación, el libro, las hojas de ejercitación y el anexo de Pitágoras. Podés
bajarlos de a uno o todos juntos con el botón. Si el navegador pregunta si permitís <strong>descargar varios
archivos</strong>, respondé que sí. El material de cada semana está en su semana, y el solucionario, al final.</p>
<ul class="descargas">
{desc_li}</ul>
<button type="button" class="btn-descargas" id="btn-descargas">📥 Descargar todo ({len(DESC)} archivos · {round(total / 1048576)} MB)</button>
</section>
</section>
"""

H = (REPO / "Historia1_Plataforma.html").read_text(encoding="utf-8")
css = H[H.index("<style>"):H.index("</style>") + len("</style>")]
js = H[H.rindex("<script>"):H.rindex("</script>") + len("</script>")]
css = css.replace(css[css.index("  --u1:"):css.index("  --acc:")],
                  "  --u1:#6a4bc4; --u1s:#efeafc;\n  --u2:#2f6fd6; --u2s:#e7effd;\n  --u3:#139a8c; --u3s:#e3f6f3;\n"
                  "  --u4:#e0782f; --u4s:#fff1e6;\n  --u5:#d23f7a; --u5s:#fdeaf2;\n")
cab = H[:H.index("<style>")].replace("<title>Historia 1 · Del Paleolítico al Feudalismo</title>",
                                     "<title>Matemática 1 · Pensar, calcular y resolver</title>")
assert "Matemática 1" in cab
arriba = H[H.index('<a class="arriba"'):H.index("<script>", H.index('<a class="arriba"'))]
pagina = f"""{cab}{css}
</head>
<body>
<button id="burger" aria-label="Menú" onclick="document.body.classList.toggle('menu')">☰</button>
<div id="mtop">📐 Matemática 1</div>
<div id="progress"><div></div></div>
<nav id="side">
  <div class="logo"><span>📐</span><div><b>Matemática 1</b><small>8.° grado · anual</small></div></div>
  <a href="octavo.html">📚 Todas las materias</a>
  <a href="#top">⬆️ Portada</a>
  <a class="nav-s nav-x" href="#intro">Bienvenidos a Matemática</a>
  <a class="nav-s nav-x" href="#descargas">📥 Descargar bibliografía</a>
{nav}</nav>
<main>
  <header class="hero" id="top">
    <div class="deco">📐➗📊</div>
    <div class="wrap">
      <span class="chip">8.º grado · 1.º año NES · CABA</span>
      <h1>Pensar, calcular y resolver</h1>
      <p>Números, álgebra, funciones, geometría, estadística y probabilidad: un año para entender por qué funciona cada cuenta y animarse a resolver problemas.</p>
      <div class="stats">
        <div><b>8</b>unidades</div><div><b>32</b>semanas</div><div><b>{n_vid}</b>videos</div><div><b>32</b>hojas de ejercicios</div>
      </div>
    </div>
  </header>
  <div class="wrap">
  {intro}
{cuerpo}
  </div>
</main>
{arriba}{js}
</body>
</html>
"""
(REPO / "Matematica1_Plataforma.html").write_text(pagina, encoding="utf-8", newline="\n")
json.dump(SEM, open(AQUI / "semanas_final.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("videos", n_vid, "bytes", len(pagina.encode()))
for w in SEM:
    malos = [v["id"] for v in w["videos"] if len(v["id"]) != 11]
    print(w["n"], w["titulo"][:42], "| clases", len(w["clases"]), [c[0] for c in w["clases"]], "| vids", len(w["videos"]), malos or "",
          "| libro:", w["libro"][:40])
