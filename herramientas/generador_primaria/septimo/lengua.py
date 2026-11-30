"""Lengua (Prácticas del Lenguaje) · 7.º grado · 32 semanas + anexo «Circuito de lectura anual» (datos para generar.py).

Libros: YA = Yo amo aprender 7 (págs. impresas; PDF = +3) · RP = Ronda de palabras 7 (págs. impresas; PDF = −4).
No se usan, por ser relatos de terror: el capítulo 6 de Yo amo aprender 7 («De monstruos y sombras»), la Ronda 2 de Ronda de palabras
(cuento de terror) ni «La procesión de los cien fantasmas» de la Ronda 1.
«El fantasma de Canterville» sí se usa: es una parodia humorística del cuento de fantasmas, con un final de compasión, oración y perdón.
Circuito de lectura: solo se enlazan textos de dominio público en Wikisource; las biografías se consiguen en librerías o bibliotecas.
Citas bíblicas: Reina-Valera 1960.
"""

MATERIA = dict(
    clave="lengua", archivo="lengua.html", nombre="Lengua", icono="📚",
    titulo="Lengua 7", hero_h1="Lectores con criterio",
    hero_p="Un fantasma que nadie toma en serio, sabios orientales, detectives, cuentos fantásticos, microrrelatos, poesía que juega con la página, teatro, fantasy y mucha gramática: un año para leer con criterio, escribir con claridad y hablar con gracia, porque Dios es el Dios que habla.",
    deco="📚👻🔍",
    paleta=[("#ff6b6b", "#ffe3e3"), ("#9775fa", "#f3f0ff"), ("#40c057", "#ebfbee"), ("#4dabf7", "#e7f5ff"), ("#ff922b", "#fff4e6")],
    intro_texto=[
        "Este año empezamos con un clásico lleno de humor, <em>El fantasma de Canterville</em> de Oscar Wilde, y seguimos con cuentos orientales, policiales, fantásticos y de iniciación, microrrelatos, poesía experimental, teatro y fantasy. Vamos a escribir fanzines, exposiciones, solicitudes, autobiografías, artículos y entrevistas, y a estudiar a fondo la oración: el sujeto, el predicado y todos sus complementos.",
        "Dios es un Dios que habla: creó el mundo con su Palabra, se dio a conocer en la Biblia y en Jesús, «el Verbo» (Juan 1:1). Por eso leer con atención, pensar con criterio y escribir con claridad es una manera de amar a Dios con la mente y de servir a los demás. Al final encontrás el <a href=\"#lectura\">📖 Circuito de lectura anual</a>.",
    ],
    rutina=("<p>El año tiene <strong>32 semanas</strong>. En Lengua conviene trabajar <strong>un rato todos los días</strong>:</p>\n<ol>\n"
            "<li><strong>Todos los días:</strong> 30 minutos de <strong>lectura libre</strong> del libro del <a href=\"#lectura\">circuito de lectura</a> del mes.</li>\n"
            "<li><strong>Lunes y martes:</strong> leer «📖 Para leer», las páginas del libro y mirar el video.</li>\n"
            "<li><strong>Miércoles y jueves:</strong> hacer las «✏️ Actividades»: planificar, escribir un borrador, revisar y pasar en limpio.</li>\n"
            "<li><strong>Viernes:</strong> responder «📝 Para escribir en la carpeta» y conversar la «🕊️ Mirada bíblica».</li>\n</ol>\n"
            "<p>Al escribir, seguí siempre tres pasos: <strong>planificar</strong>, <strong>escribir un borrador</strong> y <strong>revisar</strong> (ortografía, puntuación, coherencia) antes de pasarlo en limpio. Tené a mano un diccionario.</p>"),
    anteojos=["El humor, la imaginación, la belleza de la poesía, el misterio bien resuelto y el don de contar historias",
              "La mentira, la burla que humilla, la manipulación de la publicidad y las palabras que hieren en las redes",
              "Jesús, la Palabra hecha carne, que redime también nuestra manera de hablar y escribir",
              "Usar las palabras para edificar, informar con verdad, interceder por otros y anunciar el Evangelio"],
    unidades=[
        dict(id="u1", titulo="Un clásico con humor", corto="Canterville",
             resumen="El fantasma de Canterville de Oscar Wilde: la parodia, el humor, la ironía, los puntos de vista, la publicidad y el fanzine.",
             versiculo=("El corazón alegre constituye buen remedio", "Proverbios 17:22"),
             semanas=list(range(1, 7))),
        dict(id="u2", titulo="Palabras bajo la lupa y misterios", corto="Palabras y misterios",
             resumen="Puntuación, sustantivos, verbos, familias de palabras, el cuento tradicional oriental, la coherencia y la cohesión, la exposición oral y el policial.",
             versiculo=("Gloria de Dios es encubrir un asunto; Pero honra del rey es escudriñarlo", "Proverbios 25:2"),
             semanas=list(range(7, 13))),
        dict(id="u3", titulo="Mundos fantásticos y textos breves", corto="Fantásticos y breves",
             resumen="Adjetivos, sujeto y predicado, predicativos, el cuento fantástico, los verbos, el texto expositivo, el microrrelato y la poesía experimental.",
             versiculo=("Las palabras de los sabios escuchadas en quietud, son mejores que el clamor del señor entre los necios", "Eclesiastés 9:17"),
             semanas=list(range(13, 20))),
        dict(id="u4", titulo="Crecer y representar", corto="Iniciación y teatro",
             resumen="Los complementos del verbo, la solicitud, el relato de iniciación, la autobiografía, el teatro, la voz pasiva y el artículo enciclopédico.",
             versiculo=("Cuando yo era niño, hablaba como niño… mas cuando ya fui hombre, dejé lo que era de niño", "1 Corintios 13:11"),
             semanas=list(range(20, 27))),
        dict(id="u5", titulo="Fantasy y camino a la secundaria", corto="Fantasy y secundaria",
             resumen="El fantasy, el adverbio, la entrevista, la historia de la lengua, las técnicas de estudio, la antología, las fuentes en internet y la feria del libro.",
             versiculo=("Procura con diligencia presentarte a Dios aprobado, como obrero que no tiene de qué avergonzarse", "2 Timoteo 2:15"),
             semanas=list(range(27, 33))),
    ],
    notas=[
        "<strong>Yo amo aprender 7</strong> · Ministerio de Educación de la Ciudad de Buenos Aires, 2026. Libro principal, de distribución gratuita. Se citan las páginas del libro impreso; el enlace abre el PDF en esa página. No usamos el capítulo 6 («De monstruos y sombras»), por ser de relatos de terror.",
        "<strong>Ronda de palabras 7</strong> · Kapelusz. Complemento con cuentos orientales, fantásticos, microrrelatos, poesía, relato de iniciación, teatro, fantasy, gramática, ortografía y técnicas de estudio. No usamos la Ronda 2 (cuento de terror) ni «La procesión de los cien fantasmas».",
        "<strong>El fantasma de Canterville</strong> · Lo leemos porque es una <em>parodia</em>: Wilde se ríe de los cuentos de miedo. El fantasma termina asustado por la familia, y la historia se resuelve con la compasión, la oración y el perdón de Virginia.",
        "<strong>Diseño Curricular · 7.º grado</strong> y <strong>NAP</strong> de Lengua: los temas de esta planificación siguen los dos documentos.",
        "<strong>Circuito de lectura</strong> · Los textos de dominio público se enlazan en <a href=\"https://es.wikisource.org\" target=\"_blank\" rel=\"noopener\">Wikisource</a>, una biblioteca libre que permite descargarlos en PDF o EPUB. Las biografías tienen derechos de autor vigentes: se consiguen en librerías cristianas, bibliotecas o prestadas.",
        "<strong>Biblia</strong> · Las citas siguen la versión Reina-Valera 1960.",
        "<strong>Videos</strong> · Son públicos en YouTube. <strong>Conviene que un adulto los mire antes.</strong>",
        "<strong>Imágenes</strong> · Vienen de Wikimedia Commons. Si alguna no carga, el recuadro ofrece buscarla en Google Imágenes.",
    ],
)

S = {}


def sem(titulo, tema, libro, leer, recordar, actividades, carpeta, videos, biblia):
    return dict(titulo=titulo, tema=tema, libro=libro, leer=leer, recordar=recordar, actividades=actividades,
                carpeta=carpeta, videos=videos, biblia=biblia)


def bib(ref, titulo, texto, conversar):
    return dict(ref=ref, titulo=titulo, texto=texto, conversar=conversar)


# ---------------------------------------------------------------- Unidad 1 · Un clásico con humor
S[1] = sem("Un fantasma en apuros", "El fantasma de Canterville (I): la familia Otis compra un castillo embrujado",
    [("YA", 8, 13)],
    ["En <em>El fantasma de Canterville</em> (1887), el escritor irlandés <strong>Oscar Wilde</strong> cuenta qué pasa cuando una familia norteamericana muy práctica, los <strong>Otis</strong>, compra un viejo castillo inglés donde hace trescientos años vive un fantasma, sir Simon de Canterville. Les advierten del peligro, pero ellos no creen en fantasmas.",
     "Cuando aparece una mancha de sangre en el piso, el hijo mayor la limpia con un quitamanchas «de marca»; cuando el fantasma arrastra cadenas, el señor Otis le ofrece un lubricante. Es una <strong>parodia</strong>: Wilde imita los cuentos de miedo para reírse de ellos. El que termina asustado… ¡es el fantasma!"],
    ["Parodia: imitar un género para reírse de él.", "Personajes: la familia Otis y sir Simon, el fantasma.", "Contraste: lo práctico (moderno) frente a lo tradicional (antiguo)."],
    ["Leé el comienzo de la novela y armá una <strong>ficha de personajes</strong> de la familia Otis.",
     "Hacé un <strong>cuadro comparativo</strong>: ¿cómo se comporta un fantasma «de terror» y cómo se comporta sir Simon?",
     "Subrayá tres frases que te hayan causado gracia y explicá por qué."],
    ["¿Quiénes son los Otis y qué compran?", "¿Por qué decimos que la novela es una parodia?", "¿Qué hace la familia frente a la mancha y las cadenas?"],
    ["U1XMrhdyDJc"],
    bib("Proverbios 17:22 · Eclesiastés 3:4", "El corazón alegre",
        ["La Biblia valora el buen humor: “El corazón alegre constituye buen remedio; Mas el espíritu triste seca los huesos” (Proverbios 17:22).",
         "“Tiempo de llorar, y tiempo de reír; tiempo de endechar, y tiempo de bailar” (Eclesiastés 3:4). Reírse juntos, sin burlarse de nadie, une a una familia."],
        "¿Qué cosas hacen reír a tu familia?"))

S[2] = sem("¿Quién asusta a quién?", "El fantasma de Canterville (II): los encuentros con el fantasma, la casona y el otro fantasma",
    [("YA", 14, 21)],
    ["Sir Simon prepara sus apariciones como un actor: ensaya disfraces y nombres terribles. Pero cada vez fracasa: los mellizos Otis le tienden trampas, le tiran almohadas y le arman un «fantasma» falso con un nabo y una sábana que lo hace huir de miedo.",
     "El humor nace de la <strong>inversión</strong>: lo que esperábamos (que el fantasma asuste) sucede al revés. También aparece la <strong>descripción</strong> de la casona: pasillos, tapices, armaduras, la biblioteca. Las descripciones crean el <strong>ambiente</strong> del relato."],
    ["Humor por inversión: sucede lo contrario de lo esperado.", "La descripción crea el ambiente.", "Los mellizos: travesuras que dan vuelta la historia."],
    ["Dibujá un <strong>plano de la casona</strong> de Canterville con los lugares que se mencionan.",
     "Escribí una <strong>descripción</strong> de un lugar de tu casa como si fuera un castillo misterioso… pero con humor.",
     "Conversá en familia: ¿las travesuras de los mellizos son graciosas o crueles? ¿Dónde está el límite?"],
    ["¿Por qué fracasa sir Simon cada vez que quiere asustar?", "¿Qué es el humor por inversión? Dá un ejemplo de la novela.", "¿Para qué sirven las descripciones en un relato?"],
    ["8gQumJnl4mo"],
    bib("Efesios 4:29 · Proverbios 26:18-19", "Que no salga de vuestra boca palabra corrompida",
        ["El humor es un don, pero la burla que humilla lastima: “Como el que enloquece, y echa llamas y saetas y muerte, Tal es el hombre que engaña a su amigo, Y dice: Ciertamente lo hice por broma” (Proverbios 26:18-19).",
         "“Ninguna palabra corrompida salga de vuestra boca, sino la que sea buena para la necesaria edificación” (Efesios 4:29)."],
        "¿Cómo se distingue una broma divertida de una que lastima?"))

S[3] = sem("Publicidad y puntos de vista", "La estrategia publicitaria en la novela; los puntos de vista y el narrador",
    [("YA", 22, 25)],
    ["Cuando Washington Otis limpia la mancha, nombra con orgullo el producto: «el Quitamanchas Campeón Pinkerton». Wilde se burla de la <strong>publicidad</strong>, que quiere convencernos de que un producto resuelve cualquier problema. La publicidad usa <strong>recursos persuasivos</strong>: eslóganes, imágenes atractivas, exageraciones, personajes famosos.",
     "Una misma historia cambia según quién la cuente: el <strong>punto de vista</strong>. El narrador de Canterville está afuera de la historia y se ríe de los personajes; pero si la contara sir Simon, sería la historia de un pobre artista incomprendido."],
    ["Publicidad: busca persuadir para que compremos.", "Recursos: eslogan, imagen, exageración, famosos.", "Punto de vista: quién mira y cuenta la historia."],
    ["Inventá una <strong>publicidad</strong> del «Quitamanchas Campeón Pinkerton» con eslogan e imagen.",
     "Reescribí una escena de la novela desde el <strong>punto de vista del fantasma</strong>, en primera persona.",
     "Analizá con tu familia tres publicidades reales: ¿qué prometen? ¿Es verdad?"],
    ["¿Qué recursos usa la publicidad para convencer?", "¿Por qué Wilde se burla de la publicidad?", "¿Qué cambia si la historia la cuenta el fantasma?"],
    ["hxC1uZxnSSQ", "5I7RyLjwMbQ"],
    bib("Proverbios 14:15 · 1 Tesalonicenses 5:21", "Examinadlo todo",
        ["“El simple todo lo cree; Mas el avisado mira bien sus pasos” (Proverbios 14:15).",
         "“Examinadlo todo; retened lo bueno” (1 Tesalonicenses 5:21). Leer con criterio también es leer publicidades con criterio."],
        "¿Alguna vez compraste algo por una publicidad y te desilusionó?"))

S[4] = sem("Virginia y el fantasma", "El fantasma de Canterville (III): el destino del fantasma y los recursos literarios",
    [("YA", 26, 35)],
    ["Virginia, la hija de quince años de los Otis, es la única que siente <strong>compasión</strong> por el fantasma. Sir Simon le cuenta que está cansado, que hace trescientos años que no duerme y que quiere descansar en el Jardín de la Muerte. Una antigua profecía dice que eso solo será posible si una niña ora por él y llora por sus pecados.",
     "Wilde usa muchos <strong>recursos literarios</strong>: la <strong>comparación</strong> (como…), la <strong>metáfora</strong> (decir una cosa por otra), la <strong>personificación</strong> (dar cualidades humanas a lo que no las tiene), la <strong>hipérbole</strong> (exageración) y la <strong>ironía</strong>."],
    ["Virginia: la compasión cambia la historia.", "Recursos: comparación, metáfora, personificación, hipérbole.", "La profecía: una oración y unas lágrimas."],
    ["Buscá en el texto un ejemplo de cada recurso literario y copialo en un <strong>cuadro</strong>.",
     "Escribí una <strong>carta de Virginia</strong> a una amiga contando su conversación con el fantasma.",
     "Repasá las semanas 1 a 4 para la evaluación."],
    ["¿Qué siente Virginia por el fantasma? ¿Por qué es distinta de su familia?", "¿Qué dice la profecía?", "Escribí una metáfora y una personificación propias."],
    ["h29tgI_zDOY", "vunzhUk5hsg"],
    bib("Santiago 5:16 · 1 Timoteo 2:1", "La oración eficaz del justo puede mucho",
        ["Virginia acepta orar por el fantasma. La Biblia nos anima a interceder por otros: “orad unos por otros… La oración eficaz del justo puede mucho” (Santiago 5:16).",
         "“Exhorto ante todo, a que se hagan rogativas, oraciones, peticiones y acciones de gracias, por todos los hombres” (1 Timoteo 2:1)."],
        "¿Por quién podrías orar esta semana, aunque no sea fácil?"))

S[5] = sem("Un final con almendros en flor", "El fantasma de Canterville (IV): el final, la ironía y la vida de Oscar Wilde",
    [("YA", 36, 41)],
    ["Virginia desaparece y, a medianoche, vuelve con un cofre de joyas: acompañó al fantasma, oró por él y sir Simon pudo descansar al fin. El viejo almendro seco del jardín florece. Virginia dice que el fantasma le hizo ver «qué es la vida, qué significa la muerte y por qué el amor es más fuerte que las dos».",
     "La <strong>ironía</strong> consiste en decir algo dando a entender lo contrario, o en que pase lo opuesto a lo que se espera. <strong>Oscar Wilde</strong> (1854-1900) fue un escritor famoso por su ingenio. Tuvo una vida difícil y sufrió la cárcel; en sus últimos años escribió sobre el sufrimiento y, poco antes de morir, pidió ser bautizado."],
    ["El amor es más fuerte que la muerte: el tema del final.", "Ironía: decir lo contrario de lo que se quiere dar a entender.", "Oscar Wilde: ingenio, humor y una vida con sufrimiento."],
    ["Escribí una <strong>ficha biográfica</strong> de Oscar Wilde.",
     "Buscá tres ejemplos de ironía en la novela y explicalos.",
     "<strong>Lección oral:</strong> contá el final de la novela en dos minutos y explicá su mensaje."],
    ["¿Cómo termina la historia del fantasma?", "¿Qué significa que «el amor es más fuerte» que la vida y la muerte?", "Explicá con tus palabras qué es la ironía."],
    ["Y3PSDCFiZaY", "H3DUsYjWp6E"],
    bib("Cantares 8:6 · 1 Corintios 15:55-57", "Fuerte es como la muerte el amor",
        ["“Porque fuerte es como la muerte el amor” (Cantares 8:6). En la cruz, el amor de Cristo venció a la muerte para siempre.",
         "“¿Dónde está, oh muerte, tu aguijón? ¿Dónde, oh sepulcro, tu victoria?… Mas gracias sean dadas a Dios, que nos da la victoria por medio de nuestro Señor Jesucristo” (1 Corintios 15:55, 57)."],
        "¿Por qué los cristianos no le tenemos miedo a la muerte?"))

S[6] = sem("Nuestro fanzine", "Escribir y publicar un fanzine sobre El fantasma de Canterville",
    [("YA", 42, 43)],
    ["Un <strong>fanzine</strong> es una revista casera, hecha por aficionados (<em>fans</em>), con artículos, dibujos, historietas, entrevistas imaginarias y recomendaciones. Se arma con papel, tijera, pegamento y fotocopias, o en la computadora.",
     "Para armar un fanzine sobre la novela, primero se <strong>planifican</strong> las secciones: una reseña, una entrevista al fantasma, una historieta, una publicidad paródica, datos sobre Wilde. Después se escriben los textos, se revisan y se diseña cada página."],
    ["Fanzine: revista hecha por aficionados.", "Secciones: reseña, entrevista, historieta, publicidad, datos.", "Planificar → escribir → revisar → diseñar."],
    ["Armá un <strong>fanzine</strong> de ocho páginas (una hoja A4 doblada) sobre <em>El fantasma de Canterville</em>.",
     "Escribí una <strong>entrevista imaginaria</strong> a sir Simon para tu fanzine.",
     "Regalá una copia a un familiar o amigo y pedile su opinión."],
    ["¿Qué es un fanzine?", "¿Qué secciones tiene el tuyo?", "¿Qué fue lo más divertido de armarlo?"],
    ["489asYNkelw", "E0gPJSHYps8"],
    bib("Colosenses 3:17 · Éxodo 35:35", "Hacedlo todo en el nombre del Señor",
        ["Dios dio a los artesanos del tabernáculo “sabiduría de corazón, para que hagan toda obra de arte y de diseño” (Éxodo 35:35). La creatividad viene de Él.",
         "“Todo lo que hacéis, sea de palabra o de hecho, hacedlo todo en el nombre del Señor Jesús” (Colosenses 3:17)."],
        "¿Qué talento creativo te gustaría usar para Dios?"))

# ---------------------------------------------------------------- Unidad 2 · Palabras bajo la lupa y misterios
S[7] = sem("Textos bajo la lupa", "La puntuación, los sustantivos y los verbos",
    [("YA", 44, 49)],
    ["Los signos de <strong>puntuación</strong> organizan el texto: el <strong>punto</strong> cierra oraciones y párrafos; la <strong>coma</strong> separa elementos de una enumeración, encierra aclaraciones y separa el vocativo; los <strong>dos puntos</strong> anuncian una enumeración o una cita; las <strong>rayas</strong> marcan el diálogo.",
     "Los <strong>sustantivos</strong> nombran seres, objetos, lugares e ideas: pueden ser comunes o propios, concretos o abstractos, individuales o colectivos. Los <strong>verbos</strong> expresan acciones, estados o procesos y varían en persona, número, tiempo y modo."],
    ["Punto, coma, dos puntos, raya de diálogo.", "Sustantivos: comunes/propios, concretos/abstractos, individuales/colectivos.", "Verbos: persona, número, tiempo y modo."],
    ["Resolvé las actividades de «Textos bajo la lupa» del libro.",
     "Copiá un párrafo de Canterville sin puntuación y pedile a un familiar que lo puntúe. Comparen con el original.",
     "Buscá en un salmo diez sustantivos y clasificalos."],
    ["Escribí una oración con una enumeración y otra con una aclaración entre comas.", "Clasificá: Virginia, fantasma, miedo, familia, castillo.", "Conjugá el verbo «cantar» en presente, pretérito y futuro."],
    ["LvL5v4OR4KQ", "p0eyWoajuP8"],
    bib("Mateo 12:36-37 · Proverbios 25:11", "Manzana de oro con figuras de plata",
        ["“Manzana de oro con figuras de plata Es la palabra dicha como conviene” (Proverbios 25:11). Hasta una coma bien puesta ayuda a decir las cosas como conviene.",
         "Jesús enseñó que daremos cuenta de toda palabra que hablemos (Mateo 12:36)."],
        "¿Por qué es importante escribir con claridad?"))

S[8] = sem("Familias y campos de palabras", "Familias de palabras y campo semántico",
    [("YA", 50, 53)],
    ["Una <strong>familia de palabras</strong> está formada por palabras que comparten la misma raíz: <em>mar, marino, marinero, marea, submarino</em>. Conocer la raíz ayuda a entender palabras nuevas y a escribirlas bien.",
     "Un <strong>campo semántico</strong> agrupa palabras que pertenecen a un mismo tema aunque no compartan la raíz: el campo de «fantasma» incluye <em>espectro, cadenas, aparición, castillo, medianoche, susto</em>. Los escritores eligen palabras de un campo semántico para crear un ambiente."],
    ["Familia de palabras: misma raíz.", "Campo semántico: mismo tema.", "La raíz ayuda a escribir bien (hijo, hija, ahijado)."],
    ["Armá tres <strong>familias de palabras</strong> con al menos cinco palabras cada una (pan, flor, luz).",
     "Armá el <strong>campo semántico</strong> de «casa», de «fe» y de «misterio».",
     "Repasá las semanas 5 a 8 para la evaluación."],
    ["¿Qué diferencia hay entre familia de palabras y campo semántico?", "Escribí la familia de «libro».", "Escribí el campo semántico de «escuela de la vida» (aprender, enseñar…)."],
    ["Y3b9bEeHuxE"],
    bib("Juan 15:5 · Efesios 3:14-15", "De quien toma nombre toda familia",
        ["Las palabras de una familia comparten la raíz; los cristianos compartimos una raíz: Cristo. “Yo soy la vid, vosotros los pámpanos” (Juan 15:5).",
         "Pablo ora al Padre “de quien toma nombre toda familia en los cielos y en la tierra” (Efesios 3:14-15)."],
        "¿Qué tienen en común las personas de la familia de Dios?"))

S[9] = sem("La almohada maravillosa", "El cuento tradicional oriental: «La almohada maravillosa»",
    [("RP", 9, 10), ("RP", 14, 15)],
    ["Los <strong>cuentos tradicionales orientales</strong> vienen de China, Japón o la India y se transmitieron de boca en boca durante siglos. Suelen tener sabios, emperadores, viajeros y objetos mágicos, y dejan una <strong>enseñanza</strong>.",
     "En «La almohada maravillosa», un joven que sueña con riquezas y honores recibe de un sabio una almohada. Al dormirse, vive en sueños toda una vida de éxitos, poder y también desgracias. Al despertar descubre que pasó muy poco tiempo… y comprende que la ambición no da la felicidad."],
    ["Cuento tradicional: anónimo, oral, con enseñanza.", "Personajes típicos: sabios, emperadores, viajeros.", "Tema: la vanidad de la ambición."],
    ["Leé el cuento y armá una <strong>secuencia narrativa</strong> con los hechos principales.",
     "Escribí qué <strong>enseñanza</strong> deja el cuento y comparala con Eclesiastés 2:10-11.",
     "Contá el cuento oralmente a un familiar más chico."],
    ["¿Qué características tienen los cuentos tradicionales orientales?", "¿Qué le pasa al joven al dormir sobre la almohada?", "¿Qué enseñanza deja el cuento?"],
    ["DIDgfJ0lW7Y"],
    bib("Eclesiastés 2:10-11 · Mateo 16:26", "Todo era vanidad",
        ["Salomón tuvo todo lo que quiso y concluyó: “Miré yo luego todas las obras que habían hecho mis manos… y he aquí, todo era vanidad y aflicción de espíritu” (Eclesiastés 2:11).",
         "Jesús preguntó: “¿qué aprovechará al hombre, si ganare todo el mundo, y perdiere su alma?” (Mateo 16:26)."],
        "¿Qué cosas dan verdadera felicidad?"))

S[10] = sem("Textos que se entienden", "Coherencia, cohesión y conectores; la exposición oral; la coma; hiperónimos",
    [("RP", 16, 23)],
    ["Un texto es <strong>coherente</strong> cuando tiene un tema claro y sus ideas siguen un orden lógico. Es <strong>cohesivo</strong> cuando sus partes están bien conectadas: con <strong>conectores</strong> (además, sin embargo, por eso, finalmente), con <strong>sinónimos</strong> e <strong>hiperónimos</strong> (palabras generales: «flor» es hiperónimo de rosa, margarita y jazmín) para no repetir.",
     "Una <strong>exposición oral</strong> explica un tema a un público. Se prepara: se investiga, se organiza en introducción, desarrollo y cierre, se arma un apoyo visual y se ensaya. Al hablar, conviene mirar al público, hablar claro y no leer todo."],
    ["Coherencia: tema y orden · cohesión: conexión.", "Conectores, sinónimos e hiperónimos evitan repeticiones.", "Exposición oral: introducción, desarrollo y cierre."],
    ["Resolvé las actividades de la Ronda 1 sobre coherencia, coma e hiperónimos.",
     "Prepará una <strong>exposición oral</strong> de tres minutos sobre los cuentos orientales y presentala a tu familia.",
     "Reescribí un párrafo con repeticiones usando sinónimos, hiperónimos y pronombres."],
    ["¿Qué diferencia hay entre coherencia y cohesión?", "Escribí tres conectores y un ejemplo de cada uno.", "¿Qué es un hiperónimo? Dá dos ejemplos."],
    ["1b4zfLc5M54", "WdXySDUDgr4"],
    bib("1 Corintios 14:9, 33 · Nehemías 8:8", "Ponían el sentido",
        ["Cuando Esdras leyó la Ley al pueblo, los levitas “leían en el libro de la ley de Dios claramente, y ponían el sentido, de modo que entendiesen la lectura” (Nehemías 8:8).",
         "“Si por la lengua no diereis palabra bien comprensible, ¿cómo se entenderá lo que decís?” (1 Corintios 14:9)."],
        "¿Por qué es importante explicar con claridad?"))

S[11] = sem("¿Quién lo hizo?", "El cuento policial: el crimen, el detective, las pistas y el género",
    [("YA", 54, 64)],
    ["El <strong>policial de enigma</strong> plantea un misterio (un robo, una desaparición) y un <strong>detective</strong> que lo resuelve observando <strong>pistas</strong> y razonando. El lector también intenta adivinar quién fue. Al final, el detective explica cómo llegó a la verdad.",
     "Los elementos del policial son: el <strong>hecho misterioso</strong>, el <strong>investigador</strong>, los <strong>sospechosos</strong>, las <strong>pistas</strong> (algunas falsas) y la <strong>resolución</strong>. Edgar Allan Poe inventó el género con el detective Dupin; después vinieron Sherlock Holmes (Arthur Conan Doyle) y Hércules Poirot (Agatha Christie)."],
    ["Policial de enigma: misterio, detective, pistas, resolución.", "Pistas verdaderas y falsas.", "Detectives famosos: Dupin, Holmes, Poirot, el padre Brown."],
    ["Leé los textos policiales del libro y armá un <strong>tablero de detective</strong> con sospechosos y pistas.",
     "Hacé un <strong>cuadro</strong> con los elementos del policial en el cuento leído.",
     "Jugá con tu familia a un <strong>misterio casero</strong>: alguien esconde un objeto y deja pistas escritas."],
    ["¿Qué elementos tiene un cuento policial?", "¿Cómo razona un detective?", "¿Qué diferencia hay entre una pista verdadera y una falsa?"],
    ["WsUBKW0a_aY", "MGbINCXwohI"],
    bib("Proverbios 18:17 · Deuteronomio 19:15", "Por dos o tres testigos",
        ["“Justo parece el primero que aboga por su causa; Pero viene su adversario, y le descubre” (Proverbios 18:17). Hay que escuchar todas las versiones.",
         "La ley de Moisés pedía pruebas antes de condenar: “por el testimonio de dos o tres testigos se mantendrá la acusación” (Deuteronomio 19:15)."],
        "¿Por qué no hay que juzgar a alguien sin pruebas?"))

S[12] = sem("Misterios y sabios", "Misterio en el arte y «El sabio Feng»: escribir un cuento policial",
    [("YA", 65, 71)],
    ["Los misterios también aparecen en el arte: cuadros robados, falsificaciones, mensajes escondidos en pinturas. En el libro vas a leer sobre <strong>misterios en el arte</strong> y un cuento con un detective oriental, el sabio Feng, que resuelve los casos con paciencia y observación.",
     "Para escribir un policial, primero se piensa el <strong>final</strong> (quién fue y cómo), y después se esconden las pistas a lo largo del relato para que el lector pueda descubrirlo… pero no demasiado rápido."],
    ["Para escribir un policial: pensar primero la solución.", "Esconder pistas a lo largo del relato.", "El detective explica su razonamiento al final."],
    ["Escribí tu propio <strong>cuento policial</strong> (una o dos carillas) con un detective, tres sospechosos y cuatro pistas.",
     "Leelo en voz alta a tu familia sin el final: ¿alguien descubre al culpable?",
     "Repasá las semanas 1 a 12 para la integradora del trimestre."],
    ["¿Qué hay que pensar primero al escribir un policial? ¿Por qué?", "¿Qué características tiene el sabio Feng?", "Copiá el comienzo de tu cuento policial."],
    ["MGbINCXwohI"],
    bib("Lucas 8:17 · Números 32:23", "Nada hay oculto que no haya de ser manifestado",
        ["Jesús dijo: “Porque nada hay oculto, que no haya de ser manifestado; ni escondido, que no haya de ser conocido, y de salir a luz” (Lucas 8:17).",
         "“Sabed que vuestro pecado os alcanzará” (Números 32:23). Pero quien confiesa, encuentra perdón (1 Juan 1:9)."],
        "¿Por qué es mejor confesar un error que esconderlo?"))

# ---------------------------------------------------------------- Unidad 3 · Mundos fantásticos y textos breves
S[13] = sem("Sujeto y predicado", "Los adjetivos; la oración: sujeto expreso y tácito, núcleos y modificadores",
    [("YA", 72, 77)],
    ["Los <strong>adjetivos</strong> acompañan al sustantivo y expresan cualidades (calificativos) o lo precisan (numerales, posesivos). Concuerdan con el sustantivo en género y número.",
     "La <strong>oración</strong> tiene dos partes: el <strong>sujeto</strong> (de quién se habla) y el <strong>predicado</strong> (lo que se dice del sujeto). El núcleo del sujeto es un sustantivo o pronombre y el del predicado, un verbo. Cuando el sujeto no está escrito pero se reconoce por el verbo, es <strong>tácito</strong>: «Leímos el cuento» (nosotros)."],
    ["Adjetivo: concuerda en género y número.", "Sujeto: de quién se habla · predicado: qué se dice.", "Sujeto tácito: se reconoce por el verbo."],
    ["Resolvé las actividades del libro sobre adjetivos y sujeto.",
     "Analizá diez oraciones de un salmo: marcá sujeto y predicado y sus núcleos.",
     "Escribí cinco oraciones con sujeto tácito y reponé el sujeto entre paréntesis."],
    ["Marcá sujeto y predicado: «El viejo fantasma arrastraba sus cadenas».", "¿Qué es el sujeto tácito? Dá un ejemplo.", "Escribí tres adjetivos para «castillo» y concordalos en plural."],
    ["hyutwj9Kq1s", "a5nsoiUSmK8"],
    bib("Juan 1:1, 14 · Hebreos 1:1-2", "El Verbo era Dios",
        ["“En el principio era el Verbo, y el Verbo era con Dios, y el Verbo era Dios… Y aquel Verbo fue hecho carne, y habitó entre nosotros” (Juan 1:1, 14).",
         "Así como el verbo es el núcleo del predicado, Jesús es el centro de todo lo que Dios quiso decirnos (Hebreos 1:1-2)."],
        "¿Por qué Juan llama «el Verbo» a Jesús?"))

S[14] = sem("Predicativos y concordancia", "El predicativo subjetivo; la concordancia entre sujeto y verbo",
    [("YA", 78, 81)],
    ["Con verbos como <em>ser</em>, <em>estar</em>, <em>parecer</em>, el predicado dice cómo es o cómo está el sujeto: «Virginia era <strong>valiente</strong>». Esa palabra es el <strong>predicativo subjetivo</strong>: concuerda con el núcleo del sujeto en género y número.",
     "El sujeto y el verbo deben <strong>concordar</strong> en persona y número: «Los mellizos <strong>preparaban</strong> trampas» (no «preparaba»). Los errores de concordancia son muy comunes cuando el sujeto está lejos del verbo o es colectivo."],
    ["Predicativo subjetivo: cualidad del sujeto a través del verbo.", "Concuerda con el núcleo del sujeto.", "Sujeto y verbo concuerdan en persona y número."],
    ["Resolvé las actividades del libro.",
     "Escribí cinco oraciones con predicativo subjetivo sobre personajes de la Biblia (David era valiente…).",
     "Corregí la concordancia de oraciones con errores que te dicte un adulto."],
    ["Marcá el predicativo: «La casona parecía abandonada».", "Corregí: «La familia de los Otis llegaron al castillo».", "¿Con qué concuerda el predicativo subjetivo?"],
    ["DIimMyZ4_ZA", "SXe1cAVJuUw"],
    bib("Amós 3:3 · Filipenses 2:2", "Sintiendo lo mismo",
        ["Como el sujeto y el verbo, la familia de Dios vive en concordancia: “completad mi gozo, sintiendo lo mismo, teniendo el mismo amor, unánimes, sintiendo una misma cosa” (Filipenses 2:2).",
         "“¿Andarán dos juntos, si no estuvieren de acuerdo?” (Amós 3:3)."],
        "¿En qué cosas tu familia «concuerda» y en cuáles le cuesta?"))

S[15] = sem("Lo imposible en lo cotidiano", "El cuento fantástico: «Nunca me gustó viajar»",
    [("RP", 40, 47)],
    ["En el <strong>cuento fantástico</strong>, en un mundo que parece real y cotidiano aparece algo extraño, imposible de explicar. El personaje (y el lector) duda: ¿pasó de verdad o lo imaginó? Esa <strong>vacilación</strong> es la clave del género. Es distinto del maravilloso, donde lo mágico es normal (como en los cuentos de hadas).",
     "En «Nunca me gustó viajar», lo extraño irrumpe en un viaje común y corriente. Mientras leés, prestá atención al momento exacto en que aparece lo inexplicable y a cómo reacciona el narrador."],
    ["Fantástico: lo imposible irrumpe en lo cotidiano.", "Vacilación: ¿es real o no?", "Maravilloso: lo mágico es normal en ese mundo."],
    ["Leé el cuento y marcá el <strong>momento en que aparece lo extraño</strong>.",
     "Armá un <strong>cuadro comparativo</strong> entre cuento fantástico, maravilloso y policial.",
     "Escribí otro final para el cuento."],
    ["¿Qué diferencia hay entre el cuento fantástico y el maravilloso?", "¿Qué hecho extraño ocurre en el cuento?", "¿Qué es la vacilación?"],
    ["qXg_6CDiB8g", "jcQv29IPZ-E"],
    bib("2 Corintios 4:18 · Hebreos 11:3", "Las cosas que no se ven",
        ["La literatura fantástica juega con lo inexplicable. La fe nos recuerda que la realidad es más grande que lo que vemos: “no mirando nosotros las cosas que se ven, sino las que no se ven; pues las cosas que se ven son temporales, pero las que no se ven son eternas” (2 Corintios 4:18).",
         "“Por la fe entendemos haber sido constituido el universo por la palabra de Dios” (Hebreos 11:3)."],
        "¿Qué diferencia hay entre la fantasía de un cuento y la fe en Dios?"))

S[16] = sem("Verbos y textos que explican", "Verbos regulares e irregulares, los pretéritos; el texto expositivo; monosílabos y conectores temporales",
    [("RP", 48, 55)],
    ["Los <strong>verbos regulares</strong> mantienen la raíz al conjugarse (<em>cantar: canto, canté</em>); los <strong>irregulares</strong> la cambian (<em>tener: tengo, tuve</em>; <em>ir: voy, fui</em>). En la narración se usan el <strong>pretérito perfecto simple</strong> (acciones terminadas: <em>llegó</em>) y el <strong>pretérito imperfecto</strong> (descripciones y acciones habituales: <em>llovía</em>).",
     "El <strong>texto expositivo</strong> explica un tema de manera objetiva: tiene introducción, desarrollo y conclusión, y usa definiciones, ejemplos y comparaciones. Los <strong>monosílabos</strong> no llevan tilde (<em>fue, dio, vio, fe</em>), salvo la tilde diacrítica (<em>él/el, tú/tu, sí/si</em>)."],
    ["Regulares mantienen la raíz; irregulares la cambian.", "Perfecto simple (acción) e imperfecto (descripción).", "Monosílabos: sin tilde, salvo la diacrítica."],
    ["Resolvé las actividades de la Ronda 3 sobre verbos, monosílabos y conectores.",
     "Escribí un <strong>texto expositivo</strong> breve sobre los cuentos fantásticos.",
     "Repasá las semanas 13 a 16 para la evaluación."],
    ["Conjugá en pretérito perfecto simple: tener, ir, hacer, decir.", "¿Qué partes tiene un texto expositivo?", "Corregí: «Él fué a ver si el te estaba listo»."],
    ["5cdBwCXKkRw", "kqtTnlpe2Vk"],
    bib("Hebreos 13:8 · Malaquías 3:6", "El mismo ayer, y hoy, y por los siglos",
        ["Los verbos cambian de tiempo, pero Dios no cambia: “Jesucristo es el mismo ayer, y hoy, y por los siglos” (Hebreos 13:8).",
         "“Porque yo Jehová no cambio” (Malaquías 3:6)."],
        "¿Por qué te da seguridad que Dios no cambie?"))

S[17] = sem("Historias en pocas palabras", "El microrrelato: brevedad, sorpresa y sugerencia",
    [("RP", 56, 63)],
    ["El <strong>microrrelato</strong> es un cuento brevísimo, de unas pocas líneas. Cuenta una historia completa con muy pocas palabras: por eso <strong>sugiere</strong> más de lo que dice, y el lector completa lo que falta. Suele tener un <strong>título</strong> importante y un <strong>final sorpresivo</strong>.",
     "Escritoras como Ana María Shua y escritores como Augusto Monterroso son maestros del género. Escribir microrrelatos es un buen ejercicio para elegir cada palabra con cuidado."],
    ["Microrrelato: brevedad, sugerencia y sorpresa.", "El título forma parte de la historia.", "El lector completa lo que falta."],
    ["Leé los microrrelatos de la Ronda 4 y explicá qué <strong>sugiere</strong> cada uno.",
     "Escribí cinco <strong>microrrelatos</strong> de no más de 50 palabras cada uno.",
     "Escribí una parábola de Jesús en forma de microrrelato."],
    ["¿Qué características tiene un microrrelato?", "¿Por qué el título es tan importante?", "Copiá tu mejor microrrelato."],
    ["vn5f7vPaTgQ", "1eXXpw66l4A"],
    bib("Proverbios 10:19 · Eclesiastés 5:2", "Sean pocas tus palabras",
        ["“En las muchas palabras no falta pecado; Mas el que refrena sus labios es prudente” (Proverbios 10:19).",
         "“Dios está en el cielo, y tú sobre la tierra; por tanto, sean pocas tus palabras” (Eclesiastés 5:2). Las parábolas de Jesús eran breves y profundas."],
        "¿Qué parábola de Jesús te parece un «microrrelato» perfecto?"))

S[18] = sem("Oraciones y redes", "Oración bimembre y unimembre; escribir en redes sociales; etimología y abreviaturas",
    [("RP", 64, 71)],
    ["La <strong>oración bimembre</strong> tiene sujeto y predicado. La <strong>unimembre</strong> no se puede dividir: «¡Qué lindo día!», «Llueve», «Prohibido fumar». Se usan mucho en títulos, carteles y mensajes.",
     "En las <strong>redes sociales</strong> escribimos rápido y con abreviaturas, pero lo que publicamos queda y lo leen muchos. Conviene pensar antes de escribir: ¿es verdad?, ¿es amable?, ¿es necesario? Las <strong>abreviaturas</strong> correctas (Sr., Dra., pág.) llevan punto; la <strong>etimología</strong> estudia el origen de las palabras."],
    ["Bimembre: sujeto + predicado · unimembre: no se divide.", "En redes: verdad, amabilidad, necesidad.", "Etimología: origen de las palabras."],
    ["Resolvé las actividades de la Ronda 4.",
     "Escribí un <strong>decálogo</strong> para usar las redes con respeto y sabiduría.",
     "Buscá la etimología de cinco palabras (familia, evangelio, escuela, biblioteca, teléfono)."],
    ["Clasificá: «Atardece», «Los chicos juegan», «¡Silencio!».", "¿Qué tres preguntas conviene hacerse antes de publicar?", "Escribí cinco abreviaturas correctas."],
    ["9sIyWoR6SlU"],
    bib("Santiago 3:5-10 · Proverbios 12:18", "La lengua es un fuego",
        ["“Así también la lengua es un miembro pequeño, pero se jacta de grandes cosas. He aquí, ¡cuán grande bosque enciende un pequeño fuego!” (Santiago 3:5). Un mensaje en una red puede incendiar o sanar.",
         "“Hay hombres cuyas palabras son como golpes de espada; Mas la lengua de los sabios es medicina” (Proverbios 12:18)."],
        "¿Cómo podés usar los mensajes para animar a otros?"))

S[19] = sem("Poesía que juega", "La poesía experimental: Vicente Huidobro y los caligramas",
    [("RP", 72, 79)],
    ["La <strong>poesía experimental</strong> juega con la forma: las palabras se acomodan en la página formando dibujos (<strong>caligramas</strong>), se inventan palabras, se rompen las reglas de la puntuación. El poeta chileno <strong>Vicente Huidobro</strong> decía que el poeta es «un pequeño dios» que crea mundos con palabras.",
     "Leer poesía experimental nos invita a mirar la página entera: la forma también dice algo. Un poema sobre la lluvia puede «caer» como gotas; uno sobre una montaña puede tener forma de montaña."],
    ["Poesía experimental: juega con la forma.", "Caligrama: las palabras forman un dibujo.", "Huidobro y el creacionismo."],
    ["Leé los poemas de la Ronda 5 y describí qué forma tiene cada uno y por qué.",
     "Creá tres <strong>caligramas</strong>: uno sobre la naturaleza, uno sobre tu familia y uno con un versículo.",
     "Leé en voz alta un salmo y señalá sus recursos poéticos (paralelismo, imágenes)."],
    ["¿Qué es la poesía experimental?", "¿Qué es un caligrama?", "¿Qué quiso decir Huidobro con «el poeta es un pequeño dios»? ¿Estás de acuerdo? ¿Por qué?"],
    ["c30hp-WnD5w", "7w6NaaKsYnk"],
    bib("Génesis 1:3 · Salmo 33:6", "Por la palabra de Jehová fueron hechos los cielos",
        ["Huidobro decía que el poeta crea con palabras. Solo Dios crea de verdad con su Palabra: “Y dijo Dios: Sea la luz; y fue la luz” (Génesis 1:3).",
         "“Por la palabra de Jehová fueron hechos los cielos, Y todo el ejército de ellos por el aliento de su boca” (Salmo 33:6). Nuestra creatividad es un reflejo de la suya."],
        "¿En qué se diferencia la creatividad humana de la creación de Dios?"))

# ---------------------------------------------------------------- Unidad 4 · Crecer y representar
S[20] = sem("Complementos y solicitudes", "Los complementos circunstanciales; la solicitud; uso de b y v; prefijos y sufijos",
    [("RP", 80, 87)],
    ["Los <strong>complementos circunstanciales</strong> agregan información al verbo: de <strong>lugar</strong> (en el jardín), de <strong>tiempo</strong> (a medianoche), de <strong>modo</strong> (con cuidado), de <strong>cantidad</strong> (mucho), de <strong>compañía</strong> (con Virginia), de <strong>causa</strong> (por miedo), de <strong>instrumento</strong> (con una linterna).",
     "La <strong>solicitud</strong> es una carta formal para pedir algo a una institución: lleva lugar y fecha, destinatario, fórmula de saludo, el pedido con sus razones, una despedida formal y la firma. Se escribe con lenguaje respetuoso y claro."],
    ["Circunstanciales: lugar, tiempo, modo, cantidad, compañía, causa, instrumento.", "Solicitud: carta formal para pedir algo.", "Prefijos (antes de la raíz) y sufijos (después)."],
    ["Resolvé las actividades de la Ronda 5 sobre circunstanciales, b/v y prefijos.",
     "Escribí una <strong>solicitud real</strong> (por ejemplo, a la biblioteca de tu barrio para pedir un carné o una visita guiada).",
     "Repasá las semanas 17 a 20 para la evaluación."],
    ["Marcá los circunstanciales: «Ayer, en el parque, jugamos alegremente con mis primos».", "¿Qué partes tiene una solicitud?", "Formá palabras con los prefijos des-, re- e in-."],
    ["I5G8VfH36hk", "eLEReFlrVPo"],
    bib("Filipenses 4:6 · Mateo 7:7", "Sean conocidas vuestras peticiones",
        ["Escribimos solicitudes a las instituciones; a Dios podemos pedirle directamente: “Por nada estéis afanosos, sino sean conocidas vuestras peticiones delante de Dios en toda oración y ruego, con acción de gracias” (Filipenses 4:6).",
         "“Pedid, y se os dará; buscad, y hallaréis; llamad, y se os abrirá” (Mateo 7:7)."],
        "¿Qué le pedirías hoy a Dios?"))

S[21] = sem("Los objetos del verbo", "La puntuación; el objeto directo y el objeto indirecto",
    [("YA", 96, 100)],
    ["El <strong>objeto directo</strong> (OD) es la persona o cosa sobre la que recae directamente la acción del verbo: «Virginia encontró <strong>el cofre</strong>». Para reconocerlo, se reemplaza por <em>lo, la, los, las</em>: «Virginia <strong>lo</strong> encontró». También se puede pasar a voz pasiva.",
     "El <strong>objeto indirecto</strong> (OI) indica quién recibe el beneficio o daño de la acción: «Virginia le dio las joyas <strong>a su madre</strong>». Se reemplaza por <em>le, les</em>: «Virginia <strong>le</strong> dio las joyas»."],
    ["OD: se reemplaza por lo, la, los, las.", "OI: se reemplaza por le, les.", "Con OD y OI juntos: «se lo dio»."],
    ["Resolvé las actividades del libro sobre puntuación, OD y OI.",
     "Analizá cinco oraciones de un relato bíblico (por ejemplo, Lucas 15) marcando OD y OI.",
     "Escribí diez oraciones y reemplazá el OD y el OI por pronombres."],
    ["Marcá OD y OI: «El sabio regaló una almohada al joven».", "Reemplazá por pronombres: «Mamá leyó un cuento a los chicos».", "¿Cómo se reconoce el objeto directo?"],
    ["onsJG9MMwm0", "snz-1M4tC00"],
    bib("Juan 3:16 · Lucas 15:22", "De tal manera amó Dios al mundo",
        ["Analicemos el versículo más conocido: “Porque de tal manera amó Dios al mundo, que ha dado a su Hijo unigénito” (Juan 3:16). Dios (sujeto) ha dado (verbo) a su Hijo (OD)… y nosotros somos quienes recibimos el regalo.",
         "El padre del hijo pródigo dijo: “Sacad el mejor vestido, y vestidle; y poned un anillo en su mano” (Lucas 15:22)."],
        "¿Qué regalos te dio Dios a vos?"))

S[22] = sem("Circunstancias y libros", "Los complementos circunstanciales en la oración; el libro bajo la lupa",
    [("YA", 101, 105)],
    ["Ahora analizamos oraciones completas con <strong>todos sus complementos</strong>: sujeto (núcleo y modificadores), predicado (núcleo verbal, objeto directo, objeto indirecto, circunstanciales y predicativo). Analizar oraciones nos ayuda a escribir mejor y a entender textos difíciles.",
     "El <strong>libro bajo la lupa</strong> nos enseña a mirar un libro como objeto: tapa, contratapa, solapas, índice, portada, datos de edición, colección. Antes de leer un libro, conviene explorarlo para anticipar de qué trata."],
    ["Análisis completo: sujeto y predicado con todos sus complementos.", "Paratexto: tapa, contratapa, solapas, índice.", "Explorar un libro antes de leerlo."],
    ["Resolvé las actividades del libro.",
     "Explorá el libro del circuito de lectura que estás leyendo y describí su <strong>paratexto</strong>.",
     "Analizá completas tres oraciones largas de <em>El fantasma de Canterville</em>."],
    ["Analizá: «A medianoche, el viejo fantasma le mostró el camino a Virginia».", "¿Qué es el paratexto?", "¿Qué información da la contratapa de un libro?"],
    ["eLEReFlrVPo"],
    bib("Salmo 119:105 · Deuteronomio 31:24-26", "Lámpara es a mis pies tu palabra",
        ["Moisés escribió la Ley en un libro y mandó guardarlo junto al arca (Deuteronomio 31:24-26): la Biblia es el libro más cuidado de la historia.",
         "“Lámpara es a mis pies tu palabra, Y lumbrera a mi camino” (Salmo 119:105)."],
        "¿Qué partes tiene tu Biblia (índice, mapas, concordancia)? ¿Para qué sirven?"))

S[23] = sem("Crecer", "El relato de iniciación: «El mandado»",
    [("RP", 88, 95)],
    ["El <strong>relato de iniciación</strong> cuenta un momento en que un chico o una chica atraviesa una experiencia que lo hace crecer: una prueba, una pérdida, un descubrimiento, una responsabilidad nueva. Al final, el personaje ya no es el mismo.",
     "En «El mandado», de Marcelo Birmajer, un encargo cotidiano se convierte en una experiencia que transforma al protagonista. Mientras leés, observá qué sabe y qué siente el personaje al principio y qué aprendió al final."],
    ["Relato de iniciación: una experiencia que hace crecer.", "Cambio del personaje entre el principio y el final.", "El narrador puede ser protagonista o testigo."],
    ["Leé el cuento y armá un <strong>cuadro</strong>: el protagonista al principio y al final.",
     "<strong>Entrevista:</strong> preguntale a un adulto de tu familia qué experiencia de su infancia lo hizo crecer.",
     "Identificá el tipo de <strong>narrador</strong> del cuento."],
    ["¿Qué es un relato de iniciación?", "¿Qué cambia en el protagonista de «El mandado»?", "¿Qué tipo de narrador tiene el cuento?"],
    ["MSIj8qd8qLk", "36PZDALPeq0"],
    bib("Lucas 2:52 · 1 Corintios 13:11", "Jesús crecía en sabiduría",
        ["La Biblia cuenta un «relato de iniciación» de Jesús: a los doce años se quedó en el templo y después “crecía en sabiduría y en estatura, y en gracia para con Dios y los hombres” (Lucas 2:52).",
         "“Cuando yo era niño, hablaba como niño, pensaba como niño, juzgaba como niño; mas cuando ya fui hombre, dejé lo que era de niño” (1 Corintios 13:11)."],
        "¿En qué sentís que creciste este año?"))

S[24] = sem("Mi historia", "El pronombre; la autobiografía; uso de la h; regionalismos",
    [("RP", 96, 103)],
    ["Los <strong>pronombres</strong> reemplazan o señalan a los sustantivos: personales (yo, vos, él), posesivos (mío, tuyo), demostrativos (este, ese, aquel). Ayudan a evitar repeticiones y dan cohesión al texto.",
     "La <strong>autobiografía</strong> es el relato de la propia vida, escrito en <strong>primera persona</strong> y en orden cronológico: nacimiento, familia, momentos importantes, aprendizajes. Muchos creyentes escribieron autobiografías para contar cómo Dios obró en sus vidas, como Corrie ten Boom en <em>El refugio secreto</em>."],
    ["Pronombres: personales, posesivos, demostrativos.", "Autobiografía: primera persona, orden cronológico.", "La h: hielo, hueso, hermano, hoy…"],
    ["Escribí tu <strong>autobiografía</strong> (dos carillas) con fotos, y una sección «Lo que Dios hizo en mi vida».",
     "Resolvé las actividades de la Ronda 6 sobre pronombres, h y regionalismos.",
     "Repasá las semanas 13 a 24 para la integradora del trimestre."],
    ["Clasificá los pronombres: «Este es mío; aquel es tuyo».", "¿Qué características tiene la autobiografía?", "Escribí cinco regionalismos argentinos y su significado."],
    ["ey6Ykkt6rYg", "M26AnHTB9dc"],
    bib("Salmo 71:17-18 · Salmo 139:16", "Desde mi juventud",
        ["“Oh Dios, me enseñaste desde mi juventud, Y hasta ahora he manifestado tus maravillas” (Salmo 71:17). Este salmo es como una autobiografía de fe.",
         "“En tu libro estaban escritas todas aquellas cosas Que fueron luego formadas, Sin faltar una de ellas” (Salmo 139:16)."],
        "¿Qué capítulo de tu historia te gustaría contarle a otros?"))

S[25] = sem("Sobre el escenario", "El texto teatral: «Seis personajes en busca de autor» de Pirandello",
    [("RP", 104, 111)],
    ["El <strong>texto teatral</strong> está escrito para ser representado. Tiene <strong>parlamentos</strong> (lo que dicen los personajes) y <strong>acotaciones</strong> (indicaciones entre paréntesis sobre gestos, movimientos y escenografía). Se organiza en actos y escenas.",
     "En <em>Seis personajes en busca de autor</em> (1921), del italiano <strong>Luigi Pirandello</strong>, seis personajes interrumpen un ensayo teatral porque su autor los abandonó y quieren que alguien cuente su historia. La obra juega con la pregunta: ¿qué es real y qué es ficción?"],
    ["Texto teatral: parlamentos y acotaciones.", "Actos y escenas.", "Pirandello: teatro dentro del teatro."],
    ["Leé el fragmento y marcá con dos colores los parlamentos y las acotaciones.",
     "Transformá una escena de <em>El fantasma de Canterville</em> en <strong>texto teatral</strong>.",
     "Representá con tu familia la escena que escribiste."],
    ["¿Qué diferencia hay entre parlamentos y acotaciones?", "¿Qué buscan los seis personajes?", "¿Qué significa «teatro dentro del teatro»?"],
    ["CL_zLJv2VHE", "ry_Gl_uDH1k"],
    bib("1 Corintios 4:9 · Hebreos 12:1", "Una tan grande nube de testigos",
        ["Pablo dice que los apóstoles fueron “hechos espectáculo al mundo, a los ángeles y a los hombres” (1 Corintios 4:9).",
         "“Teniendo en derredor nuestro tan grande nube de testigos… corramos con paciencia la carrera” (Hebreos 12:1). Nuestra vida es vista por otros: que sea un buen testimonio."],
        "¿Qué ven los demás de Jesús en tu vida?"))

S[26] = sem("Activa, pasiva y enciclopedia", "La voz activa y la voz pasiva; el artículo enciclopédico; c, s y z",
    [("RP", 112, 119)],
    ["En la <strong>voz activa</strong>, el sujeto realiza la acción: «Wilde escribió la novela». En la <strong>voz pasiva</strong>, el sujeto recibe la acción: «La novela fue escrita por Wilde». El objeto directo de la activa pasa a ser sujeto de la pasiva, y el sujeto de la activa pasa a ser el <strong>complemento agente</strong>.",
     "El <strong>artículo enciclopédico</strong> informa sobre un tema de manera objetiva, ordenada y precisa, con un título, una definición inicial, subtítulos e imágenes con epígrafes. Las enciclopedias en línea pueden tener errores: conviene comparar con otras fuentes."],
    ["Activa: el sujeto hace · pasiva: el sujeto recibe.", "Complemento agente: «por + quien hace la acción».", "Artículo enciclopédico: objetivo, ordenado, con subtítulos."],
    ["Pasá diez oraciones de activa a pasiva y al revés.",
     "Escribí un <strong>artículo enciclopédico</strong> sobre un animal, un lugar o un personaje bíblico, con subtítulos e imagen.",
     "Resolvé las actividades de c, s, z y etimología de la Ronda 7."],
    ["Pasá a pasiva: «Los mellizos asustaron al fantasma».", "¿Qué es el complemento agente?", "¿Qué características tiene un artículo enciclopédico?"],
    ["jVDUsSToPMk", "DqDzoOJ6IT0"],
    bib("Isaías 53:5 · Romanos 5:8", "Por su llaga fuimos nosotros curados",
        ["Isaías anunció a Jesús en voz pasiva: “Mas él herido fue por nuestras rebeliones, molido por nuestros pecados; el castigo de nuestra paz fue sobre él, y por su llaga fuimos nosotros curados” (Isaías 53:5).",
         "“Mas Dios muestra su amor para con nosotros, en que siendo aún pecadores, Cristo murió por nosotros” (Romanos 5:8)."],
        "¿Quién es el «complemento agente» de nuestra salvación?"))

# ---------------------------------------------------------------- Unidad 5 · Fantasy y camino a la secundaria
S[27] = sem("Mundos de fantasy", "El fantasy: «Lili y Antonio»; Tolkien, Lewis y los mundos imaginarios",
    [("RP", 120, 127)],
    ["El <strong>fantasy</strong> (o fantasía heroica) crea <strong>mundos imaginarios</strong> completos, con su geografía, sus pueblos, sus idiomas y su historia, donde héroes comunes emprenden un viaje o una misión y enfrentan al mal. Los grandes maestros del género fueron dos amigos cristianos de Oxford: <strong>J. R. R. Tolkien</strong> (<em>El hobbit</em>, <em>El señor de los anillos</em>) y <strong>C. S. Lewis</strong> (<em>Las Crónicas de Narnia</em>).",
     "En la Ronda 8 vas a leer «Lili y Antonio», un relato de fantasy. Prestá atención a cómo se construye el mundo imaginario y a la misión de los protagonistas."],
    ["Fantasy: mundo imaginario completo + misión + lucha contra el mal.", "Tolkien y Lewis, amigos y cristianos.", "El héroe común que se vuelve valiente."],
    ["Leé el relato y dibujá un <strong>mapa</strong> del mundo imaginario.",
     "Inventá tu propio mundo de fantasy: nombre, mapa, pueblos y una misión. Escribí el primer capítulo.",
     "Armá un <strong>cuadro comparativo</strong> entre fantasy, maravilloso y fantástico."],
    ["¿Qué características tiene el fantasy?", "¿Quiénes fueron Tolkien y Lewis?", "¿Qué misión tienen los protagonistas de «Lili y Antonio»?"],
    ["JBOQDxbzrvE", "h8EOBI0yd80"],
    bib("Efesios 6:12-13 · 1 Corintios 1:27", "Lo débil del mundo escogió Dios",
        ["En el fantasy, los héroes suelen ser pequeños y débiles, como los hobbits. Dios también actúa así: “lo débil del mundo escogió Dios, para avergonzar a lo fuerte” (1 Corintios 1:27).",
         "La Biblia habla de una batalla real: “no tenemos lucha contra sangre y carne, sino contra… huestes espirituales de maldad… Por tanto, tomad toda la armadura de Dios” (Efesios 6:12-13)."],
        "¿Qué personaje de la Biblia era «pequeño» y Dios lo usó en grande?"))

S[28] = sem("Entrevistas y adverbios", "El adverbio; la entrevista; uso de la x; historia de la lengua española",
    [("RP", 128, 135)],
    ["El <strong>adverbio</strong> modifica al verbo, al adjetivo o a otro adverbio, y no varía: de lugar (aquí, lejos), de tiempo (hoy, siempre), de modo (bien, rápidamente), de cantidad (mucho, muy), de afirmación (sí), de negación (no) y de duda (quizás).",
     "La <strong>entrevista</strong> es un diálogo en el que un entrevistador hace preguntas para conocer la vida, las ideas o el trabajo de una persona. Se prepara con anticipación, se registra y se transcribe con una presentación del entrevistado. Nuestra lengua nació del latín y recibió palabras del árabe, del griego, de las lenguas originarias de América y del inglés."],
    ["Adverbio: invariable; lugar, tiempo, modo, cantidad, afirmación, negación, duda.", "Entrevista: preparar, preguntar, registrar, transcribir.", "El español viene del latín y recibió aportes de muchas lenguas."],
    ["Hacé una <strong>entrevista</strong> a un pastor, misionero, anciano de tu iglesia o vecino con un oficio interesante. Transcribila con presentación.",
     "Resolvé las actividades de la Ronda 8 sobre adverbios, x e historia de la lengua.",
     "Repasá las semanas 25 a 28 para la evaluación."],
    ["Marcá los adverbios: «Ayer caminamos muy lentamente».", "¿Qué pasos tiene una entrevista?", "Nombrá tres palabras que el español tomó del árabe y tres de lenguas originarias."],
    ["5bpnW-WKqzY", "omkaqJTrRmo"],
    bib("Génesis 11:7-9 · Hechos 2:6-8", "Les oía hablar en su propia lengua",
        ["En Babel, Dios confundió la lengua de los hombres por su orgullo (Génesis 11:7-9).",
         "En Pentecostés, el Espíritu Santo hizo lo contrario: “cada uno les oía hablar en su propia lengua” las maravillas de Dios (Hechos 2:6). El Evangelio es para todas las lenguas."],
        "¿Por qué es importante que la Biblia esté traducida a todas las lenguas?"))

S[29] = sem("Aprender a estudiar", "Técnicas de estudio: subrayado, resumen, cuadro sinóptico, mapa conceptual",
    [("RP", 144, 147)],
    ["Estudiar es una habilidad que se aprende. Las principales <strong>técnicas de estudio</strong> son: <strong>leer</strong> dos veces (una global y otra detallada), <strong>subrayar</strong> las ideas principales, hacer <strong>notas al margen</strong>, escribir un <strong>resumen</strong> con palabras propias y organizar la información en <strong>cuadros sinópticos</strong>, <strong>cuadros comparativos</strong> y <strong>mapas conceptuales</strong>.",
     "Para recordar, conviene repasar en días distintos, explicar en voz alta lo que se estudió y hacerse preguntas. Estudiar en un lugar ordenado, sin pantallas, rinde mucho más."],
    ["Leer → subrayar → notas → resumen → esquema.", "Cuadro sinóptico, comparativo y mapa conceptual.", "Repasar en días distintos y explicar en voz alta."],
    ["Elegí un texto de Ciencias Sociales y aplicá todas las técnicas: subrayado, resumen y mapa conceptual.",
     "Armá tu <strong>rincón de estudio</strong> en casa y un horario semanal.",
     "Explicale a un familiar un tema que estudiaste, sin mirar."],
    ["¿Qué técnicas de estudio conocés?", "¿Qué diferencia hay entre un resumen y un mapa conceptual?", "¿Qué hábitos te ayudan a estudiar mejor?"],
    ["-3zGsjMUJKE"],
    bib("Esdras 7:10 · Hechos 17:11", "Esdras había preparado su corazón",
        ["“Porque Esdras había preparado su corazón para inquirir la ley de Jehová y para cumplirla, y para enseñar en Israel sus estatutos y decretos” (Esdras 7:10): estudiar, practicar y enseñar.",
         "Los de Berea “recibieron la palabra con toda solicitud, escudriñando cada día las Escrituras para ver si estas cosas eran así” (Hechos 17:11)."],
        "¿Cómo podés aplicar estas técnicas para estudiar la Biblia?"))

S[30] = sem("Nuestra antología", "La antología: microrrelatos de Ana María Shua y «El hombre de tiza» de Pablo De Santis",
    [("RP", 152, 157)],
    ["Una <strong>antología</strong> es una selección de textos de distintos autores o de uno solo, reunidos con un criterio: un tema, un género, una época. En la antología de <em>Ronda de palabras</em> vas a leer microrrelatos de <strong>Ana María Shua</strong> y el cuento «El hombre de tiza», del escritor argentino <strong>Pablo De Santis</strong>, autor de novelas de misterio para jóvenes.",
     "Al terminar, vas a armar tu propia antología con los mejores textos que leíste y escribiste este año, con un prólogo que explique por qué los elegiste."],
    ["Antología: selección de textos con un criterio.", "Prólogo: presenta la antología y explica la selección.", "Pablo De Santis y Ana María Shua, autores argentinos."],
    ["Leé los textos de la antología y escribí una breve <strong>reseña</strong> de «El hombre de tiza».",
     "Armá tu <strong>antología personal</strong>: elegí diez textos del año (tuyos y de otros), escribí un índice y un prólogo.",
     "Buscá en tu casa o biblioteca otra antología y describí su criterio."],
    ["¿Qué es una antología?", "¿Qué te pareció «El hombre de tiza»? ¿Por qué?", "¿Qué criterio usaste para tu antología?"],
    ["bhXO33RlktE", "1eXXpw66l4A"],
    bib("Juan 21:25 · 2 Timoteo 3:16-17", "Toda la Escritura es inspirada por Dios",
        ["La Biblia es como una gran biblioteca de 66 libros, escritos por unos cuarenta autores durante quince siglos, con un solo Autor: “Toda la Escritura es inspirada por Dios, y útil para enseñar” (2 Timoteo 3:16).",
         "Juan dijo que si se escribieran todas las cosas que hizo Jesús, “ni aun en el mundo cabrían los libros que se habrían de escribir” (Juan 21:25)."],
        "¿Cuál es tu libro favorito de la Biblia? ¿Por qué?"))

S[31] = sem("Buscar bien en internet", "Las TIC: buscar información, evaluar fuentes y citar",
    [("RP", 140, 143)],
    ["Internet tiene muchísima información, pero no toda es verdadera. Para <strong>buscar bien</strong>: usar palabras clave precisas, revisar varias fuentes, preferir sitios confiables (organismos oficiales, universidades, enciclopedias, medios reconocidos) y fijarse quién escribió el texto y cuándo.",
     "Hay que desconfiar de títulos exagerados, de textos sin autor y de noticias que solo aparecen en un sitio. Cuando usamos información de otro, la <strong>citamos</strong>: autor, título, sitio y fecha. Copiar sin citar es apropiarse del trabajo ajeno."],
    ["Palabras clave precisas y varias fuentes.", "Fuente confiable: autor, fecha, institución.", "Citar siempre: autor, título, sitio, fecha."],
    ["Buscá con un adulto información sobre Oscar Wilde en tres sitios distintos y compará: ¿coinciden?, ¿cuál es más confiable? ¿Por qué?",
     "Armá una <strong>lista de verificación</strong> para saber si una fuente es confiable.",
     "Escribí la cita completa de tres fuentes que usaste este año."],
    ["¿Cómo se reconoce una fuente confiable?", "¿Por qué hay que citar las fuentes?", "¿Qué hacés si encontrás información contradictoria?"],
    ["upztLdy1nyQ", "VNjSCUxrvWQ"],
    bib("Éxodo 20:15-16 · Proverbios 12:22", "No hablarás falso testimonio",
        ["“No hurtarás. No hablarás contra tu prójimo falso testimonio” (Éxodo 20:15-16). Copiar sin citar y difundir noticias falsas van contra estos mandamientos.",
         "“Los labios mentirosos son abominación a Jehová; Pero los que hacen verdad son su contentamiento” (Proverbios 12:22)."],
        "¿Por qué compartir una noticia falsa es una forma de mentir?"))

S[32] = sem("Feria del libro en casa", "Integradora anual: camino a la secundaria y feria del libro",
    [("YA", 350, 352)],
    ["Este año leíste un clásico con humor, cuentos orientales, policiales, fantásticos, de iniciación y de fantasy, microrrelatos, poesía experimental y teatro. Escribiste un fanzine, un policial, una solicitud, tu autobiografía, un artículo, una entrevista y tu antología, y analizaste oraciones completas.",
     "Para cerrar el año y prepararte para la secundaria, vas a organizar una <strong>feria del libro en casa</strong>: presentá tu libro favorito del circuito de lectura y tu antología, con afiches, lecturas en voz alta y una exposición oral. ¡Invitá a familiares y amigos!"],
    ["Feria del libro: presentar, recomendar, leer en voz alta.", "Exposición oral: introducción, desarrollo y cierre.", "En la secundaria: más lectura, más análisis, más escritura."],
    ["<strong>Feria del libro en casa:</strong> presentá tu libro favorito del circuito (autor, argumento sin revelar el final, personajes y por qué lo recomendás).",
     "Leé en voz alta tu mejor texto del año.",
     "Escribí la lista de libros que querés leer el año que viene."],
    ["¿Cuál fue tu libro favorito del año? ¿Por qué?", "¿Qué aprendiste a escribir mejor?", "¿Qué aprendiste de Dios en Lengua este año?"],
    ["WdXySDUDgr4", "kqtTnlpe2Vk"],
    bib("Éxodo 4:10-12 · 1 Pedro 3:15", "Yo estaré con tu boca",
        ["Moisés le dijo a Dios que no era bueno para hablar. Dios le respondió: “Ahora pues, ve, y yo estaré con tu boca, y te enseñaré lo que hayas de hablar” (Éxodo 4:12).",
         "“Estad siempre preparados para presentar defensa con mansedumbre y reverencia ante todo el que os demande razón de la esperanza que hay en vosotros” (1 Pedro 3:15)."],
        "¿A quién te gustaría contarle sobre tu fe?"))

# ---------------------------------------------------------------- circuito de lectura anual (anexo)
WS = "https://es.wikisource.org/wiki/"
CIRCUITO = [
    dict(id="lectura-1", semanas=(1, 4), titulo="El fantasma de Canterville", autor="Oscar Wilde (1854-1900)",
         tipo="Novela corta de humor · dominio público", enlace=(WS + "El_fantasma_de_Canterville", "Leer o descargar en Wikisource"),
         desc="La novela completa que trabajamos en la unidad 1. Leerla entera permite disfrutar de todos los detalles: los disfraces del fantasma, las travesuras de los mellizos y el final en el Jardín de la Muerte, donde la compasión y la oración de Virginia cambian todo.",
         actividad="Armá una <strong>línea de tiempo</strong> con los intentos del fantasma por asustar y sus fracasos. Copiá la profecía y explicá cómo se cumple."),
    dict(id="lectura-2", semanas=(5, 8), titulo="La vuelta al mundo en ochenta días", autor="Julio Verne (1828-1905)",
         tipo="Novela de aventuras · dominio público", enlace=(WS + "La_vuelta_al_mundo_en_ochenta_d%C3%ADas", "Leer o descargar en Wikisource"),
         desc="El caballero inglés Phileas Fogg apuesta que puede dar la vuelta al mundo en ochenta días, en 1872, con trenes y barcos. Lo acompaña su criado Passepartout, y los persigue un detective que lo cree un ladrón. Una carrera contra el reloj por la India, China, Japón y los Estados Unidos.",
         actividad="Marcá el <strong>recorrido</strong> en un planisferio y llevá un <strong>diario de viaje</strong> con los días que van pasando. ¿Por qué Fogg gana un día al final?"),
    dict(id="lectura-3", semanas=(9, 12), titulo="El refugio secreto", autor="Corrie ten Boom (1892-1983)",
         tipo="Autobiografía de una creyente", enlace=None,
         desc="Corrie cuenta cómo su familia de relojeros de Haarlem, en Holanda, escondió judíos en un cuarto secreto durante la ocupación nazi. Fueron descubiertos y Corrie y su hermana Betsie fueron llevadas a un campo de concentración, donde Betsie murió. Corrie sobrevivió y recorrió el mundo hablando del amor y el perdón de Dios. Se relaciona con la unidad «Un mundo en guerra» de Ciencias Sociales.",
         actividad="Escribí una <strong>ficha biográfica</strong> de Corrie y Betsie. ¿Cómo pudo Corrie perdonar a un guardia del campo? Película recomendada, para ver con un adulto: <a href=\"https://www.youtube.com/watch?v=MCgEsVZLn-k\" target=\"_blank\" rel=\"noopener\">El refugio secreto</a>."),
    dict(id="lectura-4", semanas=(13, 16), titulo="La Edad de Oro", autor="José Martí (1853-1895)",
         tipo="Revista para chicos · dominio público", enlace=(WS + "La_Edad_de_Oro", "Leer o descargar en Wikisource"),
         desc="En 1889 el escritor cubano José Martí publicó cuatro números de una revista para niños de América con cuentos, poemas, artículos sobre la historia y los inventos, y biografías de héroes como Bolívar, San Martín e Hidalgo. Se puede leer de a un artículo por día.",
         actividad="Elegí tres textos (un cuento, un poema y un artículo) y escribí una <strong>reseña</strong> de cada uno. Armá tu propia revista con el formato de <em>La Edad de Oro</em>."),
    dict(id="lectura-5", semanas=(17, 20), titulo="Hudson Taylor, misionero en China", autor="Biografía (varias ediciones para chicos)",
         tipo="Biografía de un misionero", enlace=None,
         desc="James Hudson Taylor (1832-1905) fue un joven inglés que confió en Dios para todo, aprendió chino, se vistió como los chinos para acercarse a ellos y fundó la Misión al Interior de China. Su lema era: «La obra de Dios, hecha a la manera de Dios, nunca carecerá de la provisión de Dios».",
         actividad="Ubicá en un mapa los lugares de su vida y escribí cinco <strong>oraciones respondidas</strong> de su historia. ¿Qué significa su lema?"),
    dict(id="lectura-6", semanas=(21, 24), titulo="Cuentos de la Alhambra", autor="Washington Irving (1783-1859)",
         tipo="Leyendas y relatos de viaje · dominio público", enlace=(WS + "Cuentos_de_la_Alhambra", "Leer o descargar en Wikisource"),
         desc="El escritor norteamericano Washington Irving vivió en el palacio de la Alhambra, en Granada, y recogió las leyendas que le contaban: tesoros escondidos, princesas moras, astrólogos y soldados. Combina el relato de viaje con las leyendas orientales. Conviene elegir algunas leyendas con un adulto.",
         actividad="Elegí dos leyendas y armá un <strong>cuadro comparativo</strong> con el cuento oriental «La almohada maravillosa»: personajes, objeto mágico y enseñanza."),
    dict(id="lectura-7", semanas=(25, 28), titulo="El progreso del peregrino", autor="John Bunyan (1628-1688)",
         tipo="Alegoría cristiana · versión adaptada para chicos", enlace=None,
         desc="Cristiano deja la Ciudad de Destrucción con una carga en la espalda y emprende el viaje a la Ciudad Celestial. En el camino pasa por el Pantano del Desaliento, la Feria de la Vanidad y el Castillo de la Duda, y encuentra amigos como Fiel y Esperanza. Es el libro cristiano más leído después de la Biblia y una gran «aventura de viaje», como el fantasy.",
         actividad="Dibujá el <strong>mapa del viaje</strong> de Cristiano con cada lugar y explicá qué representa. ¿Qué pasa con su carga al llegar a la cruz?"),
    dict(id="lectura-8", semanas=(29, 32), titulo="Portales de esplendor", autor="Elisabeth Elliot (1926-2015)",
         tipo="Biografía de misioneros", enlace=None,
         desc="En 1956, cinco jóvenes misioneros, entre ellos Jim Elliot, intentaron llevar el Evangelio a los huaorani, un pueblo aislado de la selva de Ecuador, y murieron en el intento. Su esposa Elisabeth cuenta la historia… y unos años después ella y la hermana de otro de los misioneros fueron a vivir con los huaorani, que conocieron a Jesús.",
         actividad="Copiá la frase de Jim Elliot: «No es tonto el que da lo que no puede retener para ganar lo que no puede perder», y explicala. Presentá el libro en la <strong>feria del libro en casa</strong>."),
]


def _anexo():
    filas = "".join(f'<tr class="{"odd" if k % 2 == 0 else "even"}">\n<td>Semanas {c["semanas"][0]} a {c["semanas"][1]}</td>\n'
                    f'<td><a href="#{c["id"]}"><em>{c["titulo"]}</em></a></td>\n<td>{c["autor"]}</td>\n<td>{c["tipo"]}</td>\n</tr>\n'
                    for k, c in enumerate(CIRCUITO))
    html = ('<section id="circuito" class="level2">\n<h2>📖 Un libro para cada mes</h2>\n'
            "<p>Este circuito propone <strong>ocho lecturas</strong>, una cada cuatro semanas: cuatro clásicos de dominio público, "
            "una alegoría cristiana y tres historias reales de creyentes. Continúa los circuitos de 5.º y 6.º grado, en los que se leyeron las siete "
            "<em>Crónicas de Narnia</em>. La idea es leer <strong>30 minutos por día</strong> y conversar en familia.</p>\n"
            '<table>\n<thead>\n<tr class="header">\n<th>Cuándo</th>\n<th>Libro</th>\n<th>Autor</th>\n<th>Tipo</th>\n</tr>\n</thead>\n<tbody>\n'
            + filas + "</tbody>\n</table>\n"
            '<div class="recordar">\n<p>💡 ¿Dónde consigo los libros?</p>\n<ul>\n'
            "<li><em>El fantasma de Canterville</em>, <em>La vuelta al mundo en ochenta días</em>, <em>La Edad de Oro</em> y <em>Cuentos de la Alhambra</em> son de <strong>dominio público</strong>: se leen gratis en Wikisource, que permite bajarlos en PDF o EPUB (botón «Descargar»).</li>\n"
            "<li><em>El refugio secreto</em>, <em>Portales de esplendor</em> y las biografías de Hudson Taylor tienen <strong>derechos de autor vigentes</strong>: no hay PDF gratuito legal. Se consiguen en librerías cristianas, en bibliotecas o prestados. De <em>El progreso del peregrino</em> conviene buscar una versión adaptada para chicos.</li>\n"
            "<li>Para seguir leyendo: <em>El hobbit</em> (Tolkien), <em>Corazón</em> (Edmundo de Amicis), biografías de Amy Carmichael, William Carey o Allen Gardiner (misionero en la Patagonia).</li>\n"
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
             "<li><strong>Título, autor, editorial y año.</strong></li>\n<li><strong>Género</strong> (novela de aventuras, biografía, alegoría…).</li>\n"
             "<li><strong>Personajes principales</strong> y cómo cambian a lo largo del libro.</li>\n<li><strong>Tiempo y lugar</strong> de la historia.</li>\n"
             "<li><strong>Resumen</strong> en un párrafo (sin contar el final si lo vas a recomendar).</li>\n<li><strong>Cita favorita</strong>, entre comillas y con la página.</li>\n"
             "<li><strong>Mirada bíblica:</strong> ¿qué verdad bíblica encontraste? ¿Qué versículo se relaciona?</li>\n"
             "<li><strong>Mi opinión:</strong> ¿lo recomendarías? ¿A quién y por qué?</li>\n</ol>\n</section>\n")
    return html


MATERIA["anexo"] = dict(id="lectura", titulo="📖 Circuito de lectura anual", corto="📖 Circuito de lectura", color=4,
                        resumen="Un libro para cada mes: clásicos de dominio público, una alegoría cristiana y biografías de creyentes, con actividades y una ficha de lectura.",
                        html=_anexo(), nav=[("circuito", "Un libro para cada mes"), ("ficha-lectura", "Ficha de lectura")])

for _c in CIRCUITO:
    for _n in range(_c["semanas"][0], _c["semanas"][1] + 1):
        S[_n]["actividades"] = S[_n]["actividades"] + [
            f'📖 <strong>Circuito de lectura:</strong> seguí leyendo <a href="#{_c["id"]}"><em>{_c["titulo"]}</em></a> 30 minutos por día.']

IMAGENES = {
    1: ("Wallace Goldsmith - Oscar Wilde - Canterville Ghost - He met with a severe fall.jpg", "Ilustración antigua de El fantasma de Canterville", "Ilustración de Wallace Goldsmith para <em>El fantasma de Canterville</em>: el pobre fantasma sufre una gran caída."),
    5: ("Oscar Wilde portrait by Napoleon Sarony - albumen.jpg", "Retrato de Oscar Wilde", "<strong>Oscar Wilde</strong>, fotografiado por Napoleon Sarony en 1882."),
    9: ("Hokusai (1834) Peonies and Canary, MFAB 21.10228.jpg", "Grabado japonés de Hokusai con peonías y un canario", "<em>Peonías y canario</em>, grabado del artista japonés Hokusai (1834): el arte oriental acompaña sus cuentos tradicionales."),
    11: ("Agatha Christie as a young woman.jpg", "Agatha Christie de joven", "<strong>Agatha Christie</strong>, creadora del detective Hércules Poirot."),
    19: ("Vicente Huidobro (1893-1948).jpg", "Retrato de Vicente Huidobro", "<strong>Vicente Huidobro</strong>, poeta chileno creador del creacionismo."),
    25: ("Luigi Pirandello 1932.jpg", "Retrato de Luigi Pirandello", "<strong>Luigi Pirandello</strong>, autor de <em>Seis personajes en busca de autor</em>, en 1932."),
}
SEMANAS = S
for _n, _img in IMAGENES.items():
    S[_n]["imagen"] = _img

EVALUACIONES = {
    4: dict(tipo="mensual", n=1, titulo="Evaluación mensual 1", semanas=(1, 4),
        consignas=["<strong>Canterville:</strong> ¿quiénes son los Otis y qué les pasa en el castillo?",
                   "<strong>Parodia:</strong> explicá por qué la novela es una parodia del cuento de fantasmas, con un ejemplo.",
                   "<strong>Humor:</strong> ¿qué es el humor por inversión? Dá un ejemplo de la novela.",
                   "<strong>Publicidad:</strong> nombrá tres recursos que usa la publicidad para persuadir.",
                   "<strong>Recursos literarios:</strong> escribí una comparación, una metáfora y una personificación.",
                   "<strong>Mirada bíblica:</strong> ¿qué enseña Santiago 5:16 sobre la oración?"],
        claves=["Una familia norteamericana que compra un castillo inglés con fantasma; no le tienen miedo y le arruinan las apariciones.",
                "Imita el cuento de terror para reírse de él: el fantasma termina asustado.", "Pasa lo contrario de lo esperado: el fantasma huye de un fantasma falso.",
                "Eslogan, imagen atractiva, exageración, famosos.", "Respuesta personal correcta.", "Que la oración eficaz del justo puede mucho; hay que orar unos por otros."]),
    8: dict(tipo="mensual", n=2, titulo="Evaluación mensual 2", semanas=(5, 8),
        consignas=["<strong>Final:</strong> ¿cómo termina <em>El fantasma de Canterville</em>? ¿Qué significa el almendro en flor?",
                   "<strong>Ironía:</strong> definila con tus palabras y dá un ejemplo.",
                   "<strong>Fanzine:</strong> ¿qué es y qué secciones puede tener?",
                   "<strong>Puntuación:</strong> puntuá: «Virginia la hija menor era valiente compasiva y sincera».",
                   "<strong>Palabras:</strong> escribí la familia de «flor» y el campo semántico de «castillo».",
                   "<strong>Mirada bíblica:</strong> ¿qué dice Cantares 8:6 sobre el amor?"],
        claves=["Virginia ora por el fantasma, que descansa en paz; el almendro florece como señal de que se cumplió la profecía.",
                "Decir algo dando a entender lo contrario.", "Revista casera de aficionados; reseña, entrevista, historieta, publicidad, datos.",
                "Virginia, la hija menor, era valiente, compasiva y sincera.", "Florero, florista, florecer, floración · torre, armadura, salón, tapiz, foso.", "Que el amor es fuerte como la muerte."]),
    12: dict(tipo="trimestral", n=3, titulo="Integradora del 1.er trimestre", semanas=(1, 12),
        consignas=["<strong>Géneros:</strong> cuadro comparativo entre parodia, cuento tradicional oriental y policial (personajes, propósito, ejemplo).",
                   "<strong>«La almohada maravillosa»:</strong> resumí el cuento en cinco oraciones y escribí su enseñanza.",
                   "<strong>Policial:</strong> nombrá los elementos del cuento policial.",
                   "<strong>Cohesión:</strong> reescribí sin repeticiones: «El detective miró la pista. El detective guardó la pista. El detective sonrió».",
                   "<strong>Sustantivos:</strong> clasificá: Feng, misterio, jauría, almohada, Japón.",
                   "<strong>Producción:</strong> escribí el comienzo de un cuento policial con un detective, un misterio y una pista.",
                   "<strong>Mirada bíblica:</strong> ¿qué enseña Eclesiastés 2:11 sobre la ambición?"],
        claves=["Parodia: imitar para reír (Canterville) · oriental: sabios, enseñanza (La almohada) · policial: detective y enigma.",
                "Se evalúan secuencia y enseñanza: la ambición no da la felicidad.", "Hecho misterioso, investigador, sospechosos, pistas, resolución.",
                "El detective miró la pista, la guardó y sonrió.", "Propio: Feng, Japón · abstracto: misterio · colectivo: jauría · común concreto: almohada.",
                "Se valoran los elementos del género y la escritura.", "Que todo lo que se consigue por ambición es vanidad."]),
    16: dict(tipo="mensual", n=4, titulo="Evaluación mensual 4", semanas=(13, 16),
        consignas=["<strong>Oración:</strong> marcá sujeto, predicado y sus núcleos: «Los misteriosos viajeros llegaron a la estación».",
                   "<strong>Sujeto tácito:</strong> escribí dos oraciones con sujeto tácito y reponelo.",
                   "<strong>Predicativo:</strong> marcalo: «Sir Simon estaba cansado».",
                   "<strong>Fantástico:</strong> ¿qué diferencia hay entre el cuento fantástico y el maravilloso?",
                   "<strong>Verbos:</strong> conjugá en pretérito perfecto simple: ir, tener, poder (yo y ellos).",
                   "<strong>Mirada bíblica:</strong> ¿qué dice Hebreos 13:8 de Jesucristo?"],
        claves=["Sujeto: Los misteriosos viajeros (núcleo: viajeros) · predicado: llegaron a la estación (núcleo: llegaron).",
                "Respuesta personal correcta.", "cansado.", "En el fantástico lo imposible irrumpe en lo real y produce duda; en el maravilloso lo mágico es normal.",
                "fui/fueron, tuve/tuvieron, pude/pudieron.", "Que es el mismo ayer, hoy y por los siglos."]),
    20: dict(tipo="mensual", n=5, titulo="Evaluación mensual 5", semanas=(17, 20),
        consignas=["<strong>Microrrelato:</strong> escribí uno de no más de 50 palabras con título y final sorpresivo.",
                   "<strong>Oraciones:</strong> clasificá en bimembres y unimembres: «Nieva», «Mi hermano estudia», «¡Feliz cumpleaños!».",
                   "<strong>Poesía:</strong> ¿qué es un caligrama? Hacé uno breve.",
                   "<strong>Circunstanciales:</strong> marcá y clasificá: «Mañana viajaremos en tren con mis abuelos».",
                   "<strong>Solicitud:</strong> nombrá sus partes.",
                   "<strong>Mirada bíblica:</strong> ¿qué aconseja Santiago 3:5 sobre la lengua?"],
        claves=["Se valoran brevedad, título y sorpresa.", "Unimembres: Nieva, ¡Feliz cumpleaños! · bimembre: Mi hermano estudia.",
                "Poema cuyas palabras forman un dibujo.", "Mañana (tiempo), en tren (instrumento/medio), con mis abuelos (compañía).",
                "Lugar y fecha, destinatario, saludo, pedido con razones, despedida, firma.", "Que la lengua es pequeña pero puede encender un gran fuego: hay que cuidar lo que decimos."]),
    24: dict(tipo="trimestral", n=6, titulo="Integradora del 2.º trimestre", semanas=(13, 24),
        consignas=["<strong>Análisis:</strong> analizá completa: «Ayer, el sabio le regaló una almohada al joven viajero».",
                   "<strong>Pronombres:</strong> reemplazá OD y OI por pronombres en la oración anterior.",
                   "<strong>Iniciación:</strong> ¿qué es un relato de iniciación? ¿Qué cambia en el protagonista de «El mandado»?",
                   "<strong>Verbos:</strong> clasificá en regulares e irregulares: amar, hacer, partir, venir, saltar, decir.",
                   "<strong>Ortografía:</strong> completá con h: _ielo, _uevo, _ora (tiempo), _ola (saludo), _acer.",
                   "<strong>Paratexto:</strong> nombrá cuatro partes del paratexto de un libro.",
                   "<strong>Producción:</strong> escribí un fragmento de tu autobiografía sobre un momento en que creciste.",
                   "<strong>Mirada bíblica:</strong> ¿qué dice Lucas 2:52 sobre Jesús?"],
        claves=["Ayer (CC tiempo), el sabio (sujeto), le regaló (núcleo), una almohada (OD), al joven viajero (OI).",
                "Ayer el sabio se la regaló.", "Una experiencia que hace crecer al personaje; respuesta según el texto.",
                "Regulares: amar, partir, saltar · irregulares: hacer, venir, decir.", "hielo, huevo, hora, hola, hacer.",
                "Tapa, contratapa, solapas, índice, portada.", "Se valoran primera persona, orden y reflexión.", "Que crecía en sabiduría, estatura y gracia para con Dios y los hombres."]),
    28: dict(tipo="mensual", n=7, titulo="Evaluación mensual 7", semanas=(25, 28),
        consignas=["<strong>Teatro:</strong> escribí un diálogo teatral de seis parlamentos con dos acotaciones.",
                   "<strong>Voz pasiva:</strong> pasá a pasiva: «Pirandello escribió la obra» y marcá el complemento agente.",
                   "<strong>Artículo enciclopédico:</strong> ¿qué características tiene?",
                   "<strong>Fantasy:</strong> nombrá tres elementos del género y dos autores.",
                   "<strong>Adverbios:</strong> marcá y clasificá: «Hoy caminamos muy lejos».",
                   "<strong>Mirada bíblica:</strong> ¿qué ocurrió en Hechos 2:6 con las lenguas?"],
        claves=["Se valoran formato, parlamentos y acotaciones.", "La obra fue escrita por Pirandello · por Pirandello.",
                "Objetivo, ordenado, con definición, subtítulos e imágenes con epígrafe.", "Mundo imaginario, misión, lucha contra el mal · Tolkien y Lewis.",
                "Hoy (tiempo), muy (cantidad), lejos (lugar).", "Cada uno oía las maravillas de Dios en su propia lengua."]),
    32: dict(tipo="anual", n=8, titulo="Integradora anual", semanas=(1, 32),
        consignas=["<strong>Géneros:</strong> armá un cuadro con seis géneros leídos este año, su característica principal y un ejemplo.",
                   "<strong>Canterville:</strong> explicá por qué es una parodia y cuál es el mensaje del final.",
                   "<strong>Análisis:</strong> analizá completa: «Por la tarde, Virginia les leyó un cuento a sus hermanos».",
                   "<strong>Voz pasiva:</strong> pasá a pasiva: «Los Otis compraron el castillo».",
                   "<strong>Estudio:</strong> hacé un mapa conceptual sobre los complementos del verbo.",
                   "<strong>Fuentes:</strong> nombrá tres criterios para saber si una fuente de internet es confiable.",
                   "<strong>Producción:</strong> escribí una reseña de tu libro favorito del circuito de lectura.",
                   "<strong>Mirada bíblica:</strong> elegí un texto del año y explicá qué te enseñó sobre Dios, con un versículo."],
        claves=["Parodia, oriental, policial, fantástico, microrrelato, poesía experimental, iniciación, teatro, fantasy: se valoran característica y ejemplo.",
                "Imita el cuento de fantasmas para reírse; el amor, la oración y el perdón son más fuertes que la muerte.",
                "Por la tarde (CC tiempo), Virginia (sujeto), les leyó (núcleo), un cuento (OD), a sus hermanos (OI).",
                "El castillo fue comprado por los Otis.", "Se valoran OD, OI, circunstanciales, predicativo y agente.",
                "Autor identificado, fecha, institución reconocida, comparación con otras fuentes.", "Se valoran datos del libro, argumento y opinión.",
                "Respuesta personal con un versículo pertinente."]),
}
