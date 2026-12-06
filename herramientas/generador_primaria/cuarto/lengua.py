"""Lengua (Prácticas del Lenguaje) · 4.º grado · 32 semanas + anexo «Circuito de lectura anual» (datos para generar.py).

Libros: PL = Polimanual Miniaturas 4 · Prácticas del Lenguaje, libro de estudio (págs. impresas; PDF = +2), 8 capítulos ·
CL = Polimanual Miniaturas 4 · Carpeta de actividades de Lengua (PDF = +2): cada capítulo ocupa 8 páginas desde 3, 11, 19, 27, 35,
43, 51 y 59: Taller de escritura (2), Sobre el lenguaje (2), Ortografía (2) y Evaluación (2) ·
YA = Yo amo aprender 4 (PDF = +3), como complemento.
Cada capítulo se trabaja en 4 semanas: lectura · el género (y el taller de escritura) · sobre el lenguaje · ortografía y repaso.
Se omite de YA «Instrucciones para hechizar». Citas bíblicas: Reina-Valera 1960.
"""

MATERIA = dict(
    clave="lengua", archivo="lengua.html", nombre="Lengua", icono="📚",
    titulo="Lengua 4", hero_h1="Lectores y escritores en camino",
    hero_p="Cuentos, leyendas, noticias, historietas, textos que enseñan, obras de teatro, poesías y cartas: un año para leer mucho, escribir mejor y conocer más a Dios, que nos habló por su Palabra.",
    deco="📚✏️🦊",
    paleta=[("#ff6b6b", "#ffe3e3"), ("#4dabf7", "#e7f5ff"), ("#40c057", "#ebfbee"), ("#9775fa", "#f3f0ff"), ("#ff922b", "#fff4e6")],
    intro_texto=[
        "Este año vamos a leer cuentos de autor, leyendas, noticias, historietas, textos expositivos e instructivos, obras de teatro, poesías y cartas. "
        "Vamos a escribir nuestros propios textos, a revisarlos y a corregirlos, y a aprender cómo funciona nuestra lengua: sustantivos, adjetivos, verbos, "
        "oraciones y las reglas de ortografía que nos ayudan a escribir con claridad.",
        "Dios es un Dios que habla: creó el mundo con su palabra y nos dejó la Biblia escrita. Jesús mismo es llamado «el Verbo», la Palabra de Dios (Juan 1:1). "
        "Por eso leer y escribir bien es un regalo: nos permite conocer a Dios en su Palabra y usar nuestras palabras para bendecir a los demás (Efesios 4:29).",
    ],
    rutina=("<p>El año tiene <strong>32 semanas</strong>. En Lengua conviene trabajar <strong>un rato todos los días</strong> (40 a 50 minutos) y además <strong>leer 20 minutos</strong> del circuito de lectura:</p>\n<ol>\n"
            "<li><strong>Lunes:</strong> leer «📖 Para leer» y las páginas del <strong>libro de estudio</strong>; mirar el video.</li>\n"
            "<li><strong>Martes y miércoles:</strong> resolver las páginas de la <strong>carpeta de actividades de Polimanual</strong> y de <em>Yo amo aprender 4</em> que indica la semana.</li>\n"
            "<li><strong>Jueves:</strong> hacer las «✏️ Actividades»: escrituras, cuadros, collages, entrevistas y trabajos prácticos.</li>\n"
            "<li><strong>Viernes:</strong> responder «📝 Para escribir en la carpeta», dar la <strong>lección oral</strong> y conversar la «🕊️ Mirada bíblica».</li>\n</ol>\n"
            "<p>Tené siempre a mano un <strong>diccionario</strong> y una <strong>Biblia</strong>. Cuando una consigna del libro diga «tus compañeros» o «el aula», hacela con un familiar. "
            "Corregí la ortografía de lo que escribís con el diccionario antes de pasarlo en limpio.</p>"),
    anteojos=["Las palabras como regalo de Dios, que creó el mundo hablando y nos habló en la Biblia",
              "La mentira, las palabras que hieren y las historias que confunden lo bueno con lo malo",
              "Jesús, la Palabra hecha hombre, que habla verdad y da vida",
              "Usar las palabras para decir la verdad, animar a otros y contar lo que Dios hizo"],
    unidades=[
        dict(id="u1", titulo="Cuentos y leyendas", corto="Cuentos y leyendas",
             resumen="El cuento de autor y la leyenda; la comunicación; texto, párrafo y oración; reglas de tildación, diptongo y hiato.",
             versiculo=("Manzana de oro con figuras de plata Es la palabra dicha como conviene", "Proverbios 25:11"),
             semanas=list(range(1, 9))),
        dict(id="u2", titulo="Noticias e historietas", corto="Noticias e historietas",
             resumen="La noticia y sus partes; coherencia, cohesión y conectores; sinónimos y antónimos; la historieta; el sustantivo; b y v, plural en z, aumentativos y diminutivos.",
             versiculo=("¡Cuán hermosos son sobre los montes los pies del que trae alegres nuevas, del que anuncia la paz!", "Isaías 52:7"),
             semanas=list(range(9, 17))),
        dict(id="u3", titulo="Textos que enseñan y textos para representar", corto="Expositivos y teatro",
             resumen="Textos expositivos e instructivos; técnicas de estudio; el adjetivo y el artículo; la coma; el texto teatral; el verbo y sus tiempos; la tilde en los monosílabos.",
             versiculo=("Lámpara es a mis pies tu palabra, Y lumbrera a mi camino", "Salmo 119:105"),
             semanas=list(range(17, 25))),
        dict(id="u4", titulo="Poesías y cartas", corto="Poesías y cartas",
             resumen="La poesía y sus recursos; oraciones bimembres y unimembres; uso de la g y de los signos ¿? ¡!; la carta y el correo electrónico; sujeto, predicado y adverbio; la h y las familias de palabras.",
             versiculo=("Cantad a Jehová cántico nuevo; Cantad a Jehová, toda la tierra", "Salmo 96:1"),
             semanas=list(range(25, 33))),
    ],
)

from grado import descargas_area  # noqa: E402  (grado.py está en la misma carpeta)
MATERIA["descargas"] = descargas_area("lengua")
MATERIA["descargas_texto"] = "Los libros que usamos en Lengua este año: el libro de estudio y la carpeta de actividades de Polimanual Miniaturas 4, y los complementos. Las novelas del circuito de lectura están en el anexo."

S = {}


def sem(titulo, tema, libro, leer, recordar, actividades, carpeta, videos, biblia):
    return dict(titulo=titulo, tema=tema, libro=libro, leer=leer, recordar=recordar, actividades=actividades,
                carpeta=carpeta, videos=videos, biblia=biblia)


def bib(ref, titulo, texto, conversar):
    return dict(ref=ref, titulo=titulo, texto=texto, conversar=conversar)


CARP = "📒 <strong>Carpeta de actividades de Polimanual:</strong> "

# ------------------------------------------------------------------ Unidad 1 · Cuentos y leyendas
# Capítulo 1 · El cuento de autor (PL 8-17 · CL 3-10)
S[1] = sem("El cuento de autor: «El zorro y las nubes»", "Leer un cuento de autor; personajes, lugar, tiempo y secuencia de hechos",
    [("PL", 8, 11), ("YA", 8, 13)],
    ["Un <strong>cuento de autor</strong> es una narración breve inventada por un escritor que conocemos: sabemos su nombre y que lo escribió él. "
     "Esta semana leemos «El zorro y las nubes», de <strong>Gustavo Roldán</strong>, un escritor argentino que llenó sus cuentos de animales del monte chaqueño que hablan, discuten y se ayudan.",
     "Todo cuento tiene <strong>personajes</strong> (quiénes participan), un <strong>lugar</strong> y un <strong>tiempo</strong> (dónde y cuándo pasa), y una <strong>secuencia de hechos</strong>: "
     "una situación inicial, un conflicto o problema, y una resolución."],
    ["Cuento de autor: tiene un autor conocido que lo inventó y lo firmó.", "Estructura: situación inicial → conflicto → resolución.", "Personajes principales y secundarios."],
    ["Leé el cuento en voz alta con un familiar: uno lee la voz del narrador y otro las voces de los animales.",
     "<strong>Cuadro de personajes:</strong> armá un cuadro con tres columnas: personaje · cómo es (dos adjetivos) · qué hace en el cuento.",
     "Leé en <em>Yo amo aprender 4</em> el comienzo de <em>Bichonario</em> y elegí tu bicho favorito.",
     "<strong>Collage:</strong> recortá de revistas o dibujá animales del monte argentino (zorro, quirquincho, tatú, ñandú) y armá la escena del cuento."],
    ["¿Quién escribió «El zorro y las nubes»? ¿Qué otros cuentos de él conocés?", "Escribí la situación inicial, el conflicto y la resolución del cuento.", "¿Qué personaje te pareció más interesante? ¿Por qué?"],
    ["2_YIchvFp0g", "EM4X31MV-gU"],
    bib("Mateo 13:34 · Lucas 15:3-7", "Jesús contaba historias", ["“Todo esto habló Jesús por parábolas a la gente, y sin parábolas no les hablaba” (Mateo 13:34). Jesús contaba historias cortas —la oveja perdida, el sembrador, el buen samaritano— para enseñar verdades de Dios.",
        "En la parábola de la oveja perdida, el pastor deja las noventa y nueve y busca a la que se perdió “hasta encontrarla” (Lucas 15:4)."],
        "¿Por qué te parece que Jesús enseñaba con historias? ¿Cuál es tu parábola favorita?"))

S[2] = sem("El narrador y el taller de escritura", "Características del cuento de autor; el narrador; escribir un cuento con animales",
    [("PL", 12, 13), ("CL", 3, 4), ("YA", 14, 19)],
    ["El <strong>narrador</strong> es la voz que cuenta la historia. No es el autor: es una voz que el autor inventa. Puede contar desde afuera (<em>«El zorro caminaba…»</em>, narrador en tercera persona) "
     "o ser un personaje que cuenta lo que le pasó (<em>«Yo caminaba…»</em>, narrador en primera persona).",
     "Para escribir un buen cuento primero se <strong>planifica</strong>: quiénes son los personajes, dónde están, qué problema aparece y cómo se resuelve. Después se escribe un borrador, se revisa y se pasa en limpio."],
    ["El autor escribe; el narrador cuenta.", "Narrador en tercera persona (él, ella) o en primera persona (yo).", "Escribir: planificar → borrador → revisar → pasar en limpio."],
    [CARP + "hacé el «Taller de escritura»: elegí dos animales y escribí tu propio cuento (págs. 3 y 4).",
     "Pasá en limpio tu cuento en la carpeta, con título e ilustración.",
     "Contá el mismo comienzo con un narrador en primera persona: el zorro dice «yo».",
     "<strong>Lección oral:</strong> leé tu cuento en voz alta a la familia, con buena entonación y cambiando la voz en los diálogos."],
    ["¿Qué diferencia hay entre el autor y el narrador?", "Copiá una oración del cuento de Roldán y reescribila con narrador en primera persona.", "Escribí el plan de tu cuento: personajes, lugar, problema y solución."],
    ["2_YIchvFp0g"],
    bib("Lucas 1:1-4", "Lucas investigó y escribió con orden", ["Lucas no inventó una historia: “después de haber investigado con diligencia todas las cosas desde su origen”, decidió escribirlas “por orden”, para que Teófilo conociera “bien la verdad” (Lucas 1:3-4).",
        "Los cuentos se inventan; los Evangelios cuentan hechos verdaderos que vieron testigos."], "¿Qué diferencia hay entre un cuento inventado y una historia verdadera como la de Jesús?"))

S[3] = sem("La comunicación", "Emisor, receptor, mensaje, código y canal; registro formal e informal; variedades de la lengua",
    [("PL", 14, 15), ("CL", 5, 6), ("YA", 26, 28)],
    ["Cada vez que nos comunicamos hay un <strong>emisor</strong> (el que envía el mensaje), un <strong>receptor</strong> (el que lo recibe), un <strong>mensaje</strong>, un <strong>código</strong> (la lengua, los gestos, las señales) y un <strong>canal</strong> (el aire, el papel, el teléfono).",
     "No hablamos igual con todos: con la familia y los amigos usamos un <strong>registro informal</strong> («¡Hola, abu!»), y con personas que no conocemos o en situaciones serias, un <strong>registro formal</strong> («Buenos días, señora»). "
     "En la Argentina, además, conviven el castellano y varias lenguas originarias, como el guaraní, el quechua y el mapuche."],
    ["Elementos: emisor, receptor, mensaje, código y canal.", "Registro formal e informal: según a quién le hablamos.", "En nuestro país se hablan muchas lenguas."],
    [CARP + "resolvé «La comunicación»: la carta del zorro, sus elementos, y la canción en guaraní (págs. 5 y 6).",
     "<strong>Cuadro comparativo:</strong> registro formal / registro informal, con tres ejemplos de cada uno (un saludo, un pedido, una despedida).",
     "<strong>Entrevista:</strong> preguntale a un abuelo o abuela cómo se comunicaban con la familia lejana cuando era chico (cartas, telegramas, teléfono fijo). Anotá las respuestas.",
     "Escribí un mismo pedido dos veces: a un amigo y al encargado de una biblioteca."],
    ["Nombrá los cinco elementos de la comunicación en este ejemplo: tu mamá te manda un mensaje de audio para que compres pan.", "¿Cuándo usamos el registro formal?", "¿Qué lenguas originarias se hablan en la Argentina?"],
    ["mDMD5mP807Q", "CY8jXpBPKKU"],
    bib("Génesis 11:1-9 · Hechos 2:6-11", "De Babel a Pentecostés", ["En Babel, los hombres quisieron hacerse un nombre sin Dios, y Dios confundió su lengua “para que ninguno entienda el habla de su compañero” (Génesis 11:7).",
        "En Pentecostés, el Espíritu Santo hizo lo contrario: gente de muchos países escuchó a los apóstoles hablar “las maravillas de Dios” cada uno “en nuestra lengua” (Hechos 2:11)."],
        "¿Por qué querrá Dios que el evangelio llegue a cada pueblo en su propio idioma?"))

S[4] = sem("Reglas de tildación", "Sílaba tónica; palabras agudas, graves y esdrújulas; repaso del capítulo",
    [("PL", 16, 17), ("CL", 7, 8), ("YA", 75, 76)],
    ["En toda palabra hay una sílaba que suena más fuerte: la <strong>sílaba tónica</strong>. Según dónde esté, las palabras son <strong>agudas</strong> (última sílaba: <em>ca-fé, re-loj</em>), "
     "<strong>graves</strong> (penúltima: <em>ár-bol, me-sa</em>) o <strong>esdrújulas</strong> (antepenúltima: <em>pá-ja-ro, mú-si-ca</em>).",
     "Llevan tilde: las <strong>agudas</strong> terminadas en <em>n, s</em> o vocal (<em>camión, compás, sofá</em>); las <strong>graves</strong> que <em>no</em> terminan en <em>n, s</em> o vocal (<em>lápiz, árbol</em>); y <strong>todas las esdrújulas</strong> (<em>murciélago</em>)."],
    ["Agudas: tilde si terminan en n, s o vocal.", "Graves: tilde si NO terminan en n, s o vocal.", "Esdrújulas: siempre llevan tilde."],
    [CARP + "resolvé «Reglas de tildación»: el cuento «¿Te bebo o no te bebo?» y la clasificación de palabras (págs. 7 y 8).",
     "Leé en <em>Yo amo aprender 4</em> «La acentuación de las palabras» y resolvé las actividades.",
     "<strong>Juego de palmas:</strong> un familiar dice una palabra y vos aplaudís en la sílaba fuerte. Después decís si es aguda, grave o esdrújula.",
     "Hacé tres listas en un afiche (agudas, graves, esdrújulas) con nombres de animales y colgalo en tu lugar de estudio.",
     "Resolvé el «Repasando, ando…» del capítulo 1 en el libro (pág. 17)."],
    ["Copiá la regla de tildación de agudas, graves y esdrújulas.", "Clasificá y poné tilde si hace falta: arbol, cancion, pajaro, reloj, lapiz, telefono.", "Escribí cinco esdrújulas que encuentres en la Biblia (por ejemplo, <em>Génesis</em>, <em>Éxodo</em>)."],
    ["dfzlBAMVrBI", "pIz97AZ2OE0"],
    bib("Mateo 5:18 · Lucas 16:17", "Ni una tilde", ["Jesús dijo que “ni una jota ni una tilde pasará de la ley, hasta que todo se haya cumplido” (Mateo 5:18). La jota era la letra más chica del hebreo, y la tilde, un trazo diminuto.",
        "Jesús enseñaba que cada palabra de Dios es importante, ¡hasta la más pequeña!"], "Si una tilde cambia el sentido (<em>papa</em> y <em>papá</em>), ¿por qué será importante leer la Biblia con atención?"))

# Capítulo 2 · La leyenda (PL 18-27 · CL 11-18)
S[5] = sem("La leyenda: «El picaflor»", "Leer una leyenda guaraní; qué explica una leyenda",
    [("PL", 18, 21)],
    ["Una <strong>leyenda</strong> es un relato tradicional que se contaba de boca en boca, de abuelos a nietos, y que intenta <strong>explicar el origen</strong> de algo: un animal, una planta, un lugar o una costumbre. "
     "Mezcla elementos reales (lugares y animales que existen) con hechos <strong>fantásticos</strong> (transformaciones, seres mágicos).",
     "«El picaflor» es una leyenda guaraní, del noreste de nuestro país. Al leerla, recordemos que es una historia inventada por un pueblo para explicar lo que veía: "
     "los cristianos sabemos, por la Biblia, que el picaflor, como todos los animales, fue creado por Dios (Génesis 1:21)."],
    ["Leyenda: relato tradicional, anónimo, que explica un origen.", "Mezcla lo real con lo fantástico.", "Se transmitía en forma oral, de generación en generación."],
    ["Leé la leyenda en voz alta y marcá con colores los elementos reales y los fantásticos.",
     "<strong>Cuadro comparativo:</strong> lo que dice la leyenda sobre el picaflor / lo que dice la ciencia (qué come, cuánto pesa, cómo vuela) / lo que dice la Biblia sobre las aves.",
     "Buscá en la enciclopedia o en internet tres datos asombrosos del picaflor (por ejemplo, cuántas veces aletea por segundo).",
     "<strong>Entrevista:</strong> preguntale a un familiar mayor si conoce alguna leyenda de su provincia. Escribila."],
    ["¿Qué es una leyenda? ¿En qué se diferencia de un cuento de autor?", "¿Qué origen intenta explicar «El picaflor»?", "Escribí dos elementos reales y dos fantásticos de la leyenda."],
    ["Nz5DLemX_ZI", "RK_SYP3-43o"],
    bib("Lucas 12:6-7 · Mateo 6:26", "Ni un pajarito está olvidado", ["“¿No se venden cinco pajarillos por dos cuartos? Con todo, ni uno de ellos está olvidado delante de Dios. Pues aun los cabellos de vuestra cabeza están todos contados. No temáis, pues; más valéis vosotros que muchos pajarillos” (Lucas 12:6-7).",
        "El verdadero origen del picaflor no es una transformación mágica: Dios lo creó y lo cuida."], "Si Dios cuida un picaflor que pesa menos que una moneda, ¿cuánto más te cuidará a vos?"))

S[6] = sem("Las características de la leyenda", "Leyendas argentinas; escribir una leyenda; comparar leyenda y relato bíblico",
    [("PL", 22, 23), ("CL", 11, 12)],
    ["Las leyendas son <strong>anónimas</strong> (no se conoce su autor), tienen <strong>muchas versiones</strong> porque cada uno que la contaba le cambiaba algo, y suceden en un <strong>lugar real</strong> y en un <strong>tiempo lejano</strong> («hace mucho tiempo…»).",
     "En la Argentina hay leyendas de cada región: la del ceibo, la de la yerba mate, la del hornero, la del cardón. "
     "Son parte de la cultura de nuestros pueblos, y las leemos como literatura. La Biblia, en cambio, no es una leyenda: cuenta hechos que sucedieron de verdad (2 Pedro 1:16)."],
    ["Anónima, con muchas versiones, transmitida oralmente.", "Lugar real y tiempo lejano.", "Leemos las leyendas como literatura; la Biblia, como verdad."],
    [CARP + "hacé el «Taller de escritura» del capítulo 2 (págs. 11 y 12).",
     "Leé otra leyenda argentina (la del hornero o la de la yerba mate) en una biblioteca o en internet, con un adulto.",
     "<strong>Trabajo práctico:</strong> mapa de leyendas. Dibujá el mapa de la Argentina y ubicá tres leyendas con un dibujito en su región.",
     "<strong>Lección oral:</strong> contá una leyenda de memoria, como lo hacían los abuelos alrededor del fuego."],
    ["Escribí tres características de las leyendas.", "¿Por qué las leyendas tienen muchas versiones?", "¿Qué diferencia hay entre una leyenda y un relato de la Biblia?"],
    ["EhdDQeNXZt8", "qf6ch9ZxYTA"],
    bib("2 Pedro 1:16", "No son fábulas", ["El apóstol Pedro escribió: “Porque no os hemos dado a conocer el poder y la venida de nuestro Señor Jesucristo siguiendo fábulas artificiosas, sino como habiendo visto con nuestros propios ojos su majestad” (2 Pedro 1:16).",
        "Pedro había estado con Jesús, lo había visto sanar enfermos y lo vio resucitado."], "¿Qué diferencia hay entre una historia que alguien imaginó y una que alguien vio con sus ojos?"))

S[7] = sem("Texto, párrafo y oración", "Cómo se organiza un texto: párrafos, oraciones, mayúsculas y puntos",
    [("PL", 24, 25), ("CL", 13, 14), ("YA", 34, 34)],
    ["Un <strong>texto</strong> es un conjunto de oraciones que hablan de un mismo tema y tienen sentido completo. Se organiza en <strong>párrafos</strong>: cada párrafo desarrolla una idea, empieza con mayúscula y con sangría, y termina en <strong>punto y aparte</strong>.",
     "La <strong>oración</strong> es un grupo de palabras con sentido completo, que empieza con mayúscula y termina con un punto (o con signos de pregunta o de exclamación). Entre oraciones del mismo párrafo usamos el <strong>punto y seguido</strong>; al final del texto, el <strong>punto final</strong>."],
    ["Texto → párrafos → oraciones → palabras.", "Punto y seguido, punto y aparte, punto final.", "Cada párrafo: una idea, con sangría al empezar."],
    [CARP + "resolvé «Sobre el lenguaje» del capítulo 2 (págs. 13 y 14).",
     "Leé en <em>Yo amo aprender 4</em> «Cada cosa en su lugar» y ordená el texto sobre los leones.",
     "Contá cuántos párrafos y cuántas oraciones tiene la leyenda «El picaflor».",
     "Escribí un texto de tres párrafos sobre tu animal favorito: cómo es, dónde vive y qué come."],
    ["¿Qué es un párrafo? ¿Cómo se reconoce?", "¿Cuándo se usa el punto y seguido y cuándo el punto y aparte?", "Separá en oraciones, con mayúsculas y puntos: <em>el picaflor es muy pequeño vuela muy rápido toma el néctar de las flores</em>."],
    ["qfIbDiLCo8E", "2arjlwqTKv8"],
    bib("Salmo 119:105 · 2 Timoteo 3:16", "La Biblia, un libro ordenado", ["La Biblia está ordenada en libros, capítulos y versículos, para que podamos encontrar cada parte. “Lámpara es a mis pies tu palabra, Y lumbrera a mi camino” (Salmo 119:105).",
        "“Toda la Escritura es inspirada por Dios, y útil para enseñar” (2 Timoteo 3:16)."], "Buscá juntos Juan 3:16: ¿en qué libro, capítulo y versículo está? Copialo en tu carpeta."))

S[8] = sem("Diptongo y hiato", "Vocales abiertas y cerradas; diptongo e hiato; repaso del capítulo",
    [("PL", 26, 27), ("CL", 15, 16)],
    ["Las vocales pueden ser <strong>abiertas</strong> (a, e, o) o <strong>cerradas</strong> (i, u). Cuando dos vocales juntas se pronuncian en la <strong>misma sílaba</strong>, forman un <strong>diptongo</strong>: <em>cie-lo, puer-ta, cui-da-do</em>.",
     "Cuando dos vocales juntas se pronuncian en <strong>sílabas distintas</strong>, forman un <strong>hiato</strong>: <em>po-e-ta, le-ón, dí-a, ma-íz</em>. Si la vocal cerrada es la tónica, lleva tilde para marcar el hiato: <em>tí-a, ra-íz, ba-úl</em>."],
    ["Abiertas: a, e, o. Cerradas: i, u.", "Diptongo: dos vocales en la misma sílaba (cerrada + abierta o dos cerradas).", "Hiato: dos vocales en sílabas distintas (dos abiertas, o cerrada tónica con tilde)."],
    [CARP + "resolvé «Ortografía» del capítulo 2 (págs. 15 y 16).",
     "<strong>Juego:</strong> buscá en la cocina diez palabras con diptongo o hiato (<em>aceite, queso, cacao, maíz, harina…</em>) y clasificalas en un cuadro.",
     "Separá en sílabas los nombres de tu familia y marcá los diptongos.",
     "Resolvé el «Repasando, ando…» del capítulo 2 en el libro (pág. 27)."],
    ["Escribí la diferencia entre diptongo e hiato con dos ejemplos de cada uno.", "Separá en sílabas: ciudad, poesía, aire, océano, ruido.", "¿Por qué <em>María</em> lleva tilde?"],
    ["tKDeISjw328", "BadUITZcP3E"],
    bib("Eclesiastés 4:9-12", "Mejores son dos que uno", ["En el diptongo dos vocales van juntas en la misma sílaba. La Biblia dice: “Mejores son dos que uno… Porque si cayeren, el uno levantará a su compañero” (Eclesiastés 4:9-10).",
        "“Cordón de tres dobleces no se rompe pronto” (Eclesiastés 4:12): cuando Dios está en el medio de una amistad, es más fuerte."], "¿Quién es tu compañero cuando necesitás ayuda? ¿Cómo podés ayudarlo vos a él?"))

# ------------------------------------------------------------------ Unidad 2 · Noticias e historietas
# Capítulo 3 · La noticia (PL 28-35 · CL 19-26)
S[9] = sem("La noticia: una ballena y un kayakista", "Leer una noticia; qué hace que un hecho sea noticia",
    [("PL", 28, 29)],
    ["Una <strong>noticia</strong> es un texto que informa sobre un hecho <strong>real, actual y de interés</strong> para mucha gente. Se publica en diarios, revistas, la radio, la televisión o internet.",
     "Esta semana leemos una noticia asombrosa: en Chile, una ballena jorobada tragó por unos segundos a un joven que remaba en kayak y después lo soltó sano y salvo. "
     "Una buena noticia responde seis preguntas: <strong>¿qué pasó? ¿a quién? ¿dónde? ¿cuándo? ¿cómo? y ¿por qué?</strong>"],
    ["Noticia: hecho real, actual y de interés general.", "Responde: qué, quién, dónde, cuándo, cómo y por qué.", "Se publica en medios de comunicación."],
    ["Leé la noticia y respondé en un cuadro las seis preguntas.",
     "Buscá con un adulto una noticia buena de esta semana (un rescate, un invento, una obra solidaria) y leela en familia.",
     "<strong>Collage de titulares:</strong> recortá titulares de diarios viejos y pegalos en una hoja grande, ordenados por sección (deportes, ciencia, el tiempo, cultura).",
     "<strong>Entrevista:</strong> preguntale a un familiar cuál fue la noticia más importante que recuerda de su vida y por qué."],
    ["¿Qué es una noticia?", "Respondé las seis preguntas de la noticia de la ballena.", "¿Qué noticia de la Biblia se parece a esta? Contala con tus palabras."],
    ["xU_Nn_ArxDw", "DpD_MNGLyW8"],
    bib("Jonás 1:17 · 2:10 · Mateo 12:40", "Jonás y el gran pez", ["“Pero Jehová tenía preparado un gran pez que tragase a Jonás; y estuvo Jonás en el vientre del pez tres días y tres noches” (Jonás 1:17). Después, “mandó Jehová al pez, y vomitó a Jonás en tierra” (2:10).",
        "Jesús dijo que así como Jonás estuvo tres días en el pez, Él estaría tres días en la tumba… ¡y resucitaría! (Mateo 12:40)."], "¿Por qué Jonás terminó dentro del pez? ¿Qué aprendió de Dios?"))

S[10] = sem("Las partes de la noticia", "Volanta, título, copete, cuerpo, foto y epígrafe; escribir una noticia",
    [("PL", 30, 31), ("CL", 19, 20)],
    ["La noticia tiene partes: la <strong>volanta</strong> (una frase breve arriba del título), el <strong>título</strong> (que atrapa al lector), el <strong>copete</strong> (un resumen de lo más importante), "
     "el <strong>cuerpo</strong> (donde se cuenta todo con detalle), y muchas veces una <strong>foto</strong> con su <strong>epígrafe</strong> (el texto que la explica).",
     "El periodista escribe en <strong>tercera persona</strong>, cuenta lo más importante primero y no da su opinión: informa con <strong>objetividad</strong>. Por eso es muy importante decir siempre la verdad."],
    ["Partes: volanta, título, copete, cuerpo, foto y epígrafe.", "Lo más importante va primero.", "El periodista informa con verdad, sin dar su opinión."],
    [CARP + "hacé el «Taller de escritura» del capítulo 3: escribí una noticia (págs. 19 y 20).",
     "<strong>Trabajo práctico · El diario de la familia:</strong> escribí una noticia sobre algo que pasó en tu casa esta semana (una visita, una torta, un cumpleaños). Ponele volanta, título, copete, cuerpo y una foto o dibujo con epígrafe.",
     "Marcá con colores las partes de una noticia real recortada de un diario.",
     "<strong>Lección oral:</strong> presentá tu noticia como si fueras locutor de un noticiero."],
    ["Nombrá y explicá las partes de una noticia.", "¿Qué es un epígrafe?", "¿Por qué un periodista debe decir siempre la verdad?"],
    ["nEo3jm7PReY", "9FxZEQ0OHlk"],
    bib("Lucas 2:8-14", "La mejor noticia", ["Una noche, en los campos de Belén, un ángel les dijo a unos pastores: “No temáis; porque he aquí os doy nuevas de gran gozo, que será para todo el pueblo: que os ha nacido hoy, en la ciudad de David, un Salvador, que es CRISTO el Señor” (Lucas 2:10-11).",
        "La palabra <em>evangelio</em> quiere decir «buena noticia»."], "Escribí la noticia del nacimiento de Jesús con volanta, título y copete."))

S[11] = sem("Coherencia, cohesión y conectores", "Un texto que se entiende; referentes, sinónimos y conectores",
    [("PL", 32, 33), ("CL", 21, 22), ("YA", 27, 28)],
    ["Un texto es <strong>coherente</strong> cuando todas sus partes hablan del mismo tema y siguen un orden lógico. Es <strong>cohesivo</strong> cuando las oraciones están bien unidas entre sí.",
     "Para unir las ideas usamos <strong>conectores</strong>: de tiempo (<em>primero, después, más tarde, finalmente</em>), de causa (<em>porque, ya que</em>), de consecuencia (<em>por eso, entonces</em>) y de oposición (<em>pero, sin embargo</em>). "
     "Para no repetir palabras usamos <strong>sinónimos</strong>, <strong>pronombres</strong> («él», «ella») y palabras más generales o <strong>hiperónimos</strong> («el animal» en vez de «la ballena»)."],
    ["Coherencia: un tema y un orden.", "Cohesión: oraciones bien unidas.", "Conectores de tiempo, causa, consecuencia y oposición."],
    [CARP + "resolvé «Sobre el lenguaje» del capítulo 3 (págs. 21 y 22).",
     "Leé en <em>Yo amo aprender 4</em> «¿A quién se refiere?» y «Los hiperónimos y los hipónimos», y resolvé las actividades.",
     "Reescribí la noticia de tu familia reemplazando las palabras repetidas por sinónimos o pronombres.",
     "<strong>Cuadro de conectores:</strong> armá un cartel con los cuatro tipos de conectores y tres ejemplos de cada uno."],
    ["¿Qué es un conector? Escribí dos de cada tipo.", "Uní con conectores: <em>Jonás no quería ir a Nínive. Se subió a un barco. Vino una tormenta.</em>", "Escribí tres hipónimos de <em>ave</em> y tres de <em>fruta</em>."],
    ["0yK64bAjrOw", "jGOIBDeWz3U"],
    bib("1 Corintios 14:33, 40", "Todo con orden", ["“Pues Dios no es Dios de confusión, sino de paz” (1 Corintios 14:33). “Pero hágase todo decentemente y con orden” (1 Corintios 14:40).",
        "Un texto ordenado ayuda a entender; una casa ordenada ayuda a vivir en paz."], "¿Qué parte de tu día te gustaría ordenar mejor? ¿Cómo lo harías?"))

S[12] = sem("Sinónimos, antónimos y uso de b y v", "Palabras de significado parecido y opuesto; reglas de b y v; repaso",
    [("PL", 34, 35), ("CL", 23, 24), ("YA", 79, 80)],
    ["Los <strong>sinónimos</strong> son palabras de significado parecido (<em>contento – alegre – feliz</em>). Los <strong>antónimos</strong> tienen significado opuesto (<em>luz – oscuridad</em>).",
     "Algunas reglas de la <strong>b</strong>: se escribe <em>b</em> antes de consonante (<em>blanco, brazo, obtener</em>), en los verbos terminados en <em>-bir</em> (<em>escribir, recibir</em>; menos <em>hervir, servir, vivir</em>) y en las terminaciones <em>-aba, -abas</em> (<em>cantaba</em>). "
     "Se escribe <strong>v</strong> después de <em>n</em> (<em>enviar, invierno</em>) y en los adjetivos terminados en <em>-avo, -ivo</em> (<em>octavo, activo</em>)."],
    ["Sinónimos: significado parecido. Antónimos: significado opuesto.", "B antes de consonante, en -bir y en -aba.", "V después de n y en -avo, -ivo."],
    [CARP + "resolvé «Ortografía» del capítulo 3 (págs. 23 y 24).",
     "Leé en <em>Yo amo aprender 4</em> «Sinónimos y antónimos» y «Palabras que dicen lo mismo».",
     "<strong>Juego del dominó de opuestos:</strong> hacé 12 fichas con antónimos y jugá en familia.",
     "Resolvé el «Repasando, ando…» del capítulo 3 en el libro (pág. 35)."],
    ["Escribí un sinónimo y un antónimo de: grande, rápido, triste, comenzar.", "Completá con b o v: escri_ir, in_ierno, nue_o, ca_alo, ama_a, _razo.", "Escribí la regla de los verbos terminados en -bir con sus excepciones."],
    ["148UXakrNpA", "DasATN8Zr3I"],
    bib("Isaías 5:20 · Juan 1:5", "Luz y tinieblas", ["La Biblia usa antónimos para enseñar: “¡Ay de los que a lo malo dicen bueno, y a lo bueno malo; que hacen de la luz tinieblas, y de las tinieblas luz!” (Isaías 5:20).",
        "“La luz en las tinieblas resplandece, y las tinieblas no prevalecieron contra ella” (Juan 1:5). Jesús es la luz."], "Buscá en la Biblia otros pares de opuestos (por ejemplo, vida y muerte, verdad y mentira)."))

# Capítulo 4 · La historieta (PL 36-47 · CL 27-34)
S[13] = sem("La historieta: «Otto y Vera»", "Leer una historieta; viñetas, globos y personajes",
    [("PL", 36, 41)],
    ["La <strong>historieta</strong> cuenta una historia con <strong>dibujos y palabras</strong> a la vez. Se lee en <strong>viñetas</strong> (cuadros), de izquierda a derecha y de arriba hacia abajo.",
     "Los personajes hablan en <strong>globos</strong> o <strong>bocadillos</strong>, y un <strong>cartucho</strong> (un recuadro) aporta lo que dice el narrador: «Mientras tanto…», «Al día siguiente…». "
     "La Argentina tiene grandes historietistas: Quino, el creador de Mafalda, y Dante Quinterno, el de Patoruzú."],
    ["Viñeta: cada cuadro de la historieta.", "Globo: lo que dicen o piensan los personajes.", "Cartucho: la voz del narrador."],
    ["Leé la historieta «Otto y Vera» con un familiar, cada uno con la voz de un personaje.",
     "Contá con tus palabras, en un párrafo, lo que pasa en la historieta.",
     "Buscá una historieta en una revista o un diario, recortala y señalá con flechas: viñeta, globo y cartucho.",
     "<strong>Collage:</strong> armá una lámina con personajes de historietas argentinas y escribí debajo de cada uno su nombre y su autor."],
    ["¿Qué es una historieta? ¿Cómo se lee?", "¿Qué diferencia hay entre un globo y un cartucho?", "Contá el final de «Otto y Vera» con tus palabras."],
    ["eKnQOsfHeDU", "Och3dERgBbI"],
    bib("Habacuc 2:2", "Escribí la visión con claridad", ["Dios le dijo al profeta Habacuc: “Escribe la visión, y declárala en tablas, para que corra el que leyere en ella” (Habacuc 2:2).",
        "Dios quiso que su mensaje fuera claro y fácil de leer. Las historietas también buscan que el mensaje se entienda de un vistazo."], "Elegí una historia de la Biblia que podrías contar en una historieta. ¿Cuántas viñetas necesitarías?"))

S[14] = sem("Globos, onomatopeyas y mi propia historieta", "Tipos de globos; onomatopeyas; líneas de movimiento; crear una historieta",
    [("PL", 42, 43), ("CL", 27, 28)],
    ["Los globos tienen formas distintas según lo que expresan: con borde liso para <strong>hablar</strong>, como una nube para <strong>pensar</strong>, con bordes en punta para <strong>gritar</strong>, y con línea punteada para <strong>susurrar</strong>.",
     "Las <strong>onomatopeyas</strong> son palabras que imitan sonidos: <em>¡crash!, ¡toc toc!, ¡guau!, ¡splash!</em>. Las <strong>líneas cinéticas</strong> muestran el movimiento, y las <strong>metáforas visuales</strong> muestran ideas: una lamparita es una idea, unas estrellitas, un golpe."],
    ["Globos: diálogo, pensamiento, grito, susurro.", "Onomatopeyas: palabras que imitan sonidos.", "Líneas cinéticas y metáforas visuales."],
    [CARP + "hacé el «Taller de escritura» del capítulo 4: inventá tu historieta (págs. 27 y 28).",
     "<strong>Trabajo práctico:</strong> contá en una historieta de seis viñetas la historia de David y Goliat (1 Samuel 17), con globos, onomatopeyas y cartuchos.",
     "Hacé un diccionario ilustrado de diez onomatopeyas.",
     "<strong>Lección oral:</strong> explicale a un familiar cómo se lee una historieta usando la tuya."],
    ["Dibujá los cuatro tipos de globos y escribí para qué sirve cada uno.", "¿Qué es una onomatopeya? Escribí cinco.", "¿Qué es una metáfora visual?"],
    ["3DXjTMhohOo", "eKnQOsfHeDU"],
    bib("1 Samuel 17:45-47", "David y Goliat", ["David le dijo a Goliat: “Tú vienes a mí con espada y lanza y jabalina; mas yo vengo a ti en el nombre de Jehová de los ejércitos” (1 Samuel 17:45).",
        "“Jehová no salva con espada y con lanza; porque de Jehová es la batalla” (1 Samuel 17:47)."], "¿Qué «gigantes» o miedos tenés vos? ¿Cómo te ayuda saber que Dios pelea por vos?"))

S[15] = sem("El sustantivo", "Sustantivos comunes y propios, concretos y abstractos, individuales y colectivos; género y número",
    [("PL", 44, 45), ("CL", 29, 30), ("YA", 29, 29)],
    ["Los <strong>sustantivos</strong> son las palabras que <strong>nombran</strong> personas, animales, objetos, lugares, sentimientos o ideas. Pueden ser <strong>comunes</strong> (<em>perro, río</em>) o <strong>propios</strong> (<em>Firulais, Paraná</em>), que se escriben con mayúscula.",
     "También son <strong>concretos</strong> (lo que se percibe con los sentidos: <em>mesa</em>) o <strong>abstractos</strong> (ideas y sentimientos: <em>amor, alegría</em>); e <strong>individuales</strong> (<em>oveja</em>) o <strong>colectivos</strong> (<em>rebaño</em>). "
     "Tienen <strong>género</strong> (masculino o femenino) y <strong>número</strong> (singular o plural)."],
    ["Sustantivo: nombra.", "Común o propio · concreto o abstracto · individual o colectivo.", "Género y número."],
    [CARP + "resolvé «Sobre el lenguaje» del capítulo 4 (págs. 29 y 30).",
     "Leé en <em>Yo amo aprender 4</em> «Sustantivos para nombrar» y completá el cuadro.",
     "<strong>Cuadro comparativo:</strong> armá un cuadro con seis columnas (común, propio, concreto, abstracto, individual, colectivo) y completalo con palabras de tu casa.",
     "Buscá en Gálatas 5:22-23 los sustantivos abstractos (el fruto del Espíritu) y escribilos en un cartel decorado."],
    ["Escribí cinco sustantivos propios de tu familia (nombres, ciudades, mascotas).", "Escribí el colectivo de: oveja, pez, árbol, abeja, isla.", "Copiá Gálatas 5:22-23 y subrayá los sustantivos abstractos."],
    ["W02GJLn9gS4", "sg9YnfQKiJk"],
    bib("Génesis 2:19-20 · Isaías 43:1", "Adán puso nombre a los animales", ["Dios trajo los animales a Adán “para que viese cómo los había de llamar; y todo lo que Adán llamó a los animales vivientes, ese es su nombre” (Génesis 2:19).",
        "Dios también te conoce por tu nombre: “No temas, porque yo te redimí; te puse nombre, mío eres tú” (Isaías 43:1)."], "¿Qué significa tu nombre? Preguntale a tu familia por qué te lo pusieron."))

S[16] = sem("Plural en z, aumentativos y diminutivos", "El plural de las palabras terminadas en z; sufijos aumentativos y diminutivos; repaso",
    [("PL", 46, 47), ("CL", 31, 32), ("YA", 32, 33)],
    ["Las palabras terminadas en <strong>z</strong> forman el plural cambiando la z por <strong>c</strong> y agregando <em>-es</em>: <em>lápiz → lápices, pez → peces, luz → luces, nuez → nueces</em>.",
     "Los <strong>diminutivos</strong> nombran algo más pequeño o con cariño (<em>-ito, -ita, -cito, -illo</em>: <em>perrito, panecillo</em>), y los <strong>aumentativos</strong> algo más grande (<em>-ón, -ona, -azo, -ote</em>: <em>perrazo, grandote</em>). "
     "Ojo: las palabras terminadas en z también cambian la z por c en el diminutivo: <em>pez → pececito, taza → tacita</em>."],
    ["Plural de z: z → ces (pez → peces).", "Diminutivos: -ito, -cito, -illo. Aumentativos: -ón, -azo, -ote.", "taza → tacita; pez → pececito."],
    [CARP + "resolvé «Ortografía» del capítulo 4 (págs. 31 y 32).",
     "Leé en <em>Yo amo aprender 4</em> «¿Cómo se forman los diminutivos?» y resolvé.",
     "<strong>Juego:</strong> un familiar dice un objeto y vos respondés con su diminutivo y su aumentativo lo más rápido posible.",
     "Resolvé el «Repasando, ando…» del capítulo 4 en el libro (pág. 47)."],
    ["Escribí el plural de: cruz, raíz, voz, perdiz, actriz.", "Escribí el diminutivo y el aumentativo de: casa, zapato, pez, libro.", "Escribí la regla del plural de las palabras terminadas en z."],
    ["VugNNF1Kw58", "_6HBodTZ2r8"],
    bib("Mateo 13:31-32 · Zacarías 4:10", "Lo pequeño en manos de Dios", ["Jesús dijo que el reino de los cielos es “semejante al grano de mostaza”, que “es la más pequeña de todas las semillas”, pero cuando crece “se hace árbol, de tal manera que vienen las aves del cielo y hacen nidos en sus ramas” (Mateo 13:31-32).",
        "“Porque los que menospreciaron el día de las pequeñeces se alegrarán” (Zacarías 4:10)."], "¿Qué cosa pequeña podés hacer esta semana para servir a Dios y a otros?"))

# ------------------------------------------------------------------ Unidad 3 · Textos que enseñan y textos para representar
# Capítulo 5 · Textos expositivos e instructivos (PL 48-55 · CL 35-42)
S[17] = sem("El texto expositivo: «Adivina quién»", "Leer un texto que explica; tema y subtemas; paratextos",
    [("PL", 48, 49), ("YA", 26, 26)],
    ["Un <strong>texto expositivo</strong> explica un tema para que el lector aprenda: cómo es un animal, cómo funciona una máquina, por qué llueve. Lo encontramos en enciclopedias, manuales y revistas de ciencia.",
     "Usa un lenguaje claro y preciso, presenta <strong>definiciones, ejemplos y comparaciones</strong>, y se organiza con <strong>paratextos</strong>: título, subtítulos, imágenes con epígrafe, recuadros y palabras destacadas en negrita."],
    ["Expositivo: explica para que el lector aprenda.", "Definiciones, ejemplos, comparaciones.", "Paratextos: título, subtítulos, imágenes, epígrafes, negritas."],
    ["Leé «Adivina quién» y anotá el tema general y los subtemas de cada párrafo.",
     "Leé en <em>Yo amo aprender 4</em> el texto de enciclopedia «El rey de la selva: el león» y marcá los paratextos.",
     "Buscá en una enciclopedia o en un libro de ciencias un texto sobre un animal argentino (el yaguareté, el cóndor) y escribí sus subtemas.",
     "<strong>Cuadro comparativo:</strong> cuento / texto expositivo: para qué sirve, quién lo escribe, si es real o inventado, cómo se organiza."],
    ["¿Qué es un texto expositivo? ¿Dónde los encontramos?", "Nombrá cuatro paratextos.", "Escribí el tema y los subtemas de «Adivina quién»."],
    ["jpLvojJoIn8", "gG64_pL1q0M"],
    bib("Proverbios 2:6 · Santiago 1:5", "Dios da la sabiduría", ["“Porque Jehová da la sabiduría, Y de su boca viene el conocimiento y la inteligencia” (Proverbios 2:6).",
        "“Y si alguno de vosotros tiene falta de sabiduría, pídala a Dios, el cual da a todos abundantemente” (Santiago 1:5)."], "Antes de estudiar, ¿le pedís a Dios que te ayude a entender? Hacé una oración corta para empezar cada día de estudio."))

S[18] = sem("Técnicas de estudio y exposición oral", "Subrayar, resumir, hacer cuadros sinópticos; preparar una exposición oral",
    [("PL", 50, 51), ("PL", 84, 87), ("CL", 35, 36), ("CL", 69, 70)],
    ["Para estudiar un texto expositivo conviene seguir pasos: <strong>leer todo</strong> una vez, <strong>buscar en el diccionario</strong> las palabras que no conocemos, <strong>subrayar</strong> las ideas principales, "
     "escribir <strong>palabras clave</strong> al margen y armar un <strong>resumen</strong> o un <strong>cuadro sinóptico</strong>.",
     "En una <strong>exposición oral</strong> explicamos un tema a otros: preparamos un afiche o láminas con imágenes, practicamos en voz alta, hablamos despacio y claro, y miramos al público."],
    ["Leer → buscar palabras → subrayar → palabras clave → resumir.", "Cuadro sinóptico: ideas organizadas con llaves.", "Exposición oral: preparar, practicar, hablar claro."],
    [CARP + "hacé el «Taller de escritura» del capítulo 5 (págs. 35 y 36) y el «Proyecto: exposición oral» (págs. 69 y 70).",
     "Leé «Técnicas de estudio» al final del libro (págs. 84 a 87).",
     "<strong>Trabajo práctico:</strong> elegí un animal creado por Dios que te asombre, buscá información en dos fuentes y armá un afiche con título, subtítulos, imágenes y epígrafes.",
     "<strong>Lección oral:</strong> presentá tu afiche a la familia en tres minutos."],
    ["Escribí los pasos para estudiar un texto.", "Armá un cuadro sinóptico sobre las partes de la noticia.", "¿Qué hay que tener en cuenta para hacer una buena exposición oral?"],
    ["6hrHj_dpEpQ", "OskfBGraJZk"],
    bib("Hechos 17:11", "Los de Berea estudiaban", ["Los creyentes de Berea “recibieron la palabra con toda solicitud, escudriñando cada día las Escrituras para ver si estas cosas eran así” (Hechos 17:11).",
        "Escudriñar quiere decir estudiar con mucha atención, como un detective."], "Elegí un versículo de esta semana y «escudriñalo»: ¿quién lo dijo, a quién, y qué quiere decir?"))

S[19] = sem("El adjetivo y el artículo", "Adjetivos calificativos y gentilicios; artículos determinados e indeterminados; la concordancia",
    [("PL", 52, 53), ("CL", 37, 38), ("YA", 30, 31), ("YA", 82, 82)],
    ["El <strong>adjetivo</strong> acompaña al sustantivo y dice <strong>cómo es</strong> (<em>perro <u>grande</u>, flor <u>roja</u></em>). Los <strong>gentilicios</strong> son adjetivos que indican de dónde es alguien: <em>salteño, cordobesa, argentino</em>.",
     "El <strong>artículo</strong> va delante del sustantivo: los <strong>determinados</strong> (<em>el, la, los, las</em>) señalan algo conocido y los <strong>indeterminados</strong> (<em>un, una, unos, unas</em>), algo no conocido. "
     "Artículo, sustantivo y adjetivo <strong>concuerdan</strong>: tienen el mismo género y número (<em>las casas blancas</em>)."],
    ["Adjetivo: dice cómo es el sustantivo.", "Artículos: determinados e indeterminados.", "Concordancia de género y número."],
    [CARP + "resolvé «Sobre el lenguaje» del capítulo 5 (págs. 37 y 38).",
     "Leé en <em>Yo amo aprender 4</em> «Adjetivos para describir y valorar», «Los artículos» y «Adjetivos que indican origen: gentilicios».",
     "<strong>Juego «¿Quién es?»:</strong> describí a un familiar con cinco adjetivos para que los demás adivinen.",
     "Escribí el gentilicio de cada provincia argentina en un mapa."],
    ["Escribí cuatro adjetivos para describir tu casa.", "Escribí el gentilicio de: Salta, Córdoba, Mendoza, Chaco, Buenos Aires.", "Corregí la concordancia: <em>los flor amarilla · una perros blanco</em>."],
    ["fwR-fABQCws", "KZ0wCbc5e_E"],
    bib("Salmo 145:8-9", "Cómo es Dios", ["La Biblia usa muchos adjetivos para describir a Dios: “Clemente y misericordioso es Jehová, Lento para la ira, y grande en misericordia. Bueno es Jehová para con todos” (Salmo 145:8-9).",
        "Dios es santo, fiel, justo, bueno, poderoso, eterno."], "Escribí cinco adjetivos que describan a Dios y buscá un versículo para cada uno."))

S[20] = sem("La coma; -ción y -sión", "Usos de la coma; palabras terminadas en -ción y -sión; repaso",
    [("PL", 54, 55), ("CL", 39, 40)],
    ["La <strong>coma</strong> marca una pausa breve. Se usa para separar los elementos de una <strong>enumeración</strong> (<em>compré pan, leche, queso y fruta</em>), para separar al que llamamos (<strong>vocativo</strong>: <em>Juan, vení</em>) "
     "y para encerrar una <strong>aclaración</strong> (<em>Buenos Aires, la capital, es enorme</em>).",
     "Se escriben con <strong>-ción</strong> las palabras de la familia de otras terminadas en <em>-do, -to, -dor, -tor</em> (<em>canción → cantado, cantor</em>; <em>atención → atento</em>). "
     "Se escriben con <strong>-sión</strong> las de la familia de palabras terminadas en <em>-so, -sor, -sivo</em> (<em>confesión → confeso, confesor</em>; <em>expresión → expresivo</em>)."],
    ["Coma: enumeración, vocativo y aclaración.", "-ción: de -do, -to, -dor, -tor.", "-sión: de -so, -sor, -sivo."],
    [CARP + "resolvé «Ortografía» del capítulo 5 (págs. 39 y 40).",
     "<strong>Texto instructivo:</strong> escribí con un adulto la receta de una comida familiar: título, ingredientes (separados por comas), utensilios y pasos numerados. ¡Y cocínenla!",
     "Buscá diez palabras terminadas en -ción y -sión y escribí al lado la palabra de su familia.",
     "Resolvé el «Repasando, ando…» del capítulo 5 en el libro (pág. 55)."],
    ["Escribí los tres usos de la coma con un ejemplo de cada uno.", "Completá con -ción o -sión: televi__, can__, ilu__, crea__, deci__.", "Escribí las partes de un texto instructivo."],
    ["MoifgXNaUD4", "JXGSBPRjgqs"],
    bib("Mateo 7:24-25", "Seguir las instrucciones", ["Jesús dijo: “Cualquiera, pues, que me oye estas palabras, y las hace, le compararé a un hombre prudente, que edificó su casa sobre la roca” (Mateo 7:24).",
        "Una receta sirve si la seguimos; las palabras de Jesús, también."], "¿Qué instrucción de Jesús te cuesta más cumplir? Oren juntos por eso."))

# Capítulo 6 · El texto teatral (PL 56-65 · CL 43-50)
S[21] = sem("El texto teatral: «El día que los peces vuelen»", "Leer una obra de teatro; parlamentos y acotaciones",
    [("PL", 56, 59), ("YA", 36, 45)],
    ["El <strong>texto teatral</strong> está escrito para ser <strong>representado</strong> por actores frente a un público. No tiene narrador: la historia avanza con lo que dicen los personajes.",
     "Lo que dice cada personaje se llama <strong>parlamento</strong> y va después de su nombre. Las <strong>acotaciones</strong> están entre paréntesis y en otra letra: indican cómo se mueven, cómo hablan, cómo es el escenario o qué música suena."],
    ["Texto teatral: escrito para ser representado.", "Parlamento: lo que dice el personaje.", "Acotación: indicación entre paréntesis."],
    ["Leé la obra «El día que los peces vuelen» repartiendo los personajes en familia.",
     "Marcá con un color los parlamentos y con otro las acotaciones.",
     "Leé en <em>Yo amo aprender 4</em> la versión de «La Bella y la Bestia» y conversá: la Bella ve más allá de la apariencia (1 Samuel 16:7).",
     "<strong>Collage:</strong> diseñá el escenario de la obra con papeles de colores, telas y recortes."],
    ["¿Qué es un parlamento? ¿Y una acotación?", "¿Por qué el texto teatral no tiene narrador?", "Copiá una acotación de la obra y explicá qué indica."],
    ["8ipyed7qwa4", "Pf2u-yWv4rU"],
    bib("1 Samuel 16:7", "Dios mira el corazón", ["Cuando Samuel buscaba un rey entre los hijos de Isaí, Dios le dijo: “No mires a su parecer, ni a lo grande de su estatura… porque Jehová no mira lo que mira el hombre; pues el hombre mira lo que está delante de sus ojos, pero Jehová mira el corazón” (1 Samuel 16:7).",
        "Dios eligió a David, el más chico, que estaba cuidando las ovejas."], "¿Alguna vez juzgaste a alguien por su apariencia? ¿Qué te enseña este versículo?"))

S[22] = sem("Representar una obra", "Actores, director, escenografía, vestuario; escribir una escena teatral",
    [("PL", 60, 61), ("CL", 43, 44), ("YA", 46, 53)],
    ["Para que un texto teatral se convierta en <strong>espectáculo</strong> trabajan muchas personas: el <strong>autor</strong> lo escribe, el <strong>director</strong> decide cómo se representa, los <strong>actores</strong> interpretan a los personajes, "
     "y otros preparan la <strong>escenografía</strong>, el <strong>vestuario</strong>, el <strong>maquillaje</strong>, la <strong>luz</strong> y el <strong>sonido</strong>.",
     "Una obra se divide en <strong>actos</strong> y <strong>escenas</strong>: cambia la escena cuando entra o sale un personaje."],
    ["Autor, director, actores, escenógrafo, vestuarista.", "Actos y escenas.", "El público también es parte del teatro."],
    [CARP + "hacé el «Taller de escritura» del capítulo 6: escribí una escena (págs. 43 y 44).",
     "<strong>Trabajo práctico · Teatro en casa:</strong> transformá en obra la parábola del hijo pródigo (Lucas 15:11-24): escribí parlamentos y acotaciones, armá el vestuario con ropa de la casa y representala para la familia.",
     "Hacé un programa de mano con el título, los personajes y quién los interpreta.",
     "Terminá de leer en <em>Yo amo aprender 4</em> «La Bella y la Bestia»."],
    ["Nombrá cinco personas que trabajan para que una obra se represente.", "¿Qué diferencia hay entre un acto y una escena?", "Escribí tres parlamentos con acotaciones del hijo pródigo."],
    ["ry_Gl_uDH1k"],
    bib("Lucas 15:20-24", "El padre que corrió", ["“Y cuando aún estaba lejos, lo vio su padre, y fue movido a misericordia, y corrió, y se echó sobre su cuello, y le besó” (Lucas 15:20).",
        "“Porque este mi hijo muerto era, y ha revivido; se había perdido, y es hallado” (Lucas 15:24). Así nos recibe Dios cuando volvemos a Él."], "¿Qué sintió el hijo cuando su padre corrió a abrazarlo? ¿Qué te dice de Dios?"))

S[23] = sem("El verbo y sus tiempos", "El verbo: acción, estado; persona y número; presente, pasado y futuro; el infinitivo",
    [("PL", 62, 63), ("CL", 45, 46), ("CL", 71, 72), ("YA", 72, 74)],
    ["El <strong>verbo</strong> es la palabra que indica <strong>acción</strong> (<em>correr, leer</em>) o <strong>estado</strong> (<em>ser, estar</em>). Cambia según la <strong>persona</strong> (yo, vos, él…), el <strong>número</strong> (singular o plural) y el <strong>tiempo</strong>: "
     "<strong>presente</strong> (<em>canto</em>), <strong>pasado</strong> (<em>canté, cantaba</em>) o <strong>futuro</strong> (<em>cantaré</em>).",
     "El <strong>infinitivo</strong> es el nombre del verbo y termina en <strong>-ar, -er, -ir</strong> (<em>amar, temer, partir</em>). En los cuentos y las noticias se usan mucho los verbos en pasado: el <strong>pretérito perfecto simple</strong> (<em>llegó</em>) y el <strong>imperfecto</strong> (<em>llegaba</em>)."],
    ["Verbo: acción o estado.", "Persona, número y tiempo.", "Infinitivo: -ar, -er, -ir."],
    [CARP + "resolvé «Sobre el lenguaje» del capítulo 6 (págs. 45 y 46) y consultá el «Paradigma verbal» (págs. 71 y 72).",
     "Leé en <em>Yo amo aprender 4</em> «Verbos para contar» y resolvé las actividades.",
     "<strong>Cuadro comparativo:</strong> conjugá <em>amar</em>, <em>temer</em> y <em>partir</em> en presente, pretérito y futuro.",
     "<strong>Lección oral:</strong> contá qué hiciste ayer (pasado), qué hacés hoy (presente) y qué harás mañana (futuro)."],
    ["¿Qué es un verbo? Escribí cinco de acción.", "Escribí el infinitivo de: cantaba, leímos, escribirás, viven.", "Conjugá el verbo <em>orar</em> en presente para todas las personas."],
    ["xCK3JVp1yRQ", "Apv_rpJpNCg"],
    bib("Hebreos 13:8 · Apocalipsis 1:8", "Ayer, hoy y por los siglos", ["Los verbos cambian de tiempo, pero Jesús no cambia: “Jesucristo es el mismo ayer, y hoy, y por los siglos” (Hebreos 13:8).",
        "“Yo soy el Alfa y la Omega, principio y fin, dice el Señor, el que es y que era y que ha de venir, el Todopoderoso” (Apocalipsis 1:8)."], "Escribí algo que Dios hizo (pasado), algo que hace (presente) y algo que hará (futuro)."))

S[24] = sem("La tilde diacrítica y los homófonos", "Monosílabos con y sin tilde; palabras que suenan igual y se escriben distinto; repaso",
    [("PL", 64, 65), ("CL", 47, 48)],
    ["Los <strong>monosílabos</strong> (palabras de una sola sílaba) en general no llevan tilde: <em>sol, pan, fue, dio, vio</em>. Pero algunos la llevan para diferenciarse de otro con distinto significado: es la <strong>tilde diacrítica</strong>. "
     "<em>Él</em> (pronombre) / <em>el</em> (artículo); <em>tú</em> / <em>tu</em>; <em>mí</em> / <em>mi</em>; <em>sí</em> (afirmación) / <em>si</em> (condición); <em>té</em> (bebida) / <em>te</em>; <em>más</em> (cantidad) / <em>mas</em> (pero).",
     "Los <strong>homófonos</strong> son palabras que suenan igual pero se escriben distinto y significan otra cosa: <em>hola / ola, vaya / valla, tubo / tuvo, casa / caza, hecho / echo</em>."],
    ["Monosílabos: en general sin tilde.", "Tilde diacrítica: él, tú, mí, sí, té, más, dé, sé.", "Homófonos: suenan igual, se escriben distinto."],
    [CARP + "resolvé «Ortografía» del capítulo 6 (págs. 47 y 48).",
     "<strong>Juego de memoria:</strong> armá tarjetas de pares de homófonos con su dibujo y jugá en familia.",
     "Escribí oraciones con cada par: él/el, sí/si, más/mas, té/te.",
     "Resolvé el «Repasando, ando…» del capítulo 6 en el libro (pág. 65)."],
    ["Escribí cinco monosílabos con tilde diacrítica y su pareja sin tilde.", "Completá: <em>¿Querés ___ (te/té)? · ___ (Si/Sí), gracias · ___ (El/Él) libro es de ___ (el/él)</em>.", "Escribí una oración con: ola / hola, tubo / tuvo."],
    ["ekGU7amHAdI", "xCN7lNFqnCY"],
    bib("Mateo 5:37 · Santiago 5:12", "Que tu sí sea sí", ["Jesús enseñó: “Pero sea vuestro hablar: Sí, sí; no, no; porque lo que es más de esto, de mal procede” (Mateo 5:37).",
        "Un <em>sí</em> con tilde es una afirmación. Jesús nos pide que nuestro <em>sí</em> sea verdadero: que cumplamos lo que decimos."], "¿Hay algo que prometiste y todavía no cumpliste? ¿Qué vas a hacer?"))

# ------------------------------------------------------------------ Unidad 4 · Poesías y cartas
# Capítulo 7 · La poesía (PL 66-75 · CL 51-58)
S[25] = sem("La poesía: «Se mató un tomate»", "Leer poesía; verso, estrofa y rima",
    [("PL", 66, 69)],
    ["La <strong>poesía</strong> juega con las palabras, los sonidos y las imágenes para expresar emociones. Se escribe en <strong>versos</strong> (cada línea) que se agrupan en <strong>estrofas</strong>, separadas por un espacio.",
     "Muchos poemas tienen <strong>rima</strong>: palabras del final de los versos que suenan igual. Si coinciden todas las letras desde la última vocal tónica es <strong>rima consonante</strong> (<em>camino – vino</em>); si coinciden solo las vocales, <strong>asonante</strong> (<em>casa – mañana</em>). "
     "Esta semana leemos un poema divertido de <strong>Elsa Bornemann</strong>, una escritora argentina que escribió mucho para chicos."],
    ["Verso: cada línea. Estrofa: grupo de versos.", "Rima consonante y rima asonante.", "La poesía expresa emociones con imágenes y sonidos."],
    ["Leé el poema en voz alta con ritmo, como si fuera una canción.",
     "Contá los versos y las estrofas, y marcá con colores las rimas.",
     "<strong>Recitado:</strong> aprendé de memoria una estrofa y recitala a la familia.",
     "Buscá en un libro de poesía para chicos otro poema de Elsa Bornemann o de María Elena Walsh, y copialo con un dibujo."],
    ["¿Qué es un verso? ¿Y una estrofa?", "¿Cuántas estrofas tiene «Se mató un tomate»?", "Escribí dos pares de palabras con rima consonante y dos con rima asonante."],
    ["6OWSWSrKFss", "Y6ijs0ZOlXY"],
    bib("Salmo 96:1 · Efesios 5:19", "Cantad a Jehová", ["El libro de los Salmos es un libro de poesías y canciones para Dios. “Cantad a Jehová cántico nuevo; Cantad a Jehová, toda la tierra” (Salmo 96:1).",
        "Pablo nos anima a hablar “entre vosotros con salmos, con himnos y cánticos espirituales, cantando y alabando al Señor en vuestros corazones” (Efesios 5:19)."], "¿Cuál es tu canción favorita de alabanza? Copiá una estrofa en tu carpeta."))

S[26] = sem("Personificación, comparación e imágenes", "Los recursos poéticos; escribir un poema",
    [("PL", 70, 71), ("CL", 51, 52), ("YA", 77, 78)],
    ["Los poetas usan <strong>recursos</strong> para que sus palabras sean más bellas y expresivas. La <strong>personificación</strong> le da características humanas a cosas o animales (<em>el tomate lloraba</em>). "
     "La <strong>comparación</strong> relaciona dos cosas usando <em>como, parece, igual que</em> (<em>tus ojos son como estrellas</em>).",
     "Las <strong>imágenes sensoriales</strong> nos hacen ver, oír, oler, gustar o tocar lo que describe el poema (<em>el pan tibio y dorado</em>). La Biblia está llena de estos recursos: «Los ríos batan las manos» (Salmo 98:8)."],
    ["Personificación: lo no humano actúa como persona.", "Comparación: une dos cosas con «como».", "Imágenes sensoriales: los cinco sentidos."],
    [CARP + "hacé el «Taller de escritura» del capítulo 7: escribí un poema (págs. 51 y 52).",
     "Leé en <em>Yo amo aprender 4</em> «La descripción: el retrato» y escribí un retrato en verso de alguien de tu familia.",
     "Buscá en Salmo 1:3, Salmo 23:1, Salmo 98:8 e Isaías 55:12 personificaciones y comparaciones, y armá un cuadro.",
     "<strong>Collage poético:</strong> pegá imágenes de la naturaleza y escribí sobre cada una un verso con una personificación."],
    ["Explicá qué es la personificación y escribí un ejemplo.", "Escribí tres comparaciones sobre la creación de Dios.", "Copiá un verso con una imagen sensorial y decí a qué sentido apela."],
    ["h29tgI_zDOY", "0tnwFtY6Fvo"],
    bib("Isaías 55:12 · Salmo 1:3", "Los árboles aplauden", ["“Porque con alegría saldréis, y con paz seréis vueltos; los montes y los collados levantarán canción delante de vosotros, y todos los árboles del campo darán palmadas de aplauso” (Isaías 55:12).",
        "El que medita en la Palabra de Dios “será como árbol plantado junto a corrientes de aguas, Que da su fruto en su tiempo” (Salmo 1:3)."], "¿Qué recursos poéticos encontrás en estos versículos?"))

S[27] = sem("Oraciones bimembres y unimembres", "Sujeto y predicado; modificadores directo e indirecto",
    [("PL", 72, 73), ("CL", 53, 54), ("YA", 116, 119)],
    ["Las oraciones <strong>bimembres</strong> tienen dos partes: <strong>sujeto</strong> (de quién se habla) y <strong>predicado</strong> (lo que se dice del sujeto): <em>[El tomate rojo] [rodó por la mesa]</em>. "
     "Las <strong>unimembres</strong> no se pueden dividir: <em>¡Qué lindo día!, Llueve, Buenas noches</em>.",
     "El núcleo del sujeto es un sustantivo, y lo acompañan <strong>modificadores directos</strong> (artículos y adjetivos pegados a él: <em><u>el</u> tomate <u>rojo</u></em>) "
     "y <strong>modificadores indirectos</strong> (que se unen con una preposición: <em>el tomate <u>de la huerta</u></em>)."],
    ["Bimembre: sujeto + predicado. Unimembre: no se divide.", "Para encontrar el sujeto: ¿quién hace la acción?", "MD: artículo o adjetivo. MI: preposición + sustantivo."],
    [CARP + "resolvé «Sobre el lenguaje» del capítulo 7 (págs. 53 y 54).",
     "Leé en <em>Yo amo aprender 4</em> las páginas sobre la oración y resolvé las actividades.",
     "<strong>Juego de tarjetas:</strong> escribí cinco sujetos en tarjetas de un color y cinco predicados en otro; mezclalos y armá oraciones locas.",
     "Analizá tres versículos cortos: <em>Jesús lloró</em> (Juan 11:35), <em>Dios es amor</em> (1 Juan 4:8), <em>Jehová es mi pastor</em> (Salmo 23:1)."],
    ["Escribí dos oraciones bimembres y dos unimembres.", "Separá sujeto y predicado: <em>Los niños de la casa leyeron una novela.</em>", "Marcá el núcleo, el MD y el MI en: <em>la casa de mi abuela</em>."],
    ["9sIyWoR6SlU", "tvs0UpX93mw"],
    bib("Juan 11:35 · 1 Juan 4:8", "Las oraciones más cortas", ["“Jesús lloró” (Juan 11:35) es uno de los versículos más cortos de la Biblia: una oración bimembre con sujeto y predicado. Jesús lloró con sus amigas Marta y María porque las amaba… ¡y después resucitó a Lázaro!",
        "“Dios es amor” (1 Juan 4:8): tres palabras que dicen muchísimo."], "¿Qué te dice de Jesús que haya llorado con sus amigos?"))

S[28] = sem("Uso de la g y signos de interrogación y exclamación", "Reglas de la g; signos ¿? ¡!; repaso",
    [("PL", 74, 75), ("CL", 55, 56)],
    ["La <strong>g</strong> suena suave con <em>a, o, u</em> (<em>gato, gota, gusano</em>) y con <em>gue, gui</em> (<em>guerra, guitarra</em>); si queremos que la <em>u</em> suene, le ponemos diéresis: <em>pingüino, cigüeña</em>. "
     "Se escriben con g las palabras que empiezan con <em>geo-</em> (<em>geografía</em>) y los verbos terminados en <em>-ger, -gir</em> (<em>proteger, elegir</em>; menos <em>tejer, crujir</em>).",
     "En castellano, los <strong>signos de interrogación</strong> (¿?) y de <strong>exclamación</strong> (¡!) se escriben <strong>al principio y al final</strong> de la pregunta o la exclamación."],
    ["g suave: ga, go, gu, gue, gui. Diéresis: güe, güi.", "g en geo- y en los verbos -ger, -gir.", "¿? y ¡! se abren y se cierran."],
    [CARP + "resolvé «Ortografía» del capítulo 7 (págs. 55 y 56).",
     "<strong>Entrevista:</strong> prepará cinco preguntas, con sus signos, para un abuelo o una abuela sobre las canciones y poemas que aprendió de chico. Grabá o escribí las respuestas.",
     "Escribí un poema de cuatro versos que empiece con una exclamación y termine con una pregunta.",
     "Resolvé el «Repasando, ando…» del capítulo 7 en el libro (pág. 75)."],
    ["Completá con g, gu o gü: __itarra, pin__ino, __erra, __ato, ver__enza.", "Escribí la regla de los verbos terminados en -ger y -gir.", "Escribí dos preguntas y dos exclamaciones con los signos bien puestos."],
    ["k_GiO_nkVUg", "Y3AtDFPzQwo"],
    bib("Salmo 8:1, 3-4", "¡Cuán glorioso es tu nombre!", ["“¡Oh Jehová, Señor nuestro, Cuán glorioso es tu nombre en toda la tierra!” (Salmo 8:1).",
        "“Cuando veo tus cielos, obra de tus dedos, La luna y las estrellas que tú formaste, Digo: ¿Qué es el hombre, para que de él tengas memoria?” (Salmo 8:3-4). El salmista exclama y pregunta lleno de asombro."], "Escribí tu propia exclamación de alabanza a Dios y una pregunta que te gustaría hacerle."))

# Capítulo 8 · La carta y el correo electrónico (PL 76-83 · CL 59-66)
S[29] = sem("La carta: «Carta de una abuela a su nieta»", "Leer una carta; para qué escribimos cartas",
    [("PL", 76, 77), ("YA", 122, 125)],
    ["La <strong>carta</strong> es un texto que una persona (el <strong>remitente</strong>) le escribe a otra (el <strong>destinatario</strong>) que está lejos, para contarle algo, pedirle, agradecerle o saludarla.",
     "Esta semana leemos la carta de una abuela a su nieta. Antes de los teléfonos e internet, las cartas eran la forma más común de comunicarse con la familia lejana. ¡Y muchos libros de la Biblia son cartas!"],
    ["Carta: comunica a alguien que está lejos.", "Remitente: el que escribe. Destinatario: el que recibe.", "Gran parte del Nuevo Testamento son cartas (epístolas)."],
    ["Leé la carta y conversá: ¿qué le cuenta la abuela a la nieta? ¿Qué siente?",
     "<strong>Entrevista:</strong> preguntale a un abuelo o abuela si escribía o recibía cartas, a quién, y si guarda alguna. Si se puede, leanla juntos.",
     "Leé en <em>Yo amo aprender 4</em> las páginas de la biografía y escribí una pequeña biografía de un abuelo con lo que te contó.",
     "Hacé una lista de las cartas del Nuevo Testamento (Romanos, 1 y 2 Corintios, Gálatas…) y anotá a quién se escribió cada una."],
    ["¿Qué es una carta? ¿Para qué la escribimos?", "¿Quién es el remitente y quién el destinatario de la carta que leíste?", "Nombrá cinco cartas del Nuevo Testamento."],
    ["rhbXw28iHGg"],
    bib("2 Timoteo 1:2-5", "La fe de la abuela Loida", ["Pablo le escribió una carta a Timoteo y le recordó: “trayendo a la memoria la fe no fingida que hay en ti, la cual habitó primero en tu abuela Loida, y en tu madre Eunice, y estoy seguro que en ti también” (2 Timoteo 1:5).",
        "La fe en Jesús pasó de la abuela a la mamá y de la mamá al hijo."], "¿Quién te enseñó a vos de Jesús? Escribile una carta para agradecerle."))

S[30] = sem("Las partes de la carta y el correo electrónico", "Lugar y fecha, saludo, cuerpo, despedida y firma; el sobre; el e-mail; cuidados en internet",
    [("PL", 78, 79), ("CL", 59, 60), ("CL", 67, 68)],
    ["La carta tiene partes: <strong>lugar y fecha</strong> (arriba a la derecha), el <strong>saludo</strong> o encabezamiento (<em>Querida abuela:</em>), el <strong>cuerpo</strong> (lo que queremos contar), la <strong>despedida</strong> (<em>Un abrazo enorme,</em>) y la <strong>firma</strong>. "
     "En el <strong>sobre</strong> se escriben los datos del destinatario adelante y los del remitente atrás.",
     "El <strong>correo electrónico</strong> (e-mail) llega en segundos: tiene una <strong>dirección</strong> del destinatario (con @), un <strong>asunto</strong> y el mensaje. "
     "En internet hay que cuidarse: escribir solo a personas que conocemos, con permiso de un adulto, y nunca dar datos personales a desconocidos."],
    ["Lugar y fecha · saludo · cuerpo · despedida · firma.", "El e-mail: dirección, asunto y mensaje.", "En internet: solo con personas conocidas y con un adulto."],
    [CARP + "hacé el «Taller de escritura» del capítulo 8 (págs. 59 y 60) y «Educación digital» (págs. 67 y 68).",
     "<strong>Trabajo práctico:</strong> escribí una carta de verdad a un familiar lejano o a un misionero que conozca tu iglesia; armá el sobre y mandala por correo.",
     "Con un adulto, escribí un e-mail a un abuelo o un tío con asunto, saludo y despedida.",
     "<strong>Cuadro comparativo:</strong> carta en papel / correo electrónico: cuánto tarda, qué partes tiene, qué se necesita, ventajas."],
    ["Escribí las partes de una carta en orden.", "¿Qué datos van en el sobre?", "Escribí tres cuidados que hay que tener al usar internet."],
    ["Kdn81wnb0gY", "uxtW6THXJ4w"],
    bib("2 Corintios 3:2-3", "Sos una carta de Cristo", ["Pablo les escribió a los corintios: “siendo manifiesto que sois carta de Cristo… escrita no con tinta, sino con el Espíritu del Dios vivo; no en tablas de piedra, sino en tablas de carne del corazón” (2 Corintios 3:3).",
        "La gente «lee» cómo vivimos: nuestra vida puede mostrar a Jesús."], "Si tu vida fuera una carta, ¿qué leerían los demás sobre Jesús?"))

S[31] = sem("Sujeto, predicado y adverbio", "Núcleo del sujeto y del predicado; sujeto expreso y tácito; los adverbios",
    [("PL", 80, 81), ("CL", 61, 62), ("YA", 120, 121)],
    ["El <strong>núcleo del sujeto</strong> es un sustantivo y el <strong>núcleo del predicado</strong> es un verbo: <em>[Los <u>pájaros</u> del jardín] [<u>cantan</u> temprano]</em>. "
     "Cuando el sujeto no está escrito pero se sabe por el verbo, es <strong>sujeto tácito</strong>: <em>Leímos la carta</em> (nosotros).",
     "El <strong>adverbio</strong> acompaña al verbo y dice <strong>cómo, cuándo, dónde o cuánto</strong>: de modo (<em>bien, despacio</em>), de tiempo (<em>hoy, ayer, temprano</em>), de lugar (<em>aquí, lejos</em>) y de cantidad (<em>mucho, poco</em>). Los adverbios no cambian de género ni de número."],
    ["Núcleo del sujeto: sustantivo. Núcleo del predicado: verbo.", "Sujeto tácito: no está escrito, pero se sabe.", "Adverbios de modo, tiempo, lugar y cantidad."],
    [CARP + "resolvé «Sobre el lenguaje» del capítulo 8 (págs. 61 y 62).",
     "Leé en <em>Yo amo aprender 4</em> las páginas sobre sujeto y predicado y resolvé.",
     "<strong>Juego del adverbio:</strong> un familiar hace una acción «de cierta manera» (despacio, alegremente, enojado) y vos tenés que adivinar el adverbio.",
     "Analizá tres oraciones de la carta de la abuela: marcá sujeto, predicado, núcleos y adverbios."],
    ["Escribí el sujeto tácito de: <em>Corrimos al parque · Comiste todo · Cantaré mañana</em>.", "Escribí dos adverbios de cada clase.", "Analizá: <em>Mi hermana escribió ayer una carta.</em>"],
    ["W9vn4PU7e9Y", "1U0FhAKC2so"],
    bib("Lamentaciones 3:22-23", "Nuevas cada mañana", ["“Por la misericordia de Jehová no hemos sido consumidos, porque nunca decayeron sus misericordias. Nuevas son cada mañana; grande es tu fidelidad” (Lamentaciones 3:22-23).",
        "<em>Cada mañana</em> dice <strong>cuándo</strong>: Dios nos ama hoy, mañana y siempre."], "¿Cómo podés agradecerle a Dios <em>cada mañana</em>? Pensá una oración corta para decir al despertar."))

S[32] = sem("La h, las familias de palabras y el diccionario", "Reglas de la h; palabras primitivas y derivadas; usar el diccionario; repaso del año",
    [("PL", 82, 83), ("CL", 63, 64)],
    ["Se escriben con <strong>h</strong> las palabras que empiezan con <em>hie-, hue-, hui-</em> (<em>hielo, huevo, huir</em>), con <em>hum-</em> seguido de vocal (<em>humo, humano</em>) y todas las formas de los verbos <em>haber, hacer, hablar, habitar</em>.",
     "Una <strong>familia de palabras</strong> es un grupo de palabras que comparten la misma raíz: <em>flor → florero, florista, florecer, floral</em>. La primera es la <strong>primitiva</strong> y las demás, <strong>derivadas</strong>. "
     "Conocer la familia ayuda a escribir bien: si <em>hierba</em> lleva h, <em>herbario</em> también."],
    ["h en hie-, hue-, hui- y hum- + vocal.", "h en haber, hacer, hablar, habitar.", "Familia de palabras: misma raíz, primitiva y derivadas."],
    [CARP + "resolvé «Ortografía» del capítulo 8 (págs. 63 y 64).",
     "<strong>Juego con el diccionario:</strong> un familiar dice una palabra y gana el que la encuentra primero en el diccionario y lee su definición.",
     "Armá un árbol con familias de palabras: en el tronco la primitiva (<em>pan</em>, <em>mar</em>, <em>luz</em>) y en las ramas las derivadas.",
     "<strong>Lección oral final:</strong> elegí el texto que más te gustó escribir este año y leelo a la familia contando por qué lo elegiste.",
     "Resolvé el «Repasando, ando…» del capítulo 8 en el libro (pág. 83)."],
    ["Escribí cinco palabras con hie- o hue-.", "Escribí la familia de: mar, pan, flor.", "¿Qué fue lo que más te gustó leer este año? ¿Por qué?"],
    ["M26AnHTB9dc", "rKpwOGZlVLE", "OskfBGraJZk"],
    bib("Juan 20:31 · Juan 1:1, 14", "Para que creáis", ["Juan explica por qué escribió su Evangelio: “Pero éstas se han escrito para que creáis que Jesús es el Cristo, el Hijo de Dios, y para que creyendo, tengáis vida en su nombre” (Juan 20:31).",
        "“En el principio era el Verbo… Y aquel Verbo fue hecho carne, y habitó entre nosotros” (Juan 1:1, 14). Jesús es la Palabra de Dios."], "Este año aprendiste a leer y escribir mejor. ¿Cómo vas a usar ese regalo para conocer más a Jesús?"))

IMAGENES = {
    1: ("Lycalopex gymnocercus.jpg", "Un zorro gris pampeano", "El <strong>zorro pampeano</strong>, protagonista de muchos cuentos de Gustavo Roldán sobre los animales del monte."),
    5: ("Colibrí, Picaflor Trochilidae.jpg", "Un picaflor", "Un <strong>picaflor</strong>: bate sus alas tan rápido que parece quedarse quieto en el aire. Dios lo diseñó así."),
    9: ("Reading a newspaper. Catania, Italy.jpg", "Un hombre lee el diario", "Un hombre lee el <strong>diario</strong>: las noticias informan sobre hechos reales y actuales."),
    14: ("Buen Retiro Teatro de titeres.jpg", "Un teatro de títeres", "Un <strong>teatro de títeres</strong> en Madrid. Las historietas y los títeres cuentan historias con imágenes y diálogos."),
    18: ("Gutenberg press.png", "La imprenta de Gutenberg", "La <strong>imprenta de Gutenberg</strong>: el primer gran libro que imprimió fue la Biblia, hacia 1455."),
    29: ("Máquina de Escribir Remington.jpg", "Una máquina de escribir antigua", "Una <strong>máquina de escribir</strong>: con ella se escribieron muchas cartas antes de las computadoras."),
}

# ---------------------------------------------------------------- circuito de lectura anual (anexo)
WS = "https://es.wikisource.org/wiki/"
YT = "https://www.youtube.com/watch?v="


def _v(id_, txt):
    return f'<a href="{YT}{id_}" target="_blank" rel="noopener">{txt}</a>'


CIRCUITO = [
    dict(id="lectura-1", semanas=(1, 4), titulo="El león, la bruja y el ropero", autor="C. S. Lewis (1898-1963) · Las crónicas de Narnia",
         tipo="Novela de fantasía cristiana", enlace=None,
         desc="Cuatro hermanos, Peter, Susan, Edmund y Lucy, atraviesan un viejo ropero y llegan a Narnia, un país donde la Bruja Blanca hace que siempre sea invierno y nunca Navidad. "
              "Edmund traiciona a sus hermanos, y Aslan, el gran león, da su vida en lugar de él… y vuelve a vivir. Lewis, un profesor que había vuelto a la fe en Cristo, escribió esta historia para que los chicos descubrieran el evangelio de otra manera.",
         actividad="Armá un <strong>cuadro comparativo</strong>: lo que hace Aslan / lo que hizo Jesús (Juan 10:11; Romanos 5:8). Dibujá el mapa de Narnia con el farol, el castillo de la bruja y la Mesa de Piedra."),
    dict(id="lectura-2", semanas=(5, 8), titulo="Hudson Taylor: la aventura más profunda", autor="Janet y Geoff Benge · Héroes cristianos de ayer y de hoy",
         tipo="Biografía de un misionero", enlace=None,
         desc="Hudson Taylor (1832-1905) era un joven inglés que sintió que Dios lo llamaba a China. Aprendió chino, se vistió como los chinos para acercarse a ellos y fundó la Misión al Interior de China, "
              "que llevó el evangelio a provincias donde nadie lo había escuchado. Aprendió a confiar en Dios para todo: «La obra de Dios, hecha a la manera de Dios, nunca carecerá de los recursos de Dios».",
         actividad="Ubicá China en un planisferio y trazá el viaje en barco desde Inglaterra. Escribí tres decisiones de fe de Hudson Taylor. Video: " + _v("vRpNdUebzqQ", "Hudson Taylor para niños") + "."),
    dict(id="lectura-3", semanas=(9, 12), titulo="Cuentos de la selva", autor="Horacio Quiroga (1878-1937)",
         tipo="Cuentos de autor · dominio público", enlace=(WS + "Cuentos_de_la_selva", "Leer o descargar en Wikisource"),
         desc="Quiroga vivió en la selva de Misiones y escribió estos cuentos para sus hijos: animales que hablan y se ayudan, como «La tortuga gigante», que carga a un hombre enfermo hasta Buenos Aires, "
              "«Las medias de los flamencos» o «El loro pelado». Son cuentos de autor argentinos, como los de Gustavo Roldán que leímos en el capítulo 1.",
         actividad="Elegí tres cuentos y completá un <strong>cuadro</strong>: título, personajes, problema, solución. «La tortuga gigante» muestra la gratitud: ¿qué dice la Biblia de devolver bien por bien? (Lucas 6:31)."),
    dict(id="lectura-4", semanas=(13, 16), titulo="El príncipe Caspian", autor="C. S. Lewis · Las crónicas de Narnia",
         tipo="Novela de fantasía cristiana", enlace=None,
         desc="Los cuatro hermanos vuelven a Narnia, pero han pasado cientos de años: los narnianos viven escondidos y ya casi nadie cree en Aslan. Lucy lo ve primero, pero los demás no le creen. "
              "Tendrán que seguir a Aslan aunque no lo vean, para ayudar al joven príncipe Caspian a recuperar su reino.",
         actividad="Conversá: ¿por qué Lucy siguió a Aslan aunque los demás no lo veían? Leé Juan 20:29 y 2 Corintios 5:7. Escribí una <strong>carta</strong> de Lucy a sus hermanos contándoles por qué confía en Aslan."),
    dict(id="lectura-5", semanas=(17, 20), titulo="Amy Carmichael: rescate en la India", autor="Janet y Geoff Benge · Héroes cristianos de ayer y de hoy",
         tipo="Biografía de una misionera", enlace=None,
         desc="Amy Carmichael (1867-1951) nació en Irlanda del Norte y de chica le pedía a Dios ojos azules… ¡pero los tenía marrones! Ya grande entendió por qué: en la India, vestida como las mujeres de allí y con sus ojos oscuros, "
              "pudo rescatar a cientos de chicas y chicos en peligro y les dio un hogar en Dohnavur, donde vivió más de cincuenta años sin volver a su país.",
         actividad="Hacé una <strong>línea de tiempo</strong> con cinco momentos de la vida de Amy. Conversá: ¿por qué Dios no le dio ojos azules? (Romanos 8:28). Video: " + _v("mqDeIoHMmyE", "Amy Carmichael para niños") + "."),
    dict(id="lectura-6", semanas=(21, 24), titulo="La travesía del Viajero del Alba", autor="C. S. Lewis · Las crónicas de Narnia",
         tipo="Novela de fantasía cristiana", enlace=None,
         desc="Lucy y Edmund, junto con su primo Eustace —un chico egoísta y quejoso—, viajan con el rey Caspian en el barco Viajero del Alba hacia el fin del mundo. "
              "Eustace se convierte en dragón por su avaricia y solo Aslan puede quitarle esa piel: una hermosa imagen de cómo Cristo nos cambia el corazón.",
         actividad="Dibujá las islas que visita el barco. Escribí una <strong>noticia</strong> sobre la transformación de Eustace, con volanta, título y copete. Leé 2 Corintios 5:17."),
    dict(id="lectura-7", semanas=(25, 28), titulo="Gladys Aylward: la pequeña gran mujer", autor="Janet y Geoff Benge · Héroes cristianos de ayer y de hoy",
         tipo="Biografía de una misionera", enlace=None,
         desc="Gladys Aylward (1902-1970) era una empleada doméstica de Londres; la misión le dijo que no podía ir a China porque no tenía estudios. Ahorró peso por peso, viajó sola en tren cruzando Asia y llegó a Yangcheng. "
              "Allí abrió una posada para viajeros donde contaba historias de la Biblia, y durante la guerra guió a casi cien chicos a pie por las montañas hasta un lugar seguro.",
         actividad="Prepará una <strong>entrevista imaginaria</strong> a Gladys Aylward con cinco preguntas y sus respuestas, con los signos ¿? bien puestos. Video: " + _v("OafdZzoBVCA", "La misión de Gladys Aylward") + "."),
    dict(id="lectura-8", semanas=(29, 32), titulo="David Livingstone: la expedición africana", autor="Janet y Geoff Benge · Héroes cristianos de ayer y de hoy",
         tipo="Biografía de un misionero y explorador", enlace=None,
         desc="David Livingstone (1813-1873) empezó a trabajar en una fábrica de algodón a los diez años y estudiaba de noche. Fue médico y misionero en África, exploró ríos y cataratas que los europeos no conocían, "
              "y luchó para terminar con el comercio de esclavos. Cuando murió, sus amigos africanos llevaron su cuerpo a pie más de mil kilómetros hasta la costa.",
         actividad="Ubicá en un mapa de África el río Zambeze y las cataratas Victoria. Escribí una <strong>carta</strong> de Livingstone a su familia contando un día en África. Video: " + _v("DIkS0FpW2UE", "David Livingstone para niños") + "."),
]


def _anexo():
    filas = "".join(f'<tr class="{"odd" if k % 2 == 0 else "even"}">\n<td>Semanas {c["semanas"][0]} a {c["semanas"][1]}</td>\n'
                    f'<td><a href="#{c["id"]}"><em>{c["titulo"]}</em></a></td>\n<td>{c["autor"]}</td>\n<td>{c["tipo"]}</td>\n</tr>\n'
                    for k, c in enumerate(CIRCUITO))
    html = ('<section id="circuito" class="level2">\n<h2>📖 Un libro para cada mes</h2>\n'
            "<p>Leer todos los días es lo que más ayuda a leer y a escribir mejor. Este circuito propone <strong>ocho lecturas</strong>, una cada cuatro semanas, que alternan "
            "<strong>tres novelas de Las crónicas de Narnia</strong>, de C. S. Lewis, <strong>cuatro biografías de misioneros</strong> que confiaron en Dios en lugares lejanos, "
            "y los <strong>Cuentos de la selva</strong> de Horacio Quiroga, un clásico argentino. En 4.º grado lo ideal es <strong>leer solo 20 minutos por día</strong> y, una o dos veces por semana, leer juntos en voz alta y conversar.</p>\n"
            '<table>\n<thead>\n<tr class="header">\n<th>Cuándo</th>\n<th>Libro</th>\n<th>Autor</th>\n<th>Tipo</th>\n</tr>\n</thead>\n<tbody>\n'
            + filas + "</tbody>\n</table>\n"
            '<div class="recordar">\n<p>💡 ¿Dónde consigo los libros?</p>\n<ul>\n'
            "<li>Los <strong>Cuentos de la selva</strong> son de <strong>dominio público</strong>: se leen gratis en Wikisource, que también permite bajarlos en PDF o EPUB (botón «Descargar»).</li>\n"
            "<li><strong>Las crónicas de Narnia</strong> y las biografías de la colección <strong>Héroes cristianos de ayer y de hoy</strong> (Editorial JUCUM) tienen <strong>derechos de autor vigentes</strong>: "
            "no hay PDF gratuito legal. Se consiguen en librerías cristianas, en bibliotecas, en versión digital o prestados. Las biografías tienen videos, enlazados en cada libro.</li>\n"
            "<li>Para seguir leyendo: <em>Heidi</em> (Johanna Spyri), <em>El pequeño peregrino</em> (adaptación de John Bunyan), <em>La silla de plata</em> y <em>El caballo y el muchacho</em> (C. S. Lewis), "
            "y otras biografías de la misma colección: George Müller, Corrie ten Boom, Eric Liddell o Jim Elliot.</li>\n"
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
             "<li><strong>¿Dónde y cuándo</strong> pasa la historia?</li>\n<li><strong>Resumen:</strong> situación inicial, conflicto y resolución, en un párrafo cada uno.</li>\n"
             "<li><strong>La escena que más me gustó</strong>, con un dibujo o un collage.</li>\n"
             "<li><strong>Mirada bíblica:</strong> ¿qué enseñanza encontré? ¿Qué versículo se relaciona con el libro?</li>\n"
             "<li><strong>Mi opinión:</strong> de 1 a 5 estrellas ⭐, y a quién se lo recomendaría y por qué.</li>\n</ol>\n"
             "<p>Al terminar cada biografía, prepará una <strong>lección oral</strong> de tres minutos: «Un héroe de la fe», con un mapa del país donde sirvió.</p>\n</section>\n")
    return html


MATERIA["anexo"] = dict(id="lectura", titulo="📖 Circuito de lectura anual", corto="📖 Circuito de lectura", color=4,
                        resumen="Un libro para cada mes: tres novelas de Narnia, cuatro biografías de misioneros y los Cuentos de la selva de Quiroga, con actividades y una ficha de lectura.",
                        html=_anexo(), nav=[("circuito", "Un libro para cada mes"), ("ficha-lectura", "Ficha de lectura")])

for _c in CIRCUITO:
    for _n in range(_c["semanas"][0], _c["semanas"][1] + 1):
        S[_n]["actividades"] = S[_n]["actividades"] + [
            f'📖 <strong>Circuito de lectura:</strong> seguí leyendo <a href="#{_c["id"]}"><em>{_c["titulo"]}</em></a>, 20 minutos por día.']

SEMANAS = S
for _n, _img in IMAGENES.items():
    S[_n]["imagen"] = _img

EVALUACIONES = {
    4: dict(tipo="mensual", n=1, titulo="Evaluación mensual 1", semanas=(1, 4),
        consignas=["<strong>Cuento de autor:</strong> ¿qué es un cuento de autor? Escribí el nombre del autor de «El zorro y las nubes».",
                   "<strong>Estructura:</strong> escribí la situación inicial, el conflicto y la resolución de un cuento que hayas leído este mes.",
                   "<strong>Narrador:</strong> reescribí en primera persona: <em>El zorro miró las nubes y se puso a soñar.</em>",
                   "<strong>Comunicación:</strong> nombrá el emisor, el receptor, el mensaje, el código y el canal en una carta que te manda tu abuela.",
                   "<strong>Tildación:</strong> clasificá y poné tilde si hace falta: cafe, lapiz, murcielago, camion, mesa, arbol.",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación» del capítulo 1, «El cuento de autor» (págs. 9 y 10). Donde habla de un acto escolar, imaginá una invitación a un cumpleaños familiar.",
                   "<strong>Mirada bíblica:</strong> ¿por qué Jesús enseñaba con parábolas? Nombrá una."],
        claves=["Narración breve inventada por un autor conocido · Gustavo Roldán.", "Se valora que distinga las tres partes.", "Miré las nubes y me puse a soñar.",
                "Emisor: la abuela · receptor: yo · mensaje: lo que dice · código: el castellano escrito · canal: el papel.",
                "café (aguda), lápiz (grave), murciélago (esdrújula), camión (aguda), mesa (grave), árbol (grave).",
                "Se corrige con el capítulo 1 del libro de Polimanual.", "Para enseñar verdades de Dios con ejemplos sencillos; por ejemplo, la oveja perdida."]),
    8: dict(tipo="mensual", n=2, titulo="Evaluación mensual 2", semanas=(5, 8),
        consignas=["<strong>Leyenda:</strong> escribí tres características de las leyendas.",
                   "<strong>Comparar:</strong> armá un cuadro con dos columnas, cuento de autor y leyenda: autor, cómo se transmite, qué busca.",
                   "<strong>Párrafos:</strong> escribí un texto de dos párrafos sobre el picaflor. Usá punto y seguido, punto y aparte y punto final.",
                   "<strong>Diptongo e hiato:</strong> separá en sílabas y clasificá: puerta, poeta, día, ciudad, león.",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación» del capítulo 2, «La leyenda» (págs. 17 y 18).",
                   "<strong>Mirada bíblica:</strong> ¿qué dice Lucas 12:6-7 sobre los pajarillos?"],
        claves=["Anónima, con muchas versiones, transmitida oralmente, explica un origen, mezcla lo real y lo fantástico (tres).",
                "Cuento: autor conocido, escrito, busca entretener · Leyenda: anónima, oral, explica un origen.",
                "Se valora el uso correcto de los puntos y las mayúsculas.", "puer-ta (diptongo), po-e-ta (hiato), dí-a (hiato), ciu-dad (diptongo), le-ón (hiato).",
                "Se corrige con el capítulo 2 del libro de Polimanual.", "Que ninguno está olvidado delante de Dios, y que nosotros valemos más que muchos pajarillos."]),
    12: dict(tipo="trimestral", n=3, titulo="Integradora del 1.er trimestre", semanas=(1, 12),
        consignas=["<strong>Géneros:</strong> armá un cuadro comparativo de cuento de autor, leyenda y noticia: ¿es real o inventado? ¿Quién lo escribe? ¿Para qué?",
                   "<strong>Noticia:</strong> escribí una noticia sobre un hecho de tu familia con volanta, título, copete y cuerpo.",
                   "<strong>Conectores:</strong> uní las oraciones con conectores: <em>Llovió mucho. El río creció. Los vecinos ayudaron.</em>",
                   "<strong>Sinónimos y antónimos:</strong> escribí un sinónimo y un antónimo de: alegre, comenzar, grande.",
                   "<strong>Ortografía:</strong> completá con b o v: escri_ir, in_ierno, can_iaba, ama_a, nue_o.",
                   "<strong>Tildes:</strong> poné tilde donde haga falta: pajaro, cancion, raiz, Maria, reloj.",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación» del capítulo 3, «La noticia» (págs. 25 y 26).",
                   "<strong>Lección oral:</strong> contá el libro del circuito de lectura que más te gustó.",
                   "<strong>Mirada bíblica:</strong> ¿qué quiere decir la palabra «evangelio»? ¿Cuál es esa noticia?"],
        claves=["Cuento: inventado, autor conocido, entretener · Leyenda: inventada, anónima, explicar un origen · Noticia: real, periodista, informar.",
                "Debe tener las cuatro partes y responder qué, quién, dónde y cuándo.", "Por ejemplo: Llovió mucho; por eso, el río creció. Entonces los vecinos ayudaron.",
                "contento / triste · empezar / terminar · enorme / pequeño (por ejemplo).", "escribir, invierno, cambiaba, amaba, nuevo.", "pájaro, canción, raíz, María, reloj (sin tilde).",
                "Se corrige con el capítulo 3 del libro de Polimanual.", "Se valora que cuente personajes, problema y final.", "«Buena noticia»: que Jesús vino a salvarnos."]),
    16: dict(tipo="mensual", n=4, titulo="Evaluación mensual 4", semanas=(13, 16),
        consignas=["<strong>Historieta:</strong> dibujá una historieta de cuatro viñetas con globos de diálogo, de pensamiento y una onomatopeya.",
                   "<strong>Partes:</strong> explicá qué es una viñeta, un globo y un cartucho.",
                   "<strong>Sustantivos:</strong> clasificá: Mendoza, rebaño, alegría, mesa, Pedro, enjambre.",
                   "<strong>Plural en z:</strong> escribí el plural de: pez, lápiz, cruz, voz.",
                   "<strong>Diminutivos y aumentativos:</strong> escribí los de: casa, pez, zapato.",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación» del capítulo 4, «La historieta» (págs. 33 y 34).",
                   "<strong>Mirada bíblica:</strong> ¿qué le dijo David a Goliat?"],
        claves=["Se valora que use los recursos de la historieta.", "Viñeta: cada cuadro · globo: lo que dicen o piensan · cartucho: la voz del narrador.",
                "Propios: Mendoza, Pedro · colectivos: rebaño, enjambre · abstracto: alegría · concreto individual: mesa.",
                "peces, lápices, cruces, voces.", "casita / casona · pececito / pezote · zapatito / zapatón.", "Se corrige con el capítulo 4 del libro de Polimanual.",
                "«Tú vienes a mí con espada… mas yo vengo a ti en el nombre de Jehová» (1 Samuel 17:45)."]),
    20: dict(tipo="mensual", n=5, titulo="Evaluación mensual 5", semanas=(17, 20),
        consignas=["<strong>Texto expositivo:</strong> ¿para qué sirve? Nombrá cuatro paratextos.",
                   "<strong>Estudiar:</strong> subrayá las ideas principales de un párrafo del libro de Ciencias Naturales y escribí un resumen de dos oraciones.",
                   "<strong>Adjetivos:</strong> escribí cuatro adjetivos para describir un paisaje y el gentilicio de Salta y de Córdoba.",
                   "<strong>Concordancia:</strong> corregí: <em>los flor amarillo · una árboles alto</em>.",
                   "<strong>Coma:</strong> poné las comas: <em>Juan traé pan leche queso y fruta.</em>",
                   "<strong>-ción / -sión:</strong> completá: televi__, can__, deci__, ilu__.",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación» del capítulo 5, «Texto expositivo e instructivo» (págs. 41 y 42).",
                   "<strong>Mirada bíblica:</strong> ¿qué hacían los creyentes de Berea con las Escrituras?"],
        claves=["Para explicar un tema · título, subtítulos, imágenes, epígrafes, negritas, recuadros.", "Se valora que el resumen conserve las ideas principales.",
                "Por ejemplo: verde, amplio, silencioso, luminoso · salteño, cordobés.", "las flores amarillas · unos árboles altos.", "Juan, traé pan, leche, queso y fruta.",
                "televisión, canción, decisión, ilusión.", "Se corrige con el capítulo 5 del libro de Polimanual.", "Las escudriñaban cada día para ver si lo que oían era verdad."]),
    24: dict(tipo="trimestral", n=6, titulo="Integradora del 2.º trimestre", semanas=(13, 24),
        consignas=["<strong>Teatro:</strong> escribí una escena corta de la historia de Zaqueo (Lucas 19:1-10) con tres personajes, parlamentos y acotaciones.",
                   "<strong>Comparar:</strong> armá un cuadro comparativo de historieta y texto teatral: cómo hablan los personajes, cómo se indican los gestos, quién los lee o los ve.",
                   "<strong>Verbos:</strong> conjugá <em>caminar</em> en presente, pretérito y futuro para <em>yo</em> y <em>nosotros</em>. Escribí el infinitivo de: leímos, escribirás, viven.",
                   "<strong>Clases de palabras:</strong> en <em>El pequeño Zaqueo subió rápido al árbol alto</em>, señalá artículo, sustantivos, adjetivos, verbo y adverbio.",
                   "<strong>Tilde diacrítica:</strong> completá: <em>¿Querés ___ (te/té)? · ___ (Si/Sí), gracias · Este regalo es para ___ (mi/mí).</em>",
                   "<strong>Homófonos:</strong> escribí una oración con <em>ola</em> y otra con <em>hola</em>.",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación» del capítulo 6, «El texto teatral» (págs. 49 y 50).",
                   "<strong>Lección oral:</strong> representá tu escena de Zaqueo con la familia.",
                   "<strong>Mirada bíblica:</strong> ¿qué significa «Jesucristo es el mismo ayer, y hoy, y por los siglos»?"],
        claves=["Se valora el formato: nombre del personaje, parlamento y acotaciones entre paréntesis.",
                "Historieta: globos y dibujos, se lee · Teatro: parlamentos y acotaciones, se representa y se ve.",
                "camino, caminé, caminaré · caminamos, caminamos, caminaremos · leer, escribir, vivir.",
                "Artículo: el · sustantivos: Zaqueo, árbol · adjetivos: pequeño, alto · verbo: subió · adverbio: rápido.", "té · Sí · mí.",
                "Se valora el uso correcto de la h.", "Se corrige con el capítulo 6 del libro de Polimanual.", "Se valora la entonación y el uso de los gestos.", "Que Jesús no cambia: es siempre fiel."]),
    28: dict(tipo="mensual", n=7, titulo="Evaluación mensual 7", semanas=(25, 28),
        consignas=["<strong>Poesía:</strong> escribí un poema de dos estrofas sobre la creación con al menos una rima, una personificación y una comparación.",
                   "<strong>Recursos:</strong> indicá qué recurso hay en: <em>Los ríos batan las manos</em> · <em>Será como árbol plantado junto a corrientes de aguas</em>.",
                   "<strong>Oraciones:</strong> clasificá en bimembres y unimembres: <em>¡Qué hermoso! · Mi hermano canta · Llueve · El sol sale temprano.</em>",
                   "<strong>Sujeto y predicado:</strong> separá y marcá el MD y el MI: <em>Los pájaros del bosque cantaban alegres.</em>",
                   "<strong>Ortografía:</strong> completá con g, gu o gü: pin__ino, __itarra, prote__er, __eografía.",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación» del capítulo 7, «La poesía» (págs. 57 y 58).",
                   "<strong>Mirada bíblica:</strong> ¿qué libro de la Biblia está formado por poesías y canciones?"],
        claves=["Se valoran las rimas y los recursos.", "Personificación · comparación.", "Unimembres: ¡Qué hermoso!, Llueve · bimembres: Mi hermano canta, El sol sale temprano.",
                "[Los pájaros del bosque] [cantaban alegres] · MD: Los · MI: del bosque.", "pingüino, guitarra, proteger, geografía.",
                "Se corrige con el capítulo 7 del libro de Polimanual.", "Los Salmos."]),
    32: dict(tipo="anual", n=8, titulo="Integradora anual", semanas=(1, 32),
        consignas=["<strong>Carta:</strong> escribí una carta a un misionero o a un familiar lejano contándole lo que aprendiste este año. Incluí lugar y fecha, saludo, cuerpo, despedida y firma.",
                   "<strong>Géneros del año:</strong> armá un cuadro comparativo con cuento, leyenda, noticia, historieta, texto expositivo, teatro, poesía y carta: ¿para qué sirve cada uno?",
                   "<strong>Análisis:</strong> en <em>Ayer mi abuela escribió una carta larga</em>, marcá sujeto y predicado, sus núcleos, el adverbio y el adjetivo.",
                   "<strong>Sujeto tácito:</strong> escribí el sujeto tácito de: <em>Leímos Narnia · Cantarás mañana</em>.",
                   "<strong>Ortografía:</strong> completá con h si hace falta: _uevo, _ielo, _ablar, _oja, _umo, _ermoso.",
                   "<strong>Familias de palabras:</strong> escribí cuatro palabras de la familia de <em>flor</em> y de <em>mar</em>.",
                   "<strong>Repaso general:</strong> poné las tildes y las comas: <em>Maria compro lapices cuadernos y un libro de poesia.</em>",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación» del capítulo 8, «La carta y el e-mail» (págs. 65 y 66).",
                   "<strong>Lección oral final:</strong> presentá en tres minutos un héroe de la fe del circuito de lectura, con un mapa.",
                   "<strong>Mirada bíblica:</strong> ¿por qué Juan dice que escribió su Evangelio? (Juan 20:31)."],
        claves=["Se valoran las cinco partes de la carta, la ortografía y la claridad.",
                "Cuento y leyenda: narrar · noticia: informar · historieta: narrar con imágenes · expositivo: explicar · teatro: representar · poesía: expresar emociones · carta: comunicarse a distancia.",
                "Sujeto: mi abuela (núcleo: abuela) · predicado: Ayer escribió una carta larga (núcleo: escribió) · adverbio: ayer · adjetivo: larga.",
                "Nosotros · vos (tú).", "huevo, hielo, hablar, hoja, humo, hermoso.", "florero, florista, florecer, floral · marea, marino, marinero, maremoto.",
                "María compró lápices, cuadernos y un libro de poesía.", "Se corrige con el capítulo 8 del libro de Polimanual.",
                "Se valora la claridad, el orden y el mapa.", "Para que creamos que Jesús es el Cristo, el Hijo de Dios, y creyendo tengamos vida en su nombre."]),
}
