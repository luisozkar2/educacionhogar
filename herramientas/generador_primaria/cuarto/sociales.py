"""Ciencias Sociales · 4.º grado · 32 semanas (datos para generar.py).

Libros: PS = Polimanual Miniaturas 4 · Ciencias Sociales, libro de estudio (págs. impresas; PDF = +2), 9 capítulos ·
CS = Polimanual Miniaturas 4 · Carpeta de actividades de Ciencias Sociales (PDF = +2): Mapas 1-3 (págs. 3-8), Evaluaciones
bimestrales 1-4 (9-16), Espacio de Trabajo Integral 1 «Megafauna» (17-18) y 2 «La brújula» (19-20), proyecto PAIDEIA de
inteligencia artificial (21-22, no se usa: propone conversar con chatbots) y Proyecto de Alfabetización Financiera «La plata
de Potosí» (23-24) · YA = Yo amo aprender 4 (PDF = +3), como complemento.
Citas bíblicas: Reina-Valera 1960.
"""

MATERIA = dict(
    clave="sociales", archivo="sociales.html", nombre="Ciencias Sociales", icono="🌎",
    titulo="Ciencias Sociales 4", hero_h1="Exploradores de nuestra tierra",
    hero_p="La Argentina y sus provincias, cómo se gobierna, sus ambientes y recursos, la vida en el campo y en la ciudad, los pueblos que vivían en América, la llegada de los europeos y la vida en la colonia: un viaje por la tierra que Dios nos dio para habitar y cuidar.",
    deco="🌎🧭🏔️",
    paleta=[("#9775fa", "#f3f0ff"), ("#ff922b", "#fff4e6"), ("#40c057", "#ebfbee"), ("#4dabf7", "#e7f5ff"), ("#ff6b6b", "#ffe3e3")],
    intro_texto=[
        "Este año vamos a conocer la Argentina: dónde está, cómo se organiza y se gobierna, cómo son su relieve, su clima, sus ríos y sus ambientes, "
        "y cómo vive y trabaja la gente en el campo y en las ciudades. Después viajaremos al pasado: los pueblos originarios de América, los mayas, los aztecas y los incas, "
        "la llegada de los europeos, la conquista y la vida en la época colonial.",
        "La Biblia dice que Dios «de una sangre ha hecho todo el linaje de los hombres, para que habiten sobre toda la faz de la tierra; y les ha prefijado el orden de los tiempos, y los límites de su habitación» (Hechos 17:26). "
        "Estudiar la historia y la geografía es descubrir cómo Dios gobierna los tiempos y los lugares, y aprender a amar a nuestro prójimo y a cuidar la tierra que nos confió.",
    ],
    rutina=("<p>El año tiene <strong>32 semanas</strong>. En Ciencias Sociales alcanza con <strong>tres encuentros por semana</strong> (45 minutos):</p>\n<ol>\n"
            "<li><strong>Primer día:</strong> leer «📖 Para leer» y las páginas del <strong>libro de estudio</strong>; mirar el video y ubicar todo en el mapa.</li>\n"
            "<li><strong>Segundo día:</strong> hacer las «✏️ Actividades» y las páginas de la <strong>carpeta de Polimanual</strong> y de <em>Yo amo aprender 4</em>.</li>\n"
            "<li><strong>Tercer día:</strong> responder «📝 Para escribir en la carpeta», dar la <strong>lección oral</strong> y conversar la «🕊️ Mirada bíblica».</li>\n</ol>\n"
            "<p>Tené a mano un <strong>mapa político de la Argentina</strong>, un <strong>planisferio</strong> y un <strong>atlas</strong>. Armá una <strong>línea del tiempo</strong> en una tira larga de papel y sumale los hechos que estudies. "
            "Cuando el libro diga «tus compañeros» o «la escuela», hacelo con la familia.</p>"),
    anteojos=["La tierra, sus paisajes y sus pueblos, creados por Dios con variedad y belleza",
              "El egoísmo, la avaricia y la injusticia: guerras, esclavitud y abuso de la naturaleza",
              "Dios, que gobierna la historia y ama a personas de todos los pueblos",
              "Cuidar la creación, respetar las autoridades, servir al prójimo y llevar el evangelio a todos"],
    unidades=[
        dict(id="u1", titulo="La Argentina: territorio y gobierno", corto="Territorio y gobierno",
             resumen="Orientarse en el mapa, la Argentina en América y en el mundo, un país bicontinental, la Constitución, los tres poderes y los gobiernos provinciales y municipales.",
             versiculo=("De Jehová es la tierra y su plenitud; El mundo, y los que en él habitan", "Salmo 24:1"),
             semanas=list(range(1, 5))),
        dict(id="u2", titulo="Ambientes y recursos naturales", corto="Ambientes y recursos",
             resumen="El relieve, el clima, los ríos y los biomas de la Argentina; los recursos naturales, los ambientes que construye la sociedad, los problemas ambientales y las áreas protegidas.",
             versiculo=("Tomó, pues, Jehová Dios al hombre, y lo puso en el huerto de Edén, para que lo labrara y lo guardase", "Génesis 2:15"),
             semanas=list(range(5, 13))),
        dict(id="u3", titulo="Espacios rurales y urbanos", corto="Campo y ciudad",
             resumen="Las actividades rurales, la agricultura y la ganadería pampeanas, las economías regionales, la vida en el campo, las ciudades, sus actividades, los usos del suelo y sus problemas.",
             versiculo=("Procurad la paz de la ciudad… y rogad por ella a Jehová", "Jeremías 29:7"),
             semanas=list(range(13, 21))),
        dict(id="u4", titulo="Los pueblos de América", corto="Pueblos de América",
             resumen="Los primeros pobladores, los mayas, los aztecas y los incas; el poblamiento del actual territorio argentino, cazadores-recolectores y agricultores, y los pueblos originarios hoy.",
             versiculo=("Te alaben los pueblos, oh Dios; Todos los pueblos te alaben", "Salmo 67:3"),
             semanas=list(range(21, 29))),
        dict(id="u5", titulo="Conquista y colonia", corto="Conquista y colonia",
             resumen="Los viajes de exploración, la llegada de los europeos, la conquista de los grandes imperios, la fundación de ciudades, el gobierno colonial, la minería, el comercio y la sociedad colonial.",
             versiculo=("Haced justicia, y amad misericordia, y humillaos ante vuestro Dios", "Miqueas 6:8"),
             semanas=list(range(29, 33))),
    ],
)

from grado import descargas_area  # noqa: E402  (grado.py está en la misma carpeta)
MATERIA["descargas"] = descargas_area("sociales")
MATERIA["descargas_texto"] = "Los libros que usamos en Ciencias Sociales este año: el libro de estudio y la carpeta de actividades de Polimanual Miniaturas 4, y los complementos."
MATERIA["rutina"] += ("<p>De la carpeta de Polimanual no se usa el proyecto «PAIDEIA» (págs. 21 y 22), que propone investigar conversando con programas de inteligencia artificial. "
                       "Si la familia lo desea, puede hacerse la misma investigación sobre la Antártida con libros y enciclopedias.</p>")

S = {}


def sem(titulo, tema, libro, leer, recordar, actividades, carpeta, videos, biblia):
    return dict(titulo=titulo, tema=tema, libro=libro, leer=leer, recordar=recordar, actividades=actividades,
                carpeta=carpeta, videos=videos, biblia=biblia)


def bib(ref, titulo, texto, conversar):
    return dict(ref=ref, titulo=titulo, texto=texto, conversar=conversar)


CARP = "📒 <strong>Carpeta de actividades de Polimanual:</strong> "

# ------------------------------------------------------------------ Unidad 1 · La Argentina: territorio y gobierno (cap. 1)
S[1] = sem("Orientarnos en el espacio", "Puntos cardinales, rosa de los vientos, mapas, paralelos y meridianos; la Argentina en el mundo",
    [("PS", 6, 7), ("CS", 3, 4)],
    ["Para orientarnos usamos los <strong>puntos cardinales</strong>: norte, sur, este y oeste. El Sol sale por el este y se pone por el oeste; a mediodía, en nuestro país, lo vemos hacia el norte. "
     "En los mapas, la <strong>rosa de los vientos</strong> indica las direcciones, y la <strong>brújula</strong> siempre señala el norte.",
     "Los <strong>mapas</strong> representan la Tierra en un papel. Tienen título, <strong>referencias</strong> (qué significa cada color o símbolo) y <strong>escala</strong>. "
     "Sobre ellos se dibujan líneas imaginarias: los <strong>paralelos</strong> (como el Ecuador) y los <strong>meridianos</strong>. Con ellos podemos ubicar cualquier lugar. La Argentina está en el sur de América del Sur."],
    ["Norte, sur, este y oeste; el Sol sale por el este.", "Mapa: título, referencias y escala.", "Paralelos y meridianos: líneas imaginarias para ubicarnos."],
    [CARP + "resolvé el «Mapa 1 · Orientación en la Argentina» (págs. 3 y 4).",
     "<strong>Trabajo práctico:</strong> salí al patio a la mañana con un adulto, ubicá por dónde sale el Sol y armá con palitos una rosa de los vientos en el piso.",
     "Dibujá el plano de tu casa o de tu cuadra con referencias y una rosa de los vientos.",
     "En un planisferio, pintá América del Sur y marcá la Argentina, el Ecuador y el océano Atlántico."],
    ["¿Cuáles son los puntos cardinales? ¿Por dónde sale el Sol?", "¿Para qué sirven las referencias de un mapa?", "¿Qué son los paralelos y los meridianos?"],
    ["hn8Sr1MAM3Y", "490Yu-0c7oU"],
    bib("Isaías 40:22 · Job 38:4-5", "El que trazó la Tierra", ["“Él está sentado sobre el círculo de la tierra, cuyos moradores son como langostas” (Isaías 40:22).",
        "Dios le preguntó a Job: “¿Dónde estabas tú cuando yo fundaba la tierra?… ¿Quién ordenó sus medidas, si lo sabes?” (Job 38:4-5). Los mapas los dibujamos nosotros, pero el mundo lo hizo Dios."],
        "¿Qué te asombra de la Tierra cuando la ves en un globo terráqueo?"))

S[2] = sem("Un país bicontinental", "La Argentina en América y en la Antártida; las islas Malvinas; los límites",
    [("PS", 8, 9)],
    ["La Argentina es un país <strong>bicontinental</strong>: tiene territorio en <strong>América del Sur</strong> (la parte continental americana, las islas Malvinas y otras islas del Atlántico Sur) "
     "y en la <strong>Antártida</strong>, el continente helado del sur. Por eso hoy se usa el <strong>mapa bicontinental</strong>, que muestra las dos partes en la misma escala.",
     "Nuestro país limita con <strong>Chile</strong> al oeste, con <strong>Bolivia</strong> y <strong>Paraguay</strong> al norte, con <strong>Brasil</strong> y <strong>Uruguay</strong> al noreste y este, y con el <strong>océano Atlántico</strong> al este. "
     "Las islas Malvinas son argentinas, pero hoy están ocupadas por el Reino Unido."],
    ["Bicontinental: territorio en América y en la Antártida.", "Países limítrofes: Chile, Bolivia, Paraguay, Brasil y Uruguay.", "Malvinas y las islas del Atlántico Sur son argentinas."],
    ["Calcá un mapa bicontinental y pintá con colores distintos la parte americana, las islas y el sector antártico.",
     "<strong>Cuadro:</strong> países limítrofes · punto cardinal en que están · capital · idioma.",
     "Buscá información sobre las bases argentinas en la Antártida: ¿quiénes viven allí? ¿Qué hacen?",
     "<strong>Entrevista:</strong> preguntale a un familiar si conoció a alguien que haya estado en Malvinas o en la Antártida."],
    ["¿Por qué decimos que la Argentina es un país bicontinental?", "Nombrá los países limítrofes y dónde está cada uno.", "¿Qué océano baña las costas argentinas?"],
    ["e6RTjYk_etU", "_eovsB4JlTY"],
    bib("Salmo 139:9-10", "Hasta el extremo del mar", ["“Si tomare las alas del alba Y habitare en el extremo del mar, Aun allí me guiará tu mano, Y me asirá tu diestra” (Salmo 139:9-10).",
        "No hay ningún lugar —ni la Antártida helada ni una isla lejana— donde Dios no esté."], "Oren juntos por las familias que viven en lugares muy fríos y aislados, como las bases antárticas."))

S[3] = sem("La organización política: la Constitución", "La Constitución Nacional; la república representativa y federal; los tres poderes",
    [("PS", 10, 11)],
    ["La <strong>Constitución Nacional</strong> es la ley más importante del país: establece los <strong>derechos y deberes</strong> de los habitantes y cómo se organiza el gobierno. Se sancionó en <strong>1853</strong>.",
     "La Argentina adopta la forma de gobierno <strong>representativa</strong> (el pueblo elige a sus representantes con el voto), <strong>republicana</strong> (el poder se divide en tres) y <strong>federal</strong> (cada provincia tiene su propio gobierno). "
     "Los tres poderes son: el <strong>Legislativo</strong> (el Congreso, que hace las leyes), el <strong>Ejecutivo</strong> (el presidente, que gobierna y las hace cumplir) y el <strong>Judicial</strong> (los jueces, que juzgan según las leyes)."],
    ["Constitución: la ley más importante (1853).", "Representativa, republicana y federal.", "Poderes: Legislativo, Ejecutivo y Judicial."],
    ["Leé con un adulto el Preámbulo de la Constitución. Buscá la frase «invocando la protección de Dios, fuente de toda razón y justicia» y conversá qué significa.",
     "<strong>Cuadro comparativo de los tres poderes:</strong> quién lo ejerce · qué hace · dónde funciona (Casa Rosada, Congreso, Tribunales).",
     "<strong>Collage:</strong> buscá imágenes de la Casa Rosada, el Congreso y el Palacio de Justicia y armá una lámina.",
     "Escribí las normas de tu casa como una pequeña «constitución familiar»: derechos y deberes de todos."],
    ["¿Qué es la Constitución Nacional? ¿Cuándo se sancionó?", "Explicá con tus palabras qué significa que el gobierno sea representativo, republicano y federal.", "¿Qué hace cada uno de los tres poderes?"],
    ["cVfh4x0fTOQ", "d-wzTDP8I9o"],
    bib("Isaías 33:22 · Romanos 13:1", "El Juez, el Legislador y el Rey", ["En nuestro país, el poder se divide en tres para que nadie abuse de él. Solo Dios tiene todo el poder y lo usa con perfecta justicia: “Porque Jehová es nuestro juez, Jehová es nuestro legislador, Jehová es nuestro Rey; él mismo nos salvará” (Isaías 33:22).",
        "“Sea toda persona sometida a las autoridades superiores; porque no hay autoridad sino de parte de Dios” (Romanos 13:1)."], "¿Por qué es bueno que el poder de los gobernantes esté dividido y controlado?"))

S[4] = sem("Los gobiernos provinciales y municipales", "Las 23 provincias y la Ciudad Autónoma de Buenos Aires; gobierno provincial y municipal",
    [("PS", 12, 15)],
    ["La Argentina tiene <strong>23 provincias</strong> y la <strong>Ciudad Autónoma de Buenos Aires</strong>, que es la Capital Federal. Cada provincia tiene su propia constitución y sus tres poderes: "
     "un <strong>gobernador</strong> (Ejecutivo), una <strong>legislatura</strong> (Legislativo) y sus jueces (Judicial).",
     "Dentro de cada provincia están los <strong>municipios</strong>, gobernados por un <strong>intendente</strong> y un <strong>concejo deliberante</strong>. El municipio se ocupa de lo más cercano: las calles, la recolección de residuos, las plazas y el alumbrado."],
    ["23 provincias + la Ciudad Autónoma de Buenos Aires.", "Provincia: gobernador y legislatura.", "Municipio: intendente y concejo deliberante."],
    ["Pintá en un mapa político las 23 provincias y escribí sus capitales.",
     "<strong>Entrevista:</strong> preguntale a un adulto quién es el intendente de tu ciudad, quién es el gobernador y qué servicios da el municipio en tu barrio.",
     "<strong>Juego de memoria:</strong> armá tarjetas con provincias y capitales y jugá en familia.",
     "Resolvé el caso y el «Repasando…» del capítulo 1 en el libro (págs. 14 y 15)."],
    ["¿Cuántas provincias tiene la Argentina? ¿Cuál es la capital de tu provincia?", "¿Quién gobierna una provincia y quién un municipio?", "Nombrá tres servicios que da el municipio."],
    ["2CvAfKq0rt8", "-jSnpFcUWpA"],
    bib("1 Timoteo 2:1-2 · Éxodo 18:21", "Orar por los que gobiernan", ["“Exhorto ante todo, a que se hagan rogativas, oraciones, peticiones y acciones de gracias, por todos los hombres; por los reyes y por todos los que están en eminencia, para que vivamos quieta y reposadamente en toda piedad y honestidad” (1 Timoteo 2:1-2).",
        "Jetro le aconsejó a Moisés elegir “varones de virtud, temerosos de Dios, varones de verdad, que aborrezcan la avaricia” (Éxodo 18:21)."], "Escribí los nombres del presidente, el gobernador y el intendente, y oren por ellos esta semana."))

# ------------------------------------------------------------------ Unidad 2 · Ambientes y recursos naturales (caps. 2 y 3)
S[5] = sem("El relieve de la Argentina", "Montañas, mesetas y llanuras; la cordillera de los Andes; el Aconcagua",
    [("PS", 16, 17)],
    ["El <strong>relieve</strong> son las formas de la superficie terrestre. En la Argentina hay <strong>montañas</strong> (como la cordillera de los Andes, al oeste, con el <strong>Aconcagua</strong>, de 6.961 m, la montaña más alta de América), "
     "<strong>mesetas</strong> (terrenos altos y planos, como la meseta patagónica) y <strong>llanuras</strong> (terrenos bajos y planos, como la llanura pampeana y la chaqueña).",
     "También hay <strong>sierras</strong> (montañas más bajas y antiguas, como las de Córdoba y de Buenos Aires), <strong>valles</strong> y <strong>quebradas</strong> entre las montañas, y <strong>depresiones</strong>, como la laguna del Carbón, en Santa Cruz."],
    ["Montañas, sierras, mesetas, llanuras y valles.", "Los Andes, al oeste; el Aconcagua es la cumbre más alta de América.", "Llanuras al centro y al norte; mesetas en la Patagonia."],
    ["<strong>Maqueta del relieve:</strong> con plastilina o masa de sal, modelá el mapa de la Argentina con los Andes, las sierras, las mesetas y las llanuras. Pintá con colores de mapa físico (marrón, amarillo, verde).",
     "Buscá en un mapa físico las referencias de alturas por colores y explicalas.",
     "Investigá: ¿quién llegó primero a la cumbre del Aconcagua? ¿Cuántos días tarda una expedición?",
     "<strong>Lección oral:</strong> presentá tu maqueta mostrando cada forma del relieve."],
    ["¿Qué es el relieve? Nombrá cuatro formas.", "¿Dónde están la cordillera de los Andes y las llanuras?", "¿Cuál es la montaña más alta de América? ¿Cuánto mide?"],
    ["0wJghM0rcJ8", "mq9M6qupMf4"],
    bib("Salmo 121:1-2 · Salmo 90:2", "Alzaré mis ojos a los montes", ["“Alzaré mis ojos a los montes; ¿De dónde vendrá mi socorro? Mi socorro viene de Jehová, Que hizo los cielos y la tierra” (Salmo 121:1-2).",
        "“Antes que naciesen los montes Y formases la tierra y el mundo, Desde el siglo y hasta el siglo, tú eres Dios” (Salmo 90:2)."], "Las montañas parecen eternas, pero Dios es más grande. ¿En qué momentos necesitás pedirle ayuda?"))

S[6] = sem("El clima y los ríos", "Tipos de clima en la Argentina; las cuencas y los grandes ríos",
    [("PS", 18, 19)],
    ["El <strong>clima</strong> es el estado del tiempo (temperatura, lluvias, vientos) que se repite en un lugar a lo largo de los años. En la Argentina, por su gran extensión de norte a sur, hay climas <strong>cálidos</strong> (en el norte), "
     "<strong>templados</strong> (en el centro), <strong>fríos</strong> (en el sur y en la alta montaña) y <strong>áridos</strong> (secos, en el oeste).",
     "Los ríos forman <strong>cuencas</strong>. La más importante es la del <strong>Plata</strong>, formada por los ríos Paraná, Uruguay y Paraguay, que desembocan en el Río de la Plata. "
     "En el Paraná y el Iguazú, en Misiones, están las <strong>Cataratas del Iguazú</strong>, una de las maravillas naturales del mundo."],
    ["Clima ≠ tiempo: el clima se repite durante años.", "Cálido, templado, frío y árido.", "Cuenca del Plata: Paraná, Uruguay y Paraguay."],
    ["<strong>Registro del tiempo:</strong> durante esta semana anotá cada día la temperatura y si llovió, estuvo nublado o soleado. Al final, armá un gráfico.",
     "Ubicá en un mapa los ríos Paraná, Uruguay, Paraguay, Colorado, Negro y el Río de la Plata.",
     "<strong>Cuadro comparativo:</strong> clima cálido / templado / frío / árido: dónde está, temperatura, lluvias, un lugar de ejemplo.",
     "Buscá fotos de las Cataratas del Iguazú y escribí un epígrafe para cada una."],
    ["¿Qué diferencia hay entre el tiempo y el clima?", "Nombrá los cuatro tipos de clima de la Argentina con un lugar de ejemplo.", "¿Qué ríos forman la cuenca del Plata?"],
    ["suAB-OEb7Qc", "WAgm1KfR920"],
    bib("Génesis 8:22 · Eclesiastés 1:7", "Las estaciones y los ríos", ["Después del diluvio, Dios prometió: “Mientras la tierra permanezca, no cesarán la sementera y la siega, el frío y el calor, el verano y el invierno, y el día y la noche” (Génesis 8:22).",
        "“Los ríos todos van al mar, y el mar no se llena; al lugar de donde los ríos vinieron, allí vuelven para correr de nuevo” (Eclesiastés 1:7)."], "¿Qué nos enseña de Dios que las estaciones se repitan cada año?"))

S[7] = sem("Los biomas de la Argentina", "Selva, monte, estepa, pastizal, bosques; flora y fauna de cada bioma",
    [("PS", 20, 21), ("CS", 5, 6)],
    ["Un <strong>bioma</strong> es una gran región con un clima, un tipo de vegetación y unos animales característicos. En la Argentina hay muchos: la <strong>selva</strong> misionera (con yaguaretés y tucanes), "
     "el <strong>bosque chaqueño</strong>, el <strong>monte</strong> (con cactus y arbustos), la <strong>puna</strong> (con vicuñas), el <strong>pastizal pampeano</strong>, la <strong>estepa patagónica</strong> (con guanacos y choiques) "
     "y el <strong>bosque andino patagónico</strong> (con coihues y huemules).",
     "Cada bioma muestra la creatividad de Dios, que adaptó cada planta y cada animal a su lugar."],
    ["Bioma: clima + vegetación + fauna.", "Selva, bosque chaqueño, monte, puna, pastizal, estepa y bosque andino.", "Cada ser vivo está adaptado a su ambiente."],
    [CARP + "resolvé el «Mapa 2 · Biomas de la Argentina» (págs. 5 y 6).",
     "<strong>Cuadro comparativo de biomas:</strong> bioma · provincias · clima · relieve · vegetación · un animal.",
     "<strong>Collage:</strong> armá un mapa grande de la Argentina y pegá en cada bioma imágenes de sus plantas y animales.",
     "Elegí un animal en peligro (yaguareté, huemul, cardenal amarillo) e investigá por qué está amenazado."],
    ["¿Qué es un bioma?", "Nombrá cuatro biomas argentinos y un animal de cada uno.", "¿Qué bioma hay en tu provincia?"],
    ["D5Nwb1maF3I", "OyoS1MD0_lE"],
    bib("Salmo 104:24-25", "Llena está la tierra", ["“¡Cuán innumerables son tus obras, oh Jehová! Hiciste todas ellas con sabiduría; La tierra está llena de tus beneficios. He allí el grande y anchuroso mar, En donde se mueven seres innumerables” (Salmo 104:24-25).",
        "Dios no hizo un solo paisaje: hizo selvas, desiertos, montañas y llanuras, cada uno lleno de vida."], "¿Qué bioma argentino te gustaría visitar? ¿Qué animal creado por Dios te gustaría ver?"))

S[8] = sem("El derecho a un ambiente sano", "El artículo 41 de la Constitución; cuidar la creación",
    [("PS", 22, 23)],
    ["La Constitución Nacional, en su <strong>artículo 41</strong>, dice que todos los habitantes tienen <strong>derecho a un ambiente sano</strong>, equilibrado y apto para el desarrollo humano, y también el <strong>deber de preservarlo</strong> para las generaciones futuras.",
     "Cuidar el ambiente no es solo una ley: es un mandato de Dios desde el principio. Dios puso al hombre en el huerto «para que lo labrara y lo guardase» (Génesis 2:15). La tierra es de Dios y nosotros somos sus administradores."],
    ["Art. 41: derecho a un ambiente sano y deber de cuidarlo.", "Pensar en las generaciones futuras.", "Somos administradores de la creación de Dios."],
    ["Leé el caso del libro y respondé las preguntas.",
     "<strong>Trabajo práctico · Guardianes de la creación:</strong> durante una semana anotá cuánta basura produce tu familia; separen lo reciclable y armen una compostera con restos de frutas y verduras.",
     "Hacé un afiche con cinco acciones para cuidar el agua y la energía en casa.",
     "Resolvé el «Repasando…» del capítulo 2 en el libro (pág. 23)."],
    ["¿Qué dice el artículo 41 de la Constitución?", "¿Por qué los cristianos debemos cuidar el ambiente?", "Escribí tres acciones de tu familia para cuidar la creación."],
    ["iWEYWcW6XHQ", "UyhaSyl4e9M"],
    bib("Génesis 2:15 · Salmo 24:1", "Labrar y guardar", ["“Tomó, pues, Jehová Dios al hombre, y lo puso en el huerto de Edén, para que lo labrara y lo guardase” (Génesis 2:15).",
        "“De Jehová es la tierra y su plenitud; El mundo, y los que en él habitan” (Salmo 24:1). Si la tierra es de Dios, la cuidamos como algo prestado por Él."], "Si alguien te presta su bicicleta, ¿cómo la cuidás? ¿Y la tierra que Dios nos prestó?"))

S[9] = sem("La sociedad y los recursos naturales", "Recursos renovables, no renovables y perpetuos; cómo la sociedad transforma la naturaleza",
    [("PS", 24, 27), ("YA", 252, 259)],
    ["Los <strong>recursos naturales</strong> son elementos de la naturaleza que las personas usan para vivir: el agua, el suelo, los bosques, los peces, los minerales, el petróleo, el viento y el Sol.",
     "Algunos son <strong>renovables</strong> (se recuperan si se usan con cuidado: los bosques, los peces), otros son <strong>no renovables</strong> (se terminan: el petróleo, los minerales) y otros son <strong>perpetuos</strong> (no se agotan: la energía del Sol, el viento). "
     "La sociedad transforma la naturaleza para aprovecharlos: cultiva, cría animales, construye represas y ciudades."],
    ["Recursos naturales: lo que la naturaleza nos da.", "Renovables, no renovables y perpetuos.", "La sociedad transforma la naturaleza."],
    ["Leé en <em>Yo amo aprender 4</em> el capítulo sobre los ambientes y resolvé las actividades.",
     "<strong>Cuadro comparativo:</strong> recurso renovable / no renovable / perpetuo, con tres ejemplos y cómo se usa cada uno.",
     "Recorré la casa y anotá de qué recurso natural viene cada objeto (la mesa de madera, el vaso de vidrio, la olla de metal, el pan del trigo).",
     "<strong>Lección oral:</strong> explicá el camino de un recurso desde la naturaleza hasta tu casa."],
    ["¿Qué es un recurso natural?", "Explicá la diferencia entre renovable y no renovable con ejemplos.", "¿Cómo transforma la sociedad la naturaleza? Da dos ejemplos."],
    ["EVwqO0QqNUU", "cHWq1fmZsfc"],
    bib("Hechos 14:17 · Santiago 1:17", "Lluvias y tiempos fructíferos", ["Pablo dijo que Dios “no se dejó a sí mismo sin testimonio, haciendo bien, dándonos lluvias del cielo y tiempos fructíferos, llenando de sustento y de alegría nuestros corazones” (Hechos 14:17).",
        "“Toda buena dádiva y todo don perfecto desciende de lo alto, del Padre de las luces” (Santiago 1:17)."], "Hagan una lista de recursos naturales que usaron hoy y den gracias a Dios por cada uno."))

S[10] = sem("Ambientes naturales y construidos", "Ambientes poco y muy transformados; ambientes de la Argentina",
    [("PS", 28, 29), ("YA", 260, 269)],
    ["Un <strong>ambiente</strong> es el resultado de la relación entre la naturaleza y la sociedad que vive allí. Hay ambientes <strong>poco transformados</strong>, como la selva o la puna, "
     "y otros <strong>muy transformados</strong>, como las ciudades o los campos de cultivo.",
     "Para estudiar un ambiente miramos sus <strong>elementos naturales</strong> (relieve, clima, agua, vegetación, fauna) y sus <strong>elementos construidos</strong> por la sociedad (casas, rutas, cultivos, fábricas)."],
    ["Ambiente = naturaleza + sociedad.", "Poco transformados y muy transformados.", "Elementos naturales y elementos construidos."],
    ["Terminá en <em>Yo amo aprender 4</em> el capítulo sobre los ambientes.",
     "Buscá dos fotos, una de un ambiente poco transformado y otra de uno muy transformado, y escribí debajo los elementos naturales y construidos de cada una.",
     "<strong>Cuadro comparativo:</strong> la puna / la ciudad de Buenos Aires: relieve, clima, actividades, construcciones, cantidad de habitantes.",
     "Observá desde la ventana o en una caminata tu ambiente y anotá qué es natural y qué fue construido."],
    ["¿Qué es un ambiente?", "Escribí un ejemplo de ambiente poco transformado y uno muy transformado.", "¿Cómo es el ambiente donde vivís?"],
    ["usv8SrSRGUI"],
    bib("Génesis 1:28-31", "Dios vio que era bueno", ["Dios bendijo al hombre y a la mujer y les dijo: “Fructificad y multiplicaos; llenad la tierra, y sojuzgadla” (Génesis 1:28).",
        "“Y vio Dios todo lo que había hecho, y he aquí que era bueno en gran manera” (Génesis 1:31). Transformamos la tierra para vivir, pero con respeto por lo que Dios hizo bueno."], "¿Qué cosas construidas por las personas ayudan a cuidar la creación? ¿Cuáles la dañan?"))

S[11] = sem("Los problemas ambientales", "Contaminación del agua, del aire y del suelo; deforestación; residuos",
    [("PS", 30, 31)],
    ["Un <strong>problema ambiental</strong> aparece cuando la sociedad usa mal los recursos o los daña. Por ejemplo: la <strong>contaminación</strong> del agua de los ríos con residuos de fábricas, "
     "la contaminación del aire con humo, la <strong>deforestación</strong> (talar bosques sin replantar), los <strong>incendios</strong> y la acumulación de <strong>basura</strong>.",
     "Los problemas ambientales afectan a las personas, en especial a las más pobres, y a los animales y plantas. Para resolverlos hacen falta leyes, controles del Estado, empresas responsables y vecinos que cuiden su lugar."],
    ["Problema ambiental: daño a la naturaleza por mal uso.", "Contaminación, deforestación, incendios, basura.", "La solución necesita a todos: Estado, empresas y vecinos."],
    ["Buscá con un adulto una noticia sobre un problema ambiental de la Argentina y respondé: ¿qué pasa?, ¿dónde?, ¿a quién afecta?, ¿qué se puede hacer?",
     "<strong>Entrevista:</strong> preguntale a un abuelo cómo era el río, el arroyo o el barrio de su infancia y qué cambió.",
     "Hacé una campaña familiar: un cartel con tres reglas para cuidar el ambiente en casa.",
     "<strong>Lección oral:</strong> presentá el problema ambiental investigado y una posible solución."],
    ["¿Qué es un problema ambiental?", "Nombrá tres problemas ambientales y su causa.", "¿Qué podés hacer vos para cuidar el ambiente?"],
    ["TV-YEQOIFuQ", "bR2X6sqsAiY"],
    bib("Romanos 8:20-22 · Apocalipsis 21:5", "La creación espera", ["Por el pecado, toda la creación sufre: “Porque sabemos que toda la creación gime a una, y a una está con dolores de parto hasta ahora” (Romanos 8:22).",
        "Pero Dios promete: “He aquí, yo hago nuevas todas las cosas” (Apocalipsis 21:5). Mientras tanto, cuidamos la creación con esperanza."], "¿Cómo se relaciona el egoísmo de las personas con los problemas ambientales?"))

S[12] = sem("Las áreas protegidas y el 25 de Mayo", "Parques y reservas nacionales; la Revolución de Mayo de 1810",
    [("PS", 32, 33)],
    ["Las <strong>áreas protegidas</strong> son lugares donde la ley cuida la naturaleza: los <strong>parques nacionales</strong> (como Iguazú, Nahuel Huapi, Los Glaciares o Talampaya) y las <strong>reservas</strong>. "
     "Allí trabajan los <strong>guardaparques</strong>, que cuidan los animales y las plantas y enseñan a los visitantes.",
     "El <strong>25 de mayo de 1810</strong>, en Buenos Aires, los vecinos reunidos en el <strong>Cabildo</strong> formaron la <strong>Primera Junta</strong>, el primer gobierno patrio. Fue el comienzo del camino hacia la independencia."],
    ["Parques nacionales y reservas: naturaleza protegida por ley.", "Guardaparques: los que la cuidan.", "25 de mayo de 1810: la Primera Junta, primer gobierno patrio."],
    ["Leé el caso de las reservas y resolvé el «Repasando…» del capítulo 3 (pág. 33).",
     "<strong>Folleto turístico:</strong> elegí un parque nacional y armá un folleto con mapa, fotos, animales, plantas y reglas para visitarlo.",
     "Hacé una línea del tiempo del 18 al 25 de mayo de 1810.",
     "<strong>Celebración:</strong> preparen en familia un chocolate caliente con pastelitos o empanadas y conversen sobre la Revolución de Mayo."],
    ["¿Para qué sirven las áreas protegidas? Nombrá tres parques nacionales.", "¿Qué hace un guardaparque?", "¿Qué pasó el 25 de mayo de 1810?"],
    ["7-PhkyNmEl4", "8G9zfpD-0G0"],
    bib("Proverbios 12:10 · Salmo 33:12", "El justo cuida a sus animales", ["“El justo cuida de la vida de su bestia” (Proverbios 12:10). Cuidar a los animales y sus lugares es parte de una vida justa.",
        "“Bienaventurada la nación cuyo Dios es Jehová, El pueblo que él escogió como heredad para sí” (Salmo 33:12)."], "Oren por la Argentina: por sus gobernantes, por la paz y para que muchos conozcan a Dios."))

# ------------------------------------------------------------------ Unidad 3 · Espacios rurales y urbanos (caps. 4 y 5)
S[13] = sem("Los espacios rurales", "Qué es un espacio rural; actividades primarias; agricultura, ganadería, minería, pesca y forestación",
    [("PS", 34, 35)],
    ["Los <strong>espacios rurales</strong> son las zonas del campo, donde hay poca población y las viviendas están separadas. Allí se realizan sobre todo <strong>actividades primarias</strong>: las que obtienen recursos directamente de la naturaleza.",
     "Las actividades primarias son la <strong>agricultura</strong> (cultivar), la <strong>ganadería</strong> (criar animales), la <strong>pesca</strong>, la <strong>minería</strong> (extraer minerales) y la <strong>forestación</strong> (plantar árboles para obtener madera). "
     "Lo que se produce en el campo después se transforma en las industrias (actividades secundarias) y se vende en los comercios (actividades terciarias)."],
    ["Espacio rural: poca población, viviendas dispersas.", "Actividades primarias: agricultura, ganadería, pesca, minería, forestación.", "Primarias → secundarias → terciarias."],
    ["<strong>Cuadro comparativo:</strong> actividades primarias, secundarias y terciarias: qué son y tres ejemplos de cada una.",
     "Elegí un alimento de tu mesa (el pan, la leche, el dulce de leche) y dibujá su <strong>circuito productivo</strong>: del campo a la fábrica, al comercio y a tu casa.",
     "<strong>Collage:</strong> recortá imágenes de actividades del campo y clasificalas.",
     "<strong>Entrevista:</strong> si conocés a alguien que viva o haya vivido en el campo, preguntale cómo era un día de trabajo."],
    ["¿Qué es un espacio rural?", "¿Qué son las actividades primarias? Nombrá cinco.", "Dibujá el circuito productivo de un alimento."],
    ["dO-V1IfNq9o", "l_Mv06EwzNM"],
    bib("Santiago 5:7 · Génesis 3:19", "El labrador espera con paciencia", ["“Mirad cómo el labrador espera el precioso fruto de la tierra, aguardando con paciencia hasta que reciba la lluvia temprana y la tardía” (Santiago 5:7).",
        "Después del pecado, Dios dijo que el hombre comería el pan “con el sudor de tu rostro” (Génesis 3:19). Trabajar la tierra cuesta esfuerzo y paciencia."], "¿Qué podés aprender del labrador sobre la paciencia?"))

S[14] = sem("La agricultura y la ganadería pampeanas", "La región pampeana; cereales, oleaginosas y ganado vacuno; el trabajo en el campo",
    [("PS", 36, 37)],
    ["La <strong>llanura pampeana</strong> tiene suelos muy fértiles, clima templado y lluvias suficientes: por eso es una de las mejores zonas del mundo para la <strong>agricultura</strong> y la <strong>ganadería</strong>.",
     "Allí se cultivan <strong>cereales</strong> (trigo, maíz) y <strong>oleaginosas</strong> (soja, girasol), y se crían vacas para obtener carne y leche. Hoy se usan máquinas modernas, como sembradoras y cosechadoras, y gran parte de la producción se <strong>exporta</strong> a otros países."],
    ["Pampa: suelos fértiles y clima templado.", "Cereales (trigo, maíz) y oleaginosas (soja, girasol).", "Ganadería vacuna: carne y leche."],
    ["Pintá en un mapa la región pampeana y dibujá sus cultivos y animales.",
     "<strong>Trabajo práctico:</strong> sembrá en un vasito semillas de trigo, maíz o girasol, y llevá un registro de su crecimiento durante el mes.",
     "Buscá en el almacén o la alacena productos que vengan del trigo, del maíz, de la soja y del girasol.",
     "<strong>Lección oral:</strong> explicá el camino del trigo hasta el pan."],
    ["¿Por qué la región pampeana es buena para la agricultura y la ganadería?", "Escribí dos cereales y dos oleaginosas.", "¿Qué máquinas se usan hoy en el campo?"],
    ["fRFoGr8P8Uw", "jB2okPejJSY"],
    bib("Levítico 19:9-10 · Rut 2:2-3", "Dejar para el pobre", ["Dios mandó a Israel: “Cuando siegues la mies de tu tierra, no segarás hasta el último rincón de ella, ni espigarás tu tierra segada… para el pobre y para el extranjero lo dejarás” (Levítico 19:9-10).",
        "Así, Rut, una extranjera pobre, pudo recoger espigas en el campo de Booz (Rut 2:2-3)."], "¿Qué podés compartir vos con alguien que tiene menos?"))

S[15] = sem("Las economías regionales y el Día de la Bandera", "Producciones de cada región; Manuel Belgrano y la bandera",
    [("PS", 38, 39), ("YA", 324, 324)],
    ["Fuera de la región pampeana, cada región produce lo que su clima y su suelo permiten: son las <strong>economías regionales</strong>. Por ejemplo: <strong>vid</strong> en Mendoza y San Juan, <strong>caña de azúcar</strong> en Tucumán y Jujuy, "
     "<strong>yerba mate</strong> y té en Misiones, <strong>algodón</strong> en el Chaco, <strong>manzanas y peras</strong> en el Alto Valle de Río Negro, <strong>ovejas</strong> en la Patagonia.",
     "El <strong>20 de junio</strong> recordamos a <strong>Manuel Belgrano</strong>, creador de la bandera, que la izó por primera vez a orillas del río Paraná, en Rosario, en 1812. Belgrano fue un hombre de fe, honrado, que donó su sueldo para fundar escuelas."],
    ["Economías regionales: producciones de cada región.", "Vid, caña de azúcar, yerba mate, algodón, frutas, lana.", "20 de junio: Día de la Bandera; Manuel Belgrano."],
    ["<strong>Mapa productivo:</strong> en un mapa de la Argentina dibujá o pegá el producto principal de cada región.",
     "<strong>Cuadro:</strong> producto · provincia · clima que necesita · qué se fabrica con él.",
     "Leé en <em>Yo amo aprender 4</em> la página del Día de la Bandera y escribí tres virtudes de Belgrano.",
     "Probá en familia productos de distintas regiones (mate, dulce de membrillo, miel, manzanas) y ubicá en el mapa de dónde vienen."],
    ["¿Qué son las economías regionales?", "Escribí el producto principal de: Mendoza, Tucumán, Misiones, Río Negro, Chaco.", "¿Quién fue Manuel Belgrano y qué hizo?"],
    ["119Gygx7jhI", "LKLkVVlHfKY"],
    bib("Proverbios 22:1 · Proverbios 11:3", "Un buen nombre", ["“De más estima es el buen nombre que las muchas riquezas, Y la buena fama más que la plata y el oro” (Proverbios 22:1).",
        "Belgrano murió pobre, pero recordamos su honradez. “La integridad de los rectos los encaminará” (Proverbios 11:3)."], "¿Por qué la honradez vale más que las riquezas?"))

S[16] = sem("La vida en el campo y las fiestas regionales", "Cómo se vive en el campo: escuelas, transporte, servicios; fiestas populares",
    [("PS", 40, 43)],
    ["La <strong>vida en el campo</strong> tiene ventajas —el aire puro, la tranquilidad, el contacto con la naturaleza y los animales— y desafíos: las distancias son largas, los caminos a veces son de tierra, y llegar a un hospital o a un comercio lleva tiempo. "
     "En muchos lugares, las familias rurales se ayudan entre sí y tienen una vida comunitaria fuerte.",
     "En todo el país se hacen <strong>fiestas regionales</strong> para celebrar las cosechas y las tradiciones: la Fiesta de la Vendimia en Mendoza, la del Poncho en Catamarca, la de la Yerba Mate en Misiones, la del Trigo en Leones."],
    ["Campo: tranquilidad y naturaleza, pero distancias largas.", "Las familias rurales se ayudan.", "Fiestas regionales: celebran cosechas y tradiciones."],
    ["Leé el caso de las fiestas y resolvé el «Repasando…» del capítulo 4 en el libro (pág. 43).",
     "<strong>Cuadro comparativo:</strong> vivir en el campo / vivir en la ciudad: ventajas y desventajas.",
     "Investigá una fiesta regional: dónde, cuándo, qué celebra, qué comidas y música tiene. Armá una tarjeta de invitación.",
     "<strong>Lección oral:</strong> contá cómo te imaginás un día viviendo en el campo."],
    ["Escribí dos ventajas y dos desafíos de vivir en el campo.", "Nombrá tres fiestas regionales y qué celebran.", "¿Por qué crees que en el campo las familias se ayudan tanto?"],
    ["tz93CTucYec", "MaE6rk0daRk"],
    bib("Deuteronomio 16:13-15", "Las fiestas de la cosecha", ["Dios le mandó a Israel celebrar la fiesta de los tabernáculos “cuando hayas hecho la cosecha de tu era y de tu lagar. Y te alegrarás en tus fiestas, tú, tu hijo, tu hija, tu siervo, tu sierva, y el levita, el extranjero, el huérfano y la viuda” (Deuteronomio 16:13-14).",
        "Era una fiesta para agradecer a Dios por la cosecha… ¡e invitar a los que estaban solos!"], "¿A quién podrían invitar en familia para compartir una comida y dar gracias a Dios?"))

S[17] = sem("Los espacios urbanos", "Qué es una ciudad; ciudades grandes, medianas y pequeñas",
    [("PS", 44, 45), ("YA", 312, 317)],
    ["Los <strong>espacios urbanos</strong> son las ciudades: tienen mucha población, las construcciones están juntas, hay calles pavimentadas, edificios, comercios y servicios. "
     "En la Argentina, más de 9 de cada 10 personas viven en ciudades.",
     "Hay <strong>ciudades pequeñas</strong> (pueblos), <strong>medianas</strong> (como muchas capitales de provincia) y <strong>grandes</strong>. Cuando una ciudad crece tanto que se une con las vecinas forma una <strong>aglomeración</strong>, como el Gran Buenos Aires, el Gran Córdoba o el Gran Rosario."],
    ["Espacio urbano: mucha población y construcciones juntas.", "Ciudades pequeñas, medianas y grandes.", "Aglomeración: varias ciudades unidas."],
    ["Leé en <em>Yo amo aprender 4</em> el capítulo sobre las ciudades.",
     "Ubicá en el mapa las cinco ciudades más pobladas de la Argentina.",
     "<strong>Trabajo práctico:</strong> dibujá un plano de tu barrio o del centro de tu ciudad con la plaza, la iglesia, el hospital, los comercios y las referencias.",
     "<strong>Entrevista:</strong> preguntale a un familiar cómo cambió tu ciudad desde que él era chico."],
    ["¿Qué es un espacio urbano?", "¿Qué diferencia hay entre una ciudad pequeña y una grande?", "¿Qué es una aglomeración? Nombrá una."],
    ["VbIDV6gzUMA", "dO-V1IfNq9o"],
    bib("Mateo 5:14-16", "Una ciudad sobre un monte", ["Jesús dijo: “Vosotros sois la luz del mundo; una ciudad asentada sobre un monte no se puede esconder” (Mateo 5:14).",
        "“Así alumbre vuestra luz delante de los hombres, para que vean vuestras buenas obras, y glorifiquen a vuestro Padre que está en los cielos” (Mateo 5:16)."], "¿Cómo puede tu familia ser luz en tu barrio o tu ciudad?"))

S[18] = sem("Las actividades urbanas y el 9 de Julio", "Industria, comercio y servicios; la Declaración de la Independencia",
    [("PS", 46, 47), ("YA", 318, 323)],
    ["En las ciudades predominan las <strong>actividades secundarias</strong> (las <strong>industrias</strong>, que transforman la materia prima en productos) y las <strong>terciarias</strong> (el <strong>comercio</strong> y los <strong>servicios</strong>: transporte, salud, educación, bancos).",
     "El <strong>9 de julio de 1816</strong>, en una casa de Tucumán, los diputados de las provincias reunidos en el <strong>Congreso</strong> declararon la <strong>independencia</strong>: las Provincias Unidas de Sudamérica serían libres de España y de toda dominación extranjera."],
    ["Actividades secundarias: industria.", "Actividades terciarias: comercio y servicios.", "9 de julio de 1816: la Declaración de la Independencia en Tucumán."],
    ["Terminá en <em>Yo amo aprender 4</em> el capítulo de las ciudades.",
     "<strong>Recorrido:</strong> con un adulto, caminá dos cuadras de tu barrio y anotá qué comercios, servicios o fábricas hay. Clasificalos.",
     "<strong>Entrevista:</strong> preguntales a dos familiares en qué trabajan y si su trabajo es una actividad primaria, secundaria o terciaria.",
     "Dibujá la Casa de Tucumán y escribí debajo qué pasó allí."],
    ["¿Qué son las actividades secundarias y terciarias? Dos ejemplos de cada una.", "¿Qué pasó el 9 de julio de 1816? ¿Dónde?", "¿En qué trabajan las personas de tu familia?"],
    ["NsJfgkBl9Xo", "SJS6npyAiC0"],
    bib("Gálatas 5:1 · Juan 8:36", "La verdadera libertad", ["Celebramos la independencia de nuestra patria. Pero la Biblia habla de una libertad aún mayor: “Estad, pues, firmes en la libertad con que Cristo nos hizo libres” (Gálatas 5:1).",
        "“Así que, si el Hijo os libertare, seréis verdaderamente libres” (Juan 8:36): libres del pecado para amar a Dios y servir a otros."], "¿De qué nos libera Jesús? ¿Cómo usamos bien esa libertad?"))

S[19] = sem("Los usos del suelo urbano", "Zonas residenciales, comerciales, industriales y verdes; los servicios urbanos",
    [("PS", 48, 49)],
    ["En una ciudad, cada parte se usa para algo distinto: hay zonas <strong>residenciales</strong> (donde están las viviendas), <strong>comerciales</strong> (con muchos negocios, como el centro), <strong>industriales</strong> (con fábricas, en general en las afueras) "
     "y <strong>espacios verdes</strong> (plazas y parques). Estos son los <strong>usos del suelo</strong>.",
     "Para vivir bien, la ciudad necesita <strong>servicios</strong>: agua potable, cloacas, electricidad, gas, recolección de residuos, transporte público, hospitales y escuelas."],
    ["Usos del suelo: residencial, comercial, industrial, verde.", "Servicios urbanos: agua, cloacas, luz, gas, transporte, residuos.", "El municipio organiza el uso del suelo."],
    ["En el plano de tu barrio, pintá con colores distintos las zonas residenciales, comerciales, industriales y verdes.",
     "<strong>Maqueta:</strong> con cajitas y papeles armá una ciudad pequeña con todas sus zonas.",
     "Hacé una lista de los servicios que tiene tu casa y de dónde viene cada uno (por ejemplo, el agua de la red, la luz de la central).",
     "<strong>Lección oral:</strong> presentá tu maqueta explicando cada uso del suelo."],
    ["¿Qué son los usos del suelo? Nombrá cuatro.", "¿Qué servicios necesita una ciudad?", "¿Dónde suelen estar las industrias? ¿Por qué?"],
    ["dRjzjihvTpw"],
    bib("Nehemías 2:17-18 · 4:6", "Reconstruir la ciudad", ["Nehemías vio que los muros de Jerusalén estaban destruidos y dijo: “Venid, y edifiquemos el muro de Jerusalén” (Nehemías 2:17). Cada familia reparó la parte que estaba frente a su casa (Nehemías 3).",
        "“Edificamos, pues, el muro… porque el pueblo tuvo ánimo para trabajar” (Nehemías 4:6)."], "¿Qué podría hacer tu familia para cuidar «la parte frente a su casa» en tu barrio?"))

S[20] = sem("Los problemas urbanos", "Tránsito, contaminación, residuos, falta de vivienda; ciudades más amables",
    [("PS", 50, 53), ("CS", 11, 12)],
    ["Las ciudades grandes tienen <strong>problemas</strong>: el <strong>tránsito</strong> congestionado, la <strong>contaminación</strong> del aire y el ruido, la acumulación de <strong>residuos</strong>, y familias que no tienen una <strong>vivienda</strong> digna o que viven sin servicios.",
     "Para resolverlos, el gobierno planifica (transporte público, ciclovías, plantas de reciclaje, planes de vivienda) y los vecinos colaboran. Los cristianos también ayudamos: muchas iglesias sirven con comedores, roperos y visitas a los que están solos."],
    ["Problemas urbanos: tránsito, contaminación, residuos, vivienda.", "Soluciones: planificación y participación de los vecinos.", "Servir al prójimo en nuestra ciudad."],
    ["Leé el caso del libro y resolvé el «Repasando…» del capítulo 5 (pág. 53).",
     "<strong>Cuadro comparativo:</strong> problema urbano · causa · consecuencia · solución posible.",
     "<strong>Trabajo práctico solidario:</strong> organicen en familia una pequeña ayuda para alguien del barrio (llevar una comida, ordenar ropa para donar, visitar a un anciano).",
     "Mirá el video sobre la contaminación y hacé un cartel para un barrio más limpio."],
    ["Nombrá tres problemas de las ciudades grandes y su causa.", "¿Qué puede hacer el gobierno? ¿Y los vecinos?", "¿Cómo puede ayudar una familia cristiana en su ciudad?"],
    ["lhjMYig0WGY", "m0ppScatiyA"],
    bib("Jeremías 29:7 · Mateo 25:35-36", "Procurar la paz de la ciudad", ["Dios les dijo a los israelitas que vivían en Babilonia: “Y procurad la paz de la ciudad a la cual os hice transportar, y rogad por ella a Jehová; porque en su paz tendréis vosotros paz” (Jeremías 29:7).",
        "Jesús dijo: “Tuve hambre, y me disteis de comer… fui forastero, y me recogisteis” (Mateo 25:35)."], "¿Qué necesidad de tu ciudad podrían presentar en oración esta semana?"))

# ------------------------------------------------------------------ Unidad 4 · Los pueblos de América (caps. 6 y 7)
S[21] = sem("Los primeros americanos", "Cómo llegaron las personas a América; cazadores y recolectores; la agricultura",
    [("PS", 54, 55)],
    ["Los primeros habitantes de América llegaron desde Asia, probablemente cruzando por el norte, donde Asia y América están muy cerca (el estrecho de Bering), y fueron bajando por todo el continente. "
     "Al principio eran <strong>cazadores y recolectores</strong>: se movían de un lugar a otro siguiendo a los animales y buscando frutos (eran <strong>nómades</strong>).",
     "Con el tiempo, algunos pueblos aprendieron a <strong>cultivar</strong> el maíz, la papa, el zapallo y el poroto. Entonces se quedaron a vivir en un lugar (se volvieron <strong>sedentarios</strong>), construyeron aldeas y después grandes ciudades. "
     "La Biblia enseña que todos los pueblos descienden de los mismos primeros padres y fueron poblando la tierra (Hechos 17:26)."],
    ["Los primeros americanos llegaron desde Asia.", "Nómades: cazadores y recolectores. Sedentarios: agricultores.", "Maíz, papa, zapallo y poroto: cultivos americanos."],
    ["Trazá en un planisferio el camino de los primeros pobladores, desde Asia hasta el sur de América.",
     "<strong>Cuadro comparativo:</strong> nómades / sedentarios: cómo conseguían el alimento, vivienda, herramientas.",
     "Buscá en la cocina alimentos de origen americano (papa, maíz, tomate, zapallo, chocolate) y hacé una lista: ¡el mundo los conoció gracias a los pueblos de América!",
     "<strong>Lección oral:</strong> explicá por qué la agricultura cambió la forma de vivir."],
    ["¿Desde dónde llegaron los primeros pobladores de América?", "¿Qué diferencia hay entre un pueblo nómade y uno sedentario?", "Nombrá cinco alimentos de origen americano."],
    ["oNpJSqZwGoE", "fPTJ9BabMOU"],
    bib("Hechos 17:26-27", "Un solo linaje", ["“Y de una sangre ha hecho todo el linaje de los hombres, para que habiten sobre toda la faz de la tierra; y les ha prefijado el orden de los tiempos, y los límites de su habitación; para que busquen a Dios, si en alguna manera, palpando, puedan hallarle” (Hechos 17:26-27).",
        "Todos los pueblos de la tierra son una sola familia humana, creada por Dios."], "Si todos venimos de la misma familia, ¿cómo deberíamos tratar a personas de otros pueblos?"))

S[22] = sem("Los mayas", "Ubicación, ciudades, escritura, matemática y calendario de los mayas",
    [("PS", 56, 57)],
    ["Los <strong>mayas</strong> vivieron en el sur de México y en América Central (Guatemala, Belice, Honduras). Construyeron <strong>ciudades</strong> con grandes pirámides escalonadas y templos, como Chichén Itzá, Tikal y Palenque.",
     "Eran grandes observadores del cielo: crearon un <strong>calendario</strong> muy preciso, usaron el <strong>cero</strong> en su numeración y desarrollaron una <strong>escritura</strong> con jeroglíficos. Cultivaban maíz, frijoles y cacao, y cada ciudad tenía su propio rey."],
    ["Mayas: sur de México y América Central.", "Pirámides, calendario, el cero y la escritura.", "Ciudades-Estado con su propio rey."],
    ["Ubicá en un mapa de América el territorio maya.",
     "<strong>Desafío matemático:</strong> buscá cómo escribían los mayas los números con puntos y rayas y escribí tu edad y el año actual.",
     "Dibujá una pirámide maya con su templo arriba.",
     "Investigá: ¿qué bebida hacían los mayas con el cacao?"],
    ["¿Dónde vivieron los mayas?", "Nombrá tres aportes de los mayas.", "¿Cómo eran sus ciudades?"],
    ["tZQWYafLrFM", "NnsDI5PN1Fs"],
    bib("Salmo 19:1-3 · Romanos 1:20", "Los cielos cuentan la gloria de Dios", ["Los mayas miraban el cielo con atención y calculaban los movimientos del Sol y de Venus. La Biblia dice: “Los cielos cuentan la gloria de Dios, Y el firmamento anuncia la obra de sus manos” (Salmo 19:1).",
        "La creación muestra “su eterno poder y deidad” a todos los pueblos (Romanos 1:20)."], "¿Qué te enseña el cielo de noche sobre Dios?"))

S[23] = sem("Los aztecas", "Tenochtitlan; organización, agricultura en chinampas, comercio y tributos",
    [("PS", 58, 59)],
    ["Los <strong>aztecas</strong> (o mexicas) fundaron su capital, <strong>Tenochtitlan</strong>, sobre una isla en el lago de Texcoco, donde hoy está la Ciudad de México. Era una ciudad enorme, con calzadas, canales y templos.",
     "Cultivaban en <strong>chinampas</strong>, unas huertas flotantes sobre el lago. Su emperador, el <strong>tlatoani</strong>, gobernaba un gran imperio, y los pueblos conquistados debían pagar <strong>tributos</strong> (alimentos, mantas, plumas, oro). Tenían grandes mercados, como el de Tlatelolco."],
    ["Aztecas: centro de México; capital Tenochtitlan.", "Chinampas: huertas sobre el lago.", "El tlatoani y los tributos de los pueblos sometidos."],
    ["Dibujá Tenochtitlan sobre el lago, con sus calzadas y chinampas.",
     "<strong>Trabajo práctico:</strong> armá una chinampa en miniatura: una bandeja con agua, un rectángulo de telgopor con tierra, y sembrá semillas de poroto o lenteja.",
     "<strong>Cuadro comparativo:</strong> mayas / aztecas: ubicación, capital o ciudades, forma de gobierno, cultivos, aportes.",
     "Buscá palabras que el castellano tomó del náhuatl, la lengua azteca: chocolate, tomate, aguacate, chicle."],
    ["¿Dónde estaba Tenochtitlan?", "¿Qué eran las chinampas?", "¿Qué era un tributo?"],
    ["Z7mscV0Q_Qs", "sR5wA4yxO9s"],
    bib("Hechos 17:22-25", "Al Dios no conocido", ["Los aztecas adoraban a muchos dioses y creían que debían alimentarlos con sacrificios. En Atenas, Pablo vio un altar “AL DIOS NO CONOCIDO” y anunció: “El Dios que hizo el mundo y todas las cosas que en él hay… ni es honrado por manos de hombres, como si necesitase de algo; pues él es quien da a todos vida y aliento y todas las cosas” (Hechos 17:23-25).",
        "Dios no necesita nuestros sacrificios: Jesús se entregó una vez y para siempre por nosotros (Hebreos 10:10)."], "¿Qué diferencia hay entre los dioses que había que alimentar y el Dios que nos da todo?"))

S[24] = sem("Los incas y el 17 de Agosto", "El Tahuantinsuyo; Cusco; caminos, terrazas de cultivo y quipus; San Martín",
    [("PS", 60, 63), ("YA", 276, 285)],
    ["Los <strong>incas</strong> formaron el imperio más grande de América: el <strong>Tahuantinsuyo</strong>, que iba desde el sur de Colombia hasta el centro de Chile y el noroeste de la Argentina. Su capital era <strong>Cusco</strong>, y su emperador, el <strong>Inca</strong>.",
     "Construyeron miles de kilómetros de <strong>caminos</strong> (el Qhapaq Ñan) por los que corrían los mensajeros (chasquis), <strong>terrazas de cultivo</strong> en las laderas de las montañas y ciudades de piedra como <strong>Machu Picchu</strong>. Para registrar datos usaban los <strong>quipus</strong>, cuerdas con nudos. "
     "El <strong>17 de agosto</strong> recordamos al general <strong>José de San Martín</strong>, que cruzó los Andes para liberar Chile y Perú."],
    ["Incas: Tahuantinsuyo, capital Cusco.", "Caminos, terrazas de cultivo, quipus, Machu Picchu.", "17 de agosto: el general San Martín."],
    ["Leé en <em>Yo amo aprender 4</em> las páginas sobre los incas y resolvé las actividades.",
     "<strong>Quipu casero:</strong> con hilos de colores y nudos, armá un quipu que registre cuántas personas hay en tu familia, cuántos libros leíste y cuántos días faltan para tu cumpleaños.",
     "Completá tu cuadro comparativo agregando la columna de los incas.",
     "Leé el caso sobre los Andes y resolvé el «Repasando…» del capítulo 6 (págs. 62 y 63). Agregá a tu línea del tiempo el cruce de los Andes (1817)."],
    ["¿Qué territorio ocupaba el imperio inca?", "¿Qué eran los quipus y los chasquis?", "Escribí tres semejanzas y tres diferencias entre mayas, aztecas e incas."],
    ["ZX8-wvpz9uw", "iX3XYXxZtAg", "J5YoGQ8Os8Y"],
    bib("Isaías 40:3-4 · Juan 14:6", "Preparad camino", ["Los incas construyeron caminos que cruzaban montañas y quebradas. Isaías profetizó: “Preparad camino a Jehová; enderezad calzada en la soledad a nuestro Dios. Todo valle sea alzado, y bájese todo monte y collado” (Isaías 40:3-4).",
        "Jesús dijo: “Yo soy el camino, y la verdad, y la vida; nadie viene al Padre, sino por mí” (Juan 14:6)."], "¿Por qué Jesús se llama a sí mismo «el camino»?"))

S[25] = sem("El poblamiento del actual territorio argentino", "Los primeros pobladores de nuestro territorio; la megafauna; pinturas rupestres",
    [("PS", 64, 65), ("CS", 17, 18)],
    ["Los primeros pobladores llegaron al actual territorio argentino hace miles de años. Encontraron animales enormes, hoy desaparecidos, que forman la <strong>megafauna</strong>: el <strong>gliptodonte</strong> (un armadillo gigante), el <strong>megaterio</strong> (un perezoso del tamaño de un elefante) y el <strong>macrauquenia</strong>.",
     "Dejaron huellas de su vida: <strong>puntas de flecha</strong> de piedra, restos de fogones y <strong>pinturas rupestres</strong>, como las de la <strong>Cueva de las Manos</strong>, en Santa Cruz, donde estamparon el contorno de sus manos en la roca."],
    ["Primeros pobladores de nuestro territorio: cazadores y recolectores.", "Megafauna: gliptodonte, megaterio.", "Cueva de las Manos: pinturas rupestres."],
    [CARP + "resolvé el «Espacio de Trabajo Integral 1 · Megafauna en Buenos Aires» (págs. 17 y 18).",
     "<strong>Pintura rupestre:</strong> sobre una piedra grande o un papel madera arrugado, estampá tu mano con pintura y dibujá animales como en la Cueva de las Manos.",
     "Visitá, si es posible, un museo de ciencias naturales con restos de megafauna, o mirá fotos y dibujá un gliptodonte.",
     "Buscá en qué provincias se encontraron restos de gliptodontes."],
    ["¿Qué era la megafauna? Nombrá dos animales.", "¿Qué es una pintura rupestre? ¿Dónde está la Cueva de las Manos?", "¿Qué objetos nos permiten conocer cómo vivían los primeros pobladores?"],
    ["LnktiwB4Ff0", "MKoTo0josKM"],
    bib("Job 40:15-19 · Génesis 1:24-25", "Los grandes animales de Dios", ["Dios le mostró a Job un animal enorme: “He aquí ahora behemot, el cual hice como a ti… Su fuerza está en sus lomos… Él es el principio de los caminos de Dios” (Job 40:15-19).",
        "Dios creó todos los animales de la tierra “según su especie… Y vio Dios que era bueno” (Génesis 1:25). Los fósiles nos recuerdan la grandeza de la creación."], "¿Qué animal enorme de la creación te asombra más?"))

S[26] = sem("Cazadores y recolectores", "Los pueblos cazadores-recolectores: tehuelches, onas, yámanas; vivienda, alimento, herramientas",
    [("PS", 66, 67), ("CS", 7, 8)],
    ["Algunos pueblos del actual territorio argentino siguieron siendo <strong>cazadores y recolectores</strong> hasta la llegada de los europeos. En la Patagonia, los <strong>tehuelches</strong> cazaban guanacos y choiques con <strong>boleadoras</strong> y vivían en toldos de cuero que trasladaban.",
     "En Tierra del Fuego, los <strong>selk'nam</strong> (onas) cazaban guanacos, y los <strong>yámanas</strong> navegaban en canoas por los canales fríos y pescaban. En el Chaco, los <strong>qom</strong> (tobas) y los <strong>wichís</strong> cazaban, pescaban y recolectaban frutos del monte."],
    ["Cazadores y recolectores: se trasladaban según las estaciones.", "Tehuelches: guanacos, boleadoras, toldos.", "Yámanas: canoas y pesca en Tierra del Fuego."],
    [CARP + "resolvé el «Mapa 3 · Pueblos originarios de la Argentina» (págs. 7 y 8).",
     "Hacé unas <strong>boleadoras</strong> de juguete con medias, arena y piolín (¡usalas solo afuera y con cuidado!).",
     "<strong>Cuadro comparativo:</strong> tehuelches / selk'nam / yámanas / qom: región, alimento, vivienda, herramientas.",
     "Investigá sobre <strong>Allen Gardiner</strong>, un misionero que fue a Tierra del Fuego a llevar el evangelio a los yámanas."],
    ["¿Cómo conseguían su alimento los pueblos cazadores y recolectores?", "¿Qué eran las boleadoras? ¿Qué pueblo las usaba?", "¿Cómo vivían los yámanas?"],
    ["41ZD4R7dZNI", "R9xEr6B0Y0g"],
    bib("Romanos 10:14-15", "¿Cómo oirán?", ["“¿Cómo, pues, invocarán a aquel en el cual no han creído? ¿Y cómo creerán en aquel de quien no han oído? ¿Y cómo oirán sin haber quien les predique?… ¡Cuán hermosos son los pies de los que anuncian la paz!” (Romanos 10:14-15).",
        "Misioneros como Allen Gardiner y Thomas Bridges dieron su vida para llevar el evangelio a los pueblos del sur. Bridges escribió un diccionario de la lengua yámana."], "Oren por los pueblos originarios de la Argentina y por los que traducen la Biblia a sus lenguas."))

S[27] = sem("Los pueblos agricultores", "Diaguitas y guaraníes; aldeas, cultivos, cerámica; Sarmiento",
    [("PS", 68, 69), ("YA", 270, 275), ("CS", 19, 20)],
    ["Otros pueblos eran <strong>agricultores</strong> y vivían en aldeas. En el noroeste, los <strong>diaguitas</strong> cultivaban maíz, papa y quinoa en terrazas, criaban llamas, hacían <strong>cerámica</strong> y tejidos, y construían casas de piedra. "
     "En el noreste, los <strong>guaraníes</strong> cultivaban mandioca, maíz y zapallo en claros de la selva y vivían en grandes casas comunales.",
     "Este mes, el <strong>11 de septiembre</strong>, recordamos a <strong>Domingo Faustino Sarmiento</strong>, que impulsó la educación en todo el país."],
    ["Agricultores: sedentarios, en aldeas.", "Diaguitas: terrazas, cerámica, llamas. Guaraníes: mandioca, selva.", "11 de septiembre: Día del Maestro, en memoria de Sarmiento."],
    ["Leé en <em>Yo amo aprender 4</em> las páginas sobre los guaraníes y resolvé las actividades.",
     CARP + "resolvé el «Espacio de Trabajo Integral 2 · Invención de la brújula» (págs. 19 y 20), y armá tu propia brújula con un imán, una aguja y un corcho en un plato con agua.",
     "Modelá en arcilla o masa una vasija con dibujos geométricos al estilo diaguita.",
     "Completá tu cuadro comparativo con los diaguitas y los guaraníes."],
    ["¿Qué diferencia había entre los pueblos cazadores y los agricultores?", "¿Cómo vivían los diaguitas? ¿Y los guaraníes?", "¿Quién fue Sarmiento?"],
    ["CGGxuRIBQK4", "CgthzTtvz_Y", "fCl9U0nJaWA"],
    bib("Salmo 65:9-11", "Dios riega la tierra", ["“Visitas la tierra, y la riegas; En gran manera la enriqueces; Con el río de Dios, lleno de aguas, Preparas el grano de ellos, cuando así la dispones… Tú coronas el año con tus bienes” (Salmo 65:9-11).",
        "Los pueblos agricultores dependían de la lluvia y del Sol. Detrás de cada cosecha está la mano de Dios."], "¿Qué alimento te gustaría agradecerle a Dios hoy?"))

S[28] = sem("Los pueblos originarios hoy", "Comunidades actuales; lenguas, derechos y cultura; la Quebrada de Humahuaca",
    [("PS", 70, 73), ("CS", 13, 14)],
    ["Hoy viven en la Argentina muchas <strong>comunidades de pueblos originarios</strong>: mapuches, qom, wichís, guaraníes, kollas, diaguitas, tehuelches y otros. Algunas viven en el campo y otras en las ciudades.",
     "La Constitución reconoce sus <strong>derechos</strong>: a su identidad, a una educación bilingüe y a las tierras que ocupan. En la <strong>Quebrada de Humahuaca</strong>, en Jujuy, declarada Patrimonio de la Humanidad, se conservan caminos, pucarás (fortalezas) y costumbres andinas. "
     "En muchas comunidades hay iglesias cristianas y la Biblia ya está traducida a sus lenguas, como el qom y el wichí."],
    ["Muchas comunidades originarias viven hoy en el país.", "Derechos: identidad, educación bilingüe, tierras.", "Quebrada de Humahuaca: Patrimonio de la Humanidad."],
    ["Leé el caso de la Quebrada de Humahuaca y resolvé el «Repasando…» del capítulo 7 (pág. 73).",
     "<strong>Collage:</strong> armá una lámina con tejidos, cerámicas, instrumentos y comidas de los pueblos originarios de hoy.",
     "Escuchá con un adulto un fragmento de la Biblia leído en una lengua originaria y conversá sobre el trabajo de los traductores.",
     "<strong>Lección oral:</strong> presentá un pueblo originario de hoy: dónde vive, su lengua y una costumbre."],
    ["Nombrá cinco pueblos originarios que viven hoy en la Argentina.", "¿Qué derechos les reconoce la Constitución?", "¿Por qué la Quebrada de Humahuaca es Patrimonio de la Humanidad?"],
    ["9EFQq-qSDZk", "LnktiwB4Ff0"],
    bib("Apocalipsis 7:9-10", "De todas las lenguas", ["Juan vio en el cielo “una gran multitud, la cual nadie podía contar, de todas naciones y tribus y pueblos y lenguas, que estaban delante del trono y en la presencia del Cordero” (Apocalipsis 7:9).",
        "En esa multitud habrá qom, wichís, mapuches, guaraníes… ¡y argentinos de todas las provincias!"], "¿Por qué es importante que cada pueblo tenga la Biblia en su propia lengua?"))

# ------------------------------------------------------------------ Unidad 5 · Conquista y colonia (caps. 8 y 9)
S[29] = sem("Los europeos y los océanos", "Los viajes de exploración; la brújula y las carabelas; Colón y el 12 de octubre",
    [("PS", 74, 77)],
    ["En el siglo XV, los europeos buscaban nuevas rutas por el mar para llegar a Asia y comprar especias. Gracias a la <strong>brújula</strong>, el <strong>astrolabio</strong> y las <strong>carabelas</strong> (barcos livianos y rápidos), se animaron a navegar océanos desconocidos.",
     "<strong>Cristóbal Colón</strong>, con el apoyo de los reyes de España, cruzó el océano Atlántico con tres carabelas —la Niña, la Pinta y la Santa María— y el <strong>12 de octubre de 1492</strong> llegó a una isla de América. "
     "Hoy esa fecha se recuerda como el <strong>Día del Respeto a la Diversidad Cultural</strong>: fue el encuentro de dos mundos, con consecuencias buenas y muy dolorosas."],
    ["Siglo XV: búsqueda de nuevas rutas a Asia.", "Brújula, astrolabio y carabelas.", "12 de octubre de 1492: Colón llega a América."],
    ["Trazá en un planisferio el primer viaje de Colón, desde Palos (España) hasta la isla de Guanahaní.",
     "<strong>Diario de a bordo:</strong> imaginá que sos un marinero de Colón y escribí tres días del viaje.",
     "Armá con papel un barco y escribí en sus velas los instrumentos de navegación.",
     "<strong>Línea del tiempo:</strong> sumale 1492."],
    ["¿Por qué los europeos buscaban nuevas rutas?", "¿Qué instrumentos los ayudaron a navegar?", "¿Qué pasó el 12 de octubre de 1492?"],
    ["VMju6kZ_gDE", "H4Slksy13gY"],
    bib("Salmo 107:23-30", "Los que descienden al mar", ["“Los que descienden al mar en naves, Y hacen negocio en las muchas aguas, Ellos han visto las obras de Jehová, Y sus maravillas en las profundidades” (Salmo 107:23-24).",
        "“Cambia la tempestad en sosiego, Y se apaciguan sus ondas… Y así los guía al puerto que deseaban” (Salmo 107:29-30)."], "¿Qué miedos habrán tenido los marineros? ¿Cómo nos ayuda Dios cuando tenemos miedo?"))

S[30] = sem("La conquista de América", "La conquista de los aztecas y los incas; la exploración del Río de la Plata; las primeras ciudades",
    [("PS", 78, 83), ("YA", 286, 299)],
    ["Después de Colón llegaron los <strong>conquistadores</strong> españoles. Hernán Cortés conquistó a los <strong>aztecas</strong> (1521) y Francisco Pizarro a los <strong>incas</strong> (1533). Tenían caballos, armas de fuego y armaduras, y se aliaron con pueblos enemigos de esos imperios. "
     "Además, las <strong>enfermedades</strong> traídas de Europa, como la viruela, causaron la muerte de muchísimos indígenas.",
     "En el actual territorio argentino, Juan Díaz de Solís llegó al Río de la Plata (1516) y los españoles <strong>fundaron ciudades</strong>: Santiago del Estero (1553), Córdoba, Santa Fe y Buenos Aires (fundada por Pedro de Mendoza en 1536 y otra vez por Juan de Garay en 1580). "
     "Con los conquistadores vinieron también sacerdotes y frailes; algunos, como <strong>Bartolomé de las Casas</strong>, defendieron a los indígenas de los abusos."],
    ["Cortés conquistó a los aztecas; Pizarro, a los incas.", "Armas, caballos, alianzas y enfermedades.", "Fundación de ciudades: Santiago del Estero, Córdoba, Buenos Aires."],
    ["Leé en <em>Yo amo aprender 4</em> las páginas sobre la conquista y resolvé las actividades.",
     "<strong>Cuadro comparativo:</strong> conquistadores / pueblos originarios: armas, transporte, creencias, qué ganaron y qué perdieron.",
     "Ubicá en un mapa las primeras ciudades fundadas en el actual territorio argentino y escribí su año.",
     "Investigá quién fue Bartolomé de las Casas y escribí por qué defendía a los indígenas."],
    ["¿Por qué los españoles pudieron conquistar los grandes imperios?", "¿Quiénes fundaron Buenos Aires y cuándo?", "¿Qué hizo Bartolomé de las Casas?"],
    ["Sb2BY0Ih42Y", "5ghishTvyoI", "SIQ9doSlV1U"],
    bib("Miqueas 6:8 · Mateo 7:12", "Hacer justicia", ["“Oh hombre, él te ha declarado lo que es bueno, y qué pide Jehová de ti: solamente hacer justicia, y amar misericordia, y humillarte ante tu Dios” (Miqueas 6:8).",
        "Muchos conquistadores decían ser cristianos, pero no obedecían a Cristo, que enseñó: “Todas las cosas que queráis que los hombres hagan con vosotros, así también haced vosotros con ellos” (Mateo 7:12)."], "¿Se puede llevar el mensaje de Jesús por la fuerza? ¿Cómo lo hacía Jesús?"))

S[31] = sem("El gobierno colonial y la plata de Potosí", "El virreinato; el Cabildo; el comercio y el monopolio; la minería y el trabajo indígena",
    [("PS", 84, 89), ("YA", 300, 305), ("CS", 23, 24)],
    ["España organizó sus territorios americanos en <strong>virreinatos</strong>, gobernados por un <strong>virrey</strong> en nombre del rey. Al principio, nuestro territorio pertenecía al Virreinato del Perú; en 1776 se creó el <strong>Virreinato del Río de la Plata</strong>, con capital en Buenos Aires. "
     "En cada ciudad, el <strong>Cabildo</strong> se ocupaba del gobierno local.",
     "España tenía el <strong>monopolio</strong> del comercio: las colonias solo podían comerciar con ella. La gran riqueza era la <strong>plata del Cerro Rico de Potosí</strong> (en la actual Bolivia), "
     "que se sacaba con el trabajo forzado de los indígenas en la <strong>mita</strong>, en condiciones muy duras."],
    ["Virreinatos y virreyes; el Cabildo en cada ciudad.", "Monopolio comercial con España.", "La plata de Potosí y el trabajo forzado de la mita."],
    ["Leé en <em>Yo amo aprender 4</em> las páginas sobre la colonia.",
     CARP + "resolvé el «Proyecto de Alfabetización Financiera · La importancia de la plata de Potosí» (págs. 23 y 24).",
     "<strong>Organigrama:</strong> dibujá la organización del gobierno colonial: rey, Consejo de Indias, virrey, gobernadores, Cabildo.",
     "<strong>Lección oral:</strong> explicá qué era la mita y por qué era injusta."],
    ["¿Qué era un virreinato? ¿Cuándo se creó el del Río de la Plata?", "¿Qué hacía el Cabildo?", "¿Qué era la mita?"],
    ["osoeAOW9vAs", "3Z-QYQ_ygpE", "fJg6cvxSKMI"],
    bib("Mateo 6:19-21 · Santiago 5:4", "Tesoros en el cielo", ["“No os hagáis tesoros en la tierra, donde la polilla y el orín corrompen… sino haceos tesoros en el cielo… Porque donde esté vuestro tesoro, allí estará también vuestro corazón” (Mateo 6:19-21).",
        "“He aquí, clama el jornal de los obreros que han cosechado vuestras tierras, el cual por engaño no les ha sido pagado por vosotros; y los clamores de los que habían segado han entrado en los oídos del Señor” (Santiago 5:4)."], "¿Qué dice la Biblia sobre los que se enriquecen con el trabajo injusto de otros?"))

S[32] = sem("La sociedad colonial", "Grupos sociales; la vida cotidiana en la colonia; las mujeres; repaso del año",
    [("PS", 90, 95), ("YA", 306, 311), ("CS", 15, 16)],
    ["La <strong>sociedad colonial</strong> estaba dividida en grupos: arriba, los <strong>españoles</strong> nacidos en España; después, los <strong>criollos</strong> (hijos de españoles nacidos en América); "
     "luego, los <strong>mestizos</strong> y otras mezclas; y abajo, los <strong>indígenas</strong> y los <strong>africanos esclavizados</strong>, traídos a la fuerza y vendidos como mercadería.",
     "En la vida cotidiana se iba a misa, se hacían tertulias, se vendía en la plaza y se iluminaba con velas. Las <strong>mujeres</strong> trabajaban en las casas, los comercios y los oficios. "
     "Aunque la sociedad colonial ponía a unos por encima de otros, el evangelio enseña que ante Dios todos valemos lo mismo."],
    ["Españoles, criollos, mestizos, indígenas y africanos esclavizados.", "Vida cotidiana: misa, tertulias, plaza, velas.", "Ante Dios, todos tenemos el mismo valor."],
    ["Leé en <em>Yo amo aprender 4</em> las páginas sobre la vida en la colonia y resolvé el «Repasando…» del capítulo 9 en el libro (pág. 95).",
     "<strong>Pirámide social:</strong> dibujala con los grupos de la sociedad colonial y escribí qué hacía cada uno.",
     "<strong>Trabajo práctico final:</strong> armá un museo en casa de todo el año: maqueta del relieve, mapas, quipu, vasija, línea del tiempo… e invitá a la familia a recorrerlo mientras explicás cada objeto.",
     "Completá tu línea del tiempo con todas las fechas del año."],
    ["Nombrá los grupos de la sociedad colonial y explicá uno.", "¿Cómo era la vida cotidiana en la colonia?", "¿Qué enseña el evangelio sobre el valor de las personas?"],
    ["bZdP19gt9HQ", "zSRjToF864c"],
    bib("Gálatas 3:28 · Filemón 15-16", "Todos uno en Cristo", ["“Ya no hay judío ni griego; no hay esclavo ni libre; no hay varón ni mujer; porque todos vosotros sois uno en Cristo Jesús” (Gálatas 3:28).",
        "Pablo le pidió a Filemón que recibiera a Onésimo, un esclavo que había huido, “no ya como esclavo, sino como más que esclavo, como hermano amado” (Filemón 16)."], "¿Cómo cambia el evangelio la forma de mirar a las personas que la sociedad pone «abajo»?"))

IMAGENES = {
    3: ("Casa Rosada, Buenos Aires, Argentina.jpg", "La Casa Rosada", "La <strong>Casa Rosada</strong>, en Buenos Aires: allí trabaja el presidente, que ejerce el Poder Ejecutivo."),
    5: ("Aconcagua 13.JPG", "El cerro Aconcagua", "El <strong>Aconcagua</strong>, en Mendoza: con 6.961 metros es la montaña más alta de América."),
    6: ("Cataratas027.jpg", "Las Cataratas del Iguazú", "Las <strong>Cataratas del Iguazú</strong>, en Misiones: el río Iguazú cae en cientos de saltos antes de unirse al Paraná."),
    14: ("Plantas de Soja en R8.jpg", "Un campo de soja", "Un campo de <strong>soja</strong>: una de las principales oleaginosas que se cultivan en la llanura pampeana."),
    22: ("Chichen Itza 3.jpg", "La pirámide de Chichén Itzá", "La gran pirámide de <strong>Chichén Itzá</strong>, construida por los mayas en el actual México."),
    24: ("80 - Machu Picchu - Juin 2009 - edit.jpg", "Machu Picchu", "<strong>Machu Picchu</strong>, ciudad de piedra construida por los incas en lo alto de los Andes, en el actual Perú."),
    28: ("AR378-Quebrada de Humahuaca.jpg", "La Quebrada de Humahuaca", "La <strong>Quebrada de Humahuaca</strong>, en Jujuy, con sus cerros de colores. Es Patrimonio de la Humanidad."),
    31: ("Cerro Rico over Potosí, Bolivia.jpg", "El Cerro Rico de Potosí", "El <strong>Cerro Rico de Potosí</strong>: de sus minas salió la plata que enriqueció a España en la época colonial."),
    32: ("Cabildo of Buenos Aires - tower.jpg", "El Cabildo de Buenos Aires", "El <strong>Cabildo de Buenos Aires</strong>: allí funcionaba el gobierno de la ciudad en la época colonial."),
}
SEMANAS = S
for _n, _img in IMAGENES.items():
    S[_n]["imagen"] = _img

EVALUACIONES = {
    4: dict(tipo="mensual", n=1, titulo="Evaluación mensual 1", semanas=(1, 4),
        consignas=["<strong>Orientación:</strong> dibujá una rosa de los vientos. ¿Por dónde sale el Sol?",
                   "<strong>Mapa:</strong> en un mapa de la Argentina, marcá los países limítrofes, el océano Atlántico, las islas Malvinas y tu provincia con su capital.",
                   "<strong>Bicontinental:</strong> explicá por qué la Argentina es un país bicontinental.",
                   "<strong>Gobierno:</strong> completá el cuadro de los tres poderes: quién lo ejerce y qué hace.",
                   "<strong>Niveles de gobierno:</strong> uní: presidente · gobernador · intendente → municipio · provincia · nación.",
                   "<strong>Mirada bíblica:</strong> ¿qué dice 1 Timoteo 2:1-2 que debemos hacer por los gobernantes?"],
        claves=["N, S, E, O; el Sol sale por el este.", "Chile, Bolivia, Paraguay, Brasil, Uruguay; el Atlántico al este.", "Porque tiene territorio en América del Sur y en la Antártida.",
                "Legislativo: Congreso, hace las leyes · Ejecutivo: presidente, gobierna · Judicial: jueces, juzgan.", "Presidente → nación · gobernador → provincia · intendente → municipio.",
                "Orar por ellos, para que vivamos en paz."]),
    8: dict(tipo="mensual", n=2, titulo="Evaluación mensual 2", semanas=(5, 8),
        consignas=["<strong>Relieve:</strong> nombrá y ubicá en el mapa las montañas, las mesetas y las llanuras de la Argentina.",
                   "<strong>Clima:</strong> ¿qué diferencia hay entre el tiempo y el clima? Nombrá dos climas argentinos con un lugar de ejemplo.",
                   "<strong>Ríos:</strong> ¿qué ríos forman la cuenca del Plata?",
                   "<strong>Biomas:</strong> completá un cuadro con tres biomas: ubicación, vegetación y un animal.",
                   "<strong>Ambiente sano:</strong> ¿qué dice el artículo 41 de la Constitución?",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación de Ciencias Sociales · Primer bimestre» (págs. 9 y 10).",
                   "<strong>Mirada bíblica:</strong> ¿para qué puso Dios al hombre en el huerto de Edén? (Génesis 2:15)."],
        claves=["Andes al oeste; mesetas en la Patagonia; llanuras pampeana y chaqueña.", "El clima se repite durante años; el tiempo cambia día a día · por ejemplo, cálido (Misiones), frío (Tierra del Fuego).",
                "Paraná, Uruguay y Paraguay.", "Por ejemplo: selva misionera, yaguareté · estepa patagónica, guanaco · puna, vicuña.", "Que todos tenemos derecho a un ambiente sano y el deber de cuidarlo.",
                "Se corrige con los capítulos 1 y 2 del libro de Polimanual.", "Para que lo labrara y lo guardase."]),
    12: dict(tipo="trimestral", n=3, titulo="Integradora del 1.er trimestre", semanas=(1, 12),
        consignas=["<strong>Mapa integrador:</strong> en un mapa de la Argentina marcá: los países limítrofes, tu provincia, la cordillera de los Andes, el río Paraná, dos biomas y dos parques nacionales.",
                   "<strong>Gobierno:</strong> explicá qué significa que la Argentina sea una república representativa y federal.",
                   "<strong>Recursos:</strong> clasificá en renovables, no renovables y perpetuos: petróleo, bosque, viento, peces, oro, Sol.",
                   "<strong>Ambientes:</strong> escribí un ejemplo de ambiente poco transformado y uno muy transformado, con sus elementos naturales y construidos.",
                   "<strong>Problemas ambientales:</strong> elegí uno y escribí su causa, su consecuencia y una solución.",
                   "<strong>Efemérides:</strong> ¿qué pasó el 25 de mayo de 1810?",
                   "<strong>Lección oral:</strong> presentá el folleto de tu parque nacional.",
                   "<strong>Mirada bíblica:</strong> ¿qué nos enseña el Salmo 24:1 sobre la tierra?"],
        claves=["Se valora la ubicación correcta y las referencias.", "Representativa: el pueblo elige representantes · republicana: tres poderes · federal: cada provincia tiene su gobierno.",
                "Renovables: bosque, peces · no renovables: petróleo, oro · perpetuos: viento, Sol.", "Por ejemplo: la puna (montañas, vicuñas) / la ciudad (edificios, calles).",
                "Por ejemplo: contaminación del río por fábricas → peces muertos → controles y plantas de tratamiento.", "Se formó la Primera Junta, el primer gobierno patrio.",
                "Se valora el orden y la claridad.", "Que la tierra es de Dios y nosotros la cuidamos."]),
    16: dict(tipo="mensual", n=4, titulo="Evaluación mensual 4", semanas=(13, 16),
        consignas=["<strong>Actividades:</strong> clasificá en primarias, secundarias y terciarias: ordeñar, fabricar queso, venderlo en el almacén, pescar, transportar.",
                   "<strong>Región pampeana:</strong> ¿por qué es tan buena para la agricultura? Nombrá dos cereales y dos oleaginosas.",
                   "<strong>Economías regionales:</strong> uní: Mendoza · Misiones · Tucumán · Río Negro → yerba mate · manzanas · vid · caña de azúcar.",
                   "<strong>Circuito productivo:</strong> dibujá el camino de la leche desde el tambo hasta tu mesa.",
                   "<strong>Campo y ciudad:</strong> escribí dos ventajas y dos desventajas de vivir en el campo.",
                   "<strong>Mirada bíblica:</strong> ¿qué mandó Dios dejar en el campo para los pobres (Levítico 19:9-10)?"],
        claves=["Primarias: ordeñar, pescar · secundaria: fabricar queso · terciarias: venderlo, transportar.", "Suelos fértiles, clima templado y lluvias · trigo, maíz · soja, girasol.",
                "Mendoza → vid · Misiones → yerba mate · Tucumán → caña de azúcar · Río Negro → manzanas.", "Tambo → usina láctea → camión → comercio → casa.",
                "Por ejemplo: aire puro, tranquilidad / distancias largas, menos servicios.", "Las espigas de los rincones y lo que quedaba después de la cosecha."]),
    20: dict(tipo="mensual", n=5, titulo="Evaluación mensual 5", semanas=(17, 20),
        consignas=["<strong>Ciudades:</strong> ¿qué es un espacio urbano? ¿Qué es una aglomeración? Da un ejemplo.",
                   "<strong>Usos del suelo:</strong> dibujá el plano de una ciudad pequeña con zonas residenciales, comerciales, industriales y verdes.",
                   "<strong>Servicios:</strong> nombrá cinco servicios urbanos.",
                   "<strong>Problemas urbanos:</strong> completá un cuadro con dos problemas: causa y solución.",
                   "<strong>Efemérides:</strong> ¿qué pasó el 9 de julio de 1816? ¿Dónde?",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación de Ciencias Sociales · Segundo bimestre» (págs. 11 y 12).",
                   "<strong>Mirada bíblica:</strong> ¿qué les pidió Dios a los israelitas sobre la ciudad donde vivían (Jeremías 29:7)?"],
        claves=["Zona con mucha población y construcciones juntas · varias ciudades unidas, como el Gran Buenos Aires.", "Se valoran las referencias.",
                "Agua, cloacas, luz, gas, transporte, recolección de residuos (cinco).", "Por ejemplo: tránsito → muchos autos → transporte público.",
                "Se declaró la independencia en el Congreso de Tucumán.", "Se corrige con los capítulos 3, 4 y 5 del libro de Polimanual.", "Que procuraran su paz y oraran por ella."]),
    24: dict(tipo="trimestral", n=6, titulo="Integradora del 2.º trimestre", semanas=(13, 24),
        consignas=["<strong>Campo y ciudad:</strong> armá un cuadro comparativo entre espacios rurales y urbanos: población, viviendas, actividades, servicios, problemas.",
                   "<strong>Circuito productivo:</strong> elegí un producto regional y explicá su circuito.",
                   "<strong>Primeros americanos:</strong> explicá la diferencia entre nómades y sedentarios.",
                   "<strong>Grandes civilizaciones:</strong> completá el cuadro comparativo de mayas, aztecas e incas: ubicación, capital, gobierno, cultivos, aportes.",
                   "<strong>Mapa:</strong> ubicá en un mapa de América los territorios maya, azteca e inca.",
                   "<strong>Vocabulario:</strong> explicá qué eran las chinampas, los quipus y el tributo.",
                   "<strong>Efemérides:</strong> ¿a quién recordamos el 17 de agosto? ¿Qué hizo?",
                   "<strong>Lección oral:</strong> presentá tu quipu o tu chinampa.",
                   "<strong>Mirada bíblica:</strong> ¿qué anunció Pablo sobre «el Dios no conocido» (Hechos 17:24-25)?"],
        claves=["Rural: poca población, viviendas dispersas, actividades primarias · urbano: mucha población, construcciones juntas, industria y servicios.",
                "Por ejemplo: uva → bodega → vino o jugo → comercio.", "Nómades: se trasladaban, cazaban y recolectaban · sedentarios: vivían en un lugar y cultivaban.",
                "Mayas: sur de México y Centroamérica, ciudades-Estado, calendario y cero · aztecas: Tenochtitlan, tlatoani, chinampas · incas: Cusco, el Inca, caminos y terrazas.",
                "Se valora la ubicación correcta.", "Huertas sobre el lago · cuerdas con nudos para registrar datos · pago obligatorio de los pueblos sometidos.",
                "Al general José de San Martín, que cruzó los Andes para liberar Chile y Perú.", "Se valora la explicación.", "Que Dios hizo el mundo, no necesita nada y da vida a todos."]),
    28: dict(tipo="mensual", n=7, titulo="Evaluación mensual 7", semanas=(25, 28),
        consignas=["<strong>Megafauna:</strong> nombrá dos animales de la megafauna y describí uno.",
                   "<strong>Pueblos originarios:</strong> completá un cuadro con tehuelches, yámanas, diaguitas y guaraníes: región, alimento y vivienda.",
                   "<strong>Cazadores y agricultores:</strong> ¿por qué los pueblos agricultores vivían en aldeas?",
                   "<strong>Hoy:</strong> nombrá tres pueblos originarios que viven hoy en la Argentina y un derecho que les reconoce la Constitución.",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación de Ciencias Sociales · Tercer bimestre» (págs. 13 y 14).",
                   "<strong>Mirada bíblica:</strong> ¿qué vio Juan en Apocalipsis 7:9?"],
        claves=["Gliptodonte, megaterio · por ejemplo, el gliptodonte: un armadillo gigante con caparazón.",
                "Tehuelches: Patagonia, guanaco, toldos · yámanas: Tierra del Fuego, pesca, chozas y canoas · diaguitas: noroeste, maíz y llamas, casas de piedra · guaraníes: noreste, mandioca, casas comunales.",
                "Porque tenían que cuidar sus cultivos y esperar la cosecha.", "Por ejemplo: mapuches, qom, wichís · identidad, educación bilingüe o tierras.",
                "Se corrige con los capítulos 6 y 7 del libro de Polimanual.", "Una multitud de todas las naciones, tribus, pueblos y lenguas adorando a Dios."]),
    32: dict(tipo="anual", n=8, titulo="Integradora anual", semanas=(1, 32),
        consignas=["<strong>Línea del tiempo:</strong> ubicá en orden: llegada de Colón (1492), fundación de Buenos Aires por Garay (1580), Virreinato del Río de la Plata (1776), Revolución de Mayo (1810), Independencia (1816), Constitución (1853).",
                   "<strong>Mapa:</strong> en un mapa de la Argentina marcá tu provincia, la región pampeana, un bioma, un parque nacional, la Quebrada de Humahuaca y Buenos Aires.",
                   "<strong>Conquista:</strong> explicá por qué los españoles pudieron conquistar a los aztecas y a los incas.",
                   "<strong>Colonia:</strong> dibujá la pirámide de la sociedad colonial y explicá qué era la mita.",
                   "<strong>Gobierno colonial:</strong> ¿qué era un virreinato? ¿Qué hacía el Cabildo?",
                   "<strong>Cuadro final:</strong> compará cómo era la vida antes de la conquista y en la colonia: gobierno, trabajo, ciudades, creencias.",
                   "📒 <strong>Carpeta de Polimanual:</strong> resolvé la «Evaluación de Ciencias Sociales · Cuarto bimestre» (págs. 15 y 16).",
                   "<strong>Lección oral final:</strong> guiá a tu familia por el museo del año y explicá tres objetos.",
                   "<strong>Mirada bíblica:</strong> ¿qué enseña Gálatas 3:28 sobre las personas de distintos grupos?"],
        claves=["1492 → 1580 → 1776 → 1810 → 1816 → 1853.", "Se valora la ubicación correcta y las referencias.",
                "Por sus armas, caballos y armaduras, las alianzas con pueblos enemigos y las enfermedades.",
                "Españoles, criollos, mestizos, indígenas y africanos esclavizados · trabajo forzado de los indígenas en las minas.",
                "Un territorio gobernado por un virrey en nombre del rey · el gobierno de cada ciudad.",
                "Se valora que compare al menos tres aspectos.", "Se corrige con los capítulos 8 y 9 del libro de Polimanual.", "Se valora la claridad y el orden.",
                "Que en Cristo todos somos uno: nadie vale más que otro."]),
}
