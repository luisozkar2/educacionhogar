"""Genera Biologia1_Plataforma.html, Musica1_Plataforma.html y Arte1_Plataforma.html.

Biología se arma leyendo el .docx de la planificación. Música y Arte se cargan como datos (abajo), copiados
del material original (el .docx de Música y el PDF del primer trimestre de Arte).
"""
import html
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

REPO = Path(r"C:\wks_homeschool\educacionhogar\planificaciones")
e = lambda s: html.escape(s, quote=True)


def tam(b):
    return f"{b / 1048576:.1f} MB".replace(".", ",") if b >= 1048576 else f"{round(b / 1024)} KB"


# ============================================================ piezas comunes
H = (REPO / "Historia1_Plataforma.html").read_text(encoding="utf-8")
CSS = H[H.index("<style>"):H.index("</style>") + len("</style>")]
JS = H[H.rindex("<script>"):H.rindex("</script>") + len("</script>")]
CAB = H[:H.index("<style>")]
ARRIBA = H[H.index('<a class="arriba"'):H.index("<script>", H.index('<a class="arriba"'))]
PALETA_H = CSS[CSS.index("  --u1:"):CSS.index("  --acc:")]


def video(vid, titulo, peq=""):
    u = f"https://www.youtube.com/watch?v={vid}"
    return (f'<p><a class="video" href="{u}" target="_blank" rel="noopener"><span class="vthumb" '
            f'style="background-image:url(https://img.youtube.com/vi/{vid}/mqdefault.jpg)"><b>▶</b></span>'
            f'<span class="vtxt" data-url="{u}"><small>{e(peq) if peq else "YouTube"}</small>{e(titulo)}</span></a></p>\n')


def busqueda(url, titulo):
    return (f'<p>🔎 <a href="{e(url)}" target="_blank" rel="noopener">Buscar en YouTube: <strong>{e(titulo)}</strong></a><br>'
            f'<em>Es una búsqueda: elegí un video corto y claro, y conviene que un adulto lo mire antes.</em></p>\n')


def li(href, etiqueta, texto, peq, descargar=False):
    attr = "download" if descargar else 'target="_blank" rel="noopener"'
    return f'<li><a href="{href}" {attr}><b>{etiqueta}</b> · {texto}<small>{peq}</small></a></li>\n'


def lista(*items):
    return '<ul class="descargas">\n' + "".join(items) + "</ul>\n"


def figura(src, alt, pie):
    return (f'<figure style="margin:24px 0"><img src="{src}" alt="{e(alt)}" loading="lazy" '
            f'style="display:block;max-width:100%;max-height:420px;margin:0 auto;border-radius:12px">'
            f"<figcaption>{pie}</figcaption></figure>\n")


def seccion(id_, titulo, cuerpo):
    return f'<section id="{id_}" class="level3">\n<h3>{titulo}</h3>\n{cuerpo}</section>\n'


def tabla_datos(filas):
    return "<table>\n<tbody>\n" + "".join(
        f'<tr class="{"odd" if k % 2 == 0 else "even"}">\n<td><strong>{e(a)}</strong></td>\n<td>{b}</td>\n</tr>\n'
        for k, (a, b) in enumerate(filas)) + "</tbody>\n</table>\n"


def tabla(cabecera, filas):
    return ("<table>\n<thead>\n<tr class=\"header\">\n" + "".join(f"<th>{c}</th>\n" for c in cabecera) +
            "</tr>\n</thead>\n<tbody>\n" + "".join(
                f'<tr class="{"odd" if k % 2 == 0 else "even"}">\n' + "".join(f"<td>{c}</td>\n" for c in f) + "</tr>\n"
                for k, f in enumerate(filas)) + "</tbody>\n</table>\n")


def semana(n, titulo, filas, secciones):
    return (f'<section id="s{n}" class="level2">\n<h2>Semana {n} · {e(titulo)}</h2>\n{tabla_datos(filas)}' +
            "".join(seccion(f"{i}-s{n}", t, c) for i, t, c in secciones) + "</section>\n")


def unidad(uid, color, h1, bq, contenido):
    return (f'<section id="{uid}" class="level1 unidad" data-color="{color}">\n<h1 class="unidad" data-color="{color}">{e(h1)}</h1>\n'
            f"<blockquote>\n<p>{bq}</p>\n</blockquote>\n{contenido}</section>\n")


def pagina(archivo, titulo, ico, nombre, sub, paleta, bienvenida, hero, intro, cuerpo, nav):
    css = CSS.replace(PALETA_H, "".join(f"  --u{i + 1}:{c}; --u{i + 1}s:{s};\n" for i, (c, s) in enumerate(paleta)))
    cab = CAB.replace("<title>Historia 1 · Del Paleolítico al Feudalismo</title>", f"<title>{e(titulo)}</title>")
    assert titulo in cab
    stats = "".join(f"<div><b>{v}</b>{k}</div>" for k, v in hero["stats"])
    out = f"""{cab}{css}
</head>
<body>
<button id="burger" aria-label="Menú" onclick="document.body.classList.toggle('menu')">☰</button>
<div id="mtop">{ico} {e(nombre)}</div>
<div id="progress"><div></div></div>
<nav id="side">
  <div class="logo"><span>{ico}</span><div><b>{e(nombre)}</b><small>{e(sub)}</small></div></div>
  <a href="octavo.html">📚 Todas las materias</a>
  <a href="#top">⬆️ Portada</a>
  <a class="nav-s nav-x" href="#intro">{e(bienvenida)}</a>
  <a class="nav-s nav-x" href="#descargas">📥 Descargar bibliografía</a>
{nav}</nav>
<main>
  <header class="hero" id="top">
    <div class="deco">{hero["deco"]}</div>
    <div class="wrap">
      <span class="chip">{hero["chip"]}</span>
      <h1>{e(hero["h1"])}</h1>
      <p>{e(hero["p"])}</p>
      <div class="stats">
        {stats}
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
    (REPO / archivo).write_text(out, encoding="utf-8", newline="\n")
    print(archivo, len(out.encode()), "bytes")


def nav_unidad(uid, corto, semanas):
    return f'<a class="nav-u" href="#{uid}"><b>{uid.upper()}</b> {e(corto)}</a>\n' + "".join(
        f'<a class="nav-s" href="#s{n}"><i>{n}</i>{e(t)}</a>\n' for n, t in semanas)


def descargas(texto, items, boton=True):
    total = sum(b for *_, b in items)
    lis = "".join(li(h, et, t, f"{d} · {tam(b)}", descargar=True) for h, et, t, d, b in items)
    btn = (f'<button type="button" class="btn-descargas" id="btn-descargas">📥 Descargar todo ({len(items)} archivos · '
           f"{max(1, round(total / 1048576))} MB)</button>\n") if boton and len(items) > 1 else ""
    return f'<section id="descargas" class="level3">\n<h3>📥 Descargar la bibliografía</h3>\n<p>{texto}</p>\n{lista(lis)}{btn}</section>\n'


# ============================================================ BIOLOGÍA
WNS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
BIO = REPO / "bibliografia" / "biologia"
z = zipfile.ZipFile(BIO / "Planificacion_Biologia_30_semanas.docx")
cuerpo_doc = ET.fromstring(z.read("word/document.xml")).find(WNS + "body")
lineas = []
for el in cuerpo_doc:
    if el.tag == WNS + "p":
        lineas.append("".join(t.text or "" for t in el.iter(WNS + "t")).strip())
    elif el.tag == WNS + "tbl":
        for tr in el.iter(WNS + "tr"):
            lineas.append(["".join(t.text or "" for t in tc.iter(WNS + "t")).strip() for tc in tr.iter(WNS + "tc")])

SECCIONES_BIO = []
for x in lineas:
    if isinstance(x, list) and len(x) == 1 and x[0].startswith("SECCIÓN"):
        SECCIONES_BIO.append({"titulo": x[0], "semanas": []})
    elif isinstance(x, str) and (m := re.match(r"Semana (\d+): (.+?) \((Páginas? .+?)\)$", x)):
        SECCIONES_BIO[-1]["semanas"].append({"n": int(m.group(1)), "titulo": m.group(2), "paginas": m.group(3)})
    elif isinstance(x, list) and x and x[0].startswith("Resumen de trabajo:"):
        w = SECCIONES_BIO[-1]["semanas"][-1]
        w["resumen"] = x[0].split(":", 1)[1].strip()
        ev = x[1].split(":", 1)[1].strip()
        w["preguntas"] = [q.strip() for q in re.split(r"(?:^|(?<=[?.]))\s*\d\.\s*", ev) if q.strip()]
    elif isinstance(x, list) and x and x[0].startswith("▶"):
        w = SECCIONES_BIO[-1]["semanas"][-1]
        m = re.match(r"▶ Video educativo en YouTube: (.+) \((.+?)\) \((https://www\.youtube\.com/watch\?v=([\w-]{11}))\)$", x[0])
        w["video"] = {"titulo": m.group(1), "canal": m.group(2), "id": m.group(4)}
semanas_bio = [w for s in SECCIONES_BIO for w in s["semanas"]]
assert [w["n"] for w in semanas_bio] == list(range(1, 31)), [w["n"] for w in semanas_bio]
assert all(len(w["preguntas"]) == 2 and "video" in w for w in semanas_bio)

libro_bio = BIO / "Libro_Biologia_1_NES_Santillana.pdf"
plan_bio = BIO / "Planificacion_Biologia_30_semanas.docx"
INFO_BIO = [
    ("Sección I · La evolución de los seres vivos", "Evolución",
     "<em>Cómo se pensó la diversidad de la vida a lo largo de la historia y cómo la explica hoy la teoría de la evolución: "
     "fijismo, Lamarck, Darwin, la selección natural, las especies y la especiación.</em>"),
    ("Sección II · Las células y la nutrición", "Células y nutrición",
     "<em>Qué distingue a los seres vivos, los niveles de organización, la célula (procariota y eucariota, membrana, "
     "núcleo y orgánulos) y cómo se nutre: transporte, fotosíntesis y respiración celular.</em>"),
    ("Sección III · La información genética y la nutrición humana", "Genética y nutrición humana",
     "<em>La nutrición y la alimentación humanas, el ADN, la síntesis de proteínas, las mutaciones, la mitosis, la "
     "meiosis y las leyes de Mendel.</em>"),
]
cuerpo, nav = "", ""
for k, (sec, (h1, corto, bq)) in enumerate(zip(SECCIONES_BIO, INFO_BIO), 1):
    ns = [w["n"] for w in sec["semanas"]]
    bq += f" <strong>Semanas {ns[0]} a {ns[-1]}.</strong>"
    cont = ""
    for w in sec["semanas"]:
        n = w["n"]
        cont += semana(n, w["titulo"], [
            ("Para leer", e(re.sub(r"^(Páginas?)", r"\1 del libro:", w["paginas"]))),
            ("Evaluación rápida", "2 preguntas"),
            ("Video", e(w["video"]["titulo"])),
        ], [
            ("para-leer", "📖 Para leer",
             f"<p>Leé las <strong>{e(w['paginas'].lower())}</strong> del libro <em>Biología 1</em> (Santillana). Los números son "
             f"los del libro impreso.</p>\n<p><strong>Resumen de trabajo:</strong> {e(w['resumen'])}</p>\n" +
             lista(li(f"bibliografia/biologia/{libro_bio.name}", "Libro", "Biología 1 · NES · Santillana",
                      f"El libro completo (escaneado) · PDF · {tam(libro_bio.stat().st_size)}"))),
            ("videos", "🎬 Video recomendado", video(w["video"]["id"], w["video"]["titulo"], w["video"]["canal"])),
            ("evaluacion", "✏️ Evaluación rápida",
             "<p>Respondé en la carpeta, con tus palabras y usando lo que leíste en el libro:</p>\n<ol>\n" +
             "".join(f"<li>{e(q)}</li>\n" for q in w["preguntas"]) + "</ol>\n"),
        ])
    cuerpo += unidad(f"u{k}", f"u{k}", h1, bq, cont)
    nav += nav_unidad(f"u{k}", corto, [(w["n"], w["titulo"]) for w in sec["semanas"]])

mapa = tabla(["Semana", "Tema", "Páginas"], [
    (f'<a href="#s{w["n"]}">{w["n"]}</a>', e(w["titulo"]), e(w["paginas"].replace("Páginas ", "").replace("Página ", "")))
    for w in semanas_bio])
intro = f"""<section id="intro" class="level2">
<h2>Bienvenidos a Biología</h2>
<p>Este año vamos a recorrer en <strong>30 semanas</strong> las grandes preguntas de la biología: ¿cómo surgió tanta
diversidad de seres vivos? ¿Qué tienen en común todos ellos? ¿Cómo funciona una célula, cómo se alimenta y cómo
obtiene energía? ¿Cómo se transmite la información de padres a hijos?</p>
<p>Trabajamos con el libro <em>Biología 1</em> de la serie NES de Editorial Santillana, que se puede descargar más abajo.</p>
<section id="cómo-está-organizada-cada-semana" class="level3">
<h3>Cómo está organizada cada semana</h3>
<ul>
<li><strong>📖 Para leer:</strong> las páginas del libro y un resumen de lo que se trabaja.</li>
<li><strong>🎬 Video recomendado:</strong> un video corto de YouTube sobre el tema.</li>
<li><strong>✏️ Evaluación rápida:</strong> dos preguntas para responder en la carpeta y comprobar lo aprendido.</li>
</ul>
<p>El año se divide en tres secciones: <strong>la evolución</strong> (semanas 1 a 11), <strong>las células y la
nutrición</strong> (semanas 12 a 22) y <strong>la información genética y la nutrición humana</strong> (semanas 23 a 30).</p>
</section>
<section id="mapa-del-año" class="level3">
<h3>Mapa del año</h3>
{mapa}</section>
<section id="notas-bibliográficas" class="level3">
<h3>Notas bibliográficas</h3>
<ul>
<li><strong>Libro</strong> · <em>Biología 1</em>, serie NES, Editorial Santillana. Las páginas citadas son <strong>las
del libro impreso</strong>, no las del visor de PDF. El PDF es una copia escaneada.</li>
<li><strong>Videos</strong> · Son públicos en YouTube. <strong>Conviene que el adulto que acompaña los mire antes</strong>.
Algunos son de otros países y pueden usar palabras distintas de las del libro.</li>
</ul>
</section>
{descargas("Acá están el libro y la planificación anual. El libro es un archivo grande: conviene bajarlo con wifi.", [
    (f"bibliografia/biologia/{libro_bio.name}", "Libro", "Biología 1 · NES · Santillana", "El libro completo (escaneado) · PDF", libro_bio.stat().st_size),
    (f"bibliografia/biologia/{plan_bio.name}", "Planificación", "Planificación anual de Biología: 30 semanas", "Documento de Word", plan_bio.stat().st_size)])}</section>
"""
pagina("Biologia1_Plataforma.html", "Biología 1 · Descubrir la vida", "🧬", "Biología 1", "Evolución, células y genética",
       [("#139a8c", "#e3f6f3"), ("#2e9b4e", "#e5f6ea"), ("#2f6fd6", "#e7effd"), ("#6a4bc4", "#efeafc"), ("#e0782f", "#fff1e6")],
       "Bienvenidos a Biología",
       {"deco": "🧬🔬🌿", "chip": "1.º año · NES · CABA", "h1": "Descubrir la vida",
        "p": "Evolución, células, nutrición y genética: 30 semanas para entender cómo funcionan y cómo cambian los seres vivos.",
        "stats": [("secciones", 3), ("semanas", 30), ("videos", 30), ("preguntas", 60)]},
       intro, cuerpo, nav)

# ============================================================ MÚSICA
MUS = REPO / "bibliografia" / "musica"
TEO = {
    "sonido": ("¿Qué es el sonido?", "El sonido es un fenómeno que se produce cuando un cuerpo vibra y esa vibración se transmite por un medio, como el aire, hasta llegar al oído. En música, los sonidos se organizan con una intención expresiva. El ruido suele percibirse como no deseado o desordenado, aunque también puede utilizarse con intención musical. El silencio es la ausencia de sonido perceptible o una pausa dentro de una obra. La contaminación sonora aparece cuando los sonidos del ambiente alcanzan niveles o duraciones que afectan el bienestar y la audición."),
    "cualidades": ("Las cualidades del sonido", "<strong>Altura:</strong> permite distinguir sonidos graves y agudos. Se relaciona con la frecuencia de vibración. <strong>Intensidad:</strong> permite distinguir sonidos fuertes y suaves; se relaciona con la amplitud de la vibración. <strong>Timbre:</strong> es la cualidad que permite reconocer qué voz, instrumento u objeto produce un sonido, incluso cuando interpreta la misma nota que otro. <strong>Duración:</strong> indica cuánto tiempo se mantiene un sonido, desde sonidos breves hasta sonidos largos."),
    "fuentes": ("Fuentes sonoras e instrumentos", "Una fuente sonora es aquello que produce un sonido: puede ser una voz, un instrumento, un objeto cotidiano o un dispositivo electrónico. La clasificación tradicional suele agrupar los instrumentos en familias como cuerda, viento y percusión. La clasificación de Hornbostel-Sachs los organiza según el modo en que se produce la vibración: <strong>idiófonos</strong> (vibra el cuerpo del instrumento), <strong>membranófonos</strong> (vibra una membrana), <strong>cordófonos</strong> (vibran cuerdas), <strong>aerófonos</strong> (vibra una columna de aire) y <strong>electrófonos</strong> (intervienen circuitos o medios electrónicos)."),
    "tecnologia": ("Tecnología y producción musical", "Las tecnologías permiten grabar, editar, combinar y transformar sonidos. Con micrófonos se captura el sonido; con programas o aplicaciones se pueden cortar fragmentos, modificar volumen, agregar efectos y superponer pistas. La tecnología amplía las posibilidades de creación y producción musical."),
    "pulso": ("Pulso, ritmo y compás", "El <strong>pulso</strong> es una sucesión regular de tiempos que funciona como una referencia para organizar la música. El <strong>ritmo</strong> surge de la combinación de sonidos y silencios de distintas duraciones. El <strong>compás</strong> agrupa los pulsos en unidades que se repiten y se perciben mediante acentos. En el ritmo pulsado se reconoce una base regular; en el ritmo libre no se mantiene necesariamente una pulsación constante."),
    "subdivision": ("Subdivisión binaria y ternaria", "La subdivisión indica en cuántas partes se divide cada pulso. En la subdivisión <strong>binaria</strong>, cada pulso se divide en dos partes; en la <strong>ternaria</strong>, en tres. Se puede practicar escuchando canciones y marcando el pulso con palmas o pasos, prestando atención a cómo se agrupan y subdividen los tiempos."),
    "forma": ("Forma musical", "La forma musical es la organización de las partes de una obra. Una forma <strong>binaria</strong> presenta dos secciones principales, que pueden representarse como A-B. Una forma <strong>ternaria</strong> presenta tres secciones, frecuentemente A-B-A. La <strong>introducción</strong> aparece al comienzo y prepara la entrada de la canción; el <strong>interludio</strong> es un pasaje instrumental entre secciones; la <strong>coda</strong> es el fragmento final que da cierre a la obra. Al escuchar, se pueden reconocer cambios y repeticiones para identificar las partes."),
    "textura": ("Textura musical", "La textura describe cómo se relacionan las diferentes líneas o partes sonoras. En la <strong>monodía</strong> hay una sola línea melódica, sin acompañamiento armónico independiente. En la <strong>melodía acompañada</strong> se distingue una melodía principal sostenida por un acompañamiento, que puede estar realizado por acordes, bajo, ritmo u otros instrumentos."),
    "tonalidad": ("Tonalidad pentatónica y tonal", "Una escala <strong>pentatónica</strong> está formada por cinco sonidos diferentes dentro de la octava. La música basada en ella suele generar una sonoridad particular y puede reconocerse por el conjunto de notas que utiliza. En la música <strong>tonal</strong>, las notas se organizan alrededor de un centro tonal o nota principal, que produce una sensación de reposo y de tensión cuando la música se aleja de ese centro. Para diferenciarlas auditivamente, conviene escuchar melodías y comparar sus sonoridades, sin depender solamente de una explicación teórica."),
}
V = {
    "cual1": ("v", "SNCRSaMgPIs", "Cualidades del sonido: altura, intensidad, timbre y duración"),
    "cual2": ("v", "2k8l3ZqVEtw", "Cualidades del sonido: explicación educativa"),
    "clasif": ("b", "https://www.youtube.com/results?search_query=clasificacion+de+instrumentos+musicales+Hornbostel+Sachs+espanol", "Clasificación de instrumentos y fuentes sonoras"),
    "pulso": ("b", "https://www.youtube.com/results?search_query=pulso+y+compas+binario+y+ternario+musica", "Pulso y compás binario y ternario"),
    "forma": ("v", "SRMa3dLbUqM", "Forma musical binaria y ternaria"),
    "textura": ("b", "https://www.youtube.com/results?search_query=textura+musical+monodia+melodia+acompanada+explicacion", "Textura musical: monodía y melodía acompañada"),
}
SEM_MUS = [
    (1, "Sonido, ruido y silencio", "Sonido, ruido y silencio. Contaminación sonora. Rango auditivo humano.", "Definiciones, ejemplos cotidianos y ejercicios de escucha.", ["sonido"], [], "Exploradores de sonidos", [
        "Anotá 8 sonidos que escuches en tu casa o en la calle. Clasificalos como sonidos musicales, ruidos o momentos de silencio.",
        "Escuchá el ambiente durante un minuto sin hablar. Escribí qué sonidos aparecieron y cuáles podrían considerarse contaminación sonora.",
        "Explicá con tus palabras por qué el silencio también puede ser importante en una canción."]),
    (2, "Las cualidades del sonido", "Cualidades del sonido: altura, intensidad, timbre y duración.", "Reconocer las cuatro cualidades escuchando distintos sonidos.", ["cualidades"], ["cual1", "cual2"], "Detectives de las cualidades", [
        "Escribí dos ejemplos de sonidos graves y dos de sonidos agudos. Luego, dos sonidos fuertes y dos suaves.",
        "Escuchá una guitarra y una flauta interpretando notas. ¿Qué cualidad te permite reconocer cuál es cuál?",
        "Buscá o producí un sonido breve y otro largo. Describí la diferencia de duración."]),
    (3, "Fuentes sonoras e instrumentos", "Fuentes sonoras. Clasificación tradicional y Hornbostel-Sachs.", "Clasificar instrumentos y objetos según cómo producen el sonido.", ["fuentes"], ["clasif"], "Clasificación de instrumentos", [
        "Clasificá estos instrumentos según la familia tradicional: guitarra, bombo, flauta, violín, piano y trompeta.",
        "Ubicá cinco instrumentos en las categorías de Hornbostel-Sachs: idiófonos, membranófonos, cordófonos, aerófonos o electrófonos.",
        "Dibujá o pegá imágenes de 10 instrumentos y escribí cómo producen el sonido."]),
    (4, "Nuevas tecnologías en la música", "Nuevas tecnologías en la producción musical.", "Conocer recursos digitales para crear y modificar sonidos. Repaso del módulo 1.", ["tecnologia"], [], "Tecnología musical", [
        "Nombrá tres dispositivos o tecnologías que se usan para grabar o producir música.",
        "Explicá tres acciones que se pueden realizar con una aplicación de edición de audio.",
        "Imaginá que vas a grabar una canción en casa. ¿Qué elementos necesitarías y en qué orden los usarías?"]),
    (5, "Pulso y compás", "Pulso y compás. Ritmo libre y ritmo pulsado.", "Escuchar canciones, marcar el pulso con palmas y reconocer el compás.", ["pulso"], ["pulso"], "Encontrar el pulso", [
        "Elegí una canción y marcá el pulso con palmas durante 30 segundos. ¿Pudiste mantenerlo de manera regular?",
        "Explicá con un ejemplo la diferencia entre pulso y ritmo.",
        "Buscá un ejemplo de ritmo libre y otro de ritmo pulsado. Escribí qué diferencias escuchás."]),
    (6, "Subdivisión binaria y ternaria", "Compases de subdivisión binaria y ternaria.", "Escuchar ejemplos de distintos géneros. Practicar ritmos y frases rítmicas.", ["subdivision"], ["pulso"], "Binario o ternario", [
        "Escuchá dos canciones de distinto género y tratá de marcar el pulso. Anotá si percibís una subdivisión binaria o ternaria y explicá por qué.",
        "Inventá una frase rítmica breve con subdivisión binaria y otra con subdivisión ternaria. Escribilas con sílabas (TA, ta-ta) y ejecutalas con palmas.",
        "Imitá una frase rítmica que escuches en una canción y repetila tres veces manteniendo el pulso."]),
    (7, "La forma musical", "Forma musical. Forma binaria y ternaria. Introducción, interludio y coda.", "Escuchar canciones e identificar sus partes: A, B y cierre.", ["forma"], ["forma"], "Armamos la forma", [
        "Elegí una canción que conozcas. Identificá si escuchás secciones que se repiten o contrastan y representalas con letras A y B.",
        "Buscá en esa canción una posible introducción, un interludio y una coda. Si alguno no aparece, indicá que no lo encontraste.",
        "Explicá si la organización general se acerca más a una forma binaria o ternaria."]),
    (8, "Textura y tonalidad", "Textura musical: monodía y melodía acompañada. Tonalidad pentatónica y tonal.", "Comparar ejemplos musicales y aprender a distinguir las texturas y los contextos tonales.", ["textura", "tonalidad"], ["textura"], "Textura y tonalidad", [
        "Escuchá un fragmento de voz sola y otro con voz e instrumentos. Indicá cuál presenta monodía y cuál melodía acompañada.",
        "Compará dos melodías: una que te parezca pentatónica y otra tonal. Anotá qué diferencias percibís al escucharlas.",
        "Explicá con tus palabras qué significa que una melodía tenga acompañamiento."]),
    (9, "Timbres y texturas", "Percepción y diferenciación de timbres y texturas.", "Escuchar obras folklóricas y populares. Reconocer instrumentos y distinguir monodía de melodía acompañada.", [], [], "Escucha atenta", [
        "Elegí una canción folklórica y anotá todos los instrumentos o fuentes sonoras que logres reconocer.",
        "Indicá si la canción presenta monodía o melodía acompañada. ¿La textura se mantiene o cambia durante la obra?",
        "Describí el timbre de dos instrumentos que escuchaste."]),
    (10, "Ritmo y contexto tonal", "Trabajo rítmico y armónico. Pulso, compás, ritmo binario y diferenciación pentatónica/tonal.", "Imitar ritmos y frases rítmicas. Comparar canciones.", [], [], "Ritmo y contexto tonal", [
        "Marcá el pulso de una canción y escribí si percibís subdivisión binaria o ternaria.",
        "Escuchá dos melodías contrastantes y anotá cuál te parece de contexto pentatónico y cuál tonal. Explicá qué escuchaste para diferenciarlas.",
        "Inventá una frase rítmica de cuatro pulsos, escribila con sílabas y ejecutala con palmas."]),
    (11, "Música folklórica argentina", "Música folklórica argentina: región Noroeste y Noreste.", "Investigar dos obras, sus compositores, instrumentos, géneros y contexto cultural.", [], [], "Investigación folklórica", [
        "Elegí un estilo de música que te guste (a elección del alumno). Investigá cómo y dónde surgió.",
        "Describí sus características principales, los instrumentos más utilizados, artistas o referentes destacados y otros datos que te parezcan importantes.",
        "Presentá la investigación en una ficha, lámina o breve exposición. Incluí las fuentes consultadas."]),
    (12, "Análisis integral", "Análisis integral y preparación para el examen.", "Analizar canciones, reconocer sus elementos y realizar una práctica de examen.", [], [], "Simulacro de análisis", [
        "Escuchá una canción completa y describí: género, fuentes sonoras, timbres, pulso, compás o subdivisión que percibís, textura y forma.",
        "Buscá si aparecen tema A y tema B. Indicá qué parte se repite o contrasta.",
        "Realizá una exposición oral de dos minutos sobre la obra, utilizando vocabulario musical específico."]),
]
REPASO = {9: [(2, "las cualidades del sonido (timbre)"), (3, "las fuentes sonoras e instrumentos"), (8, "la textura")],
          10: [(5, "pulso, ritmo y compás"), (6, "la subdivisión binaria y ternaria"), (8, "la tonalidad pentatónica y tonal")],
          11: [(3, "las fuentes sonoras e instrumentos"), (8, "la textura")],
          12: [(2, "las cualidades del sonido"), (3, "las fuentes sonoras"), (5, "pulso, ritmo y compás"), (6, "la subdivisión"), (7, "la forma"), (8, "la textura y la tonalidad")]}
CIERRE_MES = {4: "Realizar una ficha con las cualidades del sonido y la clasificación de al menos 10 instrumentos.",
              8: "Elegir dos canciones y describir su ritmo, forma musical, textura y características tonales.",
              12: "Preparar el análisis auditivo de obras folklóricas argentinas de dos regiones diferentes: Noroeste y Noreste."}
MESES = [("Mes 1 · Módulo 1: El sonido y las fuentes sonoras", "El sonido", "Comprender qué es el sonido y reconocer sus características.", range(1, 5)),
         ("Mes 2 · Módulos 2 y 3: Ritmo y discurso musical", "Ritmo y discurso musical", "Reconocer cómo se organiza la música y comprender sus elementos.", range(5, 9)),
         ("Mes 3 · Módulo 4: Entrenamiento musical y análisis auditivo", "Entrenamiento y análisis", "Integrar todos los conocimientos mediante la escucha y el análisis de obras musicales.", range(9, 13))]
SM = {s[0]: s for s in SEM_MUS}
cuerpo, nav = "", ""
for k, (h1, corto, obj, rng) in enumerate(MESES, 1):
    cont = ""
    for n in rng:
        _, tit, conten, activ, teos, vids, titej, ejs = SM[n]
        secs = []
        if teos:
            secs.append(("teoria", "📖 Teoría para estudiar", "".join(f"<p><strong>{TEO[t][0]}.</strong> {TEO[t][1]}</p>\n" for t in teos)))
        else:
            secs.append(("teoria", "📖 Para repasar",
                         "<p>Esta semana no hay teoría nueva: se aplica lo aprendido escuchando obras. Antes de empezar, repasá:</p>\n<ul>\n" +
                         "".join(f'<li><a href="#teoria-s{m}">Semana {m}</a>: {t}.</li>\n' for m, t in REPASO[n]) + "</ul>\n"))
        if vids:
            secs.append(("videos", "🎬 Videos de apoyo" if len(vids) > 1 else "🎬 Video de apoyo",
                         "".join(video(V[v][1], V[v][2]) if V[v][0] == "v" else busqueda(V[v][1], V[v][2]) for v in vids) +
                         "<p><em>Después de mirar cada video, dedicá entre 5 y 10 minutos a escribir tres conceptos importantes, anotar "
                         "ejemplos musicales y explicar con tus palabras qué aprendiste.</em></p>\n"))
        secs.append(("ejercicios", f"✏️ Ejercicios · {e(titej)}",
                     "<p>Resolvelos después de estudiar la teoría y hacer las escuchas. Escribí las respuestas en la carpeta.</p>\n<ol>\n" +
                     "".join(f"<li>{e(x)}</li>\n" for x in ejs) + "</ol>\n"))
        if n in CIERRE_MES:
            secs.append(("cierre", "🗂️ Actividad de cierre del mes", f"<p>{e(CIERRE_MES[n])}</p>\n"))
        cont += semana(n, tit, [("Contenidos", e(conten)), ("Actividades", e(activ))], secs)
    cuerpo += unidad(f"u{k}", f"u{k}", h1, f"<strong>Objetivo:</strong> {e(obj)} <strong>Semanas {rng[0]} a {rng[-1]}</strong>, "
                     "con 2 horas por semana.", cont)
    nav += nav_unidad(f"u{k}", corto, [(n, SM[n][1]) for n in rng])

plan_mus = MUS / "Plan_de_estudio_Musica_1.docx"
mapa = tabla(["Semana", "Contenidos", "Actividades"], [(f'<a href="#s{s[0]}">{s[0]}</a>', e(s[2]), e(s[3])) for s in SEM_MUS])
intro = f"""<section id="intro" class="level2">
<h2>Bienvenidos a Música</h2>
<p>En estas <strong>12 semanas</strong> vamos a avanzar paso a paso por los contenidos del programa: comprender los
conceptos musicales, <strong>desarrollar la escucha</strong> y la percepción auditiva, y aplicar lo aprendido al análisis de
obras populares y folklóricas.</p>
<section id="cómo-está-organizada-cada-semana" class="level3">
<h3>Cómo organizar las 2 horas semanales</h3>
{tabla(["Tiempo", "Momento", "Qué se hace"], [("40 minutos", "<strong>Teoría</strong>", "Leer, comprender y resumir los conceptos."),
                                             ("50 minutos", "<strong>Práctica auditiva</strong>", "Escuchar canciones y reconocer sonidos, ritmos e instrumentos."),
                                             ("30 minutos", "<strong>Actividades</strong>", "Responder preguntas, hacer ejercicios y repasar.")])}
<p>Cada semana tiene la teoría para estudiar, videos de apoyo y tres ejercicios prácticos. Al final de cada mes hay una
actividad de cierre.</p>
</section>
<section id="mapa-del-año" class="level3">
<h3>Mapa de las 12 semanas</h3>
{mapa}</section>
<section id="notas-bibliográficas" class="level3">
<h3>Bibliografía recomendada</h3>
<ul>
<li><strong>Texto principal</strong> · Agudelo, Graciela; Bárcena Alcaraz, Patricia, y Vellido Peralta, Graciela.
<em>El mundo y la música 1</em>. Grupo Editorial Patria, 2011 (168 págs., ISBN 978-607-438-280-8). Aporta: de los sonidos
a la música; ritmo, cuerpo y movimiento; la voz y el canto; del objeto sonoro al instrumento. Acompaña especialmente
sonido, ritmo, fuentes sonoras e instrumentos, con actividades de escucha y creación. No desarrolla en profundidad todos
los contenidos del plan (por ejemplo, cada sistema de clasificación o las escalas): para esos puntos vale la teoría de
esta plataforma.</li>
<li><strong>Complemento</strong> · Schafer, R. Murray. <em>Hacia una educación sonora: 100 ejercicios de audición y
producción sonora</em>. Pedagogías Musicales Abiertas, 1994 (147 págs., ISBN 978-987-950860-2). Ejercicios de percepción
auditiva, escucha del entorno y paisaje sonoro, útiles para las actividades de escucha.</li>
<li>Si se va a indicar un solo libro, conviene priorizar <em>El mundo y la música 1</em>. La disponibilidad de las
ediciones puede variar: conviene consultar bibliotecas o librerías antes de comprarlos.</li>
<li><strong>Videos</strong> · Algunos enlaces son <strong>búsquedas de YouTube</strong> y no un video fijo. Conviene que
un adulto elija y mire el video antes.</li>
</ul>
</section>
{descargas("Acá está el plan de estudio completo. Los libros recomendados no se pueden descargar: se consiguen en bibliotecas o librerías.", [
    (f"bibliografia/musica/{plan_mus.name}", "Plan", "Plan de estudio de Música · 1.º año", "Documento de Word", plan_mus.stat().st_size)])}</section>
"""
n_vid_mus = sum(1 for v in V.values() if v[0] == "v")
pagina("Musica1_Plataforma.html", "Música 1 · Escuchar y entender la música", "🎵", "Música 1", "12 semanas · 2 h por semana",
       [("#c7373f", "#fdeaea"), ("#6a4bc4", "#efeafc"), ("#2f6fd6", "#e7effd"), ("#139a8c", "#e3f6f3"), ("#e0782f", "#fff1e6")],
       "Bienvenidos a Música",
       {"deco": "🎵🥁🎸", "chip": "1.º año · NES · CABA", "h1": "Escuchar y entender la música",
        "p": "El sonido, el ritmo, la forma y la textura, y un viaje por el folklore argentino: 12 semanas para aprender a escuchar con atención.",
        "stats": [("meses", 3), ("semanas", 12), ("horas", 24), ("ejercicios", 36)]},
       intro, cuerpo, nav)

# ============================================================ ARTE
ART = REPO / "bibliografia" / "arte"
TRIM = "bibliografia/arte/Arte_plastica_primer_trimestre.pdf"
APU = "bibliografia/arte/Apunte_teoria_Arte_plastica.pdf"


def pdf(pag, texto):
    return f'<a href="{TRIM}#page={pag}" target="_blank" rel="noopener">{texto}</a>'


def apunte(*refs):
    return ("<p>📚 <strong>En el apunte de teoría:</strong> " + " · ".join(
        f'<a href="{APU}#page={p}" target="_blank" rel="noopener">{t} (pág. {p})</a>' for t, p in refs) + ".</p>\n")


def tp(soporte, tecnica, consigna, extra=""):
    return (f"<p><strong>Soporte:</strong> {soporte} · <strong>Técnica:</strong> {tecnica}</p>\n"
            f"<p><strong>Consigna:</strong> {consigna}</p>\n{extra}")


def ejemplo(n, alt, pie):
    return figura(f"bibliografia/arte/img/ejemplo_semana_{n}.jpg", alt, f"<strong>Ejemplo de referencia.</strong> {pie} "
                  "Es orientativo: sirve para entender la consigna, no para copiarlo.")


def pasos(lst):
    return "<ol>\n" + "".join(f"<li>{x}</li>\n" for x in lst) + "</ol>\n"


MAT_TINTA = "Hoja blanca oficio, regla, compás, lápiz y tinta negra."
MAT_PERSP = "Hoja blanca oficio, regla, lápiz HB/2B, goma, microfibra o lapicera de tinta negra."
TEO_SIM = ("<p>Un factor importante en una composición plástica es <strong>el equilibrio</strong>, o sea la compensación de "
           "los distintos elementos para llegar, por medio del movimiento perceptivo, a una situación de reposo, de armonía.</p>\n"
           "<p>Uno de los recursos que podemos utilizar para lograr dicho equilibrio es la <strong>simetría</strong>: la "
           "«reflexión especular» (como si los elementos se vieran reflejados en un espejo) de los componentes con respecto a "
           "uno o dos ejes, o a un punto central, que puede ser visible o no.</p>\n"
           "<p><strong>Asimetría</strong> significa lo opuesto, lo no simétrico, aunque si la variación con respecto al eje no "
           "es grande puede considerarse como «simetría aproximada», siempre que presente la suficiente similitud entre las "
           "partes como para que el eje o el centro se sientan positivamente.</p>\n")
ARTE = [
    ("Unidad 1 · Simetría, fondo y figura y monocromía", "Simetría, fondo y figura, color",
     "<em>El equilibrio en la composición: las simetrías, la relación entre la figura y el fondo, y la armonía de un solo "
     "color.</em> <strong>Una actividad por semana</strong>, siempre en hoja blanca tamaño oficio. " + pdf(1, "Ver la unidad en el PDF del trimestre (págs. 1 a 4)") + ".", [
        (1, "Simetría bilateral o axial", [("Contenido", "Simetría bilateral o axial"), ("Trabajo práctico", "Figura especular con un eje central definido"), ("Materiales", MAT_TINTA)], [
            ("para-leer", "📖 Para leer", TEO_SIM +
             "<p><strong>Simetría bilateral o axial:</strong> es la más simple. Consiste en la reflexión especular de elementos con "
             "respecto a un eje central, visible o no, que puede ser vertical u horizontal, o pueden cortarse ambos en ángulo recto.</p>\n" +
             apunte(("Simetría y asimetría", 30))),
            ("trabajo", "✏️ Trabajo práctico", tp("Hoja blanca oficio", "Lápiz y tinta negra",
             "realizar una ejercitación de <strong>simetría bilateral</strong> —que ocupe gran parte de la hoja— con un eje simétrico "
             "definido y que la composición contenga rectas, curvas, círculos, arcos y diagonales (todos conformando una figura). "
             "Luego finalizar la obra pasándole tinta negra en las líneas.")),
            ("ejemplo", "🖼️ Ejemplo de referencia", ejemplo(1, "Mariposa simétrica en tinta negra con eje vertical",
             "Figura simétrica respecto a un eje vertical central, combinando rectas, curvas, círculos, arcos y diagonales en tinta negra.")),
        ]),
        (2, "Simetría central o radial", [("Contenido", "Simetría central o radial"), ("Trabajo práctico", "Figura simple de 4 direcciones iguales desde un punto central"), ("Materiales", MAT_TINTA)], [
            ("para-leer", "📖 Para leer",
             "<p><strong>Simetría central o radial:</strong> es la más dinámica. Consiste en elementos colocados por rotación "
             "alrededor de un punto central, equidistantes (a igual distancia) entre sí y de dicho centro. Con solamente dos "
             "elementos se puede lograr una organización simétrica central; en este caso se la llama también <strong>simetría "
             "por oposición</strong>, ya que la imagen ha hecho un giro de 180° hasta quedar exactamente en forma opuesta sobre "
             "el eje de rotación.</p>\n<p>Repasá lo que es la simetría en la <a href=\"#para-leer-s1\">semana 1</a>.</p>\n" +
             apunte(("Simetría", 30))),
            ("trabajo", "✏️ Trabajo práctico", tp("Hoja blanca oficio", "Lápiz y tinta negra",
             "realizar una ejercitación de <strong>simetría radial</strong> —que ocupe gran parte de la hoja— partiendo de un punto "
             "central y trazando una figura simple de 4 direcciones iguales (sin necesidad de hacer un mandala complejo) que "
             "contenga rectas, curvas, círculos, arcos y diagonales. Luego finalizar la obra pasándole tinta negra en las líneas.")),
            ("ejemplo", "🖼️ Ejemplo de referencia", ejemplo(2, "Figura radial de cuatro puntas en tinta negra",
             "Figura radial simple de 4 puntas equidistantes desde el centro, integrando rectas, diagonales, arcos, curvas y círculos en tinta negra.")),
        ]),
        (3, "Fondo y figura", [("Contenido", "Fondo y figura"), ("Trabajo práctico", "Figura humana no realista inspirada en <em>Mujer en el espejo</em>, de Pablo Picasso"), ("Materiales", "Hoja blanca oficio, lápiz y tinta negra.")], [
            ("para-leer", "📖 Para leer",
             "<p>Si la línea se cierra sobre sí misma, actúa como <strong>perímetro</strong> (del griego <em>peri</em> = alrededor, y "
             "<em>metros</em> = medida: contorno de una figura) y se transforma en el contorno de una figura. La porción encerrada "
             "dentro de la línea es físicamente igual al resto del plano, pero desde el punto de vista psicológico resulta "
             "totalmente diferente.</p>\n<p>Mientras el área encerrada actúa como <strong>figura</strong> o forma, el resto del plano "
             "se convierte en <strong>fondo</strong> y parece continuar por debajo de ella. Se podría afirmar que todo objeto "
             "sensible existe contra un fondo; la figura tiene calidad de cosa, y el fondo, de sustancia; los límites nunca son "
             "comunes a ambos campos, sino que siempre se los percibe como pertenecientes a la figura.</p>\n" +
             apunte(("Relación figura-fondo", 28))),
            ("trabajo", "✏️ Trabajo práctico", tp("Hoja blanca oficio", "Tinta negra sobre fondo blanco",
             "realizar una ejercitación de <strong>fondo y figura</strong> —que ocupe gran parte de la hoja— con tinta negra, en "
             "donde la composición figurativa sobre fondo blanco exprese una obra de Pablo Picasso: figura humana no realista, "
             "inspirada en <em>Mujer en el espejo</em>.")),
            ("ejemplo", "🖼️ Ejemplo de referencia", ejemplo(3, "Figura humana no realista en tinta negra inspirada en Picasso",
             "Figura humana no realista con planos y contornos marcados en tinta negra sobre fondo blanco.")),
        ]),
        (4, "Monocromatismo y arte paleolítico", [("Contenido", "Monocromatismo y arte del Paleolítico"), ("Trabajo práctico", "Pintura monocromática con la temática y la técnica del Paleolítico Superior"), ("Materiales", "Hoja blanca oficio, témperas (un color base, blanco y negro) y pinceles.")], [
            ("para-leer", "📖 Para leer",
             "<p><strong>Monocromía</strong> viene del griego: <em>monos</em> = único y <em>croma</em> = color. En la pintura, el color "
             "es un elemento de fundamental importancia. Los colores surgen a partir de las ondas luminosas, que componen la luz "
             "incolora: al encontrarse con un cuerpo, las células de la retina del ojo humano pueden percibir alrededor de cien "
             "matices de luminosidad y varios miles de diferencias de colores.</p>\n"
             "<p>Los colores con los que pintamos no son haces de luz, sino <strong>pigmentos</strong>: sustancias de colores que "
             "pueden mezclarse para producir diferentes composiciones cromáticas. Para que una composición resulte "
             "<strong>monocromática</strong> se usan todas las relaciones que pueden obtenerse con un solo color, con mezclas que "
             "alteren su valor y saturación (blanco, negro y grises): el resultado es una <strong>armonía monocromática</strong>, "
             "donde un color único actúa como armonizador.</p>\n"
             "<p>Es el trabajo más indicado para iniciarse en las mezclas en la paleta, porque el único cuidado es la gradación de "
             "valores del color elegido.</p>\n" + apunte(("Paletas: acromática, monocromática y policromática", 26), ("Prehistoria", 33))),
            ("trabajo", "✏️ Trabajo práctico", tp("Hoja blanca oficio", "Pintura monocromática (un color, más blanco y negro)",
             "realizar un dibujo y pintura usando la temática y la técnica del hombre del <strong>Paleolítico Superior</strong> "
             "(pintura lineal, formas planas y motivos como animales o manos), aplicando una <strong>armonía monocromática</strong>: "
             "elegir un único color y mezclar sus gradaciones de valor utilizando blanco y negro.")),
            ("ejemplo", "🖼️ Ejemplo de referencia", ejemplo(4, "Manos y bisontes en tonos tierra al estilo paleolítico",
             "Escena de estética paleolítica con formas planas y lineales resuelta mediante distintos valores de un mismo tono tierra.")),
        ]),
    ]),
    ("Unidad 2 · Iniciación a la perspectiva geométrica", "Perspectiva geométrica",
     "<em>El primer acercamiento al dibujo técnico y espacial: cómo representar la profundidad en una hoja plana.</em> "
     "<strong>Dos trabajos prácticos de dos semanas cada uno.</strong> Se trazan primero con lápiz suave y se finalizan "
     "pasando tinta negra sobre las líneas definitivas. " + pdf(5, "Ver la unidad en el PDF del trimestre (págs. 5 a 7)") + ".", [
        (5, "Perspectiva central: el trazado", [("Trabajo práctico", "TP N.º 1: Perspectiva central (semanas 5 y 6)"), ("Temática", "El cuarto o dormitorio"), ("Materiales", MAT_PERSP)], [
            ("para-leer", "📖 Para leer",
             "<p>Cuatro conceptos clave antes de empezar:</p>\n<ul>\n"
             "<li><strong>Perspectiva:</strong> es un método de dibujo que permite representar objetos y espacios tridimensionales "
             "(con alto, ancho y profundidad) sobre una superficie plana como la hoja.</li>\n"
             "<li><strong>Línea de horizonte (LH):</strong> es una línea horizontal imaginaria que representa la altura de los ojos "
             "de quien mira. Todo lo que está por encima de la LH se ve desde abajo; todo lo que está por debajo se ve desde arriba.</li>\n"
             "<li><strong>Punto de fuga (PF):</strong> es un punto ubicado sobre la línea de horizonte donde parecen juntarse todas "
             "las líneas paralelas que se alejan hacia el fondo (como las vías de un tren).</li>\n"
             "<li><strong>Líneas auxiliares y líneas definitivas:</strong> las líneas que van hacia los puntos de fuga son líneas de "
             "construcción y deben hacerse muy suaves con lápiz. Al pasar a tinta negra, solo se remarcan las aristas visibles.</li>\n</ul>\n"
             "<p><strong>Perspectiva central:</strong> se utiliza un único punto de fuga sobre la LH. Las líneas de ancho quedan "
             "horizontales, las de altura quedan verticales y todas las líneas de profundidad fugan hacia ese único PF.</p>\n" +
             apunte(("Volumetrías y perspectiva central", 1))),
            ("trabajo", "✏️ Trabajo práctico · esta semana", "<p><strong>Consigna:</strong> realizar una ejercitación de "
             "<strong>perspectiva central</strong> —que ocupe gran parte de la hoja— con método, en lápiz y cuya temática sea el "
             "cuarto o dormitorio. Luego finalizar la obra pasándole tinta negra en las líneas de lápiz.</p>\n"
             "<p><strong>Esta semana:</strong> hacé primero un ensayo rápido en una hoja borrador para entender el recorrido de las "
             "líneas de fuga, y después empezá el trazado en la hoja oficio:</p>\n" + pasos([
                 "<strong>Horizonte y fuga:</strong> con la hoja oficio en posición horizontal, trazar suave la LH a mitad de altura y marcar el PF cerca del centro.",
                 "<strong>Pared del fondo:</strong> dibujar un rectángulo mediano alrededor del PF (con dos líneas horizontales y dos verticales).",
                 "<strong>Techo, piso y paredes laterales:</strong> unir las cuatro esquinas del rectángulo del fondo con el PF y prolongar esas líneas hasta los bordes de la hoja."])),
        ]),
        (6, "Perspectiva central: muebles y tinta", [("Trabajo práctico", "TP N.º 1: Perspectiva central (semanas 5 y 6)"), ("Temática", "El cuarto o dormitorio"), ("Materiales", MAT_PERSP)], [
            ("trabajo", "✏️ Trabajo práctico · esta semana",
             "<p>Continuamos el dormitorio de la <a href=\"#s5\">semana 5</a> (repasá ahí la teoría):</p>\n" +
             "<ol start=\"4\">\n<li><strong>Muebles simples:</strong> sobre el piso y hacia un costado, trazar la base y la altura de "
             "una cama usando líneas horizontales, verticales y fugadas al PF. En la pared opuesta, dibujar una ventana o un cuadro "
             "siguiendo las mismas líneas hacia el PF.</li>\n<li><strong>Terminación en tinta:</strong> verificar que ocupe gran "
             "parte de la hoja y repasar con tinta negra solo los contornos definitivos de la habitación y los muebles.</li>\n</ol>\n"
             "<p><strong>Para revisar:</strong> ¿las líneas de ancho son horizontales y las de altura verticales? ¿Todas las de "
             "profundidad van al mismo punto de fuga? ¿Quedaron suaves las líneas auxiliares?</p>\n"),
        ]),
        (7, "Perspectiva angular: el trazado", [("Trabajo práctico", "TP N.º 2: Perspectiva angular (semanas 7 y 8)"), ("Temática", "Seis cuerpos poliedros (prismas)"), ("Materiales", MAT_PERSP)], [
            ("para-leer", "📖 Para leer",
             "<p><strong>Perspectiva angular:</strong> el observador mira los cuerpos desde una esquina. Se utilizan dos puntos de "
             "fuga (PF1 y PF2) bien separados sobre la LH. Las alturas se trazan siempre con líneas verticales, mientras que los dos "
             "lados de cada cuerpo fugan uno hacia PF1 y el otro hacia PF2.</p>\n"
             "<p>Repasá los conceptos de línea de horizonte y punto de fuga en la <a href=\"#para-leer-s5\">semana 5</a>.</p>\n" +
             apunte(("Volumetrías y perspectiva", 1))),
            ("trabajo", "✏️ Trabajo práctico · esta semana", "<p><strong>Consigna:</strong> realizar una ejercitación de "
             "<strong>perspectiva angular</strong> —que ocupe gran parte de la hoja— con método, en lápiz y cuya temática sean "
             "cuerpos poliedros (prismas): tres diferentes por encima de la LH y otros tres por debajo de ella. Luego finalizar la "
             "obra pasándole tinta negra en las líneas de lápiz.</p>\n<p><strong>Esta semana:</strong> ensayo rápido en hoja "
             "borrador y, en la hoja oficio:</p>\n" + pasos([
                 "<strong>LH y dos puntos de fuga:</strong> trazar la LH horizontal en el centro de la hoja. Ubicar PF1 cerca del borde izquierdo y PF2 cerca del borde derecho.",
                 "<strong>Tres prismas por encima de la LH:</strong> distribuir tres líneas verticales de distinta altura por arriba de la LH. Unir sus extremos con PF1 y PF2, y cerrar los costados con dos verticales más. Como están arriba de la LH, se verá la cara inferior (base) de cada prisma."])),
        ]),
        (8, "Perspectiva angular: prismas y tinta", [("Trabajo práctico", "TP N.º 2: Perspectiva angular (semanas 7 y 8)"), ("Temática", "Seis cuerpos poliedros (prismas)"), ("Materiales", MAT_PERSP)], [
            ("trabajo", "✏️ Trabajo práctico · esta semana",
             "<p>Continuamos los prismas de la <a href=\"#s7\">semana 7</a>:</p>\n<ol start=\"3\">\n"
             "<li><strong>Tres prismas por debajo de la LH:</strong> repetir el procedimiento en la mitad inferior de la hoja variando "
             "anchos y alturas (por ejemplo: uno alto y delgado, uno ancho y bajo, y uno mediano). Al estar debajo de la LH, se verá "
             "la cara superior (tapa) de cada cuerpo.</li>\n<li><strong>Terminación en tinta:</strong> pasar tinta negra únicamente a "
             "las aristas visibles de los seis prismas, dejando limpias las caras principales.</li>\n</ol>\n"
             "<p><strong>Para revisar:</strong> ¿cada lado de los prismas fuga hacia el punto que le corresponde? ¿Los de arriba muestran "
             "la base y los de abajo la tapa? ¿Son seis prismas distintos?</p>\n"),
        ]),
    ]),
    ("Unidad 3 · Teoría del color: colores fríos y cálidos", "Teoría del color",
     "<em>La temperatura del color, su uso en obras de arte, una composición mixta y un boceto en perspectiva.</em> "
     "<strong>Dos clases por semana</strong>, de 60 a 75 minutos. <strong>Materiales:</strong> hojas blancas oficio, témperas, "
     "pinceles, lápiz, goma, regla y tinta negra. Usar témperas, no acuarela, y no aplicar agua al material pigmentario. " +
     pdf(8, "Ver la unidad en el PDF del trimestre (págs. 8 a 14)") + ".", [
        (9, "La temperatura del color", [("Objetivo", "Comprender qué sensaciones transmiten los colores cálidos y los fríos, y reconocerlos en imágenes y objetos."), ("Trabajos", "Ejercicio 1 (clase 1) y ejercicio 2 (clase 2)")], [
            ("para-leer", "📖 Teoría para leer y copiar",
             "<p>La <strong>temperatura del color</strong> es una reacción subjetiva que percibimos visualmente. Los colores pueden "
             "producir sensaciones relacionadas con el calor o con el frío.</p>\n"
             "<p><strong>Colores cálidos:</strong> se relacionan con el rojo, el naranja y el amarillo. Expresan alegría, actividad, "
             "movimiento, calor, diversión y acción. También pueden transmitir energía, expansión e iniciativa. Parecen acercarse y expandirse.</p>\n"
             "<p><strong>Colores fríos:</strong> se relacionan con el azul, el verde y el violeta. Producen sensaciones de serenidad, "
             "recogimiento, pasividad y frío. También pueden evocar lejanía y amplitud.</p>\n"
             "<p>Estas asociaciones se relacionan con fenómenos naturales —por ejemplo, rojo con fuego y azul con agua o hielo— y "
             "con reacciones emocionales. En general, los cálidos tienen mayor poder de atracción visual que los fríos.</p>\n" +
             apunte(("Temperatura del color", 27), ("Círculo cromático", 24))),
            ("trabajo", "✏️ Trabajos de la semana",
             "<h4>Clase 1 · Ejercicio 1: clasificar colores</h4>\n<p><strong>Consigna:</strong> dividir una hoja en dos partes. Titular "
             "una «Colores cálidos» y la otra «Colores fríos». Dibujar cinco elementos en cada lado y pintarlos con la familia de "
             "colores correspondiente.</p>\n" + pasos(["Trazar una línea vertical.", "Escribir los títulos.", "Elegir cinco elementos para cada lado.", "Dibujarlos con lápiz.", "Pintarlos con témperas."]) +
             "<p><em>Ejemplo: en cálidos, un sol, una fogata, una naranja, una flor roja y hojas de otoño; en fríos, un cubo de "
             "hielo, el mar, una luna, montañas y un lago. Se pueden elegir otros objetos que representen esas sensaciones.</em></p>\n"
             "<h4>Clase 2 · Ejercicio 2: una imagen, dos temperaturas</h4>\n<p><strong>Consigna:</strong> dibujar un paisaje sencillo y "
             "dividirlo en dos partes. Pintar una mitad con colores cálidos y la otra con colores fríos.</p>\n" +
             pasos(["Dibujar una casa, árboles, montañas y cielo.", "Dividir la hoja en dos zonas.", "Pintar una zona con rojos, naranjas y amarillos.", "Pintar la otra con azules, verdes y violetas.", "Comparar qué sensación transmite cada mitad."]) +
             "<p><em>Ejemplo: el mismo paisaje puede parecer un atardecer activo y caluroso en la mitad cálida, y un lugar tranquilo "
             "y fresco en la mitad fría.</em></p>\n"),
            ("comprobar", "❓ Para comprobar", "<ol>\n<li>¿Qué es la temperatura del color?</li>\n<li>¿Qué colores consideramos cálidos?</li>\n"
             "<li>¿Qué sensaciones producen los fríos?</li>\n<li>¿Por qué los cálidos suelen atraer más la mirada?</li>\n</ol>\n"),
        ]),
        (10, "El color en obras de arte", [("Objetivo", "Aplicar una familia de colores en la reproducción o ejercitación de una obra, observando sus formas y su composición."), ("Trabajos", "Ejercicio 3: Frida Kahlo (cálidos) · Ejercicio 4: Antonio Berni (fríos)")], [
            ("trabajo", "✏️ Trabajos de la semana",
             "<h4>Clase 1 · Ejercicio 3: colores cálidos en un autorretrato</h4>\n<p><strong>Artista:</strong> Frida Kahlo. "
             "<strong>Obra:</strong> <em>Autorretrato</em>.</p>\n<p><strong>Consigna:</strong> realizar una ejercitación aplicando los "
             "<strong>colores cálidos</strong>, que ocupe gran parte de la hoja, en la obra pictórica de la pintora Frida Kahlo "
             "<em>Autorretrato</em>.</p>\n" + pasos(["Observar la obra y reconocer el rostro, el cabello, la ropa y el fondo.", "Realizar un dibujo de la composición.", "Elegir rojos, naranjas y amarillos.", "Aplicarlos en distintas zonas de la imagen.", "Procurar que la pintura ocupe gran parte de la hoja."]) +
             "<p><em>Ejemplo: reproducir de manera sencilla el rostro y los elementos principales; usar naranja y amarillo en el "
             "fondo, rojo en algunas zonas de la ropa o los detalles. Lo importante es que predominen los cálidos.</em></p>\n"
             "<h4>Clase 2 · Ejercicio 4: colores fríos en «Manifestación»</h4>\n<p><strong>Artista:</strong> Antonio Berni. "
             "<strong>Obra:</strong> <em>Manifestación</em>.</p>\n<p><strong>Consigna:</strong> realizar una ejercitación aplicando los "
             "<strong>colores fríos</strong>, que ocupe gran parte de la hoja, en la obra pictórica del pintor Antonio Berni "
             "<em>Manifestación</em>.</p>\n" + pasos(["Observar la obra y reconocer las figuras, los rostros y el fondo.", "Realizar un dibujo de la composición.", "Seleccionar azules, verdes y violetas.", "Aplicarlos en la composición.", "Cubrir gran parte de la hoja con esos colores."]) +
             "<p><em>Ejemplo: representar de manera simplificada varios rostros y figuras juntos; pintar algunas zonas con azul, "
             "otras con violeta y el fondo con verdes y azules. La condición principal es que predominen los fríos.</em></p>\n"
             "<p>Para ver las obras, buscalas en internet: "
             "<a href=\"https://www.google.com/search?tbm=isch&amp;q=Frida%20Kahlo%20autorretrato\" target=\"_blank\" rel=\"noopener\">Frida Kahlo, <em>Autorretrato</em></a> · "
             "<a href=\"https://www.google.com/search?tbm=isch&amp;q=Antonio%20Berni%20Manifestaci%C3%B3n%201934\" target=\"_blank\" rel=\"noopener\">Antonio Berni, <em>Manifestación</em></a>.</p>\n"),
            ("comprobar", "❓ Para comprobar", "<ol>\n<li>¿Qué artista corresponde a la actividad de colores cálidos?</li>\n"
             "<li>¿Qué obra se trabaja con colores fríos?</li>\n<li>¿Qué familia de colores debe predominar en cada trabajo?</li>\n</ol>\n"),
        ]),
        (11, "Composición cromática mixta", [("Objetivo", "Organizar una composición combinando colores cálidos y fríos según la ubicación indicada en la consigna."), ("Trabajo", "Ejercicio 5: composición basada en <em>Estructura en gris y rojo</em>, de Gunther Gerzso (clases 1 y 2)")], [
            ("para-leer", "📖 Teoría para leer y copiar",
             "<p>Una <strong>composición cromática mixta</strong> combina colores cálidos y fríos dentro de una misma imagen. Un color "
             "cálido puede parecer más cercano, pesado y atrayente cuando se coloca junto a uno frío. A su vez, el color frío refuerza "
             "características opuestas, como la sensación de lejanía o serenidad.</p>\n"),
            ("trabajo", "✏️ Trabajo de la semana",
             "<p><strong>Artista:</strong> Gunther Gerzso. <strong>Obra:</strong> <em>Estructura en gris y rojo</em>.</p>\n"
             "<p><strong>Consigna:</strong> realizar una composición pictórica cromática mixta (cálidos + fríos). En los triángulos "
             "<strong>superior e inferior</strong> se pintará con colores <strong>cálidos</strong>, y en los triángulos "
             "<strong>laterales</strong>, con colores <strong>fríos</strong>.</p>\n" +
             pasos(["En una hoja blanca oficio, dibujar un rectángulo.", "Trazar las dos diagonales de esquina a esquina para formar cuatro triángulos.", "Pintar el triángulo superior con cálidos.", "Pintar el inferior también con cálidos.", "Pintar los dos laterales con fríos.", "Revisar que cada zona respete la consigna."]) +
             "<p><em>Ejemplo: triángulo superior, amarillo y naranja; inferior, rojo y amarillo; izquierdo, azul y violeta; derecho, "
             "verde y azul. Son combinaciones posibles, no colores obligatorios.</em></p>\n"),
            ("comprobar", "❓ Para comprobar", "<ol>\n<li>¿Qué significa composición cromática mixta?</li>\n<li>¿Qué zonas llevan colores cálidos?</li>\n"
             "<li>¿Qué zonas llevan colores fríos?</li>\n<li>¿Qué efecto puede producir la cercanía entre un color cálido y uno frío?</li>\n</ol>\n"),
        ]),
        (12, "Boceto en perspectiva central", [("Objetivo", "Realizar un boceto de un ambiente interior y representar objetos a distintas profundidades mediante perspectiva central básica."), ("Trabajo", "Ejercicio 6: boceto de un ambiente interior, a mano alzada y en tinta negra")], [
            ("para-leer", "📖 Teoría para leer y copiar",
             "<p>La <strong>perspectiva central</strong> es un recurso de representación que permite sugerir profundidad en una "
             "superficie plana. En este ejercicio se organiza el espacio interior de un ambiente y se usan líneas que se dirigen hacia "
             "un <strong>punto de fuga</strong>.</p>\n<p>Elementos que pide identificar la consigna: <strong>línea de horizonte</strong>, "
             "<strong>línea de tierra</strong> y <strong>líneas de profundidad</strong>. Para organizar el dibujo se marca también un "
             "punto de fuga, hacia el que se dirigen las líneas de profundidad. Repasá la <a href=\"#para-leer-s5\">semana 5</a>.</p>\n"),
            ("trabajo", "✏️ Trabajo de la semana",
             "<p><strong>Consigna:</strong> realizar un boceto a mano alzada, en tinta negra, cuya temática compositiva sea el interior "
             "de un ambiente con objetos dispersos en diferentes profundidades. Utilizar una perspectiva central básica, indicando "
             "línea de horizonte, de tierra, de profundidad, etc.</p>\n" +
             pasos(["Dibujar suavemente el espacio de una habitación.", "Marcar la línea de horizonte.", "Elegir un punto de fuga sobre esa línea.", "Trazar líneas de profundidad que se dirijan al punto de fuga.", "Agregar objetos en distintas posiciones: por ejemplo, una cama, una mesa, una silla, una ventana o una lámpara.", "Revisar la sensación de profundidad.", "Repasar el boceto con tinta negra."]) +
             "<p><em>Ejemplo: el interior de un dormitorio, con la cama en primer plano, un escritorio a media distancia y una ventana "
             "en la pared del fondo.</em></p>\n"),
            ("cierre", "✅ Cierre del trimestre",
             "<p>Revisá que estén hechos los cuatro trabajos prácticos obligatorios de la unidad: (1) Frida Kahlo con colores cálidos; "
             "(2) Antonio Berni con colores fríos; (3) composición mixta basada en Gunther Gerzso, con cálidos arriba y abajo y fríos a "
             "los lados; (4) boceto de interior con perspectiva central y tinta negra.</p>\n"
             "<h4>Preguntas para una evaluación oral o escrita</h4>\n<ol>\n<li>¿Qué es la temperatura del color?</li>\n"
             "<li>¿Qué sensaciones transmiten los colores cálidos?</li>\n<li>¿Qué sensaciones transmiten los colores fríos?</li>\n"
             "<li>¿Qué relación hay entre los colores cálidos y el poder de atracción visual?</li>\n<li>¿Qué obra se trabajó con colores cálidos?</li>\n"
             "<li>¿Qué obra se trabajó con colores fríos?</li>\n<li>¿Cómo se distribuyen los colores en la composición mixta?</li>\n"
             "<li>¿Qué es la perspectiva central?</li>\n<li>¿Qué función cumple el punto de fuga?</li>\n"
             "<li>¿Qué elementos deben aparecer en el boceto del ambiente interior?</li>\n</ol>\n"),
        ]),
    ]),
]
cuerpo, nav = "", ""
for k, (h1, corto, bq, sems) in enumerate(ARTE, 1):
    cont = "".join(semana(n, t, filas, secs) for n, t, filas, secs in sems)
    cuerpo += unidad(f"u{k}", f"u{k}", h1, bq, cont)
    nav += nav_unidad(f"u{k}", corto, [(n, t) for n, t, *_ in sems])

trim = ART / "Arte_plastica_primer_trimestre.pdf"
apu = ART / "Apunte_teoria_Arte_plastica.pdf"
mapa = tabla(["Semana", "Unidad", "Trabajo"], [(f'<a href="#s{n}">{n}</a>', e(ARTE[k][1]), e(t)) for k in range(3) for n, t, *_ in ARTE[k][3]])
intro = f"""<section id="intro" class="level2">
<h2>Bienvenidos a Arte</h2>
<p>En este primer trimestre vamos a <strong>mirar, dibujar y crear</strong>: aprender cómo se equilibra una composición
con la simetría, cómo una figura se destaca sobre un fondo, cómo se representa la profundidad con la perspectiva y qué
sensaciones transmiten los colores. Cada semana tiene un trabajo práctico.</p>
<section id="cómo-está-organizada-cada-semana" class="level3">
<h3>Cómo trabajamos</h3>
<ul>
<li>Todos los trabajos prácticos se hacen en <strong>hoja blanca tamaño oficio</strong>.</li>
<li>Se trazan primero <strong>suave, con lápiz</strong>, y se terminan <strong>pasando tinta negra</strong> por las líneas definitivas
(salvo los trabajos de color, que se pintan con témperas).</li>
<li>Cada semana tiene la <strong>teoría para leer</strong> (y copiar en la carpeta), la <strong>consigna</strong> del trabajo
práctico, los pasos para hacerlo y, a veces, un <strong>ejemplo de referencia</strong>. Los ejemplos sirven para entender la
consigna: no hay que copiarlos.</li>
<li>Las palabras «que ocupe gran parte de la hoja» están en casi todas las consignas: los trabajos tienen que aprovechar
el espacio.</li>
</ul>
</section>
<section id="mapa-del-año" class="level3">
<h3>Mapa del trimestre</h3>
{mapa}</section>
<section id="notas-bibliográficas" class="level3">
<h3>Notas bibliográficas</h3>
<ul>
<li><strong>Planificación del trimestre</strong> · Las consignas, la teoría y los ejemplos de esta plataforma son los del PDF
del primer trimestre, que se puede descargar abajo.</li>
<li><strong>Apunte de teoría</strong> · Incluye un apartado de volumetrías y perspectiva, y el <em>Cuadernillo de Educación
Plástica</em> de la Prof. Liliana González Ríos (recopilación teórica, 2013): punto, línea, plano, forma, textura, color,
composición e historia del arte. En cada semana se indica qué páginas leer.</li>
</ul>
</section>
{descargas("Acá están la planificación del trimestre y el apunte de teoría.", [
    (TRIM, "Trimestre", "Arte plástica · Primer trimestre", "Teoría, consignas y ejemplos de las 12 semanas · PDF", trim.stat().st_size),
    (APU, "Apunte", "Apunte de teoría de Arte plástica", "Elementos del lenguaje visual, color, composición e historia del arte · PDF", apu.stat().st_size)])}</section>
"""
pagina("Arte1_Plataforma.html", "Arte 1 · Mirar, dibujar y crear", "🎨", "Arte 1", "Arte plástica · 1.er trimestre",
       [("#d9642b", "#fdeee6"), ("#2f6fd6", "#e7effd"), ("#d23f7a", "#fdeaf2"), ("#6a4bc4", "#efeafc"), ("#139a8c", "#e3f6f3")],
       "Bienvenidos a Arte",
       {"deco": "🎨✏️🖌️", "chip": "1.º año · NES · CABA", "h1": "Mirar, dibujar y crear",
        "p": "Simetría, fondo y figura, perspectiva y color: un trimestre de trabajos prácticos para aprender a componer una obra.",
        "stats": [("unidades", 3), ("semanas", 12), ("trabajos", 12)]},
       intro, cuerpo, nav)
