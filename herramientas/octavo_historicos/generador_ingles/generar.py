"""Genera Ingles1_Plataforma.html a partir de la planificación anual de Inglés (datos cargados abajo)."""
import html
from pathlib import Path

REPO = Path(r"C:\wks_homeschool\educacionhogar\planificaciones")
BIB = REPO / "bibliografia" / "ingles"
BASE = "bibliografia/ingles/"
e = lambda s: html.escape(s, quote=True)


def tam(b):
    return f"{b / 1048576:.1f} MB".replace(".", ",") if b >= 1048576 else f"{round(b / 1024)} KB"


H = (REPO / "Historia1_Plataforma.html").read_text(encoding="utf-8")
CSS = H[H.index("<style>"):H.index("</style>") + len("</style>")]
JS = H[H.rindex("<script>"):H.rindex("</script>") + len("</script>")]
CAB = H[:H.index("<style>")]
ARRIBA = H[H.index('<a class="arriba"'):H.index("<script>", H.index('<a class="arriba"'))]
PALETA_H = CSS[CSS.index("  --u1:"):CSS.index("  --acc:")]

OTP = ("On_the_Pulse_Starter_SB_WB.pdf", "On the Pulse Starter (Macmillan)", "Student's Book + Workbook")
ISU = ("iSucceed_in_English_2_Workbook.pdf", "iSucceed in English 2 (Pearson)", "Workbook")

# (n, título, contenido, libro, [(id, título)], canción (url, título, es_búsqueda) o None, tarea, diagnóstico)
S = [
    (1, "Hello!", "Saludos, números, alfabeto (dar el mail deletreando), colores y días.", '"Hello!" SB 4-7',
     [("I_tRSrPru94", "How to introduce yourself (BBC)"), ("bGetqbqDVaA", "Big Numbers Song")],
     ("nwxTFO49Bwg", "Hello, Goodbye", False), "Deletrear su nombre y un mail inventado.", None),
    (2, "Personal information", "Información personal (nombre, edad, nacionalidad, ciudad), países, continentes y nacionalidades; <em>to be</em> afirmativo y negativo.", "U1 SB 8-11 · WB 84-86",
     [("mKxKVi0N6yc", "Verb to be: am, is, are"), ("6Co-P43_N-U", "Countries and nationalities")],
     None, "Ficha personal en inglés. Continentes: ficha propia.", None),
    (3, "Questions and possessives", "<em>To be</em> interrogativo; preguntas con <em>What, Who, Where, Where… from?, How old?</em>; adjetivos posesivos; adjetivos <em>small, big, nice, modern, old</em>.", "U1 SB 12-15 · U2 SB 20-23 (posesivos) · WB 86-88",
     [("Dr8GIp94GgA", "Subject pronouns"), ("rF070hPFbas", "Possessive adjectives")],
     None, "Entrevista a un compañero con las 5 preguntas.", None),
    (4, "People from other countries", "Lecturas: personas de otros países que se presentan.", 'U1 SB 16-19 ("An online profile", proyecto Trivia Quiz) · WB 88-89',
     [("RLs9lIy5WT0", "Nice to meet you (A1)")],
     None, "<strong>Final task:</strong> un e-mail a un amigo imaginario de otro país con su información personal.", 1),
    (5, "Have got", "<em>Have got / has got</em> afirmativo, negativo e interrogativo; reciclar <em>to be</em>.", "U2 SB 24-27 · WB 92-93",
     [("t9MwMrawF_M", "Have got / Has got")], None, "Lista: qué tiene y qué no tiene.", None),
    (6, "My things", "«Mis cosas» (<em>watch, trainers, cell phone, jacket…</em>); sustantivos en singular y plural.", 'U4 SB 46-49 (tecnología) · "Hello!" SB 6 (útiles) · plurales: ficha propia',
     [("wFwosor2gsE", "Clothes in English"), ("2ZrY25gl8Kw", "Classroom objects")],
     None, "Inventario de su mochila y su cuarto, en plural.", None),
    (7, "Describing things", "Adjetivos para cosas (<em>expensive, cheap, new, old, fast, slow…</em>), adjetivo + sustantivo, colores, <em>and</em> y <em>but</em>.", 'U2 SB 24-25 (adjetivos) · "Hello!" SB 5 (orden adjetivo + sustantivo)',
     [("sEDy0wGaXJY", "Adjectives for kids")],
     ("zIYOJ_hSs0o", "You've Got a Friend in Me", False), "Describir 5 objetos con <em>and / but</em>.", None),
    (8, "An online catalogue", "Reading: un catálogo online y el vocabulario web (<em>home, favorites, image, print</em>).", "Ficha propia (catálogo) · U2 SB 30-31 Progress Check",
     [], None, "<strong>Final task:</strong> escribir sobre su objeto favorito.", 2),
    (9, "My family", "La familia; reciclar <em>have got</em> y <em>to be</em>; <em>who / where / what</em>.", 'U2 SB 20-23 y 28-29 ("A description of a family") · WB 90-91, 94',
     [("uqNzV213Wc8", "Members of the family"), ("v9EU41cuhHY", "How to describe your family (BBC)")],
     None, 'Proyecto «Family tree riddle» (U2 SB 30-31).', None),
    (10, "My house", "<em>There is / there are</em> afirmativo y negativo; ambientes de la casa.", "U5 SB 58-61 · WB 108-110 · ambientes: ficha propia",
     [("j3llK722RVQ", "There is / there are (Mr Pea)"), ("uGw2aFLry0s", "House vocabulary")],
     None, "Plano de su casa con los nombres en inglés.", None),
    (11, "Where is it?", "<em>There is / are</em> interrogativo; preposiciones <em>in, on, under</em>; cosas de la casa; <em>because</em>.", "U5 SB 62-63 · preposiciones y muebles: ficha propia",
     [("vLo9sD49CXo", "Where is my dinosaur? (preposiciones)"), ("eUPOGjAEwqg", "There is / There are")],
     ("https://www.youtube.com/results?search_query=Nick+Jonas+Who+I+Am+lyrics", "Who I Am (Nick Jonas)", True),
     "Juego: esconder un objeto y adivinar dónde está.", None),
    (12, "Small homes in Tokyo", "Reading: casas compactas en Tokio.", "Ficha propia (lectura)",
     [("aOSJZbHoiY8", "Rooms of the house")], None,
     "<strong>Final task:</strong> describir su habitación favorita y lo que hay en ella.", 3),
    (13, "Free time", "Actividades de tiempo libre; <em>I like / I don't like</em>; presente simple afirmativo y negativo.", "U4 SB 46-47 · U3 SB 36-37 · WB 98, 102",
     [("2p32l220EtU", "Free time activities"), ("wUF33157hYI", "Likes and dislikes (BBC)")],
     None, "Encuesta: qué les gusta hacer a 5 personas.", None),
    (14, "Food and drinks", "Comidas y bebidas; expresar gustos y preferencias.", "Ficha propia (el libro no trae comidas)",
     [("yezpvLy6eRM", "Food and drinks")], None, "Su menú ideal: lo que le gusta y lo que no.", None),
    (15, "Invitations", "Invitar, aceptar y rechazar (<em>Would you like…? / I'd love to / I'm sorry, I can't / Let's…</em>); pedir permiso (<em>Can I…?</em>).", 'U4 SB 52-53 ("Inviting someone out") · WB 106',
     [("_T-QqInTVAw", "Would you like…?"), ("jkNt2LT2s-o", "Usos de can (permiso)")],
     ("IcfIjfq_3Tk", "I Want to Hold Your Hand", False), "Diálogos cortos en pareja.", None),
    (16, "Help, thanks and sorry", "Pedir y ofrecer ayuda, agradecer, disculparse.", "Ficha propia · U4 SB 56-57 (Memory game)",
     [], None, "<strong>Final task:</strong> representar una invitación completa (invitar, aceptar o rechazar, agradecer).", 4),
    (17, "My day", "Rutinas (<em>get up, have breakfast, get dressed…</em>); días de la semana; la hora.", "U3 SB 34-35 · WB 96-97",
     [("qD1pnquN_DM", "My Day: daily routine"), ("4jn2-Jv7DoE", "How to tell the time (British Council)")],
     None, "Reloj de su día con las horas.", None),
    (18, "He, she, it", "Presente simple con todas las personas (<em>he, she, it</em> con -s); preposiciones de tiempo (<em>on Sundays, at 7.00</em>).", 'U4 SB 48-51 · U3 SB 40 ("at, in, from… to…") · WB 102-104',
     [("o8xOJPKfraU", "Presente simple: s, es, ies")], None, "La rutina de un familiar en tercera persona.", None),
    (19, "Questions about routines", "Presente simple interrogativo, todas las personas.", 'U3 SB 36-39 ("Online interviews") · U4 SB 50-51 · WB 98-100',
     [("nvVdIJ0las0", "Simple Present (Ellii)")], ("QSwDEL2sssU", "Island in the Sun", False),
     'Reading: «What does a teen volunteer do?» (ficha propia).', None),
    (20, "A typical school day", "Integración de la unidad.", 'U3 SB 40-45 ("A typical school day", Consolidation A)',
     [("wtTAdfyejH0", "Present simple (Mr Pea)")], None,
     "<strong>Final task:</strong> su rutina diaria de lunes a viernes.", 5),
    (21, "One world", "<em>0 Introduction + 1 One world.</em> Repaso: alfabeto, números, <em>have got</em>, la hora, países y nacionalidades, <em>to be</em>, posesivos.", "Workbook págs. 4-15",
     [("6Co-P43_N-U", "Countries and nationalities")], None,
     "Texto sobre una ciudad de Argentina (p. 14) y Review Unit 1 (p. 15).", None),
    (22, "Home", "<em>2 Home.</em> Casa y muebles, <em>there is / there are</em>, preposiciones de lugar (<em>next to, behind, between, opposite…</em>).", "Workbook págs. 16-19",
     [("aOSJZbHoiY8", "Rooms of the house"), ("DHb4-CCif7U", "Prepositions: on, in, under, by")],
     None, "Ubicar los muebles de su cuarto con preposiciones.", None),
    (23, "John Lennon's house", "<em>2 Home.</em> <em>There is / are</em> en preguntas, preguntar dónde está algo; la casa de John Lennon.", "Workbook págs. 19-23",
     [("uGw2aFLry0s", "House vocabulary")], None, "Describir su casa (p. 22) y Review Unit 2 (p. 23).", None),
    (24, "Habits", "<em>3 Habits.</em> Rutinas, presente simple y su ortografía, adverbios de frecuencia, preposiciones de tiempo, rutinas escolares.", "Workbook págs. 24-31",
     [("eUXkj6j6Ezw", "Wake Up! Daily routines"), ("WC2tzXPIWMs", "Adverbios de frecuencia")],
     None, "Su mañana antes de la escuela (p. 30) y Review Unit 3 (p. 31).", None),
    (25, "Our food", "<em>4 Our food.</em> Comidas y bebidas, presente simple negativo e interrogativo, <em>how often</em>, preguntar por hábitos.", "Workbook págs. 32-39",
     [("yezpvLy6eRM", "Food and drinks"), ("A_AJrtGtC3Y", "Drinks")],
     None, "Un plato típico argentino (p. 38) y Review Unit 4 (p. 39).", 6),
    (26, "Sport", "<em>5 Sport.</em> Deportes con <em>play / go / do</em>, <em>can</em> para habilidad y permiso, adverbios de modo, <em>love / like / can't stand / hate</em>, pronombres objeto.", "Workbook págs. 40-43",
     [("1vUTq-Pd4Vs", "Talking about ability (BBC)"), ("wUF33157hYI", "Likes and dislikes (BBC)")],
     None, "Lo que le gusta y lo que no soporta.", None),
    (27, "Opinions and clothes", "<em>5 Sport.</em> Pedir y dar opiniones; hobbies poco comunes. <em>6 Our clothes:</em> ropa y precios.", "Workbook págs. 44-49",
     [("wFwosor2gsE", "Clothes in English")], None, "Describir a un amigo o familiar (p. 46) y Review Unit 5 (p. 47).", None),
    (28, "What are you wearing?", "<em>6 Our clothes.</em> Presente continuo (afirmativo, negativo, preguntas), comprar ropa, uniformes escolares.", "Workbook págs. 50-55",
     [("lGkxRXamy7Y", "Present continuous (Mr Pea)"), ("2mnL9jPVzsk", "Shopping for clothes (BBC)")],
     None, "Qué tiene puesto y qué está haciendo cada uno a las 7 p. m. (p. 54) y Review Unit 6 (p. 55).", None),
    (29, "Music", "<em>7 Music.</em> Géneros musicales y emociones, pasado de <em>to be</em> (<em>was / were</em>), <em>there was / there were</em>, hablar de emociones.", "Workbook págs. 56-63",
     [("vusHILTxiGk", "Types of music"), ("fsFPgAhDo4I", "Was / Were")],
     None, "Un recital o festival que vio (p. 62) y Review Unit 7 (p. 63).", None),
    (30, "Weather and holidays", "<em>8 Weather.</em> El clima y la temperatura, pasado simple regular e irregular, hablar de las vacaciones.", "Workbook págs. 64-71",
     [("KBL5aXSJTlE", "How's the weather?"), ("aPgtdZ_urZk", "Past simple irregular verbs (British Council)"), ("N2StxicQois", "Talking about holidays (BBC)")],
     None, "Biografía corta de un personaje (p. 70) y Review Unit 8 (p. 71). Extra: «Fun time» (pp. 72-75), «Sustainable Development Goals» (pp. 76-77) y la lista de verbos irregulares (p. 80).", 7),
]
DIAG = {1: (4, "Unidad 1 «Hello»: <em>to be</em> en todas sus formas, posesivos, países y nacionalidades, preguntas con Wh-, números."),
        2: (8, "Unidad 2 «My Things»: <em>have got</em>, plurales, adjetivos para objetos, <em>and / but</em>, colores."),
        3: (12, "Unidad 3 «Family and Home»: familia, <em>there is / there are</em>, <em>in / on / under</em>, ambientes y cosas de la casa."),
        4: (16, "Unidad 4 «Fun Time»: <em>like / don't like</em>, presente simple afirmativo y negativo, comidas, invitar y pedir permiso."),
        5: (20, "Unidad 5 «Everyday Life»: rutinas, la hora, preposiciones de tiempo, presente simple completo."),
        6: (25, "iSucceed 1-4: repaso del programa, más comidas y hábitos."),
        7: (30, "Final: presente continuo, <em>was / were</em>, pasado simple, clima, ropa.")}
UNIDADES = [("u1", "u1", "Unidad 1 · Hello", "Hello", range(1, 5), "Presentarse, saludar, deletrear, decir la edad y la nacionalidad, y hacer preguntas sobre otros."),
            ("u2", "u2", "Unidad 2 · My Things", "My Things", range(5, 9), "Hablar de lo que tenemos y describir objetos."),
            ("u3", "u3", "Unidad 3 · Family and Home", "Family and Home", range(9, 13), "Presentar a la familia y describir la casa: qué hay y dónde está."),
            ("u4", "u4", "Unidad 4 · Fun Time", "Fun Time", range(13, 17), "Hablar de gustos, comidas y tiempo libre; invitar, aceptar, rechazar y pedir permiso."),
            ("u5", "u5", "Unidad 5 · Everyday Life", "Everyday Life", range(17, 21), "Contar la rutina, decir la hora y usar el presente simple con todas las personas."),
            ("u6", "u1", "Repaso y ampliación · iSucceed in English 2", "iSucceed 2", range(21, 31), "Con el programa terminado, el Workbook de iSucceed repasa lo visto y suma ropa, presente continuo, pasado y clima. Las respuestas de los repasos están en sus páginas 78-79.")]


def li(href, etiqueta, texto, peq, descargar=False):
    attr = "download" if descargar else 'target="_blank" rel="noopener"'
    return f'<li><a href="{href}" {attr}><b>{etiqueta}</b> · {texto}<small>{peq}</small></a></li>\n'


def video(vid, titulo, peq="YouTube"):
    u = f"https://www.youtube.com/watch?v={vid}"
    return (f'<p><a class="video" href="{u}" target="_blank" rel="noopener"><span class="vthumb" '
            f'style="background-image:url(https://img.youtube.com/vi/{vid}/mqdefault.jpg)"><b>▶</b></span>'
            f'<span class="vtxt" data-url="{u}"><small>{peq}</small>{e(titulo)}</span></a></p>\n')


def seccion(id_, titulo, cuerpo):
    return f'<section id="{id_}" class="level3">\n<h3>{titulo}</h3>\n{cuerpo}</section>\n'


def semana(w):
    n, tit, cont, libro, vids, cancion, tarea, diag = w
    libro_pdf = OTP if n <= 20 else ISU
    f = BIB / libro_pdf[0]
    filas = [("Contenido", cont), ("Libro", e(libro)), ("Tarea", tarea + (f" Al terminar la semana: Diagnóstico {diag}." if diag else ""))]
    tabla = "<table>\n<tbody>\n" + "".join(
        f'<tr class="{"odd" if k % 2 == 0 else "even"}">\n<td><strong>{a}</strong></td>\n<td>{b}</td>\n</tr>\n' for k, (a, b) in enumerate(filas)) + "</tbody>\n</table>\n"
    out = f'<section id="s{n}" class="level2">\n<h2>Week {n} · {e(tit)}</h2>\n{tabla}'
    out += seccion(f"para-trabajar-s{n}", "📖 Para trabajar",
                   f"<p>{cont}</p>\n<p><strong>Páginas:</strong> {e(libro)}.</p>\n" +
                   ("<p><em>«Ficha propia»: este tema no está en el libro y se trabaja con una ficha aparte.</em></p>\n" if "ficha propia" in libro.lower() or "ficha propia" in tarea.lower() else "") +
                   '<ul class="descargas">\n' + li(BASE + libro_pdf[0], "Libro", libro_pdf[1], f"{libro_pdf[2]} · PDF · {tam(f.stat().st_size)}") + "</ul>\n")
    if vids:
        out += seccion(f"videos-s{n}", "🎬 Videos" if len(vids) > 1 else "🎬 Video", "".join(video(v, t) for v, t in vids) +
                       "<p><em>Mirá cada video dos veces: la primera para entender la idea; la segunda, repitiendo en voz alta las palabras nuevas.</em></p>\n")
    if cancion:
        url, t, busq = cancion
        cuerpo = (f'<p>🔎 <a href="{e(url)}" target="_blank" rel="noopener">Buscar en YouTube: <strong>{e(t)}</strong></a><br>'
                  "<em>Es una búsqueda: elegí un video con la letra, y conviene que un adulto lo mire antes.</em></p>\n") if busq else video(url, t, "Canción")
        out += seccion(f"cancion-s{n}", "🎵 Song of the week", cuerpo + "<p>Escuchala con la letra, buscá las palabras que ya conocés y cantala.</p>\n")
    out += seccion(f"tarea-s{n}", "✏️ Producción / tarea", f"<p>{tarea}</p>\n")
    out += "</section>\n"
    if diag:
        sem, evalua = DIAG[diag]
        out += (f'<section id="p{diag}" class="level2 prueba">\n<h2 class="prueba">📝 Diagnóstico {diag} · Week {sem}</h2>\n'
                f"<p><strong>Evalúa:</strong> {evalua}</p>\n<p>Es una evaluación corta para hacer al terminar la semana. "
                "La prepara el docente o el adulto que acompaña, con los temas de arriba.</p>\n</section>\n")
    return out


cuerpo, nav = "", ""
SM = {w[0]: w for w in S}
for uid, color, h1, corto, rng, bq in UNIDADES:
    cuerpo += (f'<section id="{uid}" class="level1 unidad" data-color="{color}">\n<h1 class="unidad" data-color="{color}">{e(h1)}</h1>\n'
               f"<blockquote>\n<p><em>{e(bq)}</em> <strong>Semanas {rng[0]} a {rng[-1]}.</strong></p>\n</blockquote>\n")
    nav += f'<a class="nav-u" href="#{uid}"><b>{uid.upper()}</b> {e(corto)}</a>\n'
    for n in rng:
        cuerpo += semana(SM[n])
        nav += f'<a class="nav-s" href="#s{n}"><i>{n}</i>{e(SM[n][1])}</a>\n'
        if SM[n][7]:
            nav += f'<a class="nav-s nav-x" href="#p{SM[n][7]}">📝 Diagnóstico {SM[n][7]}</a>\n'
    cuerpo += "</section>\n"

mapa = "".join(f'<tr class="{"odd" if k % 2 == 0 else "even"}">\n<td><a href="#s{w[0]}">{w[0]}</a></td>\n<td>{e(w[1])}</td>\n<td>{w[2]}</td>\n</tr>\n'
               for k, w in enumerate(S))
DESC = [("Planificacion_anual_Ingles_8.pdf", "Planificación", "Planificación anual de Inglés 8.° grado", "Las 30 semanas con los enlaces a los videos"),
        (OTP[0], "Libro", OTP[1], "Student's Book y Workbook, semanas 1 a 20"),
        (ISU[0], "Workbook", ISU[1], "Semanas 21 a 30")]
desc_li = "".join(li(BASE + f, et, t, f"{d} · PDF · {tam((BIB / f).stat().st_size)}", descargar=True) for f, et, t, d in DESC)
total = sum((BIB / f).stat().st_size for f, *_ in DESC)
n_vid = sum(len(w[4]) for w in S)
intro = f"""<section id="intro" class="level2">
<h2>Welcome to English!</h2>
<p>En estas <strong>30 semanas</strong> vamos a aprender a presentarnos, hablar de nuestras cosas, nuestra familia y
nuestra casa, contar lo que nos gusta y lo que hacemos todos los días. Las primeras 20 semanas siguen el programa de
Inglés de 1.er año de la escuela con el libro <em>On the Pulse Starter</em> (Macmillan); las últimas 10 repasan y amplían
con el Workbook de <em>iSucceed in English 2</em> (Pearson).</p>
<section id="cómo-está-organizada-cada-semana" class="level3">
<h3>Cómo está organizada cada semana</h3>
<ul>
<li><strong>Ritmo sugerido: 3 encuentros por semana.</strong> 1) Video y vocabulario o gramática. 2) Ejercicios del libro.
3) Lectura, escritura o la tarea final.</li>
<li><strong>📖 Para trabajar:</strong> el tema y las páginas del libro. En <em>On the Pulse</em>, «SB» son las páginas de la
unidad (pp. 4-83) y «WB» las del Workbook del final del libro (pp. 84-119).</li>
<li><strong>🎬 Videos:</strong> uno a tres videos de YouTube por semana. Ninguno de los dos libros trae audio para usar en
casa: los videos sirven para escuchar inglés, y los ejercicios con auriculares se saltean o se leen en voz alta entre un
adulto y el chico.</li>
<li><strong>🎵 Song of the week:</strong> las canciones del programa de la escuela, en su semana.</li>
<li><strong>✏️ Producción / tarea:</strong> al cierre de cada unidad hay una <em>final task</em>: un texto corto o un
proyecto que junta lo aprendido.</li>
</ul>
<p>Hay <strong>7 diagnósticos</strong> en el año, en las semanas 4, 8, 12, 16, 20, 25 y 30. Algunos ejercicios del iSucceed
dicen «Student's Book page…»: no hace falta ese libro, el video de la semana reemplaza la explicación.</p>
</section>
<section id="mapa-del-año" class="level3">
<h3>Mapa del año</h3>
<table>
<thead>
<tr class="header">
<th>Week</th>
<th>Tema</th>
<th>Contenido</th>
</tr>
</thead>
<tbody>
{mapa}</tbody>
</table>
</section>
<section id="notas-bibliográficas" class="level3">
<h3>Notas bibliográficas</h3>
<ul>
<li><strong>On the Pulse Starter</strong> · 2.ª edición, Macmillan. Student's Book con el Workbook al final. Trae temas que el
programa no pide (estaciones, <em>can</em> para habilidades, animales, partes del cuerpo): quedan como optativos.</li>
<li><strong>iSucceed in English 2</strong> · Workbook, Pearson. Las respuestas de los repasos están en las páginas 78-79.</li>
<li><strong>Fichas propias</strong> · Los temas del programa que el libro no trae (continentes, plurales, ambientes de la
casa, preposiciones y muebles, comidas, la lectura de las casas de Tokio, el catálogo online y la lectura del voluntario)
se trabajan con una ficha aparte, con su video.</li>
<li><strong>Videos</strong> · Son públicos en YouTube. <strong>Conviene que el adulto que acompaña los mire antes</strong>.</li>
</ul>
</section>
<section id="descargas" class="level3">
<h3>📥 Descargar la bibliografía</h3>
<p>Acá están la planificación y los dos libros. Podés bajarlos de a uno o todos juntos con el botón. Si el navegador
pregunta si permitís <strong>descargar varios archivos</strong>, respondé que sí.</p>
<ul class="descargas">
{desc_li}</ul>
<button type="button" class="btn-descargas" id="btn-descargas">📥 Descargar todo ({len(DESC)} archivos · {round(total / 1048576)} MB)</button>
</section>
</section>
"""
css = CSS.replace(PALETA_H, "  --u1:#3b5bdb; --u1s:#e8edfc;\n  --u2:#e0782f; --u2s:#fff1e6;\n  --u3:#2e9b4e; --u3s:#e5f6ea;\n"
                  "  --u4:#d23f7a; --u4s:#fdeaf2;\n  --u5:#6a4bc4; --u5s:#efeafc;\n")
cab = CAB.replace("<title>Historia 1 · Del Paleolítico al Feudalismo</title>", "<title>Inglés 1 · Hello, world!</title>")
assert "Inglés 1" in cab
pagina = f"""{cab}{css}
</head>
<body>
<button id="burger" aria-label="Menú" onclick="document.body.classList.toggle('menu')">☰</button>
<div id="mtop">💬 Inglés 1</div>
<div id="progress"><div></div></div>
<nav id="side">
  <div class="logo"><span>💬</span><div><b>Inglés 1</b><small>8.° grado · 30 semanas</small></div></div>
  <a href="octavo.html">📚 Todas las materias</a>
  <a href="#top">⬆️ Portada</a>
  <a class="nav-s nav-x" href="#intro">Welcome to English!</a>
  <a class="nav-s nav-x" href="#descargas">📥 Descargar bibliografía</a>
{nav}</nav>
<main>
  <header class="hero" id="top">
    <div class="deco">💬🌍🎧</div>
    <div class="wrap">
      <span class="chip">8.º grado · 1.º año NES · CABA</span>
      <h1>Hello, world!</h1>
      <p>Saludos, la familia, la casa, los gustos, las rutinas y mucho más: 30 semanas para animarse a hablar, leer y escribir en inglés.</p>
      <div class="stats">
        <div><b>6</b>unidades</div><div><b>30</b>semanas</div><div><b>{n_vid}</b>videos</div><div><b>7</b>diagnósticos</div>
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
(REPO / "Ingles1_Plataforma.html").write_text(pagina, encoding="utf-8", newline="\n")
print("Ingles1_Plataforma.html", len(pagina.encode()), "bytes ·", n_vid, "videos")
