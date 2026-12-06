"""Lengua (Prácticas del Lenguaje) · 5.º grado · 32 semanas + anexo «Circuito de lectura anual» (datos para generar.py).

Libros: PL = Polimanual Miniaturas 5 · Prácticas del Lenguaje, libro de estudio (págs. impresas; PDF = +0), 8 capítulos ·
CL = Polimanual Miniaturas 5 · Carpeta de actividades de Lengua (PDF = +2): cada capítulo ocupa 8 páginas desde 3, 11, 19, 27, 35,
43, 51 y 59: Taller de escritura (2), Sobre el lenguaje (2), Ortografía (2) y Evaluación (2) ·
YA = Yo amo aprender 5 (PDF = +3), como complemento.
Cada capítulo se trabaja en 4 semanas: lectura · el género (y el taller de escritura) · sobre el lenguaje · ortografía y repaso.
No se usa la ventana «ESI» del libro. Citas bíblicas: Reina-Valera 1960.
"""

MATERIA = dict(
    clave="lengua", archivo="lengua.html", nombre="Lengua", icono="📚",
    titulo="Lengua 5", hero_h1="Lectores y escritores con propósito",
    hero_p="Cuentos realistas, fantásticos y con enseñanza, entrevistas, reseñas, teatro, poesía y biografías: un año para leer mucho, escribir mejor y conocer más a Dios, que nos habló por su Palabra.",
    deco="📚✏️🦉",
    paleta=[("#ff6b6b", "#ffe3e3"), ("#4dabf7", "#e7f5ff"), ("#40c057", "#ebfbee"), ("#9775fa", "#f3f0ff"), ("#ff922b", "#fff4e6")],
    intro_texto=[
        "Este año vamos a leer cuentos realistas, cuentos con enseñanza y cuentos fantásticos, una entrevista a una escritora, la reseña de una película, "
        "una obra de teatro, poesías y la biografía de una autora argentina. Vamos a escribir nuestros propios textos, revisarlos y corregirlos, y a conocer "
        "mejor cómo funciona nuestra lengua: sustantivos, adjetivos, verbos, oraciones, sujeto y predicado, y las reglas de ortografía.",
        "Dios es un Dios que habla: creó el mundo con su Palabra y se dio a conocer en un libro, la Biblia. Jesús mismo es llamado «el Verbo», la Palabra (Juan 1:1). "
        "Por eso leer y escribir bien es un regalo para conocerlo y para servir a los demás. Al final encontrás el <a href=\"#lectura\">📖 Circuito de lectura anual</a>, "
        "con una novela o una biografía para cada mes.",
    ],
    rutina=("<p>El año tiene <strong>32 semanas</strong>. En Lengua conviene trabajar <strong>un rato todos los días</strong> (45 a 60 minutos) y además <strong>leer 20 a 30 minutos</strong> del circuito de lectura:</p>\n<ol>\n"
            "<li><strong>Lunes:</strong> leer «📖 Para leer» y las páginas del <strong>libro de estudio</strong>; mirar el video.</li>\n"
            "<li><strong>Martes y miércoles:</strong> resolver las páginas de la <strong>carpeta de actividades de Polimanual</strong> y de <em>Yo amo aprender 5</em> que indica la semana.</li>\n"
            "<li><strong>Jueves:</strong> hacer las «✏️ Actividades»: escrituras, cuadros, collages, entrevistas y trabajos prácticos.</li>\n"
            "<li><strong>Viernes:</strong> responder «📝 Para escribir en la carpeta», dar la <strong>lección oral</strong> y conversar la «🕊️ Mirada bíblica».</li>\n</ol>\n"
            "<p>Tené siempre a mano un <strong>diccionario</strong> y una <strong>Biblia</strong>. Cuando una consigna del libro diga «tus compañeros», «el aula» o «la escuela», hacela con un familiar o en tu casa. "
            "Corregí la ortografía de lo que escribís con el diccionario antes de pasarlo en limpio.</p>"),
    anteojos=["Las palabras como regalo de Dios, que creó el mundo hablando y nos habló en la Biblia",
              "La mentira, las palabras que hieren y las historias que confunden lo bueno con lo malo",
              "Jesús, la Palabra hecha hombre, que habla verdad y da vida",
              "Usar las palabras para decir la verdad, animar a otros y contar lo que Dios hizo"],
    unidades=[
        dict(id="u1", titulo="Historias reales y voces reales", corto="Realismo y entrevista",
             resumen="El cuento realista y sus narradores; la comunicación; acentuación, diptongo, triptongo e hiato; la entrevista; el sustantivo; el punto, la mayúscula y la coma.",
             versiculo=("Manzana de oro con figuras de plata Es la palabra dicha como conviene", "Proverbios 25:11"),
             semanas=list(range(1, 9))),
        dict(id="u2", titulo="Cuentos que enseñan y cuentos fantásticos", corto="Enseñanza y fantasía",
             resumen="Cuentos con enseñanza y fábulas; el adjetivo, el artículo y la construcción sustantiva; b y v, comillas y paréntesis; el cuento fantástico; el verbo; la tilde diacrítica y la h.",
             versiculo=("Lámpara es a mis pies tu palabra, Y lumbrera a mi camino", "Salmo 119:105"),
             semanas=list(range(9, 17))),
        dict(id="u3", titulo="Opinar y actuar", corto="Reseña y teatro",
             resumen="La reseña y la argumentación; coherencia, cohesión y conectores; prefijos y sufijos; el texto teatral; oraciones bimembres y unimembres; c, s y z.",
             versiculo=("Sea vuestra palabra siempre con gracia, sazonada con sal", "Colosenses 4:6"),
             semanas=list(range(17, 25))),
        dict(id="u4", titulo="Poesías y vidas que inspiran", corto="Poesía y biografía",
             resumen="La poesía y sus recursos; el predicado, el adverbio y los circunstanciales; g y j; la biografía y la autobiografía; el objeto directo y la voz pasiva; ll e y; técnicas de estudio.",
             versiculo=("Cantad a Jehová cántico nuevo; Cantad a Jehová, toda la tierra", "Salmo 96:1"),
             semanas=list(range(25, 33))),
    ],
)

from grado import descargas_area  # noqa: E402  (grado.py está en la misma carpeta)
MATERIA["descargas"] = descargas_area("lengua")
MATERIA["descargas_texto"] = "Los libros que usamos en Lengua este año: el libro de estudio y la carpeta de actividades de Polimanual Miniaturas 5, y los complementos. Las novelas del circuito de lectura están en el anexo."

S = {}


def sem(titulo, tema, libro, leer, recordar, actividades, carpeta, videos, biblia):
    return dict(titulo=titulo, tema=tema, libro=libro, leer=leer, recordar=recordar, actividades=actividades,
                carpeta=carpeta, videos=videos, biblia=biblia)


def bib(ref, titulo, texto, conversar):
    return dict(ref=ref, titulo=titulo, texto=texto, conversar=conversar)


CARP = "📒 <strong>Carpeta de actividades de Polimanual:</strong> "

# ------------------------------------------------------------------ Unidad 1 · Historias reales y voces reales
# Capítulo 1 · El cuento realista (PL 8-17 · CL 3-10)
S[1] = sem("El cuento realista: «En la Luna»", "Leer un cuento realista de Silvia Schujer; lectura comprensiva",
    [("PL", 8, 11), ("YA", 41, 43)],
    ["Un <strong>cuento realista</strong> cuenta una historia inventada, pero que <strong>podría pasar en la vida real</strong>: los personajes son personas comunes, "
     "los lugares existen o se parecen a los reales y no aparece nada mágico ni sobrenatural. Esta semana leemos «En la Luna», de <strong>Silvia Schujer</strong>, "
     "una escritora argentina que escribe para chicos desde hace muchos años.",
     "Leer con atención es leer en <strong>niveles</strong>: primero entendemos <em>qué pasa</em> (lectura literal), después descubrimos lo que el texto no dice pero da a entender "
     "(lectura inferencial) y, por último, damos nuestra opinión (lectura crítica)."],
    ["Cuento realista: personajes, lugares y hechos verosímiles, que podrían pasar.", "Lectura literal → inferencial → crítica.", "Todo cuento tiene situación inicial, conflicto y resolución."],
    ["Leé el cuento en voz alta con un familiar, turnándose por párrafos.",
     "Resolvé la «Lectura comprensiva» del libro (pág. 11).",
     "<strong>Cuadro:</strong> armá tres columnas, situación inicial · conflicto · resolución, y completalas con el cuento.",
     "Leé en <em>Yo amo aprender 5</em> «En búsqueda del propio relato» y anotá qué hay que pensar antes de escribir un cuento."],
    ["¿Por qué «En la Luna» es un cuento realista? Da dos razones.", "Escribí el conflicto del cuento en dos oraciones.", "¿Qué personaje te pareció más parecido a alguien que conocés? ¿Por qué?"],
    ["dIDqP8_BQAE", "ifMEA-I2a1A"],
    bib("Lucas 10:30-37", "Una historia que podría pasar", ["Jesús contó la historia del buen samaritano: un hombre asaltado en el camino, un sacerdote y un levita que pasan de largo, y un samaritano que se detiene a curarlo. "
        "Es una historia realista: cualquiera podía cruzarse con esa situación.",
        "Al terminar, Jesús preguntó: “¿Quién, pues, de estos tres te parece que fue el prójimo del que cayó en manos de los ladrones?” y concluyó: “Ve, y haz tú lo mismo” (Lucas 10:36-37)."],
        "¿Por qué Jesús eligió una historia de la vida diaria para enseñar a amar al prójimo?"))

S[2] = sem("Los recursos del cuento realista y el narrador", "Teoría literaria: recursos realistas, autor y narrador, tipos de narradores; taller de escritura",
    [("PL", 12, 13), ("CL", 3, 4), ("YA", 44, 49)],
    ["El autor de un cuento realista usa <strong>recursos</strong> para que creamos la historia: nombres comunes, lugares reales, fechas, objetos de todos los días y diálogos como los que escuchamos. "
     "Recordá que el <strong>autor</strong> es la persona que escribe; el <strong>narrador</strong> es la voz inventada que cuenta.",
     "Hay distintos <strong>narradores</strong>: el <strong>protagonista</strong> cuenta su propia historia en primera persona («yo»); el <strong>testigo</strong> cuenta lo que vio de otro; "
     "y el <strong>omnisciente</strong>, en tercera persona, lo sabe todo, hasta lo que piensan y sienten los personajes."],
    ["Recursos realistas: nombres, lugares y objetos reconocibles.", "Narrador protagonista, testigo u omnisciente.", "Escribir: planificar → borrador → revisar → pasar en limpio."],
    [CARP + "hacé el «Taller de escritura»: elegí el lugar de tu historia, inventá un personaje creíble y escribí tu cuento realista (págs. 3 y 4).",
     "Leé en <em>Yo amo aprender 5</em> «Playa Remota» y la guía para escribir un cuento propio.",
     "Contá el comienzo de tu cuento dos veces: con narrador protagonista y con narrador omnisciente.",
     "<strong>Lección oral:</strong> leé tu cuento en voz alta a la familia y pediles que digan qué detalle lo hizo más creíble."],
    ["¿Qué diferencia hay entre autor y narrador?", "Escribí un ejemplo de cada tipo de narrador.", "Copiá tres recursos realistas que usaste en tu cuento."],
    ["wWOdBL_czH4", "0bA0qQgbHBg"],
    bib("Lucas 1:1-4", "Lucas investigó y escribió con orden", ["Lucas cuenta que investigó “con diligencia todas las cosas desde su origen” y decidió escribirlas “por orden”, para que Teófilo conociera “bien la verdad” (Lucas 1:3-4).",
        "Un cuento realista es inventado aunque parezca verdadero; los Evangelios cuentan hechos verdaderos que vieron testigos."],
        "¿Qué diferencia hay entre un cuento realista y una historia verdadera como la de Jesús?"))

S[3] = sem("La comunicación", "Las partes del circuito de la comunicación; oraciones según la actitud del hablante",
    [("PL", 14, 15), ("CL", 5, 6)],
    ["En toda comunicación hay un <strong>emisor</strong> que envía un <strong>mensaje</strong> a un <strong>receptor</strong>, usando un <strong>código</strong> (la lengua, los gestos, las imágenes) por un <strong>canal</strong> (el aire, el papel, el teléfono). "
     "Además, el mensaje habla de algo: ese tema es el <strong>referente</strong>.",
     "Según lo que quiere el hablante, las oraciones pueden ser <strong>enunciativas</strong> (afirman o niegan algo), <strong>interrogativas</strong> (preguntan), <strong>exclamativas</strong> (expresan emoción), "
     "<strong>imperativas</strong> (ordenan o piden), <strong>desiderativas</strong> (expresan un deseo) o <strong>dubitativas</strong> (expresan duda)."],
    ["Emisor, receptor, mensaje, código, canal y referente.", "Oraciones: enunciativas, interrogativas, exclamativas, imperativas, desiderativas y dubitativas.", "Los signos ¿? y ¡! se abren y se cierran."],
    [CARP + "resolvé «La comunicación»: el esquema de la comunicación de una carta y el acróstico de las oraciones (págs. 5 y 6). En la carta, el remitente puede ser cualquier adulto que le escribe a una familia.",
     "<strong>Cuadro comparativo:</strong> armá un cuadro con los seis tipos de oraciones, un ejemplo de cada una y el signo que usa.",
     "<strong>Entrevista:</strong> preguntale a un abuelo o abuela cómo se comunicaba con la familia lejana cuando era chico (cartas, telegramas, teléfono fijo). Identificá en su relato el emisor, el canal y el código.",
     "Escribí un mismo mensaje por tres canales distintos: una carta, un mensaje de texto y un cartel."],
    ["Identificá los elementos de la comunicación: tu abuela te manda un audio para pedirte que la llames.", "Escribí una oración desiderativa y una dubitativa.", "¿Qué es el referente?"],
    ["mDMD5mP807Q", "CY8jXpBPKKU"],
    bib("Hebreos 1:1-2", "Dios se comunica", ["“Dios, habiendo hablado muchas veces y de muchas maneras en otro tiempo a los padres por los profetas, en estos postreros días nos ha hablado por el Hijo” (Hebreos 1:1-2).",
        "Dios es el emisor que más quiere comunicarse con nosotros: habló por los profetas, dejó su Palabra escrita y nos envió a Jesús."],
        "Si Dios nos habla por su Palabra, ¿cómo le respondemos nosotros? ¿Qué tipo de oraciones usamos para hablar con Él?"))

S[4] = sem("Reglas de acentuación: diptongo, triptongo e hiato", "Agudas, graves y esdrújulas; diptongo, triptongo e hiato; repaso del capítulo",
    [("PL", 16, 17), ("CL", 7, 8), ("YA", 53, 55)],
    ["Recordá: llevan tilde las <strong>agudas</strong> terminadas en <em>n, s</em> o vocal (<em>camión</em>), las <strong>graves</strong> que no terminan en <em>n, s</em> o vocal (<em>árbol</em>) y <strong>todas las esdrújulas</strong> (<em>Júpiter</em>).",
     "Cuando dos vocales van juntas en la misma sílaba forman un <strong>diptongo</strong> (<em>cie-lo, puer-ta</em>); tres vocales en la misma sílaba, un <strong>triptongo</strong> (<em>buey, U-ru-guay</em>). "
     "Si dos vocales juntas se separan en sílabas distintas, hay <strong>hiato</strong> (<em>po-e-ta, dí-a</em>). Cuando el hiato lleva una vocal cerrada tónica (i, u), siempre lleva tilde: <em>maíz, búho</em>."],
    ["Agudas, graves y esdrújulas: repasá las reglas.", "Diptongo y triptongo: vocales en la misma sílaba.", "Hiato: vocales separadas; í y ú tónicas llevan tilde."],
    [CARP + "resolvé «Reglas generales de acentuación. Diptongo, triptongo, hiato» (págs. 7 y 8).",
     "Leé en <em>Yo amo aprender 5</em> «La tilde en su lugar» y resolvé las actividades.",
     "<strong>Juego:</strong> buscá en un capítulo de la Biblia cinco diptongos, un triptongo y tres hiatos.",
     "Hacé un <strong>afiche</strong> con las reglas de tildación y ejemplos de nombres de planetas y estrellas.",
     "Resolvé el «Repasando, ando…» del capítulo 1 en el libro (pág. 17)."],
    ["Copiá las reglas de acentuación de agudas, graves y esdrújulas.", "Separá en sílabas y clasificá: puerta, poeta, Uruguay, maíz, ciudad.", "Escribí tres palabras con hiato que lleven tilde."],
    ["tKDeISjw328", "pIz97AZ2OE0"],
    bib("Mateo 5:18", "Ni una tilde", ["Jesús dijo que “ni una jota ni una tilde pasará de la ley, hasta que todo se haya cumplido” (Mateo 5:18). La jota era la letra más chica del hebreo, y la tilde, un trazo diminuto.",
        "Cada palabra de Dios es importante, ¡hasta la más pequeña!"], "Si una tilde cambia el sentido (<em>papa</em> y <em>papá</em>), ¿por qué será importante leer la Biblia con atención?"))

# Capítulo 2 · La entrevista (PL 18-25 · CL 11-18)
S[5] = sem("Una entrevista a Silvia Schujer", "Leer una entrevista a la autora de «En la Luna»; lectura comprensiva",
    [("PL", 18, 19)],
    ["Una <strong>entrevista</strong> es una conversación con preguntas y respuestas entre un <strong>entrevistador</strong> y un <strong>entrevistado</strong>, que después se publica para que otros la lean o la escuchen. "
     "Esta semana leemos una entrevista a <strong>Silvia Schujer</strong>, la autora del cuento del capítulo 1: cuenta cómo empezó a escribir, de dónde saca sus ideas y qué libros leía de chica.",
     "Las entrevistas nos permiten conocer a una persona con sus propias palabras. Por eso las respuestas van tal como las dijo, y se marcan con guiones o con las iniciales de cada uno."],
    ["Entrevista: preguntas del entrevistador y respuestas del entrevistado.", "Se publica para que otros conozcan a la persona.", "Las voces se marcan con guiones, iniciales o negrita."],
    ["Leé la entrevista con un familiar: uno lee las preguntas y el otro, las respuestas.",
     "Resolvé la «Lectura comprensiva» (pág. 19).",
     "<strong>Collage:</strong> armá una lámina con tapas de libros de Silvia Schujer (impresas o dibujadas) y una frase de la entrevista que te haya gustado.",
     "Anotá tres preguntas que te gustaría hacerle a vos a un escritor."],
    ["¿Quién es el entrevistador y quién el entrevistado?", "Copiá la respuesta de Silvia Schujer que más te llamó la atención y explicá por qué.", "¿Para qué sirve una entrevista?"],
    ["kJSMAsWU1Iw", "Xjkr3qe20Wo"],
    bib("Juan 3:1-15", "Una entrevista de noche", ["Nicodemo, un maestro de Israel, fue a ver a Jesús de noche con preguntas: “¿Cómo puede un hombre nacer siendo viejo?” (Juan 3:4).",
        "Jesús le respondió con paciencia y le explicó que es necesario nacer de nuevo por el Espíritu, y que “de tal manera amó Dios al mundo” que dio a su Hijo (Juan 3:16)."],
        "Si pudieras hacerle tres preguntas a Jesús, ¿cuáles serían? ¿Dónde podés buscar sus respuestas?"))

S[6] = sem("La entrevista: estructura y preguntas", "Teoría discursiva: estructura de la entrevista, preguntas abiertas y cerradas, etapas; taller: hacer una entrevista",
    [("PL", 20, 21), ("CL", 11, 12)],
    ["La entrevista tiene una <strong>presentación</strong> (quién es el entrevistado y por qué es interesante), el <strong>cuerpo</strong> de preguntas y respuestas y un <strong>cierre</strong>. "
     "Las preguntas pueden ser <strong>cerradas</strong> (se responden con sí o no, o con un dato) o <strong>abiertas</strong> (invitan a contar y explicar).",
     "Para hacer una entrevista hay tres <strong>etapas</strong>: <strong>antes</strong>, investigar a la persona y preparar las preguntas; <strong>durante</strong>, escuchar con atención y grabar o tomar nota; "
     "<strong>después</strong>, transcribir, corregir y escribir la presentación."],
    ["Partes: presentación, cuerpo (preguntas y respuestas) y cierre.", "Preguntas abiertas y cerradas.", "Etapas: antes, durante y después."],
    [CARP + "hacé el «Taller de escritura» (págs. 11 y 12), pero en lugar de alguien de la escuela <strong>entrevistá a un familiar o a un vecino</strong> con un oficio interesante (un abuelo, un tío, el panadero del barrio, el pastor de tu iglesia).",
     "Grabá la entrevista con un celular, transcribila y escribí la presentación.",
     "<strong>Trabajo práctico:</strong> armá la entrevista final en una hoja con título, foto o dibujo del entrevistado, presentación, preguntas en negrita y respuestas.",
     "<strong>Lección oral:</strong> contale a la familia lo más interesante que aprendiste de tu entrevistado."],
    ["Escribí tres preguntas cerradas y tres abiertas para tu entrevista.", "¿Qué se hace antes, durante y después de una entrevista?", "¿Qué aprendiste de la persona que entrevistaste?"],
    ["WHJd6o-3Ka8", "1eMvie8ZI3U"],
    bib("Proverbios 18:13 · Santiago 1:19", "Pronto para oír", ["“Al que responde palabra antes de oír, le es fatuidad y oprobio” (Proverbios 18:13).",
        "“Todo hombre sea pronto para oír, tardo para hablar” (Santiago 1:19). Un buen entrevistador escucha más de lo que habla."],
        "¿Te cuesta escuchar sin interrumpir? ¿Cómo podés practicar escuchar bien en tu familia?"))

S[7] = sem("El sustantivo", "Sustantivos propios y comunes; género y número; clasificación de los comunes",
    [("PL", 22, 23), ("CL", 13, 14), ("YA", 24, 28)],
    ["Los <strong>sustantivos</strong> nombran personas, animales, cosas, lugares, sentimientos e ideas. Los <strong>propios</strong> nombran a uno en particular y van con mayúscula (<em>Silvia, Mendoza, Paraná</em>); "
     "los <strong>comunes</strong>, a cualquiera de su clase (<em>escritora, provincia, río</em>).",
     "Los comunes se clasifican en <strong>concretos</strong> (se perciben con los sentidos: <em>mesa</em>) y <strong>abstractos</strong> (ideas o sentimientos: <em>alegría, fe</em>); "
     "<strong>individuales</strong> (<em>oveja</em>) y <strong>colectivos</strong> (<em>rebaño</em>). Además tienen <strong>género</strong> (masculino o femenino) y <strong>número</strong> (singular o plural)."],
    ["Propios (con mayúscula) y comunes.", "Concretos y abstractos; individuales y colectivos.", "Género y número."],
    [CARP + "resolvé «El sustantivo» (págs. 13 y 14).",
     "Leé en <em>Yo amo aprender 5</em> «Las palabras bajo la lupa» y resolvé las actividades de sustantivos concretos y abstractos.",
     "<strong>Cuadro sinóptico:</strong> armá un cuadro de la clasificación de los sustantivos con dos ejemplos de cada clase.",
     "Buscá en el Salmo 23 cinco sustantivos concretos y tres abstractos.",
     "Escribí el colectivo de: oveja, abeja, árbol, pez, músico."],
    ["Escribí cinco sustantivos propios y cinco comunes.", "¿Qué diferencia hay entre un sustantivo concreto y uno abstracto?", "Escribí el colectivo de: oveja, abeja, árbol."],
    ["p0eyWoajuP8", "D32RO43W9VQ"],
    bib("Gálatas 5:22-23", "Sustantivos que no se ven", ["“Mas el fruto del Espíritu es amor, gozo, paz, paciencia, benignidad, bondad, fe, mansedumbre, templanza” (Gálatas 5:22-23).",
        "Todos son sustantivos abstractos: no se ven ni se tocan, pero se notan en cómo vive una persona que sigue a Jesús."],
        "¿Cuál de estos frutos te gustaría que Dios hiciera crecer más en tu vida esta semana?"))

S[8] = sem("El punto, la sangría, la mayúscula y la coma", "Clases de punto, sangría y mayúscula; usos de la coma; repaso del capítulo",
    [("PL", 24, 25), ("CL", 15, 16), ("YA", 50, 52)],
    ["El <strong>punto y seguido</strong> separa oraciones de un mismo párrafo; el <strong>punto y aparte</strong> termina un párrafo, y el siguiente empieza con <strong>sangría</strong> (un espacio al comienzo); "
     "el <strong>punto final</strong> cierra el texto. Después de punto siempre va <strong>mayúscula</strong>.",
     "La <strong>coma</strong> separa elementos de una <strong>enumeración</strong> (<em>pan, leche y miel</em>), encierra una <strong>aclaración</strong> o aposición (<em>Andersen, el escritor danés, …</em>) "
     "y separa el <strong>vocativo</strong>, que es el nombre de la persona a la que hablamos (<em>Juan, vení</em>)."],
    ["Punto y seguido, punto y aparte, punto final.", "Sangría al comenzar cada párrafo; mayúscula después de punto.", "Coma: enumeración, aclaración (aposición) y vocativo."],
    [CARP + "resolvé «El punto, la sangría y la mayúscula. El uso de la coma» (págs. 15 y 16).",
     "Leé en <em>Yo amo aprender 5</em> «Puntos y comas» y resolvé las actividades.",
     "Copiá un párrafo de tu libro de lectura y marcá con colores cada clase de punto y cada coma.",
     "Escribí una carta a un familiar que viva lejos con dos párrafos, una enumeración, una aclaración y un vocativo.",
     "Resolvé el «Repasando, ando…» del capítulo 2 (pág. 25)."],
    ["Escribí una oración con cada uso de la coma.", "¿Para qué sirve la sangría?", "Copiá Juan 11:35 y Juan 11:43 y explicá cómo se usan el punto y la coma."],
    ["MoifgXNaUD4", "i_Khe6k8kj4"],
    bib("1 Corintios 14:33, 40", "Todo con orden", ["“Pues Dios no es Dios de confusión, sino de paz” (1 Corintios 14:33). “Pero hágase todo decentemente y con orden” (1 Corintios 14:40).",
        "Los signos de puntuación ponen orden en lo que escribimos para que otros entiendan bien."],
        "¿En qué otras cosas de tu vida necesitás poner orden, como los puntos en un texto?"))

# ------------------------------------------------------------------ Unidad 2 · Cuentos que enseñan y cuentos fantásticos
# Capítulo 3 · El cuento con enseñanza (PL 26-35 · CL 19-26)
S[9] = sem("Un cuento con enseñanza: «Trato hecho, nunca deshecho»", "Leer un cuento tradicional en versión de Raúl González Cejas; lectura comprensiva",
    [("PL", 26, 29)],
    ["Hay cuentos que, además de entretener, quieren <strong>dejar una enseñanza</strong>: muestran qué pasa cuando alguien miente, es egoísta o no cumple su palabra, y qué pasa cuando alguien es honesto, generoso o sabio. "
     "Esta semana leemos «Trato hecho, nunca deshecho», un cuento tradicional contado por <strong>Raúl González Cejas</strong>.",
     "Muchos de estos cuentos vienen de muy lejos: se contaron de boca en boca durante siglos, en distintos pueblos, y por eso hay muchas versiones de la misma historia."],
    ["Cuento con enseñanza: entretiene y deja una lección.", "Muchos son tradicionales y tienen varias versiones.", "La enseñanza puede estar dicha o hay que descubrirla."],
    ["Leé el cuento en voz alta y resolvé la «Lectura comprensiva» (pág. 29).",
     "Conversá con la familia: ¿cuál es la enseñanza del cuento? ¿Están de acuerdo con ella?",
     "<strong>Entrevista:</strong> pedile a un abuelo o a otro adulto mayor que te cuente un cuento o un dicho que le enseñaban de chico. Anotalo.",
     "Dibujá en cuatro cuadros la historia, como una tira."],
    ["¿Cuál es el trato del cuento? ¿Quién lo cumple y quién no?", "Escribí la enseñanza del cuento con tus palabras.", "¿Conocés algún dicho que diga lo mismo?"],
    ["t8B7jPwJqA8", "au0mAS68m5M"],
    bib("Mateo 5:37 · Salmo 15:1, 4", "Que tu sí sea sí", ["Jesús enseñó: “Pero sea vuestro hablar: Sí, sí; no, no” (Mateo 5:37).",
        "El Salmo 15 describe a quien puede habitar con Dios: es el que “aun jurando en daño suyo, no por eso cambia” (Salmo 15:4); es decir, cumple su palabra aunque le cueste."],
        "¿Alguna vez prometiste algo y te costó cumplirlo? ¿Por qué es importante cumplir la palabra?"))

S[10] = sem("Cuentos que enseñan: personajes y diálogos", "Teoría literaria: cuentos que enseñan, fábulas y apólogos; los personajes; el diálogo en la narración; taller de escritura",
    [("PL", 30, 31), ("CL", 19, 20)],
    ["Entre los cuentos que enseñan están las <strong>fábulas</strong>, protagonizadas por animales que hablan y terminan con una <strong>moraleja</strong> (como las de Esopo o Samaniego), "
     "y otros relatos breves con personajes humanos. Los <strong>personajes</strong> suelen representar virtudes o defectos: el astuto, el perezoso, el generoso, el envidioso.",
     "En la narración, los personajes hablan en <strong>diálogos</strong>: cada intervención empieza en un renglón nuevo con <strong>raya</strong> (—), y las palabras del narrador también se separan con raya "
     "(<em>—Trato hecho —dijo el zorro.</em>)."],
    ["Fábula: animales que hablan + moraleja.", "Los personajes representan virtudes o defectos.", "Diálogo: raya al comenzar y para separar al narrador."],
    [CARP + "hacé el «Taller de escritura»: elegí dos animales y escribí tu propio cuento con enseñanza (págs. 19 y 20).",
     "Leé tres fábulas de Samaniego del <a href=\"#lectura\">circuito de lectura</a> y copiá sus moralejas.",
     "<strong>Cuadro comparativo:</strong> fábula / cuento con enseñanza / parábola de Jesús: personajes, de dónde viene, cómo se da la enseñanza.",
     "<strong>Lección oral:</strong> contá tu fábula a la familia sin leerla, cambiando la voz de cada personaje."],
    ["¿Qué es una moraleja? Copiá una.", "¿Cómo se escribe un diálogo? Escribí uno de cuatro líneas entre dos animales.", "¿Qué diferencia hay entre una fábula y una parábola?"],
    ["eyS0ZeM6Yl0", "LJxGezoR0zg"],
    bib("Proverbios 6:6-8", "Mirá a la hormiga", ["“Ve a la hormiga, oh perezoso, Mira sus caminos, y sé sabio; La cual no teniendo capitán, Ni gobernador, ni señor, Prepara en el verano su comida” (Proverbios 6:6-8).",
        "La Biblia también usa animales para enseñar, pero no son inventos: Dios nos invita a observar su creación para aprender sabiduría."],
        "¿Qué otro animal de la creación te enseña algo? (Pensá en Proverbios 30:24-28)."))

S[11] = sem("El adjetivo, el artículo y la construcción sustantiva", "Clases de adjetivos; artículos definidos e indefinidos; núcleo y modificadores directos e indirectos",
    [("PL", 32, 33), ("CL", 21, 22)],
    ["Los <strong>adjetivos</strong> acompañan al sustantivo: los <strong>calificativos</strong> dicen cómo es (<em>alto, valiente</em>), los <strong>gentilicios</strong> de dónde es (<em>salteño, italiano</em>) "
     "y los <strong>numerales</strong> cuántos o en qué orden (<em>tres, primero</em>). Los <strong>artículos</strong> pueden ser <strong>definidos</strong> (<em>el, la, los, las</em>) o <strong>indefinidos</strong> (<em>un, una, unos, unas</em>).",
     "Una <strong>construcción sustantiva</strong> tiene un <strong>núcleo</strong> (el sustantivo) y modificadores: el <strong>modificador directo</strong> (md) se une sin nexo (artículos y adjetivos: <em>la casa blanca</em>), "
     "y el <strong>modificador indirecto</strong> (mi) se une con una preposición (<em>la casa <u>de piedra</u></em>)."],
    ["Adjetivos calificativos, gentilicios y numerales.", "Artículos definidos e indefinidos.", "Construcción sustantiva: núcleo + md (sin nexo) + mi (con preposición)."],
    [CARP + "resolvé «El adjetivo, el artículo y la construcción sustantiva» (págs. 21 y 22).",
     "<strong>Collage:</strong> recortá cinco fotos de revistas y escribí debajo de cada una una construcción sustantiva con md y mi (<em>la montaña nevada de Mendoza</em>).",
     "Escribí el gentilicio de diez provincias argentinas.",
     "Analizá tres construcciones sustantivas de tu fábula: marcá el núcleo, los md y los mi."],
    ["Escribí tres adjetivos calificativos, tres gentilicios y tres numerales.", "Analizá: <em>el valiente pastor de Belén</em>.", "¿Qué diferencia hay entre un md y un mi?"],
    ["fwR-fABQCws", "ZC4aG9oPm5g"],
    bib("Juan 10:11 · Isaías 9:6", "Los nombres de Jesús", ["Jesús dijo: “Yo soy el buen pastor; el buen pastor su vida da por las ovejas” (Juan 10:11). <em>Buen</em> es un adjetivo que califica a <em>pastor</em>.",
        "Isaías anunció su nacimiento con muchas construcciones sustantivas: “Admirable, Consejero, Dios Fuerte, Padre Eterno, Príncipe de Paz” (Isaías 9:6)."],
        "¿Qué adjetivos usarías para describir a Jesús? Buscá uno en la Biblia."))

S[12] = sem("Usos de b y v; comillas y paréntesis", "Reglas de b y v; usos de las comillas y los paréntesis; repaso del capítulo",
    [("PL", 34, 35), ("CL", 23, 24)],
    ["Se escriben con <strong>b</strong>: las terminaciones <em>-aba, -abas, -ábamos</em> del pretérito imperfecto (<em>cantaba</em>), las palabras con <em>bl, br</em> (<em>blanco, brazo</em>), después de <em>m</em> (<em>tambor</em>) "
     "y las que empiezan con <em>bi-, bis-, biz-</em> (dos: <em>bicicleta</em>). Se escriben con <strong>v</strong>: después de <em>n</em> (<em>invierno</em>), los adjetivos terminados en <em>-avo, -ave, -ivo, -iva</em> (<em>suave, activo</em>) y las formas del verbo <em>ir</em> (<em>voy, vamos</em>).",
     "Las <strong>comillas</strong> encierran las palabras textuales de alguien, los títulos de cuentos o poemas y las palabras con un sentido especial. "
     "Los <strong>paréntesis</strong> encierran aclaraciones, datos o fechas (<em>Silvia Schujer (Buenos Aires, 1956)</em>)."],
    ["b: -aba, bl, br, mb, bi-.", "v: nv, -avo, -ave, -ivo, verbo ir.", "Comillas: citas y títulos. Paréntesis: aclaraciones y datos."],
    [CARP + "resolvé «Usos de b y v. Usos de comillas y paréntesis» (págs. 23 y 24).",
     "<strong>Dictado en familia:</strong> que un adulto te dicte diez palabras con b y v; corregí con el diccionario.",
     "Copiá un versículo que diga algo Jesús, entre comillas, con la cita entre paréntesis.",
     "Resolvé el «Repasando, ando…» del capítulo 3 (pág. 35)."],
    ["Copiá tres reglas de la b y tres de la v con ejemplos.", "Escribí una oración con comillas y otra con paréntesis.", "Completá con b o v: canta_a, in_ierno, _lanco, sua_e, tam_or."],
    ["DasATN8Zr3I", "95vMGLvog1U"],
    bib("Juan 14:6", "«Yo soy el camino»", ["Cuando citamos lo que dijo Jesús, usamos comillas: Jesús dijo: “Yo soy el camino, y la verdad, y la vida; nadie viene al Padre, sino por mí” (Juan 14:6).",
        "Las comillas muestran que son sus palabras exactas: no las cambiamos."],
        "¿Por qué es importante no cambiar las palabras de la Biblia cuando las citamos?"))

# Capítulo 4 · El cuento fantástico (PL 36-45 · CL 27-34)
S[13] = sem("El cuento fantástico: «Origami»", "Leer un cuento fantástico de María Inés Garibaldi; lectura comprensiva",
    [("PL", 36, 39), ("YA", 36, 40)],
    ["En un <strong>cuento fantástico</strong>, la historia empieza en un mundo como el nuestro, pero de pronto aparece algo <strong>extraño, imposible de explicar</strong>, que rompe la realidad y genera duda o inquietud. "
     "Esta semana leemos «Origami», de <strong>María Inés Garibaldi</strong>, y en <em>Yo amo aprender 5</em> «Un mamut a secas», de Gilda Manso.",
     "La diferencia con el cuento maravilloso (el de hadas) es que allí la magia es normal y nadie se sorprende; en el fantástico, los personajes y el lector <strong>se preguntan si lo que pasa es real</strong>."],
    ["Cuento fantástico: lo real + un hecho extraño que no se explica.", "Genera duda: ¿pasó de verdad o lo imaginó?", "Maravilloso ≠ fantástico."],
    ["Leé «Origami» y resolvé la «Lectura comprensiva» (pág. 39).",
     "Leé «Un mamut a secas» en <em>Yo amo aprender 5</em> y resolvé sus actividades.",
     "<strong>Cuadro comparativo:</strong> cuento realista / cuento fantástico: personajes, lugar, hechos, qué siente el lector.",
     "Hacé una figura de <strong>origami</strong> (una grulla o un barco) y escribí debajo qué te imaginás que podría pasar si cobrara vida."],
    ["¿Cuál es el hecho extraño de «Origami»?", "¿Por qué es un cuento fantástico y no uno realista?", "¿Qué sentiste al terminar de leerlo?"],
    ["qXg_6CDiB8g", "jcQv29IPZ-E"],
    bib("Juan 2:1-11 · Juan 20:30-31", "Milagros que son verdad", ["En un cuento fantástico lo extraño es inventado. En el Evangelio, Jesús convirtió el agua en vino en Caná, y “sus discípulos creyeron en él” (Juan 2:11).",
        "Juan explica: “Estas se han escrito para que creáis que Jesús es el Cristo, el Hijo de Dios” (Juan 20:31). Los milagros son señales verdaderas de quién es Jesús."],
        "¿Qué diferencia hay entre un hecho fantástico de un cuento y un milagro de Jesús?"))

S[14] = sem("El marco narrativo y la descripción", "Teoría literaria: el cuento fantástico, el marco narrativo, la estructura narrativa, la descripción; taller de escritura",
    [("PL", 40, 41), ("CL", 27, 28)],
    ["El <strong>marco narrativo</strong> es el lugar y el tiempo donde pasa la historia. La <strong>estructura narrativa</strong> tiene <strong>situación inicial</strong>, <strong>conflicto</strong> (en el fantástico, la aparición de lo extraño) y <strong>desenlace</strong>, que muchas veces queda abierto.",
     "La <strong>descripción</strong> es una pausa en la narración para mostrar cómo son los personajes, los lugares o los objetos. En el cuento fantástico sirve para crear clima: la luz, los ruidos, el silencio, el frío…"],
    ["Marco narrativo: dónde y cuándo.", "Estructura: situación inicial → conflicto → desenlace (a veces abierto).", "La descripción crea el clima del cuento."],
    [CARP + "hacé el «Taller de escritura»: escribí tu propio cuento fantástico (págs. 27 y 28).",
     "Describí en un párrafo un lugar de tu casa de noche, usando los cinco sentidos.",
     "<strong>Trabajo práctico:</strong> pasá en limpio tu cuento, con tapa ilustrada, y armá un pequeño librito.",
     "<strong>Lección oral:</strong> leé tu cuento en voz alta con pausas y cambios de voz para crear suspenso."],
    ["¿Qué es el marco narrativo? Escribí el de tu cuento.", "¿Para qué sirve la descripción en un cuento fantástico?", "Escribí el desenlace de tu cuento en tres oraciones."],
    ["Enyq3LM5ngo", "svYk1swWAxE"],
    bib("Filipenses 4:8", "En esto pensad", ["“Todo lo que es verdadero, todo lo honesto, todo lo justo, todo lo puro, todo lo amable, todo lo que es de buen nombre; si hay virtud alguna, si algo digno de alabanza, en esto pensad” (Filipenses 4:8).",
        "La imaginación es un regalo de Dios. Podemos usarla para crear historias que sorprendan, sin llenar la mente de miedo o de cosas oscuras."],
        "¿Qué historias te hacen bien y cuáles no? ¿Cómo elegís qué leer o mirar?"))

S[15] = sem("El verbo", "El verbo: raíz y desinencia; persona, número y tiempo; los tiempos verbales en la narración",
    [("PL", 42, 43), ("CL", 29, 30), ("YA", 56, 61)],
    ["El <strong>verbo</strong> expresa acciones, estados o procesos. Tiene <strong>raíz</strong> (lo que no cambia: <em>cant-</em>) y <strong>desinencia</strong> (lo que cambia: <em>-o, -aste, -aremos</em>). "
     "Por la desinencia sabemos la <strong>persona</strong> (yo, vos, él…), el <strong>número</strong> (singular o plural) y el <strong>tiempo</strong> (presente, pasado o futuro). Los verbos se nombran en <strong>infinitivo</strong>: terminan en <em>-ar, -er, -ir</em>.",
     "En las narraciones se usa sobre todo el <strong>pretérito perfecto simple</strong> para las acciones principales (<em>abrió, corrió</em>) y el <strong>pretérito imperfecto</strong> para las descripciones y acciones habituales (<em>era, tenía, caminaba</em>)."],
    ["Verbo = raíz + desinencia.", "Persona, número y tiempo.", "Narración: pretérito perfecto simple (acciones) e imperfecto (descripciones)."],
    [CARP + "resolvé «El verbo» (págs. 29 y 30).",
     "Leé en <em>Yo amo aprender 5</em> «Los verbos cuentan» y resolvé las actividades.",
     "<strong>Cuadro:</strong> conjugá <em>amar, temer</em> y <em>vivir</em> en presente, pretérito perfecto simple, pretérito imperfecto y futuro.",
     "Subrayá con dos colores los verbos en pretérito perfecto simple e imperfecto de un párrafo de «Origami»."],
    ["Separá en raíz y desinencia: caminábamos, comieron, viviré.", "¿Qué tiempos verbales se usan en las narraciones? Escribí un ejemplo de cada uno.", "Conjugá <em>creer</em> en presente."],
    ["i0dmY2qa_Zo", "ritbJ01knnM"],
    bib("Éxodo 3:14 · Hebreos 13:8", "«Yo soy»", ["Cuando Moisés preguntó el nombre de Dios, Él respondió: “YO SOY EL QUE SOY” (Éxodo 3:14). Dios usa el verbo <em>ser</em> en presente: siempre existe.",
        "“Jesucristo es el mismo ayer, y hoy, y por los siglos” (Hebreos 13:8): pasado, presente y futuro."],
        "¿Qué significa que Dios sea el mismo ayer, hoy y siempre? ¿Por qué eso da seguridad?"))

S[16] = sem("La tilde diacrítica y los usos de la h", "Tilde diacrítica en monosílabos; reglas de la h; repaso del capítulo",
    [("PL", 44, 45), ("CL", 31, 32)],
    ["Los monosílabos (palabras de una sola sílaba) no llevan tilde, salvo cuando hay dos palabras iguales con distinto significado: es la <strong>tilde diacrítica</strong>. "
     "<em>Él</em> (pronombre) / <em>el</em> (artículo); <em>tú</em> / <em>tu</em>; <em>mí</em> / <em>mi</em>; <em>sí</em> (afirmación) / <em>si</em> (condición); <em>más</em> (cantidad) / <em>mas</em> (pero); <em>té</em> (bebida) / <em>te</em>; <em>dé</em> (verbo dar) / <em>de</em>.",
     "Llevan <strong>h</strong>: las palabras que empiezan con <em>hie-, hue-, hui-</em> (<em>hielo, huevo, huir</em>), con <em>hum-</em> seguido de vocal (<em>humo, humano</em>), "
     "las formas de los verbos <em>haber, hacer, hablar, habitar</em> y sus familias, y los prefijos <em>hidro-</em> (agua), <em>hipo-</em>, <em>hiper-</em>, <em>hemi-</em>."],
    ["Tilde diacrítica: él/el, tú/tu, mí/mi, sí/si, más/mas, té/te, dé/de.", "h: hie-, hue-, hui-, hum-, haber, hacer, hablar, hidro-.", "Las palabras de la misma familia conservan la h."],
    [CARP + "resolvé «La tilde diacrítica. Usos de h» (págs. 31 y 32).",
     "Escribí un diálogo corto entre dos personajes con al menos cinco monosílabos con tilde diacrítica.",
     "<strong>Juego:</strong> armá un memotest con pares de palabras con y sin tilde diacrítica.",
     "Resolvé el «Repasando, ando…» del capítulo 4 (pág. 45)."],
    ["Escribí oraciones con: él / el, sí / si, más / mas.", "Copiá cinco reglas de la h con ejemplos.", "Completá con h o sin h: _uevo, _ielo, _ermano, _umo, _ablar."],
    ["xCN7lNFqnCY", "M26AnHTB9dc"],
    bib("Mateo 16:15-16", "«Tú eres el Cristo»", ["Jesús preguntó a sus discípulos: “Y vosotros, ¿quién decís que soy yo?”. Pedro respondió: “Tú eres el Cristo, el Hijo del Dios viviente” (Mateo 16:15-16).",
        "<em>Tú</em> lleva tilde porque es pronombre: Pedro le habla directamente a Jesús."],
        "Si Jesús te preguntara a vos «¿quién decís que soy yo?», ¿qué le responderías?"))

# ------------------------------------------------------------------ Unidad 3 · Opinar y actuar
# Capítulo 5 · La reseña (PL 46-53 · CL 35-42)
S[17] = sem("Leer una reseña", "Leer la reseña crítica de una película; lectura comprensiva",
    [("PL", 46, 47), ("YA", 88, 91)],
    ["Una <strong>reseña</strong> es un texto breve que <strong>presenta y opina</strong> sobre un libro, una película, una obra de teatro o un disco, para ayudar a otros a decidir si quieren leerlo o verlo. "
     "Esta semana leemos la reseña crítica de una película animada sobre animales, y en <em>Yo amo aprender 5</em> una reseña literaria.",
     "En una reseña hay <strong>información</strong> (título, autor o director, de qué se trata) y <strong>opinión</strong> (qué le pareció al que escribe y por qué). Aprender a distinguirlas es leer con espíritu crítico."],
    ["Reseña: informa sobre una obra y da una opinión.", "Datos (objetivos) + valoración (subjetiva).", "Sirve para recomendar o no recomendar."],
    ["Leé la reseña y resolvé la «Lectura comprensiva» (pág. 47).",
     "Leé la reseña literaria de <em>Yo amo aprender 5</em> y marcá con un color los datos y con otro las opiniones.",
     "Buscá con un adulto dos reseñas de un mismo libro o película y compará: ¿opinan igual?",
     "Conversá en familia sobre una película que vieron juntos: ¿la recomendarían? ¿Por qué?"],
    ["¿Qué es una reseña? ¿Para qué sirve?", "Copiá de la reseña un dato y una opinión.", "¿Qué palabras muestran que el autor da su opinión?"],
    ["nXXRaUKVrZQ", "_qjf_zgP4B4"],
    bib("Filipenses 1:9-10 · 1 Tesalonicenses 5:21", "Examinadlo todo", ["Pablo oraba para que el amor de los filipenses abundara “en ciencia y en todo conocimiento, para que aprobéis lo mejor” (Filipenses 1:9-10).",
        "“Examinadlo todo; retened lo bueno” (1 Tesalonicenses 5:21). Elegir con sabiduría lo que leemos y miramos es parte de seguir a Jesús."],
        "¿Qué preguntas te podés hacer antes de elegir una película o un libro?"))

S[18] = sem("La reseña y la argumentación", "Teoría discursiva: estructura de la reseña; argumentar una opinión; taller: escribir una reseña",
    [("PL", 48, 49), ("CL", 35, 36)],
    ["La reseña tiene <strong>título</strong>, una <strong>presentación</strong> de la obra (título, autor, género, editorial o año), un <strong>resumen</strong> breve que no cuenta el final y una <strong>valoración</strong> con la recomendación.",
     "Para que una opinión convenza hay que <strong>argumentarla</strong>: dar razones y ejemplos. No alcanza con decir «me gustó»; hay que explicar <em>por qué</em>: «los personajes son creíbles», «el final sorprende», «enseña el valor de la amistad»."],
    ["Estructura: título, presentación, resumen (sin el final) y valoración.", "Argumentar: opinión + razones + ejemplos.", "Expresiones: creo que, en mi opinión, por eso, recomiendo."],
    [CARP + "hacé el «Taller de escritura»: escribí la reseña de un libro que hayas leído (págs. 35 y 36). Podés elegir el libro del <a href=\"#lectura\">circuito de lectura</a>.",
     "<strong>Trabajo práctico:</strong> armá un <em>cartel de recomendaciones</em> con tu reseña, la tapa dibujada y una calificación de 1 a 5 estrellas.",
     "<strong>Lección oral:</strong> presentá tu reseña a la familia en dos minutos, como un crítico de televisión.",
     "Escribí tres argumentos para recomendarle a un amigo tu libro favorito."],
    ["¿Cuáles son las partes de una reseña?", "¿Por qué una reseña no debe contar el final?", "Escribí una opinión con dos argumentos sobre una película que te guste."],
    ["mOhDVA7eS9E", "q3H-ouaI_1w"],
    bib("1 Pedro 3:15", "Presentar defensa", ["“Estad siempre preparados para presentar defensa con mansedumbre y reverencia ante todo el que os demande razón de la esperanza que hay en vosotros” (1 Pedro 3:15).",
        "Así como argumentamos una opinión, los cristianos podemos explicar con razones y con amabilidad por qué creemos en Jesús."],
        "Si un amigo te preguntara por qué creés en Jesús, ¿qué razones le darías?"))

S[19] = sem("Coherencia y cohesión: los conectores", "Coherencia y cohesión; recursos de cohesión (sinónimos, pronombres, elipsis); conectores",
    [("PL", 50, 51), ("CL", 37, 38)],
    ["Un texto es <strong>coherente</strong> cuando todas sus partes hablan del mismo tema, en un orden lógico y sin contradicciones. Es <strong>cohesivo</strong> cuando sus oraciones están bien conectadas entre sí.",
     "Para dar cohesión usamos <strong>sinónimos</strong> y <strong>pronombres</strong> para no repetir (<em>Belgrano… el general… él</em>), la <strong>elipsis</strong> (omitir lo que ya se sabe) y los <strong>conectores</strong>: "
     "de <strong>tiempo</strong> (<em>primero, luego, finalmente</em>), de <strong>causa</strong> (<em>porque, ya que</em>), de <strong>consecuencia</strong> (<em>por eso, entonces</em>), de <strong>oposición</strong> (<em>pero, sin embargo</em>) y de <strong>adición</strong> (<em>además, también</em>)."],
    ["Coherencia: un tema, en orden lógico.", "Cohesión: sinónimos, pronombres, elipsis y conectores.", "Conectores de tiempo, causa, consecuencia, oposición y adición."],
    [CARP + "resolvé «Coherencia y cohesión» (págs. 37 y 38).",
     "<strong>Cuadro:</strong> armá un cuadro con las cinco clases de conectores y tres ejemplos de cada una.",
     "Reescribí un texto con muchas repeticiones (que te dé un adulto) usando sinónimos, pronombres y conectores.",
     "Escribí la historia de José (Génesis 37–45) en un párrafo, usando conectores de tiempo."],
    ["¿Qué diferencia hay entre coherencia y cohesión?", "Uní con un conector: <em>Llovió toda la noche. El río creció.</em>", "Escribí tres sinónimos que puedan reemplazar a <em>Jesús</em> en un texto (por ejemplo, <em>el Maestro</em>)."],
    ["1b4zfLc5M54", "jGOIBDeWz3U"],
    bib("Génesis 50:20 · Romanos 8:28", "Dios une los hechos de la historia", ["José le dijo a sus hermanos: “Vosotros pensasteis mal contra mí, mas Dios lo encaminó a bien” (Génesis 50:20).",
        "“A los que aman a Dios, todas las cosas les ayudan a bien” (Romanos 8:28). Así como los conectores dan sentido a un texto, Dios da sentido a todo lo que nos pasa."],
        "¿Recordás algo que parecía malo y después Dios usó para bien?"))

S[20] = sem("Prefijos y sufijos", "Formación de palabras: raíz, prefijos y sufijos; familias de palabras; repaso del capítulo",
    [("PL", 52, 53), ("CL", 39, 40), ("YA", 29, 33)],
    ["Muchas palabras se forman agregando partes a una <strong>raíz</strong>. Los <strong>prefijos</strong> van adelante y cambian el significado: <em>des-</em> (negación: <em>deshacer</em>), <em>re-</em> (repetición: <em>releer</em>), "
     "<em>pre-</em> (antes: <em>prehistoria</em>), <em>sub-</em> (debajo: <em>submarino</em>), <em>in-/im-</em> (negación: <em>imposible</em>).",
     "Los <strong>sufijos</strong> van al final: <em>-ito, -ita</em> (diminutivos), <em>-ón, -azo</em> (aumentativos), <em>-ero, -ista</em> (oficios: <em>panadero, dentista</em>), <em>-dad</em> (cualidad: <em>bondad</em>). "
     "Las palabras con la misma raíz forman una <strong>familia de palabras</strong> (<em>pan, panadero, panadería, empanada</em>)."],
    ["Prefijos: des-, re-, pre-, sub-, in-/im-.", "Sufijos: -ito, -ón, -ero, -ista, -dad.", "Familia de palabras: misma raíz."],
    [CARP + "resolvé «Prefijos y sufijos» (págs. 39 y 40).",
     "Leé en <em>Yo amo aprender 5</em> «Las palabras bajo la lupa II» y resolvé las actividades de formación de palabras.",
     "<strong>Árbol de palabras:</strong> dibujá un árbol con una raíz (<em>luz, mar, flor</em>) y en las ramas, palabras de su familia.",
     "Inventá tres palabras nuevas con prefijos y sufijos y explicá qué significarían.",
     "Resolvé el «Repasando, ando…» del capítulo 5 (pág. 53)."],
    ["Escribí cinco palabras con prefijos y cinco con sufijos.", "Armá la familia de: pan, mar, luz.", "¿Qué significan <em>releer, deshacer, submarino</em>?"],
    ["CFOB_zJ1_DQ", "zVyO57lKFzc"],
    bib("2 Corintios 5:17", "Hechos nuevos", ["“De modo que si alguno está en Cristo, nueva criatura es; las cosas viejas pasaron; he aquí todas son hechas nuevas” (2 Corintios 5:17).",
        "Así como un prefijo transforma una palabra (<em>hacer</em> → <em>rehacer</em>), Jesús transforma la vida de quien confía en Él."],
        "¿Qué significa ser una «nueva criatura» en Cristo?"))

# Capítulo 6 · El texto teatral (PL 54-65 · CL 43-50)
S[21] = sem("Leer teatro: «Un pequeño paso para un hombre»", "Leer un texto teatral de Patricia Suárez; lectura comprensiva",
    [("PL", 54, 59)],
    ["El <strong>texto teatral</strong> se escribe para ser <strong>representado</strong> por actores frente a un público. No tiene narrador: la historia avanza con los <strong>parlamentos</strong> de los personajes. "
     "Esta semana leemos «Un pequeño paso para un hombre», de <strong>Patricia Suárez</strong>, una obra sobre la llegada del hombre a la Luna en 1969.",
     "Al leer teatro conviene repartir los personajes entre varios lectores y prestar atención a las <strong>acotaciones</strong>, que indican cómo actuar, dónde están los personajes y qué gestos hacen."],
    ["El texto teatral se escribe para representarse.", "No hay narrador: hablan los personajes (parlamentos).", "Acotaciones: indicaciones para los actores."],
    ["<strong>Lectura dramatizada:</strong> leé la obra en familia, cada uno con un personaje, respetando las acotaciones.",
     "Resolvé la «Lectura comprensiva» (pág. 59).",
     "Investigá: ¿quiénes llegaron a la Luna en 1969? ¿Qué frase dijo Neil Armstrong?",
     "<strong>Collage:</strong> armá una lámina de la llegada a la Luna con fotos de la misión Apolo 11 y la frase de Armstrong."],
    ["¿Qué diferencia hay entre un cuento y un texto teatral?", "Copiá dos acotaciones de la obra y explicá qué indican.", "¿Qué significa la frase «Un pequeño paso para un hombre, un gran salto para la humanidad»?"],
    ["ry_Gl_uDH1k", "8ipyed7qwa4"],
    bib("Salmo 8:3-4", "Cuando veo tus cielos", ["“Cuando veo tus cielos, obra de tus dedos, La luna y las estrellas que tú formaste, Digo: ¿Qué es el hombre, para que tengas de él memoria?” (Salmo 8:3-4).",
        "Los astronautas del Apolo 8, en la Navidad de 1968, leyeron desde la órbita de la Luna Génesis 1:1: “En el principio creó Dios los cielos y la tierra”."],
        "¿Qué sentirías si vieras la Tierra desde la Luna? ¿Qué le dirías a Dios?"))

S[22] = sem("El texto teatral y la puesta en escena", "Teoría literaria: estructura de la obra (actos, escenas, cuadros); acotaciones; la puesta en escena; taller de escritura",
    [("PL", 60, 61), ("CL", 43, 44)],
    ["La obra de teatro se divide en <strong>actos</strong> (grandes partes), <strong>escenas</strong> (cambian cuando entra o sale un personaje) y a veces <strong>cuadros</strong> (cambia el escenario). "
     "Al principio aparece la lista de <strong>personajes</strong>. Las <strong>acotaciones</strong> van entre paréntesis o en cursiva.",
     "La <strong>puesta en escena</strong> es todo lo que hace falta para representar la obra: actores, director, escenografía, vestuario, maquillaje, iluminación, música y sonido."],
    ["Actos, escenas y cuadros.", "Parlamentos y acotaciones.", "Puesta en escena: escenografía, vestuario, luces, sonido."],
    [CARP + "hacé el «Taller de escritura»: escribí una escena teatral (págs. 43 y 44). Si el libro propone una situación escolar, ambientala en tu casa, en una plaza o en un viaje en familia.",
     "<strong>Trabajo práctico:</strong> representá tu escena con hermanos o primos: armen la escenografía con cajas, el vestuario con ropa de casa y graben la función.",
     "Dramatizá una historia bíblica corta (Zaqueo, Lucas 19:1-10) escribiendo los parlamentos y las acotaciones.",
     "Diseñá el afiche de tu obra con título, autor, actores, día y lugar."],
    ["¿Qué diferencia hay entre un acto y una escena?", "Nombrá cinco elementos de la puesta en escena.", "Escribí cuatro parlamentos de la historia de Zaqueo con una acotación."],
    ["Pf2u-yWv4rU", "OdzNr0pzoC0"],
    bib("Lucas 19:1-10", "Zaqueo baja del árbol", ["Zaqueo, el jefe de los cobradores de impuestos, subió a un sicómoro para ver a Jesús. Jesús lo vio y le dijo: “Zaqueo, date prisa, desciende, porque hoy es necesario que pose yo en tu casa” (Lucas 19:5).",
        "Zaqueo cambió: devolvió lo que había robado. Jesús dijo: “El Hijo del Hombre vino a buscar y a salvar lo que se había perdido” (Lucas 19:10)."],
        "¿Qué cambió en Zaqueo después de encontrarse con Jesús?"))

S[23] = sem("Oraciones bimembres y unimembres", "La oración; oraciones bimembres (sujeto y predicado) y unimembres; tipos de sujeto",
    [("PL", 62, 63), ("CL", 45, 46), ("YA", 100, 103)],
    ["La <strong>oración</strong> es una palabra o grupo de palabras que tiene sentido completo, empieza con mayúscula y termina en punto. Las <strong>bimembres</strong> se pueden dividir en <strong>sujeto</strong> (de quién se habla) y <strong>predicado</strong> (lo que se dice del sujeto): "
     "<em>[Los astronautas] [llegaron a la Luna]</em>. Las <strong>unimembres</strong> no se pueden dividir: <em>¡Qué noche!</em>, <em>Llueve</em>, <em>Prohibido pasar</em>.",
     "El sujeto puede ser <strong>expreso simple</strong> (un núcleo: <em>Pedro corre</em>), <strong>expreso compuesto</strong> (dos o más núcleos: <em>Pedro y Juan corren</em>) o <strong>tácito</strong> (no está escrito, pero se sabe por el verbo: <em>Corremos</em> → nosotros)."],
    ["Bimembre: sujeto + predicado. Unimembre: no se divide.", "Sujeto expreso simple, expreso compuesto o tácito.", "El núcleo del sujeto es un sustantivo; el del predicado, un verbo."],
    [CARP + "resolvé «Oraciones bimembres y unimembres» (págs. 45 y 46).",
     "Leé en <em>Yo amo aprender 5</em> «La oración» y resolvé las actividades.",
     "Buscá en un diario o revista cinco oraciones unimembres (títulos, carteles) y cinco bimembres; pegalas y analizalas.",
     "Analizá tres oraciones de tu obra de teatro: marcá sujeto, predicado y sus núcleos."],
    ["Escribí tres oraciones unimembres y tres bimembres.", "Analizá: <em>Pedro y Andrés dejaron sus redes.</em>", "¿Qué es un sujeto tácito? Escribí un ejemplo."],
    ["9sIyWoR6SlU", "W9vn4PU7e9Y"],
    bib("Mateo 4:18-20", "Venid en pos de mí", ["“Andando Jesús junto al mar de Galilea, vio a dos hermanos, Simón, llamado Pedro, y Andrés su hermano, que echaban la red en el mar” (Mateo 4:18).",
        "Jesús les dijo: “Venid en pos de mí, y os haré pescadores de hombres. Ellos entonces, dejando al instante las redes, le siguieron” (Mateo 4:19-20)."],
        "¿Qué tuvieron que dejar Pedro y Andrés para seguir a Jesús? ¿Qué significa seguirlo hoy?"))

S[24] = sem("Usos de c, s y z", "Reglas de c, s y z; plural de palabras terminadas en z; homófonos; repaso del capítulo",
    [("PL", 64, 65), ("CL", 47, 48), ("YA", 104, 105)],
    ["Se escriben con <strong>c</strong>: los plurales de palabras terminadas en <em>z</em> (<em>luz → luces, pez → peces</em>), los verbos terminados en <em>-cir, -ducir</em> (<em>conducir</em>) y los sustantivos terminados en <em>-ción</em> cuando vienen de palabras con <em>-to, -do, -tor</em> (<em>canto → canción</em>). "
     "Con <strong>s</strong>: los adjetivos terminados en <em>-oso, -osa</em> (<em>hermoso</em>) y las terminaciones <em>-sión</em> de palabras con <em>-so, -sor, -sivo</em> (<em>confeso → confesión</em>). Con <strong>z</strong>: los aumentativos <em>-azo, -aza</em> y los sustantivos en <em>-ez, -eza</em> (<em>vejez, belleza</em>).",
     "Las palabras <strong>homófonas</strong> suenan igual pero se escriben distinto y significan otra cosa: <em>casa / caza, cocer / coser, ves / vez</em>."],
    ["c: plural de z (luces), -cir, -ducir, -ción.", "s: -oso, -osa, -sión. z: -azo, -ez, -eza.", "Homófonos: suenan igual, se escriben distinto."],
    [CARP + "resolvé «Usos de c, s y z» (págs. 47 y 48).",
     "Leé en <em>Yo amo aprender 5</em> «Palabras que suenan igual» y resolvé las actividades.",
     "<strong>Juego:</strong> escribí cinco pares de homófonos y armá oraciones divertidas con cada par.",
     "Resolvé el «Repasando, ando…» del capítulo 6 (pág. 65)."],
    ["Escribí el plural de: luz, pez, nariz, lápiz.", "Escribí tres palabras con -oso y tres con -eza.", "Explicá la diferencia: casa / caza, coser / cocer."],
    ["Z6uotoxBRRY", "SzrX2ZmY818"],
    bib("Juan 8:12", "La luz del mundo", ["Jesús dijo: “Yo soy la luz del mundo; el que me sigue, no andará en tinieblas, sino que tendrá la luz de la vida” (Juan 8:12).",
        "<em>Luz</em> se escribe con z, pero su plural es <em>luces</em>. Jesús también nos llama a ser luces: “Vosotros sois la luz del mundo” (Mateo 5:14)."],
        "¿Cómo podés ser una luz para otros esta semana?"))

# ------------------------------------------------------------------ Unidad 4 · Poesías y vidas que inspiran
# Capítulo 7 · La poesía (PL 66-75 · CL 51-58)
S[25] = sem("Leer poemas", "Leer «Libros en aprietos», de María Martín, y «Como Gepetto», de Roberta Iannamico; lectura comprensiva",
    [("PL", 66, 69), ("YA", 8, 17)],
    ["La <strong>poesía</strong> juega con las palabras: con su sonido, su ritmo y sus imágenes. Esta semana leemos dos poemas de autoras argentinas, «Libros en aprietos», de <strong>María Martín</strong>, "
     "y «Como Gepetto», de <strong>Roberta Iannamico</strong>, y en <em>Yo amo aprender 5</em>, caligramas y poemas de Fabián Sevilla.",
     "Los poemas se leen <strong>en voz alta</strong>, despacio, cuidando el ritmo y las pausas al final de cada verso. Una buena lectura en voz alta ayuda a descubrir la música que esconden."],
    ["La poesía juega con el sonido, el ritmo y las imágenes.", "Se lee en voz alta, con pausas al final del verso.", "Caligrama: poema que forma un dibujo con sus palabras."],
    ["Leé los poemas en voz alta y grabate. Escuchate y volvé a leer mejorando el ritmo.",
     "Resolvé la «Lectura comprensiva» (pág. 69).",
     "Leé los caligramas y poemas de <em>Yo amo aprender 5</em> y hacé tu propio <strong>caligrama</strong> con un versículo de la creación (por ejemplo, un árbol con el Salmo 1:3).",
     "Elegí un poema que te guste y aprendételo de memoria."],
    ["¿Cuál de los dos poemas te gustó más? ¿Por qué?", "Copiá los versos que más te gustaron.", "¿Qué es un caligrama?"],
    ["8jgjl4jANhQ", "dZPGpokTLew"],
    bib("Salmo 19:1-4", "Los cielos cuentan", ["“Los cielos cuentan la gloria de Dios, Y el firmamento anuncia la obra de sus manos” (Salmo 19:1). Los Salmos son poemas: el pueblo de Dios los cantaba y los oraba.",
        "La creación también es como un poema: “No hay lenguaje, ni palabras, Ni es oída su voz. Por toda la tierra salió su voz” (Salmo 19:3-4)."],
        "Si la creación fuera un poema, ¿qué verso escribirías vos sobre ella?"))

S[26] = sem("La poesía y sus recursos", "Teoría literaria: verso, estrofa, rima; recursos poéticos (comparación, metáfora, personificación, imagen sensorial, repetición); taller de escritura",
    [("PL", 70, 71), ("CL", 51, 52), ("YA", 18, 23)],
    ["El poema se escribe en <strong>versos</strong> (cada renglón) agrupados en <strong>estrofas</strong>. Puede tener <strong>rima consonante</strong> (coinciden vocales y consonantes desde la última vocal acentuada: <em>canción / corazón</em>), "
     "<strong>rima asonante</strong> (solo las vocales: <em>luna / pluma</em>) o ser <strong>verso libre</strong>.",
     "Los <strong>recursos poéticos</strong> embellecen el lenguaje: la <strong>comparación</strong> (<em>blanco como la nieve</em>), la <strong>metáfora</strong> (<em>las perlas de tu boca</em>), la <strong>personificación</strong> (<em>el viento canta</em>), "
     "las <strong>imágenes sensoriales</strong> (vista, oído, tacto, gusto, olfato) y la <strong>repetición</strong>."],
    ["Verso, estrofa, rima consonante y asonante.", "Comparación (como), metáfora, personificación.", "Imágenes sensoriales y repetición."],
    [CARP + "hacé el «Taller de escritura»: escribí tus propios poemas (págs. 51 y 52).",
     "Leé «¿Qué es la poesía?» y «Un muro de poesías» en <em>Yo amo aprender 5</em>.",
     "<strong>Cuadro:</strong> armá un cuadro con los recursos poéticos, su definición y un ejemplo de los poemas leídos.",
     "<strong>Trabajo práctico:</strong> armá un <em>muro de poesías</em> en tu casa: tus poemas pasados en limpio y decorados, con un código QR o un audio grabado con tu voz.",
     "<strong>Lección oral:</strong> recitá de memoria el poema que elegiste la semana pasada."],
    ["¿Qué es un verso? ¿Y una estrofa?", "Escribí un ejemplo de comparación, uno de metáfora y uno de personificación.", "¿Qué diferencia hay entre rima consonante y asonante?"],
    ["h29tgI_zDOY", "vunzhUk5hsg"],
    bib("Salmo 23", "Jehová es mi pastor", ["“Jehová es mi pastor; nada me faltará. En lugares de delicados pastos me hará descansar” (Salmo 23:1-2).",
        "David usa una <strong>metáfora</strong>: Dios es un pastor que cuida a sus ovejas. Jesús la retomó: “Yo soy el buen pastor” (Juan 10:11)."],
        "¿Qué otras metáforas usa la Biblia para hablar de Dios? (Pensá en Salmo 18:2 y Salmo 27:1)."))

S[27] = sem("El predicado: adverbio y circunstanciales", "Tipos de predicado (simple y compuesto); el adverbio; los complementos circunstanciales",
    [("PL", 72, 73), ("CL", 53, 54), ("YA", 92, 99)],
    ["El <strong>predicado</strong> puede ser <strong>simple</strong> (un solo núcleo verbal: <em>Los pájaros cantan</em>) o <strong>compuesto</strong> (dos o más verbos: <em>Los pájaros cantan y vuelan</em>).",
     "El <strong>adverbio</strong> modifica al verbo e indica <strong>lugar</strong> (<em>aquí, lejos</em>), <strong>tiempo</strong> (<em>hoy, ayer</em>), <strong>modo</strong> (<em>bien, rápidamente</em>), <strong>cantidad</strong> (<em>mucho, poco</em>), "
     "<strong>afirmación</strong> (<em>sí</em>), <strong>negación</strong> (<em>no</em>) o <strong>duda</strong> (<em>quizás</em>). Los <strong>circunstanciales</strong> son palabras o grupos de palabras que dicen <em>dónde, cuándo, cómo</em> o <em>con qué</em> sucede la acción: "
     "<em>Los pájaros cantan [c. de lugar: en el árbol] [c. de tiempo: al amanecer]</em>."],
    ["Predicado simple (un verbo) o compuesto (dos o más).", "Adverbios de lugar, tiempo, modo, cantidad, afirmación, negación y duda.", "Circunstanciales de lugar, tiempo, modo, compañía, instrumento, causa."],
    [CARP + "resolvé «Tipos de predicado. El adverbio y los circunstanciales» (págs. 53 y 54).",
     "Leé en <em>Yo amo aprender 5</em> «Adverbios y preposiciones» y resolvé las actividades.",
     "<strong>Cuadro:</strong> clases de adverbios con cinco ejemplos de cada una.",
     "Analizá tres oraciones de un poema que te guste: sujeto, predicado, núcleos y circunstanciales."],
    ["Escribí un predicado simple y uno compuesto.", "Analizá: <em>Jesús oraba de madrugada en el monte.</em>", "Escribí cinco adverbios de modo terminados en -mente."],
    ["5bpnW-WKqzY", "I5G8VfH36hk"],
    bib("Marcos 1:35", "De madrugada, en un lugar desierto", ["“Levantándose muy de mañana, siendo aún muy oscuro, salió y se fue a un lugar desierto, y allí oraba” (Marcos 1:35).",
        "Marcos usa circunstanciales para mostrar cuándo y dónde oraba Jesús. Jesús buscaba un tiempo y un lugar para hablar con su Padre."],
        "¿Cuándo y dónde podés tener tu momento para orar cada día?"))

S[28] = sem("Usos de g y j", "Reglas de g y j; repaso del capítulo",
    [("PL", 74, 75), ("CL", 55, 56)],
    ["Se escriben con <strong>g</strong>: las palabras que empiezan con <em>geo-</em> (tierra: <em>geografía</em>), las terminadas en <em>-gen, -gía, -gión, -gional</em> (<em>origen, magia, región</em>) "
     "y los verbos terminados en <em>-ger, -gir</em> (<em>proteger, elegir</em>), salvo <em>tejer</em> y <em>crujir</em>. Recordá que <em>gue, gui</em> llevan u muda, y <em>güe, güi</em> con diéresis cuando la u suena (<em>pingüino</em>).",
     "Se escriben con <strong>j</strong>: las palabras terminadas en <em>-aje, -eje</em> (<em>viaje, garaje</em>), en <em>-jero, -jera, -jería</em> (<em>extranjero, relojería</em>), "
     "y los verbos cuyo infinitivo no tiene g ni j pero en algunas formas suenan con j (<em>decir → dije, traer → trajo</em>)."],
    ["g: geo-, -gen, -gía, -gión, -ger, -gir.", "j: -aje, -eje, -jero, -jería; dije, trajo.", "gue, gui (u muda) y güe, güi (con diéresis)."],
    [CARP + "resolvé «Usos de g y j» (págs. 55 y 56).",
     "Escribí un poema de dos estrofas que use cinco palabras con g y cinco con j.",
     "<strong>Juego:</strong> buscá en el diccionario diez palabras con <em>geo-</em> y explicá qué significan.",
     "Resolvé el «Repasando, ando…» del capítulo 7 (pág. 75)."],
    ["Copiá las reglas de la g y de la j con ejemplos.", "Completá con g o j: via_e, prote_er, re_ión, extran_ero, di_e.", "Escribí tres palabras con güe o güi."],
    ["k_GiO_nkVUg", "foT4bGLjh_w"],
    bib("Génesis 1:1 · Juan 1:1-3", "En el origen", ["“En el principio creó Dios los cielos y la tierra” (Génesis 1:1). El <em>origen</em> de todo está en Dios.",
        "“En el principio era el Verbo… Todas las cosas por él fueron hechas” (Juan 1:1, 3). Jesús estaba en el origen de la creación."],
        "¿Por qué es importante saber que todo tiene su origen en Dios?"))

# Capítulo 8 · La biografía (PL 76-87 · CL 59-66)
S[29] = sem("Leer una biografía: Elsa Bornemann", "Leer la biografía de Elsa Bornemann; lectura comprensiva",
    [("PL", 76, 77), ("YA", 82, 87)],
    ["Una <strong>biografía</strong> cuenta la vida de una persona real: dónde y cuándo nació, cómo fue su infancia, qué hizo y por qué es recordada. Esta semana leemos la biografía de <strong>Elsa Bornemann</strong>, "
     "una de las escritoras argentinas más queridas por los chicos, y en <em>Yo amo aprender 5</em>, las biografías de Rudyard Kipling y Horacio Quiroga.",
     "Las biografías se escriben en <strong>tercera persona</strong> y en orden <strong>cronológico</strong>, con fechas y lugares precisos, y usan muchos conectores de tiempo."],
    ["Biografía: la vida de una persona real contada por otro.", "Tercera persona y orden cronológico.", "Fechas, lugares y conectores de tiempo."],
    ["Leé la biografía y resolvé la «Lectura comprensiva» (pág. 77).",
     "Leé las biografías de Kipling y Quiroga en <em>Yo amo aprender 5</em>.",
     "<strong>Línea de tiempo:</strong> armá la línea de tiempo de la vida de Elsa Bornemann con cinco fechas importantes.",
     "<strong>Cuadro comparativo:</strong> Bornemann, Kipling y Quiroga: dónde nacieron, qué escribieron, qué tienen en común."],
    ["¿Qué es una biografía?", "¿Por qué Elsa Bornemann es recordada?", "Escribí tres conectores de tiempo que aparezcan en la biografía."],
    ["hfIwp6Zf1AQ", "umBx25Czlfk"],
    bib("Hebreos 11:1-8, 32-34", "Biografías de fe", ["Hebreos 11 es como un libro de biografías cortas: “Por la fe Abel… Por la fe Noé… Por la fe Abraham…”. Cuenta lo que hicieron personas que confiaron en Dios.",
        "“Y ¿qué más digo? Porque el tiempo me faltaría contando de Gedeón, de Barac, de Sansón, de Jefté, de David” (Hebreos 11:32)."],
        "Elegí una persona de Hebreos 11 y contá su historia en tres oraciones."))

S[30] = sem("La biografía y la autobiografía", "Teoría discursiva: estructura de la biografía; la autobiografía; taller: escribir mi autobiografía",
    [("PL", 78, 79), ("CL", 59, 60)],
    ["La biografía tiene una <strong>introducción</strong> (nombre, fecha y lugar de nacimiento), un <strong>desarrollo</strong> con los hechos más importantes en orden cronológico y un <strong>cierre</strong> (su muerte, su legado o por qué la recordamos).",
     "En la <strong>autobiografía</strong>, la persona cuenta <strong>su propia vida</strong>, en <strong>primera persona</strong> (<em>Nací en…, Cuando tenía seis años…</em>). Además de los hechos, cuenta sus recuerdos, sentimientos y aprendizajes."],
    ["Biografía: introducción, desarrollo cronológico y cierre.", "Autobiografía: mi vida contada por mí, en primera persona.", "Recuerdos, sentimientos y aprendizajes."],
    [CARP + "hacé el «Taller de escritura»: escribí tu autobiografía (págs. 59 y 60).",
     "<strong>Entrevista:</strong> preguntales a tus padres o abuelos cómo fue el día en que naciste y qué recuerdan de tus primeros años. Usá esas respuestas en tu autobiografía.",
     "<strong>Trabajo práctico:</strong> armá un <em>libro de mi vida</em> con fotos o dibujos de cada etapa y tu autobiografía.",
     "Contá en un párrafo cómo Dios te cuidó en algún momento de tu vida."],
    ["¿Qué diferencia hay entre una biografía y una autobiografía?", "Escribí el primer párrafo de tu autobiografía.", "¿Qué es lo que más agradecés a Dios de tu vida hasta hoy?"],
    ["_Yg2WSKSKpQ", "ey6Ykkt6rYg"],
    bib("Salmo 139:13-16", "Dios escribió mis días", ["“Porque tú formaste mis entrañas; Tú me hiciste en el vientre de mi madre. Te alabaré; porque formidables, maravillosas son tus obras” (Salmo 139:13-14).",
        "“Mi embrión vieron tus ojos, Y en tu libro estaban escritas todas aquellas cosas Que fueron luego formadas” (Salmo 139:16). Dios conoce tu historia antes de que la escribas."],
        "¿Qué sentís al saber que Dios conoce toda tu vida y te formó con amor?"))

S[31] = sem("El objeto directo y la voz pasiva; técnicas de estudio", "El objeto directo; voz activa y voz pasiva; técnicas de estudio: notas al margen, síntesis, línea de tiempo y fichas",
    [("PL", 80, 81), ("CL", 61, 62), ("PL", 84, 87)],
    ["El <strong>objeto directo</strong> (od) es un modificador del verbo: indica <em>qué</em> o <em>a quién</em> afecta la acción. Para reconocerlo, se reemplaza por <em>lo, la, los, las</em>: "
     "<em>Elsa escribió [cuentos] → Elsa <u>los</u> escribió</em>.",
     "Una oración en <strong>voz activa</strong> (<em>Elsa Bornemann escribió «Socorro»</em>) se puede pasar a <strong>voz pasiva</strong>: el objeto directo pasa a ser sujeto, el verbo se forma con <em>ser</em> + participio "
     "y el antiguo sujeto aparece como complemento agente con <em>por</em>: <em>«Socorro» fue escrito por Elsa Bornemann</em>. Además, esta semana aprendemos <strong>técnicas de estudio</strong>: notas al margen, síntesis, línea de tiempo y fichas para exponer."],
    ["Objeto directo: se reemplaza por lo, la, los, las.", "Voz pasiva: od → sujeto + ser + participio + por (agente).", "Técnicas: notas al margen, síntesis, línea de tiempo, fichas."],
    [CARP + "resolvé «El objeto directo. La voz activa y la voz pasiva» (págs. 61 y 62).",
     "Leé «Técnicas de estudio» en el libro (págs. 84 a 87) y aplicalas a un tema de Ciencias Sociales: notas al margen, síntesis y línea de tiempo.",
     "Pasá a voz pasiva cinco oraciones sobre misioneros del <a href=\"#lectura\">circuito de lectura</a> (<em>William Carey tradujo la Biblia → La Biblia fue traducida por William Carey</em>).",
     "<strong>Lección oral:</strong> prepará fichas y exponé durante tres minutos sobre la vida de un misionero, con un mapa."],
    ["Marcá el od y reemplazalo por un pronombre: <em>Pablo escribió cartas.</em>", "Pasá a voz pasiva: <em>Los discípulos anunciaron el evangelio.</em>", "¿Qué técnica de estudio te resultó más útil? ¿Por qué?"],
    ["cedpllrk7-8", "NWVw51l-JTc"],
    bib("Juan 20:30-31 · 2 Timoteo 3:16", "La Palabra fue escrita", ["“Toda la Escritura es inspirada por Dios” (2 Timoteo 3:16). En voz pasiva: <em>La Escritura fue inspirada por Dios.</em>",
        "Juan dice por qué escribió su Evangelio: “Éstas se han escrito para que creáis que Jesús es el Cristo” (Juan 20:31)."],
        "¿Por qué Dios quiso que su Palabra quedara escrita?"))

S[32] = sem("Usos de ll e y; cierre del año", "Reglas de ll e y; repaso del capítulo; antología y cierre del circuito de lectura",
    [("PL", 82, 83), ("CL", 63, 64), ("PL", 88, 95)],
    ["Se escriben con <strong>ll</strong>: las palabras terminadas en <em>-illo, -illa</em> (<em>pasillo, ardilla</em>) y en <em>-ello, -ella</em> (<em>cabello, estrella</em>), y los verbos terminados en <em>-llir, -llar</em> (<em>bullir, callar</em>). "
     "Se escriben con <strong>y</strong>: las palabras terminadas en el sonido <em>i</em> después de vocal (<em>rey, hoy, muy</em>), las formas verbales que no tienen ll ni y en el infinitivo (<em>creer → creyó, oír → oyendo</em>) "
     "y la conjunción <em>y</em>.",
     "Para cerrar el año, elegí un texto de la <strong>Antología</strong> del libro y terminá el último libro del <a href=\"#lectura\">circuito de lectura</a>. ¡Leíste ocho libros este año!"],
    ["ll: -illo, -illa, -ello, -ella, -llir, -llar.", "y: final después de vocal (rey, hoy); creyó, oyendo.", "Seguí leyendo: la lectura es un hábito para toda la vida."],
    [CARP + "resolvé «Usos de ll e y» (págs. 63 y 64) y el «Paradigma verbal» del final de la carpeta.",
     "Leé un texto de la «Antología» (págs. 88 a 95) y escribí su reseña.",
     "<strong>Feria del libro en casa:</strong> armá una mesa con los libros que leíste este año, sus reseñas y tus dibujos, e invitá a la familia a recorrerla.",
     "<strong>Lección oral final:</strong> contá cuál fue tu libro favorito del año y por qué lo recomendarías.",
     "Resolvé el «Repasando, ando…» del capítulo 8 (pág. 83)."],
    ["Escribí cinco palabras con ll y cinco con y.", "Completá con ll o y: estre_a, re_, cre_ó, pasi_o, ho_.", "¿Qué libro del circuito te gustó más? ¿Qué aprendiste de él?"],
    ["e6Ce4P0g2t4", "y4v2LsOmPgs"],
    bib("Juan 20:31 · Juan 1:1, 14", "Para que creáis", ["Juan explica por qué escribió su Evangelio: “Pero éstas se han escrito para que creáis que Jesús es el Cristo, el Hijo de Dios, y para que creyendo, tengáis vida en su nombre” (Juan 20:31).",
        "“En el principio era el Verbo… Y aquel Verbo fue hecho carne, y habitó entre nosotros” (Juan 1:1, 14). Jesús es la Palabra de Dios."],
        "Este año aprendiste a leer y escribir mejor. ¿Cómo vas a usar ese regalo para conocer más a Jesús?"))

IMAGENES = {
    1: ("Full Moon Luc Viatour.jpg", "La Luna llena", "La <strong>Luna</strong>, escenario del cuento realista «En la Luna», de Silvia Schujer."),
    5: ("Microphone U87.jpg", "Un micrófono", "Un <strong>micrófono</strong>: para grabar una entrevista y después transcribirla."),
    13: ("Origami-crane.jpg", "Una grulla de origami", "Una <strong>grulla de origami</strong>, el arte japonés de plegar papel."),
    21: ("Aldrin Apollo 11 original.jpg", "Buzz Aldrin en la Luna", "<strong>Buzz Aldrin</strong> camina sobre la Luna en 1969, durante la misión Apolo 11."),
    25: ("Gutenberg Bible, Lenox Copy, New York Public Library, 2009. Pic 01.jpg", "La Biblia de Gutenberg", "La <strong>Biblia de Gutenberg</strong>, el primer gran libro impreso. Los Salmos son los poemas más antiguos que todavía se cantan."),
    29: ("Gutenberg press.png", "La imprenta de Gutenberg", "La <strong>imprenta</strong> permitió que libros y biografías llegaran a millones de personas."),
}

# ---------------------------------------------------------------- circuito de lectura anual (anexo)
WS = "https://es.wikisource.org/wiki/"
YT = "https://www.youtube.com/watch?v="


def _v(id_, txt):
    return f'<a href="{YT}{id_}" target="_blank" rel="noopener">{txt}</a>'


CIRCUITO = [
    dict(id="lectura-1", semanas=(1, 4), titulo="La silla de plata", autor="C. S. Lewis (1898-1963) · Las crónicas de Narnia",
         tipo="Novela de fantasía cristiana", enlace=None,
         desc="Eustace y su compañera Jill son llamados por Aslan a Narnia con una misión: encontrar al príncipe Rilian, desaparecido hace diez años. Aslan le da a Jill cuatro señales para que las recuerde y las repita cada día. "
              "Con la ayuda del sombrío pero fiel Charcosombrío, atraviesan tierras de gigantes y un reino subterráneo, y aprenden que obedecer las señales de Aslan es lo más importante, aunque no entiendan todo.",
         actividad="Copiá las cuatro señales de Aslan y relacionalas con Deuteronomio 6:6-9 (repetir y recordar la Palabra de Dios). Dibujá el mapa del viaje y escribí una <strong>reseña</strong> del libro."),
    dict(id="lectura-2", semanas=(5, 8), titulo="George Müller: el guardián de los huérfanos de Bristol", autor="Janet y Geoff Benge · Héroes cristianos de ayer y de hoy",
         tipo="Biografía de un hombre de oración", enlace=None,
         desc="George Müller (1805-1898) fue un joven alemán rebelde que conoció a Cristo y se fue a vivir a Inglaterra. En Bristol abrió hogares para más de diez mil huérfanos sin pedir nunca dinero a nadie: solo oraba. "
              "Muchas veces no había comida para el desayuno… y Dios la proveía a último momento. Anotaba cada respuesta a la oración: ¡fueron miles!",
         actividad="<strong>Entrevista imaginaria:</strong> preparale cinco preguntas a George Müller y escribí sus respuestas. Empezá un <em>cuaderno de oración</em> donde anotes pedidos y respuestas. Video: "
                   + _v("OdP5Iw1JoCI", "Historia de George Müller para niños") + "."),
    dict(id="lectura-3", semanas=(9, 12), titulo="Fábulas", autor="Félix María de Samaniego (1745-1801)",
         tipo="Fábulas en verso · dominio público", enlace=(WS + "F%C3%A1bulas_de_Samaniego", "Leer o descargar en Wikisource"),
         desc="Samaniego escribió más de ciento cincuenta fábulas en verso para enseñar a los chicos: «La cigarra y la hormiga», «La lechera», «El león y el ratón», «Las moscas»… "
              "Cada una termina con una moraleja. Acompañan el capítulo 3, «El cuento con enseñanza».",
         actividad="Elegí cinco fábulas y armá un <strong>cuadro</strong>: título, personajes, defecto o virtud, moraleja y un versículo de Proverbios que enseñe lo mismo. Aprendete una de memoria."),
    dict(id="lectura-4", semanas=(13, 16), titulo="El sobrino del mago", autor="C. S. Lewis · Las crónicas de Narnia",
         tipo="Novela de fantasía cristiana", enlace=None,
         desc="Digory y Polly, dos chicos de Londres, son enviados a otros mundos por los anillos mágicos del tío Andrew. Sin querer despiertan a la malvada reina Jadis y la llevan a un mundo vacío… justo cuando Aslan está "
              "creando Narnia con su canto. Es la historia del comienzo de Narnia, y acompaña el capítulo 4, «El cuento fantástico».",
         actividad="Compará la creación de Narnia con Génesis 1 en un <strong>cuadro comparativo</strong>. ¿Qué tentación vence Digory en el jardín? Relacionala con Génesis 3. Hacé un <strong>collage</strong> de la creación de Narnia."),
    dict(id="lectura-5", semanas=(17, 20), titulo="Mary Slessor: adelante en Calabar", autor="Janet y Geoff Benge · Héroes cristianos de ayer y de hoy",
         tipo="Biografía de una misionera", enlace=None,
         desc="Mary Slessor (1848-1915) trabajaba en una fábrica de Escocia desde los once años. Soñaba con ser misionera y a los 27 años viajó a Calabar, en Nigeria. Aprendió la lengua efik, vivió como la gente del lugar, "
              "rescató a cientos de bebés mellizos que eran abandonados por superstición y fue tan respetada que llegó a ser jueza de la región.",
         actividad="Ubicá Escocia y Nigeria en un planisferio. Escribí la <strong>reseña</strong> del libro y una <strong>línea de tiempo</strong> de su vida. Video: " + _v("ZxGs9QhuJG0", "Mary Slessor para niños") + "."),
    dict(id="lectura-6", semanas=(21, 24), titulo="El caballo y el muchacho", autor="C. S. Lewis · Las crónicas de Narnia",
         tipo="Novela de fantasía cristiana", enlace=None,
         desc="Shasta, un chico que vive como esclavo en Calormen, escapa con Bree, un caballo que habla. En el camino se encuentran con Aravis y su yegua Hwin, y descubren un plan para atacar Narnia. "
              "Al final, Shasta entiende que Aslan estuvo con él en cada momento del viaje, aunque él no lo supiera.",
         actividad="Elegí una escena y convertila en un <strong>texto teatral</strong> con parlamentos y acotaciones (como en el capítulo 6). Leé el Salmo 139:7-10: ¿cómo se relaciona con la historia de Shasta?"),
    dict(id="lectura-7", semanas=(25, 28), titulo="Eric Liddell: algo más grande que el oro", autor="Janet y Geoff Benge · Héroes cristianos de ayer y de hoy",
         tipo="Biografía de un atleta y misionero", enlace=None,
         desc="Eric Liddell (1902-1945) fue un corredor escocés que se negó a correr los 100 metros en los Juegos Olímpicos de París de 1924 porque la carrera era en domingo. Corrió los 400 metros… ¡y ganó el oro! "
              "Después fue misionero en China, donde enseñó, cuidó a los demás y murió en un campo de prisioneros durante la guerra, compartiendo su fe hasta el final.",
         actividad="Escribí un <strong>poema</strong> sobre Eric Liddell con una comparación y una metáfora (como en el capítulo 7). Leé Isaías 40:31 y 1 Corintios 9:24. Video: " + _v("6m3J40rwwsU", "Eric Liddell para niños") + "."),
    dict(id="lectura-8", semanas=(29, 32), titulo="William Carey: obligado a ir", autor="Janet y Geoff Benge · Héroes cristianos de ayer y de hoy",
         tipo="Biografía de un misionero", enlace=None,
         desc="William Carey (1761-1834) era un zapatero inglés que aprendió idiomas solo, leyendo mientras trabajaba. Llegó a la India en 1793 y pasó allí el resto de su vida: tradujo la Biblia a más de treinta lenguas, "
              "fundó escuelas y luchó contra costumbres crueles. Su frase fue: «Esperá grandes cosas de Dios; emprendé grandes cosas para Dios».",
         actividad="Escribí su <strong>biografía</strong> en una página, con introducción, desarrollo cronológico y cierre (como en el capítulo 8), y armá su <strong>línea de tiempo</strong>. Video: "
                   + _v("0Iyihtx4e6g", "William Carey para niños") + "."),
]


def _anexo():
    filas = "".join(f'<tr class="{"odd" if k % 2 == 0 else "even"}">\n<td>Semanas {c["semanas"][0]} a {c["semanas"][1]}</td>\n'
                    f'<td><a href="#{c["id"]}"><em>{c["titulo"]}</em></a></td>\n<td>{c["autor"]}</td>\n<td>{c["tipo"]}</td>\n</tr>\n'
                    for k, c in enumerate(CIRCUITO))
    html = ('<section id="circuito" class="level2">\n<h2>📖 Un libro para cada mes</h2>\n'
            "<p>Leer todos los días es lo que más ayuda a leer y a escribir mejor. Este circuito propone <strong>ocho lecturas</strong>, una cada cuatro semanas, que alternan "
            "<strong>tres novelas de Las crónicas de Narnia</strong>, de C. S. Lewis, <strong>cuatro biografías de cristianos</strong> que confiaron en Dios en lugares lejanos, "
            "y las <strong>Fábulas</strong> de Samaniego, un clásico en verso. Cada libro acompaña el género que se estudia en el capítulo de esas semanas. "
            "En 5.º grado lo ideal es <strong>leer solo 20 a 30 minutos por día</strong> y, una o dos veces por semana, leer juntos en voz alta y conversar. "
            "En 4.º grado se leyeron <em>El león, la bruja y el ropero</em>, <em>El príncipe Caspian</em> y <em>La travesía del Viajero del Alba</em>; si no los leíste, empezá por ellos.</p>\n"
            '<table>\n<thead>\n<tr class="header">\n<th>Cuándo</th>\n<th>Libro</th>\n<th>Autor</th>\n<th>Tipo</th>\n</tr>\n</thead>\n<tbody>\n'
            + filas + "</tbody>\n</table>\n"
            '<div class="recordar">\n<p>💡 ¿Dónde consigo los libros?</p>\n<ul>\n'
            "<li>Las <strong>Fábulas</strong> de Samaniego son de <strong>dominio público</strong>: se leen gratis en Wikisource, que también permite bajarlas en PDF o EPUB (botón «Descargar»).</li>\n"
            "<li><strong>Las crónicas de Narnia</strong> y las biografías de la colección <strong>Héroes cristianos de ayer y de hoy</strong> (Editorial JUCUM) tienen <strong>derechos de autor vigentes</strong>: "
            "no hay PDF gratuito legal. Se consiguen en librerías cristianas, en bibliotecas, en versión digital o prestados. Las biografías tienen videos, enlazados en cada libro.</li>\n"
            "<li>Para seguir leyendo: <em>La última batalla</em> (C. S. Lewis), <em>El progreso del peregrino</em> (adaptación para chicos de John Bunyan), <em>Cuentos de la selva</em> (Horacio Quiroga, en Wikisource) "
            "y otras biografías de la misma colección: Corrie ten Boom, Jim Elliot, Nate Saint o Allen Gardiner, el misionero de la Patagonia.</li>\n"
            "</ul>\n</div>\n</section>\n")
    for c in CIRCUITO:
        enlace = (f'<ul class="descargas">\n<li><a href="{c["enlace"][0]}" target="_blank" rel="noopener"><b>Libro libre</b> · {c["titulo"]}'
                  f'<small>{c["enlace"][1]} · dominio público</small></a></li>\n</ul>\n') if c["enlace"] else \
                 '<p><em>Se consigue en librerías, bibliotecas o prestado (tiene derechos de autor vigentes).</em></p>\n'
        html += (f'<section id="{c["id"]}" class="level2">\n<h2>Semanas {c["semanas"][0]} a {c["semanas"][1]} · <em>{c["titulo"]}</em></h2>\n'
                 f'<p><strong>{c["autor"]}</strong> · {c["tipo"]}</p>\n<p>{c["desc"]}</p>\n{enlace}'
                 f'<p><strong>Para hacer:</strong> {c["actividad"]}</p>\n</section>\n')
    html += ('<section id="ficha-lectura" class="level2">\n<h2>📝 Mi ficha de lectura</h2>\n'
             "<p>Completala en la carpeta cada vez que termines un libro:</p>\n<ol>\n"
             "<li><strong>Título, autor y editorial.</strong></li>\n<li><strong>Personajes principales:</strong> ¿quiénes son y cómo son? (tres adjetivos para cada uno).</li>\n"
             "<li><strong>Marco narrativo:</strong> ¿dónde y cuándo pasa la historia?</li>\n<li><strong>Resumen:</strong> situación inicial, conflicto y desenlace, en un párrafo cada uno.</li>\n"
             "<li><strong>La escena que más me gustó</strong>, con un dibujo o un collage.</li>\n"
             "<li><strong>Mirada bíblica:</strong> ¿qué enseñanza encontré? ¿Qué versículo se relaciona con el libro?</li>\n"
             "<li><strong>Mi reseña:</strong> de 1 a 5 estrellas ⭐, con dos argumentos para recomendarlo (o no).</li>\n</ol>\n"
             "<p>Al terminar cada biografía, prepará una <strong>lección oral</strong> de tres minutos: «Un héroe de la fe», con un mapa del país donde sirvió.</p>\n</section>\n")
    return html


MATERIA["anexo"] = dict(id="lectura", titulo="📖 Circuito de lectura anual", corto="📖 Circuito de lectura", color=4,
                        resumen="Un libro para cada mes: tres novelas de Narnia, cuatro biografías de cristianos que confiaron en Dios y las Fábulas de Samaniego, con actividades y una ficha de lectura.",
                        html=_anexo(), nav=[("circuito", "Un libro para cada mes"), ("ficha-lectura", "Ficha de lectura")])

for _c in CIRCUITO:
    for _n in range(_c["semanas"][0], _c["semanas"][1] + 1):
        S[_n]["actividades"] = S[_n]["actividades"] + [
            f'📖 <strong>Circuito de lectura:</strong> seguí leyendo <a href="#{_c["id"]}"><em>{_c["titulo"]}</em></a>, 20 a 30 minutos por día.']

SEMANAS = S
for _n, _img in IMAGENES.items():
    S[_n]["imagen"] = _img


def _ev(n, cap, p1, p2):
    return f"📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación» del capítulo {n}, «{cap}» (págs. {p1} y {p2})."


EVALUACIONES = {
    4: dict(tipo="mensual", n=1, titulo="Evaluación mensual 1", semanas=(1, 4),
        consignas=["<strong>Cuento realista:</strong> ¿qué es un cuento realista? Da dos características.",
                   "<strong>Narrador:</strong> reescribí con narrador protagonista: <em>Martín miró la Luna y pensó en su abuelo.</em>",
                   "<strong>Comunicación:</strong> identificá emisor, receptor, mensaje, código, canal y referente en una carta que te manda tu abuela contándote de su jardín.",
                   "<strong>Oraciones:</strong> escribí una oración interrogativa, una exclamativa y una desiderativa.",
                   "<strong>Acentuación:</strong> separá en sílabas, clasificá y poné tilde si hace falta: arbol, cancion, murcielago, poeta, Uruguay, maiz.",
                   _ev(1, "El cuento realista", 9, 10) + " Donde habla de la escuela, pensá en una situación familiar.",
                   "<strong>Mirada bíblica:</strong> ¿qué enseña la historia del buen samaritano?"],
        claves=["Personajes, lugares y hechos verosímiles; podría pasar en la realidad; no hay magia.", "Miré la Luna y pensé en mi abuelo.",
                "Emisor: la abuela · receptor: yo · mensaje: lo que cuenta · código: castellano escrito · canal: papel · referente: el jardín.",
                "Se valora el uso correcto de los signos.", "ár-bol (grave), can-ción (aguda), mur-cié-la-go (esdrújula), po-e-ta (hiato), U-ru-guay (triptongo), ma-íz (hiato con tilde).",
                "Se corrige con el capítulo 1 del libro de Polimanual.", "Que debemos amar y ayudar al prójimo, aunque sea distinto de nosotros."]),
    8: dict(tipo="mensual", n=2, titulo="Evaluación mensual 2", semanas=(5, 8),
        consignas=["<strong>Entrevista:</strong> nombrá las partes de una entrevista y las tres etapas para hacerla.",
                   "<strong>Preguntas:</strong> escribí dos preguntas cerradas y dos abiertas para entrevistar a un misionero.",
                   "<strong>Sustantivos:</strong> clasificá: Mendoza, alegría, rebaño, mesa, fe, Silvia.",
                   "<strong>Puntuación:</strong> agregá comas y puntos: <em>Juan mi primo vino a casa trajo pan leche y miel después nos fuimos a la plaza</em>",
                   _ev(2, "La entrevista", 17, 18) + " Donde nombra a alguien de la escuela, pensá en un familiar.",
                   "<strong>Mirada bíblica:</strong> ¿qué preguntas le hizo Nicodemo a Jesús? ¿Qué le respondió?"],
        claves=["Presentación, cuerpo (preguntas y respuestas) y cierre · antes, durante y después.", "Cerradas: se responden con sí/no o un dato · abiertas: invitan a contar.",
                "Mendoza (propio), alegría (común abstracto), rebaño (común colectivo), mesa (común concreto), fe (común abstracto), Silvia (propio).",
                "Juan, mi primo, vino a casa. Trajo pan, leche y miel. Después, nos fuimos a la plaza.",
                "Se corrige con el capítulo 2 del libro de Polimanual.", "Cómo nacer de nuevo · que hay que nacer del Espíritu, y que Dios amó al mundo y dio a su Hijo."]),
    12: dict(tipo="trimestral", n=3, titulo="Integradora del 1.er trimestre", semanas=(1, 12),
        consignas=["<strong>Géneros:</strong> armá un cuadro comparativo de cuento realista, entrevista y cuento con enseñanza: ¿es real o inventado?, ¿quién habla?, ¿para qué se escribe?",
                   "<strong>Escritura:</strong> escribí una fábula de un párrafo con dos animales, un diálogo con rayas y una moraleja.",
                   "<strong>Construcción sustantiva:</strong> analizá (núcleo, md, mi): <em>la vieja casa de mis abuelos</em>.",
                   "<strong>Sustantivos y adjetivos:</strong> escribí tres sustantivos abstractos y tres adjetivos gentilicios.",
                   "<strong>Ortografía:</strong> completá con b o v: canta_a, in_ierno, _lanco, sua_e, tam_or, _icicleta.",
                   "<strong>Comillas y paréntesis:</strong> escribí una oración con una cita entre comillas y un dato entre paréntesis.",
                   _ev(3, "El cuento con enseñanza", 25, 26),
                   "<strong>Lección oral:</strong> presentá la reseña de uno de los libros del circuito de lectura.",
                   "<strong>Mirada bíblica:</strong> copiá Mateo 5:37 y explicá qué significa cumplir la palabra."],
        claves=["Realista: inventado y verosímil, narrador, entretener · entrevista: real, entrevistador y entrevistado, conocer a una persona · con enseñanza: inventado o tradicional, narrador, dejar una lección.",
                "Se valoran el diálogo con rayas y la moraleja.", "N: casa · md: la, vieja · mi: de mis abuelos.", "Respuesta abierta (por ejemplo: amor, paz, fe · salteño, cordobés, chileno).",
                "cantaba, invierno, blanco, suave, tambor, bicicleta.", "Se valora el uso correcto de los signos.", "Se corrige con el capítulo 3 del libro de Polimanual.",
                "Se valoran la organización y los argumentos.", "«Sea vuestro hablar: Sí, sí; no, no»: decir la verdad y cumplir lo que prometemos."]),
    16: dict(tipo="mensual", n=4, titulo="Evaluación mensual 4", semanas=(13, 16),
        consignas=["<strong>Cuento fantástico:</strong> ¿qué lo diferencia del cuento realista y del maravilloso?",
                   "<strong>Marco narrativo:</strong> escribí el marco narrativo de «Origami».",
                   "<strong>Verbos:</strong> separá en raíz y desinencia y decí persona, número y tiempo: caminábamos, comieron, viviré.",
                   "<strong>Tilde diacrítica:</strong> completá: <em>¿Quieres un t_ ? — S_, gracias. Esto es para m_. _l vino con _l perro.</em>",
                   "<strong>Uso de h:</strong> escribí cinco palabras con hie-, hue- o hum-.",
                   _ev(4, "El cuento fantástico", 33, 34),
                   "<strong>Mirada bíblica:</strong> ¿qué diferencia hay entre un hecho fantástico y un milagro de Jesús?"],
        claves=["En el fantástico aparece algo extraño que rompe la realidad y genera duda; en el realista todo es posible; en el maravilloso la magia es normal.",
                "Lugar y tiempo de la historia (según la lectura).", "camin-ábamos (1.ª plural, pret. imperfecto), com-ieron (3.ª plural, pret. perfecto simple), viv-iré (1.ª singular, futuro).",
                "té · Sí · mí · Él · el.", "Por ejemplo: hielo, huevo, hueso, humo, humano.", "Se corrige con el capítulo 4 del libro de Polimanual.",
                "El hecho fantástico es inventado; el milagro de Jesús es una señal verdadera de quién es Él."]),
    20: dict(tipo="mensual", n=5, titulo="Evaluación mensual 5", semanas=(17, 20),
        consignas=["<strong>Reseña:</strong> nombrá las partes de una reseña y explicá por qué no se cuenta el final.",
                   "<strong>Argumentar:</strong> escribí tu opinión sobre un libro del circuito con dos argumentos.",
                   "<strong>Cohesión:</strong> reescribí sin repeticiones y con conectores: <em>Belgrano creó la bandera. Belgrano la hizo jurar. Belgrano la llevó al norte.</em>",
                   "<strong>Conectores:</strong> escribí un conector de causa, uno de consecuencia y uno de oposición.",
                   "<strong>Prefijos y sufijos:</strong> formá palabras: re + leer, des + hacer, pan + ero, bondad (marcá el sufijo).",
                   _ev(5, "La reseña", 41, 42),
                   "<strong>Mirada bíblica:</strong> ¿qué significa «examinadlo todo; retened lo bueno»?"],
        claves=["Título, presentación, resumen y valoración · para no arruinarle la sorpresa al lector.", "Se valora que dé razones y ejemplos.",
                "Por ejemplo: Belgrano creó la bandera. Luego la hizo jurar y, más tarde, el general la llevó al norte.", "Por ejemplo: porque · por eso · pero.",
                "releer, deshacer, panadero, bon-dad (-dad).", "Se corrige con el capítulo 5 del libro de Polimanual.", "Elegir con sabiduría y quedarse con lo bueno, a la luz de la Palabra."]),
    24: dict(tipo="trimestral", n=6, titulo="Integradora del 2.º trimestre", semanas=(13, 24),
        consignas=["<strong>Géneros:</strong> armá un cuadro comparativo de cuento fantástico, reseña y texto teatral: quién habla, para qué se escribe, cómo se organiza.",
                   "<strong>Teatro:</strong> escribí una escena de seis parlamentos con dos acotaciones.",
                   "<strong>Oraciones:</strong> analizá (sujeto, predicado, núcleos y tipo de sujeto): <em>Pedro y Andrés dejaron sus redes.</em> · <em>Seguimos a Jesús.</em>",
                   "<strong>Unimembres:</strong> escribí tres oraciones unimembres.",
                   "<strong>Ortografía:</strong> escribí el plural de luz, pez y lápiz; dos palabras con -oso y dos con -eza.",
                   "<strong>Verbos:</strong> conjugá <em>creer</em> en pretérito perfecto simple.",
                   _ev(6, "El texto teatral", 49, 50),
                   "<strong>Lección oral:</strong> representá en familia la escena que escribiste.",
                   "<strong>Mirada bíblica:</strong> contá qué cambió en Zaqueo después de encontrarse con Jesús."],
        claves=["Fantástico: narrador, entretener y crear duda · reseña: autor, informar y opinar · teatral: personajes, representar; actos y escenas.",
                "Se valoran el formato y las acotaciones.", "S. expreso compuesto (N: Pedro, Andrés) / P. (N: dejaron) · S. tácito (nosotros) / P. (N: seguimos).",
                "Por ejemplo: ¡Qué lindo! · Llueve. · Prohibido pasar.", "luces, peces, lápices · hermoso, famoso · belleza, tristeza.", "creí, creíste, creyó, creímos, creyeron.",
                "Se corrige con el capítulo 6 del libro de Polimanual.", "Se valoran la voz y la expresión.", "Devolvió lo que había robado y dio a los pobres: Jesús lo salvó."]),
    28: dict(tipo="mensual", n=7, titulo="Evaluación mensual 7", semanas=(25, 28),
        consignas=["<strong>Poesía:</strong> ¿qué es un verso, una estrofa y la rima? Da un ejemplo de rima consonante y otro de asonante.",
                   "<strong>Recursos:</strong> identificá el recurso: <em>El viento canta en los árboles.</em> · <em>Tus ojos son dos luceros.</em> · <em>Blanco como la nieve.</em>",
                   "<strong>Predicado:</strong> analizá: <em>Jesús oraba de madrugada en el monte.</em>",
                   "<strong>Adverbios:</strong> escribí un adverbio de lugar, uno de tiempo y uno de modo.",
                   "<strong>Ortografía:</strong> completá con g o j: via_e, prote_er, re_ión, extran_ero, di_e, ori_en.",
                   _ev(7, "La poesía", 57, 58),
                   "<strong>Mirada bíblica:</strong> ¿qué metáfora usa el Salmo 23 para hablar de Dios? ¿Qué significa?"],
        claves=["Verso: cada renglón · estrofa: grupo de versos · rima: coincidencia de sonidos al final (canción/corazón; luna/pluma).",
                "Personificación · metáfora · comparación.", "S. expreso simple (N: Jesús) / P. verbal simple (N: oraba; c. de tiempo: de madrugada; c. de lugar: en el monte).",
                "Por ejemplo: aquí · hoy · rápidamente.", "viaje, proteger, región, extranjero, dije, origen.", "Se corrige con el capítulo 7 del libro de Polimanual.",
                "Dios es mi pastor: me cuida, me guía y no me falta nada."]),
    32: dict(tipo="anual", n=8, titulo="Integradora anual", semanas=(1, 32),
        consignas=["<strong>Géneros del año:</strong> armá un cuadro con los ocho géneros que estudiaste (cuento realista, entrevista, cuento con enseñanza, cuento fantástico, reseña, texto teatral, poesía y biografía): para qué sirve cada uno y un ejemplo.",
                   "<strong>Biografía:</strong> escribí la biografía de un misionero del circuito de lectura con introducción, desarrollo y cierre.",
                   "<strong>Gramática:</strong> analizá: <em>William Carey tradujo la Biblia en la India.</em> Marcá el od y pasá la oración a voz pasiva.",
                   "<strong>Cohesión:</strong> escribí un párrafo sobre tu año con tres conectores distintos.",
                   "<strong>Ortografía:</strong> completá: estre_a (ll/y), re_ (ll/y), pa_aso (y/ll), cre_ó (y/ll), _ielo (h/–), lu_es (c/z).",
                   "<strong>Acentuación:</strong> poné tilde donde corresponda: <em>Él vino a mi casa y me dio un te; despues leimos la Biblia y oramos.</em>",
                   _ev(8, "La biografía", 65, 66),
                   "<strong>Lección oral:</strong> presentá en la feria del libro en casa tu libro favorito del año.",
                   "<strong>Mirada bíblica:</strong> ¿para qué escribió Juan su Evangelio? (Juan 20:31)."],
        claves=["Se valora que distinga el propósito de cada género.", "Se valoran el orden cronológico, la tercera persona y los conectores.",
                "S. expreso simple (N: William Carey) / P. (N: tradujo; od: la Biblia; c. de lugar: en la India) · La Biblia fue traducida por William Carey en la India.",
                "Se valora el uso de conectores variados.", "estrella, rey, payaso, creyó, hielo, luces.", "Él vino a mi casa y me dio un té; después leímos la Biblia y oramos.",
                "Se corrige con el capítulo 8 del libro de Polimanual.", "Se valoran la organización y la expresión.", "Para que creamos que Jesús es el Cristo, el Hijo de Dios, y tengamos vida en su nombre."]),
}
