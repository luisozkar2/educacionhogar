"""Ciencias Naturales · 4.º grado · 32 semanas (datos para generar.py).

Libros: PN = Polimanual Miniaturas 4 · Ciencias Naturales, libro de estudio (págs. impresas; PDF = +2), 7 capítulos ·
CN = Polimanual Miniaturas 4 · Carpeta de actividades de Ciencias Naturales (PDF = +2): siete experiencias (3-16) y
Evaluaciones bimestrales 1-4 (17-24) · YA = Yo amo aprender 4 (PDF = +3): «El Sol en el cielo» (366-379), electricidad y
magnetismo (380-399), sostén (358-365) y la Tierra (326-335). Se evitan las páginas sobre el «tiempo profundo» y los seres
«del pasado» (YA 336-338 y 341-343); la reproducción se trata en animales y plantas, sin reproducción humana.
Citas bíblicas: Reina-Valera 1960.
"""

MATERIA = dict(
    clave="naturales", archivo="naturales.html", nombre="Ciencias Naturales", icono="🔬",
    titulo="Ciencias Naturales 4", hero_h1="Científicos de la creación",
    hero_p="Los seres vivos y su diversidad, cómo nacen y crecen animales y plantas, los ambientes de la Argentina, el esqueleto y los músculos, el Sol en el cielo, los materiales, la electricidad, los imanes y nuestro planeta: un año para observar, experimentar y maravillarnos con la obra de Dios.",
    deco="🔬🌱🧲",
    paleta=[("#40c057", "#ebfbee"), ("#4dabf7", "#e7f5ff"), ("#ff922b", "#fff4e6"), ("#9775fa", "#f3f0ff"), ("#ff6b6b", "#ffe3e3")],
    intro_texto=[
        "Este año vamos a observar y clasificar los seres vivos, descubrir cómo se reproducen y se desarrollan los animales y las plantas, recorrer los ambientes de la Argentina, "
        "conocer cómo nos sostenemos y nos movemos, seguir al Sol en el cielo, estudiar los materiales, la electricidad y los imanes, y mirar por dentro nuestro planeta.",
        "Hacer ciencia es mirar con atención la creación de Dios. «Porque las cosas invisibles de él, su eterno poder y deidad, se hacen claramente visibles desde la creación del mundo, siendo entendidas por medio de las cosas hechas» (Romanos 1:20). "
        "Cada experimento es una oportunidad para descubrir el orden, la sabiduría y la belleza con que Dios hizo todas las cosas.",
    ],
    rutina=("<p>El año tiene <strong>32 semanas</strong>. En Ciencias Naturales alcanza con <strong>tres encuentros por semana</strong> (45 minutos):</p>\n<ol>\n"
            "<li><strong>Primer día:</strong> leer «📖 Para leer» y las páginas del <strong>libro de estudio</strong>; mirar el video.</li>\n"
            "<li><strong>Segundo día:</strong> hacer la <strong>experiencia</strong> o el trabajo práctico de «✏️ Actividades» y las páginas de la <strong>carpeta de Polimanual</strong> y de <em>Yo amo aprender 4</em>.</li>\n"
            "<li><strong>Tercer día:</strong> responder «📝 Para escribir en la carpeta», dar la <strong>lección oral</strong> y conversar la «🕊️ Mirada bíblica».</li>\n</ol>\n"
            "<p>Armá un <strong>cuaderno de científico</strong> para registrar cada experiencia: pregunta, hipótesis (lo que creo que va a pasar), materiales, pasos, resultados y conclusión. "
            "Tené a mano una lupa, un frasco con tapa, una linterna, una pila, un imán y una cinta métrica. <strong>Toda experiencia con fuego, electricidad o herramientas se hace con un adulto.</strong></p>"),
    anteojos=["La diversidad, el diseño y la belleza de los seres vivos y de la materia",
              "El descuido de la creación: contaminación, derroche y daño a los seres vivos",
              "Dios, el Creador sabio que sostiene todas las cosas con su poder",
              "Investigar con asombro, cuidar la creación y cuidar el cuerpo que Dios nos dio"],
    unidades=[
        dict(id="u1", titulo="Los seres vivos y su diversidad", corto="Seres vivos",
             resumen="Las características de los seres vivos, cómo se clasifican, las plantas, los animales, los microorganismos y los hongos.",
             versiculo=("¡Cuán innumerables son tus obras, oh Jehová! Hiciste todas ellas con sabiduría", "Salmo 104:24"),
             semanas=list(range(1, 6))),
        dict(id="u2", titulo="Nacer, crecer, sostenerse y moverse", corto="Desarrollo y movimiento",
             resumen="La reproducción y el desarrollo de los animales, las plantas sin flor y con flor, el sostén y la locomoción de los animales, y el sostén y los movimientos de las plantas.",
             versiculo=("Produzca la tierra seres vivientes según su género", "Génesis 1:24"),
             semanas=list(range(6, 13))),
        dict(id="u3", titulo="Los ambientes y el cuerpo humano", corto="Ambientes y cuerpo",
             resumen="Los ambientes aeroterrestres del norte, el centro y el sur de la Argentina y la Antártida; el esqueleto, los músculos y las articulaciones.",
             versiculo=("Te alabaré; porque formidables, maravillosas son tus obras", "Salmo 139:14"),
             semanas=list(range(13, 20))),
        dict(id="u4", titulo="El Sol en el cielo y los materiales", corto="El Sol y los materiales",
             resumen="El movimiento aparente del Sol, las sombras, el día y la noche y las estaciones; los materiales, los metales, los cerámicos, los plásticos y el reciclado.",
             versiculo=("Desde el nacimiento del sol hasta donde se pone, Sea alabado el nombre de Jehová", "Salmo 113:3"),
             semanas=list(range(20, 27))),
        dict(id="u5", titulo="Electricidad, imanes y la Tierra", corto="Electricidad y la Tierra",
             resumen="La electricidad, los circuitos, los conductores y aislantes, el magnetismo y los imanes, la forma y la estructura de la Tierra, los volcanes y los terremotos.",
             versiculo=("Él extiende el norte sobre vacío, Cuelga la tierra sobre nada", "Job 26:7"),
             semanas=list(range(27, 33))),
    ],
)

from grado import descargas_area  # noqa: E402  (grado.py está en la misma carpeta)
MATERIA["descargas"] = descargas_area("naturales")
MATERIA["descargas_texto"] = "Los libros que usamos en Ciencias Naturales este año: el libro de estudio y la carpeta de actividades de Polimanual Miniaturas 4, y los complementos."

S = {}


def sem(titulo, tema, libro, leer, recordar, actividades, carpeta, videos, biblia):
    return dict(titulo=titulo, tema=tema, libro=libro, leer=leer, recordar=recordar, actividades=actividades,
                carpeta=carpeta, videos=videos, biblia=biblia)


def bib(ref, titulo, texto, conversar):
    return dict(ref=ref, titulo=titulo, texto=texto, conversar=conversar)


CARP = "📒 <strong>Carpeta de actividades de Polimanual:</strong> "

# ------------------------------------------------------------------ Unidad 1 · Los seres vivos y su diversidad (cap. 1)
S[1] = sem("Las características de los seres vivos", "Qué tienen en común todos los seres vivos; seres vivos y elementos inertes",
    [("PN", 6, 7)],
    ["Los <strong>seres vivos</strong> son muy distintos entre sí —una ballena, un hongo, un cactus, una bacteria—, pero todos comparten características: <strong>nacen</strong>, <strong>se nutren</strong> (toman alimento y energía), "
     "<strong>crecen</strong>, <strong>respiran</strong>, <strong>responden a estímulos</strong> (reaccionan ante la luz, el calor, el peligro), <strong>se reproducen</strong> y <strong>mueren</strong>.",
     "Todos están formados por <strong>células</strong>, unas unidades pequeñísimas que solo se ven con microscopio. Los <strong>elementos inertes</strong> (una piedra, el agua, una silla) no tienen estas características."],
    ["Los seres vivos nacen, se nutren, crecen, respiran, responden, se reproducen y mueren.", "Todos están formados por células.", "Elementos inertes: no tienen vida."],
    ["<strong>Safari en el patio:</strong> recorré el patio o una plaza con una lupa y anotá en dos columnas los seres vivos y los elementos inertes que encuentres.",
     "<strong>Cuadro comparativo:</strong> un perro / una planta / una piedra: ¿nace?, ¿se nutre?, ¿crece?, ¿respira?, ¿se reproduce?",
     "Armá tu <strong>cuaderno de científico</strong> con una tapa decorada y la primera observación del año.",
     "<strong>Lección oral:</strong> explicá por qué un auto que se mueve no es un ser vivo."],
    ["Nombrá las características de los seres vivos.", "¿Qué es una célula?", "¿Por qué el fuego, que «crece» y «se mueve», no es un ser vivo?"],
    ["B56zZNSdAvg", "1HITSsx9rZM"],
    bib("Génesis 2:7 · Hechos 17:25", "Dios da la vida", ["“Entonces Jehová Dios formó al hombre del polvo de la tierra, y sopló en su nariz aliento de vida, y fue el hombre un ser viviente” (Génesis 2:7).",
        "Dios “es quien da a todos vida y aliento y todas las cosas” (Hechos 17:25). Los científicos pueden estudiar la vida, pero solo Dios puede darla."], "¿Qué diferencia hay entre una muñeca muy parecida a un bebé y un bebé de verdad?"))

S[2] = sem("La clasificación de los seres vivos", "Los cinco reinos; criterios para clasificar; la clave dicotómica",
    [("PN", 8, 9), ("CN", 3, 4)],
    ["Para estudiar la enorme variedad de seres vivos, los científicos los <strong>clasifican</strong>: los agrupan según sus características comunes. Hoy se usan cinco grandes grupos o <strong>reinos</strong>: "
     "<strong>animales</strong>, <strong>plantas</strong>, <strong>hongos</strong>, <strong>protistas</strong> (como las algas y las amebas) y <strong>bacterias</strong>.",
     "Una herramienta para clasificar es la <strong>clave dicotómica</strong>: una serie de preguntas con dos respuestas posibles (sí o no) que nos van llevando hasta identificar un ser vivo. "
     "¡El primer «clasificador» fue Adán, que puso nombre a los animales! (Génesis 2:19)."],
    ["Clasificar: agrupar por características comunes.", "Cinco reinos: animales, plantas, hongos, protistas y bacterias.", "Clave dicotómica: preguntas con dos opciones."],
    [CARP + "hacé la experiencia «Clave dicotómica» (págs. 3 y 4).",
     "<strong>Juego de clasificación:</strong> recortá 20 imágenes de seres vivos y clasificalas de dos maneras distintas (por reino, por dónde viven, por cómo se mueven).",
     "Armá tu propia clave dicotómica para identificar a los miembros de tu familia (¿usa anteojos? ¿tiene pelo largo?…).",
     "Dibujá un afiche de los cinco reinos con dos ejemplos de cada uno."],
    ["¿Para qué sirve clasificar los seres vivos?", "Nombrá los cinco reinos con un ejemplo de cada uno.", "¿Qué es una clave dicotómica?"],
    ["6MQ3DLTK2aA", "6tttZ_7Q9a8"],
    bib("Génesis 1:11-12, 21, 24-25", "Según su género", ["Diez veces repite Génesis 1 que Dios creó los seres vivos “según su género” o “según su especie”: las plantas, los peces, las aves, las bestias y los animales que se arrastran.",
        "“E hizo Dios animales de la tierra según su género… Y vio Dios que era bueno” (Génesis 1:25). Cuando clasificamos, descubrimos el orden que Dios puso en la creación."], "¿Qué te dice de Dios que haya creado tanta variedad?"))

S[3] = sem("Las plantas", "Características de las plantas; la fotosíntesis; partes de la planta; diversidad",
    [("PN", 10, 11)],
    ["Las <strong>plantas</strong> son seres vivos que <strong>fabrican su propio alimento</strong> con la luz del Sol, el agua y el aire: este proceso se llama <strong>fotosíntesis</strong> y ocurre sobre todo en las hojas verdes. "
     "Por eso se dice que son <strong>autótrofas</strong>. Además, liberan el oxígeno que respiramos.",
     "Las plantas no se desplazan de un lugar a otro. Sus partes principales son la <strong>raíz</strong> (las sostiene y absorbe agua), el <strong>tallo</strong> (las sostiene y transporta el agua), las <strong>hojas</strong> (hacen la fotosíntesis) y, en muchas, las <strong>flores</strong>, los <strong>frutos</strong> y las <strong>semillas</strong>."],
    ["Las plantas fabrican su alimento: fotosíntesis.", "Liberan oxígeno.", "Raíz, tallo, hojas, flores, frutos y semillas."],
    ["<strong>Experiencia:</strong> tapá una hoja de una planta con papel de aluminio durante una semana y compará su color con las otras. ¿Qué pasó? ¿Por qué?",
     "<strong>Herbario:</strong> juntá diez hojas distintas, prensalas entre hojas de diario debajo de libros pesados y pegalas en tu cuaderno con su nombre.",
     "Dibujá una planta con sus partes y la función de cada una.",
     "Poné una rama de apio o una flor blanca en un vaso con agua y colorante: observá cómo sube el agua por el tallo."],
    ["¿Qué es la fotosíntesis? ¿Qué necesita la planta para hacerla?", "Nombrá las partes de una planta y su función.", "¿Por qué decimos que las plantas son autótrofas?"],
    ["ThbSPNlRz0o", "-2uaY6dSuXQ"],
    bib("Génesis 1:11-12, 29-30", "Toda planta verde", ["El tercer día, Dios dijo: “Produzca la tierra hierba verde, hierba que dé semilla; árbol de fruto que dé fruto según su género, que su semilla esté en él” (Génesis 1:11).",
        "Y le dio a los animales y a las personas las plantas como alimento (Génesis 1:29-30). Las plantas son el primer eslabón de la alimentación de toda la creación."], "¿Qué comiste hoy que venga de una planta? ¡Dale gracias a Dios!"))

S[4] = sem("Los animales", "Características de los animales; vertebrados e invertebrados; cómo se alimentan",
    [("PN", 12, 13)],
    ["Los <strong>animales</strong> no fabrican su alimento: lo obtienen comiendo otros seres vivos (son <strong>heterótrofos</strong>). Pueden ser <strong>herbívoros</strong> (comen plantas), <strong>carnívoros</strong> (comen otros animales) u <strong>omnívoros</strong> (comen de todo). "
     "La mayoría se <strong>desplaza</strong> para buscar alimento, refugio o escapar del peligro.",
     "Se clasifican en <strong>vertebrados</strong>, que tienen columna vertebral y esqueleto interno (peces, anfibios, reptiles, aves y mamíferos), e <strong>invertebrados</strong>, que no la tienen (insectos, arañas, gusanos, caracoles, estrellas de mar). "
     "¡Más del 95 % de los animales son invertebrados!"],
    ["Animales: heterótrofos; herbívoros, carnívoros u omnívoros.", "Vertebrados: peces, anfibios, reptiles, aves, mamíferos.", "Invertebrados: sin columna vertebral (insectos, arañas, gusanos…)."],
    ["<strong>Cuadro comparativo de vertebrados:</strong> grupo · cubierta del cuerpo (escamas, plumas, pelos, piel húmeda) · cómo respira · dónde vive · un ejemplo argentino.",
     "<strong>Búsqueda de bichos:</strong> levantá piedras o macetas del jardín y observá con la lupa los invertebrados. Dibujá tres y volvé a dejarlos en su lugar.",
     "<strong>Collage:</strong> armá una lámina con animales herbívoros, carnívoros y omnívoros.",
     "<strong>Entrevista:</strong> si conocés a un veterinario o a alguien que cuide animales, preguntale qué come cada uno y por qué."],
    ["¿Qué diferencia hay entre un animal herbívoro, uno carnívoro y uno omnívoro?", "Nombrá los cinco grupos de vertebrados con un ejemplo.", "Escribí cinco invertebrados."],
    ["5hOBFMX_JPE", "LtEALRiMauM"],
    bib("Job 12:7-10", "Pregunta a las bestias", ["“Y en efecto, pregunta ahora a las bestias, y ellas te enseñarán; A las aves de los cielos, y ellas te lo mostrarán… ¿Qué cosa de todas estas no entiende Que la mano de Jehová la hizo? En su mano está el alma de todo viviente” (Job 12:7-10).",
        "Cada animal, con su forma y sus habilidades, nos enseña algo de la sabiduría de su Creador."], "¿Qué animal te enseña algo sobre Dios? Por ejemplo, la hormiga (Proverbios 6:6-8)."))

S[5] = sem("Microorganismos y hongos", "Bacterias y otros microorganismos; los hongos; usos y cuidados; el microscopio",
    [("PN", 14, 17)],
    ["Los <strong>microorganismos</strong> son seres vivos tan pequeños que solo se ven con microscopio. Muchos son útiles: algunas <strong>bacterias</strong> transforman la leche en yogur y otras viven en nuestro intestino y nos ayudan a digerir. "
     "Otros pueden causar enfermedades; por eso es tan importante <strong>lavarse las manos</strong>.",
     "Los <strong>hongos</strong> no son plantas: no hacen fotosíntesis. Se alimentan descomponiendo restos de otros seres vivos. Hay hongos grandes, como los champiñones, y otros microscópicos, como las <strong>levaduras</strong>, que hacen crecer el pan, y los <strong>mohos</strong>, que aparecen en los alimentos viejos."],
    ["Microorganismos: solo se ven con microscopio.", "Bacterias útiles (yogur) y dañinas (enfermedades).", "Hongos: champiñones, levaduras y mohos; descomponen."],
    ["<strong>Experiencia con levadura:</strong> en una botella con agua tibia, azúcar y levadura, colocá un globo en el pico. Esperá una hora: ¿qué pasa? Las levaduras producen un gas.",
     "<strong>Experiencia del moho:</strong> dejá una rodaja de pan húmedo en una bolsa cerrada durante una semana y observalo con la lupa cada día (¡no lo abras ni lo huelas!).",
     "Hagan pan casero en familia y observen cómo la levadura hace crecer la masa.",
     "Leé la técnica del libro (pág. 16) y resolvé el «Repasando…» del capítulo 1 (pág. 17)."],
    ["¿Qué son los microorganismos? Nombrá uno útil y uno dañino.", "¿Por qué los hongos no son plantas?", "Escribí la conclusión de la experiencia con levadura."],
    ["sjXegsXg7V8", "KNgS8vkB0Eo"],
    bib("Mateo 13:33 · Levítico 13:47-52", "La levadura", ["Jesús dijo: “El reino de los cielos es semejante a la levadura que tomó una mujer, y escondió en tres medidas de harina, hasta que todo fue leudado” (Mateo 13:33).",
        "Un poquito de levadura transforma toda la masa. Así, el evangelio va transformando, desde adentro, el corazón de las personas."], "¿Cómo puede una persona que ama a Jesús transformar a su familia o su barrio?"))

# ------------------------------------------------------------------ Unidad 2 · Nacer, crecer, sostenerse y moverse (cap. 2)
S[6] = sem("La reproducción de los animales", "Ovíparos, vivíparos y ovovivíparos; fecundación interna y externa",
    [("PN", 18, 19)],
    ["Los animales se <strong>reproducen</strong>: tienen crías que se parecen a ellos. En la mayoría se necesita un macho y una hembra. Según dónde se desarrolla la cría, los animales son <strong>ovíparos</strong> "
     "(la cría se desarrolla dentro de un huevo, fuera del cuerpo de la madre: aves, la mayoría de los peces, reptiles, insectos) o <strong>vivíparos</strong> (la cría se desarrolla dentro del cuerpo de la madre: la mayoría de los mamíferos).",
     "Algunos son <strong>ovovivíparos</strong>: el huevo queda dentro de la madre hasta que nace la cría (algunos tiburones y serpientes)."],
    ["Los animales se reproducen y tienen crías parecidas a ellos.", "Ovíparos: nacen de huevos.", "Vivíparos: se desarrollan dentro de la madre."],
    ["<strong>Cuadro comparativo:</strong> ovíparos / vivíparos: dónde se desarrolla la cría, cómo se alimenta, cinco ejemplos.",
     "<strong>Juego de cartas:</strong> hacé tarjetas con animales; un familiar saca una y vos decís si es ovíparo o vivíparo.",
     "Observá un huevo de gallina abierto en un plato e identificá la cáscara, la clara y la yema. ¿Para qué sirve cada parte?",
     "<strong>Collage:</strong> armá una lámina «Mamás y crías» con fotos de animales y sus bebés."],
    ["¿Qué es un animal ovíparo? ¿Y uno vivíparo? Tres ejemplos de cada uno.", "¿Qué partes tiene un huevo de gallina y para qué sirve cada una?", "¿Qué animales son ovovivíparos?"],
    ["O7SJYmZiLZ4", "1Qpx5sXit2s"],
    bib("Génesis 1:22", "Fructificad y multiplicaos", ["Al crear a los peces y las aves, “Dios los bendijo, diciendo: Fructificad y multiplicaos, y llenad las aguas en los mares, y multiplíquense las aves en la tierra” (Génesis 1:22).",
        "Cada cría que nace es parte de la bendición de Dios, que sigue llenando la tierra de vida."], "¿Qué crías de animales viste nacer o crecer? ¿Qué sentiste?"))

S[7] = sem("El cortejo y el cuidado de las crías", "Cómo buscan pareja los animales; nidos; cuidado parental",
    [("PN", 20, 21)],
    ["Antes de reproducirse, muchos animales realizan un <strong>cortejo</strong>: el macho muestra sus colores, canta, baila o construye un nido para atraer a la hembra. Por ejemplo, el <strong>hornero</strong> construye con barro su nido en forma de horno, y el pavo real despliega su cola.",
     "Después, muchos animales <strong>cuidan a sus crías</strong>: las alimentan, las abrigan, las defienden y les enseñan a buscar comida. Los mamíferos <strong>amamantan</strong> a sus crías con leche. Otros, como muchos peces e insectos, ponen muchísimos huevos y no los cuidan."],
    ["Cortejo: conductas para formar pareja.", "Nidos y madrigueras para proteger a las crías.", "Cuidado parental: alimentar, abrigar, defender y enseñar."],
    ["Observá un nido de hornero (o una foto) y dibujalo por fuera y por dentro.",
     "Investigá tres animales que cuidan mucho a sus crías y uno que no las cuida. Armá un cuadro.",
     "<strong>Entrevista:</strong> preguntale a tu mamá, papá o abuelos qué cuidados necesitaste vos cuando eras bebé.",
     "<strong>Lección oral:</strong> contá cómo cuida a sus crías un animal que te guste."],
    ["¿Qué es el cortejo? Da dos ejemplos.", "¿Cómo cuidan los mamíferos a sus crías?", "¿Por qué algunos animales ponen tantos huevos?"],
    ["UcGKVBYM5d0"],
    bib("Mateo 23:37 · Deuteronomio 32:11-12", "Como la gallina junta a sus pollitos", ["Jesús dijo: “¡Jerusalén, Jerusalén…! ¡Cuántas veces quise juntar a tus hijos, como la gallina junta sus polluelos debajo de las alas, y no quisiste!” (Mateo 23:37).",
        "Dios cuida a su pueblo “como el águila que excita su nidada, revolotea sobre sus pollos, extiende sus alas, los toma, los lleva sobre sus plumas” (Deuteronomio 32:11)."], "¿En qué se parece el cuidado de Dios al de una gallina con sus pollitos?"))

S[8] = sem("El desarrollo de los animales", "Desarrollo directo e indirecto; la metamorfosis de la mariposa y la rana",
    [("PN", 22, 23)],
    ["Algunos animales nacen parecidos a sus padres y simplemente crecen: tienen <strong>desarrollo directo</strong> (perros, gallinas, tortugas). Otros cambian muchísimo de forma a lo largo de su vida: tienen <strong>desarrollo indirecto</strong> o <strong>metamorfosis</strong>.",
     "La <strong>mariposa</strong> pasa por cuatro etapas: <strong>huevo → larva</strong> (oruga) <strong>→ pupa</strong> (crisálida) <strong>→ adulto</strong>. La <strong>rana</strong> nace del huevo como un <strong>renacuajo</strong> que vive en el agua y respira por branquias; después le salen patas, pierde la cola y se convierte en rana."],
    ["Desarrollo directo: la cría se parece al adulto.", "Metamorfosis de la mariposa: huevo, oruga, crisálida, mariposa.", "Metamorfosis de la rana: huevo, renacuajo, rana."],
    ["<strong>Criadero de orugas:</strong> si encontrás una oruga en una planta del jardín (con un adulto), ponela en un frasco con hojas de esa planta y tapa con tela agujereada. Registrá día a día su transformación y después liberá la mariposa.",
     "Dibujá en un círculo el ciclo de vida de la mariposa y en otro el de la rana.",
     "<strong>Cuadro comparativo:</strong> desarrollo directo / indirecto, con tres ejemplos.",
     "Mirá los videos y explicá en voz alta qué pasa dentro de la crisálida."],
    ["¿Qué es la metamorfosis?", "Escribí las etapas de la metamorfosis de la mariposa y de la rana.", "Nombrá tres animales con desarrollo directo."],
    ["9HrGzMO6DF8", "EbJSFQ5gYfg"],
    bib("2 Corintios 5:17 · Romanos 12:2", "Una nueva criatura", ["La oruga se transforma en mariposa. La Biblia dice: “De modo que si alguno está en Cristo, nueva criatura es; las cosas viejas pasaron; he aquí todas son hechas nuevas” (2 Corintios 5:17).",
        "“No os conforméis a este siglo, sino transformaos por medio de la renovación de vuestro entendimiento” (Romanos 12:2)."], "¿Qué cambia en una persona cuando empieza a seguir a Jesús?"))

S[9] = sem("Las plantas sin flor", "Musgos y helechos; las esporas; las coníferas",
    [("PN", 24, 25)],
    ["No todas las plantas tienen flores. Los <strong>musgos</strong> y los <strong>helechos</strong> se reproducen por <strong>esporas</strong>: unas células diminutas que se forman en cápsulas (en los musgos) o en puntitos marrones debajo de las hojas (en los helechos). "
     "Cuando caen en un lugar húmedo, crece una nueva planta. Por eso viven en lugares húmedos y sombríos.",
     "Las <strong>coníferas</strong>, como los pinos y las araucarias, tampoco tienen flores verdaderas, pero sí <strong>semillas</strong>, que se forman en las <strong>piñas</strong>."],
    ["Musgos y helechos: se reproducen por esporas.", "Necesitan humedad.", "Coníferas (pinos, araucarias): semillas en piñas."],
    ["Buscá un helecho, dá vuelta una hoja y observá con la lupa los puntitos marrones (soros). Dibujalos.",
     "Observá un musgo con la lupa y dibujalo en tu cuaderno de científico.",
     "Juntá piñas de pino, observá dónde están las semillas e intentá hacer germinar alguna.",
     "<strong>Mini terrario:</strong> en un frasco de vidrio con piedritas, tierra y un poco de musgo, armá un pequeño ambiente húmedo y cerralo. Observá cómo el agua circula."],
    ["¿Cómo se reproducen los musgos y los helechos?", "¿Por qué viven en lugares húmedos?", "¿Dónde se forman las semillas de los pinos?"],
    ["fxkn4PCp8cg", "I-DQaEjuphQ"],
    bib("Isaías 41:19-20", "Para que vean y conozcan", ["“Daré en el desierto cedros, acacias, arrayanes y olivos; pondré en la soledad cipreses, pinos y bojes juntamente, para que vean y conozcan, y adviertan y entiendan todos, que la mano de Jehová hace esto” (Isaías 41:19-20).",
        "Hasta las plantas más pequeñas, como los musgos, muestran la mano de Dios."], "¿Qué planta pequeña te sorprendió al mirarla con la lupa?"))

S[10] = sem("Las plantas con flor", "Partes de la flor; polinización; fruto y semilla; germinación; reproducción por esquejes",
    [("PN", 26, 27), ("CN", 5, 6)],
    ["En las plantas con flor, la <strong>flor</strong> es el órgano de reproducción. Tiene <strong>pétalos</strong> de colores, <strong>estambres</strong> (que producen el polen) y el <strong>pistilo</strong> (que contiene los óvulos). "
     "En la <strong>polinización</strong>, el polen viaja de una flor a otra, llevado por el viento o por animales como las abejas, los picaflores y las mariposas.",
     "Después, el pistilo se transforma en el <strong>fruto</strong>, y los óvulos en <strong>semillas</strong>. Cuando una semilla cae en un lugar adecuado, <strong>germina</strong> y crece una nueva planta. "
     "Muchas plantas también pueden reproducirse a partir de un pedacito de tallo o de hoja (un <strong>esqueje</strong>), como las suculentas."],
    ["Flor: pétalos, estambres (polen) y pistilo (óvulos).", "Polinización: el polen viaja por el viento o los animales.", "Flor → fruto con semillas → germinación."],
    [CARP + "hacé la experiencia «Suculentas» y reproducí una suculenta a partir de una hoja (págs. 5 y 6).",
     "<strong>Disección de una flor:</strong> con un adulto, abrí una flor grande (lirio, azucena, flor de zapallo) y pegá sus partes en el cuaderno con nombres.",
     "<strong>Germinador:</strong> poné porotos sobre algodón húmedo en un frasco y registrá con dibujos cómo germinan durante dos semanas.",
     "Cortá frutas por la mitad (tomate, manzana, durazno, morrón) y contá sus semillas."],
    ["Nombrá las partes de la flor y su función.", "¿Qué es la polinización? ¿Quiénes ayudan?", "¿Qué necesita una semilla para germinar?"],
    ["gYjTtWBCUnw", "pyGWP1rvQ9Q"],
    bib("Juan 12:24 · Gálatas 6:7", "Si el grano de trigo no cae", ["Jesús dijo: “De cierto, de cierto os digo, que si el grano de trigo no cae en la tierra y muere, queda solo; pero si muere, lleva mucho fruto” (Juan 12:24).",
        "Jesús hablaba de su muerte en la cruz: por su sacrificio, muchísimas personas reciben vida. “Todo lo que el hombre sembrare, eso también segará” (Gálatas 6:7)."], "¿Qué «semillas» buenas podés sembrar esta semana con tus palabras y acciones?"))

S[11] = sem("El sostén y la locomoción de los animales", "Esqueleto interno y externo; cómo se desplazan los animales",
    [("PN", 28, 31)],
    ["Los animales tienen estructuras de <strong>sostén</strong> que les dan forma y los protegen. Los vertebrados tienen un <strong>esqueleto interno</strong> (endoesqueleto) de huesos. Los insectos, las arañas y los cangrejos tienen un <strong>esqueleto externo</strong> (exoesqueleto), una cubierta dura que deben cambiar para crecer. "
     "Otros, como los caracoles, tienen <strong>caparazón</strong>, y algunos, como las lombrices y las medusas, no tienen esqueleto rígido.",
     "Para <strong>desplazarse</strong>, los animales caminan, corren, saltan, reptan, nadan o vuelan. Cada uno tiene estructuras adecuadas: patas, alas, aletas, o músculos que se contraen como en la lombriz."],
    ["Endoesqueleto: huesos internos (vertebrados).", "Exoesqueleto: cubierta externa dura (insectos, arañas, cangrejos).", "Locomoción: caminar, saltar, reptar, nadar, volar."],
    ["<strong>Cuadro comparativo:</strong> animal · tipo de sostén · forma de desplazamiento · estructura que usa (patas, alas, aletas…). Incluí diez animales.",
     "Observá con la lupa una lombriz sobre un papel húmedo y describí cómo se mueve (después devolvela a la tierra).",
     "Buscá en el jardín un exoesqueleto vacío de cigarra o la cáscara de un caracol.",
     "<strong>Juego de mímica:</strong> imitá cómo se desplaza un animal y que tu familia adivine cuál es."],
    ["¿Qué diferencia hay entre el endoesqueleto y el exoesqueleto?", "Nombrá cinco formas de desplazamiento con un animal de ejemplo.", "¿Por qué los insectos tienen que cambiar su exoesqueleto?"],
    ["1QaIXCqH7Oo", "QE_34PIztZs"],
    bib("Job 39:13, 19, 26-27", "El avestruz, el caballo y el águila", ["Dios le mostró a Job sus animales: el avestruz que corre más rápido que el caballo, el caballo valiente, el gavilán que “vuela… y extiende hacia el sur sus alas”, y el águila que “se remonta” (Job 39:13-27).",
        "Cada animal tiene un diseño perfecto para moverse en su ambiente."], "¿Qué animal te parece mejor diseñado para moverse? ¿Por qué?"))

S[12] = sem("El sostén y los movimientos de las plantas", "Tallos herbáceos y leñosos; tropismos: las plantas responden a la luz y la gravedad",
    [("PN", 32, 37), ("CN", 17, 18)],
    ["Las plantas también tienen estructuras de sostén. Algunas tienen <strong>tallos herbáceos</strong> (blandos y verdes, como el perejil) y otras, <strong>tallos leñosos</strong> (duros, de madera, como los árboles). "
     "Las enredaderas se sostienen enroscándose en otras plantas o en paredes.",
     "Aunque no se desplazan, las plantas <strong>se mueven</strong>: los tallos crecen hacia la luz (<strong>fototropismo</strong>), las raíces crecen hacia abajo (<strong>geotropismo</strong>) y algunas plantas cierran sus hojas al tocarlas, como la mimosa, o abren sus flores de día, como el girasol, que sigue al Sol."],
    ["Tallos herbáceos (blandos) y leñosos (de madera).", "Fototropismo: hacia la luz. Geotropismo: la raíz hacia abajo.", "Las plantas responden a estímulos."],
    ["<strong>Experiencia del laberinto:</strong> en una caja de zapatos con tabiques de cartón y un agujero en un extremo, poné una papa con brotes o una planta de poroto. En unas semanas verás cómo el tallo busca la luz.",
     "Poné una planta en maceta cerca de la ventana y girala cada tres días. ¿Qué pasa con el tallo?",
     "Leé la técnica del libro (pág. 36) y resolvé el «Repasando…» del capítulo 2 (pág. 37).",
     "<strong>Lección oral:</strong> explicá con dibujos los tropismos."],
    ["¿Qué diferencia hay entre un tallo herbáceo y uno leñoso?", "¿Qué es el fototropismo? ¿Y el geotropismo?", "Escribí la hipótesis y la conclusión de la experiencia del laberinto."],
    ["u98R0JQz0qk", "j-yv-x4Ni5g"],
    bib("Juan 8:12 · Salmo 1:3", "Crecer hacia la luz", ["Las plantas crecen hacia la luz porque la necesitan para vivir. Jesús dijo: “Yo soy la luz del mundo; el que me sigue, no andará en tinieblas, sino que tendrá la luz de la vida” (Juan 8:12).",
        "El que ama la Palabra de Dios “será como árbol plantado junto a corrientes de aguas” (Salmo 1:3)."], "¿Cómo podés «crecer hacia la luz» de Jesús cada día?"))

# ------------------------------------------------------------------ Unidad 3 · Los ambientes y el cuerpo humano (caps. 3 y 4)
S[13] = sem("Los ambientes aeroterrestres", "Componentes del ambiente; adaptaciones de los seres vivos",
    [("PN", 38, 39), ("YA", 340, 340), ("YA", 344, 349)],
    ["Un <strong>ambiente aeroterrestre</strong> es el que está formado por el aire y el suelo, como un bosque, un pastizal o un desierto. Tiene <strong>componentes no vivos</strong> (el suelo, el agua, la luz, la temperatura, el aire) "
     "y <strong>componentes vivos</strong> (plantas, animales, hongos, microorganismos), que se relacionan entre sí.",
     "Los seres vivos tienen <strong>adaptaciones</strong>, características que les permiten vivir en su ambiente: el cactus guarda agua en su tallo y tiene espinas en lugar de hojas; el guanaco tiene un pelaje espeso para el frío; "
     "el yaguareté tiene manchas para esconderse en la selva."],
    ["Ambiente aeroterrestre: aire + suelo.", "Componentes vivos y no vivos.", "Adaptaciones: características para vivir en un ambiente."],
    ["Leé en <em>Yo amo aprender 4</em> las páginas sobre los ambientes aeroterrestres y resolvé las actividades.",
     "<strong>Observación de campo:</strong> elegí un metro cuadrado del patio o de una plaza, marcalo con un hilo y anotá todos los componentes vivos y no vivos que encuentres.",
     "<strong>Cuadro de adaptaciones:</strong> ser vivo · ambiente · adaptación · para qué le sirve (cinco ejemplos).",
     "Dibujá un cactus y un helecho y explicá por qué viven en ambientes distintos."],
    ["¿Qué es un ambiente aeroterrestre?", "Nombrá tres componentes vivos y tres no vivos.", "¿Qué es una adaptación? Da dos ejemplos."],
    ["yoZFg8y_Gls", "QZ8otMadpeg"],
    bib("Salmo 104:16-18", "Cada uno en su lugar", ["“Se llenan de savia los árboles de Jehová, Los cedros del Líbano que él plantó. Allí anidan las aves; En las hayas hace su casa la cigüeña. Los montes altos para las cabras monteses; Las peñas, madrigueras para los conejos” (Salmo 104:16-18).",
        "Dios preparó un lugar para cada criatura y la equipó para vivir allí."], "¿Qué lugar preparó Dios para vos? ¿Qué «adaptaciones» te dio para servirle?"))

S[14] = sem("Los ambientes del norte", "La selva misionera, las yungas, el monte chaqueño y la puna",
    [("PN", 40, 41), ("YA", 350, 353)],
    ["En el norte argentino hay ambientes muy distintos. La <strong>selva misionera</strong> y las <strong>yungas</strong> (en Salta, Jujuy y Tucumán) son cálidas y muy lluviosas, con árboles altísimos, lianas, helechos, orquídeas, monos, tucanes y el <strong>yaguareté</strong>.",
     "El <strong>monte chaqueño</strong> tiene quebrachos, algarrobos y animales como el oso hormiguero y el tatú carreta. En la <strong>puna</strong>, alta, fría y seca, viven las vicuñas, las llamas y los flamencos, y crecen pastos duros y arbustos bajos."],
    ["Selva misionera y yungas: cálidas y lluviosas.", "Monte chaqueño: quebrachos, algarrobos.", "Puna: alta, fría y seca; vicuñas y llamas."],
    ["Leé en <em>Yo amo aprender 4</em> las páginas sobre los ambientes y completá las actividades.",
     "<strong>Cuadro comparativo:</strong> selva / monte / puna: clima, plantas, animales, una adaptación.",
     "<strong>Collage:</strong> armá una lámina de la selva misionera con capas: árboles altos, árboles medianos, arbustos y suelo.",
     "Investigá por qué el yaguareté está en peligro y qué se hace para protegerlo."],
    ["¿Cómo es la selva misionera?", "Nombrá dos animales y dos plantas del monte chaqueño.", "¿Qué adaptaciones tienen los animales de la puna?"],
    ["chh3SDEQM9s", "lI6vFwHQlqY"],
    bib("Salmo 50:10-11", "Mías son todas las bestias del bosque", ["Dios dice: “Porque mía es toda bestia del bosque, Y los millares de animales en los collados. Conozco a todas las aves de los montes, Y todo lo que se mueve en los campos me pertenece” (Salmo 50:10-11).",
        "El yaguareté, la vicuña y el tucán son de Dios, y nos los confió para cuidarlos."], "¿Qué podemos hacer para proteger a los animales en peligro?"))

S[15] = sem("Los ambientes del centro", "El pastizal pampeano, el espinal y el monte; ambientes modificados por las personas",
    [("PN", 42, 43), ("YA", 354, 357)],
    ["En el centro del país está el <strong>pastizal pampeano</strong>: una llanura con pastos altos, donde antes vivían el venado de las pampas, el ñandú y la vizcacha. Hoy casi todo el pastizal se transformó en campos de cultivo y de ganadería.",
     "Alrededor está el <strong>espinal</strong>, con caldenes, algarrobos y chañares, y hacia el oeste el <strong>monte</strong>, seco, con jarillas y cactus. Muchas especies están amenazadas porque su ambiente fue modificado."],
    ["Pastizal pampeano: llanura con pastos; hoy, cultivos.", "Espinal: caldenes y algarrobos. Monte: seco, jarillas y cactus.", "Las personas modifican los ambientes."],
    ["Terminá en <em>Yo amo aprender 4</em> el capítulo de los ambientes.",
     "Buscá información sobre el <strong>venado de las pampas</strong>: ¿por qué casi desapareció? ¿Dónde vive hoy?",
     "<strong>Antes y ahora:</strong> dibujá el pastizal pampeano como era hace 300 años y como es hoy.",
     "<strong>Lección oral:</strong> explicá cómo cambió el ambiente pampeano por la acción de las personas."],
    ["¿Cómo era el pastizal pampeano? ¿Cómo es hoy?", "Nombrá dos animales del pastizal.", "¿Por qué hay especies en peligro?"],
    ["rcayFWI9DDM", "yZQRT9ohptM"],
    bib("Proverbios 12:10 · Génesis 9:9-10", "El pacto con toda la creación", ["Después del diluvio, Dios hizo un pacto con Noé “y con todo ser viviente que está con vosotros; aves, animales y toda bestia de la tierra” (Génesis 9:10).",
        "“El justo cuida de la vida de su bestia” (Proverbios 12:10)."], "¿Qué significa para vos que Dios haya hecho un pacto también con los animales?"))

S[16] = sem("Los ambientes del sur y la Antártida", "Estepa patagónica, bosque andino patagónico, mar y Antártida",
    [("PN", 44, 47), ("CN", 7, 8), ("CN", 19, 20)],
    ["En el sur está la <strong>estepa patagónica</strong>, fría, ventosa y seca, con arbustos bajos y animales como el guanaco, el choique y el zorro. Junto a la cordillera crece el <strong>bosque andino patagónico</strong>, húmedo, con coihues, lengas, arrayanes y el huemul.",
     "En las costas viven pingüinos, lobos marinos y ballenas francas. Más al sur, la <strong>Antártida</strong> es el lugar más frío del planeta: casi todo está cubierto de hielo, y los seres vivos —pingüinos emperador, focas, krill— tienen adaptaciones asombrosas, como capas de grasa y plumas impermeables."],
    ["Estepa patagónica: fría, ventosa y seca.", "Bosque andino patagónico: húmedo; coihues, lengas, huemul.", "Antártida: hielo, pingüinos, focas y krill."],
    [CARP + "hacé la experiencia «Áreas protegidas» (págs. 7 y 8).",
     "<strong>Experiencia de la grasa:</strong> meté una mano en agua helada y medí cuánto aguantás. Después cubrí un dedo con manteca dentro de un guante de látex y repetí. ¿Cómo protege la grasa a las focas y los pingüinos?",
     "Resolvé el «Repasando…» del capítulo 3 en el libro (pág. 47).",
     "<strong>Cuadro final de ambientes:</strong> norte / centro / sur / Antártida: clima, plantas, animales, adaptaciones."],
    ["¿Cómo es la estepa patagónica?", "¿Qué adaptaciones tienen los animales de la Antártida?", "Escribí la conclusión de la experiencia de la grasa."],
    ["hK6C874dZ5U", "FHAVTETm9xY"],
    bib("Job 37:6, 10 · Job 38:22, 29-30", "Los tesoros de la nieve", ["Dios “dice a la nieve: Desciende a la tierra” (Job 37:6). “Por el soplo de Dios se da el hielo, Y las anchas aguas se congelan” (Job 37:10).",
        "Dios le preguntó a Job: “¿Has entrado tú en los tesoros de la nieve?” (Job 38:22). Incluso en el lugar más frío, Dios sostiene la vida."], "¿Qué te sorprende de los animales que viven en la Antártida?"))

S[17] = sem("El esqueleto humano", "Los huesos; funciones del esqueleto: sostén, protección y movimiento; el calcio",
    [("PN", 48, 49), ("CN", 9, 10)],
    ["Nuestro cuerpo se sostiene gracias al <strong>esqueleto</strong>, formado por <strong>206 huesos</strong> en un adulto. Cumple tres funciones: <strong>sostén</strong> (nos da forma), <strong>protección</strong> (el cráneo protege el cerebro; las costillas, el corazón y los pulmones) y <strong>movimiento</strong> (junto con los músculos).",
     "Los huesos son órganos vivos: crecen y se reparan. Necesitan <strong>calcio</strong> (que está en la leche, el queso, el yogur y las verduras de hoja verde), vitamina D (que se forma con el sol) y ejercicio. "
     "Hay huesos <strong>largos</strong> (fémur), <strong>cortos</strong> (los de la muñeca) y <strong>planos</strong> (el cráneo, el omóplato)."],
    ["206 huesos en un adulto.", "Funciones: sostén, protección y movimiento.", "Huesos sanos: calcio, sol y ejercicio."],
    [CARP + "hacé la experiencia «El calcio en los huesos» (págs. 9 y 10).",
     "<strong>Experiencia del hueso de pollo:</strong> dejá un hueso de pollo limpio en vinagre durante una semana. ¿Qué pasa? El vinagre disuelve el calcio y el hueso queda blando.",
     "<strong>Esqueleto de papel:</strong> dibujá y recortá los huesos principales y armalos con broches mariposa para que se muevan.",
     "Palpá tus huesos y buscá: cráneo, clavícula, costillas, columna, húmero, fémur, rótula."],
    ["¿Cuáles son las funciones del esqueleto?", "Nombrá un hueso largo, uno corto y uno plano.", "¿Qué necesitan los huesos para estar sanos?"],
    ["qBNb8FwOlzQ", "NknwJY-ywFw"],
    bib("Salmo 139:13-15 · Ezequiel 37:4-6", "Formado en lo secreto", ["“Porque tú formaste mis entrañas; Tú me hiciste en el vientre de mi madre… No fue encubierto de ti mi cuerpo, Bien que en oculto fui formado” (Salmo 139:13, 15).",
        "En una visión, Dios le mostró a Ezequiel un valle de huesos secos y dijo: “He aquí, yo hago entrar espíritu en vosotros, y viviréis” (Ezequiel 37:5)."], "Contá cuántos huesos tiene tu mano (¡son 27!). ¿Qué te dice eso del cuidado con que Dios te hizo?"))

S[18] = sem("Los músculos", "Músculos voluntarios e involuntarios; cómo se contraen y se relajan; cuidar el cuerpo",
    [("PN", 50, 51)],
    ["Los <strong>músculos</strong> están unidos a los huesos por los <strong>tendones</strong>. Cuando un músculo se <strong>contrae</strong> (se acorta), tira del hueso y lo mueve; cuando se <strong>relaja</strong>, vuelve a su lugar. Por eso trabajan en pareja: "
     "cuando el bíceps se contrae, el brazo se dobla; cuando se contrae el tríceps, se estira.",
     "Hay músculos <strong>voluntarios</strong>, que movemos cuando queremos (los de los brazos y las piernas), e <strong>involuntarios</strong>, que funcionan solos (el corazón, el estómago). Para mantenerlos sanos hay que hacer <strong>ejercicio</strong>, comer bien y descansar."],
    ["Los músculos mueven los huesos al contraerse.", "Trabajan en pareja: bíceps y tríceps.", "Voluntarios e involuntarios; el corazón es un músculo."],
    ["<strong>Modelo del brazo:</strong> con dos tiras de cartón, un broche mariposa y dos globos alargados, armá un brazo que muestre cómo trabajan el bíceps y el tríceps.",
     "Poné la mano sobre tu bíceps y doblá el brazo: ¿qué sentís? Repetí con el tríceps.",
     "<strong>Plan de ejercicio familiar:</strong> armá una rutina de 15 minutos con saltos, estiramientos y una caminata, y hacela toda la semana.",
     "Tomá tu pulso en reposo y después de saltar un minuto. ¿Por qué cambia?"],
    ["¿Cómo mueven los músculos a los huesos?", "Explicá la diferencia entre músculos voluntarios e involuntarios.", "¿Por qué el corazón es un músculo involuntario?"],
    ["w8PnlLptHXE", "irrqXpu9XX8"],
    bib("1 Corintios 6:19-20 · 1 Timoteo 4:8", "El cuerpo, templo de Dios", ["“¿O ignoráis que vuestro cuerpo es templo del Espíritu Santo, el cual está en vosotros…? Porque habéis sido comprados por precio; glorificad, pues, a Dios en vuestro cuerpo” (1 Corintios 6:19-20).",
        "“El ejercicio corporal para poco es provechoso, pero la piedad para todo aprovecha” (1 Timoteo 4:8). Cuidamos el cuerpo y también el alma."], "¿Cómo podés cuidar el cuerpo que Dios te dio?"))

S[19] = sem("Las articulaciones", "Articulaciones móviles, semimóviles y fijas; la postura; prevenir lesiones",
    [("PN", 52, 55), ("YA", 358, 365)],
    ["Las <strong>articulaciones</strong> son las uniones entre los huesos. Hay articulaciones <strong>móviles</strong>, que permiten mucho movimiento (el hombro, la rodilla, el codo), <strong>semimóviles</strong>, que se mueven poco (las de la columna vertebral) "
     "y <strong>fijas</strong>, que no se mueven (las del cráneo).",
     "Para cuidar el esqueleto, los músculos y las articulaciones hay que mantener una buena <strong>postura</strong> al sentarse y al cargar la mochila, entrar en calor antes de hacer deporte y usar protección en la bicicleta o los patines."],
    ["Articulaciones móviles, semimóviles y fijas.", "Buena postura al sentarse y al cargar peso.", "Entrar en calor y usar protección."],
    ["Leé en <em>Yo amo aprender 4</em> el capítulo sobre el sostén y resolvé las actividades.",
     "<strong>Investigación con el cuerpo:</strong> mové cada articulación (cuello, hombro, codo, muñeca, cadera, rodilla, tobillo) y anotá en un cuadro hacia dónde se mueve.",
     "Pedile a un familiar que te saque una foto sentado estudiando. ¿Tu postura es buena? Hacé un cartel con consejos.",
     "Resolvé el «Repasando…» del capítulo 4 en el libro (pág. 55)."],
    ["¿Qué es una articulación? Nombrá los tres tipos con un ejemplo.", "Escribí tres consejos para cuidar la postura.", "¿Qué sistema forman los huesos, los músculos y las articulaciones?"],
    ["gwK5f2cyhgc", "lu8t5lMV7Jw"],
    bib("Efesios 4:16 · Colosenses 2:19", "Bien concertado y unido", ["La iglesia es como un cuerpo: “de quien todo el cuerpo, bien concertado y unido entre sí por todas las coyunturas que se ayudan mutuamente… recibe su crecimiento para ir edificándose en amor” (Efesios 4:16).",
        "Las coyunturas son las articulaciones: unen y permiten que el cuerpo se mueva junto."], "¿Cómo podés ser una «coyuntura» que une a tu familia o a tu iglesia?"))

# ------------------------------------------------------------------ Unidad 4 · El Sol en el cielo y los materiales (YA y cap. 5)
S[20] = sem("El Sol en el cielo", "El movimiento aparente del Sol; las sombras a lo largo del día; el día y la noche",
    [("YA", 366, 372)],
    ["Cada día vemos el Sol salir por el <strong>este</strong>, subir hasta lo más alto al <strong>mediodía</strong> (en nuestro país, hacia el norte) y ponerse por el <strong>oeste</strong>. Parece que el Sol se mueve, pero en realidad es la <strong>Tierra la que gira</strong> sobre sí misma: es el <strong>movimiento aparente del Sol</strong>.",
     "Por eso las <strong>sombras</strong> cambian durante el día: a la mañana y a la tarde son largas; al mediodía, cortas. La Tierra tarda 24 horas en dar una vuelta completa (<strong>rotación</strong>), y así se producen el <strong>día</strong> y la <strong>noche</strong>."],
    ["El Sol sale por el este y se pone por el oeste.", "Sombras largas a la mañana y la tarde; cortas al mediodía.", "Rotación de la Tierra (24 h): el día y la noche."],
    ["Leé en <em>Yo amo aprender 4</em> «El Sol en el cielo» y resolvé las actividades.",
     "<strong>Reloj de sol:</strong> clavá un palito en el patio y marcá con piedritas la punta de su sombra cada hora, de 9 a 17. Medí cada sombra y anotalas en un cuadro.",
     "Con una linterna (el Sol) y una naranja con un palillo (la Tierra), mostrá en un cuarto oscuro cómo se producen el día y la noche.",
     "<strong>Lección oral:</strong> explicá por qué decimos que el movimiento del Sol es «aparente»."],
    ["¿Por qué decimos que el movimiento del Sol es aparente?", "¿Cómo cambian las sombras durante el día?", "¿Qué movimiento produce el día y la noche? ¿Cuánto tarda?"],
    ["6_c-srxDZyg", "1QuuqzXnvwE"],
    bib("Salmo 19:4-6 · Génesis 1:14-16", "Como esposo que sale de su tálamo", ["“En ellos puso tabernáculo para el sol; Y éste, como esposo que sale de su tálamo, Se alegra cual gigante para correr el camino. De un extremo de los cielos es su salida, Y su curso hasta el término de ellos” (Salmo 19:4-6).",
        "El cuarto día, Dios hizo “la lumbrera mayor para que señorease en el día” y puso las lumbreras “para señales para las estaciones, para días y años” (Génesis 1:14-16)."], "¿Qué te enseña de Dios que el Sol salga puntual cada mañana?"))

S[21] = sem("Las estaciones del año", "La traslación de la Tierra; la inclinación del eje; las estaciones y la duración del día",
    [("YA", 373, 379)],
    ["La Tierra, además de girar sobre sí misma, da una vuelta alrededor del Sol que dura un <strong>año</strong> (365 días): es la <strong>traslación</strong>. Como el eje de la Tierra está <strong>inclinado</strong>, durante el año los rayos del Sol llegan más directos a un hemisferio o al otro.",
     "Así se producen las <strong>estaciones</strong>: en verano los días son más largos y el Sol sube más alto; en invierno, los días son más cortos y el Sol está más bajo. Cuando en la Argentina es verano, en Europa es invierno."],
    ["Traslación: una vuelta al Sol en un año.", "El eje inclinado produce las estaciones.", "Verano: días largos y Sol alto. Invierno: días cortos y Sol bajo."],
    ["Terminá en <em>Yo amo aprender 4</em> el capítulo «El Sol en el cielo».",
     "Buscá en el diario o en internet la hora de salida y de puesta del Sol en distintos meses y calculá cuántas horas de luz hay en enero y en julio.",
     "Con la linterna y la naranja inclinada, mostrá por qué hay estaciones.",
     "<strong>Collage de las estaciones:</strong> dividí una hoja en cuatro y pegá imágenes de cada estación en tu provincia."],
    ["¿Qué es la traslación? ¿Cuánto dura?", "¿Por qué hay estaciones?", "¿Por qué cuando acá es verano en Europa es invierno?"],
    ["RRLMBbt778A", "JiEcHB4iT8Q"],
    bib("Eclesiastés 3:1 · Génesis 8:22", "Todo tiene su tiempo", ["“Todo tiene su tiempo, y todo lo que se quiere debajo del cielo tiene su hora” (Eclesiastés 3:1).",
        "“Mientras la tierra permanezca, no cesarán la sementera y la siega, el frío y el calor, el verano y el invierno” (Génesis 8:22). Las estaciones son una promesa fiel de Dios."], "¿Cuál es tu estación favorita? ¿Qué regalos de Dios disfrutás en ella?"))

S[22] = sem("Los materiales", "Materiales naturales y artificiales; propiedades de los materiales",
    [("PN", 56, 57)],
    ["Todos los objetos están hechos de <strong>materiales</strong>. Algunos son <strong>naturales</strong> (la madera, la lana, la piedra, el algodón) y otros son <strong>artificiales</strong>, fabricados por las personas a partir de materiales naturales (el vidrio, el plástico, el papel).",
     "Cada material tiene <strong>propiedades</strong>: puede ser <strong>duro</strong> o blando, <strong>flexible</strong> o rígido, <strong>transparente</strong> u opaco, <strong>impermeable</strong> o absorbente, <strong>buen o mal conductor</strong> del calor. Elegimos el material según para qué vamos a usar el objeto."],
    ["Materiales naturales y artificiales.", "Propiedades: dureza, flexibilidad, transparencia, impermeabilidad, conducción del calor.", "Se elige el material según el uso."],
    ["<strong>Laboratorio de materiales:</strong> juntá muestras (madera, metal, plástico, vidrio, tela, papel, goma) y probá: ¿se raya?, ¿se dobla?, ¿deja pasar la luz?, ¿absorbe el agua? Armá un cuadro.",
     "Recorré la cocina y anotá de qué material es cada objeto y por qué te parece que se eligió ese material.",
     "<strong>Desafío:</strong> diseñá un paraguas con materiales de la casa. ¿Qué propiedad debe tener?",
     "<strong>Lección oral:</strong> explicá tu cuadro de materiales."],
    ["¿Qué diferencia hay entre un material natural y uno artificial? Tres ejemplos de cada uno.", "Nombrá cuatro propiedades de los materiales.", "¿Por qué las ollas son de metal y los mangos de plástico o madera?"],
    ["_a0OxAKSz_Y", "c1lzLt2pGkc"],
    bib("Éxodo 31:1-5", "Bezaleel, el artesano", ["Para construir el tabernáculo, Dios llenó a Bezaleel “del Espíritu de Dios, en sabiduría y en inteligencia, en ciencia y en todo arte, para inventar diseños, para trabajar en oro, en plata y en bronce, y en artificio de piedras… y en artificio de madera” (Éxodo 31:3-5).",
        "Saber trabajar bien los materiales es un don de Dios."], "¿Qué te gustaría construir o fabricar? ¿Con qué materiales?"))

S[23] = sem("Los metales", "Propiedades de los metales; minerales y aleaciones; usos",
    [("PN", 58, 59)],
    ["Los <strong>metales</strong> (hierro, cobre, aluminio, oro, plata) se obtienen de <strong>minerales</strong> que se extraen de las rocas. Tienen propiedades especiales: son <strong>brillantes</strong>, <strong>buenos conductores</strong> del calor y de la electricidad, "
     "<strong>dúctiles</strong> (se pueden estirar en hilos, como los cables de cobre) y <strong>maleables</strong> (se pueden aplastar en láminas, como el papel de aluminio).",
     "Se pueden mezclar para formar <strong>aleaciones</strong>: el <strong>acero</strong> (hierro y carbono), el <strong>bronce</strong> (cobre y estaño). Algunos metales, como el hierro, se <strong>oxidan</strong> con el agua y el aire."],
    ["Metales: brillantes, buenos conductores, dúctiles y maleables.", "Aleaciones: acero, bronce.", "El hierro se oxida."],
    ["<strong>Experiencia de conducción:</strong> poné una cuchara de metal, una de plástico y una de madera en una taza con agua caliente (con un adulto). Después de dos minutos tocá los mangos. ¿Cuál está más caliente?",
     "<strong>Experiencia de oxidación:</strong> dejá un clavo en agua, otro en aceite y otro seco durante una semana. Compará.",
     "Buscá objetos de metal en la casa y clasificalos según el metal.",
     "Investigá: ¿de qué metal son las monedas argentinas?"],
    ["Nombrá cuatro propiedades de los metales.", "¿Qué es una aleación? Da un ejemplo.", "Escribí la conclusión de la experiencia de oxidación."],
    ["Xl5IePthqsg", "BvELTShsiHE"],
    bib("Malaquías 3:3 · 1 Pedro 1:7", "Como el oro refinado en el fuego", ["Dios “se sentará para afinar y limpiar la plata” (Malaquías 3:3). El platero calienta la plata hasta que las impurezas suben y las saca: sabe que está lista cuando ve su cara reflejada en ella.",
        "Las pruebas de la vida hacen que nuestra fe sea “mucho más preciosa que el oro, el cual aunque perecedero se prueba con fuego” (1 Pedro 1:7)."], "¿Cómo usa Dios las dificultades para hacernos más parecidos a Jesús?"))

S[24] = sem("Los cerámicos y el vidrio", "Arcilla, cocción, porcelana, ladrillos; el vidrio",
    [("PN", 60, 61), ("CN", 21, 22)],
    ["Los <strong>cerámicos</strong> se fabrican con <strong>arcilla</strong> mezclada con agua, que se moldea y después se <strong>cuece</strong> en un horno a altas temperaturas. Así se hacen ladrillos, tejas, macetas, platos, tazas y azulejos. "
     "Son duros, resisten el calor y no se oxidan, pero son <strong>frágiles</strong>: se rompen con un golpe.",
     "El <strong>vidrio</strong> se fabrica fundiendo arena con otros materiales. Es transparente, impermeable y se puede reciclar muchas veces."],
    ["Cerámicos: arcilla moldeada y cocida en un horno.", "Duros, resistentes al calor, pero frágiles.", "Vidrio: arena fundida; transparente y reciclable."],
    ["<strong>Taller de alfarería:</strong> con arcilla o masa de sal, modelá una vasija o una maceta y dejala secar. Si podés, cocinala en el horno de la casa con un adulto (la masa de sal).",
     "Buscá en la casa cinco objetos cerámicos y cinco de vidrio.",
     "<strong>Cuadro comparativo:</strong> metal / cerámico / vidrio: propiedades y usos.",
     "Investigá cómo se fabrica un ladrillo."],
    ["¿Cómo se fabrican los cerámicos?", "Nombrá dos ventajas y una desventaja de los cerámicos.", "¿De qué se hace el vidrio?"],
    ["d92om0ik1Sw", "NUqdM_RFohk"],
    bib("Jeremías 18:1-6 · Isaías 64:8", "Como el barro en la mano del alfarero", ["Dios mandó a Jeremías a la casa del alfarero, que estaba haciendo una vasija; cuando se echó a perder, la volvió a hacer. Dios dijo: “He aquí que como el barro en la mano del alfarero, así sois vosotros en mi mano” (Jeremías 18:6).",
        "“Ahora pues, Jehová, tú eres nuestro padre; nosotros barro, y tú el que nos formaste; así que obra de tus manos somos todos nosotros” (Isaías 64:8)."], "Si Dios es el alfarero, ¿qué significa dejarse moldear por Él?"))

S[25] = sem("Los plásticos", "Origen y propiedades de los plásticos; ventajas y problemas; plásticos en el ambiente",
    [("PN", 62, 63), ("CN", 11, 12)],
    ["Los <strong>plásticos</strong> son materiales artificiales que se fabrican, en su mayoría, a partir del <strong>petróleo</strong>. Son livianos, impermeables, baratos, fáciles de moldear y resistentes: por eso están en todas partes (envases, juguetes, caños, ropa).",
     "Pero tienen un gran problema: <strong>tardan cientos de años en degradarse</strong>. Muchos terminan en los ríos y los mares, donde dañan a peces, tortugas y aves. Por eso es importante <strong>usar menos plástico</strong> y reciclarlo."],
    ["Plásticos: se fabrican del petróleo.", "Livianos, impermeables, baratos y moldeables.", "Problema: tardan cientos de años en degradarse."],
    [CARP + "hacé la experiencia «Plásticos» (págs. 11 y 12).",
     "<strong>Registro familiar:</strong> durante una semana juntá (limpios) todos los envases de plástico que se usan en casa. Pesalos y pensá cómo reducirlos.",
     "Buscá en los envases el triángulo con un número: indica el tipo de plástico. Clasificalos.",
     "<strong>Collage de denuncia:</strong> armá un afiche sobre el plástico en el mar con imágenes y un mensaje."],
    ["¿De qué se fabrican los plásticos?", "Nombrá tres ventajas y un problema de los plásticos.", "¿Qué puede hacer tu familia para usar menos plástico?"],
    ["_MosbMVHIgU", "2d7SfUYM4-4"],
    bib("Salmo 104:24-25 · Génesis 1:20-21", "El grande y anchuroso mar", ["“He allí el grande y anchuroso mar, En donde se mueven seres innumerables, Seres pequeños y grandes” (Salmo 104:25).",
        "Dios creó “los grandes monstruos marinos, y todo ser viviente que se mueve, que las aguas produjeron… Y vio Dios que era bueno” (Génesis 1:21)."], "¿Cómo podemos cuidar el mar que Dios creó, aunque vivamos lejos de él?"))

S[26] = sem("Reducir, reutilizar y reciclar", "El reciclado; las tres erres; residuos orgánicos e inorgánicos",
    [("PN", 64, 67)],
    ["Para cuidar la creación podemos aplicar las <strong>tres erres</strong>: <strong>reducir</strong> (comprar y usar menos), <strong>reutilizar</strong> (darles otro uso a los objetos) y <strong>reciclar</strong> (transformar los materiales usados en nuevos productos).",
     "Se pueden reciclar el papel, el cartón, el vidrio, los metales y muchos plásticos. Los <strong>residuos orgánicos</strong> (cáscaras, restos de comida) se pueden convertir en abono con el <strong>compost</strong>."],
    ["Reducir, reutilizar y reciclar.", "Se reciclan papel, cartón, vidrio, metal y plástico.", "Residuos orgánicos → compost."],
    ["<strong>Estación de reciclado:</strong> armá en casa cajas para separar papel, plástico, vidrio, metal y orgánicos, con carteles. Averiguá dónde llevar cada material en tu ciudad.",
     "<strong>Taller de reutilización:</strong> transformá envases en un juguete, un portalápices o una maceta.",
     "Hacé papel reciclado con diarios viejos remojados, licuados y secados en un bastidor.",
     "Resolvé el «Repasando…» del capítulo 5 en el libro (pág. 67)."],
    ["¿Qué significan las tres erres? Da un ejemplo de cada una.", "¿Qué materiales se pueden reciclar?", "¿Qué es el compost?"],
    ["cvakvfXj0KE", "yM0SeWPybu8"],
    bib("Juan 6:12 · Lucas 16:10", "Que no se pierda nada", ["Después de multiplicar los panes y los peces, Jesús dijo a sus discípulos: “Recoged los pedazos que sobraron, para que no se pierda nada” (Juan 6:12).",
        "“El que es fiel en lo muy poco, también en lo más es fiel” (Lucas 16:10). Cuidar lo pequeño también es obedecer a Dios."], "¿Qué cosas tiran en tu casa que podrían aprovecharse?"))

# ------------------------------------------------------------------ Unidad 5 · Electricidad, imanes y la Tierra (caps. 6 y 7 · YA)
S[27] = sem("La electricidad", "Qué es la electricidad; de dónde viene; electricidad estática; uso seguro y ahorro",
    [("PN", 68, 69), ("YA", 380, 384)],
    ["La <strong>electricidad</strong> es una forma de energía que hace funcionar las luces, la heladera, la computadora y muchos aparatos. Se produce en <strong>centrales</strong> (hidroeléctricas, en los ríos; térmicas; nucleares; eólicas, con el viento; solares) y llega a las casas por cables.",
     "También existe la <strong>electricidad estática</strong>: al frotar un globo en el pelo, se carga y atrae papelitos. Los <strong>rayos</strong> son enormes descargas de electricidad. La electricidad es útil pero peligrosa: nunca hay que tocar enchufes ni cables con las manos mojadas."],
    ["Electricidad: energía que hace funcionar aparatos.", "Centrales: hidroeléctricas, térmicas, nucleares, eólicas y solares.", "Electricidad estática; uso seguro."],
    ["Leé en <em>Yo amo aprender 4</em> las páginas sobre la electricidad y resolvé las actividades.",
     "<strong>Experiencia de electricidad estática:</strong> frotá un globo en tu pelo y acercalo a papelitos, a un chorrito fino de agua y a tu cabello. Anotá qué pasa.",
     "<strong>Inventario eléctrico:</strong> hacé una lista de los aparatos eléctricos de tu casa y de qué transforman la electricidad (luz, calor, movimiento, sonido).",
     "Hacé un afiche con cinco reglas de seguridad eléctrica y cinco formas de ahorrar energía."],
    ["¿Qué es la electricidad? ¿Dónde se produce?", "¿Qué es la electricidad estática? Da un ejemplo.", "Escribí tres reglas de seguridad con la electricidad."],
    ["ovrgMD6tEm8", "Ad9dA9atU4Q"],
    bib("Job 38:35 · Salmo 135:7", "¿Enviarás tú los relámpagos?", ["Dios le preguntó a Job: “¿Enviarás tú los relámpagos, para que ellos vayan? ¿Y te dirán ellos: Henos aquí?” (Job 38:35).",
        "“Hace subir las nubes de los extremos de la tierra; Hace los relámpagos para la lluvia; Saca de sus depósitos los vientos” (Salmo 135:7)."], "Los científicos aprendieron a usar la electricidad, pero ¿quién la creó?"))

S[28] = sem("Los circuitos eléctricos", "Pila, cables, lamparita e interruptor; circuito abierto y cerrado; conductores y aislantes",
    [("YA", 385, 389)],
    ["Para que la electricidad circule hace falta un <strong>circuito</strong>: un camino cerrado formado por una <strong>fuente</strong> (una pila), <strong>cables</strong> conductores, un <strong>receptor</strong> (una lamparita, un motor, un timbre) y, muchas veces, un <strong>interruptor</strong>.",
     "Si el camino está completo, el circuito está <strong>cerrado</strong> y la lamparita se enciende; si se corta, está <strong>abierto</strong> y se apaga. Los <strong>conductores</strong> dejan pasar la electricidad (los metales) y los <strong>aislantes</strong>, no (el plástico, la goma, la madera seca)."],
    ["Circuito: pila, cables, receptor e interruptor.", "Cerrado: funciona. Abierto: se corta.", "Conductores (metales) y aislantes (plástico, goma, madera)."],
    ["Terminá en <em>Yo amo aprender 4</em> las páginas de la electricidad.",
     "<strong>Construí un circuito</strong> con una pila de 1,5 V, dos cables, una lamparita de linterna y un interruptor hecho con un clip y dos chinches (con un adulto).",
     "<strong>Detector de conductores:</strong> abrí el circuito e intercalá distintos objetos (una moneda, una goma, un lápiz, papel de aluminio, una llave). ¿Con cuáles se enciende la luz? Armá un cuadro.",
     "<strong>Lección oral:</strong> mostrá tu circuito y explicá cómo funciona."],
    ["Nombrá las partes de un circuito eléctrico.", "¿Qué diferencia hay entre un circuito abierto y uno cerrado?", "Clasificá en conductores y aislantes: cobre, plástico, aluminio, madera, goma, hierro."],
    ["PFP9LsBdnLA", "a4mY3YMNLz8"],
    bib("Juan 15:5", "Conectados a la vid", ["Una lamparita solo brilla si está conectada a la pila. Jesús dijo: “Yo soy la vid, vosotros los pámpanos; el que permanece en mí, y yo en él, éste lleva mucho fruto; porque separados de mí nada podéis hacer” (Juan 15:5).",
        "Para brillar con el amor de Jesús, tenemos que estar «conectados» a Él: orando, leyendo su Palabra y obedeciéndolo."], "¿Qué cosas te ayudan a estar «conectado» con Jesús cada día?"))

S[29] = sem("El magnetismo", "Los imanes; materiales magnéticos y no magnéticos; la fuerza a distancia",
    [("PN", 70, 71), ("YA", 390, 394)],
    ["Los <strong>imanes</strong> atraen ciertos materiales, como el <strong>hierro</strong>, el <strong>níquel</strong> y el <strong>acero</strong>: son materiales <strong>magnéticos</strong>. No atraen la madera, el plástico, el vidrio, el papel, ni tampoco el aluminio, el cobre o el oro.",
     "La fuerza del imán actúa <strong>a distancia</strong>: puede atraer un clip sin tocarlo, y atraviesa el papel, el vidrio o el agua. Existen imanes naturales, como la <strong>magnetita</strong>, una piedra que ya conocían los antiguos, y artificiales."],
    ["Imanes: atraen hierro, níquel y acero.", "No atraen madera, plástico, vidrio, aluminio ni cobre.", "La fuerza magnética actúa a distancia y atraviesa materiales."],
    ["Leé en <em>Yo amo aprender 4</em> las páginas sobre el magnetismo y resolvé las actividades.",
     "<strong>Pesca magnética:</strong> hacé peces de papel con un clip y una caña con un imán en un hilo. ¡Jugá en familia!",
     "<strong>Experiencia:</strong> probá con un imán veinte objetos de la casa y clasificalos en magnéticos y no magnéticos. ¿Todos los metales son atraídos?",
     "Probá si el imán atrae un clip a través de una hoja, un vaso de vidrio, una tabla y una bandeja de agua."],
    ["¿Qué materiales atraen los imanes?", "¿Todos los metales son atraídos por los imanes? Explicá.", "¿Qué quiere decir que la fuerza magnética actúa a distancia?"],
    ["vf657n_akeg", "7afwV_aJcjk"],
    bib("Juan 12:32 · Jeremías 31:3", "Atraeré a todos a mí mismo", ["Jesús dijo: “Y yo, si fuere levantado de la tierra, a todos atraeré a mí mismo” (Juan 12:32). Hablaba de la cruz.",
        "“Con amor eterno te he amado; por tanto, te prolongué mi misericordia” (Jeremías 31:3). El amor de Dios nos atrae a Él, aunque estemos lejos."], "¿Qué te atrae de Jesús?"))

S[30] = sem("Las propiedades de los imanes y la brújula", "Polos norte y sur; atracción y repulsión; la Tierra como un gran imán; la brújula",
    [("PN", 72, 75), ("CN", 13, 14), ("YA", 395, 399)],
    ["Todo imán tiene dos <strong>polos</strong>: <strong>norte</strong> y <strong>sur</strong>, donde la fuerza es mayor. Los polos <strong>distintos se atraen</strong> y los polos <strong>iguales se repelen</strong>. Si partís un imán, cada pedazo vuelve a tener dos polos.",
     "La <strong>Tierra</strong> se comporta como un <strong>gran imán</strong>. Por eso la aguja imantada de una <strong>brújula</strong> siempre señala el norte. Gracias a la brújula, los navegantes pudieron orientarse en alta mar."],
    ["Dos polos: norte y sur.", "Polos distintos se atraen; iguales se repelen.", "La Tierra es un gran imán: la brújula señala el norte."],
    [CARP + "hacé la experiencia «Calor y magnetismo» (págs. 13 y 14).",
     "<strong>Brújula casera:</strong> frotá una aguja 30 veces con un imán, siempre en el mismo sentido; apoyala sobre un corcho en un plato con agua y observá hacia dónde apunta. Comprobalo con la salida del Sol.",
     "Con dos imanes, probá qué pasa al acercar los polos iguales y los distintos.",
     "Terminá en <em>Yo amo aprender 4</em> el capítulo del magnetismo y resolvé el «Repasando…» del capítulo 6 (pág. 75)."],
    ["¿Qué son los polos de un imán?", "¿Qué pasa si acercás dos polos iguales? ¿Y distintos?", "¿Por qué la brújula señala el norte?"],
    ["O2NmnIAylII", "DW4lemtq9Aw"],
    bib("Salmo 32:8 · Proverbios 3:5-6", "Te haré entender el camino", ["Como la brújula guía al navegante, Dios guía a sus hijos: “Te haré entender, y te enseñaré el camino en que debes andar; Sobre ti fijaré mis ojos” (Salmo 32:8).",
        "“Fíate de Jehová de todo tu corazón, Y no te apoyes en tu propia prudencia. Reconócelo en todos tus caminos, Y él enderezará tus veredas” (Proverbios 3:5-6)."], "¿Cuál es la «brújula» de un cristiano para tomar decisiones?"))

S[31] = sem("La forma y la estructura de la Tierra", "La Tierra es casi una esfera; geósfera, hidrósfera, atmósfera y biósfera; las capas internas",
    [("PN", 76, 79), ("YA", 326, 335)],
    ["La <strong>Tierra</strong> tiene forma casi <strong>esférica</strong>, un poco achatada en los polos. Hace mucho tiempo, observando la sombra de la Tierra sobre la Luna en los eclipses y los barcos que desaparecían en el horizonte, las personas se dieron cuenta de que era redonda.",
     "Nuestro planeta tiene partes: la <strong>geósfera</strong> (las rocas), la <strong>hidrósfera</strong> (el agua), la <strong>atmósfera</strong> (el aire) y la <strong>biósfera</strong> (los seres vivos). Por dentro, la geósfera tiene tres capas: la <strong>corteza</strong> (donde vivimos), el <strong>manto</strong> (rocas muy calientes) y el <strong>núcleo</strong> (metales a altísima temperatura)."],
    ["La Tierra es casi una esfera.", "Geósfera, hidrósfera, atmósfera y biósfera.", "Capas internas: corteza, manto y núcleo."],
    ["Leé en <em>Yo amo aprender 4</em> las páginas sobre la Tierra (hasta la 335) y resolvé las actividades.",
     "<strong>Modelo de la Tierra:</strong> con plastilina de tres colores armá una esfera con núcleo, manto y corteza. Cortala por la mitad con un hilo para ver las capas.",
     "<strong>Cuadro:</strong> geósfera / hidrósfera / atmósfera / biósfera: qué es y tres ejemplos.",
     "<strong>Lección oral:</strong> presentá tu modelo de la Tierra."],
    ["¿Qué forma tiene la Tierra? ¿Cómo se dieron cuenta las personas?", "Nombrá las cuatro partes de la Tierra.", "Nombrá las capas internas de la Tierra."],
    ["NUU6lPEDIdg", "vxYzsSbVKtw"],
    bib("Job 26:7 · Isaías 40:22", "Cuelga la tierra sobre nada", ["Hace más de tres mil años, Job escribió: “Él extiende el norte sobre vacío, Cuelga la tierra sobre nada” (Job 26:7).",
        "“Él está sentado sobre el círculo de la tierra” (Isaías 40:22). La Tierra flota en el espacio, sostenida por el poder de Dios (Hebreos 1:3)."], "¿Qué te sorprende de que la Biblia hable así de la Tierra?"))

S[32] = sem("Volcanes, terremotos y modelos", "Procesos que cambian la superficie: volcanes y terremotos; los modelos científicos; repaso del año",
    [("PN", 80, 83), ("CN", 15, 16), ("CN", 23, 24)],
    ["La superficie de la Tierra cambia. Algunos cambios son <strong>rápidos</strong>: los <strong>volcanes</strong> expulsan <strong>lava</strong> (roca fundida), cenizas y gases desde el interior, y los <strong>terremotos</strong> sacuden el suelo. "
     "Otros son <strong>lentos</strong>: el viento, el agua y el hielo desgastan las rocas (<strong>erosión</strong>). En la Argentina hay volcanes, como el Lanín, y zonas con sismos, como San Juan y Mendoza.",
     "Los científicos usan <strong>modelos</strong> (maquetas, dibujos, simulaciones) para estudiar lo que no pueden ver directamente, como el interior de la Tierra. "
     "Algunos libros hablan de «millones de años»; los cristianos creemos que Dios creó la Tierra y que el diluvio de Noé también la transformó profundamente (Génesis 7:11)."],
    ["Cambios rápidos: volcanes y terremotos. Lentos: erosión.", "Volcán: lava, cenizas y gases.", "Modelos científicos: para estudiar lo que no vemos."],
    [CARP + "hacé la experiencia «Volcán» (págs. 15 y 16): armá un volcán con arcilla o papel y producí una «erupción» con bicarbonato, vinagre, detergente y colorante.",
     "<strong>Experiencia de erosión:</strong> armá una montañita de arena en una bandeja y regala suavemente con una regadera. ¿Qué pasa?",
     "Investigá qué hay que hacer en caso de sismo y armá un plan familiar.",
     "<strong>Feria de ciencias familiar:</strong> elegí tus tres experiencias favoritas del año y presentalas a la familia con tu cuaderno de científico."],
    ["¿Qué es un volcán? ¿Qué expulsa?", "¿Qué diferencia hay entre un cambio rápido y uno lento de la superficie terrestre?", "¿Para qué usan modelos los científicos?"],
    ["Swn1nJEGogI", "sk_x58kM_70", "UVou_Dmndqc"],
    bib("Salmo 46:1-3 · Mateo 7:24-25", "Aunque la tierra sea removida", ["“Dios es nuestro amparo y fortaleza, Nuestro pronto auxilio en las tribulaciones. Por tanto, no temeremos, aunque la tierra sea removida, Y se traspasen los montes al corazón del mar” (Salmo 46:1-2).",
        "Jesús dijo que el que oye sus palabras y las hace es como el que edificó su casa sobre la roca: vinieron los ríos y los vientos, “y no cayó, porque estaba fundada sobre la roca” (Mateo 7:25)."], "¿Qué es lo más firme en tu vida, que no se mueve aunque todo tiemble?"))

IMAGENES = {
    5: ("Agaricus bisporus mushroom.jpg", "Champiñones", "<strong>Champiñones</strong>: son hongos, no plantas. No hacen fotosíntesis; se alimentan descomponiendo restos de otros seres vivos."),
    7: ("Rufous hornero (Furnarius rufus) at nest Colonia.jpg", "Un hornero en su nido", "El <strong>hornero</strong>, ave nacional argentina, construye con barro y paja su nido en forma de horno."),
    8: ("Monarch butterfly chrysalis (53138332352).jpg", "Crisálida de una mariposa monarca", "La <strong>crisálida</strong> de una mariposa monarca: adentro, la oruga se transforma en mariposa."),
    9: ("Unrolling young frond of a true fern (Polypodiopsida) (5908200713).jpg", "Hoja joven de helecho", "Una hoja joven de <strong>helecho</strong> desenrollándose. Los helechos no tienen flores: se reproducen por esporas."),
    14: ("Yaguarete (27339248585).jpg", "Un yaguareté", "El <strong>yaguareté</strong>, el felino más grande de América, vive en la selva misionera y en las yungas. Está en peligro de extinción."),
    16: ("Magellanic penguin, Valdes Peninsula, e.jpg", "Un pingüino de Magallanes", "Un <strong>pingüino de Magallanes</strong> en la península Valdés, Chubut. Sus plumas y su grasa lo protegen del frío."),
    20: ("Sundial on the porch of St. Giles Church, Chesterton.jpg", "Un reloj de sol", "Un <strong>reloj de sol</strong>: la sombra de la varilla marca la hora según la posición del Sol en el cielo."),
    30: ("2016 Busola.JPG", "Una brújula", "Una <strong>brújula</strong>: su aguja imantada se orienta siempre hacia el norte, porque la Tierra se comporta como un gran imán."),
    32: ("Lanin volcano in autumn.jpg", "El volcán Lanín", "El <strong>volcán Lanín</strong>, en Neuquén, en la frontera con Chile."),
}
SEMANAS = S
for _n, _img in IMAGENES.items():
    S[_n]["imagen"] = _img

EVALUACIONES = {
    4: dict(tipo="mensual", n=1, titulo="Evaluación mensual 1", semanas=(1, 4),
        consignas=["<strong>Seres vivos:</strong> nombrá cinco características de los seres vivos.",
                   "<strong>Clasificá</strong> en seres vivos y elementos inertes: hongo, piedra, bacteria, agua, helecho, lápiz.",
                   "<strong>Reinos:</strong> escribí los cinco reinos con un ejemplo de cada uno.",
                   "<strong>Plantas:</strong> dibujá una planta con sus partes y explicá qué es la fotosíntesis.",
                   "<strong>Animales:</strong> completá un cuadro con los cinco grupos de vertebrados: cubierta del cuerpo, respiración y un ejemplo.",
                   "<strong>Experiencia:</strong> explicá qué pasó con la hoja tapada con papel de aluminio y por qué.",
                   "<strong>Mirada bíblica:</strong> ¿qué dice Génesis 1 que hizo Dios con los seres vivos «según su género»?"],
        claves=["Nacen, se nutren, crecen, respiran, responden a estímulos, se reproducen y mueren (cinco).", "Vivos: hongo, bacteria, helecho · inertes: piedra, agua, lápiz.",
                "Animales (perro), plantas (rosa), hongos (champiñón), protistas (ameba), bacterias (las del yogur).", "La planta fabrica su alimento con luz, agua y aire.",
                "Peces: escamas, branquias · anfibios: piel húmeda, pulmones y piel · reptiles: escamas, pulmones · aves: plumas, pulmones · mamíferos: pelos, pulmones.",
                "Se puso amarillenta: sin luz no puede hacer fotosíntesis.", "Los creó con orden y variedad, cada uno según su especie, y vio que era bueno."]),
    8: dict(tipo="mensual", n=2, titulo="Evaluación mensual 2", semanas=(5, 8),
        consignas=["<strong>Microorganismos y hongos:</strong> nombrá un microorganismo útil, uno dañino y un hongo que se use en la cocina.",
                   "<strong>Reproducción:</strong> clasificá en ovíparos y vivíparos: gallina, perro, tortuga, ballena, mariposa, vaca.",
                   "<strong>Cuidado de las crías:</strong> nombrá dos formas en que los animales cuidan a sus crías.",
                   "<strong>Metamorfosis:</strong> dibujá el ciclo de vida de la mariposa con el nombre de cada etapa.",
                   "<strong>Desarrollo:</strong> ¿qué diferencia hay entre el desarrollo directo y la metamorfosis?",
                   "<strong>Mirada bíblica:</strong> ¿qué dice 2 Corintios 5:17 de la persona que está en Cristo?"],
        claves=["Por ejemplo: bacterias del yogur · bacterias que causan enfermedades · levadura.", "Ovíparos: gallina, tortuga, mariposa · vivíparos: perro, ballena, vaca.",
                "Alimentarlas, abrigarlas, defenderlas, enseñarles (dos).", "Huevo → oruga (larva) → crisálida (pupa) → mariposa (adulto).",
                "En el directo la cría se parece al adulto y solo crece; en la metamorfosis cambia mucho de forma.", "Que es una nueva criatura: las cosas viejas pasaron."]),
    12: dict(tipo="trimestral", n=3, titulo="Integradora del 1.er trimestre", semanas=(1, 12),
        consignas=["<strong>Clasificación:</strong> armá una clave dicotómica sencilla para identificar: perro, gallina, araña, rosa, helecho.",
                   "<strong>Plantas:</strong> completá un cuadro comparativo de plantas sin flor y con flor: cómo se reproducen, dos ejemplos.",
                   "<strong>Flor:</strong> nombrá las partes de la flor y explicá la polinización.",
                   "<strong>Germinación:</strong> escribí la hipótesis, los resultados y la conclusión de tu germinador de porotos.",
                   "<strong>Sostén:</strong> explicá la diferencia entre endoesqueleto y exoesqueleto con dos ejemplos.",
                   "<strong>Tropismos:</strong> ¿qué es el fototropismo? ¿Qué pasó en el laberinto?",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación bimestral 1» (págs. 17 y 18).",
                   "<strong>Lección oral:</strong> presentá una experiencia del trimestre con tu cuaderno de científico.",
                   "<strong>Mirada bíblica:</strong> ¿qué enseñó Jesús con el grano de trigo que cae en la tierra (Juan 12:24)?"],
        claves=["Por ejemplo: ¿es planta? sí → ¿tiene flores? (rosa / helecho) · no → ¿tiene plumas? (gallina) / ¿tiene ocho patas? (araña / perro).",
                "Sin flor: esporas (musgo, helecho) · con flor: semillas en frutos (naranjo, poroto).", "Pétalos, estambres (polen), pistilo (óvulos) · el polen viaja de una flor a otra por el viento o los animales.",
                "Se valora el registro ordenado.", "Endo: huesos internos (perro, pez) · exo: cubierta externa (hormiga, cangrejo).",
                "El crecimiento del tallo hacia la luz · el tallo rodeó los tabiques buscando el agujero.", "Se corrige con los capítulos 1 y 2 del libro de Polimanual.",
                "Se valora la claridad.", "Que su muerte daría mucho fruto: vida para muchos."]),
    16: dict(tipo="mensual", n=4, titulo="Evaluación mensual 4", semanas=(13, 16),
        consignas=["<strong>Ambiente:</strong> nombrá tres componentes vivos y tres no vivos de un ambiente aeroterrestre.",
                   "<strong>Adaptaciones:</strong> explicá una adaptación del cactus, del guanaco y del pingüino.",
                   "<strong>Ambientes argentinos:</strong> completá un cuadro con selva misionera, pastizal pampeano, estepa patagónica y Antártida: clima, una planta, un animal.",
                   "<strong>Experiencia:</strong> explicá cómo protege la grasa del frío.",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación bimestral 2» (págs. 19 y 20).",
                   "<strong>Mirada bíblica:</strong> ¿de quién son los animales del bosque según el Salmo 50:10-11?"],
        claves=["Vivos: plantas, animales, hongos · no vivos: suelo, agua, luz, aire, temperatura.", "Cactus: guarda agua y tiene espinas · guanaco: pelaje espeso · pingüino: grasa y plumas impermeables.",
                "Selva: cálida y lluviosa, palo rosa, yaguareté · pastizal: templado, pastos, ñandú · estepa: fría y seca, coirón, guanaco · Antártida: helada, musgos y líquenes, pingüino emperador.",
                "La grasa es un aislante: no deja que el calor del cuerpo se escape.", "Se corrige con los capítulos 2 y 3 del libro de Polimanual.", "De Dios: Él conoce a todos."]),
    20: dict(tipo="mensual", n=5, titulo="Evaluación mensual 5", semanas=(17, 20),
        consignas=["<strong>Esqueleto:</strong> nombrá las tres funciones del esqueleto y un hueso que proteja un órgano.",
                   "<strong>Músculos:</strong> explicá cómo se mueve el brazo con el bíceps y el tríceps.",
                   "<strong>Articulaciones:</strong> clasificá en móviles, semimóviles y fijas: rodilla, columna, cráneo, hombro.",
                   "<strong>Salud:</strong> escribí tres hábitos para cuidar los huesos y los músculos.",
                   "<strong>El Sol:</strong> ¿por qué las sombras son largas a la mañana y cortas al mediodía? ¿Por qué decimos que el movimiento del Sol es aparente?",
                   "<strong>Mirada bíblica:</strong> ¿qué dice 1 Corintios 6:19-20 sobre nuestro cuerpo?"],
        claves=["Sostén, protección y movimiento · el cráneo protege el cerebro (o las costillas, el corazón).", "Cuando el bíceps se contrae, el brazo se dobla; cuando se contrae el tríceps, se estira.",
                "Móviles: rodilla, hombro · semimóvil: columna · fija: cráneo.", "Tomar calcio, tomar sol, hacer ejercicio, buena postura (tres).",
                "Porque el Sol está bajo a la mañana y alto al mediodía · porque es la Tierra la que gira.", "Que es templo del Espíritu Santo y debemos glorificar a Dios con él."]),
    24: dict(tipo="trimestral", n=6, titulo="Integradora del 2.º trimestre", semanas=(13, 24),
        consignas=["<strong>Día y estaciones:</strong> explicá con un dibujo la rotación y la traslación de la Tierra y qué produce cada una.",
                   "<strong>Materiales:</strong> clasificá en naturales y artificiales: madera, vidrio, lana, plástico, piedra, papel.",
                   "<strong>Propiedades:</strong> completá un cuadro comparativo de metales, cerámicos y vidrio: propiedades y dos usos.",
                   "<strong>Experiencias:</strong> escribí la conclusión de la experiencia de conducción del calor y la de oxidación.",
                   "<strong>Ambientes y cuerpo:</strong> elegí un animal de un ambiente argentino y explicá cómo se sostiene y se desplaza.",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación bimestral 3» (págs. 21 y 22).",
                   "<strong>Lección oral:</strong> presentá la vasija que modelaste y explicá cómo se fabrican los cerámicos.",
                   "<strong>Mirada bíblica:</strong> ¿qué aprendió Jeremías en la casa del alfarero?"],
        claves=["Rotación (24 h): día y noche · traslación (365 días) con el eje inclinado: las estaciones.", "Naturales: madera, lana, piedra · artificiales: vidrio, plástico, papel.",
                "Metales: brillantes, conductores (ollas, cables) · cerámicos: duros, frágiles, resisten el calor (ladrillos, platos) · vidrio: transparente, reciclable (ventanas, frascos).",
                "Los metales conducen el calor mejor que el plástico y la madera · el clavo en agua se oxidó; el del aceite, no.", "Se valora la relación entre sostén, locomoción y ambiente.",
                "Se corrige con los capítulos 4 y 5 del libro de Polimanual.", "Se valora la explicación del proceso.", "Que somos como barro en las manos de Dios, que nos forma."]),
    28: dict(tipo="mensual", n=7, titulo="Evaluación mensual 7", semanas=(25, 28),
        consignas=["<strong>Plásticos:</strong> nombrá dos ventajas y un problema de los plásticos.",
                   "<strong>Tres erres:</strong> explicá reducir, reutilizar y reciclar con un ejemplo de tu casa.",
                   "<strong>Electricidad:</strong> nombrá tres tipos de centrales eléctricas y tres reglas de seguridad.",
                   "<strong>Circuito:</strong> dibujá un circuito con pila, cables, lamparita e interruptor, y explicá qué pasa si se abre.",
                   "<strong>Conductores:</strong> clasificá en conductores y aislantes: cobre, goma, aluminio, plástico, hierro, madera.",
                   "<strong>Mirada bíblica:</strong> ¿qué enseña Juan 15:5 sobre estar conectados a Jesús?"],
        claves=["Livianos, impermeables, baratos · tardan cientos de años en degradarse.", "Se valoran ejemplos concretos.",
                "Hidroeléctrica, térmica, eólica, solar, nuclear (tres) · no tocar enchufes con las manos mojadas, no meter objetos en los enchufes, no tirar de los cables.",
                "Si el circuito se abre, la electricidad no circula y la lamparita se apaga.", "Conductores: cobre, aluminio, hierro · aislantes: goma, plástico, madera.",
                "Que separados de Él no podemos hacer nada; unidos a Él damos fruto."]),
    32: dict(tipo="anual", n=8, titulo="Integradora anual", semanas=(1, 32),
        consignas=["<strong>Seres vivos:</strong> armá un mapa conceptual con los cinco reinos, sus características y ejemplos.",
                   "<strong>Desarrollo:</strong> compará la reproducción de un animal y de una planta con flor.",
                   "<strong>Ambientes:</strong> elegí un ambiente argentino y describí sus componentes y dos adaptaciones.",
                   "<strong>Cuerpo humano:</strong> explicá cómo trabajan juntos huesos, músculos y articulaciones al patear una pelota.",
                   "<strong>Imanes:</strong> ¿qué materiales atraen? ¿Qué pasa con los polos iguales y distintos? ¿Por qué funciona la brújula?",
                   "<strong>La Tierra:</strong> dibujá las capas internas de la Tierra y nombrá sus cuatro partes (geósfera, etc.).",
                   "<strong>Volcanes y terremotos:</strong> explicá qué es un volcán y qué hacer en caso de sismo.",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación bimestral 4» (págs. 23 y 24).",
                   "<strong>Feria de ciencias:</strong> presentá tus tres experiencias favoritas del año.",
                   "<strong>Mirada bíblica:</strong> ¿qué dice Romanos 1:20 sobre lo que la creación nos enseña de Dios?"],
        claves=["Se valora la organización del mapa conceptual.", "Por ejemplo: la gallina pone huevos y los empolla; la planta forma flores, frutos y semillas que germinan.",
                "Se valora que nombre componentes vivos y no vivos.", "Los músculos se contraen y tiran de los huesos; la cadera, la rodilla y el tobillo permiten el movimiento.",
                "Hierro, níquel y acero · iguales se repelen, distintos se atraen · porque la Tierra es un gran imán.", "Corteza, manto y núcleo · geósfera, hidrósfera, atmósfera y biósfera.",
                "Una abertura por donde sale lava, cenizas y gases · alejarse de ventanas, protegerse bajo una mesa firme, seguir el plan familiar.",
                "Se corrige con los capítulos 6 y 7 del libro de Polimanual.", "Se valora el registro científico.", "Que su eterno poder y deidad se ven claramente en las cosas creadas."]),
}
