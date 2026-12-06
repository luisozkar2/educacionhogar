"""Ciencias Sociales · 5.º grado · 32 semanas (datos para generar.py).

Libros: PS = Polimanual Miniaturas 5 · Ciencias Sociales, libro de estudio (PDF = impresa + 2), 10 capítulos:
1 Territorio 6-13 · 2 Organización política 14-21 · 3 Condiciones naturales 22-29 · 4 Ambientes y recursos 30-37 ·
5 Ambientes rurales 38-47 · 6 Ciudades 48-57 · 7 Tiempos de transformaciones 58-67 · 8 Revolución de independencia 68-77 ·
9 Autonomías provinciales 78-85 · 10 Confederación rosista 86-95 ·
CS = Polimanual Miniaturas 5 · Carpeta de actividades de Ciencias Sociales (PDF = +2): Mapa 1 político 3-4 · Mapa 2 físico 5-6 ·
Mapa 3 economías regionales hacia 1820 7-8 · Evaluaciones de bloque EB1 9-10 (caps. 1-3), EB2 11-12 (4-6), EB3 13-14 (7-8),
EB4 15-16 (9-10) · Trabajos interdisciplinarios: Mar Argentino 17-18 y Revolución Industrial 19-20 · Finanzas 23-24.
No se usa el proyecto «PAIDEIA» (págs. 21-22) ·
YA = Yo amo aprender 5 (PDF = +3), páginas de Sociales 212-284, como complemento.
Citas bíblicas: Reina-Valera 1960.
"""

MATERIA = dict(
    clave="sociales", archivo="sociales.html", nombre="Ciencias Sociales", icono="🌎",
    titulo="Ciencias Sociales 5", hero_h1="Nuestra tierra, nuestra historia",
    hero_p="El territorio y la organización política de la Argentina, sus ambientes y recursos, el campo y la ciudad, y la historia desde el Virreinato hasta la época de Rosas: un año para conocer el país que Dios nos dio y aprender del pasado.",
    deco="🌎🗺️🏛️",
    paleta=[("#9775fa", "#f3f0ff"), ("#40c057", "#ebfbee"), ("#ff922b", "#fff4e6"), ("#4dabf7", "#e7f5ff"), ("#ff6b6b", "#ffe3e3")],
    intro_texto=[
        "Este año vamos a recorrer la Argentina: dónde está en el mundo, cómo se formó su territorio, cómo se gobierna, cómo son su relieve, sus ríos, sus climas y sus ambientes, "
        "qué se produce en el campo y cómo se vive en las ciudades. Después vamos a viajar al pasado: el Virreinato del Río de la Plata, la Revolución de Mayo, "
        "las guerras de la independencia, las autonomías provinciales y la época de Juan Manuel de Rosas.",
        "La Biblia dice que Dios «ha prefijado el orden de los tiempos, y los límites de su habitación» de los pueblos (Hechos 17:26). Él gobierna la historia, "
        "nos confió la tierra para cuidarla y nos manda orar por los que gobiernan. Conocer nuestro país es una manera de amarlo y de servir mejor a nuestro prójimo.",
    ],
    rutina=("<p>El año tiene <strong>32 semanas</strong>. En Ciencias Sociales conviene trabajar <strong>tres o cuatro veces por semana</strong> (40 a 60 minutos):</p>\n<ol>\n"
            "<li><strong>Primer día:</strong> leer «📖 Para leer» y las páginas del <strong>libro de estudio</strong>; mirar el video.</li>\n"
            "<li><strong>Segundo día:</strong> resolver las páginas de la <strong>carpeta de actividades de Polimanual</strong> (mapas y evaluaciones) y de <em>Yo amo aprender 5</em>.</li>\n"
            "<li><strong>Tercer día:</strong> hacer las «✏️ Actividades»: mapas, líneas de tiempo, cuadros comparativos, entrevistas, collages y trabajos prácticos.</li>\n"
            "<li><strong>Cuarto día:</strong> responder «📝 Para escribir en la carpeta», dar la <strong>lección oral</strong> y conversar la «🕊️ Mirada bíblica».</li>\n</ol>\n"
            "<p>Tené a mano un <strong>atlas o mapas de la Argentina</strong> (político y físico), lápices de colores y una <strong>Biblia</strong>. "
            "El libro sigue el orden geografía → historia; para las <strong>fechas patrias</strong> podés adelantar la lectura de la semana que corresponde: "
            "25 de Mayo → semana 25 · 20 de Junio, Día de la Bandera → semana 26 · 9 de Julio → semana 27 · 17 de Agosto, San Martín → semana 27.</p>"),
    anteojos=["La tierra como regalo de Dios, que fijó los tiempos y los límites de los pueblos",
              "El egoísmo, la injusticia, la ambición de poder y el maltrato de la creación",
              "Jesús, el Rey justo, que vino a servir y a reconciliar a los enemigos",
              "Cuidar la creación, honrar a las autoridades, orar por ellas y trabajar por el bien común"],
    unidades=[
        dict(id="u1", titulo="La Argentina: territorio y gobierno", corto="Territorio y gobierno",
             resumen="La Argentina en el mundo; la formación del territorio y sus límites; el Mar Argentino; el Estado, la Constitución, los niveles de gobierno y la democracia.",
             versiculo=("De una sangre ha hecho todo el linaje de los hombres […]; y les ha prefijado el orden de los tiempos, y los límites de su habitación", "Hechos 17:26"),
             semanas=list(range(1, 8))),
        dict(id="u2", titulo="La naturaleza y los ambientes", corto="Naturaleza y ambientes",
             resumen="Relieve, ríos, climas y ecorregiones de la Argentina; las áreas protegidas; la construcción de los ambientes, los recursos naturales y los problemas ambientales.",
             versiculo=("De Jehová es la tierra y su plenitud; El mundo, y los que en él habitan", "Salmo 24:1"),
             semanas=list(range(8, 15))),
        dict(id="u3", titulo="El campo y la ciudad", corto="Campo y ciudad",
             resumen="Actividades primarias, agropecuarias y circuitos productivos; pesca, minería, forestación e hidrocarburos; los espacios urbanos, la calidad de vida y las actividades secundarias y terciarias.",
             versiculo=("Procurad la paz de la ciudad […] y rogad por ella a Jehová; porque en su paz tendréis vosotros paz", "Jeremías 29:7"),
             semanas=list(range(15, 22))),
        dict(id="u4", titulo="De colonia a nación", corto="Historia 1776-1852",
             resumen="Las reformas borbónicas y el Virreinato; las revoluciones en el mundo; las invasiones inglesas; la Revolución de Mayo, la guerra y la independencia; las autonomías provinciales y la Confederación rosista.",
             versiculo=("Él muda los tiempos y las edades; quita reyes, y pone reyes", "Daniel 2:21"),
             semanas=list(range(22, 33))),
    ],
)

from grado import descargas_area  # noqa: E402  (grado.py está en la misma carpeta)
MATERIA["descargas"] = descargas_area("sociales")
MATERIA["descargas_texto"] = "Los libros que usamos en Ciencias Sociales este año: el libro de estudio y la carpeta de actividades de Polimanual Miniaturas 5, y los complementos."

S = {}


def sem(titulo, tema, libro, leer, recordar, actividades, carpeta, videos, biblia):
    return dict(titulo=titulo, tema=tema, libro=libro, leer=leer, recordar=recordar, actividades=actividades,
                carpeta=carpeta, videos=videos, biblia=biblia)


def bib(ref, titulo, texto, conversar):
    return dict(ref=ref, titulo=titulo, texto=texto, conversar=conversar)


CARP = "📒 <strong>Carpeta de actividades de Polimanual:</strong> "

# ------------------------------------------------------------------ Unidad 1 · La Argentina: territorio y gobierno
# Capítulo 1 · El territorio argentino (PS 6-13)
S[1] = sem("La Argentina en el mundo", "Ubicación de la Argentina en el planeta y en América; el mapa político",
    [("PS", 6, 7), ("CS", 3, 4), ("YA", 275, 277)],
    ["La República Argentina está en el <strong>hemisferio sur</strong> y en el <strong>hemisferio occidental</strong>, en el extremo sur de <strong>América del Sur</strong>. "
     "Limita con Chile, Bolivia, Paraguay, Brasil y Uruguay, y tiene una larga costa sobre el <strong>océano Atlántico</strong>. Es el octavo país más grande del mundo.",
     "El territorio argentino es <strong>bicontinental</strong>: tiene una parte en el continente americano, las islas del Atlántico Sur (entre ellas, las <strong>Islas Malvinas</strong>) "
     "y un sector reclamado en la <strong>Antártida</strong>. Está formado por 23 provincias y la Ciudad Autónoma de Buenos Aires, la capital del país."],
    ["Hemisferios sur y occidental · América del Sur.", "Limítrofes: Chile, Bolivia, Paraguay, Brasil y Uruguay.", "Territorio bicontinental: americano, insular y antártico."],
    [CARP + "resolvé el «Mapa 1 · Mapa político de la Argentina» (págs. 3 y 4).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades del mapa político (págs. 275 a 277).",
     "<strong>Mapa del mundo:</strong> en un planisferio, pintá la Argentina, marcá el ecuador y el meridiano de Greenwich, y escribí en qué hemisferios está.",
     "<strong>Entrevista:</strong> preguntá a un familiar en qué provincias vivió o qué provincias conoce. Ubicalas en el mapa y anotá un recuerdo de cada una."],
    ["¿En qué hemisferios y en qué continente está la Argentina?", "Nombrá los países limítrofes.", "¿Qué quiere decir que el territorio es bicontinental?"],
    ["lvr0NJaPE8I", "q9qy6zEsCIs"],
    bib("Hechos 17:24-27", "Dios fijó los límites de los pueblos", ["Pablo les dijo a los atenienses: “El Dios que hizo el mundo y todas las cosas que en él hay […] de una sangre ha hecho todo el linaje de los hombres, para que habiten sobre toda la faz de la tierra; "
        "y les ha prefijado el orden de los tiempos, y los límites de su habitación; para que busquen a Dios” (Hechos 17:24, 26-27).",
        "No nacimos en la Argentina por casualidad: Dios eligió el lugar y el tiempo de nuestra vida, para que lo busquemos."],
        "¿Para qué dice Pablo que Dios puso a cada pueblo en su lugar? ¿Cómo podemos buscarlo aquí, en nuestro país?"))

S[2] = sem("Cómo se formó el territorio y sus límites", "La historia del territorio argentino; los límites internacionales",
    [("PS", 8, 11)],
    ["El territorio argentino no siempre tuvo la forma que conocemos. Antes de la llegada de los españoles lo habitaban muchos <strong>pueblos originarios</strong>. "
     "Durante la colonia formó parte del <strong>Virreinato del Río de la Plata</strong>, que incluía también lo que hoy es Bolivia, Paraguay y Uruguay. "
     "Después de la independencia, el territorio se fue definiendo a lo largo del siglo XIX con guerras, tratados y la incorporación de la Patagonia y el Chaco.",
     "Los <strong>límites</strong> son líneas convencionales acordadas entre países, que separan sus territorios. Se marcan con hitos y muchas veces siguen elementos naturales, como ríos o las altas cumbres de una cordillera. "
     "La <strong>frontera</strong> es la franja de territorio a ambos lados del límite, donde la gente de los dos países se encuentra, comercia y convive."],
    ["Del Virreinato al país actual: un territorio que cambió.", "Límite: línea acordada · frontera: franja de encuentro.", "Los límites se definen por tratados y se marcan con hitos."],
    ["<strong>Línea de tiempo:</strong> armá una línea de tiempo con los grandes momentos de la formación del territorio que nombra el libro.",
     "<strong>Cuadro comparativo:</strong> límite y frontera: qué es, quién lo decide, cómo se ve en el paisaje, ejemplos.",
     "En un mapa, repasá con un color los límites que siguen ríos y con otro los que siguen montañas.",
     "<strong>Lección oral:</strong> contá a la familia cómo cambió el territorio desde el Virreinato hasta hoy."],
    ["¿Qué diferencia hay entre límite y frontera?", "Nombrá dos ríos que sirven de límite con países vecinos.", "¿Qué países actuales formaron parte del Virreinato del Río de la Plata?"],
    ["gKzA3GbHI78", "dIhLD5CJNX0"],
    bib("Deuteronomio 19:14", "No mover los mojones", ["La ley de Moisés decía: “En la heredad que poseas en la tierra que Jehová tu Dios te da, no reducirás los límites de la propiedad de tu prójimo, que fijaron los antiguos” (Deuteronomio 19:14).",
        "Respetar los límites, los de los países y los del vecino, es una forma de justicia y de amor al prójimo."],
        "¿Por qué es importante respetar los límites acordados, entre países y entre vecinos?"))

S[3] = sem("Límites con Chile y el Mar Argentino", "Caso: los límites con Chile y su resolución pacífica; trabajo interdisciplinario: el Mar Argentino",
    [("PS", 12, 13), ("CS", 17, 18)],
    ["Con <strong>Chile</strong> compartimos el límite más largo: más de 5.000 km a lo largo de la cordillera de los Andes. Durante muchos años hubo desacuerdos sobre por dónde pasaba. "
     "En 1902, el rey de Inglaterra dictó un <strong>laudo</strong> (un fallo arbitral) y, para celebrar la paz, se levantó el <strong>Cristo Redentor de los Andes</strong> en el paso de la cordillera. "
     "En 1978 los dos países estuvieron a punto de entrar en guerra por el canal de Beagle; la mediación del papa evitó el conflicto y en 1984 se firmó un tratado de paz.",
     "El <strong>Mar Argentino</strong> es la parte del océano Atlántico sobre la plataforma continental argentina. Es muy rico en peces y calamares, y en él hay islas como las Malvinas, las Georgias y las Sandwich del Sur."],
    ["Laudo de 1902 y Cristo Redentor de los Andes.", "Canal de Beagle: la paz por mediación (1984).", "Mar Argentino: plataforma continental, pesca e islas."],
    [CARP + "resolvé el trabajo interdisciplinario «El Mar Argentino» (págs. 17 y 18).",
     "Resolvé «Repasando, ando…» del capítulo 1 en el libro (pág. 13).",
     "<strong>Investigación:</strong> buscá una foto del Cristo Redentor de los Andes y averiguá qué dice la placa que tiene a sus pies. Pegala en la carpeta con un epígrafe.",
     "<strong>Mapa:</strong> dibujá el Mar Argentino con las islas Malvinas, Georgias del Sur y Sandwich del Sur."],
    ["¿Qué es un laudo? ¿Qué pasó en 1902?", "¿Cómo se evitó la guerra con Chile en 1978?", "¿Qué riquezas tiene el Mar Argentino?"],
    ["m2ksUavlpKQ", "RQt9hSmcrzs"],
    bib("Mateo 5:9", "Bienaventurados los pacificadores", ["Jesús dijo: “Bienaventurados los pacificadores, porque ellos serán llamados hijos de Dios” (Mateo 5:9).",
        "La estatua de Cristo en los Andes recuerda que dos países hermanos eligieron la paz en lugar de la guerra. Jesús es el Príncipe de paz (Isaías 9:6)."],
        "¿Cómo podés ser pacificador cuando hay una pelea en tu familia o con tus amigos?"))

# Capítulo 2 · La organización política (PS 14-21)
S[4] = sem("El Estado y la Constitución Nacional", "El Estado; la Constitución; el sistema representativo, republicano y federal; los tres poderes",
    [("PS", 14, 15), ("YA", 256, 258)],
    ["El <strong>Estado</strong> es la organización política de un país: tiene un territorio, una población y un gobierno, y su tarea es cuidar el bien común. "
     "Su ley más importante es la <strong>Constitución Nacional</strong>, sancionada en <strong>1853</strong>: dice cómo se organiza el gobierno y qué derechos y deberes tienen los habitantes.",
     "Según la Constitución, la Argentina adopta la forma de gobierno <strong>representativa</strong> (el pueblo gobierna por medio de representantes que elige), "
     "<strong>republicana</strong> (el poder se divide en tres: <strong>Legislativo</strong>, que hace las leyes; <strong>Ejecutivo</strong>, que las aplica; y <strong>Judicial</strong>, que juzga) y <strong>federal</strong> (las provincias conservan su propio gobierno)."],
    ["Estado: territorio, población y gobierno.", "Constitución Nacional (1853): la ley suprema.", "Representativa, republicana y federal · tres poderes."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de la Constitución (págs. 256 a 258).",
     "<strong>Cuadro comparativo de los tres poderes:</strong> quién lo ejerce · qué hace · dónde funciona.",
     "Leé con un adulto el Preámbulo de la Constitución. ¿A quién se invoca al final? Copiá esa frase.",
     "<strong>Collage:</strong> armá una lámina con imágenes de la Casa Rosada, el Congreso y el Palacio de Justicia, con epígrafes.",
     "Resolvé la evaluación mensual."],
    ["¿Qué es el Estado? ¿Qué elementos tiene?", "Explicá qué significa representativo, republicano y federal.", "¿Por qué es bueno que el poder esté dividido?"],
    ["Q_MBVnjAOIM", "d-wzTDP8I9o"],
    bib("Isaías 33:22", "Juez, legislador y rey", ["El profeta dice: “Porque Jehová es nuestro juez, Jehová es nuestro legislador, Jehová es nuestro Rey; él mismo nos salvará” (Isaías 33:22).",
        "Solo Dios reúne en sí mismo todo el poder sin abusar de él. Como los seres humanos somos pecadores, es sabio dividir el poder entre varios para que se controlen."],
        "¿Por qué no es bueno que una sola persona tenga todo el poder? ¿Por qué Dios sí puede tenerlo?"))

S[5] = sem("Provincias y municipios", "Los niveles de gobierno: nacional, provincial y municipal; la Ciudad Autónoma de Buenos Aires",
    [("PS", 16, 17)],
    ["En la Argentina hay tres <strong>niveles de gobierno</strong>. El <strong>nacional</strong>, con sede en la Ciudad de Buenos Aires, se ocupa de lo que es de todo el país: la moneda, la defensa, las relaciones con otros países. "
     "Cada <strong>provincia</strong> tiene su propia constitución y su gobernador, su legislatura y sus jueces. Y cada ciudad o pueblo tiene su <strong>municipio</strong>, con un intendente y un concejo deliberante.",
     "El municipio es el gobierno más cercano a los vecinos: se encarga del alumbrado, la recolección de residuos, las calles, las plazas y los permisos para comercios. "
     "La <strong>Ciudad Autónoma de Buenos Aires</strong> tiene un gobierno propio, con un jefe de gobierno y una legislatura."],
    ["Nacional: presidente · provincial: gobernador · municipal: intendente.", "Cada provincia tiene su propia constitución.", "El municipio atiende lo más cercano: calles, luz, residuos, plazas."],
    ["<strong>Cuadro comparativo:</strong> gobierno nacional, provincial y municipal: quién lo encabeza · dónde funciona · dos tareas de cada uno.",
     "<strong>Investigación:</strong> averiguá con tu familia cómo se llaman el gobernador de tu provincia y el intendente de tu ciudad, y dónde funciona el municipio.",
     "<strong>Recorrido por el barrio:</strong> sacá fotos o dibujá tres cosas que cuida el municipio (una plaza, un semáforo, un contenedor). Explicá para qué sirven.",
     "<strong>Carta:</strong> escribí una carta al intendente proponiendo una mejora para tu barrio."],
    ["¿Cuáles son los tres niveles de gobierno?", "Nombrá tres tareas del municipio.", "¿Qué tiene de especial la Ciudad Autónoma de Buenos Aires?"],
    ["2CvAfKq0rt8", "qYsmBBc_a4w"],
    bib("Éxodo 18:17-23", "El consejo de Jetro", ["Moisés juzgaba solo a todo el pueblo, desde la mañana hasta la tarde. Su suegro Jetro le aconsejó: “Escoge tú de entre todo el pueblo varones de virtud, temerosos de Dios […] y ponlos sobre el pueblo por jefes de millares, de centenas, de cincuenta y de diez” (Éxodo 18:21).",
        "Así los asuntos pequeños se resolvían cerca de la gente y los grandes llegaban a Moisés. Es parecido a los niveles de gobierno."],
        "¿Qué cualidades pedía Jetro para los que gobiernan? ¿Por qué son importantes también hoy?"))

S[6] = sem("La democracia", "La democracia; el voto; los derechos y deberes de los habitantes; la participación",
    [("PS", 18, 19)],
    ["La <strong>democracia</strong> es una forma de gobierno en la que el pueblo elige a sus representantes mediante el <strong>voto</strong>. En la Argentina el voto es <strong>universal, secreto y obligatorio</strong> desde 1912 (Ley Sáenz Peña) "
     "y las mujeres votan desde 1951. Hoy pueden votar los mayores de 16 años.",
     "Vivir en democracia significa también respetar la ley, las opiniones distintas y los <strong>derechos</strong> de todos: a la vida, a aprender, a trabajar, a profesar libremente su culto. "
     "Junto con los derechos hay <strong>deberes</strong>: cumplir las leyes, pagar los impuestos, cuidar los bienes públicos y participar."],
    ["Democracia: el pueblo elige con el voto.", "Voto universal, secreto y obligatorio (1912) · voto femenino (1951).", "Derechos y deberes van juntos."],
    ["<strong>Entrevista:</strong> preguntá a un abuelo, abuela u otro adulto mayor cuándo votó por primera vez, cómo fue y qué sintió. Escribí la entrevista.",
     "<strong>Cuadro:</strong> cinco derechos y cinco deberes de los habitantes, con un ejemplo de la vida diaria.",
     "<strong>Votación en familia:</strong> organizá una elección para decidir algo (la comida del domingo, un paseo): candidatos, boletas, urna secreta y conteo.",
     "<strong>Lección oral:</strong> explicá por qué el voto es secreto."],
    ["¿Qué es la democracia?", "¿Qué características tiene el voto en la Argentina?", "Escribí un derecho y un deber que te parezcan muy importantes y explicá por qué."],
    ["F61r1JIDo1w", "bauVVwRNXfg"],
    bib("1 Timoteo 2:1-2", "Orar por los que gobiernan", ["Pablo escribe: “Exhorto ante todo, a que se hagan rogativas, oraciones, peticiones y acciones de gracias, por todos los hombres; por los reyes y por todos los que están en eminencia, para que vivamos quieta y reposadamente en toda piedad y honestidad” (1 Timoteo 2:1-2).",
        "Los cristianos participamos de la vida del país votando con responsabilidad y, sobre todo, orando por las autoridades, sean del partido que sean."],
        "Hacé una oración en familia por el presidente, el gobernador y el intendente."))

S[7] = sem("Caso: el río Atuel y el repaso del bloque", "Caso: el conflicto por el río Atuel entre Mendoza y La Pampa; evaluación de bloque 1",
    [("PS", 20, 21), ("CS", 9, 10)],
    ["El río <strong>Atuel</strong> nace en la cordillera, en Mendoza, y antiguamente llegaba hasta La Pampa. Durante el siglo XX, en Mendoza se construyeron diques y canales para regar los cultivos, "
     "y el agua dejó de llegar al oeste pampeano: allí se secaron bañados y muchas familias tuvieron que irse. La Pampa reclamó ante la <strong>Corte Suprema de Justicia</strong>, que ordenó a las dos provincias ponerse de acuerdo para compartir el agua.",
     "El caso muestra que el <strong>federalismo</strong> necesita diálogo: las provincias tienen sus derechos, pero los recursos que atraviesan varias deben repartirse con justicia."],
    ["Atuel: un río compartido por Mendoza y La Pampa.", "La Corte Suprema interviene en los conflictos entre provincias.", "Los recursos compartidos se reparten con justicia y diálogo."],
    [CARP + "resolvé la «Evaluación de bloque 1» (capítulos 1 a 3, págs. 9 y 10). Lo que corresponde al capítulo 3 lo podés completar después de la semana 11.",
     "Resolvé «Repasando, ando…» del capítulo 2 en el libro (pág. 21).",
     "<strong>Debate en familia:</strong> un integrante defiende a los productores de Mendoza y otro a las familias pampeanas. Después busquen juntos una solución justa.",
     "En un mapa, dibujá el recorrido del río Atuel y marcá las dos provincias."],
    ["¿Por qué el agua del Atuel dejó de llegar a La Pampa?", "¿Qué hizo la Corte Suprema?", "¿Qué solución propondrías vos?"],
    ["gKzA3GbHI78", "nmAInd35wZA"],
    bib("Génesis 26:17-22", "Los pozos de Isaac", ["Los pastores de Gerar pelearon con los de Isaac por los pozos de agua. Isaac no peleó: se fue y cavó otro pozo, y otro, hasta que no hubo riña, y lo llamó Rehobot, diciendo: “Ahora Jehová nos ha prosperado, y fructificaremos en la tierra” (Génesis 26:22).",
        "El agua es vida, y por eso siempre hubo disputas por ella. Isaac eligió la paz y confió en Dios."],
        "¿Qué hizo Isaac cuando le quitaron los pozos? ¿Qué podemos aprender de él cuando hay que compartir algo?"))

# ------------------------------------------------------------------ Unidad 2 · La naturaleza y los ambientes
# Capítulo 3 · Las condiciones naturales (PS 22-29)
S[8] = sem("El relieve y los ríos de la Argentina", "Montañas, mesetas y llanuras; las cuencas hidrográficas; el mapa físico",
    [("PS", 22, 23), ("CS", 5, 6)],
    ["El <strong>relieve</strong> argentino es muy variado. Al oeste se levanta la <strong>cordillera de los Andes</strong>, con el <strong>Aconcagua</strong> (6.960 m), el pico más alto de América. "
     "En el noroeste está la <strong>Puna</strong>, una meseta muy alta y seca; en el centro, las <strong>sierras</strong> de Córdoba y San Luis; en el sur, las <strong>mesetas patagónicas</strong>; "
     "y en el centro y el noreste, grandes <strong>llanuras</strong>, como la pampeana y la chaqueña.",
     "Los <strong>ríos</strong> se agrupan en cuencas. La más importante es la <strong>del Plata</strong>, formada por los ríos Paraná, Uruguay y Paraguay, que desembocan en el Río de la Plata. "
     "En la Patagonia, los ríos bajan de la cordillera y van hacia el Atlántico, como el Negro, el Chubut y el Santa Cruz."],
    ["Andes y Aconcagua al oeste · Puna al noroeste.", "Sierras en el centro · mesetas en la Patagonia · llanuras en el centro y el norte.", "Cuenca del Plata: Paraná, Uruguay y Paraguay."],
    [CARP + "resolvé el «Mapa 2 · Mapa físico de la Argentina» (págs. 5 y 6).",
     "<strong>Maqueta:</strong> con plastilina o masa de sal, armá una maqueta del relieve argentino sobre un cartón: cordillera, sierras, mesetas y llanuras. Pintá los ríos de azul.",
     "Ubicá en el mapa los cinco ríos más largos del país y escribí dónde desembocan.",
     "Resolvé la evaluación mensual."],
    ["Nombrá las principales formas del relieve argentino y dónde están.", "¿Qué ríos forman la cuenca del Plata?", "¿Cuál es el pico más alto de América? ¿Dónde está?"],
    ["0wJghM0rcJ8", "mq9M6qupMf4"],
    bib("Salmo 104:5-10", "Él puso límites a las aguas", ["“Él fundó la tierra sobre sus cimientos; No será jamás removida. […] Subieron los montes, descendieron los valles, Al lugar que tú les fundaste. […] Tú eres el que envía las fuentes por los arroyos; Van entre los montes” (Salmo 104:5, 8, 10).",
        "Las montañas, los valles y los ríos de nuestro país son obra del Creador."],
        "¿Qué paisaje de la Argentina te gustaría conocer? ¿Qué te dice de Dios?"))

S[9] = sem("Los climas de la Argentina", "Tiempo y clima; los factores del clima; los tipos de clima del país",
    [("PS", 24, 25)],
    ["El <strong>tiempo</strong> es el estado de la atmósfera en un momento (hoy llueve); el <strong>clima</strong> es el tiempo que suele haber en un lugar a lo largo de muchos años. "
     "Los <strong>factores</strong> que influyen en el clima son la latitud (cuanto más al sur, más frío), la altura (cuanto más alto, más frío), la distancia al mar y los vientos.",
     "Por su gran extensión, la Argentina tiene climas <strong>cálidos</strong> en el norte, <strong>templados</strong> en el centro, <strong>fríos</strong> en el sur y en la alta montaña, "
     "y <strong>áridos</strong> (secos) en buena parte del oeste. Las lluvias disminuyen del este al oeste."],
    ["Tiempo: hoy · clima: muchos años.", "Factores: latitud, altura, distancia al mar y vientos.", "Cálido al norte, templado al centro, frío al sur y árido al oeste."],
    ["<strong>Registro del tiempo:</strong> durante esta semana anotá cada día la temperatura, si llovió y el viento. Armá un cuadro y un gráfico de barras con las temperaturas.",
     "<strong>Cuadro comparativo:</strong> los climas de la Argentina: dónde están · temperaturas · lluvias · un ejemplo de ciudad.",
     "<strong>Entrevista:</strong> preguntá a alguien que haya vivido o viajado a otra provincia cómo era el clima y cómo influía en la ropa, las casas y las comidas.",
     "Pintá en un mapa los tipos de clima con distintos colores y armá las referencias."],
    ["¿Qué diferencia hay entre tiempo y clima?", "Nombrá los factores del clima.", "¿Por qué en la Puna hace frío aunque esté en el norte?"],
    ["usv8SrSRGUI", "suAB-OEb7Qc"],
    bib("Génesis 8:22", "Frío y calor, verano e invierno", ["Después del diluvio, Dios prometió: “Mientras la tierra permanezca, no cesarán la sementera y la siega, el frío y el calor, el verano y el invierno, y el día y la noche” (Génesis 8:22).",
        "Los climas y las estaciones siguen un orden que Dios sostiene fielmente."],
        "¿Qué promesa de Dios recordamos cada vez que cambia la estación?"))

S[10] = sem("Las ecorregiones", "Ecorregiones de la Argentina: flora, fauna y condiciones naturales",
    [("PS", 26, 27)],
    ["Una <strong>ecorregión</strong> es un territorio con condiciones naturales parecidas: el mismo tipo de relieve, clima, suelo, plantas y animales. En la Argentina hay 18. "
     "Entre ellas: la <strong>selva paranaense</strong> en Misiones, las <strong>yungas</strong> en las laderas del noroeste, el <strong>Chaco</strong>, los <strong>esteros del Iberá</strong>, "
     "la <strong>pampa</strong>, el <strong>monte</strong>, la <strong>Puna</strong>, la <strong>estepa patagónica</strong>, los <strong>bosques patagónicos</strong>, el <strong>mar</strong> y la <strong>Antártida</strong>.",
     "Cada ecorregión tiene sus seres vivos característicos: el yaguareté y el tucán en la selva, el carpincho y el yacaré en los esteros, el ñandú en la pampa, la vicuña en la Puna, el guanaco y la ballena franca en la Patagonia."],
    ["Ecorregión: relieve, clima, suelo, flora y fauna parecidos.", "La Argentina tiene 18 ecorregiones.", "Cada una tiene especies propias."],
    ["<strong>Collage de ecorregiones:</strong> elegí cuatro ecorregiones y armá un collage con imágenes de su paisaje, una planta y un animal de cada una, con epígrafes.",
     "<strong>Cuadro comparativo:</strong> selva, pampa, Puna y estepa patagónica: clima · vegetación · fauna · actividades humanas.",
     "Ubicá las ecorregiones en un mapa de la Argentina y pintá cada una de un color.",
     "<strong>Lección oral:</strong> presentá una ecorregión como si fueras guía de turismo."],
    ["¿Qué es una ecorregión?", "Nombrá cuatro ecorregiones y un animal de cada una.", "¿En qué ecorregión vivís vos? ¿Cómo es?"],
    ["XJ3JbB5enPY", "g7UrS6N99vE"],
    bib("Génesis 1:11-12, 24-25", "Cada uno según su género", ["Dios dijo: “Produzca la tierra hierba verde, hierba que dé semilla; árbol que dé fruto según su género” y “Produzca la tierra seres vivientes según su género”. “Y vio Dios que era bueno” (Génesis 1:11, 24-25).",
        "La variedad de paisajes y seres vivos de nuestro país muestra la creatividad de Dios."],
        "¿Qué ecorregión te parece más asombrosa? ¿Por qué?"))

S[11] = sem("Caso: las áreas protegidas", "Parques y reservas nacionales; la conservación de la naturaleza; repaso del capítulo 3",
    [("PS", 28, 29)],
    ["Las <strong>áreas protegidas</strong> son territorios donde la ley cuida la naturaleza y el patrimonio cultural. La más antigua de la Argentina es el <strong>Parque Nacional Nahuel Huapi</strong> (1934), "
     "nacido de tierras que donó el perito <strong>Francisco P. Moreno</strong>. Hoy hay más de 50 áreas protegidas nacionales, como Iguazú, Los Glaciares, Talampaya o El Palmar, y muchas provinciales.",
     "En ellas trabajan los <strong>guardaparques</strong>, que cuidan la flora y la fauna, controlan la caza y la pesca, y enseñan a los visitantes. Proteger un ambiente también es proteger el agua, el suelo y el futuro de las personas."],
    ["Área protegida: la ley cuida la naturaleza.", "Nahuel Huapi (1934), el primer parque nacional.", "Guardaparques: cuidan, controlan y enseñan."],
    ["Resolvé «Repasando, ando…» del capítulo 3 en el libro (pág. 29) y terminá la «Evaluación de bloque 1» de la carpeta.",
     "<strong>Trabajo práctico:</strong> elegí un parque nacional e investigá: provincia, ecorregión, qué protege, un animal y una planta típicos. Armá un folleto turístico.",
     "<strong>Entrevista:</strong> si alguien de la familia visitó un parque nacional, preguntale qué vio, qué reglas había y qué le enseñaron los guardaparques.",
     "Escribí cinco reglas para cuidar la naturaleza cuando salimos de paseo."],
    ["¿Qué es un área protegida?", "¿Quién fue el perito Moreno y qué donó?", "¿Qué hace un guardaparque?"],
    ["LOVykRPEsmM", "7-PhkyNmEl4"],
    bib("Génesis 2:15", "Para que lo labrase y lo guardase", ["“Tomó, pues, Jehová Dios al hombre, y lo puso en el huerto de Edén, para que lo labrase y lo guardase” (Génesis 2:15).",
        "Desde el principio, Dios nos encargó trabajar la tierra y también cuidarla. Los guardaparques hacen una tarea que nos corresponde a todos."],
        "¿Qué podés hacer vos para cuidar la creación en tu casa y en tu barrio?"))

# Capítulo 4 · Ambientes y recursos (PS 30-37)
S[12] = sem("La construcción de los ambientes", "Ambientes naturales y construidos; la acción de la sociedad sobre la naturaleza; los ambientes de la Argentina",
    [("PS", 30, 33), ("YA", 261, 266)],
    ["Un <strong>ambiente</strong> es el resultado de la relación entre las condiciones naturales y la acción de las personas a lo largo del tiempo. "
     "Cuando una sociedad siembra, construye caminos, levanta ciudades o hace represas, <strong>transforma</strong> la naturaleza y construye un ambiente nuevo.",
     "En la Argentina hay ambientes muy distintos: los de <strong>llanura</strong> (como la pampa, con grandes cultivos y ciudades), los de <strong>montaña</strong>, los <strong>áridos</strong> (donde el riego permite los oasis de Mendoza o San Juan), "
     "los de <strong>selva</strong> y los <strong>patagónicos</strong>. Cada uno ofrece posibilidades y presenta dificultades."],
    ["Ambiente = condiciones naturales + acción humana.", "Las sociedades transforman la naturaleza con su trabajo.", "Ambientes de llanura, montaña, áridos, selva y Patagonia."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de ambientes y recursos (págs. 261 a 266).",
     "<strong>Antes y después:</strong> buscá con tu familia una foto antigua de tu ciudad o pueblo y compará con cómo es hoy. ¿Qué cambió? ¿Quién lo cambió?",
     "<strong>Cuadro comparativo:</strong> tres ambientes de la Argentina: condiciones naturales · cómo los transformó la sociedad · actividades.",
     "Resolvé la evaluación integradora del 1.er trimestre."],
    ["¿Qué es un ambiente?", "Da un ejemplo de cómo las personas transformaron la naturaleza en tu provincia.", "¿Qué es un oasis de riego?"],
    ["g7UrS6N99vE", "dO-V1IfNq9o"],
    bib("Génesis 1:28", "Llenad la tierra y sojuzgadla", ["Dios bendijo a Adán y Eva y les dijo: “Fructificad y multiplicaos; llenad la tierra, y sojuzgadla, y señoread […] en todas las bestias que se mueven sobre la tierra” (Génesis 1:28).",
        "Dios nos dio autoridad para trabajar y transformar la tierra, pero como administradores, no como dueños. La tierra sigue siendo suya (Salmo 24:1)."],
        "¿Qué diferencia hay entre administrar la creación y usarla como si fuera nuestra?"))

S[13] = sem("El aprovechamiento de los recursos naturales", "Recursos renovables y no renovables; uso responsable y sustentable",
    [("PS", 34, 35), ("YA", 267, 273)],
    ["Los <strong>recursos naturales</strong> son los elementos de la naturaleza que las personas usan para vivir: el agua, el suelo, los bosques, los peces, los minerales, el petróleo. "
     "Algunos son <strong>renovables</strong> (se regeneran si se usan con cuidado, como los bosques o los peces) y otros <strong>no renovables</strong> (se agotan, como el petróleo o los minerales).",
     "Un <strong>manejo sustentable</strong> usa los recursos hoy sin poner en peligro que las próximas generaciones también puedan usarlos: pescar respetando las vedas, plantar árboles después de talar, no desperdiciar el agua."],
    ["Recursos renovables: agua, suelo, bosques, fauna.", "No renovables: petróleo, gas, minerales.", "Sustentable: usar hoy sin quitarle al futuro."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de recursos naturales (págs. 267 a 273).",
     "<strong>Investigación en casa:</strong> hacé una lista de diez objetos de tu casa y averiguá de qué recurso natural vienen. Clasificalos en renovables y no renovables.",
     "<strong>Campaña familiar:</strong> armá un afiche con cinco ideas para ahorrar agua y energía en casa, y ponelo en práctica durante la semana.",
     "<strong>Lección oral:</strong> explicá qué significa «sustentable» con un ejemplo."],
    ["¿Qué es un recurso natural?", "Da tres ejemplos de recursos renovables y tres de no renovables.", "¿Qué es un manejo sustentable?"],
    ["K6gpoP8tq00", "epmledjevWk"],
    bib("Levítico 25:3-5", "El descanso de la tierra", ["Dios mandó a Israel: “Seis años sembrarás tu tierra […]. Pero el séptimo año la tierra tendrá descanso, reposo para Jehová” (Levítico 25:3-4).",
        "La ley del año sabático cuidaba el suelo para que no se agotara. Dios pensó en el cuidado de los recursos mucho antes que nosotros."],
        "¿Qué recurso de tu casa podrías cuidar mejor esta semana?"))

S[14] = sem("Caso: la desertificación", "Problemas ambientales; la desertificación y sus causas; repaso del capítulo 4",
    [("PS", 36, 37)],
    ["La <strong>desertificación</strong> es la degradación del suelo en zonas secas, que va perdiendo su vegetación y su fertilidad hasta parecer un desierto. "
     "Sus causas principales son humanas: el <strong>sobrepastoreo</strong> (demasiados animales que comen toda la vegetación), la <strong>tala</strong> de bosques y el mal uso del riego. "
     "En la Argentina afecta especialmente a la Patagonia, el oeste y el noroeste.",
     "Se puede frenar con buenas prácticas: rotar los animales, plantar especies nativas, cuidar el monte y usar bien el agua. Muchos productores y organizaciones trabajan para recuperar los suelos."],
    ["Desertificación: el suelo seco pierde vegetación y fertilidad.", "Causas: sobrepastoreo, tala y mal riego.", "Soluciones: rotación, reforestación y buen uso del agua."],
    ["Resolvé «Repasando, ando…» del capítulo 4 en el libro (pág. 37).",
     "<strong>Experimento:</strong> en dos bandejas con tierra, una con pasto o plantines y otra sin nada, echá agua con una regadera inclinada. ¿En cuál se escurre más tierra? Anotá y explicá.",
     "<strong>Esquema de causas y consecuencias</strong> de la desertificación, con flechas.",
     "Escribí una carta a un productor de ovejas de la Patagonia con dos consejos para cuidar su campo."],
    ["¿Qué es la desertificación?", "Nombrá dos causas y dos soluciones.", "¿Qué mostró el experimento de las bandejas?"],
    ["uU-8FwgNK0w", "fDslWo6EhFA"],
    bib("Isaías 35:1-2", "El desierto florecerá", ["El profeta anuncia: “Se alegrarán el desierto y la soledad; el yermo se gozará y florecerá como la rosa. Florecerá profusamente, y también se alegrará y cantará con júbilo” (Isaías 35:1-2).",
        "El pecado trajo daño a la tierra (Génesis 3:17-18), pero Dios promete restaurar la creación. Cuidar el suelo es una pequeña señal de esa esperanza."],
        "¿Qué significa que Dios va a restaurar la creación? ¿Cómo podemos participar desde ahora?"))

# ------------------------------------------------------------------ Unidad 3 · El campo y la ciudad
# Capítulo 5 · Los ambientes rurales (PS 38-47)
S[15] = sem("Las actividades primarias y agropecuarias", "Actividades primarias; la agricultura y la ganadería; los espacios rurales",
    [("PS", 38, 41)],
    ["Las <strong>actividades primarias</strong> obtienen recursos directamente de la naturaleza: la <strong>agricultura</strong>, la <strong>ganadería</strong>, la pesca, la minería, la explotación forestal y la de hidrocarburos. "
     "Se desarrollan sobre todo en los <strong>espacios rurales</strong>, donde la población vive dispersa o en pueblos pequeños.",
     "La Argentina es un gran productor de alimentos. En la región pampeana se cultivan soja, trigo, maíz y girasol, y se cría ganado vacuno. En otras regiones hay cultivos llamados <strong>regionales</strong>: "
     "la vid en Cuyo, la caña de azúcar en Tucumán, la yerba mate y el té en Misiones, el algodón en el Chaco, las frutas en el Alto Valle. La tecnología (maquinaria, semillas, riego) cambió mucho el trabajo rural."],
    ["Actividades primarias: se obtienen recursos de la naturaleza.", "Pampa: cereales, oleaginosas y ganado.", "Cultivos regionales: vid, caña, yerba, algodón, frutas."],
    ["<strong>Mapa productivo:</strong> en un mapa de la Argentina, dibujá o pegá el producto principal de cada región.",
     "<strong>Entrevista:</strong> preguntá a alguien que viva o haya vivido en el campo cómo es un día de trabajo, qué produce y cómo cambió el trabajo con las máquinas.",
     "<strong>En la alacena:</strong> elegí cinco alimentos de tu casa y averiguá en qué provincia se producen.",
     "<strong>Cuadro comparativo:</strong> agricultura y ganadería: qué producen · dónde · herramientas · productos que llegan a casa."],
    ["¿Qué son las actividades primarias? Da cuatro ejemplos.", "¿Qué se produce en la región pampeana?", "Nombrá tres cultivos regionales y su provincia."],
    ["l_Mv06EwzNM", "gNQZeosAxvQ"],
    bib("Génesis 2:15; 3:19", "El trabajo de la tierra", ["Dios puso al hombre en el huerto “para que lo labrase y lo guardase” (Génesis 2:15). Después del pecado, el trabajo se volvió duro: “Con el sudor de tu rostro comerás el pan” (Génesis 3:19).",
        "El trabajo del campo es bueno y digno, aunque cueste. Cada alimento en la mesa es fruto del esfuerzo de muchas personas y de la bendición de Dios."],
        "Antes de comer esta semana, agradecé a Dios por los que trabajan el campo. ¿Quiénes trabajaron para que tengas tu desayuno?"))

S[16] = sem("Los circuitos productivos: la soja y la vid", "Las etapas de un circuito productivo; el circuito de la soja; el circuito de la vid y el vino",
    [("PS", 42, 43)],
    ["Un <strong>circuito productivo</strong> son todas las etapas por las que pasa un producto desde que se obtiene de la naturaleza hasta que llega al consumidor. "
     "Tiene una etapa <strong>agraria</strong> (o primaria), una <strong>industrial</strong> (o secundaria) y una <strong>comercial</strong> (terciaria), unidas por el transporte.",
     "El circuito de la <strong>soja</strong> empieza en los campos de la pampa; los granos van a las plantas aceiteras, donde se hace aceite y harina, y gran parte se exporta por los puertos del río Paraná. "
     "El de la <strong>vid</strong> empieza en los viñedos regados de Cuyo; las uvas se cosechan a mano o a máquina y van a las bodegas, de donde salen pasas, jugos y otros productos hacia todo el país y el mundo."],
    ["Circuito productivo: etapa agraria → industrial → comercial.", "Soja: pampa → aceiteras → puertos del Paraná.", "Vid: viñedos de Cuyo → bodegas → comercio."],
    ["<strong>Esquema del circuito:</strong> elegí un alimento de tu casa (leche, pan, aceite, yerba) y dibujá su circuito productivo con flechas, desde el campo hasta tu mesa.",
     "<strong>Cuadro comparativo:</strong> circuito de la soja y circuito de la vid: región · etapa agraria · etapa industrial · productos · destino.",
     "<strong>Lección oral:</strong> explicá el circuito que dibujaste.",
     "Resolvé la evaluación mensual."],
    ["¿Qué es un circuito productivo? ¿Qué etapas tiene?", "Describí el circuito de la soja.", "¿Por qué la vid se cultiva con riego en Cuyo?"],
    ["7ycoGImsGyI", "2lEpc0OKvgY"],
    bib("Juan 15:1-5", "Yo soy la vid verdadera", ["Jesús dijo: “Yo soy la vid verdadera, y mi Padre es el labrador. […] Yo soy la vid, vosotros los pámpanos; el que permanece en mí, y yo en él, éste lleva mucho fruto; porque separados de mí nada podéis hacer” (Juan 15:1, 5).",
        "Una rama separada de la planta no da uvas. Así nosotros necesitamos estar unidos a Jesús para dar fruto: amor, alegría, paz, paciencia."],
        "¿Qué significa «permanecer» en Jesús en la vida de todos los días?"))

S[17] = sem("Pesca, minería, bosques e hidrocarburos", "Otras actividades primarias: pesca, minería, explotación forestal, petróleo y gas",
    [("PS", 44, 45)],
    ["Además de la agricultura y la ganadería, en la Argentina hay otras actividades primarias importantes. La <strong>pesca</strong> se realiza en el Mar Argentino (merluza, calamar, langostino) desde puertos como Mar del Plata y Puerto Madryn. "
     "La <strong>minería</strong> extrae minerales en la cordillera y la Puna: oro, plata, cobre y <strong>litio</strong>, muy usado en las baterías.",
     "La <strong>explotación forestal</strong> obtiene madera de bosques nativos y de plantaciones de pinos y eucaliptos (en Misiones y Corrientes). "
     "Los <strong>hidrocarburos</strong> (petróleo y gas) se extraen en Neuquén, Chubut, Santa Cruz, Mendoza y Salta; el yacimiento de <strong>Vaca Muerta</strong>, en Neuquén, es uno de los más grandes del mundo."],
    ["Pesca: merluza, calamar, langostino.", "Minería: oro, plata, cobre, litio.", "Bosques implantados · petróleo y gas (Vaca Muerta)."],
    ["<strong>Trabajo práctico:</strong> elegí una de estas actividades e investigá: dónde se hace · qué se obtiene · cómo se trabaja · qué cuidados ambientales necesita. Presentalo en una lámina.",
     "<strong>Mapa:</strong> ubicá con símbolos los principales puertos pesqueros, zonas mineras, forestales y petroleras.",
     "<strong>Búsqueda en casa:</strong> encontrá cinco objetos hechos con madera, metal o derivados del petróleo (plástico, nafta, gas).",
     "Escribí qué recursos son renovables y cuáles no, entre los de esta semana."],
    ["¿Qué se pesca en el Mar Argentino?", "¿Para qué se usa el litio?", "¿Dónde está Vaca Muerta y qué se extrae?"],
    ["SQd6fJihjSc", "gPmPMOfC1-E"],
    bib("Job 28:1-12", "¿Dónde se hallará la sabiduría?", ["Job describe a los mineros: “Ciertamente la plata tiene sus veneros, Y el oro lugar donde se refina. El hierro se saca del polvo […]. Abren minas lejos de lo habitado” (Job 28:1-2, 4).",
        "Las personas son capaces de buscar tesoros en lo profundo de la tierra, pero Job pregunta: “¿Dónde se hallará la sabiduría?”. Y responde: “El temor del Señor es la sabiduría” (Job 28:12, 28)."],
        "¿Por qué la sabiduría vale más que el oro y la plata?"))

S[18] = sem("Caso: el Alto Valle del río Negro", "Caso: la fruticultura en el Alto Valle; repaso del capítulo 5",
    [("PS", 46, 47)],
    ["El <strong>Alto Valle</strong> es un valle de la Patagonia regado por los ríos Neuquén, Limay y Negro. Gracias a una gran obra de <strong>riego</strong> construida a principios del siglo XX, "
     "una zona de meseta árida se transformó en un oasis donde se cultivan <strong>manzanas y peras</strong> que se venden en todo el país y en el exterior.",
     "En el circuito de la fruta trabajan chacareros, cosechadores, galpones de empaque, frigoríficos y transportistas. Muchas familias de pequeños productores enfrentan dificultades porque las grandes empresas controlan el empaque y la exportación."],
    ["Alto Valle: oasis de riego en la Patagonia.", "Manzanas y peras para el país y la exportación.", "Chacareros, empaque, frío y transporte."],
    ["Resolvé «Repasando, ando…» del capítulo 5 en el libro (pág. 47).",
     "<strong>Circuito de la manzana:</strong> dibujá las etapas, desde la chacra hasta la frutería del barrio.",
     "<strong>Entrevista:</strong> preguntá al verdulero o frutero de tu barrio de dónde vienen las manzanas y peras que vende y cómo llegan.",
     "Prepará con un adulto una receta con manzanas o peras y escribí el circuito de cada ingrediente."],
    ["¿Qué hizo posible el cultivo de frutas en el Alto Valle?", "Nombrá los trabajadores que participan en el circuito de la fruta.", "¿Qué dificultades tienen los pequeños productores?"],
    ["OHDVvRKUguQ", "72EnXkvXXsk"],
    bib("Gálatas 6:7-9", "Lo que el hombre sembrare", ["“Todo lo que el hombre sembrare, eso también segará. […] No nos cansemos, pues, de hacer bien; porque a su tiempo segaremos, si no desmayamos” (Gálatas 6:7, 9).",
        "Un árbol frutal tarda años en dar fruto, y el chacarero lo cuida con paciencia. Así también hacer el bien da fruto a su tiempo."],
        "¿Qué cosas buenas estás «sembrando» ahora que van a dar fruto más adelante?"))

# Capítulo 6 · Las ciudades (PS 48-57)
S[19] = sem("Los espacios urbanos y las áreas metropolitanas", "Las ciudades: características y funciones; ciudades grandes, medianas y pequeñas; las áreas metropolitanas",
    [("PS", 48, 51)],
    ["Los <strong>espacios urbanos</strong> son las ciudades: tienen mucha población concentrada, edificios, calles, servicios y actividades industriales, comerciales y de servicios. "
     "En la Argentina, más del 90 % de la población vive en ciudades. Hay ciudades <strong>pequeñas</strong>, <strong>medianas</strong> y <strong>grandes</strong>.",
     "Cuando una ciudad crece y se une con las localidades vecinas, se forma un <strong>área metropolitana</strong>. Las más grandes del país son el <strong>Área Metropolitana de Buenos Aires</strong> (AMBA), "
     "con más de 15 millones de habitantes, y las de Córdoba, Rosario, Mendoza y Tucumán."],
    ["Urbano: población concentrada, servicios, comercio e industria.", "Más del 90 % de los argentinos vive en ciudades.", "Área metropolitana: ciudad + localidades vecinas unidas."],
    ["<strong>Cuadro comparativo:</strong> espacio rural y espacio urbano: población · actividades · paisaje · ventajas · desventajas.",
     "<strong>Plano del barrio:</strong> dibujá un plano de tu barrio con tu casa, las calles, los comercios, la plaza, la iglesia y otros servicios. Armá las referencias.",
     "Investigá cuántos habitantes tiene tu ciudad o pueblo y si es pequeña, mediana o grande.",
     "<strong>Collage:</strong> recortá imágenes de ciudades argentinas y armá un collage con el nombre de cada una."],
    ["¿Qué caracteriza a un espacio urbano?", "¿Qué es un área metropolitana? Da dos ejemplos.", "¿Dónde vive la mayoría de los argentinos?"],
    ["dO-V1IfNq9o", "-ZIVhGnvr0s"],
    bib("Génesis 11:1-9", "La torre de Babel", ["En Babel, los hombres dijeron: “Vamos, edifiquémonos una ciudad y una torre, cuya cúspide llegue al cielo; y hagámonos un nombre” (Génesis 11:4). Dios confundió su lengua y los dispersó.",
        "Las ciudades no son malas: Dios mismo prepara una ciudad para su pueblo (Hebreos 11:10). Lo malo de Babel fue el orgullo de querer hacerse un nombre sin Dios."],
        "¿Qué diferencia hay entre construir para la gloria propia y construir para servir a Dios y a los demás?"))

S[20] = sem("La calidad de vida en las ciudades", "Servicios urbanos; problemas de las ciudades; la calidad de vida; finanzas en familia",
    [("PS", 52, 53), ("CS", 23, 24)],
    ["La <strong>calidad de vida</strong> depende de que las personas tengan vivienda, agua potable, cloacas, luz, gas, transporte, salud, educación y espacios verdes. "
     "En las ciudades grandes estos servicios suelen estar, pero no llegan a todos por igual: hay barrios con todo y otros, muchas veces en las afueras, con muchas carencias.",
     "Las ciudades también tienen problemas: el tránsito, la contaminación, la basura, el ruido y la inseguridad. Para resolverlos hacen falta buenos gobiernos, pero también vecinos que cuiden lo común y se ayuden."],
    ["Calidad de vida: vivienda, agua, cloacas, salud, transporte, espacios verdes.", "Problemas urbanos: tránsito, contaminación, residuos.", "Lo común se cuida entre todos."],
    [CARP + "resolvé el proyecto de finanzas «La feliz experiencia» (págs. 23 y 24), pensando en la economía de tu familia.",
     "<strong>Encuesta al vecindario:</strong> preguntá a tres vecinos qué servicio funciona bien en el barrio y cuál les gustaría mejorar. Organizá las respuestas en un cuadro.",
     "<strong>Presupuesto familiar:</strong> con un adulto, anotá los gastos de servicios de un mes (luz, gas, agua, transporte). ¿Cuál es el mayor?",
     "Resolvé la evaluación mensual."],
    ["¿De qué depende la calidad de vida en una ciudad?", "Nombrá tres problemas de las ciudades grandes.", "¿Qué podemos hacer los vecinos para mejorar el barrio?"],
    ["U-ZhjaFlb14", "KaHDY8WO6Hc"],
    bib("Jeremías 29:4-7", "Procurad la paz de la ciudad", ["Dios les escribió a los israelitas que vivían en Babilonia: “Edificad casas, y habitadlas; y plantad huertos […]. Y procurad la paz de la ciudad a la cual os hice transportar, y rogad por ella a Jehová; porque en su paz tendréis vosotros paz” (Jeremías 29:5, 7).",
        "Los hijos de Dios no se desentienden de la ciudad donde viven: oran por ella y trabajan por su bien."],
        "¿Qué podés hacer por el bien de tu barrio o ciudad? Oren en familia por ella."))

S[21] = sem("Las actividades secundarias y terciarias; los espacios públicos", "La industria, el comercio y los servicios; caso: los espacios públicos; repaso del capítulo 6 y evaluación de bloque 2",
    [("PS", 54, 57), ("CS", 11, 12)],
    ["Las <strong>actividades secundarias</strong> transforman las materias primas en productos elaborados: las <strong>industrias</strong> (alimentos, autos, ropa, medicamentos). "
     "Las <strong>actividades terciarias</strong> son los <strong>servicios</strong>: el comercio, el transporte, la salud, la educación, los bancos, el turismo. En las ciudades se concentran la mayoría de estas actividades.",
     "Los <strong>espacios públicos</strong> (plazas, parques, veredas, costaneras) son de todos y para todos: allí la gente se encuentra, juega, descansa y celebra. "
     "Cuidarlos y usarlos bien mejora la calidad de vida de la ciudad."],
    ["Secundarias: industria (transformar).", "Terciarias: servicios y comercio.", "Espacios públicos: de todos y para todos."],
    [CARP + "resolvé la «Evaluación de bloque 2» (capítulos 4 a 6, págs. 11 y 12).",
     "Resolvé «Repasando, ando…» del capítulo 6 en el libro (pág. 57).",
     "<strong>Clasificá los trabajos de tu familia:</strong> anotá en qué trabajan tus padres, tíos y abuelos, y clasificá cada trabajo en primario, secundario o terciario.",
     "<strong>Proyecto de plaza:</strong> visitá una plaza cercana y hacé un relevamiento: qué tiene, qué falta, cómo está cuidada. Dibujá cómo la mejorarías."],
    ["Explicá la diferencia entre actividades primarias, secundarias y terciarias con un ejemplo de cada una.", "¿Qué es un espacio público?", "¿Qué le falta a la plaza que visitaste?"],
    ["NsJfgkBl9Xo", "RWklZwBx0do"],
    bib("Zacarías 8:4-5", "Calles llenas de niños", ["Dios promete sobre Jerusalén restaurada: “Aún han de morar ancianos y ancianas en las calles de Jerusalén […]. Y las calles de la ciudad estarán llenas de muchachos y muchachas que jugarán en ellas” (Zacarías 8:4-5).",
        "Una ciudad donde los ancianos descansan seguros y los chicos juegan en paz es una imagen de la bendición de Dios."],
        "¿Cómo te imaginás una ciudad bendecida por Dios? ¿Qué podemos hacer para que se parezca a eso?"))

# ------------------------------------------------------------------ Unidad 4 · De colonia a nación
# Capítulo 7 · Tiempos de transformaciones (PS 58-67)
S[22] = sem("Las reformas borbónicas y el Virreinato del Río de la Plata", "Las fuentes de la historia; las reformas borbónicas; la creación del Virreinato (1776); la sociedad colonial",
    [("PS", 58, 61), ("YA", 212, 215)],
    ["Los historiadores conocen el pasado gracias a las <strong>fuentes</strong>: documentos escritos, cartas, mapas, pinturas, objetos y construcciones antiguas.",
     "En el siglo XVIII, los reyes de la familia <strong>Borbón</strong> quisieron controlar mejor sus colonias americanas y obtener más ganancias: aplicaron las <strong>reformas borbónicas</strong>. "
     "En <strong>1776</strong> crearon el <strong>Virreinato del Río de la Plata</strong>, con capital en Buenos Aires, que incluía la plata de Potosí. En 1778 permitieron el comercio con más puertos (Reglamento de Libre Comercio). "
     "La sociedad colonial estaba dividida en grupos: españoles peninsulares, criollos, mestizos, indígenas, y africanos esclavizados."],
    ["Fuentes de la historia: escritas, materiales, orales.", "Reformas borbónicas: más control y más ganancias para España.", "1776: Virreinato del Río de la Plata, capital Buenos Aires."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de fuentes y del siglo XVIII (págs. 212 a 215).",
     "<strong>Línea de tiempo del año:</strong> empezá una línea de tiempo de 1776 a 1852 en una tira larga de papel. La vas a completar en las próximas semanas.",
     "<strong>Mapa:</strong> dibujá el Virreinato del Río de la Plata y marcá Buenos Aires, Potosí, Montevideo, Asunción y Córdoba.",
     "<strong>Fuentes de mi familia:</strong> buscá una fuente sobre la historia de tu familia (una foto vieja, una carta, una partida de nacimiento) y escribí qué información da."],
    ["¿Qué son las fuentes históricas? Da tres ejemplos.", "¿Para qué hicieron los Borbones sus reformas?", "¿Cuándo se creó el Virreinato del Río de la Plata y cuál era su capital?"],
    ["rXGqE5CDTwI", "3jcSBEJQo_A"],
    bib("Gálatas 3:28", "Todos sois uno en Cristo", ["La sociedad colonial ponía a las personas en grupos de más o menos valor según su origen. Pero Pablo escribió: “Ya no hay judío ni griego; no hay esclavo ni libre; no hay varón ni mujer; porque todos vosotros sois uno en Cristo Jesús” (Gálatas 3:28).",
        "Ante Dios, todas las personas tienen el mismo valor porque fueron creadas a su imagen."],
        "¿Por qué la división de la sociedad colonial no estaba de acuerdo con lo que enseña la Biblia?"))

S[23] = sem("Las revoluciones en el mundo", "La Revolución Industrial; la independencia de los Estados Unidos; la Revolución Francesa",
    [("PS", 62, 63), ("CS", 19, 20)],
    ["A fines del siglo XVIII, el mundo cambió mucho. En Inglaterra comenzó la <strong>Revolución Industrial</strong>: la máquina de vapor y las fábricas permitieron producir mucho más rápido, sobre todo telas, "
     "y las ciudades crecieron. Inglaterra necesitaba materias primas y mercados para vender sus productos, y miraba hacia América.",
     "En <strong>1776</strong>, las trece colonias inglesas de América del Norte declararon su independencia y formaron los <strong>Estados Unidos</strong>. "
     "En <strong>1789</strong>, en Francia, la <strong>Revolución Francesa</strong> terminó con el poder absoluto del rey y proclamó la libertad y la igualdad ante la ley. Estas ideas llegaron al Río de la Plata."],
    ["Revolución Industrial: máquinas, fábricas, nuevas ciudades.", "1776: independencia de los Estados Unidos.", "1789: Revolución Francesa · libertad e igualdad ante la ley."],
    [CARP + "resolvé el trabajo interdisciplinario «La Revolución Industrial» (págs. 19 y 20).",
     "<strong>Cuadro comparativo:</strong> Revolución Industrial, independencia de los Estados Unidos y Revolución Francesa: dónde · cuándo · qué cambió.",
     "Agregá las tres revoluciones a tu línea de tiempo.",
     "<strong>Antes y después:</strong> dibujá cómo se hacía una tela antes de las máquinas y cómo se hacía en una fábrica."],
    ["¿Qué cambió con la Revolución Industrial?", "¿Qué ideas proclamó la Revolución Francesa?", "¿Por qué estas revoluciones influyeron en el Río de la Plata?"],
    ["eZtmIClLJWM", "2U9WE3me1hM"],
    bib("Proverbios 21:1", "El corazón del rey en la mano de Dios", ["“Como los repartimientos de las aguas, Así está el corazón del rey en la mano de Jehová; A todo lo que quiere lo inclina” (Proverbios 21:1).",
        "En la historia hay revoluciones, guerras e inventos, y a veces parece que todo depende de los poderosos. Pero Dios sigue gobernando la historia."],
        "¿Qué te da tranquilidad de saber que Dios gobierna la historia, aun cuando hay grandes cambios?"))

S[24] = sem("La crisis de la Corona y las invasiones inglesas", "Las invasiones inglesas (1806 y 1807); la crisis de la monarquía española (1808); caso: los matrimonios en la colonia; repaso del capítulo 7",
    [("PS", 64, 67), ("YA", 216, 219)],
    ["En <strong>1806</strong> y <strong>1807</strong>, tropas inglesas atacaron Buenos Aires. El virrey Sobremonte huyó, pero los vecinos de la ciudad, junto con las milicias organizadas por <strong>Santiago de Liniers</strong>, "
     "los vencieron. Los criollos descubrieron que podían defenderse solos y formaron milicias, como el <strong>Regimiento de Patricios</strong>.",
     "En <strong>1808</strong>, Napoleón Bonaparte invadió España y tomó prisionero al rey Fernando VII. Se formaron juntas que gobernaban en su nombre. En América surgió una pregunta: "
     "si no hay rey, ¿quién debe gobernar? Esa crisis abrió el camino a la Revolución de Mayo."],
    ["1806 y 1807: las invasiones inglesas y la reconquista.", "Los criollos forman milicias.", "1808: Napoleón invade España y el rey queda preso."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de las invasiones inglesas y la crisis (págs. 216 a 219).",
     "Resolvé «Repasando, ando…» del capítulo 7 en el libro (pág. 67).",
     "<strong>Historieta:</strong> contá en seis cuadros la defensa de Buenos Aires en 1807.",
     "Agregá las invasiones y la crisis de 1808 a tu línea de tiempo.",
     "Resolvé la evaluación integradora del 2.º trimestre."],
    ["¿Qué pasó en 1806 y 1807? ¿Qué descubrieron los criollos?", "¿Qué ocurrió en España en 1808?", "¿Por qué la crisis de la Corona preparó la revolución?"],
    ["aPLUj1IXG_o", "h6Fzrr48gkw"],
    bib("Salmo 46:1-3", "Dios es nuestro amparo", ["“Dios es nuestro amparo y fortaleza, Nuestro pronto auxilio en las tribulaciones. Por tanto, no temeremos, aunque la tierra sea removida, Y se traspasen los montes al corazón del mar” (Salmo 46:1-2).",
        "Cuando todo parece inseguro, como en la crisis de 1808, el pueblo de Dios tiene un refugio que no cambia."],
        "¿Cuándo sentiste que las cosas cambiaban y no sabías qué iba a pasar? ¿Cómo te ayuda este salmo?"))

# Capítulo 8 · La Revolución de independencia (PS 68-77)
S[25] = sem("La Revolución de Mayo", "El Cabildo Abierto del 22 de mayo; la Primera Junta del 25 de mayo de 1810",
    [("PS", 68, 69), ("YA", 220, 224)],
    ["En mayo de 1810 llegó la noticia de que casi toda España estaba en manos de Napoleón. Los criollos pidieron un <strong>Cabildo Abierto</strong>, que se reunió el <strong>22 de mayo</strong> y decidió que el virrey Cisneros dejara el gobierno.",
     "El <strong>25 de mayo de 1810</strong> se formó la <strong>Primera Junta</strong> de gobierno, presidida por <strong>Cornelio Saavedra</strong>, con <strong>Mariano Moreno</strong> y <strong>Juan José Paso</strong> como secretarios, y "
     "<strong>Manuel Belgrano</strong>, Juan José Castelli, Manuel Alberti (un sacerdote), Miguel de Azcuénaga, Domingo Matheu y Juan Larrea como vocales. Así comenzó el primer gobierno patrio."],
    ["22 de mayo: Cabildo Abierto.", "25 de mayo de 1810: Primera Junta, presidida por Saavedra.", "Comienza el primer gobierno patrio."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de la Revolución de Mayo (págs. 220 a 224).",
     "<strong>Cuadro:</strong> los integrantes de la Primera Junta, su cargo y una característica de cada uno.",
     "<strong>Lección oral:</strong> contá, como si fueras un vecino de 1810, qué pasó en la plaza esa semana de mayo.",
     "<strong>Celebración en familia:</strong> preparen pastelitos o mazamorra, canten el Himno y lean juntos el relato de la semana de mayo."],
    ["¿Qué decidió el Cabildo Abierto del 22 de mayo?", "¿Quiénes formaron la Primera Junta?", "¿Por qué el 25 de mayo es una fecha patria?"],
    ["G5kFSnT59Aw", "xWfYUQ-ED8o"],
    bib("Proverbios 14:34", "La justicia engrandece a la nación", ["“La justicia engrandece a la nación; Mas el pecado es afrenta de las naciones” (Proverbios 14:34).",
        "Manuel Alberti, uno de los vocales de la Primera Junta, era sacerdote, y Belgrano era un hombre de fe. Muchos patriotas sabían que un país libre necesitaba también justicia y honestidad."],
        "¿Qué hace grande a una nación según este proverbio? ¿Cómo podemos aportar a eso?"))

S[26] = sem("La guerra revolucionaria y los primeros gobiernos", "Las expediciones militares; Belgrano y la bandera; la Junta Grande, los triunviratos y la Asamblea del año XIII; Artigas",
    [("PS", 70, 73), ("YA", 227, 231)],
    ["No todos aceptaron la Junta: hubo resistencia en Córdoba, el Alto Perú, Paraguay y Montevideo. La Junta envió <strong>expediciones militares</strong> y comenzó una larga guerra. "
     "El <strong>27 de febrero de 1812</strong>, a orillas del río Paraná, en Rosario, <strong>Manuel Belgrano</strong> hizo jurar por primera vez la <strong>bandera</strong> celeste y blanca.",
     "El gobierno cambió varias veces: la <strong>Junta Grande</strong> (1810), el <strong>Primer Triunvirato</strong> (1811) y el <strong>Segundo Triunvirato</strong> (1812). "
     "La <strong>Asamblea del año XIII</strong> declaró la libertad de vientres (los hijos de esclavizados nacerían libres), eliminó los títulos de nobleza y adoptó el Himno y el escudo. "
     "En la Banda Oriental, <strong>José Gervasio Artigas</strong> defendía la autonomía de las provincias."],
    ["1812: Belgrano crea y hace jurar la bandera.", "Junta Grande → Primer y Segundo Triunvirato.", "Asamblea del año XIII: libertad de vientres, Himno y escudo."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de los triunviratos, la bandera y la Asamblea (págs. 227 a 231).",
     "<strong>Biografía breve:</strong> escribí la biografía de Manuel Belgrano en diez líneas. Contá también que era un hombre de fe y que donó su premio para construir escuelas.",
     "<strong>Cuadro comparativo:</strong> Junta Grande, Primer Triunvirato, Segundo Triunvirato y Asamblea del año XIII: año · integrantes · qué hizo.",
     "Agregá estos hechos a tu línea de tiempo."],
    ["¿Dónde y cuándo se juró por primera vez la bandera?", "¿Qué decidió la Asamblea del año XIII?", "¿Qué defendía Artigas?"],
    ["FD3lQFNhE9Y", "kLYl-lO6Yrs"],
    bib("Salmo 20:5", "Alzaremos pendón en el nombre de Dios", ["“Nosotros nos alegraremos en tu salvación, Y alzaremos pendón en el nombre de nuestro Dios” (Salmo 20:5).",
        "Una bandera une a un pueblo y le da identidad. Los hijos de Dios tienen además otra bandera: “Jehová-nisi”, que significa «Jehová es mi estandarte» (Éxodo 17:15)."],
        "¿Qué significa que Dios es nuestra bandera?"))

S[27] = sem("La independencia y el Plan Continental", "El Congreso de Tucumán y la Declaración de la Independencia (1816); Güemes; San Martín y el cruce de los Andes",
    [("PS", 74, 75), ("YA", 232, 241)],
    ["En 1816 la situación era difícil: en Europa había vuelto el rey Fernando VII y quería recuperar sus colonias. Los diputados de las provincias se reunieron en el <strong>Congreso de Tucumán</strong> "
     "y el <strong>9 de julio de 1816</strong> declararon la <strong>independencia</strong> de las Provincias Unidas en Sud América, libres de España «y de toda otra dominación extranjera».",
     "En el norte, <strong>Martín Miguel de Güemes</strong> y sus gauchos defendían la frontera. <strong>José de San Martín</strong> preparó en Mendoza el <strong>Ejército de los Andes</strong> con el <strong>Plan Continental</strong>: "
     "cruzar la cordillera, liberar Chile (1817-1818) y llegar por mar a Lima, en el Perú (1821), el centro del poder español."],
    ["9 de julio de 1816: Declaración de la Independencia en Tucumán.", "Güemes defiende el norte.", "San Martín: cruce de los Andes → Chile → Perú."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de la independencia y San Martín (págs. 232 a 241).",
     "<strong>Mapa:</strong> dibujá el recorrido del Ejército de los Andes desde Mendoza hasta Santiago de Chile y desde Valparaíso hasta Lima.",
     "Leé las <strong>Máximas de San Martín para su hija Merceditas</strong> y elegí tres para copiar en la carpeta.",
     "<strong>Lección oral:</strong> contá el cruce de los Andes: cuántos soldados, qué llevaban, cuánto tardaron, qué dificultades tuvieron."],
    ["¿Qué se declaró el 9 de julio de 1816? ¿Dónde?", "¿En qué consistía el Plan Continental?", "¿Qué hizo Güemes?"],
    ["9wxfeUd4BGw", "5hJLIAE8I3E"],
    bib("Juan 8:31-36", "La verdadera libertad", ["Jesús dijo: “Conoceréis la verdad, y la verdad os hará libres. […] Todo aquel que hace pecado, esclavo es del pecado. […] Así que, si el Hijo os libertare, seréis verdaderamente libres” (Juan 8:32, 34, 36).",
        "La independencia de 1816 nos hizo libres de otro país. Pero hay una libertad más profunda: la que da Jesús, que nos libra del pecado."],
        "¿Qué diferencia hay entre la libertad de un país y la libertad que da Jesús?"))

S[28] = sem("Caso: las mujeres en la revolución", "Caso: la participación de las mujeres; repaso del capítulo 8 y evaluación de bloque 3",
    [("PS", 76, 77), ("CS", 13, 14)],
    ["Las mujeres tuvieron un papel muy importante en la revolución y en las guerras. <strong>Juana Azurduy</strong> peleó en el Alto Perú y llegó a ser teniente coronel. "
     "<strong>María Remedios del Valle</strong>, llamada «Madre de la Patria», acompañó al ejército de Belgrano y curó a los heridos. "
     "Las mujeres mendocinas donaron sus joyas para el Ejército de los Andes y cosieron uniformes. <strong>Mariquita Sánchez de Thompson</strong> reunía en su casa a los patriotas.",
     "Muchas otras mujeres, cuyos nombres no conocemos, cuidaron los campos y las familias mientras los hombres estaban en la guerra."],
    ["Juana Azurduy: peleó en el Alto Perú.", "María Remedios del Valle: «Madre de la Patria».", "Las mendocinas donaron sus joyas al Ejército de los Andes."],
    [CARP + "resolvé la «Evaluación de bloque 3» (capítulos 7 y 8, págs. 13 y 14).",
     "Resolvé «Repasando, ando…» del capítulo 8 en el libro (pág. 77).",
     "<strong>Galería de mujeres:</strong> armá fichas con la imagen, el nombre y lo que hizo cada una de las mujeres de la revolución.",
     "<strong>Entrevista:</strong> preguntale a tu mamá o a tu abuela qué mujer de la familia admira y por qué. Escribí su historia.",
     "Resolvé la evaluación mensual."],
    ["¿Qué hizo Juana Azurduy?", "¿Por qué a María Remedios del Valle la llamaron «Madre de la Patria»?", "¿Cómo ayudaron las mujeres al Ejército de los Andes?"],
    ["XTLISkbWFmI", "SmJEmgYTb7o"],
    bib("Jueces 4:4-9; Proverbios 31:10-31", "Mujeres valientes", ["En tiempos difíciles, Débora, profetisa y jueza de Israel, animó a Barac a defender al pueblo y fue con él a la batalla (Jueces 4). Proverbios 31 alaba a la mujer que “se ciñe de fuerza” y “alarga su mano al necesitado” (Proverbios 31:17, 20).",
        "La Biblia muestra muchas mujeres valientes que sirvieron a Dios y a su pueblo."],
        "¿Qué mujer de la Biblia o de la historia admirás? ¿Por qué?"))

# Capítulo 9 · Las autonomías provinciales (PS 78-85)
S[29] = sem("Unitarios, federales y autonomías provinciales", "La caída del Directorio (1820); unitarios y federales; los caudillos; las provincias autónomas y sus economías",
    [("PS", 78, 81), ("CS", 7, 8), ("YA", 245, 251)],
    ["Después de la independencia, hubo grandes desacuerdos sobre cómo organizar el país. Los <strong>unitarios</strong> querían un gobierno central fuerte con sede en Buenos Aires; "
     "los <strong>federales</strong> querían que cada provincia tuviera su propio gobierno y que las decisiones se tomaran entre todas.",
     "En <strong>1820</strong> cayó el gobierno central (el Directorio) y cada provincia pasó a gobernarse sola: comenzó la época de las <strong>autonomías provinciales</strong>. "
     "Muchas provincias eran dirigidas por <strong>caudillos</strong>, jefes con gran apoyo popular, como Estanislao López en Santa Fe, Francisco Ramírez en Entre Ríos o Facundo Quiroga en La Rioja. "
     "Cada región tenía su propia economía: ganadería en el litoral, tejidos y vinos en el interior."],
    ["Unitarios: gobierno central fuerte · federales: autonomía de las provincias.", "1820: caída del Directorio y autonomías provinciales.", "Caudillos: jefes con apoyo popular."],
    [CARP + "resolvé el «Mapa 3 · Las economías regionales hacia 1820» (págs. 7 y 8).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de las provincias y los caudillos (págs. 245 a 251).",
     "<strong>Cuadro comparativo:</strong> unitarios y federales: qué querían · dónde tenían más apoyo · principales figuras.",
     "<strong>Debate en familia:</strong> uno defiende la postura unitaria y otro la federal. ¿Qué ventajas y riesgos tenía cada una?"],
    ["¿Qué querían los unitarios y qué querían los federales?", "¿Qué pasó en 1820?", "¿Qué era un caudillo? Nombrá dos."],
    ["NW2XW4cMRXQ", "LkrM2EBdd3M"],
    bib("Marcos 3:24-25", "Una casa dividida", ["Jesús dijo: “Si un reino está dividido contra sí mismo, tal reino no puede permanecer. Y si una casa está dividida contra sí misma, tal casa no puede permanecer” (Marcos 3:24-25).",
        "Las peleas entre unitarios y federales causaron muchas guerras y sufrimiento. La unidad no significa pensar todos igual, sino buscar juntos el bien común."],
        "¿Cómo resuelven en tu familia los desacuerdos? ¿Qué nos enseña Jesús sobre la unidad?"))

S[30] = sem("El Congreso de 1824 y la guerra con el Brasil", "El intento de organizar el país; Rivadavia presidente; la guerra con el Brasil; caso: el ganado y la tierra; repaso del capítulo 9",
    [("PS", 82, 85)],
    ["En <strong>1824</strong> se reunió un <strong>Congreso</strong> para organizar el país. En 1826 nombró presidente a <strong>Bernardino Rivadavia</strong> y dictó una constitución unitaria, que las provincias rechazaron. "
     "Al mismo tiempo, hubo una <strong>guerra con el Imperio del Brasil</strong> (1825-1828) por la Banda Oriental. Al terminar, la Banda Oriental se convirtió en un país independiente: el <strong>Uruguay</strong>.",
     "En esos años, la cría de <strong>ganado</strong> vacuno para exportar cueros y carne salada creció mucho en Buenos Aires. Los estancieros ocuparon cada vez más tierras, y eso trajo conflictos con los pueblos originarios."],
    ["1824-1827: Congreso, Rivadavia y constitución unitaria rechazada.", "1825-1828: guerra con el Brasil → nace el Uruguay.", "Crecen las estancias ganaderas."],
    ["Resolvé «Repasando, ando…» del capítulo 9 en el libro (pág. 85).",
     "<strong>Línea de tiempo:</strong> agregá los hechos de 1820 a 1828.",
     "<strong>Trabajo práctico:</strong> investigá cómo era una estancia de esa época: qué se producía, quiénes trabajaban, cómo eran el saladero y la vida del gaucho. Presentalo con dibujos.",
     "<strong>Lección oral:</strong> contá cómo nació el Uruguay."],
    ["¿Qué intentó hacer el Congreso de 1824? ¿Por qué fracasó?", "¿Cómo terminó la guerra con el Brasil?", "¿Qué se producía en las estancias?"],
    ["IJ-B2olJbr0", "gRAfn8yJQxA"],
    bib("Santiago 4:1-2", "¿De dónde vienen las guerras?", ["Santiago pregunta: “¿De dónde vienen las guerras y los pleitos entre vosotros? ¿No es de vuestras pasiones, las cuales combaten en vuestros miembros? Codiciáis, y no tenéis; matáis y ardéis de envidia” (Santiago 4:1-2).",
        "Detrás de muchas guerras de la historia hay codicia, orgullo y deseo de poder. Jesús vino a cambiar el corazón de las personas."],
        "¿Qué dice Santiago sobre el origen de las peleas? ¿Cómo se aplica a nuestras peleas de todos los días?"))

# Capítulo 10 · La Confederación rosista (PS 86-95)
S[31] = sem("Juan Manuel de Rosas", "Los dos gobiernos de Rosas (1829-1832 y 1835-1852); la Confederación Argentina; economía y sociedad",
    [("PS", 86, 91), ("YA", 252, 255)],
    ["<strong>Juan Manuel de Rosas</strong> era un estanciero federal de Buenos Aires. Fue gobernador entre <strong>1829 y 1832</strong> y otra vez desde <strong>1835 hasta 1852</strong>, esta vez con la <strong>suma del poder público</strong>: "
     "tenía en sus manos todos los poderes. Las provincias formaban la <strong>Confederación Argentina</strong> y le delegaban las relaciones exteriores.",
     "Rosas fue defendido por muchos como «Restaurador de las Leyes» y criticado por otros porque persiguió a sus opositores, que tuvieron que exiliarse. "
     "Defendió la soberanía frente a Francia e Inglaterra en la <strong>Vuelta de Obligado</strong> (1845). La economía se basaba en la ganadería, y la Aduana de Buenos Aires concentraba los ingresos."],
    ["Rosas: gobernador 1829-1832 y 1835-1852.", "Suma del poder público · Confederación Argentina.", "Vuelta de Obligado (1845): defensa de la soberanía."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de la época de Rosas (págs. 252 a 255).",
     "<strong>Cuadro de dos columnas:</strong> lo que sus partidarios valoraban de Rosas y lo que le criticaban sus opositores. Escribí tu opinión al final.",
     "<strong>Fuentes:</strong> buscá un retrato de Rosas y la imagen de un objeto de la época (una divisa punzó, un abanico). ¿Qué información nos dan?",
     "Agregá los gobiernos de Rosas y la Vuelta de Obligado a la línea de tiempo."],
    ["¿Qué significa «suma del poder público»?", "¿Qué fue la Vuelta de Obligado?", "¿Por qué Rosas fue tan admirado y tan criticado?"],
    ["-G78sDT7RLc", "rGz648jtfRg"],
    bib("Marcos 10:42-45", "El que quiera ser grande, sea servidor", ["Jesús dijo: “Sabéis que los que son tenidos por gobernantes de las naciones se enseñorean de ellas […]. Pero no será así entre vosotros, sino que el que quiera hacerse grande entre vosotros será vuestro servidor; […] porque el Hijo del Hombre no vino para ser servido, sino para servir” (Marcos 10:42-45).",
        "Jesús, el Rey de reyes, nos enseñó otra manera de usar el poder: sirviendo."],
        "¿Qué diferencia hay entre mandar sobre los demás y servirlos? ¿Cómo podés servir en tu casa?"))

S[32] = sem("La caída de Rosas y repaso final", "Urquiza y la batalla de Caseros (1852); caso: la moda y la política; evaluación de bloque 4 y repaso del año",
    [("PS", 92, 95), ("CS", 15, 16)],
    ["Con los años, varias provincias se opusieron a que Buenos Aires concentrara el poder y los ingresos de la Aduana. En <strong>1851</strong>, <strong>Justo José de Urquiza</strong>, gobernador de Entre Ríos, se levantó contra Rosas, "
     "y el <strong>3 de febrero de 1852</strong> lo venció en la <strong>batalla de Caseros</strong>. Rosas se exilió en Inglaterra. Al año siguiente se sancionó la <strong>Constitución Nacional de 1853</strong>.",
     "En la época de Rosas, la política se mostraba hasta en la ropa: los federales usaban la <strong>divisa punzó</strong> (roja) y el color celeste se asociaba a los unitarios. "
     "Así terminamos el recorrido del año: del Virreinato a la organización de la Nación."],
    ["1852: batalla de Caseros, Urquiza vence a Rosas.", "1853: Constitución Nacional.", "Divisa punzó: el rojo federal."],
    [CARP + "resolvé la «Evaluación de bloque 4» (capítulos 9 y 10, págs. 15 y 16).",
     "Resolvé «Repasando, ando…» del capítulo 10 en el libro (pág. 95).",
     "<strong>Línea de tiempo terminada:</strong> completala hasta 1853 y presentala a la familia como cierre del año.",
     "<strong>Museo en casa:</strong> elegí tus mejores trabajos del año (mapas, maqueta, folleto, entrevistas) y armá una muestra.",
     "Resolvé la evaluación integradora anual."],
    ["¿Quién venció a Rosas y en qué batalla?", "¿Qué se sancionó en 1853?", "¿Qué hecho de la historia de este año te pareció más importante? ¿Por qué?"],
    ["Dh9I-GVSIzs", "tFwta9hMKg8"],
    bib("Daniel 2:20-22", "Él muda los tiempos", ["Daniel alabó a Dios diciendo: “Sea bendito el nombre de Dios de siglos en siglos, porque suyos son el poder y la sabiduría. Él muda los tiempos y las edades; quita reyes, y pone reyes; da la sabiduría a los sabios” (Daniel 2:20-21).",
        "Virreyes, juntas, triunviros, directores y gobernadores pasaron. Dios sigue siendo el Señor de la historia, y su reino no tiene fin."],
        "Mirando todo lo que estudiaste este año, ¿qué aprendiste sobre cómo Dios gobierna la historia?"))

IMAGENES = {
    1: ("Argentina (including claimed territories, orthographic projection).svg", "La Argentina en el globo terráqueo", "La <strong>República Argentina</strong> en el planeta: su territorio americano, las islas del Atlántico Sur y el sector antártico."),
    4: ("Casa Rosada, Buenos Aires, Argentina.jpg", "La Casa Rosada", "La <strong>Casa Rosada</strong>, en Buenos Aires: allí trabaja el presidente, que ejerce el Poder Ejecutivo."),
    8: ("Aconcagua 13.JPG", "El Aconcagua", "El <strong>Aconcagua</strong>, en Mendoza: con 6.960 m, es la montaña más alta de América."),
    10: ("Esteros del Ibera Laguna.JPG", "Los esteros del Iberá", "Los <strong>esteros del Iberá</strong>, en Corrientes: lagunas y bañados donde viven carpinchos, yacarés y ciervos de los pantanos."),
    11: ("Perito Moreno Glacier Patagonia Argentina Luca Galuzzi 2005.JPG", "El glaciar Perito Moreno", "El glaciar <strong>Perito Moreno</strong>, en el Parque Nacional Los Glaciares (Santa Cruz)."),
    16: ("Vineyards and the Andes, Maipu, Mendoza.jpg", "Viñedos en Mendoza", "<strong>Viñedos</strong> regados al pie de los Andes, en Mendoza: el comienzo del circuito de la vid."),
    18: ("Cosecha de la manzana en Allen, Alto Valle del Río Negro 01.jpg", "Cosecha de manzanas en el Alto Valle", "<strong>Cosecha de manzanas</strong> en Allen, en el Alto Valle del río Negro."),
    22: ("Cerro Rico over Potosí, Bolivia.jpg", "El Cerro Rico de Potosí", "El <strong>Cerro Rico de Potosí</strong>: su plata fue la gran riqueza del Virreinato del Río de la Plata."),
    25: ("Cabildo of Buenos Aires - tower.jpg", "El Cabildo de Buenos Aires", "El <strong>Cabildo</strong> de Buenos Aires, donde se reunió el Cabildo Abierto del 22 de mayo de 1810."),
    27: ("Casa historica Tucuman.jpg", "La Casa Histórica de Tucumán", "La <strong>Casa Histórica</strong> de Tucumán, donde se declaró la independencia el 9 de julio de 1816."),
    31: ("Raymond Monvoisin - Retrato de Juan Manuel de Rosas, 1842.jpg", "Retrato de Juan Manuel de Rosas", "<strong>Juan Manuel de Rosas</strong>, retratado por Raymond Monvoisin en 1842. Un retrato también es una fuente histórica."),
}
SEMANAS = S
for _n, _img in IMAGENES.items():
    S[_n]["imagen"] = _img


EVALUACIONES = {
    4: dict(tipo="mensual", n=1, titulo="Evaluación mensual 1", semanas=(1, 4),
        consignas=["<strong>Ubicación:</strong> ¿en qué hemisferios y en qué continente está la Argentina? Nombrá los países limítrofes.",
                   "<strong>Territorio:</strong> ¿qué significa que el territorio argentino es bicontinental?",
                   "<strong>Límite y frontera:</strong> explicá la diferencia con un ejemplo.",
                   "<strong>Límites con Chile:</strong> ¿qué recuerda el Cristo Redentor de los Andes?",
                   "<strong>Estado:</strong> nombrá los tres poderes y qué hace cada uno.",
                   "<strong>Mapa:</strong> en un mapa político, ubicá tu provincia, su capital y las provincias vecinas.",
                   "<strong>Mirada bíblica:</strong> según Hechos 17:26-27, ¿para qué fijó Dios los límites de los pueblos?"],
        claves=["Sur y occidental · América del Sur · Chile, Bolivia, Paraguay, Brasil y Uruguay.", "Que tiene territorio en América, islas en el Atlántico Sur y un sector en la Antártida.",
                "Límite: línea acordada · frontera: franja de encuentro a ambos lados.", "La paz entre la Argentina y Chile después del laudo de 1902.",
                "Legislativo: hace las leyes · Ejecutivo: las aplica · Judicial: juzga.", "Se valora la ubicación correcta y las referencias.", "Para que los pueblos busquen a Dios."]),
    8: dict(tipo="mensual", n=2, titulo="Evaluación mensual 2", semanas=(5, 8),
        consignas=["<strong>Niveles de gobierno:</strong> completá un cuadro: nacional, provincial y municipal · quién gobierna · una tarea.",
                   "<strong>Democracia:</strong> ¿cómo es el voto en la Argentina? ¿Desde cuándo votan las mujeres?",
                   "<strong>Derechos y deberes:</strong> escribí dos derechos y dos deberes de los habitantes.",
                   "<strong>Caso Atuel:</strong> ¿cuál es el conflicto y quién intervino?",
                   "<strong>Relieve y ríos:</strong> nombrá cuatro formas del relieve argentino y los ríos de la cuenca del Plata.",
                   "📒 <strong>Carpeta de Polimanual:</strong> si no lo hiciste, completá la parte de los capítulos 1 y 2 de la «Evaluación de bloque 1» (págs. 9 y 10).",
                   "<strong>Mirada bíblica:</strong> ¿qué nos pide Pablo en 1 Timoteo 2:1-2 sobre los gobernantes?"],
        claves=["Presidente / gobernador / intendente · defensa y moneda / su constitución y escuelas / calles, luz y residuos (ejemplos).", "Universal, secreto y obligatorio · desde 1951.",
                "Por ejemplo: aprender, trabajar · cumplir las leyes, cuidar lo público.", "Mendoza usa el agua del río y no llega a La Pampa · la Corte Suprema.",
                "Cordillera, Puna, sierras, mesetas, llanuras · Paraná, Uruguay y Paraguay.", "Se corrige con los capítulos 1 y 2 del libro de Polimanual.", "Que oremos por ellos."]),
    12: dict(tipo="trimestral", n=3, titulo="Integradora del 1.er trimestre", semanas=(1, 12),
        consignas=["<strong>Mapa integrador:</strong> en un mapa de la Argentina, ubicá la cordillera de los Andes, el Aconcagua, la Puna, la llanura pampeana, la meseta patagónica, los ríos Paraná y Uruguay, y las Islas Malvinas.",
                   "<strong>Organización política:</strong> explicá qué significa que la Argentina sea representativa, republicana y federal.",
                   "<strong>Climas:</strong> ¿por qué hace frío en Ushuaia y también en la Puna? Usá los factores del clima.",
                   "<strong>Ecorregiones:</strong> armá un cuadro comparativo de tres ecorregiones: clima · vegetación · un animal.",
                   "<strong>Áreas protegidas:</strong> ¿para qué sirven? Nombrá dos parques nacionales.",
                   "<strong>Ambientes:</strong> da un ejemplo de cómo la sociedad transformó la naturaleza.",
                   "<strong>Lección oral:</strong> presentá a la familia tu maqueta del relieve o tu folleto de un parque nacional.",
                   "<strong>Mirada bíblica:</strong> ¿qué tarea le dio Dios al ser humano en Génesis 2:15? ¿Cómo la cumplimos hoy?"],
        claves=["Se valora la ubicación correcta y las referencias.", "Elige representantes · divide el poder en tres · las provincias tienen gobierno propio.",
                "Ushuaia por la latitud (está muy al sur) · la Puna por la altura.", "Por ejemplo: selva cálida y húmeda, árboles altos, yaguareté; Puna fría y seca, pastos duros, vicuña; pampa templada, pastizales, ñandú.",
                "Proteger la naturaleza y el patrimonio · por ejemplo Nahuel Huapi e Iguazú.", "Por ejemplo, los oasis de riego de Mendoza o una represa.",
                "Se valora la claridad y el uso de vocabulario.", "Labrar y guardar la tierra: trabajarla y cuidarla."]),
    16: dict(tipo="mensual", n=4, titulo="Evaluación mensual 4", semanas=(13, 16),
        consignas=["<strong>Recursos:</strong> clasificá en renovables y no renovables: petróleo, bosque, agua, cobre, peces, gas.",
                   "<strong>Sustentabilidad:</strong> ¿qué significa usar un recurso de manera sustentable? Da un ejemplo.",
                   "<strong>Desertificación:</strong> nombrá dos causas y dos soluciones.",
                   "<strong>Actividades primarias:</strong> ¿qué se produce en la región pampeana? Nombrá dos cultivos regionales y su provincia.",
                   "<strong>Circuito productivo:</strong> dibujá las etapas del circuito de la vid.",
                   "<strong>Mirada bíblica:</strong> ¿qué enseñó Jesús con la imagen de la vid y los pámpanos?"],
        claves=["Renovables: bosque, agua, peces · no renovables: petróleo, cobre, gas.", "Usarlo hoy sin agotarlo para el futuro · por ejemplo, respetar las vedas de pesca.",
                "Sobrepastoreo, tala, mal riego · rotación, reforestación, buen uso del agua.", "Soja, trigo, maíz, girasol y ganado · por ejemplo vid en Mendoza, caña de azúcar en Tucumán, yerba en Misiones.",
                "Viñedo (agraria) → bodega (industrial) → comercio y consumo.", "Que necesitamos estar unidos a Él para dar fruto."]),
    20: dict(tipo="mensual", n=5, titulo="Evaluación mensual 5", semanas=(17, 20),
        consignas=["<strong>Otras actividades primarias:</strong> completá: la pesca se hace en… · el litio se extrae en… · Vaca Muerta está en…",
                   "<strong>Alto Valle:</strong> ¿qué hizo posible cultivar frutas en una meseta árida?",
                   "<strong>Ciudades:</strong> ¿qué es un área metropolitana? Nombrá la más grande del país.",
                   "<strong>Calidad de vida:</strong> nombrá cuatro servicios que mejoran la calidad de vida en una ciudad.",
                   "<strong>Cuadro comparativo:</strong> espacio rural y espacio urbano: población · actividades · paisaje.",
                   "<strong>Mirada bíblica:</strong> ¿qué les pidió Dios a los israelitas en Babilonia (Jeremías 29:7)?"],
        claves=["El Mar Argentino · la Puna · Neuquén.", "La obra de riego con agua de los ríos Neuquén, Limay y Negro.", "Una ciudad unida con las localidades vecinas · el AMBA.",
                "Por ejemplo: agua potable, cloacas, transporte, salud, espacios verdes.", "Rural: dispersa, actividades primarias, campos · urbano: concentrada, industria y servicios, edificios.",
                "Que procuraran la paz de la ciudad y oraran por ella."]),
    24: dict(tipo="trimestral", n=6, titulo="Integradora del 2.º trimestre", semanas=(13, 24),
        consignas=["<strong>Actividades económicas:</strong> clasificá en primaria, secundaria o terciaria: cosechar trigo, fabricar fideos, venderlos en el almacén, transportarlos en camión.",
                   "<strong>Circuito productivo:</strong> describí el circuito de un alimento de tu casa con sus tres etapas.",
                   "<strong>Espacios públicos:</strong> ¿por qué son importantes en una ciudad?",
                   "<strong>Virreinato:</strong> ¿cuándo se creó, cuál era su capital y qué riqueza tenía?",
                   "<strong>Revoluciones:</strong> armá un cuadro comparativo de la Revolución Industrial y la Revolución Francesa: dónde · cuándo · qué cambió.",
                   "<strong>Invasiones inglesas:</strong> ¿qué pasó en 1806 y 1807 y qué consecuencias tuvo para los criollos?",
                   "<strong>Línea de tiempo:</strong> ordená: Revolución Francesa · creación del Virreinato · invasiones inglesas · Napoleón invade España.",
                   "<strong>Mirada bíblica:</strong> ¿qué enseña Gálatas 3:28 sobre la división de la sociedad colonial?"],
        claves=["Primaria · secundaria · terciaria · terciaria.", "Etapa agraria → industrial → comercial (ejemplo personal).", "Porque son de todos: lugar de encuentro, juego y descanso; mejoran la calidad de vida.",
                "1776 · Buenos Aires · la plata de Potosí.", "Industrial: Inglaterra, fines del siglo XVIII, máquinas y fábricas · Francesa: 1789, fin del poder absoluto, libertad e igualdad ante la ley.",
                "Los ingleses atacaron Buenos Aires y fueron vencidos · los criollos se organizaron en milicias y vieron que podían defenderse solos.",
                "1776 Virreinato → 1789 Revolución Francesa → 1806-1807 invasiones → 1808 Napoleón invade España.", "Que todas las personas tienen el mismo valor ante Dios."]),
    28: dict(tipo="mensual", n=7, titulo="Evaluación mensual 7", semanas=(25, 28),
        consignas=["<strong>Revolución de Mayo:</strong> ¿qué pasó el 22 y el 25 de mayo de 1810? ¿Quién presidió la Primera Junta?",
                   "<strong>Bandera:</strong> ¿quién creó la bandera y dónde la hizo jurar por primera vez?",
                   "<strong>Asamblea del año XIII:</strong> nombrá dos de sus decisiones.",
                   "<strong>Independencia:</strong> ¿qué se declaró el 9 de julio de 1816 y dónde?",
                   "<strong>Plan Continental:</strong> explicá las tres etapas del plan de San Martín.",
                   "<strong>Mujeres de la revolución:</strong> elegí una y contá qué hizo.",
                   "<strong>Mirada bíblica:</strong> según Juan 8:36, ¿cuál es la verdadera libertad?"],
        claves=["22: Cabildo Abierto, se destituye al virrey · 25: Primera Junta · Cornelio Saavedra.", "Manuel Belgrano · en Rosario, a orillas del Paraná, el 27 de febrero de 1812.",
                "Libertad de vientres, fin de los títulos de nobleza, Himno y escudo.", "La independencia de las Provincias Unidas en Sud América · en Tucumán.",
                "Cruzar los Andes · liberar Chile · llegar por mar a Lima.", "Por ejemplo: Juana Azurduy peleó en el Alto Perú.", "La que da Jesús, que nos libra del pecado."]),
    32: dict(tipo="anual", n=8, titulo="Integradora anual", semanas=(1, 32),
        consignas=["<strong>Territorio:</strong> describí la ubicación de la Argentina y su organización en provincias.",
                   "<strong>Gobierno:</strong> explicá la forma de gobierno representativa, republicana y federal y los tres niveles de gobierno.",
                   "<strong>Naturaleza:</strong> elegí una ecorregión y describí su relieve, clima, flora y fauna.",
                   "<strong>Economía:</strong> explicá un circuito productivo y clasificá sus etapas en primaria, secundaria y terciaria.",
                   "<strong>Ciudades:</strong> nombrá dos problemas urbanos y una propuesta para mejorarlos.",
                   "<strong>Historia, línea de tiempo:</strong> ordená: Caseros · Revolución de Mayo · Virreinato · independencia · invasiones inglesas · caída del Directorio · Constitución.",
                   "<strong>Unitarios y federales:</strong> armá un cuadro comparativo.",
                   "<strong>Rosas:</strong> ¿cuándo gobernó, qué poderes tuvo y quién lo venció?",
                   "📒 <strong>Carpeta de Polimanual:</strong> si no lo hiciste, resolvé la «Evaluación de bloque 4» (págs. 15 y 16).",
                   "<strong>Mirada bíblica:</strong> según Daniel 2:21, ¿quién gobierna la historia? ¿Qué te enseñó eso este año?"],
        claves=["Sur de América del Sur, territorio bicontinental · 23 provincias y la Ciudad Autónoma de Buenos Aires.",
                "Elige representantes · divide el poder en Legislativo, Ejecutivo y Judicial · provincias autónomas · nacional, provincial y municipal.",
                "Respuesta según la ecorregión elegida.", "Por ejemplo, soja: campo (primaria) → aceitera (secundaria) → puerto y comercio (terciaria).",
                "Por ejemplo: tránsito, contaminación · más transporte público, cuidar los espacios verdes.",
                "1776 Virreinato → 1806-1807 invasiones → 1810 Revolución de Mayo → 1816 independencia → 1820 caída del Directorio → 1852 Caseros → 1853 Constitución.",
                "Unitarios: gobierno central en Buenos Aires · federales: autonomía de las provincias.", "1829-1832 y 1835-1852 · la suma del poder público · Urquiza, en Caseros.",
                "Se corrige con los capítulos 9 y 10 del libro de Polimanual.", "Dios · respuesta personal."]),
}
