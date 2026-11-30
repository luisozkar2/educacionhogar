"""Lengua (Prácticas del Lenguaje) · 6.º grado · 32 semanas + anexo «Circuito de lectura anual» (datos para generar.py).

Libros: PL = Polimanual Miniaturas 6 · Prácticas del Lenguaje, libro de estudio (págs. impresas = PDF) ·
CL = Polimanual Miniaturas 6 · Carpeta de actividades de Lengua (págs. impresas; PDF = +2) ·
YA = Yo amo aprender 6 (págs. impresas; PDF = +3), como complemento.
No se usa el capítulo 6 de Yo amo aprender 6 («La pata de mono»), por ser un cuento de terror.
Circuito de lectura: solo se enlazan textos de dominio público en Wikisource; Narnia y las biografías se consiguen en librerías o bibliotecas.
Citas bíblicas: Reina-Valera 1960.
"""

MATERIA = dict(
    clave="lengua", archivo="lengua.html", nombre="Lengua", icono="📚",
    titulo="Lengua 6", hero_h1="Lectores, autores y periodistas",
    hero_p="Ciencia ficción, Aladino y Las mil y una noches, mitos griegos, una novela policial, poesía, noticias, opiniones y publicidad: un año para leer mucho, escribir con propósito y hablar con claridad, porque Dios es el Dios que habla.",
    deco="📚🚀🔍",
    paleta=[("#ff6b6b", "#ffe3e3"), ("#9775fa", "#f3f0ff"), ("#40c057", "#ebfbee"), ("#4dabf7", "#e7f5ff"), ("#ff922b", "#fff4e6")],
    intro_texto=[
        "Este año vamos a viajar a mundos de ciencia ficción, a la Bagdad de Aladino, al Olimpo de los mitos griegos y a la oficina de un detective. Vamos a escribir diarios, noticias, cuentos, poemas y textos de opinión, y a estudiar cómo funciona nuestra lengua: la frase sustantiva, los verbos, el sujeto y el predicado, los complementos y la tilde.",
        "Dios es un Dios que habla: creó el mundo con su Palabra y se dio a conocer en un libro, la Biblia. Jesús mismo es llamado «el Verbo» (Juan 1:1). Por eso leer y escribir bien es un regalo para conocerlo y servir a los demás. Al final encontrás el <a href=\"#lectura\">📖 Circuito de lectura anual</a>.",
    ],
    rutina=("<p>El año tiene <strong>32 semanas</strong>. En Lengua conviene trabajar <strong>un rato todos los días</strong>:</p>\n<ol>\n"
            "<li><strong>Todos los días:</strong> 20 a 30 minutos de <strong>lectura libre</strong> del libro del <a href=\"#lectura\">circuito de lectura</a> del mes.</li>\n"
            "<li><strong>Lunes y martes:</strong> leer «📖 Para leer», las páginas del libro y mirar el video.</li>\n"
            "<li><strong>Miércoles y jueves:</strong> hacer las «✏️ Actividades»: planificar, escribir un borrador, revisar y pasar en limpio.</li>\n"
            "<li><strong>Viernes:</strong> responder «📝 Para escribir en la carpeta» y conversar la «🕊️ Mirada bíblica».</li>\n</ol>\n"
            "<p>Al escribir, seguí siempre tres pasos: <strong>planificar</strong>, <strong>escribir un borrador</strong> y <strong>revisar</strong> (ortografía, puntuación, coherencia) antes de pasarlo en limpio.</p>"),
    anteojos=["El lenguaje, la imaginación, la belleza de la poesía y el don de contar historias",
              "La mentira, la manipulación de la publicidad, las palabras que hieren en las redes",
              "Jesús, la Palabra hecha carne, que redime también nuestra manera de hablar",
              "Usar las palabras para edificar, informar con verdad, opinar con respeto y anunciar el Evangelio"],
    unidades=[
        dict(id="u1", titulo="Mundos de ciencia ficción", corto="Ciencia ficción",
             resumen="Cuentos de ciencia ficción, el diario personal, relatos interplanetarios, la noticia y la frase sustantiva.",
             versiculo=("En el principio creó Dios los cielos y la tierra", "Génesis 1:1"),
             semanas=list(range(1, 8))),
        dict(id="u2", titulo="Historias con deseos", corto="Historias con deseos",
             resumen="Aladino y Las mil y una noches, el teatro, los mitos clásicos y la gramática: verbos, pronombres y puntuación.",
             versiculo=("Deléitate asimismo en Jehová, Y él te concederá las peticiones de tu corazón", "Salmo 37:4"),
             semanas=list(range(8, 15))),
        dict(id="u3", titulo="Misterios, fantasía y poesía", corto="Misterios y poesía",
             resumen="La novela policial, el cuento fantástico, la poesía, redes de palabras, el predicado y sus complementos.",
             versiculo=("Gloria de Dios es encubrir un asunto; Pero honra del rey es escudriñarlo", "Proverbios 25:2"),
             semanas=list(range(15, 22))),
        dict(id="u4", titulo="Textos del mundo", corto="Textos del mundo",
             resumen="La divulgación científica, el texto de opinión, el blog y las redes, la publicidad, los verbos regulares y la antología.",
             versiculo=("Sea vuestra palabra siempre con gracia, sazonada con sal", "Colosenses 4:6"),
             semanas=list(range(22, 29))),
        dict(id="u5", titulo="Camino a la secundaria", corto="Camino a la secundaria",
             resumen="Técnicas de estudio, la monografía, la exposición oral, la carta formal y la feria del libro.",
             versiculo=("Procura con diligencia presentarte a Dios aprobado, como obrero que no tiene de qué avergonzarse", "2 Timoteo 2:15"),
             semanas=list(range(29, 33))),
    ],
    notas=[
        "<strong>Yo amo aprender 6</strong> · Ministerio de Educación de la Ciudad de Buenos Aires, 2026. Complemento de distribución gratuita (ciencia ficción, Aladino y la gramática de la oración). Se citan las páginas del libro impreso; el enlace abre el PDF en esa página. No usamos el capítulo 6 («La pata de mono»), por ser un relato de terror.",
        "<strong>Polimanual Miniaturas 6 · Prácticas del Lenguaje</strong> · Libro de estudio (edición nacional, 2025), con ocho capítulos: el mito, el cuento policial, la publicidad y la propaganda, la poesía, el cuento de ciencia ficción, el artículo de divulgación científica, la novela de aventuras y la nota de opinión, más técnicas de estudio y una antología. Cada capítulo trae lectura comprensiva, teoría, «Sobre el lenguaje», ortografía y «Repasando, ando…».",
        "<strong>Polimanual Miniaturas 6 · Carpeta de actividades</strong> · Talleres de escritura, actividades de lenguaje y ortografía, una <strong>evaluación por capítulo</strong>, educación digital, un proyecto final y el paradigma verbal. Las evaluaciones de la carpeta forman parte de las evaluaciones de esta plataforma.",
        "<strong>Diseño Curricular · 6.º grado</strong> y <strong>NAP</strong> de Lengua para el segundo ciclo: los temas de esta planificación siguen los dos documentos.",
        "<strong>Circuito de lectura</strong> · Los textos de dominio público se enlazan en <a href=\"https://es.wikisource.org\" target=\"_blank\" rel=\"noopener\">Wikisource</a>, una biblioteca libre que permite descargarlos en PDF o EPUB. <em>Las Crónicas de Narnia</em> y las biografías de misioneros tienen derechos de autor vigentes: se consiguen en librerías cristianas, bibliotecas o prestados.",
        "<strong>Biblia</strong> · Las citas siguen la versión Reina-Valera 1960.",
        "<strong>Videos</strong> · Son públicos en YouTube. <strong>Conviene que un adulto los mire antes.</strong>",
        "<strong>Imágenes</strong> · Vienen de Wikimedia Commons. Si alguna no carga, el recuadro ofrece buscarla en Google Imágenes.",
    ],
)

from grado import descargas_area  # noqa: E402  (grado.py está en la misma carpeta)
MATERIA["descargas"] = descargas_area("lengua")
MATERIA["descargas_texto"] = "Los libros que usamos en Lengua este año: el libro de estudio y la carpeta de actividades de Polimanual Miniaturas 6, y los complementos."

S = {}


def sem(titulo, tema, libro, leer, recordar, actividades, carpeta, videos, biblia):
    return dict(titulo=titulo, tema=tema, libro=libro, leer=leer, recordar=recordar, actividades=actividades,
                carpeta=carpeta, videos=videos, biblia=biblia)


def bib(ref, titulo, texto, conversar):
    return dict(ref=ref, titulo=titulo, texto=texto, conversar=conversar)


S[1] = sem("Bajo un cielo lleno de datos", "Cuento de ciencia ficción: «La nube»; de palabras está hecho el texto",
    [("YA", 8, 13)],
    ["La <strong>ciencia ficción</strong> imagina cómo sería el mundo si la ciencia y la tecnología avanzaran de cierta manera: viajes espaciales, robots, inventos, ciudades del futuro. En «La nube», los personajes viven bajo un cielo lleno de datos, en un mundo donde la tecnología lo controla casi todo.",
     "Estos relatos nos invitan a pensar: ¿qué pasaría si…? ¿Nos ayuda la tecnología o nos domina? Para entender bien un cuento, prestamos atención al <strong>escenario</strong>, a los <strong>personajes</strong>, al <strong>conflicto</strong> y a las palabras que crean ese mundo (el vocabulario técnico)."],
    ["Ciencia ficción: lo que podría pasar si la ciencia avanzara.", "Escenario futurista + avance científico + conflicto humano.", "Las palabras técnicas ayudan a crear el mundo del relato."],
    ["Leé «La nube» y armá un <strong>glosario</strong> con las palabras técnicas o inventadas.",
     "Hacé un <strong>cuadro</strong>: ¿qué tecnología aparece? ¿Qué beneficios trae? ¿Qué problemas causa?",
     "Conversá con tu familia: ¿qué tecnologías de hoy parecían ciencia ficción hace 50 años?"],
    ["¿Cómo es el mundo en el que transcurre «La nube»?", "¿Qué es la ciencia ficción?", "¿La tecnología del cuento ayuda o perjudica a los personajes? Justificá."],
    ["Qdnv80lwnkc", "I1mdT_CqHlQ"],
    bib("Génesis 1:1 · Salmo 8:3-6", "El Creador de todo", ["La ciencia ficción imagina mundos nuevos. Pero el primer mundo lo imaginó y creó Dios: “En el principio creó Dios los cielos y la tierra” (Génesis 1:1).",
        "Al ser humano, Dios lo hizo “poco menor que los ángeles” y le dio dominio sobre las obras de sus manos (Salmo 8:5-6). Nuestra creatividad viene de Él."], "¿Qué invento te gustaría que existiera para ayudar a las personas?"))

S[2] = sem("Diarios del futuro", "El diario personal: Iván y Abril cuentan su historia",
    [("YA", 14, 15)],
    ["El <strong>diario personal</strong> es un texto en el que alguien escribe, día a día, lo que vive, piensa y siente. Se escribe en <strong>primera persona</strong>, lleva la <strong>fecha</strong> y suele empezar con «Querido diario». En el libro, Iván y Abril cuentan en sus diarios lo que les pasa en su mundo.",
     "Al escribir un diario usamos tiempos verbales del pasado para contar lo que ocurrió («hoy fui…, estaba…») y del presente para expresar lo que sentimos ahora."],
    ["Primera persona, fecha, sentimientos y reflexiones.", "Es un texto íntimo: lo escribimos para nosotros.", "Muchos personajes de la Biblia escribieron oraciones personales: los Salmos."],
    ["Escribí tres páginas del <strong>diario de un personaje</strong> de «La nube».",
     "Empezá tu propio <strong>diario personal</strong> esta semana; podés incluir una oración a Dios cada día.",
     "Leé un salmo de David y descubrí qué sentía cuando lo escribió (por ejemplo, el Salmo 13)."],
    ["¿Qué características tiene el diario personal?", "¿En qué persona se escribe? ¿Por qué?", "Escribí una entrada de tu diario sobre un día especial."],
    ["_v6_rFQ77-4", "Oc1kW405JSg"],
    bib("Salmo 13:1-5 · Salmo 62:8", "Derramad delante de él vuestro corazón", ["Muchos Salmos son como páginas de un diario: David escribía lo que sentía. “¿Hasta cuándo, Jehová? ¿Me olvidarás para siempre?… Mas yo en tu misericordia he confiado” (Salmo 13:1, 5).",
        "“Esperad en él en todo tiempo, oh pueblos; Derramad delante de él vuestro corazón” (Salmo 62:8)."], "¿Te ayuda escribir lo que sentís? ¿Y contárselo a Dios?"))

S[3] = sem("Relatos interplanetarios", "Viaje en el tiempo: relatos interplanetarios; un invento para el futuro",
    [("YA", 16, 21)],
    ["Los relatos de ciencia ficción suelen tener <strong>viajes en el tiempo</strong> o al espacio, otros planetas, naves y seres de otros mundos. Autores como Julio Verne, Ray Bradbury o Isaac Asimov imaginaron futuros que, en parte, se hicieron realidad: el submarino, los viajes a la Luna, las computadoras.",
     "Para escribir un relato de ciencia ficción hay que imaginar un <strong>invento</strong> o un avance científico, ubicarlo en un escenario y pensar qué <strong>conflicto</strong> provoca."],
    ["Ingredientes: avance científico + escenario + conflicto.", "Julio Verne imaginó el viaje a la Luna en 1865.", "La aventura «que nunca termina»: el lector imagina qué pasa después."],
    ["Inventá un aparato del futuro: dibujalo, poné nombre y explicá cómo funciona (página 20 del libro).",
     "Escribí el <strong>comienzo</strong> de un relato interplanetario con tu invento.",
     "Leé un capítulo de <em>Viaje al centro de la Tierra</em> de Julio Verne (ver el circuito de lectura)."],
    ["¿Qué elementos tienen los relatos interplanetarios?", "Describí tu invento en cinco líneas.", "¿Qué inventos imaginados por la ciencia ficción hoy existen?"],
    ["LNFKLsNEYW4", "21TE6xiZkIk"],
    bib("Salmo 90:2-4 · 2 Pedro 3:8", "Señor del tiempo", ["Nosotros soñamos con viajar en el tiempo; Dios está por encima del tiempo: “Desde el siglo y hasta el siglo, tú eres Dios… Porque mil años delante de tus ojos Son como el día de ayer, que pasó” (Salmo 90:2, 4).",
        "“Para con el Señor un día es como mil años, y mil años como un día” (2 Pedro 3:8)."], "Si pudieras viajar en el tiempo, ¿a qué momento de la Biblia te gustaría ir?"))

S[4] = sem("Escribir ciencia ficción", "Cuando los relatos salen al mundo: escribir y publicar un cuento de ciencia ficción",
    [("PL", 48, 53), ("YA", 22, 23), ("CL", 35, 36)],
    ["¡Llegó el momento de escribir tu propio cuento de ciencia ficción! Primero <strong>planificá</strong>: personaje, invento o avance científico, escenario, conflicto y desenlace. Después escribí un <strong>borrador</strong> y revisalo.",
     "En Polimanual vas a leer «¡Cómo se divertían!», de <strong>Isaac Asimov</strong>: en el año 2157, Margie y Tommy estudian en casa con un maestro mecánico y encuentran un libro de papel que cuenta cómo aprendían los chicos «hace siglos». Cuando tu cuento esté listo, «sale al mundo»: lo compartís con lectores."],
    ["Planificar → escribir → revisar → compartir.", "Usá conectores de tiempo y descripciones del escenario.", "Un buen título despierta curiosidad."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé el taller de escritura «Un cuento sobre el futuro» (págs. 35 y 36).",
     "Escribí tu <strong>cuento de ciencia ficción</strong> completo (una o dos carillas) y pasalo en limpio con ilustraciones.",
     "Grabá un <strong>audiolibro</strong> leyendo tu cuento y compartilo con tu familia.",
     "Repasá los temas de las semanas 1 a 4 para la evaluación."],
    ["¿Qué pasos seguiste para escribir tu cuento?", "Copiá el comienzo de tu cuento.", "¿Qué fue lo más difícil de escribir?"],
    ["I1mdT_CqHlQ"],
    bib("Habacuc 2:2 · Juan 20:31", "Escribí la visión", ["Dios le dijo al profeta: “Escribe la visión, y declárala en tablas, para que corra el que leyere en ella” (Habacuc 2:2).",
        "Juan explicó por qué escribió su evangelio: “éstas se han escrito para que creáis que Jesús es el Cristo” (Juan 20:31). Escribir tiene un propósito."], "¿Para qué te gustaría que sirvieran tus escritos?"))

S[5] = sem("¿Un mundo de ciencia ficción?", "Explorando mundos posibles: qué dicen los autores sobre la ciencia ficción",
    [("YA", 24, 29), ("PL", 52, 53)],
    ["Los escritores de ciencia ficción reflexionaron sobre su género. Algunos dicen que sirve para <strong>advertir</strong> sobre los peligros de la tecnología; otros, para <strong>imaginar</strong> soluciones. Ray Bradbury, por ejemplo, escribió sobre un futuro en el que se quemaban los libros.",
     "Hoy vivimos cosas que parecían ciencia ficción: teléfonos que son computadoras, inteligencia artificial, viajes espaciales privados. Por eso conviene preguntarnos qué uso queremos darle a la tecnología."],
    ["La ciencia ficción puede advertir o imaginar soluciones.", "Las entrevistas a autores nos ayudan a entender sus obras.", "Opinar con fundamentos: «Pienso que… porque…»."],
    ["Leé las opiniones de los autores en el libro y armá un <strong>cuadro</strong>: autor, qué dice de la ciencia ficción, si estás de acuerdo.",
     "<strong>Debate familiar:</strong> ¿la tecnología nos acerca o nos aleja de los demás?",
     "Escribí un párrafo de opinión sobre el uso de las pantallas."],
    ["¿Para qué sirve la ciencia ficción, según los autores?", "Nombrá tres tecnologías actuales que parecían ciencia ficción.", "Escribí tu opinión sobre la tecnología con dos argumentos."],
    ["LNFKLsNEYW4", "Vcs2SqdrKgE"],
    bib("Eclesiastés 1:9-10 · Proverbios 4:7", "Nada nuevo debajo del sol", ["“¿Qué es lo que fue? Lo mismo que será… y nada hay nuevo debajo del sol” (Eclesiastés 1:9). Las tecnologías cambian, pero el corazón humano necesita lo mismo: a Dios.",
        "“Sabiduría ante todo; adquiere sabiduría” (Proverbios 4:7). La sabiduría nos ayuda a usar bien la tecnología."], "¿Qué reglas sabias tiene tu familia para usar la tecnología?"))

S[6] = sem("Somos periodistas", "Cuando la ciencia ficción se vuelve noticia; la ciencia que no es ficción; la noticia periodística",
    [("YA", 30, 35)],
    ["La <strong>noticia</strong> informa un hecho real, reciente y de interés. Tiene <strong>volanta</strong>, <strong>título</strong>, <strong>copete</strong> y <strong>cuerpo</strong>, y responde a las preguntas: ¿qué?, ¿quién?, ¿cuándo?, ¿dónde?, ¿cómo? y ¿por qué?",
     "A veces la ciencia ficción «se vuelve noticia»: un avance científico real parece salido de un cuento. Para escribir noticias hay que distinguir los <strong>hechos</strong> (comprobables) de las <strong>opiniones</strong>, y buscar fuentes confiables."],
    ["Pirámide invertida: lo más importante primero.", "Las 6 preguntas de la noticia.", "Hecho: se puede comprobar. Opinión: lo que alguien piensa."],
    ["Elegí una noticia científica real y reescribila con sus partes.",
     "Escribí una <strong>noticia del futuro</strong> sobre el invento que imaginaste en la semana 3.",
     "Armá un <strong>diario familiar</strong> con tu noticia, un pronóstico y una entrevista."],
    ["Nombrá las partes de una noticia.", "Respondé las seis preguntas para tu noticia.", "¿Por qué es importante buscar fuentes confiables?"],
    ["xU_Nn_ArxDw", "VYxR5j98h0E"],
    bib("Isaías 52:7 · Lucas 2:10", "Buenas nuevas", ["“¡Cuán hermosos son sobre los montes los pies del que trae alegres nuevas, del que anuncia la paz, del que trae nuevas del bien, del que publica salvación!” (Isaías 52:7).",
        "El ángel anunció la mejor noticia de la historia: “os doy nuevas de gran gozo… os ha nacido hoy… un Salvador” (Lucas 2:10-11)."], "¿Qué título le pondrías a la noticia de la resurrección de Jesús?"))

S[7] = sem("La frase sustantiva", "La frase sustantiva y sus modificadores; la concordancia; pronombres personales y posesivos",
    [("YA", 36, 40), ("PL", 44, 45), ("CL", 29, 30)],
    ["La <strong>frase sustantiva</strong> tiene como núcleo un sustantivo, que puede estar acompañado por <strong>modificadores</strong>: el <strong>modificador directo</strong> (artículos y adjetivos: «<em>la</em> nave <em>gigante</em>») y el <strong>modificador indirecto</strong> (una construcción con preposición: «la nave <em>de los exploradores</em>»).",
     "El núcleo y sus modificadores <strong>concuerdan</strong> en género y número. Los <strong>pronombres personales</strong> (yo, tú/vos, él, nosotros…) reemplazan al sustantivo, y los <strong>posesivos</strong> (mi, tu, su, nuestro…) indican pertenencia."],
    ["MD: artículos y adjetivos. MI: preposición + frase.", "Concordancia: «las naves espaciales», no «las nave espacial».", "Pronombres: evitan repeticiones."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé «La construcción sustantiva. Pronombres» (págs. 29 y 30).",
     "Analizá diez frases sustantivas de «La nube»: marcá núcleo, MD y MI.",
     "<strong>Juego:</strong> armá frases sustantivas cada vez más largas agregando modificadores («el perro → el perro negro → el perro negro de mi tía»).",
     "Reescribí un párrafo reemplazando sustantivos repetidos por pronombres."],
    ["Marcá núcleo, MD y MI: «Los astronautas valientes de la misión».", "Corregí la concordancia: «Los planeta lejano».", "Escribí tres oraciones con pronombres posesivos."],
    ["ifig_zHvow8", "psykueKjx5M"],
    bib("Juan 1:1-3, 14", "El Verbo se hizo carne", ["Juan presenta a Jesús con un sustantivo: el Verbo, la Palabra. “En el principio era el Verbo, y el Verbo era con Dios, y el Verbo era Dios… Y aquel Verbo fue hecho carne, y habitó entre nosotros” (Juan 1:1, 14).",
        "Jesús es la Palabra con la que Dios nos habla de la manera más clara."], "¿Qué nos dice Jesús de cómo es Dios?"))

S[8] = sem("Verbos y monosílabos", "Los verbos y sus tiempos; monosílabos que llevan tilde",
    [("YA", 41, 45), ("PL", 54, 57), ("CL", 37, 42)],
    ["Los <strong>verbos</strong> expresan acciones, estados o procesos y cambian según la <strong>persona</strong>, el <strong>número</strong>, el <strong>tiempo</strong> (presente, pasado, futuro) y el <strong>modo</strong>. En la narración se usan el pretérito perfecto simple (acciones) y el pretérito imperfecto (descripciones).",
     "Los <strong>monosílabos</strong> (palabras de una sola sílaba) en general no llevan tilde, salvo cuando hay que distinguir significados: la <strong>tilde diacrítica</strong>. Por ejemplo: <em>él</em> (pronombre) / <em>el</em> (artículo), <em>tú</em> / <em>tu</em>, <em>mí</em> / <em>mi</em>, <em>sí</em> / <em>si</em>, <em>té</em> / <em>te</em>, <em>más</em> / <em>mas</em>, <em>dé</em> / <em>de</em>, <em>sé</em> / <em>se</em>."],
    ["Pretérito perfecto simple: acciones terminadas (llegó).", "Pretérito imperfecto: descripciones (era, llovía).", "Tilde diacrítica: él, tú, mí, sí, té, más, dé, sé."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé «El verbo y los verboides» y «Los prefijos. Usos de <em>b</em> y <em>v</em>» (págs. 37 a 40). La evaluación del capítulo 5 (págs. 41 y 42) forma parte de la evaluación mensual.",
     "Armá un <strong>memotest</strong> de pares de monosílabos con y sin tilde, con oraciones de ejemplo.",
     "Subrayá los verbos de Marcos 4:35-41 y clasificalos según el tiempo.",
     "Repasá los temas de las semanas 5 a 8 para la evaluación."],
    ["Poné tilde donde corresponda: «El trajo te para mi» · «Si, el sabe que tu lo ayudaste».", "Conjugá «viajar» en pretérito perfecto simple e imperfecto (yo, él, nosotros).", "¿Qué es la tilde diacrítica?"],
    ["xCN7lNFqnCY", "ekGU7amHAdI"],
    bib("Mateo 5:37 · Santiago 5:12", "Que tu sí sea sí", ["Jesús enseñó: “Pero sea vuestro hablar: Sí, sí; no, no; porque lo que es más de esto, de mal procede” (Mateo 5:37).",
        "Un «sí» con tilde es una afirmación clara. Dios quiere que nuestras palabras sean confiables."], "¿Por qué es importante cumplir lo que decimos?"))

S[9] = sem("Aladino I", "«Aladino y la lámpara maravillosa»: el comienzo; antes de entrar en la cueva",
    [("YA", 46, 53)],
    ["«Aladino y la lámpara maravillosa» es uno de los relatos más famosos de <em>Las mil y una noches</em>, una colección de cuentos orientales que Scheherezade le contaba al sultán cada noche. Aladino es un muchacho pobre de una ciudad de Oriente.",
     "Un hechicero lo engaña para que entre a una cueva llena de tesoros y le traiga una vieja <strong>lámpara</strong>. Lo que nadie sabe es que, al frotarla, aparece un genio capaz de cumplir deseos. Es un relato <strong>maravilloso</strong>: lo mágico aparece como algo natural."],
    ["Relato maravilloso: lo mágico es natural en ese mundo.", "Las mil y una noches: cuentos dentro de un cuento.", "Personajes: Aladino, el hechicero, el genio, la princesa Badrulbudur."],
    ["Leé la primera parte del cuento y armá un <strong>cuadro de personajes</strong>: cómo son, qué quieren.",
     "Dibujá la cueva de los tesoros según la descripción del texto.",
     "Contá oralmente el comienzo del cuento a un familiar."],
    ["¿Quién era Aladino al comienzo del cuento?", "¿Por qué el hechicero necesitaba a Aladino?", "¿Qué es un relato maravilloso?"],
    ["Imd5pUt9ekM", "cGzgdnVWiJo"],
    bib("Proverbios 13:11 · 1 Timoteo 6:9-10", "Riquezas fáciles", ["El hechicero quería riquezas y poder sin esfuerzo, y por eso engañó a Aladino. La Biblia advierte: “Las riquezas de vanidad disminuirán; Pero el que recoge con mano laboriosa las aumenta” (Proverbios 13:11).",
        "“Raíz de todos los males es el amor al dinero” (1 Timoteo 6:10)."], "¿Por qué el amor al dinero lleva a hacer cosas malas?"))

S[10] = sem("Aladino II", "Aladino ingresa a la cueva, conoce a Badrulbudur y el final; lo maravilloso en Aladino",
    [("YA", 53, 56)],
    ["Con la ayuda del genio, Aladino se vuelve rico, se casa con la princesa <strong>Badrulbudur</strong> y vive en un palacio. Pero el hechicero vuelve para recuperar la lámpara… El final muestra cómo el ingenio y la valentía vencen al engaño.",
     "En el cuento hay elementos <strong>maravillosos</strong> (el genio, el anillo mágico, el palacio que vuela) y estructuras típicas de los cuentos tradicionales: el héroe humilde, el villano, las pruebas y el final feliz."],
    ["Estructura: situación inicial → conflicto → pruebas → desenlace.", "Elementos maravillosos: objetos mágicos y seres sobrenaturales.", "El héroe humilde que triunfa es típico de los cuentos tradicionales."],
    ["Ordená en una <strong>historieta</strong> de ocho viñetas los hechos principales del cuento.",
     "Hacé una lista de los elementos maravillosos y explicá qué función cumplen.",
     "<strong>Pregunta para pensar:</strong> ¿qué deseos le pedirías a la lámpara? Después compará con lo que pidió Salomón (1 Reyes 3)."],
    ["¿Cómo termina el cuento?", "Nombrá tres elementos maravillosos.", "¿Qué le pedirías a la lámpara? ¿Y qué le pidió Salomón a Dios?"],
    ["Xt61l3kAREo", "Q0Jt_oPqmNE"],
    bib("1 Reyes 3:5-12 · Mateo 6:33", "Si pudieras pedir cualquier cosa", ["Dios le dijo a Salomón: “Pide lo que quieras que yo te dé” (1 Reyes 3:5). Salomón no pidió riquezas ni poder, sino “corazón entendido para juzgar a tu pueblo” (v. 9). A Dios le agradó, y le dio sabiduría… y también riquezas.",
        "Jesús enseñó: “buscad primeramente el reino de Dios y su justicia, y todas estas cosas os serán añadidas” (Mateo 6:33)."], "Si Dios te dijera «pedí lo que quieras», ¿qué le pedirías?"))

S[11] = sem("Aladino en el escenario", "Los orígenes de «Aladino»; más historias de Las mil y una noches; el texto teatral",
    [("YA", 57, 63)],
    ["<em>Las mil y una noches</em> llegó a Europa en el siglo XVIII gracias a la traducción de Antoine Galland, que agregó cuentos como «Aladino» y «Simbad el marino». Hoy estas historias se adaptaron al cine y al <strong>teatro</strong>.",
     "El <strong>texto teatral</strong> está escrito para ser representado. Tiene <strong>diálogos</strong> (con el nombre del personaje que habla) y <strong>acotaciones</strong> entre paréntesis, que indican gestos, movimientos y escenarios. Se organiza en actos y escenas."],
    ["Teatro: diálogos + acotaciones.", "Actos y escenas.", "Puesta en escena: actores, escenografía, vestuario, luces, sonido."],
    ["Transformá una escena de «Aladino» en <strong>texto teatral</strong> (YA, pág. 58).",
     "Representá la escena con tu familia o con títeres y filmala.",
     "Leé otra historia de <em>Las mil y una noches</em> con un adulto (por ejemplo, «Simbad el marino»)."],
    ["¿Cómo llegó Las mil y una noches a Europa?", "¿Qué son las acotaciones? Escribí dos.", "¿Qué elementos forman la puesta en escena?"],
    ["Pf2u-yWv4rU"],
    bib("Salmo 119:105 · Lucas 15:20", "La lámpara verdadera", ["La lámpara de Aladino concedía deseos. La Biblia habla de otra lámpara: “Lámpara es a mis pies tu palabra, Y lumbrera a mi camino” (Salmo 119:105).",
        "La Palabra de Dios no nos da todo lo que queremos, pero nos muestra el camino correcto."], "¿Qué versículo te ayudó a tomar una buena decisión?"))

S[12] = sem("Sin repetir", "Referencias pronominales; cuando el sujeto o el verbo no se expresan; expresiones sinónimas",
    [("YA", 64, 68), ("PL", 26, 27), ("CL", 13, 14)],
    ["Para que un texto no sea repetitivo y esté bien conectado, usamos <strong>referencias</strong>: en lugar de repetir «Aladino», decimos «él», «el muchacho», «el joven», o directamente no lo nombramos. Los <strong>pronombres</strong> y las <strong>expresiones sinónimas</strong> retoman lo que ya se dijo.",
     "A veces el sujeto no aparece escrito: es un <strong>sujeto tácito</strong> o desinencial, que se reconoce por la terminación del verbo («Entró en la cueva» → él). También el verbo puede omitirse si ya se mencionó: «Aladino eligió la lámpara; el hechicero, el oro»."],
    ["Referentes: pronombres, sinónimos, expresiones equivalentes.", "Sujeto tácito: se reconoce por el verbo.", "Evitar repeticiones hace el texto más claro y ágil."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé «Coherencia y cohesión» (págs. 13 y 14).",
     "Reescribí un párrafo lleno de repeticiones usando pronombres y sinónimos.",
     "Marcá con flechas, en un fragmento de «Aladino», a qué se refiere cada pronombre.",
     "Repasá los temas de las semanas 1 a 12 para la integradora."],
    ["Reemplazá las repeticiones: «Aladino encontró la lámpara. Aladino frotó la lámpara y de la lámpara salió un genio».", "Escribí el sujeto tácito: «Llegamos tarde» · «Viajaron a Oriente».", "Escribí tres expresiones sinónimas para «el genio»."],
    ["Wsu0V2eQ8sE", "hyutwj9Kq1s"],
    bib("Isaías 9:6", "Muchos nombres para uno", ["La Biblia usa muchas expresiones para referirse a Jesús: “y se llamará su nombre Admirable, Consejero, Dios Fuerte, Padre Eterno, Príncipe de Paz” (Isaías 9:6).",
        "También lo llama Cordero, Pastor, Luz, Camino, Pan de vida… Cada nombre muestra algo de quién es."], "¿Cuál de los nombres de Jesús te gusta más? ¿Por qué?"))

S[13] = sem("Preguntas, pausas y citas", "Componentes del sujeto; pronombres interrogativos y exclamativos; puntos suspensivos y comillas",
    [("YA", 69, 73), ("PL", 28, 29), ("CL", 15, 16)],
    ["El <strong>sujeto</strong> puede ser simple (un núcleo: «Aladino corrió») o compuesto (dos o más núcleos: «Aladino y la princesa escaparon»). Los <strong>pronombres interrogativos y exclamativos</strong> (qué, quién, cómo, cuándo, dónde, cuánto, cuál) llevan tilde: «¿<strong>Quién</strong> frotó la lámpara?».",
     "Los <strong>puntos suspensivos</strong> (…) indican una pausa, suspenso o algo que no se termina de decir. Las <strong>comillas</strong> («» o “”) se usan para citar palabras textuales de otra persona o destacar una palabra."],
    ["Sujeto simple: un núcleo. Compuesto: dos o más.", "Interrogativos y exclamativos con tilde.", "Comillas: citas textuales. Puntos suspensivos: suspenso o enumeración incompleta."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé «Diptongo y hiato. El uso de la coma» (págs. 15 y 16).",
     "Escribí una <strong>entrevista imaginaria</strong> a Aladino con diez preguntas usando pronombres interrogativos.",
     "Buscá en la Biblia tres citas textuales y copialas entre comillas con su referencia.",
     "Escribí el final de un cuento de suspenso usando puntos suspensivos."],
    ["Poné tilde: «¿Que querés?» · «Dijo que vendría» · «¡Como brilla!».", "Marcá el sujeto y decí si es simple o compuesto: «Mi hermano y yo leímos el cuento».", "¿Para qué se usan las comillas? Dá un ejemplo."],
    ["brHAhetjQb8", "F-SC3PtsSqY"],
    bib("Mateo 16:15-16", "¿Quién decís que soy yo?", ["Jesús les hizo a sus discípulos la pregunta más importante: “Y vosotros, ¿quién decís que soy yo?” Pedro respondió: “Tú eres el Cristo, el Hijo del Dios viviente” (Mateo 16:15-16).",
        "Es una pregunta que cada persona tiene que responder."], "¿Cómo responderías vos la pregunta de Jesús?"))

S[14] = sem("Los trabajos de Hércules", "El mito: «Los trabajos de Hércules» (versión de Pablo Gauna); estructura y marco narrativo",
    [("PL", 8, 13), ("CL", 3, 4)],
    ["Los <strong>mitos</strong> son relatos antiguos con los que los pueblos intentaban explicar el origen del mundo, de los seres humanos y de los fenómenos naturales. En Polimanual vas a leer «Los trabajos de Hércules», en la versión del escritor argentino Pablo Gauna: el héroe griego debe cumplir doce trabajos imposibles, como vencer al león de Nemea, a la Hidra de Lerna o traer a Cerbero del inframundo.",
     "Los mitos tienen <strong>dioses</strong>, <strong>héroes</strong> y <strong>seres sobrenaturales</strong>, se transmitieron oralmente y siguen una <strong>estructura narrativa</strong>: situación inicial, conflicto, acciones y desenlace, dentro de un <strong>marco narrativo</strong> (tiempo, lugar y personajes). Los leemos como literatura y como parte de la cultura, sabiendo que esos dioses no existen: los cristianos creemos en el único Dios verdadero."],
    ["Mito: explica orígenes con dioses, héroes y seres sobrenaturales.", "Estructura: situación inicial, conflicto, acciones, desenlace.", "Marco narrativo: tiempo, lugar y personajes."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé el taller de escritura «Escribimos un mito» (págs. 3 y 4).",
     "Leé el mito y resolvé la <strong>lectura comprensiva</strong> de Polimanual (literal, inferencial y crítica).",
     "Armá un <strong>cuadro comparativo</strong>: mito griego, leyenda y relato bíblico (¿quién lo cuenta?, ¿es verdad?, ¿qué explica?).",
     "Investigá el origen de tres expresiones que vienen de los mitos («un trabajo de Hércules», «talón de Aquiles», «caja de Pandora»)."],
    ["¿Qué es un mito?", "¿Cuál de los trabajos de Hércules te pareció más difícil? ¿Por qué?", "¿En qué se diferencian los dioses griegos del Dios de la Biblia?"],
    ["C__DjNWCjGE", "d5EqkyVZQxs"],
    bib("Hechos 17:22-25", "Al Dios no conocido", ["En Atenas, ciudad llena de templos a los dioses griegos, Pablo encontró un altar “AL DIOS NO CONOCIDO” y dijo: “Al que vosotros adoráis, pues, sin conocerle, es a quien yo os anuncio. El Dios que hizo el mundo y todas las cosas que en él hay… no habita en templos hechos por manos humanas” (Hechos 17:23-24).",
        "Hércules tuvo que ganarse la gloria con su fuerza; el Evangelio anuncia que Jesús hizo el trabajo que nosotros no podíamos hacer."], "¿Qué diferencia hay entre los héroes de los mitos y Jesús?"))

S[15] = sem("¿Para qué hablamos?", "Las funciones del lenguaje y las variedades lingüísticas; usos del punto y reglas de acentuación",
    [("PL", 14, 17), ("CL", 5, 10)],
    ["Usamos el lenguaje con distintas <strong>funciones</strong>: <strong>informativa</strong> (dar datos), <strong>expresiva</strong> (mostrar lo que sentimos), <strong>apelativa</strong> (pedir o convencer), <strong>poética</strong> (jugar con la belleza de las palabras), <strong>metalingüística</strong> (hablar sobre el lenguaje) y <strong>fática</strong> (abrir o mantener la comunicación: «¿Hola?, ¿me escuchás?»).",
     "No todos hablamos igual: hay <strong>variedades lingüísticas</strong> según la región (en Córdoba y en Corrientes se habla distinto), la edad, el grupo social y la situación. En ortografía repasamos el <strong>punto</strong> (seguido, aparte y final) y las <strong>reglas de acentuación</strong>."],
    ["Funciones: informativa, expresiva, apelativa, poética, metalingüística, fática.", "Variedades lingüísticas: región, edad, grupo, situación.", "Punto seguido, punto y aparte, punto final."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé «Las funciones del lenguaje. Variedades lingüísticas» y «Usos del punto. Reglas de acentuación» (págs. 5 a 8). La evaluación del capítulo 1 (págs. 9 y 10) forma parte de la evaluación mensual.",
     "Escribí seis oraciones, una para cada función del lenguaje.",
     "<strong>Entrevista:</strong> preguntale a un familiar o vecino de otra provincia o país cómo dice «chico», «colectivo», «pochoclo» y «enojado».",
     "Repasá los temas de las semanas 13 a 16 para la evaluación."],
    ["Nombrá las seis funciones del lenguaje con un ejemplo de cada una.", "¿Qué son las variedades lingüísticas?", "¿Cuándo se usa el punto y aparte?"],
    ["a2EnTf5NISo", "QESGqJCcu2E"],
    bib("Hechos 2:6-8 · Apocalipsis 7:9", "Cada uno en su propia lengua", ["En Pentecostés, gente de muchas regiones oyó el Evangelio “cada uno… hablar en su propia lengua” (Hechos 2:6). Dios no borra las variedades: habla a cada pueblo en su manera de hablar.",
        "En el cielo habrá una multitud “de todas naciones y tribus y pueblos y lenguas” (Apocalipsis 7:9)."], "¿Qué palabras de tu familia o tu región te gustan especialmente?"))

S[16] = sem("El caso del enano de jardín", "El cuento policial: «A la altura de las circunstancias», de Guillermo Barrantes",
    [("PL", 18, 23), ("CL", 11, 12)],
    ["El <strong>cuento policial</strong> gira en torno a un <strong>enigma</strong> que un <strong>investigador</strong> resuelve a partir de <strong>pistas</strong>. En «A la altura de las circunstancias», del escritor argentino Guillermo Barrantes, el detective Doroteo Ninurta escucha ópera un sábado cuando su gata Hela lo interrumpe. Enseguida aparece la policía: en el jardín de doña Jesusa encontraron «sin vida» a Jacinto… ¡un enano de yeso!",
     "Con humor, el cuento juega con las reglas del género: hay un «crimen», un «cuerpo», sospechosos, huellas de barro y una pelota de fútbol. Ninurta une las pistas y descubre que nada es casualidad. Prestá atención a cada detalle: las pistas están en el texto."],
    ["Elementos: enigma, investigador, pistas, sospechosos, resolución.", "El humor puede jugar con las reglas del género.", "Las pistas tienen que estar en el texto."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé el taller de escritura «Un cuento policial» (págs. 11 y 12).",
     "Leé el cuento y resolvé la <strong>lectura comprensiva</strong> de Polimanual.",
     "Armá un <strong>cuaderno de detective</strong>: personajes, pistas (huellas de barro, la pelota, la ópera) y conclusiones.",
     "Escribí la <strong>noticia</strong> que publicaría el diario del pueblo al día siguiente (consigna «LeC creativa»)."],
    ["¿Cuál es el misterio del cuento?", "¿Qué pistas usó Ninurta para resolverlo?", "¿Por qué el título dice «A la altura de las circunstancias»?"],
    ["WsUBKW0a_aY", "MGbINCXwohI"],
    bib("Números 32:23 · Lucas 12:2", "Saldrá a la luz", ["En los policiales, la verdad termina descubriéndose. La Biblia lo dice así: “sabed que vuestro pecado os alcanzará” (Números 32:23).",
        "“Nada hay encubierto, que no haya de descubrirse; ni oculto, que no haya de saberse” (Lucas 12:2). Por eso vivimos con transparencia."], "¿Por qué es mejor confesar un error que esconderlo?"))

S[17] = sem("Detectives que narran", "El cuento policial: el narrador omnisciente y el diálogo en la narración",
    [("PL", 24, 25), ("CL", 17, 18)],
    ["En el cuento policial, el <strong>narrador</strong> decide cuánto sabemos. El <strong>narrador omnisciente</strong> está fuera de la historia y sabe todo: lo que pasa, lo que piensan y sienten los personajes. Puede guardar información para mantener el <strong>suspenso</strong> hasta el final.",
     "El <strong>diálogo</strong> ayuda a avanzar la investigación: el detective pregunta, los sospechosos responden. Se marca con la <strong>raya de diálogo</strong> y los verbos de decir («preguntó», «respondió», «gritó»). Para escribir un policial, primero pensamos el final (qué pasó y quién fue) y después cómo dejar las pistas."],
    ["Narrador omnisciente: sabe todo, está fuera de la historia.", "Diálogo: raya + verbo de decir.", "Pensá el final primero y dejá las pistas en el texto."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> la evaluación del capítulo 2 (págs. 17 y 18) forma parte de la evaluación mensual de la semana 20; hoy repasá «Coherencia y cohesión» para tu cuento.",
     "Escribí un <strong>cuento policial</strong> breve ambientado en tu casa o tu barrio (el caso de la torta desaparecida, del libro perdido…), con narrador omnisciente y un diálogo.",
     "Organizá un <strong>juego de detectives</strong> en familia con pistas escritas.",
     "Leé con tu familia un cuento de Sherlock Holmes (adaptado)."],
    ["¿Qué sabe el narrador omnisciente?", "Copiá un diálogo del cuento de Barrantes y marcá los verbos de decir.", "Escribí la primera pista de tu cuento."],
    ["36PZDALPeq0", "MSIj8qd8qLk"],
    bib("Juan 8:32 · Proverbios 12:19", "La verdad os hará libres", ["El detective busca la verdad. Jesús dijo: “conoceréis la verdad, y la verdad os hará libres” (Juan 8:32).",
        "Dios es el único que todo lo sabe: “No hay cosa creada que no sea manifiesta en su presencia” (Hebreos 4:13). “El labio veraz permanecerá para siempre” (Proverbios 12:19)."], "¿Por qué la verdad nos hace libres?"))

S[18] = sem("Llora, llora, urutaú", "La poesía: «Nenia», de Carlos Guido y Spano; los recursos poéticos",
    [("PL", 38, 43), ("CL", 27, 28)],
    ["La <strong>poesía</strong> busca la belleza del lenguaje: el ritmo, la musicalidad, las imágenes. En «Nenia», el poeta argentino <strong>Carlos Guido y Spano</strong> (1827-1918) pone en boca de una joven paraguaya un canto de lamento por su tierra, destruida en la guerra de la Triple Alianza: «¡Llora, llora, urutaú, en las ramas del yatay!». Una <strong>nenia</strong> es un poema que se canta en honor de alguien que murió.",
     "El poema usa palabras en guaraní y <strong>recursos poéticos</strong>: la <strong>repetición</strong> («Llora, llora»), la <strong>personificación</strong> (el pájaro que llora), la <strong>metáfora</strong> y las <strong>imágenes</strong>. La métrica cuenta las sílabas de cada verso, y la rima puede ser consonante o asonante."],
    ["Nenia: canto de lamento por alguien que murió.", "Recursos: repetición, personificación, metáfora, imágenes.", "Rima consonante (canción/corazón) y asonante (luna/pluma)."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé el taller de escritura «Escribí tu propio poema» (págs. 27 y 28).",
     "Leé «Nenia» en voz alta, buscá en el glosario las palabras en guaraní y resolvé la lectura comprensiva.",
     "Escribí un <strong>poema</strong> sobre un animal o un paisaje de la creación usando tres recursos.",
     "Armá un <strong>recital de poesía</strong> en familia: cada uno lee un poema (puede ser un salmo de lamento, como el 137)."],
    ["¿De qué se lamenta la joven del poema?", "Copiá un ejemplo de repetición y uno de personificación.", "Escribí tres versos con rima asonante."],
    ["pejfV1Bjr2A", "6RAVpcJ0aGY"],
    bib("Salmo 137:1 · Apocalipsis 21:4", "Lloramos, acordándonos de Sion", ["La Biblia también tiene poemas de lamento: “Junto a los ríos de Babilonia, Allí nos sentábamos, y aun llorábamos, Acordándonos de Sion” (Salmo 137:1). Dios escucha el llanto de los que sufren por la guerra.",
        "Y promete un día en que “enjugará Dios toda lágrima de los ojos de ellos; y ya no habrá muerte, ni habrá más llanto” (Apocalipsis 21:4)."], "¿Por qué crees que la Biblia incluye poemas tristes?"))

S[19] = sem("Redes de palabras", "Redes de palabras, palabras en contexto, campo semántico y referencias en el texto",
    [("YA", 98, 103), ("PL", 46, 47), ("CL", 31, 34)],
    ["Las palabras se relacionan formando <strong>redes</strong>. El <strong>campo semántico</strong> reúne palabras relacionadas con un mismo tema (mar: ola, playa, barco, marinero). Una misma palabra puede tener distintos significados según el <strong>contexto</strong>: «banco» (para sentarse o para guardar dinero).",
     "Las <strong>referencias</strong> conectan las partes de un texto: pronombres, sinónimos, hiperónimos (palabras generales: «animal») e hipónimos (palabras específicas: «perro»)."],
    ["Campo semántico: palabras de un mismo tema.", "Polisemia: una palabra, varios significados.", "Hiperónimo (general) – hipónimo (específico)."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé «Usos de <em>c</em>, <em>cc</em>, <em>x</em> y <em>xc</em>. Tildación de adverbios terminados en <em>-mente</em>» (págs. 31 y 32). La evaluación del capítulo 4 (págs. 33 y 34) forma parte de la evaluación mensual.",
     "Armá el campo semántico de «la creación», «la Navidad» o «el espacio» en un <strong>mapa de palabras</strong>.",
     "Buscá diez palabras con varios significados y escribí una oración para cada uno.",
     "Reescribí un texto reemplazando repeticiones con hiperónimos y sinónimos."],
    ["Escribí ocho palabras del campo semántico de «iglesia».", "Escribí dos oraciones con distintos significados de «planta».", "Escribí el hiperónimo de: manzana, pera, durazno."],
    ["AL7_XR1zJ3A", "kNpsJbP0ZyM"],
    bib("Proverbios 25:11", "La palabra justa", ["Elegir la palabra adecuada según el contexto es un arte. “Manzana de oro con figuras de plata Es la palabra dicha como conviene” (Proverbios 25:11).",
        "Una misma palabra puede consolar o herir según cómo y cuándo se dice."], "¿Qué palabra te gustaría decirle hoy a alguien para animarlo?"))

S[20] = sem("El predicado", "La oración bajo la lupa: el predicado, los complementos del verbo y los circunstanciales",
    [("YA", 104, 106), ("PL", 74, 75), ("CL", 53, 54)],
    ["El <strong>predicado</strong> tiene como núcleo un verbo, que puede estar acompañado por complementos. El <strong>objeto directo</strong> recibe la acción («Aladino frotó <u>la lámpara</u>»; se reemplaza por lo, la, los, las). El <strong>objeto indirecto</strong> indica a quién beneficia o perjudica («El genio le dio <u>a Aladino</u> un palacio»; se reemplaza por le, les).",
     "Los <strong>circunstanciales</strong> indican lugar, tiempo, modo, compañía o causa: «Aladino entró <u>en la cueva</u> <u>a la noche</u> <u>con cuidado</u>»."],
    ["OD: se reemplaza por lo, la, los, las.", "OI: se reemplaza por le, les.", "Circunstanciales: ¿dónde?, ¿cuándo?, ¿cómo?, ¿con quién?, ¿por qué?"],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé «El predicado» (págs. 53 y 54).",
     "Analizá cinco oraciones de un salmo o de un cuento: sujeto, predicado, OD, OI y circunstanciales.",
     "<strong>Juego:</strong> armá oraciones con tarjetas de colores (sujeto, verbo, OD, OI, circunstanciales).",
     "Repasá los temas de las semanas 17 a 20 para la evaluación."],
    ["Marcá OD, OI y circunstanciales: «Mi abuela me regaló un libro en mi cumpleaños».", "Reemplazá el OD por un pronombre: «Leí la Biblia».", "Escribí una oración con circunstancial de lugar, tiempo y modo."],
    ["onsJG9MMwm0", "3tlL-B-Wevk"],
    bib("Juan 3:16", "La oración más famosa", ["Analicemos el versículo más conocido: “Porque de tal manera amó Dios al mundo, que ha dado a su Hijo unigénito” (Juan 3:16). Sujeto: Dios. Verbo: amó; objeto directo: al mundo. En la otra parte: ha dado (verbo) a su Hijo unigénito (objeto directo).",
        "Detrás de la gramática hay una verdad inmensa: Dios nos amó y dio a su Hijo."], "¿Qué significa para vos que Dios haya dado a su Hijo?"))

S[21] = sem("Hablar y escribir con cuidado", "Expresarse cuidadosamente; acentuar correctamente (agudas, graves, esdrújulas, hiato)",
    [("YA", 107, 109), ("PL", 16, 16), ("PL", 36, 36), ("CL", 23, 24)],
    ["Expresarse con cuidado significa elegir palabras adecuadas a la situación y al destinatario: no hablamos igual con un amigo que en una carta formal. También significa respetar a los demás con lo que decimos.",
     "Para <strong>acentuar</strong> correctamente: las <strong>agudas</strong> llevan tilde si terminan en n, s o vocal (camión); las <strong>graves</strong>, si no terminan en n, s o vocal (árbol); las <strong>esdrújulas</strong> y sobresdrújulas, siempre (música, dígamelo). En el <strong>hiato</strong> con vocal cerrada tónica se pone tilde (día, país)."],
    ["Agudas: n, s, vocal. Graves: no n, s, vocal. Esdrújulas: siempre.", "Hiato con i o u tónica: lleva tilde (río, raíz).", "Registro formal e informal según la situación."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé «Las palabras compuestas. La tilde diacrítica» (págs. 23 y 24).",
     "<strong>Cacería de tildes:</strong> en un capítulo del libro del circuito, buscá y clasificá 20 palabras con tilde.",
     "Escribí el mismo mensaje para un amigo y para un adulto desconocido. Compará el registro.",
     "Hacé un <strong>afiche</strong> con las reglas de acentuación."],
    ["Clasificá y tildá: corazon, lapiz, pajaro, cancion, Biblia, raiz, heroe.", "¿Qué es el registro formal? Dá un ejemplo.", "¿Por qué «día» lleva tilde si es grave terminada en vocal?"],
    ["BhgaaOkm56A", "OWqP3NEKlgA"],
    bib("Efesios 4:29 · Colosenses 4:6", "Palabras con gracia", ["“Ninguna palabra corrompida salga de vuestra boca, sino la que sea buena para la necesaria edificación, a fin de dar gracia a los oyentes” (Efesios 4:29).",
        "“Sea vuestra palabra siempre con gracia, sazonada con sal” (Colosenses 4:6)."], "¿Qué palabras edifican y cuáles lastiman?"))

S[22] = sem("Divulgar la ciencia", "El artículo de divulgación científica: «El cambio climático», de Nazareno Castillo Marín",
    [("PL", 58, 61), ("CL", 43, 44)],
    ["El <strong>artículo de divulgación científica</strong> explica temas de ciencia a lectores que no son especialistas. En Polimanual vas a leer «El cambio climático», que explica qué es, qué lo provoca y qué podemos hacer.",
     "Tiene <strong>partes</strong> (título, introducción, desarrollo con subtítulos y cierre) y usa <strong>recursos</strong>: <strong>definiciones</strong>, <strong>ejemplos</strong>, <strong>comparaciones</strong>, <strong>reformulaciones</strong> («es decir…»), <strong>datos</strong> e imágenes con epígrafes. Siempre conviene citar la <strong>fuente</strong> de la información."],
    ["Partes: título, introducción, desarrollo, cierre.", "Recursos: definición, ejemplo, comparación, reformulación, datos.", "Citar las fuentes."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé el taller de escritura «Un tema para investigar» (págs. 43 y 44).",
     "Leé el artículo y resolvé la lectura comprensiva. Marcá con colores los recursos (definición, ejemplo, comparación).",
     "Elegí un tema de Ciencias Naturales y escribí un <strong>artículo de divulgación</strong> con título, subtítulos, una infografía y fuentes.",
     "Grabá un <strong>video de divulgación</strong> de dos minutos explicando un tema."],
    ["¿Para qué sirve un artículo de divulgación científica?", "Nombrá tres recursos y dá un ejemplo de cada uno.", "¿Por qué hay que citar las fuentes?"],
    ["2QXWL71hEvw", "2SdptkBQBPg"],
    bib("Salmo 111:2 · Génesis 2:15", "Investigar y cuidar las obras de Dios", ["“Grandes son las obras de Jehová, Buscadas de todos los que las quieren” (Salmo 111:2). Este versículo está grabado en la puerta del laboratorio Cavendish de la Universidad de Cambridge.",
        "Dios puso al hombre en el huerto “para que lo labrase y lo guardase” (Génesis 2:15): conocer la creación nos ayuda a cuidarla."], "¿Qué podés hacer en tu casa para cuidar la creación?"))

S[23] = sem("Dar mi opinión", "La nota de opinión: «Las mascotas que no son de carne y hueso», de Cecilia Montoya",
    [("PL", 78, 81), ("CL", 59, 60)],
    ["En una <strong>nota de opinión</strong>, el autor presenta una postura, la <strong>hipótesis</strong> o tesis, y la sostiene con <strong>argumentos</strong>: ejemplos, datos, citas de especialistas, comparaciones. Termina con una <strong>conclusión</strong>. En Polimanual vas a leer «Las mascotas que no son de carne y hueso»: los perros y gatos robot, como Aibo, ¿pueden reemplazar a una mascota real?",
     "Los <strong>recursos de la argumentación</strong> incluyen la cita de autoridad («explica la psicóloga…»), los ejemplos, las preguntas retóricas y los conectores («además», «sin embargo», «por lo tanto», «en conclusión»). Opinar con respeto significa escuchar otras posturas y responder con razones, no con ofensas."],
    ["Estructura: hipótesis → argumentos → conclusión.", "Recursos: cita de autoridad, ejemplo, pregunta retórica, datos.", "Conectores: además, sin embargo, por lo tanto, en conclusión."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé el taller de escritura «Un tema para opinar» (págs. 59 y 60).",
     "Leé la nota y resolvé la lectura comprensiva: ¿qué opina la autora?, ¿qué argumentos usa?",
     "Escribí una <strong>nota de opinión</strong>: ¿mascota real o mascota robot? Con tres argumentos.",
     "<strong>Debate familiar</strong> sobre ese tema, con turnos y tiempo para cada uno."],
    ["¿Qué es la hipótesis de una nota de opinión?", "¿Qué argumentos da la nota contra las mascotas robot?", "¿Qué conectores se usan en los textos de opinión?"],
    ["P3_QyGnDgkg", "Mq4Hzx1peNU"],
    bib("1 Pedro 3:15 · Proverbios 12:10", "Presentar defensa con mansedumbre", ["“Estad siempre preparados para presentar defensa con mansedumbre y reverencia ante todo el que os demande razón de la esperanza que hay en vosotros” (1 Pedro 3:15).",
        "Cuidar a un animal es una responsabilidad que Dios valora: “El justo cuida de la vida de su bestia” (Proverbios 12:10)."], "¿Qué aprendemos cuando cuidamos a una mascota?"))

S[24] = sem("Oraciones con y sin sujeto", "Oraciones bimembres y unimembres; tipos de sujeto; sufijos; homófonos y parónimos",
    [("PL", 62, 65), ("CL", 45, 50)],
    ["La <strong>oración bimembre</strong> tiene sujeto y predicado («El clima de la Tierra cambia»). La <strong>unimembre</strong> no se puede dividir en sujeto y predicado: «Llueve», «¡Qué calor!», «Prohibido pasar». El sujeto puede ser <strong>expreso</strong> o <strong>tácito</strong>, y <strong>simple</strong> o <strong>compuesto</strong>.",
     "En ortografía, los <strong>sufijos</strong> se agregan al final de la raíz para formar palabras nuevas (flor-ista, panad-ería). Las palabras <strong>homófonas</strong> suenan igual pero se escriben distinto y significan otra cosa (hola/ola, vaya/valla); las <strong>parónimas</strong> se parecen mucho (actitud/aptitud)."],
    ["Bimembre: sujeto + predicado · unimembre: no se divide.", "Sujeto expreso o tácito, simple o compuesto.", "Homófonos: ola/hola · parónimos: actitud/aptitud."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé «Oraciones bimembres y unimembres» y «Sufijos. Homófonos y parónimos» (págs. 45 a 48). La evaluación del capítulo 6 (págs. 49 y 50) forma parte de la integradora.",
     "Clasificá diez oraciones de un artículo de divulgación en bimembres y unimembres.",
     "Armá un <strong>dominó de homófonos</strong> para jugar en familia.",
     "Repasá los temas de las semanas 13 a 24 para la integradora."],
    ["Clasificá: «Atardece» · «Los glaciares se derriten» · «¡Silencio!».", "Escribí dos oraciones con sujeto tácito.", "Escribí oraciones con: hola/ola, tuvo/tubo, vaya/valla."],
    ["9sIyWoR6SlU", "k09wDsp7rHk"],
    bib("Juan 1:1, 14", "El Verbo era Dios", ["Hay oraciones sin sujeto, pero toda la creación tiene un Autor: “En el principio era el Verbo, y el Verbo era con Dios, y el Verbo era Dios. Todas las cosas por él fueron hechas” (Juan 1:1, 3).",
        "“Y aquel Verbo fue hecho carne, y habitó entre nosotros” (Juan 1:14)."], "¿Por qué Juan llama «el Verbo» a Jesús?"))

S[25] = sem("Publicidad y propaganda", "La publicidad y la propaganda: recursos de persuasión y lectura crítica",
    [("PL", 30, 33), ("CL", 19, 20)],
    ["La <strong>publicidad</strong> busca que compremos un producto; la <strong>propaganda</strong>, que adoptemos una idea o una conducta. En Polimanual vas a comparar dos avisos: una campaña sanitaria, «Sin mosquito no hay dengue» (propaganda), y el aviso de un limpiador con el eslogan «Limpia menos, vive más» (publicidad).",
     "Las dos quieren <strong>persuadir</strong> y usan recursos: imágenes llamativas, colores, eslóganes, personajes, promesas y datos. Leer con <strong>espíritu crítico</strong> es preguntarnos: ¿quién emite el aviso?, ¿a quién está dirigido?, ¿es verdad lo que promete?, ¿lo necesito de verdad?"],
    ["Publicidad: producto · propaganda: idea o conducta.", "Recursos: imagen, eslogan, color, personajes, promesas.", "Espíritu crítico: emisor, destinatario, intención."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé el taller de escritura «Creá una publicidad» (págs. 19 y 20).",
     "Resolvé la lectura comprensiva de los dos avisos de Polimanual.",
     "Analizá tres publicidades reales: producto, público, recursos y promesa.",
     "Conversá en familia: ¿alguna vez compraron algo por una publicidad y se arrepintieron?"],
    ["¿Qué diferencia hay entre publicidad y propaganda?", "Nombrá tres recursos de persuasión.", "¿Qué idea hay detrás del eslogan «limpia menos, vive más»?"],
    ["k_6UFo_gtHI", "5I7RyLjwMbQ"],
    bib("Lucas 12:15 · 1 Juan 2:16-17", "La vida no consiste en las cosas", ["Jesús advirtió: “Mirad, y guardaos de toda avaricia; porque la vida del hombre no consiste en la abundancia de los bienes que posee” (Lucas 12:15).",
        "“El mundo pasa, y sus deseos; pero el que hace la voluntad de Dios permanece para siempre” (1 Juan 2:17)."], "¿Qué cosas te hacen verdaderamente feliz?"))

S[26] = sem("Sustantivos, adjetivos y verbos", "El sustantivo y el adjetivo (género y número); palabras compuestas; el paradigma de los verbos regulares",
    [("PL", 34, 37), ("CL", 21, 26), ("CL", 71, 72)],
    ["El <strong>sustantivo</strong> nombra personas, animales, cosas e ideas; el <strong>adjetivo</strong> lo acompaña y dice cómo es. Los dos <strong>concuerdan</strong> en <strong>género</strong> (masculino, femenino) y <strong>número</strong> (singular, plural): «las campañas solidarias». Las <strong>palabras compuestas</strong> se forman con dos palabras (sacapuntas, agridulce).",
     "Los verbos se agrupan en tres <strong>conjugaciones</strong>: <strong>-ar</strong> (cantar), <strong>-er</strong> (comer) e <strong>-ir</strong> (vivir). Los <strong>regulares</strong> mantienen su raíz y siguen el modelo del <strong>paradigma verbal</strong> que trae la carpeta de Polimanual, con los tiempos simples y compuestos del modo indicativo."],
    ["Sustantivo y adjetivo concuerdan en género y número.", "Palabras compuestas: sacapuntas, agridulce.", "1.ª -ar, 2.ª -er, 3.ª -ir; tiempos compuestos: haber + participio."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé «El sustantivo y el adjetivo» y «Las palabras compuestas» (págs. 21 a 24). La evaluación del capítulo 3 (págs. 25 y 26) forma parte de la evaluación mensual.",
     "Usá el <strong>paradigma verbal</strong> de la carpeta para conjugar «amar», «temer» y «partir» en presente, pretérito y futuro.",
     "Buscá en los Diez Mandamientos (Éxodo 20) verbos en futuro con valor de mandato.",
     "Inventá un juego de cartas para practicar conjugaciones."],
    ["Escribí tres sustantivos con un adjetivo cada uno, en plural.", "Conjugá «caminar» en pretérito perfecto simple.", "¿A qué conjugación pertenecen: correr, vivir, saltar?"],
    ["LvL5v4OR4KQ", "GDRQwNTxMgU"],
    bib("Éxodo 3:14 · Apocalipsis 1:8", "El que es, el que era y el que ha de venir", ["Dios se presentó con un verbo: “YO SOY EL QUE SOY” (Éxodo 3:14).",
        "Jesús dice: “Yo soy el Alfa y la Omega, principio y fin… el que es y que era y que ha de venir” (Apocalipsis 1:8): presente, pasado y futuro."], "¿Qué nos enseña que Dios sea el mismo en el pasado, el presente y el futuro?"))

S[27] = sem("Veinte mil leguas de viaje submarino", "La novela de aventuras: «20.000 leguas de viaje submarino», de Julio Verne (selección)",
    [("PL", 66, 73), ("CL", 51, 52)],
    ["La <strong>novela</strong> es un relato largo, con muchos personajes, lugares y episodios, organizado en capítulos. En la <strong>novela de aventuras</strong>, los protagonistas viajan a lugares desconocidos y enfrentan peligros. En «20.000 leguas de viaje submarino» (1870), de <strong>Julio Verne</strong>, el profesor Aronnax y sus compañeros terminan prisioneros del misterioso capitán Nemo a bordo del Nautilus, un submarino que recorre los océanos.",
     "El narrador puede ser <strong>protagonista</strong> (cuenta su propia historia en primera persona, como Aronnax) o <strong>testigo</strong> (cuenta lo que vio). Las <strong>descripciones</strong> son muy importantes: nos hacen ver el fondo del mar, los peces y las máquinas."],
    ["Novela de aventuras: viaje, peligro, lugares desconocidos.", "Narrador protagonista y narrador testigo.", "La descripción hace ver lugares y personajes."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé el taller de escritura «Un viaje a lo desconocido» (págs. 51 y 52).",
     "Leé la selección de la novela y resolvé la lectura comprensiva.",
     "Dibujá el <strong>Nautilus</strong> a partir de las descripciones del texto y rotulá sus partes.",
     "Buscá en un planisferio los océanos que recorre el Nautilus."],
    ["¿Qué características tiene la novela de aventuras?", "¿Qué tipo de narrador tiene la novela de Verne? ¿Cómo te diste cuenta?", "Copiá una descripción del fondo del mar."],
    ["oHm_FIk0t7U", "EyQBDISVCDo"],
    bib("Salmo 104:24-26 · Salmo 107:23-24", "Los que descienden al mar en naves", ["“He allí el grande y anchuroso mar, En donde se mueven seres innumerables, Seres pequeños y grandes. Allí andan las naves” (Salmo 104:25-26).",
        "“Los que descienden al mar en naves… Ellos han visto las obras de Jehová, Y sus maravillas en las profundidades” (Salmo 107:23-24)."], "¿Qué maravilla del mar te gustaría conocer?"))

S[28] = sem("Diálogos, adverbios y voces", "La raya de diálogo y los dos puntos; usos de g y j; el adverbio y los circunstanciales; la voz activa y la voz pasiva",
    [("PL", 76, 77), ("PL", 82, 85), ("CL", 55, 58), ("CL", 61, 66)],
    ["La <strong>raya de diálogo</strong> introduce lo que dice cada personaje y los comentarios del narrador: «—¿Dónde estamos? —preguntó Aronnax». Los <strong>dos puntos</strong> anuncian una cita, una enumeración o una explicación. También repasamos los usos de <strong>g</strong> y <strong>j</strong>.",
     "El <strong>adverbio</strong> modifica al verbo y no varía (hoy, aquí, bien, muy). Los <strong>circunstanciales</strong> indican lugar, tiempo, modo, compañía o causa. En la <strong>voz activa</strong> el sujeto hace la acción («Verne escribió la novela»); en la <strong>voz pasiva</strong>, la recibe («La novela fue escrita por Verne»)."],
    ["Raya de diálogo y dos puntos.", "Adverbio: invariable; circunstanciales: lugar, tiempo, modo…", "Voz activa (el sujeto hace) y voz pasiva (el sujeto recibe)."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé «La raya de diálogo y los dos puntos» y «El adverbio y los circunstanciales. La voz activa y la voz pasiva» (págs. 55, 56, 61 y 62). Las evaluaciones de los capítulos 7 y 8 (págs. 57, 58, 65 y 66) forman parte de la evaluación mensual.",
     "Reescribí una escena de la novela como diálogo, con rayas y verbos de decir.",
     "Pasá cinco oraciones de voz activa a pasiva.",
     "Repasá los temas de las semanas 25 a 28 para la evaluación."],
    ["Puntuá: Nemo dijo Bienvenido al Nautilus.", "Marcá los adverbios: «Ayer nadamos muy lejos».", "Pasá a voz pasiva: «El capitán Nemo guiaba el submarino»."],
    ["5bpnW-WKqzY", "jVDUsSToPMk"],
    bib("Isaías 53:5", "Por su llaga fuimos nosotros curados", ["Isaías anunció a Jesús en voz pasiva: “Mas él herido fue por nuestras rebeliones, molido por nuestros pecados; el castigo de nuestra paz fue sobre él, y por su llaga fuimos nosotros curados” (Isaías 53:5).",
        "Él recibió el castigo; nosotros recibimos la paz."], "¿Qué significa para vos que Jesús haya sido herido por nosotros?"))

S[29] = sem("Camino a la secundaria", "Técnicas de estudio: palabras clave, subrayado, resumen y fichas",
    [("YA", 344, 345), ("PL", 86, 86)],
    ["El año que viene empieza una nueva etapa. Para estudiar mejor, conviene usar <strong>técnicas de estudio</strong>: hacer una lectura global, buscar las <strong>palabras clave</strong>, <strong>subrayar</strong> las ideas principales, escribir un <strong>resumen</strong> con nuestras palabras y armar <strong>fichas</strong> para repasar.",
     "También es importante organizar el tiempo con una agenda, tener un lugar tranquilo para estudiar y descansar bien."],
    ["Lectura global → palabras clave → subrayado → resumen → fichas.", "Una idea principal por párrafo.", "Agenda: planificar las tareas de la semana."],
    ["Leé en Polimanual la técnica «Buscar verbos en el diccionario» (pág. 86) y practicala con diez verbos del libro del circuito.",
     "Aplicá las técnicas a un capítulo de Ciencias Sociales: subrayado, resumen y fichas.",
     "Armá tu <strong>agenda semanal</strong> de estudio.",
     "<strong>Entrevista</strong> a un adolescente de secundaria: ¿qué consejos te da para estudiar?"],
    ["¿Qué pasos seguís para estudiar un texto?", "¿Qué es una palabra clave?", "Escribí tres consejos para organizar el tiempo de estudio."],
    ["NWVw51l-JTc", "t7r1sCUvdqc"],
    bib("Proverbios 4:7 · Eclesiastés 12:12-13", "Adquirir sabiduría", ["“Sabiduría ante todo; adquiere sabiduría; Y sobre todas tus posesiones adquiere inteligencia” (Proverbios 4:7).",
        "Salomón también advierte que el mucho estudio cansa, y concluye: “Teme a Dios, y guarda sus mandamientos; porque esto es el todo del hombre” (Eclesiastés 12:12-13)."], "¿Qué te gustaría aprender en la secundaria?"))

S[30] = sem("Investigar y exponer", "La monografía; diapositivas para una exposición oral; nuestra huella digital",
    [("PL", 86, 87), ("CL", 69, 70)],
    ["La <strong>monografía</strong> es un trabajo escrito que investiga un tema. Tiene <strong>carátula</strong>, <strong>índice</strong>, <strong>introducción</strong>, <strong>desarrollo</strong>, <strong>conclusión</strong> y <strong>bibliografía</strong>. Para presentarla oralmente, Polimanual enseña a armar <strong>diapositivas</strong>: pocas palabras, imágenes claras y una idea por diapositiva.",
     "Cuando buscamos información en internet dejamos una <strong>huella digital</strong>: los sitios registran lo que miramos. Por eso conviene navegar con un adulto, no compartir datos personales y elegir fuentes confiables (libros, enciclopedias, sitios oficiales)."],
    ["Monografía: carátula, índice, introducción, desarrollo, conclusión, bibliografía.", "Diapositivas: una idea, pocas palabras, buenas imágenes.", "Huella digital: lo que dejamos al navegar."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> resolvé «Educación digital: las huellas digitales» (págs. 67 y 68).",
     "Elegí un tema (un misionero, un animal, un invento) y escribí tu <strong>monografía</strong> breve, con fuentes.",
     "Armá cinco <strong>diapositivas</strong> (en papel o en la computadora) para presentarla.",
     "Visitá una biblioteca pública con tu familia y buscá libros sobre tu tema."],
    ["¿Qué partes tiene una monografía?", "¿Qué consejos hay para armar buenas diapositivas?", "¿Qué es la huella digital?"],
    ["xM3Gwa98N-0", "fb506ebswb8"],
    bib("Lucas 1:1-4", "Investigar con diligencia", ["Lucas, antes de escribir su evangelio, investigó con cuidado: “me ha parecido también a mí, después de haber investigado con diligencia todas las cosas desde su origen, escribírtelas por orden” (Lucas 1:3).",
        "Su evangelio es como una monografía basada en testigos."], "¿Qué fuentes usó Lucas para escribir su evangelio? (Lucas 1:2)"))

S[31] = sem("Cartas formales", "La carta formal: partes, registro y propósito",
    [("YA", 107, 107), ("CL", 71, 72)],
    ["La <strong>carta formal</strong> se dirige a una institución o a alguien con quien no tenemos confianza, para pedir, reclamar, agradecer o presentarnos. Tiene <strong>lugar y fecha</strong>, <strong>destinatario</strong>, <strong>saludo</strong> («De mi mayor consideración»), <strong>cuerpo</strong>, <strong>despedida</strong> («Saludo a usted atentamente») y <strong>firma</strong>.",
     "Usa un <strong>registro formal</strong>: tratamiento de «usted», oraciones claras, sin abreviaturas ni expresiones coloquiales."],
    ["Lugar y fecha → destinatario → saludo → cuerpo → despedida → firma.", "Registro formal: «usted», vocabulario preciso.", "Un propósito claro en el primer párrafo."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> repasá el <strong>paradigma verbal</strong> (págs. 71 y 72): conjugá en tu carta tres verbos en distintos tiempos del indicativo.",
     "Escribí una <strong>carta formal</strong> real: a la municipalidad (pidiendo un árbol para tu cuadra), a una biblioteca o a una misión cristiana. Enviala.",
     "Escribí una carta de agradecimiento a alguien que te ayudó este año.",
     "Prepará tu exposición oral de la semana que viene."],
    ["Nombrá las partes de una carta formal.", "Escribí un saludo y una despedida formales.", "¿Qué diferencia hay entre carta formal e informal?"],
    ["8CH6jTOfniw", "I0VNY9hiFSs"],
    bib("Filemón 1:4-7 · Romanos 1:7", "Cartas que bendicen", ["Pablo escribió a Filemón: “Doy gracias a mi Dios, haciendo siempre memoria de ti en mis oraciones… porque por ti, oh hermano, han sido confortados los corazones de los santos” (Filemón 4, 7).",
        "Las cartas de Pablo empiezan con un saludo de bendición: “Gracia y paz a vosotros” (Romanos 1:7)."], "¿A quién podrías escribirle una carta para animarlo?"))

S[32] = sem("Feria del libro", "La antología de Polimanual, la exposición oral y la feria del libro en casa",
    [("PL", 88, 95), ("CL", 69, 70)],
    ["Una <strong>antología</strong> es una selección de textos. La de Polimanual reúne «Rebelión en el futuro», de María Martín; el mito «Prometeo y Zeus», en versión de Pablo Gauna, y otra selección de «20.000 leguas de viaje submarino». Elegí uno para leer en voz alta en la feria.",
     "Para cerrar el año, vas a organizar una <strong>feria del libro en casa</strong>: presentarás tu libro favorito del circuito de lectura y tu monografía, con afiches y lecturas en voz alta. La <strong>exposición oral</strong> tiene introducción, desarrollo y cierre."],
    ["Antología: selección de textos con un criterio.", "Exposición oral: introducción, desarrollo y cierre.", "Ensayar, mirar al público, hablar claro y despacio."],
    ["📒 <strong>Carpeta de actividades de Polimanual:</strong> hacé el proyecto «De la escritura a la oralidad (… y viceversa)»: una propaganda y una nota de opinión para concientizar sobre un tema (págs. 69 y 70).",
     "<strong>Feria del libro en casa:</strong> presentá tu libro favorito del circuito (autor, argumento sin revelar el final, personajes y por qué lo recomendás).",
     "Leé en voz alta un texto de la antología de Polimanual.",
     "Escribí la lista de libros que querés leer el año que viene."],
    ["¿Qué textos reúne la antología de Polimanual?", "¿Cuál fue tu libro favorito del año? ¿Por qué?", "¿Qué aprendiste de Dios en Lengua este año?"],
    ["y4v2LsOmPgs", "WdXySDUDgr4"],
    bib("Éxodo 4:10-12 · 1 Pedro 3:15", "Yo estaré con tu boca", ["Moisés le dijo a Dios que no era bueno para hablar. Dios le respondió: “Ahora pues, ve, y yo estaré con tu boca, y te enseñaré lo que hayas de hablar” (Éxodo 4:12).",
        "“Estad siempre preparados para presentar defensa… de la esperanza que hay en vosotros” (1 Pedro 3:15)."], "¿A quién te gustaría contarle sobre tu fe?"))

# ---------------------------------------------------------------- circuito de lectura anual (anexo)
WS = "https://es.wikisource.org/wiki/"
CIRCUITO = [
    dict(id="lectura-1", semanas=(1, 4), titulo="Viaje al centro de la Tierra", autor="Julio Verne (1828-1905)",
         tipo="Novela de aventuras y ciencia ficción · dominio público", enlace=(WS + "Viaje_al_centro_de_la_Tierra", "Leer o descargar en Wikisource"),
         desc="El profesor Lidenbrock, su sobrino Axel y el guía Hans descienden por el cráter de un volcán de Islandia y descubren un mundo subterráneo con mares, bosques y animales prehistóricos. Verne, padre de la ciencia ficción, acompaña la unidad «Mundos de ciencia ficción».",
         actividad="Dibujá el <strong>mapa del viaje</strong> a medida que leés y escribí el <strong>diario de Axel</strong> con tres entradas."),
    dict(id="lectura-2", semanas=(5, 8), titulo="El caballo y el muchacho", autor="C. S. Lewis",
         tipo="Novela · Las Crónicas de Narnia", enlace=None,
         desc="Shasta, un muchacho que vive como esclavo en el país de Calormen, escapa con Bree, un caballo que habla, rumbo a Narnia. En el camino descubre que Aslan lo había acompañado y protegido desde siempre. Su ambiente oriental se relaciona con Aladino y Las mil y una noches.",
         actividad="Armá un <strong>cuadro comparativo</strong> entre Calormen y la ciudad de Aladino. ¿En qué momentos Aslan cuidaba a Shasta sin que él lo supiera?"),
    dict(id="lectura-3", semanas=(9, 12), titulo="Eric Liddell, el corredor que eligió a Dios", autor="Biografía (varias ediciones para chicos)",
         tipo="Biografía de un misionero", enlace=None,
         desc="Eric Liddell (1902-1945) fue un atleta escocés que se negó a correr los 100 metros de los Juegos Olímpicos de 1924 porque la carrera era en domingo. Corrió los 400 metros y ganó el oro. Después fue misionero en China, donde murió en un campo de prisioneros ayudando a otros. Su vida inspiró la película <em>Carros de fuego</em>.",
         actividad="Armá una <strong>línea de tiempo</strong> de su vida y ubicá Escocia y China en un mapa. Video recomendado: <a href=\"https://www.youtube.com/watch?v=kcuboQ14Zuo\" target=\"_blank\" rel=\"noopener\">Antorchas: la historia de Eric Liddell</a>."),
    dict(id="lectura-4", semanas=(13, 16), titulo="La silla de plata", autor="C. S. Lewis",
         tipo="Novela · Las Crónicas de Narnia", enlace=None,
         desc="Eustace y su compañera Jill reciben de Aslan una misión: encontrar al príncipe Rilian, desaparecido hace años. Aslan les da cuatro señales que deben recordar y obedecer… aunque las circunstancias los confundan. Una historia sobre recordar y obedecer la Palabra.",
         actividad="Escribí las <strong>cuatro señales</strong> de Aslan y compará con Deuteronomio 6:6-9. ¿Por qué era tan importante recordarlas?"),
    dict(id="lectura-5", semanas=(17, 20), titulo="Robinson Crusoe", autor="Daniel Defoe (1660-1731)",
         tipo="Novela de aventuras · dominio público", enlace=(WS + "Robinson_Crusoe", "Leer o descargar en Wikisource"),
         desc="Después de un naufragio, Robinson vive solo durante años en una isla desierta. Aprende a construir, cultivar y sobrevivir, y en su soledad encuentra una Biblia y descubre la fe en Dios. Más tarde conoce a Viernes. Conviene leer una versión adaptada para chicos, que suele conseguirse en bibliotecas.",
         actividad="Hacé un <strong>inventario</strong> de lo que Robinson rescata del barco y un <strong>cuadro</strong> de cómo cambia su forma de pensar sobre Dios."),
    dict(id="lectura-6", semanas=(21, 24), titulo="Gladys Aylward, la pequeña mujer", autor="Biografía (varias ediciones para chicos)",
         tipo="Biografía de una misionera", enlace=None,
         desc="Gladys Aylward (1902-1970) era una empleada doméstica inglesa a la que ninguna misión quiso enviar. Ahorró, viajó sola a China en tren y se dedicó a servir: abrió una posada, ayudó a terminar con la costumbre de vendar los pies de las niñas y llevó a casi cien huérfanos a un lugar seguro atravesando montañas durante la guerra.",
         actividad="Escribí una <strong>noticia</strong> sobre el viaje con los huérfanos. Video: <a href=\"https://www.youtube.com/watch?v=5TPFJYxb4q0\" target=\"_blank\" rel=\"noopener\">The Torchlighters: Gladys Aylward</a> (en inglés)."),
    dict(id="lectura-7", semanas=(25, 28), titulo="El sobrino del mago", autor="C. S. Lewis",
         tipo="Novela · Las Crónicas de Narnia", enlace=None,
         desc="Digory y Polly viajan con anillos mágicos a otros mundos y presencian el nacimiento de Narnia: Aslan la crea cantando. La historia también cuenta cómo entra el mal en ese mundo nuevo y cómo Digory aprende a obedecer y a confiar.",
         actividad="Compará la creación de Narnia con Génesis 1 en un <strong>cuadro comparativo</strong>."),
    dict(id="lectura-8", semanas=(29, 32), titulo="La última batalla", autor="C. S. Lewis",
         tipo="Novela · Las Crónicas de Narnia", enlace=None,
         desc="El último libro de la serie: un falso Aslan engaña a los narnianos, y el rey Tirian lucha por la verdad. Termina con una de las imágenes más hermosas de la literatura cristiana: el «verdadero Narnia», que es el comienzo de una historia que nunca termina.",
         actividad="Presentá la serie completa de Narnia en la <strong>feria del libro en casa</strong>. Leé Apocalipsis 21:1-5 y conversá sobre la esperanza cristiana."),
]


def _anexo():
    filas = "".join(f'<tr class="{"odd" if k % 2 == 0 else "even"}">\n<td>Semanas {c["semanas"][0]} a {c["semanas"][1]}</td>\n'
                    f'<td><a href="#{c["id"]}"><em>{c["titulo"]}</em></a></td>\n<td>{c["autor"]}</td>\n<td>{c["tipo"]}</td>\n</tr>\n'
                    for k, c in enumerate(CIRCUITO))
    html = ('<section id="circuito" class="level2">\n<h2>📖 Un libro para cada mes</h2>\n'
            "<p>Este circuito propone <strong>ocho lecturas</strong>, una cada cuatro semanas: cuatro novelas de <em>Las Crónicas de Narnia</em>, "
            "dos biografías de misioneros y dos clásicos de aventuras de dominio público. Continúa el circuito de 5.º grado (que leyó <em>El león, la bruja y el ropero</em>, "
            "<em>El príncipe Caspian</em> y <em>La travesía del Viajero del Alba</em>). La idea es leer <strong>20 a 30 minutos por día</strong> y conversar en familia.</p>\n"
            '<table>\n<thead>\n<tr class="header">\n<th>Cuándo</th>\n<th>Libro</th>\n<th>Autor</th>\n<th>Tipo</th>\n</tr>\n</thead>\n<tbody>\n'
            + filas + "</tbody>\n</table>\n"
            '<div class="recordar">\n<p>💡 ¿Dónde consigo los libros?</p>\n<ul>\n'
            "<li><em>Viaje al centro de la Tierra</em> y <em>Robinson Crusoe</em> son de <strong>dominio público</strong>: se leen gratis en Wikisource, que permite bajarlos en PDF o EPUB (botón «Descargar»). Para <em>Robinson Crusoe</em> conviene una versión adaptada.</li>\n"
            "<li><em>Las Crónicas de Narnia</em> y las biografías tienen <strong>derechos de autor vigentes</strong>: no hay PDF gratuito legal. Se consiguen en librerías cristianas, en bibliotecas públicas o prestados.</li>\n"
            "<li>Para seguir leyendo: <em>La vuelta al mundo en ochenta días</em> (Verne), biografías de Corrie ten Boom, Jim Elliot o Hudson Taylor, y <em>El progreso del peregrino</em>.</li>\n"
            "</ul>\n</div>\n</section>\n")
    for c in CIRCUITO:
        enlace = (f'<ul class="descargas">\n<li><a href="{c["enlace"][0]}" target="_blank" rel="noopener"><b>Libro libre</b> · {c["titulo"]}'
                  f'<small>{c["enlace"][1]} · dominio público</small></a></li>\n</ul>\n') if c["enlace"] else \
                 '<p><em>Se consigue en librerías, bibliotecas o prestado (tiene derechos de autor vigentes).</em></p>\n'
        html += (f'<section id="{c["id"]}" class="level2">\n<h2>Semanas {c["semanas"][0]} a {c["semanas"][1]} · <em>{c["titulo"]}</em></h2>\n'
                 f'<p><strong>{c["autor"]}</strong> · {c["tipo"]}</p>\n<p>{c["desc"]}</p>\n{enlace}'
                 f'<p><strong>Para hacer:</strong> {c["actividad"]}</p>\n</section>\n')
    html += ('<section id="ficha-lectura" class="level2">\n<h2>📝 Modelo de ficha de lectura</h2>\n'
             "<p>Completala en la carpeta cada vez que termines un libro:</p>\n<ol>\n"
             "<li><strong>Título, autor, editorial y año.</strong></li>\n<li><strong>Género</strong> (novela de aventuras, ciencia ficción, biografía…).</li>\n"
             "<li><strong>Personajes principales</strong> y cómo cambian a lo largo del libro.</li>\n<li><strong>Tiempo y lugar</strong> de la historia.</li>\n"
             "<li><strong>Resumen</strong> en un párrafo (sin contar el final si lo vas a recomendar).</li>\n<li><strong>Cita favorita</strong>, entre comillas y con la página.</li>\n"
             "<li><strong>Mirada bíblica:</strong> ¿qué verdad bíblica encontraste? ¿Qué versículo se relaciona?</li>\n"
             "<li><strong>Mi opinión:</strong> ¿lo recomendarías? ¿A quién y por qué?</li>\n</ol>\n</section>\n")
    return html


MATERIA["anexo"] = dict(id="lectura", titulo="📖 Circuito de lectura anual", corto="📖 Circuito de lectura", color=4,
                        resumen="Un libro para cada mes: Narnia, biografías de misioneros y clásicos de aventuras de dominio público, con actividades y una ficha de lectura.",
                        html=_anexo(), nav=[("circuito", "Un libro para cada mes"), ("ficha-lectura", "Ficha de lectura")])

for _c in CIRCUITO:
    for _n in range(_c["semanas"][0], _c["semanas"][1] + 1):
        S[_n]["actividades"] = S[_n]["actividades"] + [
            f'📖 <strong>Circuito de lectura:</strong> seguí leyendo <a href="#{_c["id"]}"><em>{_c["titulo"]}</em></a> 20 a 30 minutos por día.']

IMAGENES = {3: ('Jules Verne by Étienne Carjat.jpg', 'Retrato de Julio Verne', '<strong>Julio Verne</strong>, uno de los padres de la ciencia ficción.'), 5: ('Ray Bradbury (1975) -cropped-.jpg', 'Retrato de Ray Bradbury', '<strong>Ray Bradbury</strong>, autor de cuentos y novelas de ciencia ficción.'), 6: ('Western Daily Press printing press 1908.jpg', 'Imprenta de un diario en 1908', 'La imprenta de un diario en 1908: así se imprimían las noticias.'), 9: ('FOCDarley-Aladdin-finds-the-lamp.JPG', 'Ilustración de Aladino encontrando la lámpara', 'Aladino encuentra la lámpara en la cueva, en una ilustración del siglo XIX.'), 10: ('Arthur-Rackham-Aladdin-New-lamps-for-old.jpg', 'Ilustración de Arthur Rackham para Aladino', '«¡Lámparas nuevas por viejas!»: ilustración de Arthur Rackham para «Aladino».'), 11: ('Thousand and One Nights 21.jpg', 'Ilustración de Las mil y una noches', 'Una ilustración de <em>Las mil y una noches</em>.'), 14: ('Atlas (Farnese Globe).jpg', 'Escultura de Atlas sosteniendo el globo celeste', 'El <strong>Atlas Farnesio</strong>: en uno de sus trabajos, Hércules sostuvo el cielo en lugar del titán Atlas.'), 16: ('Agatha Christie as a young woman.jpg', 'Agatha Christie de joven', '<strong>Agatha Christie</strong>, una de las grandes autoras de relatos policiales.'), 18: ('Potoo (Nyctibius griseus) (5469689443).jpg', 'Un urutaú posado en una rama', 'El <strong>urutaú</strong>, ave nocturna de canto triste: «¡Llora, llora, urutaú, en las ramas del yatay!».'), 27: ("'Twenty Thousand Leagues Under the Sea' by Neuville and Riou 027.jpg", 'Ilustración original de Veinte mil leguas de viaje submarino', 'Ilustración de Neuville y Riou para la primera edición de <em>20.000 leguas de viaje submarino</em> (1870).'), 29: ('Biblioteca Nacional "Mariano Moreno".jpg', 'Biblioteca Nacional Mariano Moreno', 'La Biblioteca Nacional Mariano Moreno, en Buenos Aires.'), 32: ('C S Lewis Square and sculpture trail, Belfast 16.jpg', 'Escultura de Aslan en Belfast', 'Escultura de Aslan en la plaza C. S. Lewis de Belfast, ciudad natal del autor de Narnia.')}
SEMANAS = S
for _n, _img in IMAGENES.items():
    S[_n]["imagen"] = _img

EVALUACIONES = {
    4: dict(tipo="mensual", n=1, titulo="Evaluación mensual 1", semanas=(1, 4),
        consignas=["<strong>Ciencia ficción:</strong> ¿qué es? Nombrá tres elementos típicos.",
                   "<strong>«La nube»:</strong> describí el mundo del cuento y su conflicto.",
                   "<strong>Diario personal:</strong> escribí una entrada como si fueras un astronauta en su primer día en Marte.",
                   "<strong>Invento:</strong> describí el invento que imaginaste y qué problema resuelve.",
                   "<strong>Revisión:</strong> corregí la puntuación y las mayúsculas: «el robot se acerco a la puerta abrio la caja y saco un mapa».",
                   "<strong>Mirada bíblica:</strong> ¿qué enseña el Salmo 62:8 sobre lo que sentimos?"],
        claves=["Relatos sobre lo que podría pasar si avanzara la ciencia; avance científico, escenario futurista, conflicto humano.",
                "Respuesta según el texto: un mundo controlado por los datos y la tecnología, y lo que eso provoca en los personajes.",
                "Se evalúan fecha, primera persona, pasado y sentimientos.", "Respuesta personal.",
                "El robot se acercó a la puerta, abrió la caja y sacó un mapa.", "Que podemos derramar delante de Dios nuestro corazón y confiar en Él."]),
    8: dict(tipo="mensual", n=2, titulo="Evaluación mensual 2", semanas=(5, 8),
        consignas=["<strong>Noticia:</strong> nombrá sus partes y las seis preguntas que responde.",
                   "<strong>Hecho u opinión:</strong> a) «La NASA lanzó una sonda a Júpiter». b) «Es el invento más genial de la historia».",
                   "<strong>Frase sustantiva:</strong> marcá núcleo, MD y MI en «Las enormes naves de la flota estelar».",
                   "<strong>Pronombres:</strong> reemplazá las repeticiones: «Juan leyó el libro. Juan prestó el libro a Ana».",
                   "<strong>Tilde diacrítica:</strong> «Tu sabes que el te quiere» · «Si, se que quiere mas te».",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la evaluación del capítulo 5, «El cuento de ciencia ficción» (págs. 41 y 42).",
                   "<strong>Mirada bíblica:</strong> ¿qué enseñó Jesús en Mateo 5:37?"],
        claves=["Volanta, título, copete, cuerpo; qué, quién, cuándo, dónde, cómo, por qué.", "a) hecho · b) opinión.",
                "Núcleo: naves · MD: Las, enormes · MI: de la flota estelar.", "Juan leyó el libro y se lo prestó a Ana.",
                "Tú sabes que él te quiere · Sí, sé que quiere más té.", "Se corrige con el capítulo 5 del libro de Polimanual.", "Que nuestro sí sea sí y nuestro no sea no."]),
    12: dict(tipo="trimestral", n=3, titulo="Integradora del 1.er trimestre", semanas=(1, 12),
        consignas=["<strong>Géneros:</strong> cuadro comparativo entre cuento de ciencia ficción y relato maravilloso (con un ejemplo de cada uno).",
                   "<strong>Aladino:</strong> resumí el cuento en cinco oraciones.",
                   "<strong>Teatro:</strong> escribí un diálogo de seis líneas entre Aladino y el genio, con dos acotaciones.",
                   "<strong>Referencias:</strong> en el diálogo, marcá con flechas los pronombres y a qué se refieren.",
                   "<strong>Sujeto tácito:</strong> escribí el sujeto de: «Encontraron la lámpara» · «Frotaste la lámpara».",
                   "<strong>Gramática:</strong> conjugá «soñar» en pretérito perfecto simple (yo, tú, él, nosotros).",
                   "<strong>Producción:</strong> escribí un párrafo de opinión: ¿qué deseo vale más que el oro?",
                   "<strong>Mirada bíblica:</strong> ¿qué pidió Salomón y qué le respondió Dios?"],
        claves=["Ciencia ficción: avance científico, lo posible («La nube») · maravilloso: magia natural (Aladino).",
                "Se evalúan orden, conectores y hechos principales.", "Se evalúan nombres, guiones y acotaciones entre paréntesis.", "Se evalúa la correspondencia.",
                "Ellos · tú (vos).", "Soñé, soñaste, soñó, soñamos.", "Se valoran tesis y argumentos.", "Sabiduría para gobernar; Dios le dio sabiduría y además riquezas."]),
    16: dict(tipo="mensual", n=4, titulo="Evaluación mensual 4", semanas=(13, 16),
        consignas=["<strong>Sujeto:</strong> marcá el sujeto y decí si es simple o compuesto: «Hércules y su sobrino vencieron a la Hidra».",
                   "<strong>Signos:</strong> escribí una oración con comillas (cita) y otra con puntos suspensivos.",
                   "<strong>Mito:</strong> ¿qué es un mito? Nombrá dos trabajos de Hércules.",
                   "<strong>Funciones del lenguaje:</strong> ¿qué función predomina? a) «¡Qué lindo día!» · b) «Cerrá la puerta» · c) «El agua hierve a 100 °C».",
                   "<strong>Policial:</strong> ¿cuál era el misterio de «A la altura de las circunstancias»?",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la evaluación del capítulo 1, «El mito» (págs. 9 y 10).",
                   "<strong>Mirada bíblica:</strong> ¿qué les anunció Pablo a los atenienses en Hechos 17?"],
        claves=["Sujeto compuesto: Hércules y su sobrino.", "Se evalúa el uso correcto.",
                "Relato que explica orígenes con dioses, héroes y seres sobrenaturales; por ejemplo, el león de Nemea, la Hidra de Lerna, Cerbero.",
                "a) expresiva · b) apelativa · c) informativa.", "Quién había roto a Jacinto, el enano de jardín de doña Jesusa.",
                "Se corrige con el capítulo 1 del libro de Polimanual.", "Al Dios no conocido, el Creador de todas las cosas."]),
    20: dict(tipo="mensual", n=5, titulo="Evaluación mensual 5", semanas=(17, 20),
        consignas=["<strong>Narrador:</strong> ¿qué sabe el narrador omnisciente? ¿Por qué sirve en un policial?",
                   "<strong>Poesía:</strong> ¿qué es una nenia? Copiá un recurso poético del poema de Guido y Spano.",
                   "<strong>Rima:</strong> ¿es consonante o asonante? «luna / pluma» · «canción / corazón».",
                   "<strong>Campo semántico:</strong> escribí ocho palabras del campo semántico de «espacio».",
                   "<strong>Predicado:</strong> marcá OD, OI y circunstanciales: «El detective le mostró las pistas al comisario en la oficina».",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé las evaluaciones de los capítulos 2, «El cuento policial» (págs. 17 y 18), y 4, «La poesía» (págs. 33 y 34).",
                   "<strong>Mirada bíblica:</strong> ¿qué dice Juan 8:32?"],
        claves=["Sabe todo lo que pasa y lo que piensan los personajes; puede guardar información para mantener el suspenso.",
                "Un canto de lamento por alguien que murió; por ejemplo, la repetición «Llora, llora» o la personificación del urutaú.", "Asonante · consonante.",
                "Planeta, estrella, galaxia, astronauta, nave, órbita, cometa, luna.",
                "OD: las pistas · OI: le… al comisario · circunstancial de lugar: en la oficina.", "Se corrigen con los capítulos 2 y 4 del libro de Polimanual.",
                "«Conoceréis la verdad, y la verdad os hará libres»."]),
    24: dict(tipo="trimestral", n=6, titulo="Integradora del 2.º trimestre", semanas=(13, 24),
        consignas=["<strong>Literatura:</strong> armá un cuadro con mito, cuento policial y poesía (características y un ejemplo leído).",
                   "<strong>Gramática:</strong> analizá: «Mi hermano le escribió una carta a la abuela ayer».",
                   "<strong>Acentuación:</strong> clasificá y tildá: arbol, cancion, musica, raiz, heroe, lapiz.",
                   "<strong>Divulgación:</strong> escribí un párrafo de divulgación sobre un animal usando una definición, un ejemplo y una comparación.",
                   "<strong>Opinión:</strong> escribí la tesis y dos argumentos sobre «¿Es bueno que los chicos lean todos los días?».",
                   "<strong>Oraciones:</strong> clasificá en bimembres y unimembres: «Nieva» · «El Nautilus navega» · «¡Bienvenidos!».",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la evaluación del capítulo 6, «El artículo de divulgación científica» (págs. 49 y 50).",
                   "<strong>Producción:</strong> escribí el comienzo de un cuento policial con una pista.",
                   "<strong>Mirada bíblica:</strong> ¿qué filtro propone Filipenses 4:8?"],
        claves=["Se evalúa la organización del cuadro.", "Sujeto: Mi hermano · OI: le… a la abuela · OD: una carta · circunstancial de tiempo: ayer.",
                "árbol (grave), canción (aguda), música (esdrújula), raíz (hiato), héroe (esdrújula), lápiz (grave).",
                "Se evalúan los recursos.", "Se valoran tesis clara y argumentos.", "Unimembres: Nieva, ¡Bienvenidos! · bimembre: El Nautilus navega.", "Se corrige con el capítulo 6 del libro de Polimanual.",
                "Se evalúan suspenso y pista.", "Pensar en lo verdadero, honesto, justo, puro, amable y de buen nombre."]),
    28: dict(tipo="mensual", n=7, titulo="Evaluación mensual 7", semanas=(25, 28),
        consignas=["<strong>Publicidad:</strong> diferencia con la propaganda y tres recursos de persuasión.",
                   "<strong>Concordancia:</strong> pasá al plural: «la campaña solidaria y el aviso llamativo».",
                   "<strong>Verbos:</strong> ¿a qué conjugación pertenecen: amar, beber, vivir? Conjugá «vivir» en presente.",
                   "<strong>Novela de aventuras:</strong> ¿qué características tiene? ¿Quién es el capitán Nemo?",
                   "<strong>Voz pasiva:</strong> pasá a pasiva: «Verne escribió la novela».",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé las evaluaciones de los capítulos 3, «La publicidad y la propaganda» (págs. 25 y 26), y 7, «La novela de aventuras» (págs. 57 y 58).",
                   "<strong>Mirada bíblica:</strong> ¿qué enseña Lucas 12:15?"],
        claves=["Publicidad vende productos; propaganda difunde ideas o conductas; imagen, eslogan, color, personajes.", "las campañas solidarias y los avisos llamativos.",
                "1.ª, 2.ª y 3.ª; vivo, vivís (vives), vive, vivimos, viven.", "Viaje, peligros y lugares desconocidos; el capitán del Nautilus, el submarino de la novela.",
                "La novela fue escrita por Verne.", "Se corrigen con los capítulos 3 y 7 del libro de Polimanual.", "Que la vida no consiste en la abundancia de los bienes."]),
    32: dict(tipo="anual", n=8, titulo="Integradora anual", semanas=(1, 32),
        consignas=["<strong>Lecturas:</strong> nombrá un cuento de ciencia ficción, un relato maravilloso, un mito, un cuento policial, una novela de aventuras y un libro del circuito que leíste.",
                   "<strong>Géneros:</strong> elegí dos y compará sus características.",
                   "<strong>Gramática:</strong> analizá: «Los exploradores valientes encontraron un mapa antiguo en la cueva».",
                   "<strong>Ortografía:</strong> escribí cinco palabras con tilde diacrítica en oraciones.",
                   "<strong>Textos:</strong> escribí una noticia breve o un texto de opinión sobre un tema de tu elección.",
                   "<strong>Estudio:</strong> ¿qué partes tiene una monografía? ¿Y una carta formal?",
                   "<strong>Oral:</strong> presentá en tres minutos tu libro favorito del año.",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la evaluación del capítulo 8, «La nota de opinión» (págs. 65 y 66).",
                   "<strong>Mirada bíblica:</strong> ¿qué dice Juan 1:1 y 14 sobre Jesús, «el Verbo»?"],
        claves=["Por ejemplo: «La nube», «Aladino», «Los trabajos de Hércules», «A la altura de las circunstancias», «20.000 leguas de viaje submarino», una novela de Narnia.", "Se evalúa la comparación.",
                "Sujeto: Los exploradores valientes (núcleo: exploradores; MD: Los, valientes) · predicado: encontraron (núcleo) un mapa antiguo (OD) en la cueva (circunstancial de lugar).",
                "él, tú, mí, sí, té, más, dé, sé.", "Se evalúan la estructura y la claridad.",
                "Monografía: carátula, índice, introducción, desarrollo, conclusión, bibliografía · carta formal: lugar y fecha, destinatario, saludo, cuerpo, despedida, firma.",
                "Respuesta personal.", "Se corrige con el capítulo 8 del libro de Polimanual.", "Que en el principio era el Verbo y era Dios, y que el Verbo se hizo carne y habitó entre nosotros."]),
}
