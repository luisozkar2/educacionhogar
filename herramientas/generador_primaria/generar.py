"""Genera las plataformas de un grado de primaria y la página del grado (quinto.html, sexto.html…).

Uso: python -I generar.py <grado> [materias...]   (ej.: python -I generar.py sexto lengua matematica)
Cada grado es una carpeta (quinto/, sexto/) con grado.py (libros, descargas, notas, materias) y un módulo por materia.
Antes, verificar imágenes y videos: python -I verificar.py <grado> <materia> (deja videos_cache.json).
"""
import html
import importlib
import json
import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
REPO = AQUI.parent.parent / "planificaciones"  # el repo del sitio
e = lambda s: html.escape(s, quote=True)
PRE = "../../"  # de primaria/<grado>/ a la raíz del sitio
CACHE = json.loads((AQUI / "videos_cache.json").read_text(encoding="utf-8"))

CUADERNO = "carpeta"   # 1.º a 3.º escriben en el «cuaderno»: el grado lo cambia en su grado.py
TIPO_EVAL = {"mensual": "📝", "trimestral": "🏅", "anual": "🏆"}

# ---------------------------------------------------------------- plantilla (de Historia) + variante primaria
H = (REPO / "secundaria/octavo/historia.html").read_text(encoding="utf-8")
CSS = H[H.index("<style>"):H.index("</style>")]
JS = H[H.rindex("<script>"):H.rindex("</script>") + len("</script>")]
CAB = H[:H.index("<style>")]
ARRIBA = H[H.index('<a class="arriba"'):H.index("<script>", H.index('<a class="arriba"'))]
PALETA_H = CSS[CSS.index("  --u1:"):CSS.index("  --acc:")]
CSS_PRIMARIA = """
/* ===== variante primaria (5.º grado): colores alegres, letra más grande ===== */
body{background:#fffaf2;font-size:18px}
#side{background:linear-gradient(180deg,#3b2f8f,#25205e)}
#side a.on{background:#ffd43b;color:#25205e}
#side .nav-u b{background:#ffd43b}
.hero{background:radial-gradient(circle at 12% 88%,rgba(255,135,135,.55) 0,transparent 38%),radial-gradient(circle at 88% 15%,rgba(116,192,252,.6) 0,transparent 42%),linear-gradient(135deg,#5f3dc4,#7048e8 45%,#339af0)}
.hero .deco{opacity:.35}
.hero .chip{background:#ffd43b}
.hero .stats div{background:rgba(255,255,255,.18);border-color:rgba(255,255,255,.3)}
.hero p.fuentes{display:inline-block;margin:14px 0 0;background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.35);border-radius:16px;padding:8px 16px;font-size:16px;font-weight:700;color:#fff;max-width:760px}
section.level1>h1{border-radius:28px 28px 0 0}
section.level1>blockquote{border-radius:0 0 28px 28px}
section.level2{border-radius:28px;border-top-width:12px}
section.level2>h2{font-size:30px}
section.level3>h3{border-bottom:3px dotted var(--c,#ffd43b)}
section.level3 li{margin:.4em 0}
.foto-marco img{object-fit:contain;max-height:430px;background:#f4efe6}
.biblia{background:#fff9db;border-color:#fcc419}
section.prueba{background:#fffdf5}
.recordar{background:#e7f5ff;border:2px solid #74c0fc;border-radius:18px;padding:12px 20px;margin:14px 0}
.recordar>p:first-child{margin-top:4px;font-weight:800;color:#1971c2}
.hoja{display:flex;gap:18px;flex-wrap:wrap;font-weight:700;color:var(--muted);margin:6px 0 14px}
"""


def pdf_link(clave, desde, hasta):
    """LIBROS[clave] = (archivo, nombre, desfase[, modo]).
    modo "pdf": se cita la página del PDF · modo "fichas": desde/hasta son números de ficha, dos por página
    (la página del PDF es desfase + (ficha + 1) // 2), como en el fichero de Súper Árbol 2."""
    arch, nombre, desfase, *modo = LIBROS[clave]
    modo = modo[0] if modo else ""
    pags = f"pág. {desde}" if desde == hasta else f"págs. {desde}-{hasta}"
    if clave in ("TR", "BC") or modo == "pdf":
        pags = f"pág. {desde} del PDF" if desde == hasta else f"págs. {desde}-{hasta} del PDF"
    if modo == "fichas":
        return arch, nombre, (f"ficha {desde}" if desde == hasta else f"fichas {desde} a {hasta}"), desfase + (desde + 1) // 2
    return arch, nombre, pags, desde + desfase


def libro_texto(libro):
    return " · ".join(f"{LIBROS[c][1]}, {pdf_link(c, a, b)[2]}" for c, a, b in libro)


def donde_escribir():
    return "el cuaderno" if CUADERNO == "cuaderno" else "la carpeta"


def externo(f):
    return f.startswith("http")


def url_libro(f):
    """Ruta del PDF vista desde la página: los oficiales externos (https://) van tal cual."""
    return f if externo(f) else f"{PRE}{BIB}{f}"


def libro_lista(libro):
    items = ""
    for c, a, b in libro:
        arch, nombre, pags, pag = pdf_link(c, a, b)
        tipo = ("Carpeta" if "Carpeta de" in nombre else "Fichero" if "Fichero" in nombre   # carpetas de actividades (Polimanual 6)
                else "Guía" if "Guía" in nombre else "Libro")                                # y fichero de Súper Árbol 2
        items += (f'<li><a href="{url_libro(arch)}#page={pag}" target="_blank" rel="noopener"><b>{tipo}</b> · {e(nombre)}'
                  f"<small>{pags} · {'se descarga el PDF: buscá esa página' if '/download/' in arch else 'se abre en esa página'}</small></a></li>\n")
    return f'<ul class="descargas">\n{items}</ul>\n'


def figura(img):
    archivo, alt, pie = img
    src = "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(archivo.replace(" ", "_")) + "?width=900"
    q = urllib.parse.quote(alt)
    return (f'<figure class="foto"><div class="foto-marco"><img loading="lazy" src="{e(src)}" alt="{e(alt)}" '
            f"onerror=\"this.parentNode.classList.add('sin-foto');this.remove()\"><a class=\"foto-fallback\" "
            f'href="https://www.google.com/search?tbm=isch&amp;q={q}" target="_blank" rel="noopener">🖼️<span>Ver imagen en Google</span></a></div>'
            f'<figcaption>{pie} <span class="glink">(Imagen: Wikimedia Commons)</span></figcaption></figure>\n')


def video(vid):
    info = CACHE[vid]
    u = f"https://www.youtube.com/watch?v={vid}"
    return (f'<p><a class="video" href="{u}" target="_blank" rel="noopener"><span class="vthumb" '
            f'style="background-image:url(https://img.youtube.com/vi/{vid}/mqdefault.jpg)"><b>▶</b></span>'
            f'<span class="vtxt" data-url="{u}"><small>{e(info["canal"])}</small>{e(info["titulo"])}</span></a></p>\n')


def seccion(id_, titulo, cuerpo):
    return f'<section id="{id_}" class="level3">\n<h3>{titulo}</h3>\n{cuerpo}</section>\n'


def tabla(filas, cab=None):
    t = "<table>\n"
    if cab:
        t += "<thead>\n<tr class=\"header\">\n" + "".join(f"<th>{c}</th>\n" for c in cab) + "</tr>\n</thead>\n"
    t += "<tbody>\n" + "".join(f'<tr class="{"odd" if k % 2 == 0 else "even"}">\n' + "".join(f"<td>{c}</td>\n" for c in f) + "</tr>\n"
                              for k, f in enumerate(filas)) + "</tbody>\n</table>\n"
    return t


def semana(n, s, ev):
    filas = [("<strong>Tema</strong>", e(s["tema"])), ("<strong>En el libro</strong>", e(libro_texto(s["libro"]))),
             ("<strong>Mirada bíblica</strong>", e(s["biblia"]["ref"]))]
    if ev:
        filas.append(("<strong>Evaluación</strong>", f"Al terminar la semana: {e(ev['titulo'])}"))
    out = f'<section id="s{n}" class="level2">\n<h2>Semana {n} · {e(s["titulo"])}</h2>\n{tabla(filas)}'
    out += seccion(f"para-leer-s{n}", "📖 Para leer", (figura(s["imagen"]) if s.get("imagen") else "") +
                   "".join(f"<p>{p}</p>\n" for p in s["leer"]) +
                   ('<div class="recordar">\n<p>💡 Para recordar</p>\n<ul>\n' + "".join(f"<li>{r}</li>\n" for r in s["recordar"]) + "</ul>\n</div>\n" if s.get("recordar") else "") +
                   "<p>Leé también en el libro:</p>\n" + libro_lista(s["libro"]))
    out += seccion(f"actividades-s{n}", "✏️ Actividades", "<ul>\n" + "".join(f"<li>{a}</li>\n" for a in s["actividades"]) + "</ul>\n")
    out += seccion(f"carpeta-s{n}", f"📝 Para escribir en {donde_escribir()}", "<ol>\n" + "".join(f"<li>{q}</li>\n" for q in s["carpeta"]) + "</ol>\n")
    if s.get("videos"):
        out += seccion(f"videos-s{n}", "🎬 Videos" if len(s["videos"]) > 1 else "🎬 Video",
                       "".join(video(v) for v in s["videos"]) + "<p><em>Conviene que un adulto mire el video antes.</em></p>\n")
    if s.get("audios"):
        out += seccion(f"audios-s{n}", "🎧 Para escuchar", '<ul class="descargas">\n' + "".join(
            f'<li><a href="{u}" target="_blank" rel="noopener"><b>Audio</b> · {e(t)}<small>{e(d)}</small></a></li>\n' for t, u, d in s["audios"]) + "</ul>\n")
    b = s["biblia"]
    out += seccion(f"mirada-biblica-s{n}", "🕊️ Mirada bíblica",
                   f'<div class="biblia">\n<p><strong>{e(b["titulo"])}</strong></p>\n' + "".join(f"<p>{p}</p>\n" for p in b["texto"]) +
                   f'<p><strong>Para conversar:</strong> {b["conversar"]}</p>\n</div>\n')
    return out + "</section>\n"


def evaluacion(ev, materia):
    a, b = ev["semanas"]
    return (f'<section id="p{ev["n"]}" class="level2 prueba">\n<h2 class="prueba">{TIPO_EVAL[ev["tipo"]]} {e(ev["titulo"])} · Semanas {a} a {b}</h2>\n'
            f'<p class="hoja"><span>{e(materia)} · {GRADO}</span><span>Nombre: ______________________</span><span>Fecha: ________</span></p>\n'
            f"<p>Resolvé en {donde_escribir()}, con letra clara. Leé cada consigna dos veces antes de responder.</p>\n<ol>\n" +
            "".join(f"<li>{c}</li>\n" for c in ev["consignas"]) + "</ol>\n</section>\n")


def pagina_materia(m):
    M, S, EV = m.MATERIA, m.SEMANAS, m.EVALUACIONES
    css = CSS.replace(PALETA_H, "".join(f"  --u{i + 1}:{c}; --u{i + 1}s:{s};\n" for i, (c, s) in enumerate(M["paleta"]))) + CSS_PRIMARIA + "</style>"
    cab = CAB.replace("<title>Historia 1 · Del Paleolítico al Feudalismo</title>", f"<title>{e(M['titulo'])} · {GRADO}</title>")
    nav, cuerpo = "", ""
    for k, U in enumerate(M["unidades"]):
        cita, ref = U["versiculo"]
        cuerpo += (f'<section id="{U["id"]}" class="level1 unidad" data-color="u{k + 1}">\n<h1 class="unidad" data-color="u{k + 1}">'
                   f'Unidad {k + 1} · {e(U["titulo"])}</h1>\n<blockquote>\n<p><em>{e(U["resumen"])}</em> <strong>Semanas {U["semanas"][0]} a '
                   f'{U["semanas"][-1]}.</strong> <strong>Versículo de la unidad:</strong> “{e(cita)}” ({e(ref)}).</p>\n</blockquote>\n')
        nav += f'<a class="nav-u" href="#{U["id"]}"><b>U{k + 1}</b> {e(U["corto"])}</a>\n'
        for n in U["semanas"]:
            cuerpo += semana(n, S[n], EV.get(n))
            nav += f'<a class="nav-s" href="#s{n}"><i>{n}</i>{e(S[n]["titulo"])}</a>\n'
            if n in EV:
                cuerpo += evaluacion(EV[n], M["nombre"])
                nav += f'<a class="nav-s nav-x" href="#p{EV[n]["n"]}">{TIPO_EVAL[EV[n]["tipo"]]} {e(EV[n]["titulo"])}</a>\n'
        cuerpo += "</section>\n"
    if M.get("anexo"):
        A = M["anexo"]
        cuerpo += (f'<section id="{A["id"]}" class="level1 unidad" data-color="u{A.get("color", 3)}">\n<h1 class="unidad" data-color="u{A.get("color", 3)}">'
                   f'{e(A["titulo"])}</h1>\n<blockquote>\n<p><em>{e(A["resumen"])}</em></p>\n</blockquote>\n{A["html"]}</section>\n')
        nav += f'<a class="nav-u" href="#{A["id"]}">{e(A["corto"])}</a>\n' + "".join(
            f'<a class="nav-s nav-x" href="#{i}">{e(t)}</a>\n' for i, t in A.get("nav", []))
    claves = "".join(f'<h3>{TIPO_EVAL[ev["tipo"]]} {e(ev["titulo"])}</h3>\n<ol>\n' + "".join(f"<li>{c}</li>\n" for c in ev["claves"]) + "</ol>\n"
                     for _, ev in sorted(EV.items()))
    cuerpo += ('<section id="final" class="level1 unidad" data-color="u5">\n<h1 class="unidad" data-color="u5">Claves de corrección</h1>\n'
               "<blockquote>\n<p><em>Respuestas esperadas de las evaluaciones, para el adulto que acompaña.</em></p>\n</blockquote>\n"
               '<section id="claves" class="level2 claves">\n<h2 class="claves">🔑 Claves de corrección (para el adulto que acompaña)</h2>\n'
               "<p>En las preguntas abiertas hay más de una respuesta posible: se valora que el chico explique con sus palabras y use lo que "
               "estudió. Las evaluaciones son una oportunidad para ver qué hay que repasar, no solo para poner una nota.</p>\n"
               f"{claves}</section>\n</section>\n")
    nav += ('<a class="nav-u" href="#final">Claves de corrección</a>\n'
            '<a class="nav-s nav-x" href="#claves">🔑 Claves (para el adulto)</a>\n')

    mapa = tabla([(f'<a href="#s{n}">{n}</a>', e(S[n]["titulo"]), e(S[n]["tema"]), e(EV[n]["titulo"]) if n in EV else "")
                  for n in sorted(S)], ["Semana", "Título", "Tema", "Evaluación"])
    anteojos = tabla([(f"{i} <strong>{t}</strong>", p, ej) for (i, t, p), ej in zip(
        [("🌱", "Creación", "¿Qué hay de bueno en esto, que muestra la obra de Dios?"),
         ("💔", "Caída", "¿Dónde aparece el pecado: el orgullo, la injusticia o el mal uso de lo que Dios nos dio?"),
         ("✝️", "Redención", "¿Cómo obra Dios para rescatar y restaurar, y qué hizo Jesús?"),
         ("👑", "Propósito", "¿Qué me enseña esto para vivir hoy?")], M["anteojos"])], ["Anteojo", "Qué pregunta hacemos", "En esta materia"])
    descargas = M.get("descargas", DESCARGAS)
    desc = "".join(
        (f'<li><a href="{f}" target="_blank" rel="noopener"><b>{et}</b> · {e(t)}<small>{e(d)} · en el sitio oficial</small></a></li>\n' if externo(f) else
         f'<li><a href="{PRE}{BIB}{f}" download><b>{et}</b> · {e(t)}<small>{e(d)} · PDF · {tam(REPO / BIB / f)}</small></a></li>\n')
        for f, et, t, d in descargas)
    locales = [f for f, *_ in descargas if not externo(f)]
    total = sum((REPO / BIB / f).stat().st_size for f in locales)
    # el botón «Descargar todo» solo baja los PDF alojados en el sitio; si todos son externos, no se muestra
    todos_txt = (""" Podés bajarlos de a uno o todos juntos. Si el navegador pregunta si
permitís <strong>descargar varios archivos</strong>, respondé que sí.""" if locales else "")
    todos_btn = (f'<button type="button" class="btn-descargas" id="btn-descargas">📥 Descargar todo ({len(locales)} archivos · {round(total / 1048576)} MB)</button>\n'
                 if locales else "")
    rutina = M.get("rutina") or ("<p>El año tiene <strong>32 semanas</strong>. Una buena rutina es trabajar la materia <strong>tres veces por semana</strong>:</p>\n<ol>\n"
        "<li><strong>Primer día:</strong> leer «📖 Para leer» y las páginas del libro, mirar la imagen y el video.</li>\n"
        "<li><strong>Segundo día:</strong> hacer las «✏️ Actividades»: cuadros, mapas, entrevistas, collages, maquetas, lecciones orales.</li>\n"
        f"<li><strong>Tercer día:</strong> responder «📝 Para escribir en {donde_escribir()}» y conversar en familia sobre la «🕊️ Mirada bíblica».</li>\n</ol>")
    notas = "".join(f"<li>{x}</li>\n" for x in M["notas"]) if M.get("notas") else NOTAS_DEF
    n_vid = sum(len(s.get("videos", [])) for s in S.values())
    intro = f"""<section id="intro" class="level2">
<h2>¡Bienvenido a {e(M['nombre'])}!</h2>
{''.join(f'<p>{p}</p>' for p in M['intro_texto'])}
<section id="cómo-está-organizada-cada-semana" class="level3">
<h3>Cómo estudiar en casa</h3>
{rutina}
<p>Cada mes hay una <strong>evaluación</strong>. Las de las semanas 12 y 24 son <strong>integradoras trimestrales</strong>, y la de la
semana 32 es la <strong>integradora anual</strong>. Las respuestas están al final, en «Claves de corrección», para el adulto que acompaña.</p>
</section>
<section id="los-cuatro-anteojos-de-la-cosmovisión-bíblica" class="level3">
<h3>Los cuatro anteojos de la cosmovisión bíblica</h3>
<p>Jesús es el centro de toda la historia y de toda la creación: «todas las cosas en él subsisten» (Colosenses 1:17). Por eso, en cada
semana hay un recuadro <strong>🕊️ Mirada bíblica</strong>, que leemos con cuatro «anteojos»:</p>
{anteojos}</section>
<section id="mapa-del-año" class="level3">
<h3>Mapa del año</h3>
{mapa}</section>
<section id="notas-bibliográficas" class="level3">
<h3>Notas bibliográficas</h3>
<ul>
{notas}</ul>
</section>
<section id="descargas" class="level3">
<h3>📥 Descargar la bibliografía</h3>
<p>{M.get("descargas_texto", "Los libros que usamos en Lengua, Matemática, Ciencias Sociales y Ciencias Naturales de " + GRADO + ".")}{todos_txt}</p>
<ul class="descargas">
{desc}</ul>
{todos_btn}</section>
</section>
"""
    n_ev = len(EV)
    out = f"""{cab}{css}
</head>
<body>
<button id="burger" aria-label="Menú" onclick="document.body.classList.toggle('menu')">☰</button>
<div id="mtop">{M['icono']} {e(M['titulo'])}</div>
<div id="progress"><div></div></div>
<nav id="side">
  <a class="marca" href="{PRE}index.html"><img src="{PRE}recursos/marca/logo-blanco.svg" alt="">Educación Libre</a>
  <div class="logo"><span>{M['icono']}</span><div><b>{e(M['nombre'])}</b><small>{GRADO} · Primaria</small></div></div>
  <a href="{PAGINA}">🎒 Materias de {GRADO}</a>
  <a href="#top">⬆️ Portada</a>
  <a class="nav-s nav-x" href="#intro">¡Bienvenido!</a>
  <a class="nav-s nav-x" href="#descargas">📥 Descargar bibliografía</a>
{nav}</nav>
<main>
  <header class="hero" id="top">
    <div class="deco">{M['deco']}</div>
    <div class="wrap">
      <span class="chip">{GRADO} · Primaria</span>
      <h1>{e(M['hero_h1'])}</h1>
      <p>{e(M['hero_p'])}</p>
      {'' if M['nombre'] == 'Inglés' else fuentes_html()}
      <div class="stats">
        <div><b>{len(M['unidades'])}</b>unidades</div><div><b>32</b>semanas</div><div><b>{n_vid}</b>videos</div><div><b>{n_ev}</b>evaluaciones</div>
      </div>
    </div>
  </header>
  <div class="wrap">
  {intro}
{cuerpo}
  </div>
</main>
{ARRIBA}{JS}
</body>
</html>
"""
    (REPO / CARPETA / M["archivo"]).write_text(out, encoding="utf-8", newline="\n")
    print(CARPETA + "/" + M["archivo"], len(out.encode()), "bytes ·", n_vid, "videos ·", n_ev, "evaluaciones")


def tam(p):
    b = p.stat().st_size
    return f"{b / 1048576:.1f} MB".replace(".", ",") if b >= 1048576 else f"{round(b / 1024)} KB"


# ---------------------------------------------------------------- página del grado
def pagina_grado():
    tarjetas = ""
    for mt in MATERIAS:
        listo = (REPO / CARPETA / mt["archivo"]).exists()
        tag, href = ("a", f' href="{mt["archivo"]}"') if listo else ("div", "")
        tarjetas += (f'<{tag} class="materia{"" if listo else " pronto"}"{href} style="--c:{mt["color"]};--cs:{mt["suave"]}">'
                     f'<div class="ico">{mt["icono"]}</div><h2>{mt["nombre"]}</h2><p class="desc">{e(mt["desc"])}</p>'
                     f'<span class="ir">{"¡Entrar! →" if listo else "Próximamente"}</span></{tag}>\n')
    out = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<script src="{PRE}acceso.js"></script>
<link rel="icon" type="image/svg+xml" href="{PRE}recursos/marca/logo.svg">
<title>{GRADO} · Planificación anual</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@400;700;800&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}}
body{{margin:0;background:#fffaf2;color:#1f2330;font:18px/1.6 Nunito,system-ui,sans-serif}}
h1,h2{{font-family:Fredoka,Nunito,sans-serif;line-height:1.15}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 24px}}
.hero{{background:radial-gradient(circle at 12% 88%,rgba(255,135,135,.55) 0,transparent 38%),radial-gradient(circle at 88% 15%,rgba(116,192,252,.6) 0,transparent 42%),linear-gradient(135deg,#5f3dc4,#7048e8 45%,#339af0);color:#fff;padding:44px 0 110px;position:relative;overflow:hidden}}
.hero .marca{{display:inline-flex;align-items:center;gap:8px;font-family:Fredoka,Nunito,sans-serif;font-weight:600;font-size:18px;color:#fff;text-decoration:none;margin-bottom:10px}}
.hero .marca img{{width:36px;height:36px}}
.hero .volver{{color:#e7e3ff;text-decoration:none;font-weight:800;font-size:15px}}
.hero .chip{{display:inline-block;background:#ffd43b;color:#25205e;font-weight:800;border-radius:99px;padding:4px 14px;font-size:13px;letter-spacing:.04em;text-transform:uppercase;margin-top:18px}}
.hero h1{{font-size:clamp(38px,6.5vw,66px);margin:.3em 0 .1em}}
.hero p{{font-size:20px;color:#f1efff;max-width:680px;margin:0}}
.hero .deco{{position:absolute;right:-10px;top:-10px;font-size:120px;opacity:.35;letter-spacing:-18px}}
.hero p.fuentes{{display:inline-block;margin-top:14px;background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.35);border-radius:16px;padding:8px 16px;font-size:16px;font-weight:700;color:#fff}}
.materias{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:24px;margin:-70px 0 40px;position:relative}}
.materia{{display:flex;flex-direction:column;background:#fff;border-radius:28px;border-top:12px solid var(--c);padding:22px 24px 24px;text-decoration:none;color:inherit;box-shadow:0 2px 0 #eee3d0,0 14px 30px -18px rgba(40,30,90,.45);transition:.15s}}
a.materia:hover{{transform:translateY(-5px) rotate(-.4deg)}}
.materia .ico{{font-size:52px;line-height:1}}
.materia h2{{font-size:30px;margin:12px 0 6px;color:var(--c)}}
.materia .desc{{flex:1;margin:0 0 18px;font-size:16px}}
.materia .ir{{align-self:flex-start;background:var(--c);color:#fff;font-weight:800;border-radius:99px;padding:10px 20px}}
.materia.pronto{{opacity:.6;box-shadow:none;border:3px dashed #e6dccb;border-top:12px dashed #e6dccb}}
.materia.pronto h2{{color:#868e96}}.materia.pronto .ir{{background:#dee2e6;color:#495057}}
.nota{{background:#fff9db;border:2px solid #fcc419;border-radius:20px;padding:16px 22px;margin:0 0 50px}}
footer{{text-align:center;color:#868e96;font-size:14px;padding:0 0 40px}}
footer a{{color:#5f3dc4;font-weight:700}}
@media (max-width:700px){{.wrap{{padding:0 16px}}.materias{{grid-template-columns:1fr}}.hero .deco{{font-size:80px}}}}
</style>
</head>
<body>
<header class="hero">
  <div class="deco">{DECO}</div>
  <div class="wrap">
    <a class="marca" href="{PRE}index.html"><img src="{PRE}recursos/marca/logo-blanco.svg" alt="">Educación Libre</a><br>
    <a class="volver" href="{PRE}index.html">← Elegir otro grado</a><br>
    <span class="chip">Primaria · Educación en casa</span>
    <h1>{GRADO}</h1>
    <p>Elegí la materia. Cada una tiene 32 semanas con lecturas, actividades, videos, evaluaciones y la mirada bíblica.</p>
    {fuentes_html()}
  </div>
</header>
<main class="wrap">
  <div class="materias">
{tarjetas}  </div>
  <div class="nota">🕊️ <strong>Para las familias:</strong> cada materia tiene un menú con todas las semanas (en el celular se abre con
  el botón ☰). Al principio están la rutina sugerida y los libros para descargar; al final, las claves de corrección de las evaluaciones.</div>
</main>
<footer><a href="{PRE}index.html">← Elegir otro grado</a> · <a href="{PRE}login.html" onclick="cerrarSesion();return false;">🔒 Cerrar sesión</a></footer>
</body>
</html>
"""
    (REPO / CARPETA / PAGINA).write_text(out, encoding="utf-8", newline="\n")
    print(CARPETA + "/" + PAGINA, len(out.encode()), "bytes")


def fuentes_html():
    """Línea «Contenidos elaborados a partir de…» de la portada (constante FUENTES de grado.py, opcional)."""
    f = globals().get("FUENTES")
    return f'<p class="fuentes">📚 {e(f)}</p>' if f else ""


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.path.insert(0, str(AQUI / sys.argv[1]))
    globals().update({k: v for k, v in vars(importlib.import_module("grado")).items() if k.isupper()})
    (REPO / CARPETA).mkdir(parents=True, exist_ok=True)
    for clave in sys.argv[2:]:
        pagina_materia(importlib.import_module(clave))
    pagina_grado()
