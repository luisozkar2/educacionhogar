"""Inglés · 4.º grado · 32 semanas (datos para generar.py).

Manual de actividades: EF = English is fun 1 · 4th grade Student's booklet, 2.ª edición (Ministerio de Educación del Chubut,
2026; págs. impresas, PDF = +2). Su reproducción está prohibida: se enlaza la URL oficial, no se aloja.
Lecturas y audios: LE = Leer y escuchar en Inglés 4.º grado (Ministerio de Educación de la Ciudad; PDF = +3).
La «teoría» de cada semana (vocabulario, pronunciación aproximada y gramática) está explicada en castellano en «Para leer»
y «Para recordar», a modo de manual teórico. Semanas 1-20: EF (unidades 1 a 4) · 21-28: LE · 29-32: cuerpo, Noé, Navidad y repaso.
Citas bíblicas: King James Version (dominio público) y Reina-Valera 1960.
"""

MATERIA = dict(
    clave="ingles", archivo="ingles.html", nombre="Inglés", icono="💬",
    titulo="Inglés 4", hero_h1="English is fun!",
    hero_p="Saludos, los días y los meses, las emociones, el abecedario, el tiempo, los números, los colores, los juguetes, la comida, las mascotas, la familia, la casa, los oficios, la rutina, las recetas y los hábitos saludables: un año para animarse a hablar inglés jugando.",
    deco="💬🎵🌈",
    paleta=[("#ff922b", "#fff4e6"), ("#4dabf7", "#e7f5ff"), ("#40c057", "#ebfbee"), ("#9775fa", "#f3f0ff"), ("#ff6b6b", "#ffe3e3")],
    intro_texto=[
        "Este año vamos a aprender inglés hablando de nuestro mundo: cómo saludar y presentarnos, los días, los meses y el tiempo, cómo nos sentimos, los números, los colores, los juguetes y los útiles, "
        "la comida, las mascotas y lo que sabemos hacer, la familia, la casa y los oficios, y al final la rutina diaria, la hora, las recetas y cómo ser un chico sano y fuerte. Cantaremos, jugaremos y haremos proyectos en familia.",
        "Cada semana tiene un <strong>versículo para memorizar en inglés</strong>, con su traducción. Dios creó los idiomas, y hoy la Biblia está traducida a miles de ellos para que todos los pueblos puedan conocer a Jesús (Apocalipsis 7:9). "
        "Aprender inglés es una puerta para hacer amigos, conocer otras culturas y, quién sabe, servir a Dios en otros países.",
    ],
    rutina=("<p>El año tiene <strong>32 semanas</strong>. En Inglés conviene practicar <strong>un poquito todos los días</strong> (20 a 30 minutos):</p>\n<ol>\n"
            "<li><strong>Lunes:</strong> leer «📖 Para leer» y «💡 Para recordar» (la teoría, explicada en castellano con la pronunciación aproximada entre paréntesis); mirar el video y repetir en voz alta.</li>\n"
            "<li><strong>Martes:</strong> resolver las páginas del <strong>cuadernillo de actividades</strong> que indica la semana y escuchar el audio, si lo hay.</li>\n"
            "<li><strong>Miércoles y jueves:</strong> hacer las «✏️ Actividades»: canciones, juegos, diálogos, afiches y proyectos.</li>\n"
            "<li><strong>Viernes:</strong> resolver «📝 Para escribir en la carpeta» y decir de memoria el versículo de la semana.</li>\n</ol>\n"
            "<p><strong>Sobre el material:</strong> como manual de actividades usamos <em>English is fun 1</em>, el cuadernillo de 4.º grado del Ministerio de Educación del Chubut (semanas 1 a 20), "
            "y el cuadernillo <em>Leer y escuchar en Inglés 4.º grado</em> de la Ciudad de Buenos Aires, con lecturas y audios (semanas 21 a 28). La teoría de cada tema está explicada en esta plataforma. "
            "Las consignas en inglés llevan su traducción entre paréntesis para el adulto que acompaña. Imprimí las páginas que vayas a usar, o copiá las actividades en la carpeta.</p>"),
    anteojos=["El lenguaje, la diversidad de pueblos y culturas, y las cosas lindas de cada día",
              "Babel: el orgullo humano que confundió las lenguas",
              "Pentecostés: el evangelio anunciado en todas las lenguas; Cristo que reúne a todas las naciones",
              "Usar el inglés para hacer amigos, servir y contar las buenas noticias"],
    unidades=[
        dict(id="u1", titulo="Hello! Me and my week", corto="Hello!",
             resumen="Saludos, los días de la semana, los meses y las estaciones, las emociones, el nombre, el abecedario, las instrucciones y el tiempo.",
             versiculo=("This is the day which the LORD hath made; we will rejoice and be glad in it", "Psalm 118:24"),
             semanas=list(range(1, 9))),
        dict(id="u2", titulo="Numbers, colours and toys", corto="Numbers and colours",
             resumen="Los números hasta el 100, los colores, los juguetes y los útiles: preguntar y responder What is it? How many…? What colour is it?",
             versiculo=("Every good gift and every perfect gift is from above", "James 1:17"),
             semanas=list(range(9, 13))),
        dict(id="u3", titulo="Food, pets and abilities", corto="Food and pets",
             resumen="La comida y las frutas (I like / I don't like), las mascotas (I have got…) y lo que sabemos hacer (I can / I can't).",
             versiculo=("I can do all things through Christ which strengtheneth me", "Philippians 4:13"),
             semanas=list(range(13, 17))),
        dict(id="u4", titulo="My family and my house", corto="Family and house",
             resumen="La familia, las partes de la casa (there is / there are) y los oficios.",
             versiculo=("As for me and my house, we will serve the LORD", "Joshua 24:15"),
             semanas=list(range(17, 21))),
        dict(id="u5", titulo="My day: routines, food and healthy habits", corto="My day",
             resumen="La rutina diaria y el presente simple, la hora, una receta, el restaurante, los deportes y los hábitos saludables (lecturas y audios de Leer y escuchar en Inglés).",
             versiculo=("They are new every morning: great is thy faithfulness", "Lamentations 3:23"),
             semanas=list(range(21, 29))),
        dict(id="u6", titulo="God's wonderful world", corto="God's world",
             resumen="El cuerpo, el arca de Noé y los animales, la historia de la Navidad y un repaso del año.",
             versiculo=("I will praise thee; for I am fearfully and wonderfully made", "Psalm 139:14"),
             semanas=list(range(29, 33))),
    ],
)


from grado import EF_URL  # noqa: E402  (grado.py está en la misma carpeta)
MATERIA["descargas"] = [
    (EF_URL, "Cuadernillo", "English is fun 1 · 4th grade Student's booklet", "Ministerio de Educación del Chubut, 2026 · se abre en el sitio oficial"),
    ("../quinto/Ingles_Leer_y_escuchar_4.pdf", "Cuadernillo", "Leer y escuchar en Inglés · 4.º grado", "Ministerio de Educación de la Ciudad de Buenos Aires · lecturas y audios"),
    ("Diseno_curricular_4.pdf", "Diseño", "Diseño Curricular · Nivel Primario · 4.º grado", "Ministerio de Educación de la Ciudad"),
]
MATERIA["descargas_texto"] = "Los cuadernillos oficiales y gratuitos de Inglés que usamos este año. English is fun 1 no se puede copiar: el enlace lo abre en el sitio del Ministerio del Chubut."


def h(en, es):
    """Consigna en inglés con su traducción para la familia."""
    return f"{en} <em>({es})</em>"


def verso(en, ref_en, es, ref_es):
    return f"<strong>Memory verse:</strong> “{en}” ({ref_en}).<br><em>En español:</em> “{es}” ({ref_es})."


def sem(titulo, tema, libro, leer, recordar, actividades, carpeta, videos, biblia, audios=None):
    d = dict(titulo=titulo, tema=tema, libro=libro, leer=leer, recordar=recordar, actividades=actividades,
             carpeta=carpeta, videos=videos, biblia=biblia)
    if audios:
        d["audios"] = audios
    return d


def bib(ref, titulo, en, ref_en, es, ref_es, extra, conversar):
    return dict(ref=ref, titulo=titulo, texto=[verso(en, ref_en, es, ref_es), extra], conversar=conversar)


EF = "📒 <strong>English is fun 1:</strong> "
S = {}

# ------------------------------------------------------------------ Unidad 1 · Hello! Me and my week (EF unidad 1)
S[1] = sem("Hello! Goodbye!", "Saludos y despedidas: Hello, Hi, Good morning, Good afternoon, Good night, Goodbye, See you!",
    [("EF", 4, 5)],
    ["Para saludar decimos <em>Hello!</em> (jeló) o <em>Hi!</em> (jái). Según el momento del día: <em>Good morning</em> (gud móning, «buen día»), <em>Good afternoon</em> (gud áfternun, «buenas tardes») y <em>Good evening</em> (gud ívning, «buenas noches» al llegar). "
     "Para despedirnos: <em>Goodbye!</em> (gudbái), <em>Bye!</em> (bái), <em>See you!</em> (sí iú, «nos vemos») y, antes de dormir, <em>Good night!</em> (gud náit).",
     "Para preguntar cómo está alguien: <em>How are you?</em> (jáu ar iú). Respondemos <em>I'm fine, thank you</em> (áim fáin, zénk iú) o <em>I'm OK</em>. <strong>Cómo enseñarlo:</strong> durante la semana, salúdense en inglés a cada hora del día."],
    ["Hello! / Hi! = ¡Hola!", "Good morning · Good afternoon · Good evening · Good night.", "How are you? — I'm fine, thank you."],
    [EF + "resolvé las actividades de «Hi!» (págs. 4 y 5).",
     h("Sing the <strong>Hello song</strong> with gestures.", "Canten la canción de saludo con gestos."),
     h("Make a <strong>greetings clock</strong>: draw the sun, the afternoon and the moon, and write the greeting for each one.", "Hagan un reloj de saludos con el sol, la tarde y la luna, y el saludo de cada momento."),
     h("<strong>Role play:</strong> greet your family in English all week.", "Juego de roles: saludá a tu familia en inglés toda la semana.")],
    ["Write four greetings and two goodbyes.", "Complete: — How ___ you? — I'm ___, thank you.", "What do you say at night before bed?"],
    ["tVlcKp3bWH8", "gghDRJVxFxU"],
    bib("Numbers 6:24 · Números 6:24", "The LORD bless thee", "The LORD bless thee, and keep thee", "Numbers 6:24", "Jehová te bendiga, y te guarde", "Números 6:24",
        "Así saludaban y despedían los sacerdotes al pueblo de Israel: con una bendición.", "Aprendan a despedirse en familia con esta bendición en inglés."))

S[2] = sem("Days and months", "Los días de la semana y los meses del año; la fecha",
    [("EF", 6, 7)],
    ["Los días de la semana se escriben siempre con <strong>mayúscula</strong>: <em>Monday</em> (mándei), <em>Tuesday</em> (tiúsdei), <em>Wednesday</em> (uénsdei), <em>Thursday</em> (zérsdei), <em>Friday</em> (fráidei), <em>Saturday</em> (sáterdei) y <em>Sunday</em> (sándei). "
     "En los países de habla inglesa la semana empieza el domingo.",
     "Los meses también llevan mayúscula: <em>January, February, March, April, May, June, July, August, September, October, November, December</em>. Para preguntar: <em>What day is it today?</em> — <em>It's Monday.</em> <em>When is your birthday?</em> — <em>It's in May.</em>"],
    ["Days and months always start with a capital letter.", "What day is it today? — It's Friday.", "When is your birthday? — It's in (month)."],
    [EF + "resolvé «Days of the week» y «Months of the year» (págs. 6 y 7).",
     h("Make a <strong>weekly calendar</strong> for your fridge with the days in English.", "Armen un calendario semanal para la heladera con los días en inglés."),
     h("<strong>Interview:</strong> ask your family <em>When is your birthday?</em> and make a birthday chart.", "Entrevista: preguntá a tu familia cuándo cumplen años y armá un cuadro de cumpleaños."),
     h("Sing the days of the week song every morning.", "Canten cada mañana la canción de los días.")],
    ["Write the seven days of the week in order.", "Write the twelve months.", "When is your birthday? When is Christmas?"],
    ["mXMofxtDPUQ", "Fe9bnYRzFvk"],
    bib("Psalm 118:24 · Salmo 118:24", "This is the day", "This is the day which the LORD hath made; we will rejoice and be glad in it", "Psalm 118:24",
        "Este es el día que hizo Jehová; Nos gozaremos y alegraremos en él", "Salmo 118:24",
        "Cada día de la semana es un regalo de Dios.", "¿Qué día de la semana te gusta más? ¿Por qué?"))

S[3] = sem("How do you feel?", "Las emociones: happy, sad, angry, tired, scared, surprised, hungry",
    [("EF", 8, 9)],
    ["Para preguntar cómo se siente alguien decimos <em>How do you feel?</em> (jáu du iú fíl). Respondemos con <em>I'm…</em>: <em>happy</em> (jápi, «feliz»), <em>sad</em> (sad, «triste»), <em>angry</em> (ángri, «enojado»), "
     "<em>tired</em> (táierd, «cansado»), <em>scared</em> (squérd, «asustado»), <em>surprised</em> (serpráisd, «sorprendido»), <em>hungry</em> (jángri, «con hambre») y <em>sleepy</em> (slípi, «con sueño»).",
     "Para hablar de otra persona: <em>He's happy</em> (él), <em>She's sad</em> (ella). Ponerle nombre a lo que sentimos nos ayuda a hablarlo con Dios y con la familia."],
    ["How do you feel? — I'm happy.", "happy · sad · angry · tired · scared · surprised.", "He's… / She's…"],
    [EF + "resolvé «Feelings» (págs. 8 y 9).",
     h("Make <strong>feelings faces</strong> on paper plates and use them to answer <em>How do you feel?</em> every day.", "Hagan caras de emociones en platos de cartón y úsenlas cada día."),
     h("<strong>Charades:</strong> act a feeling; your family guesses in English.", "Mímica: actuá una emoción y tu familia la adivina en inglés."),
     h("Draw yourself and write <em>Today I'm…</em>", "Dibujate y escribí cómo te sentís hoy.")],
    ["Write six feelings in English with a face for each one.", "Translate: Estoy cansado. Ella está feliz.", "How do you feel today?"],
    ["KivttwaXQZ4", "lQZX1IIAnLw"],
    bib("Philippians 4:4 · Filipenses 4:4", "Rejoice in the Lord", "Rejoice in the Lord alway: and again I say, Rejoice", "Philippians 4:4",
        "Regocijaos en el Señor siempre. Otra vez digo: ¡Regocijaos!", "Filipenses 4:4",
        "Aunque a veces estemos tristes o enojados, podemos contarle todo a Dios, que nos cuida (1 Pedro 5:7).", "¿Qué hacés cuando estás triste? ¿Se lo contás a Dios?"))

S[4] = sem("What's your name?", "Presentarse: nombre, edad y de dónde soy",
    [("EF", 10, 11)],
    ["Para presentarnos decimos: <em>My name is…</em> (mái néim is, «mi nombre es») o <em>I'm…</em> (áim, «soy»). Para preguntar: <em>What's your name?</em> (uáts iór néim). "
     "Para la edad: <em>How old are you?</em> (jáu old ar iú) — <em>I'm nine</em> (áim náin, «tengo nueve»). En inglés, la edad se dice con el verbo <em>to be</em> (ser o estar), no con «tener».",
     "Para decir de dónde somos: <em>Where are you from?</em> — <em>I'm from Argentina.</em> Y al conocer a alguien: <em>Nice to meet you!</em> (náis tu mít iú, «¡encantado!»)."],
    ["What's your name? — My name is…", "How old are you? — I'm nine (years old).", "Where are you from? — I'm from Argentina."],
    [EF + "resolvé «What's your name?» (págs. 10 y 11).",
     h("Make an <strong>ID card</strong> with your photo: name, age, country, favourite colour.", "Hacé un carnet con tu foto, nombre, edad, país y color favorito."),
     h("Record a <strong>video</strong> introducing yourself in English.", "Grabá un video presentándote en inglés."),
     h("Introduce three family members: <em>This is my sister. Her name is…</em>", "Presentá a tres familiares.")],
    ["Answer: What's your name? How old are you? Where are you from?", "Write a short introduction of yourself (four sentences).", "Translate: ¡Encantado de conocerte!"],
    ["yqlbn_nI2w8", "0kMUybkY3oc"],
    bib("Isaiah 43:1 · Isaías 43:1", "I have called thee by thy name", "Fear not: for I have redeemed thee, I have called thee by thy name; thou art mine", "Isaiah 43:1",
        "No temas, porque yo te redimí; te puse nombre, mío eres tú", "Isaías 43:1",
        "Dios conoce tu nombre y te llama suyo.", "Escribí tu nombre en un cartel y, debajo, «Thou art mine» (Sos mío)."))

S[5] = sem("The alphabet", "El abecedario en inglés; deletrear: How do you spell…?",
    [("EF", 12, 13)],
    ["El abecedario inglés tiene 26 letras (no tiene la ñ). Varias letras suenan muy distinto que en castellano: <em>A</em> (éi), <em>E</em> (í), <em>I</em> (ái), <em>G</em> (yí), <em>H</em> (éich), <em>J</em> (yéi), "
     "<em>K</em> (kéi), <em>Q</em> (kiú), <em>R</em> (ar), <em>U</em> (iú), <em>W</em> (dábel iú), <em>Y</em> (uái), <em>Z</em> (zi o zed).",
     "Para pedir que alguien deletree una palabra: <em>How do you spell it?</em> (jáu du iú spel it) — <em>C-A-T</em>. Deletrear ayuda mucho a escribir bien en inglés, porque las palabras no se escriben como suenan."],
    ["26 letters, no ñ.", "A (éi) · E (í) · I (ái) · O (óu) · U (iú).", "How do you spell your name?"],
    [EF + "resolvé «The alphabet» (págs. 12 y 13).",
     h("Sing the <strong>ABC song</strong> and the phonics song.", "Canten la canción del abecedario y la de los sonidos."),
     h("<strong>Spelling game:</strong> spell your name, your pet's name and your city.", "Juego de deletreo: deletreá tu nombre, el de tu mascota y tu ciudad."),
     h("Make an <strong>ABC book</strong>: one page per letter with a word and a drawing.", "Hacé un libro del abecedario: una hoja por letra con una palabra y un dibujo.")],
    ["Write the alphabet in English.", "Spell your name and surname.", "Write five words that start with B, D, F, M and S."],
    ["36IBDpTRVNE", "d0Hq0fjT3r4"],
    bib("Revelation 1:8 · Apocalipsis 1:8", "Alpha and Omega", "I am Alpha and Omega, the beginning and the ending, saith the Lord", "Revelation 1:8",
        "Yo soy el Alfa y la Omega, principio y fin, dice el Señor", "Apocalipsis 1:8",
        "Alfa y omega son la primera y la última letra del abecedario griego: Jesús está desde el principio hasta el fin.", "¿Qué quiere decir que Jesús es «la A y la Z»?"))

S[6] = sem("Listen and do!", "Instrucciones: stand up, sit down, open, close, listen, look, write, read",
    [("EF", 14, 15)],
    ["Las <strong>instrucciones</strong> usan el verbo solo, sin sujeto (es el <strong>imperativo</strong>): <em>Stand up!</em> (stand ap, «¡parate!»), <em>Sit down!</em> (sit dáun, «¡sentate!»), <em>Open your book</em> (abrí tu libro), "
     "<em>Close your book</em> (cerrá), <em>Listen</em> (lísen, «escuchá»), <em>Look</em> (luk, «mirá»), <em>Write</em> (ráit, «escribí»), <em>Read</em> (rid, «leé»), <em>Draw</em> (dro, «dibujá»), <em>Colour</em> (cáler, «pintá»).",
     "Para que sea amable, agregamos <em>please</em> (plíis, «por favor»): <em>Sit down, please.</em> Y respondemos <em>Thank you!</em> o <em>OK!</em>"],
    ["Imperative: Stand up! Sit down! Open! Close!", "Listen · Look · Read · Write · Draw · Colour.", "Please = por favor · Thank you = gracias."],
    [EF + "resolvé «Instructions» (págs. 14 y 15).",
     h("Play <strong>Simon says</strong> with your family.", "Jueguen a «Simón dice» en familia."),
     h("Make <strong>instruction cards</strong> with a drawing on each one and use them during the week.", "Hagan tarjetas de instrucciones con un dibujo y úsenlas durante la semana."),
     h("Give five instructions to a family member in English.", "Dale cinco instrucciones en inglés a un familiar.")],
    ["Write six instructions in English with their meaning.", "Translate: Abrí tu cuaderno, por favor.", "Draw three instructions."],
    ["lob3Q7TKmQQ", "Y1Koq--v0EE"],
    bib("Ephesians 6:1 · Efesios 6:1", "Children, obey your parents", "Children, obey your parents in the Lord: for this is right", "Ephesians 6:1",
        "Hijos, obedeced en el Señor a vuestros padres, porque esto es justo", "Efesios 6:1",
        "Obedecer las instrucciones de nuestros padres es una forma de obedecer a Dios.", "¿Qué instrucción de tus papás te cuesta más obedecer?"))

S[7] = sem("How's the weather?", "El tiempo: sunny, cloudy, rainy, windy, snowy, hot, cold",
    [("EF", 16, 17)],
    ["Para preguntar por el tiempo decimos <em>How's the weather today?</em> (jáus de uéder tudéi) o <em>What's the weather like?</em> Respondemos con <em>It's…</em>: <em>sunny</em> (sáni, «soleado»), <em>cloudy</em> (cláudi, «nublado»), "
     "<em>rainy</em> (réini, «lluvioso»), <em>windy</em> (uíndi, «ventoso»), <em>snowy</em> (snóui, «nevando»), <em>stormy</em> (stórmi, «tormentoso»), <em>hot</em> (jot, «caluroso») y <em>cold</em> (cold, «frío»).",
     "Las cuatro <strong>estaciones</strong>: <em>summer</em> (verano), <em>autumn</em> o <em>fall</em> (otoño), <em>winter</em> (invierno) y <em>spring</em> (primavera). ¡En la Argentina, la Navidad es en verano!"],
    ["How's the weather? — It's sunny.", "sunny · cloudy · rainy · windy · snowy · hot · cold.", "summer · autumn · winter · spring."],
    [EF + "resolvé «The weather» (págs. 16 y 17).",
     h("Keep a <strong>weather chart</strong> for a week: draw and write the weather every day.", "Llevá un registro del tiempo durante una semana."),
     h("Be a <strong>weather reporter</strong>: record a video saying the weather in English.", "Sé presentador del tiempo y grabá un video."),
     h("Make a <strong>seasons wheel</strong> with four parts and drawings.", "Hacé una rueda de las estaciones.")],
    ["Write the weather words with a drawing.", "Answer: How's the weather today?", "Write the four seasons and the months of each one in Argentina."],
    ["KBL5aXSJTlE", "C_Sc5ZjdfFI"],
    bib("Matthew 5:45 · Mateo 5:45", "Sun and rain for everyone", "He maketh his sun to rise on the evil and on the good, and sendeth rain on the just and on the unjust", "Matthew 5:45",
        "Hace salir su sol sobre malos y buenos, y hace llover sobre justos e injustos", "Mateo 5:45",
        "Dios es bueno con todos. Por eso Jesús nos enseña a amar incluso a los que no nos tratan bien.", "¿Cómo podés ser bueno con alguien que no fue amable con vos?"))

S[8] = sem("Revision: All about me", "Repaso de la unidad 1: saludos, días, meses, emociones, presentación, abecedario, instrucciones y tiempo",
    [("EF", 18, 20)],
    ["Esta semana repasamos todo lo aprendido: saludar (<em>Hello! Good morning!</em>), decir el día y el mes, decir cómo nos sentimos (<em>I'm happy</em>), presentarnos (<em>My name is… I'm nine</em>), "
     "deletrear (<em>How do you spell it?</em>), seguir instrucciones (<em>Stand up!</em>) y hablar del tiempo (<em>It's sunny</em>).",
     "Al final de la unidad, el cuadernillo trae una <strong>autoevaluación</strong>: marcá con sinceridad lo que ya sabés y lo que tenés que practicar más."],
    ["Hello! How are you? — I'm fine.", "What day is it? How's the weather?", "My name is… I'm… years old. I'm from…"],
    [EF + "resolvé la revisión y la autoevaluación de la unidad 1 (págs. 18 a 20).",
     h("Make an <strong>«All about me» poster</strong>: name, age, birthday, favourite day, how you feel today and the weather.", "Hacé un afiche «Todo sobre mí»."),
     h("<strong>Oral lesson:</strong> present your poster to the family in English.", "Lección oral: presentá tu afiche en inglés."),
     h("Play a <strong>board game</strong> with questions from the unit.", "Armá un juego de la oca con preguntas de la unidad.")],
    ["Write five sentences about you.", "Answer: What day is it today? How's the weather? How do you feel?", "Spell three words from the unit."],
    ["d8Xk1VKl52Y", "mXMofxtDPUQ"],
    bib("Psalm 119:105 · Salmo 119:105", "A lamp unto my feet", "Thy word is a lamp unto my feet, and a light unto my path", "Psalm 119:105",
        "Lámpara es a mis pies tu palabra, Y lumbrera a mi camino", "Salmo 119:105",
        "La Palabra de Dios nos guía como una linterna en la oscuridad.", "Decí de memoria los versículos en inglés que aprendiste en esta unidad."))

# ------------------------------------------------------------------ Unidad 2 · Numbers, colours and toys (EF unidad 2)
S[9] = sem("Numbers 1 to 100", "Los números del 1 al 100; How many…? How old…?",
    [("EF", 21, 23)],
    ["Del 1 al 12: <em>one, two, three, four, five, six, seven, eight, nine, ten, eleven, twelve</em>. Del 13 al 19 terminan en <strong>-teen</strong> (tín): <em>thirteen, fourteen, fifteen, sixteen, seventeen, eighteen, nineteen</em>.",
     "Las decenas terminan en <strong>-ty</strong> (ti): <em>twenty</em> (20), <em>thirty</em> (30), <em>forty</em> (40), <em>fifty</em> (50), <em>sixty, seventy, eighty, ninety</em> y <em>one hundred</em> (100). Para formar 25: <em>twenty-five</em>. "
     "Para preguntar cantidades: <em>How many apples?</em> — <em>Five apples.</em>"],
    ["13-19: -teen (thirteen). 20, 30, 40…: -ty (twenty).", "21 = twenty-one · 99 = ninety-nine · 100 = one hundred.", "How many…? — Five."],
    [EF + "resolvé «Numbers» (págs. 21 a 23).",
     h("Play <strong>Bingo</strong> with numbers from 1 to 50.", "Jueguen al bingo con números del 1 al 50."),
     h("Count objects at home and write: <em>There are twelve spoons.</em>", "Contá objetos de la casa y escribí cuántos hay."),
     h("Say your phone number and your house number in English.", "Decí en inglés el número de tu casa.")],
    ["Write in words: 13, 15, 20, 34, 58, 100.", "Write the numbers: forty-two, sixty-seven, eighty-one.", "How many people are there in your family?"],
    ["D0Ajq682yrA", "0VLxWIHRD4E"],
    bib("Matthew 10:30 · Mateo 10:30", "All numbered", "But the very hairs of your head are all numbered", "Matthew 10:30",
        "Pues aun vuestros cabellos están todos contados", "Mateo 10:30",
        "Nadie sabe cuántos pelos tiene, ¡pero Dios sí! Así de bien te conoce.", "¿Cómo te sentís sabiendo que Dios conoce cada detalle de tu vida?"))

S[10] = sem("Colours", "Los colores; What colour is it? It's…; el orden adjetivo + sustantivo",
    [("EF", 24, 26)],
    ["Los colores: <em>red</em> (rojo), <em>blue</em> (blu, azul), <em>yellow</em> (iélou, amarillo), <em>green</em> (grin, verde), <em>orange</em> (óranch, naranja), <em>purple</em> (pérpel, violeta), <em>pink</em> (rosa), "
     "<em>brown</em> (bráun, marrón), <em>black</em> (negro), <em>white</em> (uáit, blanco) y <em>grey</em> (grei, gris).",
     "Para preguntar: <em>What colour is it?</em> — <em>It's red.</em> En inglés el color va <strong>antes</strong> del objeto: <em>a red apple</em> («una manzana roja»), <em>a blue car</em>. Y no cambia en plural: <em>two red apples</em>."],
    ["What colour is it? — It's green.", "Colour before the noun: a yellow sun.", "Colours don't change in plural: blue cars."],
    [EF + "resolvé «Colours» (págs. 24 a 26).",
     h("Paint a <strong>rainbow</strong> and write the colours in English.", "Pintá un arcoíris y escribí los colores en inglés."),
     h("<strong>I spy:</strong> «I spy with my little eye something… blue!»", "Jugá al veo veo en inglés."),
     h("Make a <strong>colour collage</strong>: one page per colour with pictures from magazines.", "Hacé un collage de colores con recortes de revistas.")],
    ["Write eleven colours in English.", "Translate: un perro marrón, dos flores amarillas.", "What's your favourite colour?"],
    ["SLZcWGQQsmg", "zxIpA5nF_LY"],
    bib("Genesis 9:13 · Génesis 9:13", "My bow in the cloud", "I do set my bow in the cloud, and it shall be for a token of a covenant between me and the earth", "Genesis 9:13",
        "Mi arco he puesto en las nubes, el cual será por señal del pacto entre mí y la tierra", "Génesis 9:13",
        "El arcoíris nos recuerda que Dios cumple sus promesas.", "La próxima vez que veas un arcoíris, nombrá sus colores en inglés y agradecé a Dios."))

S[11] = sem("My toys", "Los juguetes; What is it? It's a…; this / that; a / an",
    [("EF", 27, 29)],
    ["Los juguetes: <em>ball</em> (pelota), <em>doll</em> (muñeca), <em>teddy bear</em> (osito), <em>car</em> (auto), <em>kite</em> (káit, barrilete), <em>bike</em> (báik, bicicleta), <em>train</em> (tren), "
     "<em>puzzle</em> (rompecabezas), <em>robot</em>, <em>yo-yo</em>, <em>skateboard</em> (patineta) y <em>board game</em> (juego de mesa).",
     "Para preguntar qué es algo: <em>What is it?</em> — <em>It's a ball.</em> Usamos <em>a</em> antes de consonante (<em>a kite</em>) y <em>an</em> antes de vocal (<em>an apple</em>). "
     "<em>This</em> (dis) es para lo que está cerca y <em>that</em> (dat) para lo que está lejos: <em>This is my doll. That is your car.</em>"],
    ["What is it? — It's a kite.", "a + consonant · an + vowel.", "this (cerca) · that (lejos)."],
    [EF + "resolvé «Toys» (págs. 27 a 29).",
     h("<strong>Mystery bag:</strong> put a toy in a bag; your family touches it and asks <em>What is it?</em>", "Bolsa misteriosa: adivinen el juguete tocándolo."),
     h("Make a <strong>toy shop</strong> with prices in English and play buying and selling.", "Armen una juguetería con precios y jueguen a comprar y vender."),
     h("Draw your favourite toy and describe it: <em>It's a red car. It's big.</em>", "Dibujá tu juguete favorito y describilo.")],
    ["Write eight toys in English.", "Complete with a or an: ___ ball, ___ apple, ___ kite, ___ egg.", "Describe your favourite toy (three sentences)."],
    ["8-SWzpdcl6E", "8rRQX4KhcqE"],
    bib("James 1:17 · Santiago 1:17", "Every good gift", "Every good gift and every perfect gift is from above, and cometh down from the Father of lights", "James 1:17",
        "Toda buena dádiva y todo don perfecto desciende de lo alto, del Padre de las luces", "Santiago 1:17",
        "Los juguetes son regalos para disfrutar y compartir.", "¿Qué juguete podrías compartir o regalar a alguien que no tiene?"))

S[12] = sem("My study things", "Los útiles: pencil, pen, rubber, ruler, book, notebook, bag; Have you got…?; revisión de la unidad 2",
    [("EF", 30, 34)],
    ["Los útiles: <em>pencil</em> (lápiz), <em>pen</em> (birome), <em>rubber</em> o <em>eraser</em> (goma), <em>ruler</em> (rúler, regla), <em>sharpener</em> (sacapuntas), <em>book</em> (libro), "
     "<em>notebook</em> (cuaderno), <em>pencil case</em> (cartuchera), <em>scissors</em> (tijera), <em>glue</em> (plasticola), <em>crayons</em> (crayones) y <em>bag</em> (mochila).",
     "Para preguntar si alguien tiene algo: <em>Have you got a ruler?</em> — <em>Yes, I have.</em> / <em>No, I haven't.</em> Y para pedir prestado: <em>Can I borrow your pencil, please?</em>"],
    ["Have you got a pen? — Yes, I have / No, I haven't.", "Can I borrow your rubber, please?", "pencil · pen · rubber · ruler · book · notebook · bag."],
    [EF + "resolvé «Classroom objects», la revisión y la autoevaluación de la unidad 2 (págs. 30 a 34).",
     h("Label your <strong>study place</strong> at home with stickers in English.", "Poné etiquetas en inglés en tu lugar de estudio."),
     h("<strong>Kim's game:</strong> put ten study things on the table, cover one and guess which one is missing.", "Juego de memoria: tapen un útil y adivinen cuál falta."),
     h("Make a <strong>pencil case inventory</strong>: <em>I have got three pencils, one ruler…</em>", "Hacé un inventario de tu cartuchera.")],
    ["Write ten study things.", "Answer: Have you got a sharpener? Have you got scissors?", "Write what's in your pencil case."],
    ["hjFaqDNUVFo", "M3Cf5FqZ9lU"],
    bib("2 Timothy 2:15 · 2 Timoteo 2:15", "Study to shew thyself approved", "Study to shew thyself approved unto God, a workman that needeth not to be ashamed", "2 Timothy 2:15",
        "Procura con diligencia presentarte a Dios aprobado, como obrero que no tiene de qué avergonzarse", "2 Timoteo 2:15",
        "Estudiar con esfuerzo y orden también es una manera de honrar a Dios.", "¿Cómo podés estudiar con más dedicación?"))

# ------------------------------------------------------------------ Unidad 3 · Food, pets and abilities (EF unidad 3)
S[13] = sem("Yummy food!", "La comida; I like… / I don't like…; Do you like…?",
    [("EF", 35, 38)],
    ["La comida: <em>bread</em> (bred, pan), <em>milk</em> (leche), <em>cheese</em> (chíis, queso), <em>eggs</em> (huevos), <em>meat</em> (mit, carne), <em>chicken</em> (pollo), <em>fish</em> (pescado), "
     "<em>rice</em> (ráis, arroz), <em>pasta</em>, <em>pizza</em>, <em>salad</em> (ensalada), <em>soup</em> (sup, sopa), <em>chocolate</em>, <em>ice cream</em> (helado) y <em>water</em> (uóter, agua).",
     "Para decir lo que nos gusta: <em>I like pizza</em> (me gusta). Lo que no: <em>I don't like fish</em> (no me gusta). Para preguntar: <em>Do you like chocolate?</em> — <em>Yes, I do!</em> / <em>No, I don't.</em>"],
    ["I like… / I don't like…", "Do you like…? — Yes, I do. / No, I don't.", "bread · milk · cheese · eggs · meat · rice · water."],
    [EF + "resolvé «Food» (págs. 35 a 38).",
     h("Make a <strong>food survey</strong>: ask your family <em>Do you like…?</em> and make a chart.", "Hacé una encuesta de comidas y armá un cuadro."),
     h("Draw your <strong>favourite meal</strong> on a paper plate and label it.", "Dibujá tu comida favorita en un plato de cartón con los nombres en inglés."),
     h("Help to cook and say the food words in English.", "Ayudá a cocinar diciendo los alimentos en inglés.")],
    ["Write ten food words.", "Write three foods you like and three you don't like.", "Answer: Do you like soup? Do you like ice cream?"],
    ["1WZoI5zjhag", "frN3nvhIHUk"],
    bib("John 6:35 · Juan 6:35", "The bread of life", "I am the bread of life: he that cometh to me shall never hunger", "John 6:35",
        "Yo soy el pan de vida; el que a mí viene, nunca tendrá hambre", "Juan 6:35",
        "La comida alimenta el cuerpo; Jesús alimenta el alma.", "Aprendé a dar gracias antes de comer: <em>Thank you, God, for this food. Amen.</em>"))

S[14] = sem("Fruit salad", "Las frutas; plurales; una receta de ensalada de frutas",
    [("EF", 39, 41)],
    ["Las frutas: <em>apple</em> (manzana), <em>banana</em>, <em>orange</em> (naranja), <em>pear</em> (per, pera), <em>grapes</em> (gréips, uvas), <em>strawberry</em> (stróberi, frutilla), <em>peach</em> (pich, durazno), "
     "<em>lemon</em> (limón), <em>pineapple</em> (páinapel, ananá), <em>watermelon</em> (uótermelon, sandía), <em>kiwi</em> y <em>cherry</em> (cereza).",
     "El plural se forma casi siempre agregando <strong>-s</strong>: <em>apple → apples</em>. Si termina en <em>-ch, -sh, -s, -x</em> se agrega <strong>-es</strong>: <em>peach → peaches</em>. Si termina en consonante + <em>y</em>, cambia a <strong>-ies</strong>: <em>cherry → cherries</em>."],
    ["Plural: + s (apples), + es (peaches), y → ies (cherries).", "apple · banana · orange · pear · grapes · strawberry.", "I like strawberries!"],
    [EF + "resolvé «Fruit» (págs. 39 a 41).",
     h("Make a <strong>fruit salad</strong> with an adult and say the instructions: <em>Cut the banana. Add the apple. Mix.</em>", "Preparen una ensalada de frutas diciendo las instrucciones en inglés."),
     h("<strong>Fruit market:</strong> play buying and selling fruit: <em>Two apples, please!</em>", "Jueguen al mercado de frutas."),
     h("Make a <strong>fruit mobile</strong> with paper fruits and their names.", "Hacé un móvil de frutas de papel con sus nombres.")],
    ["Write ten fruits in English.", "Write the plural: apple, peach, cherry, banana, strawberry.", "Write your fruit salad recipe."],
    ["mfReSbQ7jzE", "T-jcaPsdUhw"],
    bib("Galatians 5:22-23 · Gálatas 5:22-23", "The fruit of the Spirit", "But the fruit of the Spirit is love, joy, peace, longsuffering, gentleness, goodness, faith, meekness, temperance", "Galatians 5:22-23",
        "Mas el fruto del Espíritu es amor, gozo, paz, paciencia, benignidad, bondad, fe, mansedumbre, templanza", "Gálatas 5:22-23",
        "Así como un árbol da frutas, el Espíritu Santo produce en nosotros frutos de carácter.", "Dibujá un árbol con nueve frutas y escribí en cada una un fruto del Espíritu en inglés."))

S[15] = sem("My pet", "Las mascotas; I have got… / Have you got…?; describir un animal",
    [("EF", 42, 44)],
    ["Las mascotas: <em>dog</em> (perro), <em>cat</em> (gato), <em>rabbit</em> (conejo), <em>hamster</em>, <em>fish</em> (pez), <em>bird</em> (berd, pájaro), <em>parrot</em> (loro), <em>turtle</em> (térl, tortuga), "
     "<em>horse</em> (caballo) y <em>mouse</em> (máus, ratón).",
     "Para decir qué tenemos: <em>I have got a dog</em> (tengo un perro) o, más corto, <em>I've got a dog</em>. Para preguntar: <em>Have you got a pet?</em> — <em>Yes, I have.</em> Para describirlo: <em>It's small. It's brown. Its name is Toby.</em>"],
    ["I have got (I've got) a cat.", "Have you got a pet? — Yes, I have / No, I haven't.", "It's big / small / brown. Its name is…"],
    [EF + "resolvé «Pets» (págs. 42 a 44).",
     h("Make a <strong>pet poster</strong>: draw or stick a photo of your pet (or the pet you'd like) and describe it.", "Hacé un afiche de tu mascota y describila."),
     h("<strong>Interview</strong> friends or cousins: <em>Have you got a pet? What's its name?</em>", "Entrevistá a amigos o primos sobre sus mascotas."),
     h("Make a list of what a pet needs: <em>food, water, love, a bed…</em>", "Hacé una lista de lo que necesita una mascota.")],
    ["Write eight pets in English.", "Answer: Have you got a pet? What's its name?", "Describe your pet or your favourite animal (three sentences)."],
    ["pWepfJ-8XU0", "6qh_qTOgkhY"],
    bib("Proverbs 12:10 · Proverbios 12:10", "A righteous man regardeth his beast", "A righteous man regardeth the life of his beast", "Proverbs 12:10",
        "El justo cuida de la vida de su bestia", "Proverbios 12:10",
        "Cuidar a nuestras mascotas es una forma de cuidar la creación de Dios.", "¿Cómo podés cuidar mejor a un animal?"))

S[16] = sem("I can!", "Habilidades: can / can't; Can you…?; revisión de la unidad 3",
    [("EF", 45, 49)],
    ["Para decir lo que sabemos o podemos hacer usamos <strong>can</strong> (can): <em>I can swim</em> (sé nadar). Para lo que no: <strong>can't</strong> (cant): <em>I can't fly</em> (no puedo volar). "
     "<em>Can</em> no cambia con <em>he</em> o <em>she</em>: <em>She can dance. A fish can swim.</em>",
     "Para preguntar: <em>Can you ride a bike?</em> — <em>Yes, I can!</em> / <em>No, I can't.</em> Verbos útiles: <em>run</em> (correr), <em>jump</em> (saltar), <em>swim</em> (nadar), <em>fly</em> (volar), <em>climb</em> (cláim, trepar), "
     "<em>dance</em> (bailar), <em>sing</em> (cantar), <em>ride a bike</em> (andar en bici)."],
    ["I can swim. I can't fly.", "Can you…? — Yes, I can / No, I can't.", "can is the same for everybody: he can, she can, it can."],
    [EF + "resolvé «Abilities», la revisión y la autoevaluación de la unidad 3 (págs. 45 a 49).",
     h("<strong>Animal talent show:</strong> say what animals can and can't do: <em>A bird can fly. A fish can't walk.</em>", "Decí qué pueden y qué no pueden hacer los animales."),
     h("Make a <strong>«Yes, I can!» poster</strong> with five things you can do and one thing you want to learn.", "Hacé un afiche con cinco cosas que sabés hacer."),
     h("Do a family survey: <em>Can you whistle? Can you cook?</em>", "Hacé una encuesta familiar de habilidades.")],
    ["Write five things you can do and three you can't.", "Write about animals: A kangaroo can ___. A snake can't ___.", "Answer: Can you swim? Can you sing?"],
    ["_Ir0Mc6Qilo", "OwRmivbNgQk"],
    bib("Philippians 4:13 · Filipenses 4:13", "I can do all things through Christ", "I can do all things through Christ which strengtheneth me", "Philippians 4:13",
        "Todo lo puedo en Cristo que me fortalece", "Filipenses 4:13",
        "Pablo escribió esto preso, aprendiendo a estar contento en cualquier situación: con Cristo podemos enfrentar todo.", "¿Qué cosa difícil podés enfrentar confiando en la fuerza de Jesús?"))

# ------------------------------------------------------------------ Unidad 4 · My family and my house (EF unidad 4)
S[17] = sem("My family", "La familia; el posesivo 's; This is my…",
    [("EF", 50, 52)],
    ["La familia: <em>mother / mum</em> (mamá), <em>father / dad</em> (papá), <em>sister</em> (hermana), <em>brother</em> (bráder, hermano), <em>grandmother / grandma</em> (abuela), <em>grandfather / grandpa</em> (abuelo), "
     "<em>aunt</em> (ant, tía), <em>uncle</em> (ánkel, tío), <em>cousin</em> (cásin, primo/a), <em>baby</em> (bebé) y <em>parents</em> (padres).",
     "Para presentar: <em>This is my brother.</em> Para decir de quién es algo usamos <strong>'s</strong>: <em>Tom's dog</em> (el perro de Tom), <em>my mum's car</em> (el auto de mi mamá)."],
    ["This is my mum. These are my parents.", "'s = de: Ana's book (el libro de Ana).", "mother · father · sister · brother · grandma · grandpa."],
    [EF + "resolvé «Family» (págs. 50 a 52).",
     h("Make a <strong>family tree</strong> with photos or drawings and label it in English.", "Hacé un árbol genealógico con fotos o dibujos."),
     h("<strong>Interview</strong> a grandparent: <em>What's your name? How old are you? Have you got brothers?</em>", "Entrevistá a un abuelo en inglés (con ayuda)."),
     h("Present your family in a short video.", "Presentá a tu familia en un video corto.")],
    ["Write ten family words.", "Write about your family: This is my… His/Her name is…", "Translate: el gato de mi hermana, la casa de mi abuela."],
    ["yDua9ms9_eg", "x2tddys1zZ0"],
    bib("Exodus 20:12 · Éxodo 20:12", "Honour thy father and thy mother", "Honour thy father and thy mother: that thy days may be long upon the land", "Exodus 20:12",
        "Honra a tu padre y a tu madre, para que tus días se alarguen en la tierra", "Éxodo 20:12",
        "Es el primer mandamiento con promesa (Efesios 6:2).", "¿Cómo podés honrar a tus padres y abuelos esta semana?"))

S[18] = sem("My house", "Las partes de la casa; there is / there are; preposiciones in, on, under",
    [("EF", 53, 55)],
    ["Las partes de la casa: <em>living room</em> (living), <em>kitchen</em> (kíchen, cocina), <em>bedroom</em> (dormitorio), <em>bathroom</em> (baño), <em>dining room</em> (comedor), <em>garden</em> (jardín), "
     "<em>garage</em> (garaje). Muebles: <em>bed, table, chair, sofa, fridge, bath, lamp</em>.",
     "Para decir qué hay: <em>There is a sofa</em> (hay un sillón, uno) y <em>There are two chairs</em> (hay dos sillas, varios). Para decir dónde está algo: <em>in</em> (dentro de), <em>on</em> (sobre), <em>under</em> (debajo de): <em>The cat is under the table.</em>"],
    ["There is + one · There are + many.", "in · on · under.", "kitchen · bedroom · bathroom · living room · garden."],
    [EF + "resolvé «My house» (págs. 53 a 55).",
     h("Draw the <strong>plan of your house</strong> and label the rooms and furniture in English.", "Dibujá el plano de tu casa con los nombres en inglés."),
     h("<strong>Where's the teddy?</strong> Hide a toy and give clues with in, on, under.", "Escondan un juguete y den pistas con in, on, under."),
     h("Give a <strong>house tour</strong> in English to your family.", "Hacé una visita guiada por tu casa en inglés.")],
    ["Write the rooms of your house.", "Write about your bedroom with there is / there are.", "Complete: The book is ___ the table. The cat is ___ the bed."],
    ["8_Fr6EwRJsw", "WfLBN0FVYNM"],
    bib("Joshua 24:15 · Josué 24:15", "As for me and my house", "But as for me and my house, we will serve the LORD", "Joshua 24:15",
        "Pero yo y mi casa serviremos a Jehová", "Josué 24:15",
        "Josué decidió que toda su familia seguiría a Dios.", "Escriban este versículo en inglés en un cartel para la puerta de casa."))

S[19] = sem("Jobs", "Los oficios y profesiones: What does he/she do? He's a…",
    [("EF", 56, 57)],
    ["Los oficios: <em>doctor</em>, <em>nurse</em> (ners, enfermera), <em>teacher</em> (tícher, maestro), <em>farmer</em> (granjero), <em>firefighter</em> (fáierfaiter, bombero), <em>police officer</em> (policía), "
     "<em>cook</em> (cocinero), <em>vet</em> (veterinario), <em>builder</em> (constructor), <em>pilot</em> (páilot), <em>pastor</em> y <em>missionary</em> (misionero).",
     "Para preguntar en qué trabaja alguien: <em>What does your dad do?</em> — <em>He's a builder.</em> Antes del oficio va <em>a</em> o <em>an</em>: <em>She's a doctor. He's an engineer.</em> "
     "Para lo que queremos ser: <em>When I grow up, I want to be a vet.</em>"],
    ["What does he/she do? — He's a farmer.", "a doctor · an engineer.", "When I grow up, I want to be…"],
    [EF + "resolvé «Occupations» (págs. 56 y 57).",
     h("<strong>Interview</strong> two adults: <em>What do you do?</em> and draw them at work.", "Entrevistá a dos adultos sobre su trabajo."),
     h("Make a <strong>«When I grow up…» poster</strong> with a drawing of you.", "Hacé un afiche de lo que querés ser de grande."),
     h("<strong>Guess the job:</strong> act a job and your family guesses.", "Adiviná el oficio con mímica.")],
    ["Write ten jobs in English.", "Write the jobs of three people in your family.", "What do you want to be when you grow up? Why?"],
    ["ckKQclquAXU", "5rdlXji2jR0"],
    bib("Colossians 3:23 · Colosenses 3:23", "Do it heartily", "And whatsoever ye do, do it heartily, as to the Lord, and not unto men", "Colossians 3:23",
        "Y todo lo que hagáis, hacedlo de corazón, como para el Señor y no para los hombres", "Colosenses 3:23",
        "Jesús trabajó como carpintero. Todo trabajo honesto, hecho con amor, honra a Dios.", "¿Cómo podés hacer tus tareas de la casa «como para el Señor»?"))

S[20] = sem("Revision: My world", "Repaso de la unidad 4 y del cuadernillo: familia, casa y oficios",
    [("EF", 58, 61)],
    ["Repasamos la familia (<em>This is my grandma</em>), la casa (<em>There is a kitchen. There are three bedrooms</em>), las preposiciones (<em>in, on, under</em>) y los oficios (<em>She's a nurse</em>). "
     "Con esta semana terminamos el cuadernillo <em>English is fun 1</em>.",
     "Completá la <strong>autoevaluación</strong> de la unidad y, con las figuras para recortar del final del cuadernillo, jugá a armar la casa y la familia."],
    ["This is my… / There is… / There are…", "in · on · under.", "What does he/she do? — He's a…"],
    [EF + "resolvé la revisión y la autoevaluación de la unidad 4 (págs. 58 a 61) y usá las figuras para recortar del final.",
     h("Make a <strong>«My world» book</strong>: me, my family, my house, my pet, my favourite food.", "Hacé un librito «Mi mundo»."),
     h("<strong>Oral lesson:</strong> read your book to your family in English.", "Lección oral: leé tu librito en inglés."),
     h("Sing your favourite song of the year.", "Canten la canción favorita del año.")],
    ["Write about your family and your house (six sentences).", "Translate: Hay dos baños. Mi tía es maestra.", "What's your favourite word in English? Why?"],
    ["QSaWPYb6_6k", "Eu5bBDRpzPM"],
    bib("1 John 4:19 · 1 Juan 4:19", "He first loved us", "We love him, because he first loved us", "1 John 4:19",
        "Nosotros le amamos a él, porque él nos amó primero", "1 Juan 4:19",
        "Cantamos «Jesus loves me»: Jesús nos amó primero.", "Aprendé a cantar «Jesus loves me» en inglés."))

# ------------------------------------------------------------------ Unidad 5 · My day (LE)
S[21] = sem("My daily routine", "La rutina diaria; el presente simple con I / you",
    [("LE", 2, 4)],
    ["La <strong>rutina</strong> son las cosas que hacemos todos los días: <em>wake up</em> (despertarse), <em>get up</em> (levantarse), <em>wash my face</em> (lavarme la cara), <em>get dressed</em> (vestirme), "
     "<em>have breakfast</em> (desayunar), <em>brush my teeth</em> (cepillarme los dientes), <em>study</em> (estudiar), <em>play</em> (jugar), <em>have dinner</em> (cenar) y <em>go to bed</em> (acostarme).",
     "Para contar lo que hacemos siempre usamos el <strong>presente simple</strong>: <em>I wake up at 7. I have breakfast with my family. I read the Bible.</em>"],
    ["Present simple: I wake up · I get up · I have breakfast.", "in the morning · in the afternoon · in the evening · at night.", "first · then · after that · finally."],
    ["Leé en el cuadernillo <em>Leer y escuchar</em> la presentación de la rutina y resolvé las primeras actividades (págs. 2 a 4).",
     h("Make a <strong>routine comic</strong>: six pictures of your day with a sentence each.", "Hacé una historieta de tu rutina con seis dibujos."),
     h("Sing the daily routine song with actions.", "Canten la canción de la rutina con gestos."),
     h("Make a <strong>morning checklist</strong> in English for your bedroom door.", "Hacé una lista de tareas de la mañana para la puerta de tu cuarto.")],
    ["Write your morning routine (five sentences).", "Order: have breakfast / wake up / get dressed / brush my teeth.", "What do you do in the evening?"],
    ["pEx5entLOFQ", "eUXkj6j6Ezw"],
    bib("Lamentations 3:22-23 · Lamentaciones 3:22-23", "New every morning", "His compassions fail not. They are new every morning: great is thy faithfulness", "Lamentations 3:22-23",
        "Nunca decayeron sus misericordias. Nuevas son cada mañana; grande es tu fidelidad", "Lamentaciones 3:22-23",
        "Cada mañana empieza la rutina… y también se renueva el amor de Dios.", "¿Cómo podés incluir un momento con Dios en tu rutina?"))

S[22] = sem("Tim's daily routine", "Leer un cuento: «Tim's Daily Routine»; el presente simple con he / she (-s)",
    [("LE", 5, 7)],
    ["Esta semana leemos la historia de <strong>Tim</strong> y su rutina. Cuando hablamos de otra persona (<em>he, she, it</em>), al verbo se le agrega <strong>-s</strong>: <em>Tim wakes up early. He reads a lot of books. She plays the piano.</em>",
     "Algunos verbos cambian un poco: <em>go → goes</em>, <em>watch → watches</em>, <em>brush → brushes</em>, <em>have → has</em>."],
    ["I play → he plays · I go → she goes.", "have → has · watch → watches.", "Tim wakes up at seven."],
    ["Leé <em>Tim's Daily Routine</em> en el cuadernillo y resolvé las actividades (págs. 5 a 7). Las respuestas están al final de la unidad.",
     h("<strong>Interview</strong> a family member about their routine and write five sentences with <em>he</em> or <em>she</em>.", "Entrevistá a un familiar y escribí su rutina."),
     h("Make a <strong>routine clock</strong> with Tim's day.", "Hacé un reloj con el día de Tim."),
     h("<strong>Compare:</strong> Tim's routine and your routine in a chart.", "Cuadro comparativo: la rutina de Tim y la tuya.")],
    ["Write five sentences about Tim's day.", "Change to «he»: I wake up → He ___. I have breakfast → He ___.", "Write your dad's or mum's routine."],
    ["UZtx8r3LJq8"],
    bib("Psalm 4:8 · Salmo 4:8", "I will lay me down in peace", "I will both lay me down in peace, and sleep: for thou, LORD, only makest me dwell in safety", "Psalm 4:8",
        "En paz me acostaré, y asimismo dormiré; Porque solo tú, Jehová, me haces vivir confiado", "Salmo 4:8",
        "La última parte de la rutina es dormir… confiando en que Dios nos cuida.", "Aprendé a orar antes de dormir con este versículo en inglés."),
    audios=[("Tim's Daily Routine (story)", "https://storyweaver.org.in/stories/85613-tim-s-daily-routine", "La historia original en StoryWeaver, para leer y escuchar")])

S[23] = sem("What time is it?", "La hora: o'clock, half past, quarter past, quarter to",
    [("LE", 8, 9)],
    ["Para preguntar la hora: <em>What time is it?</em> (uát táim is it). Respondemos: <em>It's seven o'clock</em> (las siete en punto), <em>It's half past seven</em> (siete y media), <em>It's quarter past seven</em> (siete y cuarto) y <em>It's quarter to eight</em> (ocho menos cuarto).",
     "Para decir a qué hora hacemos algo usamos <strong>at</strong>: <em>I have lunch at one o'clock.</em>"],
    ["o'clock · half past · quarter past · quarter to.", "at + time: at 8 o'clock.", "What time do you get up? — At seven."],
    ["Leé en el cuadernillo cómo decir la hora y resolvé las actividades (págs. 8 y 9).",
     h("Make a <strong>paper clock</strong> with moving hands and play: one says the time, the other moves the hands.", "Hagan un reloj de cartón con agujas móviles y jueguen."),
     h("Write your <strong>timetable</strong> for a day with the times in English.", "Escribí tu horario de un día con las horas en inglés."),
     h("Ask your family: <em>What time do you get up?</em>", "Preguntá a tu familia a qué hora se levantan.")],
    ["Write the time: 3:00 · 4:30 · 6:15 · 8:45.", "Answer: What time do you go to bed?", "Draw two clocks and write the times."],
    ["0Yq_rztquuU", "K5q65e_E-os"],
    bib("Psalm 31:15 · Salmo 31:15", "My times are in thy hand", "My times are in thy hand", "Psalm 31:15", "En tu mano están mis tiempos", "Salmo 31:15",
        "Nuestros horarios están llenos, pero todo nuestro tiempo está en las manos de Dios.", "¿Qué hora del día te gusta más? ¿Por qué?"))

S[24] = sem("A typical day", "Escuchar «A Typical Day»; ordenar la rutina con first, then, after that, finally",
    [("LE", 10, 11)],
    ["Esta semana vamos a <strong>escuchar</strong> a una chica que cuenta su día típico. Antes de escuchar, mirá las imágenes y pensá qué palabras vas a oír. La primera vez escuchá todo; la segunda, completá las actividades.",
     "Para ordenar lo que hacemos usamos conectores: <em>First</em> (primero), <em>then</em> (después), <em>after that</em> (luego) y <em>finally</em> (finalmente): <em>First I get up. Then I have breakfast. After that I study. Finally I go to bed.</em>"],
    ["first · then · after that · finally.", "Listen twice: first for the general idea, then for details.", "On Saturdays I… / On Sundays I go to church."],
    ["Escuchá el audio <em>A Typical Day</em> y resolvé las actividades del cuadernillo (págs. 10 y 11).",
     h("Write and record <strong>«My typical Sunday»</strong> with times and connectors.", "Escribí y grabá «Mi domingo típico»."),
     h("<strong>Board game:</strong> make a «day race» with routine squares.", "Armen un juego de la oca con la rutina."),
     h("Draw a timeline of your day with times.", "Dibujá una línea del tiempo de tu día.")],
    ["Write your typical day with first, then, after that and finally.", "Answer: What do you do on Sundays?", "Write three things the girl in the audio does."],
    ["cd_eyEJKa_A"],
    bib("Psalm 90:12 · Salmo 90:12", "Teach us to number our days", "So teach us to number our days, that we may apply our hearts unto wisdom", "Psalm 90:12",
        "Enséñanos de tal modo a contar nuestros días, Que traigamos al corazón sabiduría", "Salmo 90:12",
        "Usar bien el tiempo es una forma de sabiduría.", "¿En qué te gustaría usar mejor tu tiempo?"),
    audios=[("A Typical Day", "https://bit.ly/2ZyA8nk", "Audio oficial del cuadernillo Leer y escuchar en Inglés")])

S[25] = sem("Let's cook!", "Una receta: Macaroni and Cheese; ingredientes e imperativos",
    [("LE", 12, 16)],
    ["Una <strong>receta</strong> tiene dos partes: los <strong>ingredients</strong> (ingredientes) y el <strong>method</strong> (preparación). En la preparación se usa el <strong>imperativo</strong>: <em>Boil the water</em> (hervir el agua), "
     "<em>Add the macaroni</em> (agregá los fideos), <em>Cook for ten minutes</em> (cociná diez minutos), <em>Mix with the cheese</em> (mezclá con el queso).",
     "Algunas cosas se pueden contar (<em>two eggs, an onion</em>) y otras no (<em>some milk, some cheese, some butter</em>)."],
    ["Imperative: Boil · Cut · Add · Mix · Put · Wait.", "some milk · two eggs · a cup of…", "Don't touch! It's hot!"],
    ["Leé <em>How to prepare Macaroni and Cheese</em> en el cuadernillo y resolvé las actividades (págs. 12 a 16).",
     h("<strong>Cooking show:</strong> prepare a simple recipe with an adult and film a video explaining it in English.", "Preparen una receta y filmen un video explicándola en inglés."),
     h("Make a <strong>food collage</strong> with pictures from leaflets and write the names in English.", "Hacé un collage de comidas con los nombres en inglés."),
     h("Write your family's favourite recipe in English.", "Escribí la receta favorita de tu familia en inglés.")],
    ["Write the ingredients of your favourite recipe.", "Order the recipe: Add the cheese · Boil the water · Cook the macaroni.", "Write four instructions with imperatives."],
    ["aHsgzHDnLyM", "HAinuR8WfXA"],
    bib("Psalm 34:8 · Salmo 34:8", "O taste and see", "O taste and see that the LORD is good", "Psalm 34:8", "Gustad, y ved que es bueno Jehová", "Salmo 34:8",
        "Así como probamos una comida rica, Dios nos invita a «probar» su bondad.", "¿En qué momentos «probaste» que Dios es bueno?"))

S[26] = sem("At the restaurant", "Pedir comida: Can I have…? I'd like… How much is it?",
    [("LE", 17, 20)],
    ["En un restaurante escuchamos y decimos: <em>Can I help you?</em> — <em>Can I have a burger, please?</em> / <em>I'd like a sandwich, please.</em> — <em>Anything else?</em> — <em>An orange juice, please.</em> — "
     "<em>How much is it?</em> — <em>It's ten dollars.</em>",
     "Usar <strong>please</strong> (por favor) y <strong>thank you</strong> (gracias) es fundamental en inglés. Y al recibir algo: <em>Thank you!</em> — <em>You're welcome!</em> (de nada)."],
    ["Can I have…, please? · I'd like…, please.", "How much is it? — It's…", "Thank you! — You're welcome."],
    ["Escuchá la conversación del audio y resolvé las actividades del cuadernillo (págs. 17 a 20).",
     h("<strong>Restaurant role play:</strong> make a menu with prices and play waiter and customer.", "Armen un menú y jueguen al restaurante."),
     h("Write an eight-line dialogue at a restaurant.", "Escribí un diálogo de ocho líneas en un restaurante."),
     h("Next time you eat out, read the menu and say the words you know in English.", "La próxima vez que coman afuera, buscá palabras que sepas en inglés.")],
    ["Complete: — Can I ___ you? — I'd ___ a pizza, please.", "Write your restaurant menu with five dishes and prices.", "Translate: ¿Cuánto cuesta? · ¿Algo más? · De nada."],
    ["49QFHWIky-k", "Dbt-z9U_6lU"],
    bib("Matthew 6:11 · Mateo 6:11", "Our daily bread", "Give us this day our daily bread", "Matthew 6:11", "El pan nuestro de cada día, dánoslo hoy", "Mateo 6:11",
        "Jesús nos enseñó a pedirle a Dios lo que necesitamos cada día.", "Aprendan juntos el Padre Nuestro en inglés (Matthew 6:9-13)."),
    audios=[("At a Fast Food Restaurant", "https://bit.ly/3nMBfZg", "Audio oficial del cuadernillo Leer y escuchar en Inglés")])

S[27] = sem("Be a fit kid", "Deportes y hábitos saludables; adverbios de frecuencia",
    [("LE", 21, 24)],
    ["Deportes y actividades: <em>play football, play basketball, play tennis, swim, ride a bike, run, skate, dance, jump</em>. Para estar sanos: <em>eat fruit and vegetables, drink water, sleep well, exercise every day</em>.",
     "Los <strong>adverbios de frecuencia</strong> dicen cada cuánto hacemos algo: <em>always</em> (siempre), <em>usually</em> (generalmente), <em>sometimes</em> (a veces) y <em>never</em> (nunca). Van antes del verbo: <em>I always drink water. I never eat sweets for breakfast.</em>"],
    ["always · usually · sometimes · never.", "Before the verb: I usually ride my bike.", "eat · drink · sleep · exercise."],
    ["Leé <em>Live Well: Be a Fit Kid</em> en el cuadernillo y resolvé las actividades (págs. 21 a 24).",
     h("Do a <strong>survey</strong>: <em>How often do you exercise?</em> and show the results in a chart.", "Hacé una encuesta y mostrá los resultados en un gráfico."),
     h("Make a <strong>poster</strong> with eight tips to be a fit kid.", "Hacé un afiche con ocho consejos para ser un chico sano."),
     h("Do a <strong>family workout</strong> in English: <em>Jump ten times! Run! Stop!</em>", "Hagan ejercicio en familia con instrucciones en inglés.")],
    ["Write four sentences with always, usually, sometimes and never.", "Write five healthy habits.", "What sports can you play?"],
    ["IMSEyrv8IU4", "sqny8zpA--c"],
    bib("1 Corinthians 6:19 · 1 Corintios 6:19", "Your body is a temple", "Know ye not that your body is the temple of the Holy Ghost which is in you", "1 Corinthians 6:19",
        "¿O ignoráis que vuestro cuerpo es templo del Espíritu Santo, el cual está en vosotros?", "1 Corintios 6:19",
        "Cuidar el cuerpo con comida sana, ejercicio y descanso honra a Dios.", "¿Qué hábito saludable querés mejorar?"))

S[28] = sem("Revision: My day", "Repaso de la unidad: rutina, hora, comida, restaurante y hábitos saludables",
    [("LE", 2, 24)],
    ["Repasamos todo el cuadernillo <em>Leer y escuchar</em>: la rutina con el presente simple (<em>I get up / He gets up</em>), la hora (<em>It's half past seven</em>), los conectores (<em>first, then, finally</em>), "
     "la receta con imperativos (<em>Boil the water</em>), pedir en un restaurante (<em>Can I have…?</em>) y los hábitos saludables con los adverbios de frecuencia (<em>I always…</em>).",
     "Volvé a escuchar los audios y leé otra vez la historia de Tim: ¡vas a entender mucho más que la primera vez!"],
    ["I get up / He gets up.", "What time is it? — It's quarter past six.", "Can I have…, please? · I always / never…"],
    ["Releé el cuadernillo y volvé a escuchar los audios.",
     h("Make a <strong>«My healthy day» mini book</strong>: routine with times, a healthy recipe and your favourite sport.", "Hacé un librito «Mi día saludable»."),
     h("<strong>Oral lesson:</strong> tell your family about your day in English (one minute).", "Lección oral: contá tu día en inglés durante un minuto."),
     h("Play a <strong>quiz</strong> with questions from the unit.", "Jueguen a un concurso de preguntas.")],
    ["Write your Saturday with times and connectors.", "Write three sentences about a family member's routine (he/she).", "Write two healthy habits with always and never."],
    ["vCMNOiQlnD0"],
    bib("Isaiah 40:31 · Isaías 40:31", "Mount up with wings as eagles", "They that wait upon the LORD shall renew their strength; they shall mount up with wings as eagles; they shall run, and not be weary", "Isaiah 40:31",
        "Los que esperan a Jehová tendrán nuevas fuerzas; levantarán alas como las águilas; correrán, y no se cansarán", "Isaías 40:31",
        "Dios da fuerzas nuevas a los que confían en Él.", "¿Cuándo sentís que te faltan fuerzas? Pedíselas a Dios."))

# ------------------------------------------------------------------ Unidad 6 · God's wonderful world
S[29] = sem("My body", "Las partes del cuerpo; I have got two eyes…; los sentidos",
    [],
    ["Las partes del cuerpo: <em>head</em> (jed, cabeza), <em>hair</em> (jer, pelo), <em>eyes</em> (áis, ojos), <em>ears</em> (íers, orejas), <em>nose</em> (nóus, nariz), <em>mouth</em> (máuz, boca), <em>teeth</em> (dientes), "
     "<em>shoulders</em> (hombros), <em>arms</em> (brazos), <em>hands</em> (manos), <em>fingers</em> (dedos), <em>knees</em> (nis, rodillas), <em>legs</em> (piernas) y <em>feet</em> (fit, pies).",
     "Ojo con dos plurales irregulares: <em>one foot → two feet</em>, <em>one tooth → many teeth</em>. Los sentidos: <em>I see with my eyes. I hear with my ears. I smell with my nose. I taste with my mouth. I touch with my hands.</em>"],
    ["head · shoulders · knees · toes · eyes · ears · mouth · nose.", "foot → feet · tooth → teeth.", "I see / hear / smell / taste / touch."],
    [h("Sing <strong>Head, shoulders, knees and toes</strong>, faster and faster!", "Canten la canción, cada vez más rápido."),
     h("Draw your <strong>body outline</strong> on a big paper (lie down while someone traces you) and label the parts.", "Dibujen tu silueta en un papel grande y escribí las partes en inglés."),
     h("Make a <strong>monster</strong>: <em>My monster has got three eyes and six legs.</em>", "Inventá un monstruo divertido y describilo."),
     h("<strong>Five senses game:</strong> close your eyes, taste, smell or touch something and say what it is.", "Juego de los cinco sentidos.")],
    ["Label ten parts of the body.", "Complete: I see with my ___. I hear with my ___.", "Describe yourself: I have got… eyes and… hair."],
    ["WX8HmogNyCY", "BwHMMZQGFoM"],
    bib("Psalm 139:14 · Salmo 139:14", "Fearfully and wonderfully made", "I will praise thee; for I am fearfully and wonderfully made", "Psalm 139:14",
        "Te alabaré; porque formidables, maravillosas son tus obras", "Salmo 139:14",
        "Dios diseñó tu cuerpo con cuidado y amor.", "Nombrá en inglés tres partes del cuerpo y agradecé a Dios por lo que podés hacer con ellas."))

S[30] = sem("Noah's ark", "La historia de Noé en inglés; animales y números; two by two",
    [],
    ["Leemos la historia de <strong>Noah's ark</strong> (el arca de Noé): <em>God told Noah to build a big boat. Noah obeyed God. The animals went into the ark two by two. It rained for forty days and forty nights. Then God sent a rainbow.</em>",
     "Animales del arca: <em>lion, elephant, giraffe, zebra, monkey, bear, horse, sheep, cow, dove</em> (paloma), <em>snake, tiger</em>. <em>Two by two</em> quiere decir «de dos en dos». Repasamos los números: <em>forty days and forty nights</em>."],
    ["two by two = de dos en dos.", "Noah obeyed God. God sent a rainbow.", "lion · elephant · giraffe · zebra · monkey · dove."],
    [h("Read the story with an adult (Genesis 6-9) and retell it in English with five sentences.", "Lean la historia y contala en inglés con cinco oraciones."),
     h("Make an <strong>ark</strong> with a shoebox and paper animals in pairs; label them in English.", "Hagan un arca con una caja y animales de papel en pares."),
     h("Sing the <strong>Arky arky</strong> song.", "Canten la canción del arca."),
     h("<strong>Animal sounds game:</strong> <em>What animal is it?</em>", "Jueguen a adivinar el animal por su sonido.")],
    ["Write ten animals in English.", "Complete: Noah built an ___. The animals went in ___ by ___.", "What did God send after the rain?"],
    ["pQLpFQWVmIw", "fLprtJbtjR4"],
    bib("Genesis 6:22 · Génesis 6:22", "Noah did all that God commanded", "Thus did Noah; according to all that God commanded him, so did he", "Genesis 6:22",
        "Y lo hizo así Noé; hizo conforme a todo lo que Dios le mandó", "Génesis 6:22",
        "Noé obedeció a Dios aunque los demás se burlaban.", "¿Por qué es importante obedecer a Dios aunque otros no lo hagan?"))

S[31] = sem("The Christmas story", "La Navidad en inglés: the nativity; vocabulario y la historia de Lucas 2",
    [],
    ["Leemos <strong>the Christmas story</strong> (Lucas 2): <em>Mary and Joseph went to Bethlehem. There was no room at the inn. Baby Jesus was born in a stable. The angels sang. The shepherds came to see Him. The wise men followed a star.</em>",
     "Vocabulario: <em>Mary, Joseph, baby Jesus, manger</em> (pesebre), <em>angel, shepherds</em> (pastores), <em>sheep, star, wise men</em> (sabios), <em>gifts</em> (regalos: <em>gold, frankincense and myrrh</em>). "
     "Saludos: <em>Merry Christmas!</em> (¡Feliz Navidad!) y <em>Happy New Year!</em> (¡Feliz Año Nuevo!)."],
    ["Merry Christmas! · Happy New Year!", "manger · angel · shepherds · star · wise men · gifts.", "Jesus was born in Bethlehem."],
    [h("Read Luke 2:1-20 with an adult and retell the story in English with pictures.", "Lean Lucas 2:1-20 y contá la historia en inglés con dibujos."),
     h("Make <strong>Christmas cards</strong> in English for your family and neighbours: <em>Merry Christmas! Jesus is born!</em>", "Hacé tarjetas navideñas en inglés para la familia y los vecinos."),
     h("Make a <strong>nativity scene</strong> with paper figures and label them.", "Armá un pesebre con figuras de papel y sus nombres en inglés."),
     h("Learn a Christmas carol in English (<em>Away in a manger</em> or <em>Silent night</em>).", "Aprendé un villancico en inglés.")],
    ["Write eight Christmas words.", "Order the story: The shepherds came · Jesus was born · Mary and Joseph went to Bethlehem.", "Write a Christmas message in English."],
    ["4KU1GQFAmho", "_EHEjMdSa4A"],
    bib("Luke 2:11 · Lucas 2:11", "A Saviour, which is Christ the Lord", "For unto you is born this day in the city of David a Saviour, which is Christ the Lord", "Luke 2:11",
        "Que os ha nacido hoy, en la ciudad de David, un Salvador, que es CRISTO el Señor", "Lucas 2:11",
        "La Navidad es la mejor noticia: Dios se hizo hombre para salvarnos.", "¿A quién podés contarle esta buena noticia en Navidad?"))

S[32] = sem("Revision: My English year", "Repaso del año: un proyecto final en inglés",
    [],
    ["¡Llegamos al final del año! Repasamos todo: saludos, días y meses, emociones, el tiempo, números, colores, juguetes, útiles, comida, frutas, mascotas, <em>can</em>, la familia, la casa, los oficios, la rutina, la hora, recetas, hábitos saludables, el cuerpo y las historias de la Biblia.",
     "Para el <strong>proyecto final</strong> armá un <strong>«My English year» portfolio</strong>: una carpeta con tus mejores trabajos, afiches y fotos, y una presentación oral para la familia."],
    ["Hello! My name is… I'm… I live in…", "I like… / I can… / I have got…", "Every day I… / Merry Christmas!"],
    [h("Make your <strong>«My English year» portfolio</strong> with your best work.", "Armá tu carpeta «Mi año de inglés» con tus mejores trabajos."),
     h("<strong>Final oral presentation:</strong> introduce yourself, your family, your house, your routine and your favourite things (two minutes).", "Presentación oral final de dos minutos."),
     h("Sing all your favourite songs of the year in a family concert.", "Hagan un concierto familiar con las canciones del año."),
     h("Say all the memory verses you remember.", "Decí todos los versículos en inglés que recuerdes.")],
    ["Write a text about you (eight sentences): name, age, family, house, pet, food, routine, what you can do.", "Write ten words you learned this year.", "What did you like most about English this year?"],
    ["6mUScv8AdE4", "Eu5bBDRpzPM"],
    bib("John 3:16 · Juan 3:16", "For God so loved the world", "For God so loved the world, that he gave his only begotten Son, that whosoever believeth in him should not perish, but have everlasting life", "John 3:16",
        "Porque de tal manera amó Dios al mundo, que ha dado a su Hijo unigénito, para que todo aquel que en él cree, no se pierda, mas tenga vida eterna", "Juan 3:16",
        "Es el versículo más conocido del mundo, traducido a miles de idiomas.", "Aprendé Juan 3:16 de memoria en inglés y decíselo a alguien."))

IMAGENES = {
    7: ("Double rainbow Lyndon State College Lyndon Center VT September 2017.jpg", "Un arcoíris doble", "A <strong>double rainbow</strong>: <em>It's rainy and sunny!</em> (Un arcoíris doble: ¡llueve y sale el sol!)"),
    14: ("Fruit Stall in Barcelona Market.jpg", "Un puesto de frutas", "A <strong>fruit stall</strong>: <em>apples, oranges, bananas, strawberries…</em> (Un puesto de frutas en un mercado.)"),
    30: ("Edward Hicks, American - Noah's Ark - Google Art Project.jpg", "El arca de Noé, de Edward Hicks", "<em>Noah's Ark</em>, by Edward Hicks (1846): <em>the animals went in two by two</em>. (El arca de Noé: los animales entraron de dos en dos.)"),
    31: ("Gerard van Honthorst - Adoration of the Shepherds (1622).jpg", "La adoración de los pastores", "<em>The Adoration of the Shepherds</em>, by Gerard van Honthorst (1622): <em>the shepherds came to see baby Jesus</em>."),
}
SEMANAS = S
for _n, _img in IMAGENES.items():
    S[_n]["imagen"] = _img

EVALUACIONES = {
    4: dict(tipo="mensual", n=1, titulo="Evaluación mensual 1", semanas=(1, 4),
        consignas=["<strong>Greetings:</strong> ¿qué decís a la mañana, a la tarde y antes de dormir?",
                   "<strong>Days and months:</strong> escribí los días de la semana en orden y tres meses.",
                   "<strong>Feelings:</strong> dibujá tres caras y escribí la emoción en inglés.",
                   "<strong>About me:</strong> respondé: What's your name? How old are you? Where are you from? When is your birthday?",
                   "<strong>Oral:</strong> saludá y presentate en inglés frente a la familia.",
                   "<strong>Memory verse:</strong> decí de memoria Isaiah 43:1 («I have called thee by thy name; thou art mine»)."],
        claves=["Good morning · Good afternoon · Good night.", "Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday · por ejemplo, March, July, December.",
                "Por ejemplo: happy, sad, angry.", "My name is… · I'm nine · I'm from Argentina · It's in (mes).", "Se valora la pronunciación y la seguridad.", "Se valora que lo diga completo."]),
    8: dict(tipo="mensual", n=2, titulo="Evaluación mensual 2", semanas=(5, 8),
        consignas=["<strong>Alphabet:</strong> deletreá en voz alta tu nombre y tu apellido.",
                   "<strong>Instructions:</strong> uní cada instrucción con su significado: Stand up · Sit down · Open your book · Listen → escuchá · parate · sentate · abrí tu libro.",
                   "<strong>Weather:</strong> dibujá y escribí: It's sunny · It's rainy · It's windy · It's cold.",
                   "<strong>Seasons:</strong> escribí las cuatro estaciones en inglés.",
                   "📒 <strong>English is fun 1:</strong> resolvé la revisión de la unidad 1 (págs. 18 y 19).",
                   "<strong>Memory verse:</strong> decí de memoria Psalm 118:24."],
        claves=["Se valora el nombre correcto de cada letra.", "Stand up → parate · Sit down → sentate · Open your book → abrí tu libro · Listen → escuchá.",
                "Se valora el dibujo correcto.", "summer, autumn (fall), winter, spring.", "Se corrige con las unidades del cuadernillo.", "This is the day which the LORD hath made; we will rejoice and be glad in it."]),
    12: dict(tipo="trimestral", n=3, titulo="Integradora del 1.er trimestre", semanas=(1, 12),
        consignas=["<strong>Numbers:</strong> escribí con letras: 12, 15, 20, 38, 64, 100.",
                   "<strong>Colours:</strong> traducí: un auto rojo, dos pelotas azules, una flor amarilla.",
                   "<strong>Toys and study things:</strong> escribí cinco juguetes y cinco útiles.",
                   "<strong>a / an:</strong> completá: ___ kite, ___ apple, ___ ruler, ___ orange.",
                   "<strong>Have you got…?</strong> respondé: Have you got a ruler? Have you got a bike?",
                   "<strong>Writing:</strong> escribí un texto «All about me» de seis oraciones: nombre, edad, cumpleaños, color favorito, juguete favorito y cómo te sentís hoy.",
                   "📒 <strong>English is fun 1:</strong> resolvé la revisión de la unidad 2 (págs. 32 y 33).",
                   "<strong>Oral:</strong> presentá tu afiche «All about me».",
                   "<strong>Memory verse:</strong> decí de memoria Matthew 10:30."],
        claves=["twelve, fifteen, twenty, thirty-eight, sixty-four, one hundred.", "a red car · two blue balls · a yellow flower.", "Por ejemplo: ball, doll, kite, car, puzzle · pencil, pen, rubber, ruler, book.",
                "a kite · an apple · a ruler · an orange.", "Yes, I have / No, I haven't.", "Se valora el uso de My name is…, I'm…, My favourite… is…", "Se corrige con las unidades del cuadernillo.",
                "Se valora la pronunciación.", "But the very hairs of your head are all numbered."]),
    16: dict(tipo="mensual", n=4, titulo="Evaluación mensual 4", semanas=(13, 16),
        consignas=["<strong>Food:</strong> escribí tres comidas que te gustan y tres que no: I like… / I don't like…",
                   "<strong>Fruit:</strong> escribí el plural: apple, peach, cherry, strawberry, banana.",
                   "<strong>Pets:</strong> describí una mascota en tres oraciones (I have got… It's… Its name is…).",
                   "<strong>Can:</strong> escribí tres cosas que podés hacer y dos que no.",
                   "📒 <strong>English is fun 1:</strong> resolvé la revisión de la unidad 3 (págs. 47 y 48).",
                   "<strong>Memory verse:</strong> decí de memoria Philippians 4:13."],
        claves=["Se valora el uso correcto de like / don't like.", "apples, peaches, cherries, strawberries, bananas.", "Se valora el uso de have got y del adjetivo.",
                "I can swim… / I can't fly…", "Se corrige con las unidades del cuadernillo.", "I can do all things through Christ which strengtheneth me."]),
    20: dict(tipo="mensual", n=5, titulo="Evaluación mensual 5", semanas=(17, 20),
        consignas=["<strong>Family:</strong> dibujá tu árbol genealógico con los nombres en inglés (mother, father, brother…).",
                   "<strong>'s:</strong> traducí: el perro de mi hermano, la casa de mi abuela.",
                   "<strong>House:</strong> escribí cuatro oraciones sobre tu casa con there is / there are.",
                   "<strong>Prepositions:</strong> completá con in, on o under: The cat is ___ the bed. The book is ___ the table. The shoes are ___ the box.",
                   "<strong>Jobs:</strong> escribí el oficio de tres personas de tu familia.",
                   "📒 <strong>English is fun 1:</strong> resolvé la revisión de la unidad 4 (págs. 58 a 60).",
                   "<strong>Memory verse:</strong> decí de memoria Joshua 24:15."],
        claves=["Se valoran las palabras correctas.", "my brother's dog · my grandma's house.", "There is a kitchen. There are three bedrooms…", "Se valora el uso según el dibujo o la situación.",
                "My dad is a builder… (con a / an).", "Se corrige con las unidades del cuadernillo.", "But as for me and my house, we will serve the LORD."]),
    24: dict(tipo="trimestral", n=6, titulo="Integradora del 2.º trimestre", semanas=(13, 24),
        consignas=["<strong>Routine:</strong> escribí tu rutina de la mañana con cinco oraciones.",
                   "<strong>He / she:</strong> cambiá a «he»: I wake up · I have breakfast · I read a book · I watch TV.",
                   "<strong>Time:</strong> escribí la hora: 7:00 · 8:30 · 9:15 · 10:45.",
                   "<strong>Connectors:</strong> ordená tu sábado con first, then, after that, finally.",
                   "<strong>Vocabulary:</strong> escribí cinco comidas, cinco mascotas y cinco familiares.",
                   "<strong>Listening:</strong> escuchá de nuevo «A Typical Day» y escribí tres cosas que hace la chica.",
                   "<strong>Oral:</strong> contá tu rutina en inglés durante un minuto.",
                   "<strong>Memory verse:</strong> decí de memoria Lamentations 3:22-23."],
        claves=["I wake up… I get dressed… (presente simple).", "He wakes up · He has breakfast · He reads a book · He watches TV.",
                "seven o'clock · half past eight · quarter past nine · quarter to eleven.", "Se valora el uso de los cuatro conectores.", "Se valoran las palabras correctas.",
                "Se corrige con el cuadernillo.", "Se valora la fluidez.", "His compassions fail not. They are new every morning: great is thy faithfulness."]),
    28: dict(tipo="mensual", n=7, titulo="Evaluación mensual 7", semanas=(25, 28),
        consignas=["<strong>Recipe:</strong> escribí una receta sencilla con ingredientes y cuatro instrucciones en imperativo.",
                   "<strong>Restaurant:</strong> completá el diálogo: — Can I ___ you? — I'd ___ a sandwich, please. — Anything ___? — How ___ is it?",
                   "<strong>Healthy habits:</strong> escribí cuatro oraciones con always, usually, sometimes y never.",
                   "<strong>Sports:</strong> escribí cinco deportes o actividades.",
                   "<strong>Role play:</strong> jueguen al restaurante usando please, thank you y you're welcome.",
                   "<strong>Memory verse:</strong> decí de memoria Psalm 34:8."],
        claves=["Boil… Add… Mix… Put…", "help · like · else · much.", "I always drink water… I never…", "play football, swim, ride a bike, run, dance.", "Se valora la cortesía y la pronunciación.", "O taste and see that the LORD is good."]),
    32: dict(tipo="anual", n=8, titulo="Integradora anual", semanas=(1, 32),
        consignas=["<strong>About me:</strong> escribí un texto de ocho oraciones sobre vos: nombre, edad, familia, casa, mascota, comida favorita, rutina y algo que sabés hacer.",
                   "<strong>Vocabulary:</strong> escribí cinco palabras de cada grupo: colores, números, comidas, animales, partes del cuerpo.",
                   "<strong>Grammar:</strong> completá: I ___ swim (can) · There ___ two bedrooms · She ___ up at seven (get) · I ___ like fish (no).",
                   "<strong>Christmas:</strong> ordená la historia: The shepherds came · Jesus was born in Bethlehem · Mary and Joseph went to Bethlehem · The wise men followed a star.",
                   "<strong>Noah:</strong> escribí tres oraciones en inglés sobre el arca de Noé.",
                   "<strong>Final project:</strong> presentá tu carpeta «My English year».",
                   "<strong>Oral:</strong> presentación final de dos minutos en inglés.",
                   "<strong>Memory verse:</strong> decí de memoria John 3:16 en inglés."],
        claves=["Se valora el uso de I'm, I have got, I like, I can y el presente simple.", "Se valoran las palabras correctas.", "can · are · gets · don't.",
                "Mary and Joseph went to Bethlehem → Jesus was born in Bethlehem → The shepherds came → The wise men followed a star.",
                "Por ejemplo: Noah built an ark. The animals went in two by two. God sent a rainbow.", "Se valora el orden y la variedad de trabajos.", "Se valora la fluidez y la pronunciación.",
                "For God so loved the world, that he gave his only begotten Son…"]),
}
