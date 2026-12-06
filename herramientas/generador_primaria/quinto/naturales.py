"""Ciencias Naturales · 5.º grado · 32 semanas (datos para generar.py).

Libros: PN = Polimanual Miniaturas 5 · Ciencias Naturales, libro de estudio (PDF = impresa + 2), 8 capítulos:
1 Nutrición 6-19 · 2 Alimentos 20-31 · 3 Ambientes acuáticos 32-43 · 4 Hidrósfera 44-53 · 5 Mezclas 54-63 · 6 Luz 64-75 ·
7 Sonido 76-85 · 8 Fuerzas 86-95 (cada capítulo cierra con una técnica de estudio y «Repasando, ando…») ·
CN = Polimanual Miniaturas 5 · Carpeta de actividades de Ciencias Naturales (PDF = +2): experiencias de los caps. 1 a 7
(saliva 3-4, lípidos 5-6, ambiente acuático 7-8, filtro de agua 9-10, torre de líquidos 11-12, refracción 13-14,
sonido con percha 15-16) · Evaluaciones de bloque EB1 17-18 (caps. 1-2), EB2 19-20 (3-4), EB3 21-22 (5-6), EB4 23-24 (7-8) ·
YA = Yo amo aprender 5 (PDF = +3), páginas de Naturales 286-360, como complemento. El bloque «La Luna» (semanas 16 a 18),
que pide el Diseño Curricular y no está en Polimanual, sigue a YA 330-343.
Citas bíblicas: Reina-Valera 1960.
"""

MATERIA = dict(
    clave="naturales", archivo="naturales.html", nombre="Ciencias Naturales", icono="🔬",
    titulo="Ciencias Naturales 5", hero_h1="Investigar la creación de Dios",
    hero_p="La nutrición y los alimentos, los ambientes acuáticos y el agua del planeta, las mezclas, la Luna, la luz, el sonido y las fuerzas: un año para observar, experimentar y asombrarnos con la obra del Creador.",
    deco="🔬🌊🔭",
    paleta=[("#40c057", "#ebfbee"), ("#4dabf7", "#e7f5ff"), ("#ff922b", "#fff4e6"), ("#9775fa", "#f3f0ff"), ("#ff6b6b", "#ffe3e3")],
    intro_texto=[
        "Este año vamos a descubrir cómo nuestro cuerpo aprovecha los alimentos, qué comer para estar sanos, cómo son los ambientes acuáticos y sus seres vivos, "
        "dónde está el agua del planeta, cómo se forman y se separan las mezclas, cómo es la Luna y por qué cambia, y cómo se comportan la luz, el sonido y las fuerzas.",
        "Los científicos observan, se preguntan, experimentan y sacan conclusiones. Muchos de los grandes científicos de la historia, como Kepler, Newton o Pasteur, "
        "creían en Dios y decían que investigar la naturaleza era «pensar los pensamientos de Dios después de Él». Cada experimento es una oportunidad para asombrarnos del Creador.",
    ],
    rutina=("<p>El año tiene <strong>32 semanas</strong>. En Ciencias Naturales conviene trabajar <strong>tres o cuatro veces por semana</strong> (40 a 60 minutos):</p>\n<ol>\n"
            "<li><strong>Primer día:</strong> leer «📖 Para leer» y las páginas del <strong>libro de estudio</strong>; mirar el video.</li>\n"
            "<li><strong>Segundo día:</strong> hacer la <strong>experiencia</strong> de la <strong>carpeta de actividades de Polimanual</strong> o la de «✏️ Actividades», siempre con un adulto.</li>\n"
            "<li><strong>Tercer día:</strong> resolver las páginas de <em>Yo amo aprender 5</em> y los cuadros, collages, entrevistas y trabajos prácticos.</li>\n"
            "<li><strong>Cuarto día:</strong> responder «📝 Para escribir en la carpeta», dar la <strong>lección oral</strong> y conversar la «🕊️ Mirada bíblica».</li>\n</ol>\n"
            "<p>Tené un <strong>cuaderno de ciencias</strong> para registrar cada experiencia: pregunta · hipótesis (lo que creo que va a pasar) · materiales · procedimiento · resultados · conclusión. "
            "Los experimentos con fuego, cuchillos, vidrio o productos de limpieza se hacen <strong>siempre con un adulto</strong>.</p>"),
    anteojos=["La creación ordenada, sabia y hermosa, que muestra el poder y la bondad de Dios",
              "El descuido del cuerpo y de la creación, la contaminación y el desperdicio",
              "Jesús, por quien fueron creadas todas las cosas y que tiene poder sobre el viento y el mar",
              "Cuidar el cuerpo como templo, cuidar el agua y el ambiente, investigar con humildad y asombro"],
    unidades=[
        dict(id="u1", titulo="Nuestro cuerpo y los alimentos", corto="Nutrición y alimentos",
             resumen="La función de nutrición: sistemas digestivo, circulatorio, respiratorio y excretor; la nutrición en otros seres vivos; los nutrientes, la información nutricional, la alimentación equilibrada y la conservación de los alimentos.",
             versiculo=("Te alabaré; porque formidables, maravillosas son tus obras; Estoy maravillado, Y mi alma lo sabe muy bien", "Salmo 139:14"),
             semanas=list(range(1, 9))),
        dict(id="u2", titulo="El agua y la vida", corto="Agua y ambientes acuáticos",
             resumen="Los ambientes acuáticos y de transición; algas, plantas y animales acuáticos; el agua en la Tierra, el ciclo del agua, sus efectos en el paisaje y el agua como recurso.",
             versiculo=("Él es el que envía las fuentes por los arroyos; Van entre los montes", "Salmo 104:10"),
             semanas=list(range(9, 16))),
        dict(id="u3", titulo="La Luna y las mezclas", corto="Luna y mezclas",
             resumen="La Luna: características, movimientos, fases, eclipses, mareas y exploración; las mezclas homogéneas y heterogéneas y los métodos de separación.",
             versiculo=("Hizo la luna para los tiempos; El sol conoce su ocaso", "Salmo 104:19"),
             semanas=list(range(16, 23))),
        dict(id="u4", titulo="Luz, sonido y fuerzas", corto="Luz, sonido y fuerzas",
             resumen="La luz: sombras, reflexión, refracción, colores, lentes y la vista; el sonido: características, propagación, eco y audición; las fuerzas: efectos, representación, gravedad y rozamiento.",
             versiculo=("Dios es luz, y no hay ningunas tinieblas en él", "1 Juan 1:5"),
             semanas=list(range(23, 33))),
    ],
)

from grado import descargas_area  # noqa: E402  (grado.py está en la misma carpeta)
MATERIA["descargas"] = descargas_area("naturales")
MATERIA["descargas_texto"] = "Los libros que usamos en Ciencias Naturales este año: el libro de estudio y la carpeta de actividades de Polimanual Miniaturas 5, y los complementos."

S = {}


def sem(titulo, tema, libro, leer, recordar, actividades, carpeta, videos, biblia):
    return dict(titulo=titulo, tema=tema, libro=libro, leer=leer, recordar=recordar, actividades=actividades,
                carpeta=carpeta, videos=videos, biblia=biblia)


def bib(ref, titulo, texto, conversar):
    return dict(ref=ref, titulo=titulo, texto=texto, conversar=conversar)


CARP = "📒 <strong>Carpeta de actividades de Polimanual:</strong> "

# ------------------------------------------------------------------ Unidad 1 · Nuestro cuerpo y los alimentos
# Capítulo 1 · La nutrición (PN 6-19)
S[1] = sem("La función de nutrición", "Qué es la nutrición; los sistemas que intervienen y cómo trabajan juntos",
    [("PN", 6, 7), ("YA", 312, 317)],
    ["Todos los seres vivos necesitan <strong>materiales</strong> para crecer y reparar su cuerpo, y <strong>energía</strong> para moverse y vivir. Los obtienen mediante la <strong>función de nutrición</strong>.",
     "En el cuerpo humano, la nutrición es un trabajo en equipo de cuatro sistemas: el <strong>digestivo</strong> transforma los alimentos en nutrientes; el <strong>respiratorio</strong> incorpora oxígeno; "
     "el <strong>circulatorio</strong> lleva los nutrientes y el oxígeno a todas las células; y el <strong>excretor</strong> elimina los desechos. Si uno falla, todo el cuerpo lo siente."],
    ["Nutrición: obtener materiales y energía.", "Digestivo, respiratorio, circulatorio y excretor.", "Los cuatro sistemas trabajan en equipo."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de nutrición (págs. 312 a 317).",
     "<strong>Esquema:</strong> dibujá la silueta de un cuerpo y, con flechas de colores, mostrá qué entra (alimento, aire), qué recorre el cuerpo (sangre) y qué sale (desechos).",
     "<strong>Cuadro:</strong> los cuatro sistemas de la nutrición: órganos principales · función.",
     "<strong>Lección oral:</strong> explicá con una comparación (una fábrica, un equipo de fútbol) cómo trabajan juntos los sistemas."],
    ["¿Para qué sirve la nutrición?", "¿Qué sistemas intervienen y qué hace cada uno?", "¿Por qué decimos que trabajan en equipo?"],
    ["VuTis6DmIME", "nj168qvxJzg"],
    bib("1 Corintios 12:14-21", "Un cuerpo, muchos miembros", ["Pablo escribe: “El cuerpo no es un solo miembro, sino muchos. […] Ni el ojo puede decir a la mano: No te necesito, ni tampoco la cabeza a los pies: No tengo necesidad de vosotros” (1 Corintios 12:14, 21).",
        "Dios diseñó nuestro cuerpo con órganos distintos que se necesitan unos a otros. Así también diseñó la iglesia."],
        "¿Qué pasaría si un órgano dijera «no necesito a los demás»? ¿Qué nos enseña sobre la familia y la iglesia?"))

S[2] = sem("El sistema digestivo", "Órganos del sistema digestivo; digestión mecánica y química; absorción",
    [("PN", 8, 9), ("CN", 3, 4), ("YA", 318, 321)],
    ["La <strong>digestión</strong> empieza en la <strong>boca</strong>: los dientes trituran (digestión mecánica) y la <strong>saliva</strong> empieza a transformar los alimentos (digestión química). "
     "El bolo pasa por la <strong>faringe</strong> y el <strong>esófago</strong> hasta el <strong>estómago</strong>, donde los jugos gástricos lo convierten en una papilla.",
     "En el <strong>intestino delgado</strong>, con ayuda del <strong>hígado</strong> y el <strong>páncreas</strong>, se termina la digestión y los nutrientes pasan a la sangre (<strong>absorción</strong>). "
     "En el <strong>intestino grueso</strong> se absorbe el agua y se forma la materia fecal, que se elimina por el ano."],
    ["Boca → faringe → esófago → estómago → intestino delgado → intestino grueso.", "Digestión mecánica (triturar) y química (transformar).", "Absorción: los nutrientes pasan a la sangre en el intestino delgado."],
    [CARP + "hacé la experiencia de la acción de la saliva (págs. 3 y 4) y registrala en tu cuaderno de ciencias.",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades del sistema digestivo (págs. 318 a 321).",
     "<strong>Maqueta:</strong> armá el recorrido del alimento con materiales reciclados (manguera, bolsa, lana) sobre un cartón, con carteles.",
     "Medí con un hilo 7 metros (el largo aproximado del intestino delgado) y comparalo con tu altura."],
    ["Nombrá en orden los órganos del tubo digestivo.", "¿Qué diferencia hay entre digestión mecánica y química?", "¿Dónde se absorben los nutrientes?"],
    ["_jbw0FxnaQE", "CIhwGRIBEQ8"],
    bib("Salmo 139:13-14", "Formidables, maravillosas son tus obras", ["David oró: “Porque tú formaste mis entrañas; Tú me hiciste en el vientre de mi madre. Te alabaré; porque formidables, maravillosas son tus obras” (Salmo 139:13-14).",
        "Cada día, sin que lo pensemos, el sistema digestivo hace un trabajo complejísimo. Es obra del Creador."],
        "¿Qué parte del sistema digestivo te asombró más? Agradecé a Dios por ella."))

S[3] = sem("El sistema circulatorio", "El corazón, los vasos sanguíneos y la sangre; la circulación",
    [("PN", 10, 11), ("YA", 322, 325)],
    ["El <strong>sistema circulatorio</strong> transporta por todo el cuerpo los nutrientes, el oxígeno y los desechos. Está formado por el <strong>corazón</strong>, los <strong>vasos sanguíneos</strong> y la <strong>sangre</strong>.",
     "El corazón es un músculo del tamaño de un puño, con cuatro cavidades, que late unas 100.000 veces por día. Las <strong>arterias</strong> llevan la sangre desde el corazón; las <strong>venas</strong> la traen de vuelta; "
     "los <strong>capilares</strong>, finísimos, llegan a cada célula. La sangre tiene glóbulos rojos (llevan oxígeno), glóbulos blancos (defienden) y plaquetas (coagulan)."],
    ["Corazón, vasos sanguíneos y sangre.", "Arterias: salen del corazón · venas: vuelven · capilares: llegan a las células.", "Glóbulos rojos, blancos y plaquetas."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades del sistema circulatorio (págs. 322 a 325).",
     "<strong>Experiencia del pulso:</strong> contá tus latidos en un minuto en reposo, después de saltar 30 veces y después de descansar 5 minutos. Hacelo también con dos familiares y armá un cuadro.",
     "<strong>Cuadro comparativo:</strong> arterias, venas y capilares.",
     "Fabricá un estetoscopio casero con un embudo y una manguera, y escuchá el corazón de un familiar."],
    ["¿Qué transporta el sistema circulatorio?", "¿Qué diferencia hay entre arterias y venas?", "¿Por qué el pulso aumenta al hacer ejercicio?"],
    ["nsSg4Eq3LEo", "zO0gj6cCtE8"],
    bib("Levítico 17:11; 1 Juan 1:7", "La vida está en la sangre", ["La Biblia dice: “Porque la vida de la carne en la sangre está” (Levítico 17:11). Sin sangre que circule, no hay vida.",
        "Por eso la Biblia habla de la sangre de Jesús: “La sangre de Jesucristo su Hijo nos limpia de todo pecado” (1 Juan 1:7). Jesús dio su vida para darnos vida."],
        "¿Por qué la Biblia relaciona la sangre con la vida? ¿Qué hizo Jesús por nosotros?"))

S[4] = sem("La respiración y la excreción", "El sistema respiratorio y el intercambio de gases; el sistema excretor",
    [("PN", 12, 13), ("YA", 326, 329)],
    ["El <strong>sistema respiratorio</strong> lleva el aire hasta los <strong>pulmones</strong> por las fosas nasales, la faringe, la laringe, la tráquea y los bronquios. En los <strong>alvéolos</strong> pulmonares, "
     "el <strong>oxígeno</strong> pasa a la sangre y el <strong>dióxido de carbono</strong>, un desecho, pasa de la sangre al aire que exhalamos. El músculo <strong>diafragma</strong> ayuda a inspirar y espirar.",
     "El <strong>sistema excretor</strong> elimina los desechos que la sangre recoge de las células. Los <strong>riñones</strong> filtran la sangre y forman la <strong>orina</strong>, que baja por los uréteres hasta la vejiga y sale por la uretra. "
     "La piel también elimina desechos con el sudor."],
    ["Aire: nariz → faringe → laringe → tráquea → bronquios → pulmones.", "Alvéolos: entra oxígeno, sale dióxido de carbono.", "Riñones: filtran la sangre y forman la orina."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de respiración y excreción (págs. 326 a 329).",
     "<strong>Modelo de pulmón:</strong> con una botella cortada, dos globos y un guante o globo como diafragma, armá un modelo que muestre la inspiración y la espiración.",
     "<strong>Cuadro comparativo:</strong> sistema respiratorio y excretor: órganos · qué entra · qué sale.",
     "Medí cuántas veces respirás por minuto en reposo y después de correr.",
     "Resolvé la evaluación mensual."],
    ["Nombrá el recorrido del aire.", "¿Qué pasa en los alvéolos?", "¿Qué hacen los riñones?"],
    ["Wq_bPoRTn7I", "oxJ6DsTwA5E"],
    bib("Génesis 2:7", "El aliento de vida", ["“Entonces Jehová Dios formó al hombre del polvo de la tierra, y sopló en su nariz aliento de vida, y fue el hombre un ser viviente” (Génesis 2:7).",
        "Cada vez que respiramos, recordamos que la vida es un regalo de Dios. “Todo lo que respira alabe a JAH” (Salmo 150:6)."],
        "Respirá profundo tres veces y agradecé a Dios por el aliento de vida."))

S[5] = sem("La nutrición en otros seres vivos", "Autótrofos y heterótrofos; la nutrición en plantas y animales; técnica de estudio: el informe; repaso del capítulo 1",
    [("PN", 14, 19)],
    ["No todos los seres vivos se nutren igual. Las <strong>plantas</strong> y las algas son <strong>autótrofas</strong>: fabrican su propio alimento con luz solar, agua, dióxido de carbono y sales minerales, mediante la <strong>fotosíntesis</strong>, y liberan oxígeno. "
     "Los <strong>animales</strong> son <strong>heterótrofos</strong>: se alimentan de otros seres vivos.",
     "Los animales tienen distintos sistemas digestivos y respiratorios según su ambiente: los peces respiran por <strong>branquias</strong>, los insectos por <strong>tráqueas</strong>, las lombrices a través de la <strong>piel</strong>. "
     "Un <strong>informe</strong> es un texto para comunicar lo que investigamos: tiene título, introducción, desarrollo con subtítulos e imágenes, y conclusión."],
    ["Autótrofos: fabrican su alimento (fotosíntesis).", "Heterótrofos: se alimentan de otros seres vivos.", "Branquias, tráqueas, piel y pulmones."],
    ["Resolvé «Repasando, ando…» del capítulo 1 en el libro (pág. 19).",
     "<strong>Informe:</strong> elegí un animal (un pez, una lombriz, una vaca, un pájaro) e investigá cómo se alimenta y cómo respira. Escribí un informe con la estructura del libro.",
     "<strong>Experiencia:</strong> colocá una planta acuática (o una rama con hojas) en un frasco con agua al sol. Observá las burbujas que aparecen. ¿Qué gas es?",
     "<strong>Cuadro comparativo:</strong> nutrición en plantas y en animales."],
    ["¿Qué diferencia hay entre autótrofos y heterótrofos?", "¿Qué necesitan las plantas para hacer la fotosíntesis?", "¿Cómo respiran los peces?"],
    ["qkKts3PKtKE", "dAlbP1vn8FY"],
    bib("Salmo 104:14, 27-28", "Todos esperan en ti", ["“Él hace producir el heno para las bestias, Y la hierba para el servicio del hombre, Sacando el pan de la tierra. […] Todos ellos esperan en ti, Para que les des su comida a su tiempo” (Salmo 104:14, 27).",
        "Dios provee alimento a toda la creación: las plantas toman la luz del sol y los animales comen lo que Él provee."],
        "¿Cómo cuida Dios de los animales? ¿Y de vos?"))

# Capítulo 2 · Los alimentos (PN 20-31)
S[6] = sem("Los nutrientes", "Hidratos de carbono, proteínas, lípidos, vitaminas, minerales y agua; detección de lípidos",
    [("PN", 20, 21), ("CN", 5, 6)],
    ["Los alimentos contienen <strong>nutrientes</strong>, cada uno con una función. Los <strong>hidratos de carbono</strong> (pan, arroz, fideos, papa) y los <strong>lípidos</strong> o grasas (aceite, manteca, frutos secos) dan <strong>energía</strong>. "
     "Las <strong>proteínas</strong> (carne, huevo, legumbres, leche) sirven para <strong>construir y reparar</strong> el cuerpo.",
     "Las <strong>vitaminas</strong> y los <strong>minerales</strong> (frutas, verduras, lácteos) <strong>regulan</strong> el funcionamiento del cuerpo y nos protegen de enfermedades. "
     "Y el <strong>agua</strong> es fundamental: forma más de la mitad de nuestro cuerpo."],
    ["Energéticos: hidratos de carbono y lípidos.", "Constructores: proteínas.", "Reguladores: vitaminas y minerales · y el agua."],
    [CARP + "hacé la experiencia para detectar lípidos en los alimentos con papel (págs. 5 y 6).",
     "<strong>Cuadro de la heladera:</strong> anotá diez alimentos de tu casa y clasificalos según su nutriente principal.",
     "<strong>Collage del plato:</strong> recortá imágenes de alimentos y armá tres grupos: energéticos, constructores y reguladores.",
     "<strong>Lección oral:</strong> explicá a la familia qué nutrientes tiene el almuerzo de hoy."],
    ["Nombrá los nutrientes y su función.", "Da dos ejemplos de alimentos ricos en proteínas y dos en vitaminas.", "¿Qué mostró la experiencia con el papel?"],
    ["i9WV6oRGgoA", "Wr0_wULJnBE"],
    bib("Daniel 1:8-16", "Daniel y sus amigos", ["Daniel y sus amigos, en Babilonia, pidieron no comer la comida del rey sino legumbres y agua. Al cabo de diez días, “pareció el rostro de ellos mejor y más robusto que el de los otros muchachos” (Daniel 1:15).",
        "Daniel quería ser fiel a Dios, y Dios bendijo su decisión. Comer bien es también una manera de cuidar el cuerpo que Dios nos dio."],
        "¿Qué decisión valiente tomó Daniel? ¿Qué decisión podés tomar vos sobre tu alimentación?"))

S[7] = sem("La información nutricional y la alimentación equilibrada", "Leer rótulos y sellos de advertencia; la Gráfica de la alimentación diaria; dieta equilibrada",
    [("PN", 22, 25)],
    ["Los alimentos envasados tienen un <strong>rótulo</strong> con los ingredientes, la fecha de vencimiento y una tabla de <strong>información nutricional</strong> (energía, hidratos, proteínas, grasas, sodio). "
     "En la Argentina, los productos con exceso de azúcares, grasas o sodio llevan <strong>sellos negros de advertencia</strong>.",
     "Una <strong>alimentación equilibrada</strong> incluye todos los grupos de alimentos en las cantidades adecuadas. La <strong>Gráfica de la alimentación diaria</strong> muestra en un plato cuánto comer de cada grupo: "
     "muchas frutas y verduras; legumbres, cereales y papa; lácteos; carnes y huevos; aceites y frutos secos con moderación; y poco azúcar y sal. Además, beber agua y hacer actividad física."],
    ["Rótulo: ingredientes, vencimiento e información nutricional.", "Sellos negros: exceso de azúcar, grasas o sodio.", "Plato equilibrado: muchas verduras y frutas, agua y movimiento."],
    ["<strong>Detectives de etiquetas:</strong> reuní cinco envases de tu casa. Anotá en un cuadro: producto · sellos · azúcares · sodio · fecha de vencimiento.",
     "<strong>Menú semanal:</strong> con la familia, armá un menú equilibrado para una semana usando la Gráfica de la alimentación diaria.",
     "<strong>Entrevista:</strong> preguntá a un abuelo o abuela qué se comía en su casa cuando era chico. Compará con lo que comemos hoy.",
     "Dibujá tu propia Gráfica de la alimentación con los alimentos que más te gustan de cada grupo."],
    ["¿Qué información tiene un rótulo?", "¿Qué indican los sellos negros?", "¿Qué es una alimentación equilibrada?"],
    ["ycJnVcbwMBM", "pchtoxnGYLE"],
    bib("1 Corintios 6:19-20; 10:31", "Para la gloria de Dios", ["Pablo escribe: “¿O ignoráis que vuestro cuerpo es templo del Espíritu Santo […]? Glorificad, pues, a Dios en vuestro cuerpo” (1 Corintios 6:19-20). Y también: “Si, pues, coméis o bebéis, o hacéis otra cosa, hacedlo todo para la gloria de Dios” (1 Corintios 10:31).",
        "Comer con equilibrio, con gratitud y sin excesos es una forma de honrar a Dios."],
        "¿Cómo se puede comer «para la gloria de Dios»?"))

S[8] = sem("La transformación y la conservación de los alimentos", "Cambios en los alimentos; microorganismos; métodos de conservación; técnica de estudio; repaso del capítulo 2",
    [("PN", 26, 31), ("CN", 17, 18)],
    ["Los alimentos se <strong>transforman</strong> al cocinarlos (la carne cambia de color, el huevo se endurece) o por la acción de <strong>microorganismos</strong>: algunos son útiles, como las levaduras del pan o las bacterias del yogur; "
     "otros los descomponen y pueden enfermarnos.",
     "Para <strong>conservar</strong> los alimentos se usan métodos que impiden que los microorganismos crezcan: el <strong>frío</strong> (heladera, freezer), el <strong>calor</strong> (hervido, pasteurización), "
     "el <strong>secado</strong> (frutas secas, charqui), el <strong>salado</strong>, el agregado de <strong>azúcar</strong> (dulces), el <strong>envasado al vacío</strong> y los <strong>conservantes</strong>."],
    ["Transformaciones: cocción y microorganismos.", "Microorganismos útiles (levadura, yogur) y perjudiciales.", "Conservación: frío, calor, secado, sal, azúcar, vacío."],
    [CARP + "resolvé la «Evaluación de bloque 1» (capítulos 1 y 2, págs. 17 y 18).",
     "Resolvé «Repasando, ando…» del capítulo 2 en el libro (pág. 31).",
     "<strong>Experiencia del pan:</strong> dejá una rodaja de pan en una bolsa cerrada a temperatura ambiente y otra en la heladera. Observalas durante una semana y registrá los cambios. (No abras la bolsa con moho.)",
     "<strong>En la cocina:</strong> prepará con un adulto un dulce casero o un yogur y explicá qué método de conservación o qué microorganismo interviene.",
     "Resolvé la evaluación mensual."],
    ["Da un ejemplo de microorganismo útil y uno perjudicial.", "Nombrá cuatro métodos de conservación con un ejemplo de cada uno.", "¿Qué pasó con las dos rodajas de pan? ¿Por qué?"],
    ["OaoMlTpsrn0", "sjXegsXg7V8"],
    bib("Mateo 13:33", "Como la levadura", ["Jesús dijo: “El reino de los cielos es semejante a la levadura que tomó una mujer, y escondió en tres medidas de harina, hasta que todo fue leudado” (Mateo 13:33).",
        "La levadura es un microorganismo pequeñísimo que transforma toda la masa. Así el reino de Dios transforma poco a poco a las personas y al mundo."],
        "¿Cómo puede Dios usar algo pequeño en tu vida para transformar a otros?"))

# ------------------------------------------------------------------ Unidad 2 · El agua y la vida
# Capítulo 3 · Los ambientes acuáticos (PN 32-43)
S[9] = sem("Los ambientes acuáticos", "Ambientes acuáticos naturales y artificiales; de agua dulce y salada; factores: luz, temperatura, oxígeno, salinidad",
    [("PN", 32, 35), ("YA", 292, 297)],
    ["Los <strong>ambientes acuáticos</strong> pueden ser <strong>naturales</strong> (ríos, lagos, lagunas, mares) o <strong>artificiales</strong> (represas, canales, peceras). "
     "Pueden ser de <strong>agua dulce</strong> (ríos, lagos) o de <strong>agua salada</strong> (mares y océanos). Los ríos son de aguas <strong>corrientes</strong>; los lagos y lagunas, de aguas <strong>quietas</strong>.",
     "Las condiciones de cada ambiente dependen de la <strong>luz</strong> (llega solo a los primeros metros), la <strong>temperatura</strong>, la cantidad de <strong>oxígeno disuelto</strong>, la <strong>salinidad</strong> y la <strong>profundidad</strong>. "
     "Cada ser vivo está adaptado a esas condiciones."],
    ["Naturales y artificiales · dulces y salados.", "Aguas corrientes (ríos) y quietas (lagos).", "Factores: luz, temperatura, oxígeno, salinidad, profundidad."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de ambientes acuáticos (págs. 292 a 297).",
     "<strong>Cuadro comparativo:</strong> río, lago y mar: tipo de agua · movimiento · seres vivos · ejemplo argentino.",
     "<strong>Salida de campo:</strong> si podés, visitá con la familia un río, arroyo, laguna o costa. Observá y registrá: color del agua, plantas, animales, basura. Sacá fotos o dibujá.",
     "<strong>Experiencia:</strong> echá sal en un vaso de agua y un huevo en otro con agua dulce. ¿En cuál flota el huevo? ¿Por qué es más fácil flotar en el mar?"],
    ["Clasificá: río Paraná, Mar Argentino, dique San Roque, laguna de Chascomús.", "¿Hasta dónde llega la luz en el agua? ¿Qué consecuencia tiene?", "¿Por qué flotamos mejor en el mar?"],
    ["OC4V4nhyt8Y", "Oa3V4w_NDW8"],
    bib("Génesis 1:20-22", "Produzcan las aguas seres vivientes", ["“Dijo Dios: Produzcan las aguas seres vivientes […]. Y creó Dios los grandes monstruos marinos, y todo ser viviente que se mueve, que las aguas produjeron según su género […]. Y vio Dios que era bueno” (Génesis 1:20-21).",
        "Desde la ballena hasta el plancton más pequeño, la vida en el agua muestra la creatividad de Dios."],
        "¿Qué animal acuático te parece más asombroso? ¿Por qué?"))

S[10] = sem("Los ambientes de transición", "Humedales, costas, esteros y deltas: entre el agua y la tierra",
    [("PN", 36, 37), ("CN", 7, 8)],
    ["Los <strong>ambientes de transición</strong> están entre el medio acuático y el terrestre: las costas de mar, las orillas de los ríos, los <strong>esteros</strong>, los <strong>bañados</strong>, las <strong>marismas</strong> y los <strong>deltas</strong>. "
     "Se los llama <strong>humedales</strong>. Sus condiciones cambian mucho: a veces están inundados y a veces secos.",
     "Los humedales son muy importantes: absorben el agua de las crecidas como una esponja, filtran el agua y dan refugio a muchísimas especies. "
     "En la Argentina hay humedales como los esteros del Iberá, el delta del Paraná y la bahía de Samborombón."],
    ["Transición: entre el agua y la tierra.", "Humedales: esteros, bañados, marismas, deltas, costas.", "Esponjas naturales: frenan inundaciones y filtran el agua."],
    [CARP + "hacé la experiencia «Armamos un ambiente acuático» (págs. 7 y 8) y registrá lo que observes durante varias semanas.",
     "<strong>Experiencia de la esponja:</strong> en una bandeja con tierra en pendiente, poné una esponja mojada abajo y echá agua desde arriba. Repetí sin esponja. ¿Qué cambia?",
     "<strong>Collage de humedales argentinos:</strong> imágenes de esteros, delta y costas, con un animal típico de cada uno.",
     "<strong>Lección oral:</strong> explicá por qué hay que cuidar los humedales."],
    ["¿Qué es un ambiente de transición? Da tres ejemplos.", "¿Por qué decimos que los humedales son como esponjas?", "Nombrá dos humedales argentinos."],
    ["VZ1N37yiLFA", "LOVykRPEsmM"],
    bib("Marcos 4:35-41", "Aun el viento y el mar le obedecen", ["Una tormenta azotó la barca donde iban Jesús y sus discípulos. Jesús “reprendió al viento, y dijo al mar: Calla, enmudece. Y cesó el viento, y se hizo grande bonanza”. Los discípulos se preguntaban: “¿Quién es éste, que aun el viento y el mar le obedecen?” (Marcos 4:39, 41).",
        "El que creó las aguas tiene poder sobre ellas."],
        "¿Quién es Jesús, según este pasaje? ¿Qué «tormentas» podés entregarle?"))

S[11] = sem("Algas y plantas acuáticas", "Algas, plancton y plantas acuáticas: adaptaciones; las cadenas alimentarias del agua",
    [("PN", 38, 39), ("YA", 298, 300)],
    ["Las <strong>algas</strong> son seres autótrofos que viven en el agua. Algunas son microscópicas y forman parte del <strong>fitoplancton</strong>, que produce gran parte del oxígeno del planeta; "
     "otras son enormes, como las <strong>algas pardas</strong> que forman bosques submarinos en el Mar Argentino.",
     "Las <strong>plantas acuáticas</strong> tienen adaptaciones: algunas flotan (camalotes, repollitos de agua) gracias a tejidos con aire; otras están <strong>sumergidas</strong> y tienen hojas finas y flexibles; "
     "otras están <strong>arraigadas</strong> en el fondo con hojas que sobresalen, como los juncos. Las algas y plantas son la base de las <strong>cadenas alimentarias</strong> del agua."],
    ["Algas: autótrofas; el fitoplancton produce mucho oxígeno.", "Plantas flotantes, sumergidas y arraigadas.", "Base de las cadenas alimentarias acuáticas."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de plantas acuáticas (págs. 298 a 300).",
     "<strong>Observación:</strong> si conseguís un camalote o una planta de acuario, observá con lupa sus hojas y tallos. Dibujala y señalá sus adaptaciones.",
     "<strong>Cadena alimentaria:</strong> dibujá una cadena del mar: fitoplancton → zooplancton → anchoíta → merluza → lobo marino.",
     "<strong>Cuadro:</strong> plantas flotantes, sumergidas y arraigadas: ejemplo · adaptación."],
    ["¿Qué es el fitoplancton? ¿Por qué es importante?", "Da un ejemplo de planta acuática flotante y explicá cómo flota.", "Escribí una cadena alimentaria acuática."],
    ["cAHtTbVP45A", "IaBvQrL_kGM"],
    bib("Mateo 6:26-30", "Mirad los lirios del campo", ["Jesús dijo: “Considerad los lirios del campo, cómo crecen: no trabajan ni hilan; pero os digo, que ni aun Salomón con toda su gloria se vistió así como uno de ellos” (Mateo 6:28-29).",
        "Si Dios cuida hasta la planta más pequeña del agua, ¡cuánto más cuidará de nosotros!"],
        "¿Qué te preocupa? ¿Qué te dice Jesús en este pasaje?"))

S[12] = sem("Los animales acuáticos", "Adaptaciones de los animales al medio acuático: forma, respiración, desplazamiento; técnica de estudio; repaso del capítulo 3",
    [("PN", 40, 43), ("YA", 301, 303)],
    ["Los animales acuáticos tienen <strong>adaptaciones</strong> para vivir en el agua. Muchos tienen forma <strong>hidrodinámica</strong> (alargada, como los peces y los delfines) para avanzar con facilidad. "
     "Se desplazan con <strong>aletas</strong>, patas con membranas o por <strong>propulsión</strong> (como el calamar). Los peces respiran por <strong>branquias</strong>; las ballenas y los delfines, que son mamíferos, suben a respirar aire.",
     "Para resistir el frío, algunos tienen una gruesa capa de grasa (focas, ballenas). Otros viven fijos al fondo (mejillones) y filtran el agua para alimentarse."],
    ["Forma hidrodinámica · aletas · propulsión.", "Branquias (peces) o pulmones (mamíferos marinos).", "Grasa contra el frío · filtradores fijos."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de animales acuáticos (págs. 301 a 303).",
     "Resolvé «Repasando, ando…» del capítulo 3 en el libro (pág. 43).",
     "<strong>Ficha de animal:</strong> elegí un animal del Mar Argentino (ballena franca, pingüino, lobo marino, merluza) y armá una ficha: dónde vive · cómo respira · cómo se mueve · qué come · adaptaciones.",
     "Resolvé la evaluación integradora del 1.er trimestre."],
    ["¿Qué es una forma hidrodinámica?", "¿Cómo respiran los peces y cómo los delfines?", "Nombrá dos adaptaciones al frío del agua."],
    ["xKGIuSdpOc0", "efPZ1VYSO2E"],
    bib("Jonás 1:17; 2:1-10", "Jonás y el gran pez", ["“Jehová tenía preparado un gran pez que tragase a Jonás; y estuvo Jonás en el vientre del pez tres días y tres noches” (Jonás 1:17). Desde allí, Jonás oró, y Dios lo escuchó.",
        "Jesús dijo que lo que le pasó a Jonás era una señal de su propia muerte y resurrección al tercer día (Mateo 12:40)."],
        "¿Qué hizo Jonás en el vientre del pez? ¿Qué nos enseña cuando estamos en problemas?"))

# Capítulo 4 · La hidrósfera (PN 44-53)
S[13] = sem("El agua en la Tierra", "La hidrósfera; distribución del agua en el planeta; agua salada y dulce; estados del agua",
    [("PN", 44, 45), ("YA", 286, 288)],
    ["La <strong>hidrósfera</strong> es toda el agua del planeta: océanos, mares, ríos, lagos, aguas subterráneas, glaciares, hielos polares y el vapor de la atmósfera. El agua cubre casi las tres cuartas partes de la superficie terrestre.",
     "Pero el <strong>97 %</strong> es agua <strong>salada</strong>. Solo el 3 % es <strong>dulce</strong>, y la mayor parte está congelada en los polos y glaciares o es subterránea. "
     "El agua dulce disponible en ríos y lagos es menos del 1 %. El agua se encuentra en tres <strong>estados</strong>: sólido (hielo), líquido y gaseoso (vapor)."],
    ["Hidrósfera: toda el agua del planeta.", "97 % salada · 3 % dulce (casi toda congelada o subterránea).", "Estados: sólido, líquido y gaseoso."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades del agua (págs. 286 a 288).",
     "<strong>Experiencia de la distribución:</strong> llená un balde con 10 litros de agua (toda el agua del planeta). Sacá 3 vasos chicos (el agua dulce). De esos, separá una cucharita (la que podemos usar). ¿Qué conclusión sacás?",
     "<strong>Gráfico circular:</strong> representá el agua salada y dulce del planeta.",
     "<strong>Glaciares argentinos:</strong> investigá dónde están y por qué son reservas de agua dulce."],
    ["¿Qué es la hidrósfera?", "¿Qué porcentaje del agua es dulce? ¿Dónde está la mayor parte?", "¿Por qué hay que cuidar el agua dulce?"],
    ["RXzbHq--SLU", "QU4PFZ8J8mQ"],
    bib("Génesis 1:6-10", "Dios separó las aguas", ["“Dijo también Dios: Júntense las aguas que están debajo de los cielos en un lugar, y descúbrase lo seco. Y fue así. Y llamó Dios a lo seco Tierra, y a la reunión de las aguas llamó Mares. Y vio Dios que era bueno” (Génesis 1:9-10).",
        "La Tierra es el único planeta conocido con océanos de agua líquida. Dios lo preparó para la vida."],
        "¿Por qué el agua es un regalo tan especial de Dios?"))

S[14] = sem("El ciclo del agua y sus efectos en el paisaje", "El ciclo del agua: evaporación, condensación, precipitación, escurrimiento e infiltración; erosión y sedimentación",
    [("PN", 46, 49), ("YA", 289, 291)],
    ["El agua está siempre en movimiento en un <strong>ciclo</strong>. El calor del Sol la <strong>evapora</strong> de mares, ríos y plantas; el vapor sube, se enfría y se <strong>condensa</strong> en gotitas que forman las nubes; "
     "las gotas caen como lluvia, nieve o granizo (<strong>precipitación</strong>); y el agua <strong>escurre</strong> por la superficie hacia los ríos y el mar, o se <strong>infiltra</strong> en el suelo.",
     "En su recorrido, el agua <strong>modela el paisaje</strong>: los ríos y las olas desgastan las rocas (<strong>erosión</strong>), transportan los materiales y los depositan en otro lugar (<strong>sedimentación</strong>), "
     "formando valles, cañones, playas y deltas. Los glaciares también tallan valles y lagos."],
    ["Evaporación → condensación → precipitación → escurrimiento e infiltración.", "El Sol mueve el ciclo.", "Erosión, transporte y sedimentación modelan el paisaje."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades del ciclo del agua (págs. 289 a 291).",
     "<strong>Ciclo del agua en una bolsa:</strong> poné un poco de agua con colorante azul en una bolsa con cierre, dibujá el Sol y las nubes, y pegala en una ventana soleada. Observá durante varios días.",
     "<strong>Esquema:</strong> dibujá el ciclo del agua con todas sus etapas y flechas.",
     "<strong>Experiencia de erosión:</strong> armá un montículo de arena y tierra en una bandeja y echá agua con una regadera. Observá cómo se forman surcos y dónde se deposita el material."],
    ["Explicá las etapas del ciclo del agua.", "¿Qué es la erosión? ¿Y la sedimentación?", "Nombrá un paisaje formado por el agua."],
    ["3QVj99UGk3Q", "eLYvgS79N3k"],
    bib("Eclesiastés 1:7; Job 36:27-28", "Los ríos van al mar", ["“Los ríos todos van al mar, y el mar no se llena; al lugar de donde los ríos vinieron, allí vuelven para correr de nuevo” (Eclesiastés 1:7). Y Job dice que Dios “atrae las gotas de las aguas, al transformarse el vapor en lluvia, la cual destilan las nubes” (Job 36:27-28).",
        "Miles de años antes de que se estudiara el ciclo del agua, la Biblia lo describía."],
        "¿Qué te sorprende de que la Biblia describa el ciclo del agua?"))

S[15] = sem("El agua como recurso", "Usos del agua; agua potable y potabilización; contaminación y cuidado del agua; repaso del capítulo 4",
    [("PN", 50, 53), ("CN", 9, 10), ("CN", 19, 20)],
    ["Usamos el agua para beber, cocinar, higienizarnos, regar, criar animales, en las industrias y para producir energía. Para beber, el agua tiene que ser <strong>potable</strong>: "
     "en las plantas potabilizadoras se la filtra, se separan las partículas y se la desinfecta con cloro.",
     "El agua se <strong>contamina</strong> con residuos, aguas cloacales sin tratar, productos químicos de industrias y agroquímicos. Por eso es importante no tirar basura en ríos y desagües, "
     "no desperdiciarla en casa y exigir que se traten los desechos."],
    ["Agua potable: apta para beber.", "Potabilización: filtrado, decantación y cloración.", "Cuidar el agua: no contaminar y no desperdiciar."],
    [CARP + "hacé la experiencia «Construimos un filtro de agua» (págs. 9 y 10) y resolvé la «Evaluación de bloque 2» (capítulos 3 y 4, págs. 19 y 20).",
     "Resolvé «Repasando, ando…» del capítulo 4 en el libro (pág. 53).",
     "<strong>Auditoría del agua en casa:</strong> medí cuántos litros salen de la canilla en un minuto y calculá cuánta agua se usa al lavarse los dientes con la canilla abierta. Proponé tres formas de ahorrar.",
     "<strong>Entrevista:</strong> preguntá a un adulto de dónde viene el agua de tu casa (red, pozo, cisterna) y si alguna vez faltó."],
    ["¿Qué es el agua potable? ¿Cómo se potabiliza?", "Nombrá tres causas de contaminación del agua.", "¿Qué podés hacer vos para cuidar el agua?"],
    ["_kzyu6trU4E", "-LIQV_Vu1N8"],
    bib("Juan 4:10-14", "El agua viva", ["Jesús le pidió agua a una mujer samaritana junto a un pozo, y le dijo: “Cualquiera que bebiere de esta agua, volverá a tener sed; mas el que bebiere del agua que yo le daré, no tendrá sed jamás” (Juan 4:13-14).",
        "El agua es indispensable para la vida del cuerpo. Jesús ofrece algo que necesitamos todavía más: vida eterna."],
        "¿Qué quiso decir Jesús con el «agua viva»?"))

# ------------------------------------------------------------------ Unidad 3 · La Luna y las mezclas
# La Luna (Diseño Curricular · YA 330-343)
S[16] = sem("La Luna, el satélite de la Tierra", "Características de la Luna: tamaño, distancia, superficie, cráteres; la Luna no tiene luz propia",
    [("YA", 330, 335)],
    ["La <strong>Luna</strong> es el único <strong>satélite natural</strong> de la Tierra: gira alrededor de nuestro planeta. Es unas cuatro veces más chica que la Tierra y está a unos <strong>384.000 km</strong>. "
     "No tiene atmósfera ni agua líquida, por eso no hay vida, el cielo se ve negro y la temperatura cambia muchísimo entre el día y la noche.",
     "Su superficie tiene <strong>cráteres</strong> producidos por choques de meteoritos, montañas y zonas oscuras llamadas «mares» (que no tienen agua). "
     "La Luna <strong>no tiene luz propia</strong>: brilla porque <strong>refleja la luz del Sol</strong>."],
    ["Satélite natural de la Tierra, a 384.000 km.", "Sin atmósfera ni agua líquida; cráteres y «mares».", "No tiene luz propia: refleja la luz del Sol."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de la Luna (págs. 330 a 335).",
     "<strong>Observación nocturna:</strong> con un adulto, mirá la Luna con binoculares o a simple vista y dibujá lo que ves. Anotá fecha y hora. Repetilo cada noche que se pueda durante un mes.",
     "<strong>Experiencia de cráteres:</strong> en una bandeja con harina y una capa fina de cacao, dejá caer piedritas de distintos tamaños y alturas. Observá los cráteres que se forman.",
     "<strong>Cuadro comparativo:</strong> la Tierra y la Luna: tamaño · atmósfera · agua · vida · luz propia.",
     "Resolvé la evaluación mensual."],
    ["¿Qué es un satélite natural?", "¿Por qué brilla la Luna si no tiene luz propia?", "¿Por qué no hay vida en la Luna?"],
    ["lfPcs0cCJjU", "A3raAc08xqQ"],
    bib("Génesis 1:14-18", "La lumbrera menor", ["“E hizo Dios las dos grandes lumbreras; la lumbrera mayor para que señorease en el día, y la lumbrera menor para que señorease en la noche; hizo también las estrellas” (Génesis 1:16).",
        "La Luna no tiene luz propia: refleja la del Sol. Jesús dijo «Yo soy la luz del mundo» y también «Vosotros sois la luz del mundo» (Juan 8:12; Mateo 5:14). Somos como la Luna: reflejamos la luz de Cristo."],
        "¿Cómo podés reflejar la luz de Jesús esta semana?"))

S[17] = sem("Los movimientos y las fases de la Luna", "Rotación y traslación de la Luna; las fases lunares; el mes lunar",
    [("YA", 336, 339)],
    ["La Luna <strong>gira alrededor de la Tierra</strong> (traslación) en unos <strong>27 días</strong>, y tarda lo mismo en girar sobre sí misma (rotación). Por eso desde la Tierra siempre vemos <strong>la misma cara</strong>.",
     "Según su posición respecto del Sol y la Tierra, vemos iluminada una parte distinta: son las <strong>fases</strong>. En <strong>luna nueva</strong> no la vemos; después aparece el <strong>cuarto creciente</strong>; "
     "luego la <strong>luna llena</strong>, toda iluminada; y el <strong>cuarto menguante</strong>. El ciclo completo dura unos <strong>29 días y medio</strong>: el mes lunar. En el hemisferio sur, la Luna creciente parece una «C»."],
    ["Traslación y rotación: unos 27 días → siempre la misma cara.", "Nueva → cuarto creciente → llena → cuarto menguante.", "Mes lunar: unos 29 días y medio."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de las fases de la Luna (págs. 336 a 339).",
     "<strong>Modelo de las fases:</strong> en una habitación oscura, con una lámpara (el Sol) y una pelota de telgopor en un palito (la Luna), girá alrededor de tu cabeza (la Tierra) y observá cómo cambia la parte iluminada.",
     "<strong>Calendario lunar:</strong> continuá tu registro de observación y pegá en la carpeta los dibujos de las fases que viste.",
     "<strong>Fases con galletitas:</strong> raspá el relleno de galletitas rellenas para representar las cuatro fases principales."],
    ["¿Por qué siempre vemos la misma cara de la Luna?", "Nombrá en orden las fases de la Luna.", "¿Cuánto dura un mes lunar?"],
    ["GBr9wij6-zg", "njGbNjwhbk0"],
    bib("Salmo 104:19; Salmo 89:37", "La luna para los tiempos", ["“Hizo la luna para los tiempos; El sol conoce su ocaso” (Salmo 104:19). Israel organizaba su calendario y sus fiestas según las lunas nuevas.",
        "El Salmo 89:37 compara la fidelidad de Dios con la Luna: “Como la luna será firme para siempre, Y como un testigo fiel en el cielo”."],
        "Cada vez que veas la Luna, ¿de qué promesa de Dios te podés acordar?"))

S[18] = sem("Eclipses, mareas y la exploración de la Luna", "Eclipses de Sol y de Luna; la influencia de la Luna en las mareas; la llegada del ser humano a la Luna",
    [("YA", 340, 343)],
    ["Un <strong>eclipse de Sol</strong> ocurre cuando la Luna se interpone entre el Sol y la Tierra y tapa la luz del Sol. Un <strong>eclipse de Luna</strong> ocurre cuando la Tierra se interpone entre el Sol y la Luna, y la sombra de la Tierra cubre la Luna, que se ve rojiza. "
     "¡Nunca hay que mirar el Sol directamente, ni siquiera durante un eclipse!",
     "La Luna atrae el agua de los océanos con su <strong>fuerza de gravedad</strong> y produce las <strong>mareas</strong>: el mar sube (pleamar) y baja (bajamar) dos veces por día. "
     "En <strong>1969</strong>, la misión <strong>Apolo 11</strong> llevó a los primeros seres humanos a la Luna. Hoy varios países preparan nuevas misiones."],
    ["Eclipse de Sol: la Luna tapa el Sol · eclipse de Luna: la sombra de la Tierra cubre la Luna.", "Mareas: la gravedad de la Luna atrae el agua.", "1969: Apolo 11, primeros humanos en la Luna."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de eclipses y exploración (págs. 340 a 343).",
     "<strong>Modelo de eclipses:</strong> con la lámpara, la pelota de la Luna y un globo terráqueo (o una pelota más grande), representá un eclipse de Sol y uno de Luna. Dibujá las posiciones.",
     "<strong>Biografía:</strong> investigá sobre un astronauta del Apolo. Buzz Aldrin tomó la Santa Cena en la Luna y James Irwin, del Apolo 15, dijo que «Jesús caminando sobre la Tierra es más importante que el hombre caminando sobre la Luna».",
     "<strong>Lección oral:</strong> explicá con el modelo la diferencia entre eclipse de Sol y de Luna."],
    ["Explicá con un dibujo cómo se produce un eclipse de Sol y uno de Luna.", "¿Qué relación hay entre la Luna y las mareas?", "¿Qué pasó en 1969?"],
    ["LORLGccN93Y", "7uuLD9PCW7A"],
    bib("Salmo 8:3-4", "¿Qué es el hombre?", ["David escribió: “Cuando veo tus cielos, obra de tus dedos, La luna y las estrellas que tú formaste, Digo: ¿Qué es el hombre, para que tengas de él memoria […]?” (Salmo 8:3-4).",
        "Cuando los astronautas del Apolo 8 dieron la vuelta a la Luna en la Navidad de 1968, leyeron por radio para todo el mundo: “En el principio creó Dios los cielos y la tierra”."],
        "¿Qué sentís al pensar que el Dios que creó la Luna se acuerda de vos?"))

# Capítulo 5 · Las mezclas (PN 54-63)
S[19] = sem("Las mezclas homogéneas", "Sustancias y mezclas; mezclas homogéneas; soluciones: soluto y solvente; solubilidad",
    [("PN", 54, 55), ("YA", 304, 307)],
    ["Una <strong>mezcla</strong> está formada por dos o más materiales que no se transforman. En las <strong>mezclas homogéneas</strong> no podemos distinguir sus componentes, ni siquiera con lupa: el agua con azúcar, el aire, el mate cocido.",
     "Muchas mezclas homogéneas son <strong>soluciones</strong>: tienen un <strong>soluto</strong> (lo que se disuelve, como el azúcar) y un <strong>solvente</strong> (lo que disuelve, como el agua). "
     "El agua disuelve tantas sustancias que se la llama «solvente universal». La cantidad de soluto que se puede disolver depende de la temperatura: el azúcar se disuelve más en agua caliente."],
    ["Mezcla: dos o más materiales que no se transforman.", "Homogénea: no se distinguen los componentes.", "Solución = soluto + solvente."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de mezclas (págs. 304 a 307).",
     "<strong>Experiencia de solubilidad:</strong> en vasos con agua, probá disolver sal, azúcar, arena, aceite, café y harina. Registrá en un cuadro cuáles se disuelven.",
     "<strong>Agua fría y caliente:</strong> contá cuántas cucharaditas de azúcar se disuelven en un vaso de agua fría y en uno de agua tibia (con un adulto).",
     "Buscá en tu cocina cinco mezclas homogéneas."],
    ["¿Qué es una mezcla homogénea? Da tres ejemplos.", "En el agua con sal, ¿cuál es el soluto y cuál el solvente?", "¿Qué conclusión sacaste del experimento con agua fría y caliente?"],
    ["gtgZPr3QhvA", "XtqzGh-VTt4"],
    bib("Mateo 5:13", "La sal de la tierra", ["Jesús dijo: “Vosotros sois la sal de la tierra; pero si la sal se desvaneciere, ¿con qué será salada?” (Mateo 5:13).",
        "La sal se disuelve y no se ve, pero le da sabor a toda la comida y la conserva. Así los cristianos, mezclados en el mundo, pueden dar «sabor» y hacer el bien."],
        "¿Cómo podés ser «sal» en tu familia o tu barrio?"))

S[20] = sem("Las mezclas heterogéneas", "Mezclas heterogéneas; fases; suspensiones y emulsiones",
    [("PN", 56, 57), ("CN", 11, 12)],
    ["En las <strong>mezclas heterogéneas</strong> podemos distinguir sus componentes a simple vista o con lupa: la ensalada, el agua con arena, el agua con aceite. Cada parte que se distingue se llama <strong>fase</strong>.",
     "Hay mezclas heterogéneas especiales: en las <strong>suspensiones</strong> hay partículas sólidas que flotan en un líquido y después se depositan en el fondo (el agua con tierra); "
     "en las <strong>emulsiones</strong>, dos líquidos que no se mezclan quedan en gotitas uno dentro del otro (la mayonesa, la leche)."],
    ["Heterogénea: se distinguen los componentes.", "Fase: cada parte que se distingue.", "Suspensiones y emulsiones."],
    [CARP + "hacé la experiencia «La torre de líquidos» (págs. 11 y 12): miel, agua con colorante, aceite y alcohol (con un adulto).",
     "<strong>Cuadro comparativo:</strong> mezclas homogéneas y heterogéneas: definición · ejemplos de la cocina · cuántas fases.",
     "<strong>En la cocina:</strong> prepará con un adulto una mayonesa casera o un aderezo de aceite y vinagre. ¿Qué tipo de mezcla es? ¿Qué pasa si se deja quieta?",
     "Resolvé la evaluación mensual."],
    ["¿Qué es una mezcla heterogénea? Da tres ejemplos.", "¿Qué es una fase? ¿Cuántas fases tiene el agua con aceite y arena?", "¿Por qué los líquidos de la torre no se mezclan?"],
    ["tpYlt7TeqZA", "PRA9lQ3Vmfw"],
    bib("2 Corintios 6:14", "Lo que no se mezcla", ["Pablo escribe: “No os unáis en yugo desigual con los incrédulos; porque ¿qué compañerismo tiene la justicia con la injusticia? ¿Y qué comunión la luz con las tinieblas?” (2 Corintios 6:14).",
        "Así como el agua y el aceite no se mezclan, hay cosas que no combinan con seguir a Jesús. Pero, como la sal, podemos estar en el mundo amando a todos."],
        "¿Qué cosas no «se mezclan» con una vida que sigue a Jesús?"))

S[21] = sem("Separación de mezclas homogéneas", "Métodos de separación: evaporación, destilación, cristalización",
    [("PN", 58, 59), ("YA", 308, 311)],
    ["Los componentes de una mezcla homogénea no se pueden separar con un colador o con la mano. Se usan métodos que aprovechan que cada sustancia hierve o se evapora a distinta temperatura.",
     "Con la <strong>evaporación</strong> se calienta la solución hasta que el agua se va como vapor y queda el sólido (así se obtiene la sal en las salinas). Con la <strong>destilación</strong> se recoge también el vapor, que se enfría y vuelve a ser líquido. "
     "Con la <strong>cristalización</strong>, el sólido disuelto forma cristales cuando el agua se evapora lentamente."],
    ["Evaporación: se va el líquido, queda el sólido.", "Destilación: se recoge el vapor enfriado.", "Cristalización: se forman cristales lentamente."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de separación de mezclas (págs. 308 a 311).",
     "<strong>Salina casera:</strong> poné agua muy salada en un plato al sol durante varios días. Observá con lupa lo que queda.",
     "<strong>Cristales de azúcar:</strong> con un adulto, prepará agua muy azucarada caliente, colgá un hilo en el frasco y esperá una o dos semanas. Registrá el crecimiento de los cristales.",
     "<strong>Investigación:</strong> averiguá cómo se obtiene la sal en las Salinas Grandes (Córdoba, Jujuy y Salta)."],
    ["¿Por qué no se puede separar el agua con sal con un colador?", "Explicá la diferencia entre evaporación y destilación.", "¿Cómo se obtiene la sal en las salinas?"],
    ["OMpBhukRHHI", "diq76Iyh1z4"],
    bib("Malaquías 3:2-3", "Como fuego purificador", ["“Porque él es como fuego purificador […]. Y se sentará para afinar y limpiar la plata; porque limpiará a los hijos de Leví, los afinará como a oro y como a plata” (Malaquías 3:2-3).",
        "El platero calienta el metal para separar las impurezas. Dios usa a veces situaciones difíciles para limpiar nuestro corazón y sacar lo mejor."],
        "¿Qué cosas querés que Dios «separe» y limpie en tu corazón?"))

S[22] = sem("Separación de mezclas heterogéneas", "Métodos: tamización, filtración, decantación, imantación, flotación; técnica de estudio; repaso del capítulo 5",
    [("PN", 60, 63)],
    ["Las mezclas heterogéneas se separan con métodos <strong>mecánicos</strong>. La <strong>tamización</strong> separa sólidos de distinto tamaño con un tamiz o colador (harina y salvado). "
     "La <strong>filtración</strong> separa un sólido de un líquido con un filtro (el café). La <strong>decantación</strong> deja que el sólido o el líquido más pesado se deposite en el fondo (agua y aceite, agua y tierra).",
     "La <strong>imantación</strong> separa materiales que el imán atrae (hierro) de los que no. La <strong>flotación</strong> aprovecha que algunos materiales flotan y otros se hunden. "
     "Muchas veces se combinan varios métodos, como en la potabilización del agua."],
    ["Tamización: sólidos de distinto tamaño.", "Filtración y decantación: sólidos y líquidos o líquidos que no se mezclan.", "Imantación y flotación."],
    ["Resolvé «Repasando, ando…» del capítulo 5 en el libro (pág. 63).",
     "<strong>Desafío de separación:</strong> un adulto prepara una mezcla de arena, sal, clips, piedritas y aserrín. Separá todos los componentes usando distintos métodos y escribí el orden que usaste.",
     "<strong>Cuadro:</strong> métodos de separación: qué separa · instrumento · ejemplo de la cocina.",
     "<strong>Lección oral:</strong> explicá cómo resolviste el desafío."],
    ["¿Qué método usarías para separar arroz de harina? ¿Y agua de aceite?", "¿Para qué sirve la imantación?", "Escribí los pasos que usaste en el desafío."],
    ["OMpBhukRHHI", "PRA9lQ3Vmfw"],
    bib("Mateo 13:47-49", "La red y los peces", ["Jesús comparó el reino de los cielos con “una red, que echada en el mar, recoge de toda clase de peces; y una vez llena, la sacan a la orilla; y sentados, recogen lo bueno en cestas, y lo malo echan fuera” (Mateo 13:47-48).",
        "Al final de los tiempos, Dios separará lo bueno de lo malo con justicia perfecta."],
        "¿Qué nos enseña esta parábola sobre la importancia de seguir a Jesús hoy?"))

# ------------------------------------------------------------------ Unidad 4 · Luz, sonido y fuerzas
# Capítulo 6 · La luz (PN 64-75)
S[23] = sem("La luz y las sombras", "Fuentes de luz; propagación en línea recta; materiales transparentes, translúcidos y opacos; sombras",
    [("PN", 64, 65), ("YA", 344, 347)],
    ["Hay <strong>cuerpos luminosos</strong>, que emiten luz propia (el Sol, una lámpara, el fuego), y <strong>cuerpos iluminados</strong>, que reflejan la luz que reciben (la Luna, una mesa). "
     "La luz viaja en <strong>línea recta</strong> y a una velocidad enorme: unos 300.000 km por segundo.",
     "Según cómo dejan pasar la luz, los materiales son <strong>transparentes</strong> (la dejan pasar y se ve a través: vidrio), <strong>translúcidos</strong> (dejan pasar parte, pero no se ve con claridad: papel manteca) "
     "y <strong>opacos</strong> (no la dejan pasar: madera). Los cuerpos opacos forman <strong>sombras</strong>, que cambian de tamaño según la distancia a la fuente de luz."],
    ["Cuerpos luminosos e iluminados.", "La luz viaja en línea recta, a 300.000 km/s.", "Transparentes, translúcidos y opacos · sombras."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades de la luz (págs. 344 a 347).",
     "<strong>Clasificación:</strong> reuní diez objetos de tu casa y probá con una linterna si son transparentes, translúcidos u opacos. Armá un cuadro.",
     "<strong>Teatro de sombras:</strong> recortá figuras de cartulina, pegalas en palitos y armá una función de sombras para la familia con una linterna y una sábana. Podés contar una historia bíblica.",
     "Medí la sombra de un palo clavado en el patio a las 9, a las 12 y a las 16. ¿Cuándo es más corta?"],
    ["¿Qué diferencia hay entre un cuerpo luminoso y uno iluminado?", "Da un ejemplo de material transparente, translúcido y opaco.", "¿Por qué cambia el tamaño de una sombra?"],
    ["ibvhJX2f2y8", "1QuuqzXnvwE"],
    bib("Génesis 1:3; Juan 8:12", "Sea la luz", ["Lo primero que Dios creó fue la luz: “Y dijo Dios: Sea la luz; y fue la luz” (Génesis 1:3).",
        "Jesús dijo: “Yo soy la luz del mundo; el que me sigue, no andará en tinieblas, sino que tendrá la luz de la vida” (Juan 8:12)."],
        "¿Qué significa que Jesús es la luz del mundo? ¿Qué «sombras» ilumina en nuestra vida?"))

S[24] = sem("La reflexión de la luz", "Reflexión de la luz; espejos planos y curvos; usos de los espejos",
    [("PN", 66, 67)],
    ["Cuando la luz choca contra una superficie, rebota: es la <strong>reflexión</strong>. Si la superficie es lisa y brillante, como un espejo o el agua quieta, la luz rebota ordenada y vemos una <strong>imagen</strong>; "
     "si es rugosa, la luz se dispersa en todas direcciones.",
     "En un <strong>espejo plano</strong>, la imagen es del mismo tamaño pero invertida de izquierda a derecha. Los <strong>espejos curvos</strong> agrandan o achican la imagen: los <strong>cóncavos</strong> (curvados hacia adentro) se usan para maquillarse o en los faros; "
     "los <strong>convexos</strong> (curvados hacia afuera) dan un campo de visión amplio, como los retrovisores y los espejos de las esquinas. Los periscopios usan espejos para ver por encima de obstáculos."],
    ["Reflexión: la luz rebota.", "Espejo plano: imagen igual, invertida de izquierda a derecha.", "Cóncavos y convexos: agrandan o achican."],
    ["<strong>Periscopio:</strong> construí un periscopio con una caja larga (de leche o de papas fritas) y dos espejitos inclinados a 45°.",
     "<strong>Escritura en espejo:</strong> escribí tu nombre de manera que se lea bien en el espejo.",
     "<strong>Cucharas espejo:</strong> mirá tu reflejo en las dos caras de una cuchara. ¿Qué cara es cóncava y cuál convexa? ¿Cómo se ve la imagen en cada una?",
     "Resolvé la evaluación integradora del 2.º trimestre."],
    ["¿Qué es la reflexión de la luz?", "¿Cómo es la imagen en un espejo plano?", "Da un ejemplo de uso de espejo cóncavo y uno de convexo."],
    ["6hhm552J_yI", "NJjbBRQZGyw"],
    bib("2 Corintios 3:18; Santiago 1:23-25", "Como en un espejo", ["Santiago compara la Palabra de Dios con un espejo: quien la oye y no la practica es como el que “considera en un espejo su rostro natural […] y luego olvida cómo era” (Santiago 1:23-24).",
        "Y Pablo dice que, mirando la gloria del Señor “como en un espejo”, somos transformados a su imagen (2 Corintios 3:18)."],
        "¿Por qué la Biblia es como un espejo? ¿Qué te mostró de vos esta semana?"))

S[25] = sem("La refracción, los colores y las lentes", "Refracción de la luz; descomposición de la luz blanca; el arcoíris; lentes convergentes y divergentes",
    [("PN", 68, 71), ("CN", 13, 14)],
    ["Cuando la luz pasa de un medio a otro (del aire al agua o al vidrio), cambia de velocidad y se desvía: es la <strong>refracción</strong>. Por eso un lápiz dentro de un vaso de agua parece quebrado.",
     "La luz blanca está formada por todos los colores. Al atravesar un <strong>prisma</strong> o las gotas de lluvia, se refracta y se <strong>descompone</strong> en los colores del <strong>arcoíris</strong>: rojo, naranja, amarillo, verde, azul, añil y violeta. "
     "Las <strong>lentes</strong> también refractan la luz: las <strong>convergentes</strong> (más gruesas en el centro, como la lupa) concentran los rayos y agrandan; las <strong>divergentes</strong> (más finas en el centro) los separan y achican."],
    ["Refracción: la luz se desvía al cambiar de medio.", "La luz blanca se descompone en siete colores.", "Lentes convergentes (lupa) y divergentes."],
    [CARP + "hacé la experiencia de la refracción de la luz (págs. 13 y 14).",
     "<strong>Arcoíris casero:</strong> poné un vaso con agua al sol sobre una hoja blanca, o un espejo dentro de una fuente con agua, y buscá el arcoíris. Dibujalo con sus colores en orden.",
     "<strong>Disco de Newton:</strong> pintá un círculo de cartón con los siete colores en sectores, hacelo girar rápido con un lápiz en el centro. ¿Qué color ves?",
     "<strong>Lupa de agua:</strong> poné una gota de agua sobre un film transparente encima de un texto. ¿Qué pasa con las letras?"],
    ["¿Qué es la refracción? Da un ejemplo.", "¿Qué colores forman la luz blanca?", "¿Qué diferencia hay entre una lente convergente y una divergente?"],
    ["XhIUO9aN0iE", "71GNWB6EpiI"],
    bib("Génesis 9:12-16", "El arco en las nubes", ["Después del diluvio, Dios dijo a Noé: “Mi arco he puesto en las nubes, el cual será por señal del pacto entre mí y la tierra. […] Y no habrá más diluvio de aguas para destruir toda carne” (Génesis 9:13, 15).",
        "Ahora sabemos cómo se forma el arcoíris, pero eso no le quita su significado: Dios lo eligió como señal de su promesa fiel."],
        "La próxima vez que veas un arcoíris, ¿de qué te vas a acordar?"))

S[26] = sem("La vista", "El ojo y sus partes; cómo vemos; defectos de la visión y anteojos; técnica de estudio; repaso del capítulo 6",
    [("PN", 72, 75), ("YA", 348, 351), ("CN", 21, 22)],
    ["Vemos porque la luz que reflejan los objetos entra en el <strong>ojo</strong>. Pasa por la <strong>córnea</strong>, atraviesa la <strong>pupila</strong> (el agujerito negro, que el <strong>iris</strong> agranda o achica según la luz) "
     "y el <strong>cristalino</strong>, una lente convergente que forma la imagen en la <strong>retina</strong>. Desde allí, el <strong>nervio óptico</strong> lleva la información al cerebro, que la interpreta.",
     "Algunas personas tienen <strong>miopía</strong> (ven mal de lejos) o <strong>hipermetropía</strong> (ven mal de cerca). Se corrigen con <strong>anteojos</strong>: lentes divergentes para la miopía y convergentes para la hipermetropía."],
    ["Córnea → pupila (iris) → cristalino → retina → nervio óptico → cerebro.", "El cristalino es una lente convergente.", "Miopía y hipermetropía se corrigen con lentes."],
    [CARP + "resolvé la «Evaluación de bloque 3» (capítulos 5 y 6, págs. 21 y 22).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de la vista (págs. 348 a 351) y «Repasando, ando…» del capítulo 6 en el libro (pág. 75).",
     "<strong>Pupilas:</strong> frente a un espejo, con un adulto, tapate los ojos un minuto y destapalos mirando la luz. ¿Qué pasa con tu pupila?",
     "<strong>Entrevista:</strong> preguntá a alguien de la familia que use anteojos qué problema de visión tiene y cómo se dio cuenta."],
    ["Nombrá en orden las partes del ojo por donde pasa la luz.", "¿Qué hace el iris?", "¿Qué es la miopía y cómo se corrige?"],
    ["uvCZMWt1m0U", "FRjsuotbbVk"],
    bib("Marcos 10:46-52", "Bartimeo recibe la vista", ["Bartimeo, un ciego que pedía limosna, gritó: “¡Jesús, Hijo de David, ten misericordia de mí!”. Jesús le preguntó qué quería, y él respondió: “Maestro, que recobre la vista”. “Y en seguida recobró la vista, y seguía a Jesús en el camino” (Marcos 10:47, 51-52).",
        "El ojo es un órgano maravilloso. Jesús, el Creador, pudo sanarlo con una palabra."],
        "¿Qué hizo Bartimeo después de recibir la vista? ¿Qué podemos aprender de él?"))

# Capítulo 7 · El sonido (PN 76-85)
S[27] = sem("El sonido y sus características", "Cómo se produce el sonido: vibraciones; intensidad, tono y timbre",
    [("PN", 76, 79), ("YA", 352, 356)],
    ["El <strong>sonido</strong> se produce cuando un objeto <strong>vibra</strong>: una cuerda de guitarra, el parche de un tambor, nuestras cuerdas vocales. Esas vibraciones se transmiten por el aire hasta nuestros oídos.",
     "Los sonidos tienen tres características. La <strong>intensidad</strong> distingue sonidos <strong>fuertes</strong> y <strong>débiles</strong> (depende de la fuerza de la vibración). El <strong>tono</strong> distingue sonidos <strong>agudos</strong> y <strong>graves</strong> "
     "(depende de la rapidez de la vibración: una cuerda corta y tensa suena más aguda). El <strong>timbre</strong> nos permite reconocer quién o qué produce el sonido (la voz de mamá, un piano o una flauta)."],
    ["El sonido se produce por vibraciones.", "Intensidad: fuerte o débil · tono: agudo o grave.", "Timbre: reconocer la fuente."],
    ["Resolvé en <em>Yo amo aprender 5</em> las actividades del sonido (págs. 352 a 356).",
     "<strong>Xilofón de botellas:</strong> llená botellas de vidrio con distintas cantidades de agua y golpealas suavemente con una cuchara. Ordenalas de grave a agudo y tocá una melodía de un himno.",
     "<strong>Guitarra de elásticos:</strong> estirá elásticos de distinto grosor sobre una caja abierta. ¿Cuál suena más agudo?",
     "<strong>Juego del timbre:</strong> con los ojos vendados, adiviná qué familiar habla o qué objeto suena."],
    ["¿Cómo se produce el sonido?", "Explicá la diferencia entre intensidad, tono y timbre.", "¿Qué botella sonó más aguda? ¿Por qué?"],
    ["xQBeSWXFVd8", "-zWDkzggPUk"],
    bib("Salmo 150", "Todo lo que respira alabe a Jehová", ["“Alabadle a son de bocina; Alabadle con salterio y arpa. Alabadle con pandero y danza; Alabadle con cuerdas y flautas. Alabadle con címbalos resonantes […]. Todo lo que respira alabe a JAH” (Salmo 150:3-6).",
        "Trompetas, arpas, panderos, flautas, címbalos: cada instrumento vibra de una manera distinta. Dios creó el sonido y la música para que lo alabemos."],
        "¿Qué instrumento te gustaría tocar para alabar a Dios? Canten juntos un himno en familia."))

S[28] = sem("La propagación del sonido y el eco", "El sonido viaja por sólidos, líquidos y gases; no viaja en el vacío; velocidad del sonido; el eco",
    [("PN", 80, 81), ("CN", 15, 16)],
    ["El sonido necesita un <strong>medio material</strong> para propagarse: viaja por el aire (gas), por el agua (líquido) y por la madera o el metal (sólidos). En el <strong>vacío</strong>, como en el espacio, no hay sonido.",
     "El sonido viaja a unos <strong>340 metros por segundo</strong> en el aire, mucho más lento que la luz. Por eso en una tormenta vemos el relámpago antes de oír el trueno. "
     "Cuando el sonido choca contra una superficie grande y lejana, rebota y vuelve: es el <strong>eco</strong>. Los murciélagos y los delfines se orientan con ecos."],
    ["Sólidos, líquidos y gases transmiten el sonido; el vacío no.", "Velocidad del sonido en el aire: 340 m/s.", "Eco: el sonido rebota y vuelve."],
    [CARP + "hacé la experiencia del sonido con una percha (págs. 15 y 16).",
     "<strong>Teléfono de vasos:</strong> armá un teléfono con dos vasos de plástico y un hilo tenso. Probá hablar con el hilo flojo. ¿Qué pasa?",
     "<strong>Tormenta:</strong> en la próxima tormenta, contá los segundos entre el relámpago y el trueno. Multiplicá por 340 para saber a cuántos metros cayó el rayo.",
     "Resolvé la evaluación mensual."],
    ["¿Por qué no hay sonido en el espacio?", "¿Por qué vemos el relámpago antes de oír el trueno?", "¿Qué es el eco? ¿Qué animales lo usan?"],
    ["W7Z5S3wPKEQ", "3PtHvQgNYwA"],
    bib("1 Reyes 19:11-13", "Un silbo apacible", ["Dios le habló a Elías en el monte. Pasó un viento fuerte, un terremoto y un fuego, “pero Jehová no estaba” en ellos. “Y tras el fuego un silbo apacible y delicado”: allí estaba Dios (1 Reyes 19:11-12).",
        "No siempre lo más fuerte es lo más importante. A veces Dios nos habla en el silencio y la quietud."],
        "¿Tenés momentos de silencio para orar y escuchar a Dios? ¿Cuándo podrías tenerlos?"))

S[29] = sem("La audición", "El oído y sus partes; cómo oímos; el cuidado de la audición; la contaminación sonora; repaso del capítulo 7",
    [("PN", 82, 85), ("YA", 357, 360)],
    ["El <strong>oído</strong> tiene tres partes. El <strong>oído externo</strong> (la oreja y el conducto auditivo) capta el sonido. En el <strong>oído medio</strong>, el <strong>tímpano</strong> vibra y mueve tres huesecillos diminutos: martillo, yunque y estribo. "
     "En el <strong>oído interno</strong>, la <strong>cóclea</strong> (o caracol) transforma las vibraciones en señales que el <strong>nervio auditivo</strong> lleva al cerebro.",
     "Los ruidos muy fuertes o continuos dañan el oído. La <strong>contaminación sonora</strong> (tránsito, música muy alta, máquinas) afecta la salud y el descanso. Hay que cuidar los oídos: bajar el volumen de los auriculares y protegerse de los ruidos fuertes."],
    ["Oído externo, medio (tímpano y huesecillos) e interno (cóclea).", "El nervio auditivo lleva la información al cerebro.", "Cuidar los oídos: volumen bajo, protección."],
    [CARP + "resolvé la «Evaluación de bloque 4» (capítulos 7 y 8, págs. 23 y 24). La parte del capítulo 8 la completás en la semana 32.",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades del oído (págs. 357 a 360) y «Repasando, ando…» del capítulo 7 en el libro (pág. 85).",
     "<strong>Mapa de ruidos:</strong> durante un día, anotá los sonidos de tu casa y tu barrio. Clasificalos en agradables y molestos, fuertes y débiles.",
     "<strong>Maqueta del oído:</strong> dibujá o modelá con plastilina las partes del oído con sus nombres."],
    ["Nombrá las tres partes del oído y qué hay en cada una.", "¿Qué es la contaminación sonora?", "Escribí tres consejos para cuidar los oídos."],
    ["RGypVuzAqkc", "FDMS_6ZYYbs"],
    bib("Juan 10:27; Romanos 10:17", "Mis ovejas oyen mi voz", ["Jesús dijo: “Mis ovejas oyen mi voz, y yo las conozco, y me siguen” (Juan 10:27). Y Pablo escribe: “La fe es por el oír, y el oír, por la palabra de Dios” (Romanos 10:17).",
        "Así como reconocemos el timbre de la voz de alguien que queremos, las ovejas reconocen la voz de su pastor."],
        "¿Cómo podemos aprender a reconocer la voz de Jesús?"))

# Capítulo 8 · Las fuerzas (PN 86-95)
S[30] = sem("Las fuerzas y sus efectos", "Qué es una fuerza; efectos: mover, frenar, cambiar de dirección, deformar; representación de las fuerzas",
    [("PN", 86, 89)],
    ["Una <strong>fuerza</strong> es una acción que puede <strong>poner en movimiento</strong> un cuerpo, <strong>frenarlo</strong>, <strong>cambiar su dirección</strong> o <strong>deformarlo</strong>. Empujar un carrito, patear una pelota, estirar un elástico o amasar son ejemplos de fuerzas.",
     "Las fuerzas se representan con <strong>flechas</strong> (vectores): el largo indica la <strong>intensidad</strong> (cuánta fuerza), la línea indica la <strong>dirección</strong> (horizontal, vertical) y la punta indica el <strong>sentido</strong> (hacia dónde). "
     "Cuando varias fuerzas actúan sobre un cuerpo, se suman o se restan; si se equilibran, el cuerpo no se mueve, como en una cinchada pareja."],
    ["Fuerza: mueve, frena, cambia la dirección o deforma.", "Se representa con una flecha: intensidad, dirección y sentido.", "Fuerzas equilibradas: el cuerpo no se mueve."],
    ["<strong>Cuadro de efectos:</strong> anotá diez acciones de tu día (abrir una puerta, amasar, frenar la bici) y qué efecto produce la fuerza en cada una.",
     "<strong>Cinchada en familia:</strong> hagan una cinchada con una soga. Dibujá las fuerzas con flechas cuando están equilibradas y cuando un equipo gana.",
     "<strong>Dinamómetro casero:</strong> colgá un elástico de un clavo con un vaso de plástico abajo. Agregá monedas y medí cuánto se estira con cada una.",
     "<strong>Lección oral:</strong> explicá con flechas qué pasa cuando dos personas empujan una mesa hacia el mismo lado y hacia lados opuestos."],
    ["¿Qué es una fuerza? Nombrá sus efectos.", "¿Qué indican el largo, la dirección y la punta de la flecha?", "¿Qué pasa cuando las fuerzas están equilibradas?"],
    ["eGS0ZHEPlEM", "PyQALWfGv7w"],
    bib("Filipenses 4:13; Isaías 40:29-31", "La fuerza que viene de Dios", ["“Él da esfuerzo al cansado, y multiplica las fuerzas al que no tiene ningunas. […] Los que esperan a Jehová tendrán nuevas fuerzas; levantarán alas como las águilas” (Isaías 40:29, 31).",
        "Pablo dijo: “Todo lo puedo en Cristo que me fortalece” (Filipenses 4:13). Hay una fuerza que no se mide con dinamómetro: la que Dios da a sus hijos."],
        "¿En qué situación necesitás que Dios te dé fuerzas?"))

S[31] = sem("La gravedad y el rozamiento", "Fuerzas a distancia: la gravedad y el peso; fuerzas de contacto: el rozamiento",
    [("PN", 90, 93)],
    ["Algunas fuerzas actúan <strong>a distancia</strong>, sin tocar el cuerpo. La <strong>gravedad</strong> es la fuerza con que la Tierra atrae todos los cuerpos hacia su centro: por eso las cosas caen. "
     "El <strong>peso</strong> es la fuerza con que la Tierra atrae a un cuerpo. En la Luna, la gravedad es seis veces menor: allí pesaríamos mucho menos. El imán también actúa a distancia.",
     "Otras fuerzas actúan por <strong>contacto</strong>. El <strong>rozamiento</strong> (o fricción) aparece cuando dos superficies se tocan y se deslizan: se opone al movimiento y lo frena. "
     "Es mayor en superficies rugosas. Gracias a él podemos caminar sin resbalar y los autos pueden frenar; pero también desgasta las piezas, y por eso se usan lubricantes."],
    ["Gravedad: la Tierra atrae los cuerpos (peso).", "En la Luna pesamos seis veces menos.", "Rozamiento: se opone al movimiento; mayor en superficies rugosas."],
    ["<strong>Caída libre:</strong> dejá caer al mismo tiempo, desde la misma altura, una pelota y una hoja de papel. Después hacé un bollo con la hoja y repetí. ¿Qué cambió? ¿Por qué?",
     "<strong>Rampa:</strong> armá una rampa con una tabla y hacé deslizar un autito sobre madera, tela, papel de lija y papel aluminio. Medí cuánto avanza en cada caso y armá un cuadro.",
     "<strong>Cuadro comparativo:</strong> fuerzas a distancia y de contacto: ejemplos · efectos.",
     "<strong>Investigación:</strong> Isaac Newton describió la ley de la gravedad. Averiguá qué pensaba sobre Dios y la creación."],
    ["¿Qué es la gravedad? ¿Qué es el peso?", "¿Por qué pesaríamos menos en la Luna?", "¿Qué es el rozamiento? Da un ejemplo en que ayuda y uno en que molesta."],
    ["RbLVKuexyYg", "N660JYAsTDI"],
    bib("Colosenses 1:16-17; Hebreos 1:3", "Todas las cosas en Él subsisten", ["Pablo escribe sobre Jesús: “Porque en él fueron creadas todas las cosas […]. Y él es antes de todas las cosas, y todas las cosas en él subsisten” (Colosenses 1:16-17). Y Hebreos dice que Él “sustenta todas las cosas con la palabra de su poder” (Hebreos 1:3).",
        "Newton descubrió que la gravedad mantiene unidos a los planetas y las estrellas. La Biblia nos dice que detrás de ese orden está Jesús, que sostiene todo."],
        "¿Qué significa que Jesús «sostiene» todas las cosas? ¿Cómo te sostiene a vos?"))

S[32] = sem("Repaso final y evaluación integradora anual", "Técnica de estudio; repaso del capítulo 8 y de todo el año",
    [("PN", 94, 95)],
    ["¡Llegamos al final del año! Recorrimos el cuerpo humano y la nutrición, los alimentos, el agua y sus ambientes, la Luna, las mezclas, la luz, el sonido y las fuerzas.",
     "Mirá tu cuaderno de ciencias: ¿cuántas experiencias hiciste? Elegí la que más te gustó y prepará una presentación para la familia. "
     "Recordá los pasos de la investigación científica: pregunta · hipótesis · experimento · resultados · conclusión."],
    ["Nutrición · alimentos · agua · ambientes acuáticos.", "Luna · mezclas · luz · sonido · fuerzas.", "Pregunta → hipótesis → experimento → conclusión."],
    ["Resolvé «Repasando, ando…» del capítulo 8 en el libro (pág. 95) y terminá la «Evaluación de bloque 4» de la carpeta.",
     "<strong>Feria de ciencias en casa:</strong> elegí tres experiencias del año, preparalas de nuevo y presentalas a la familia con carteles que expliquen qué pasa y por qué.",
     "<strong>Carta al Creador:</strong> escribí una oración de agradecimiento a Dios por tres cosas de la creación que descubriste este año.",
     "Resolvé la evaluación integradora anual."],
    ["¿Qué experiencia del año te gustó más? ¿Qué aprendiste con ella?", "Escribí los pasos de una investigación científica.", "¿Qué cosa de la creación te asombró más este año?"],
    ["wh-pKrArCKs", "ZykXgSqet6A"],
    bib("Romanos 1:20; Salmo 19:1", "Las obras de Dios se ven en la creación", ["“Los cielos cuentan la gloria de Dios, Y el firmamento anuncia la obra de sus manos” (Salmo 19:1). Y Pablo escribe: “Las cosas invisibles de él, su eterno poder y deidad, se hacen claramente visibles desde la creación del mundo, siendo entendidas por medio de las cosas hechas” (Romanos 1:20).",
        "Estudiar ciencias naturales es mirar las obras de Dios y conocer un poco más de su poder y su sabiduría."],
        "¿Qué aprendiste de Dios estudiando su creación este año?"))

IMAGENES = {
    2: ("Digestive system diagram es.svg", "El sistema digestivo", "El <strong>sistema digestivo</strong> humano: el tubo digestivo y sus glándulas anexas."),
    3: ("Circulatory System es.svg", "El sistema circulatorio", "El <strong>sistema circulatorio</strong>: en rojo, las arterias; en azul, las venas."),
    7: ("Fruits and Vegetables in Boquete, Panama.jpg", "Frutas y verduras", "Frutas y verduras de muchos colores: la base de una <strong>alimentación equilibrada</strong>."),
    10: ("Aerial view of the Lower Paraná Delta, 2009-03-25.jpg", "El delta del Paraná", "El <strong>delta del Paraná</strong> visto desde el aire: un gran humedal, ambiente de transición entre el agua y la tierra."),
    13: ("Perito Moreno Glacier Patagonia Argentina Luca Galuzzi 2005.JPG", "El glaciar Perito Moreno", "El glaciar <strong>Perito Moreno</strong>: los glaciares guardan buena parte del agua dulce del planeta."),
    16: ("Full Moon Luc Viatour.jpg", "La Luna llena", "La <strong>Luna llena</strong>: se ven sus «mares» oscuros y sus cráteres. Brilla porque refleja la luz del Sol."),
    18: ("Aldrin Apollo 11 original.jpg", "Buzz Aldrin en la Luna", "<strong>Buzz Aldrin</strong> camina sobre la Luna en 1969, durante la misión Apolo 11."),
    25: ("Prism flat rainbow (cropped).jpg", "Un prisma descompone la luz", "Un <strong>prisma</strong> descompone la luz blanca en los colores del arcoíris."),
    26: ("Schematic diagram of the human eye-es.svg", "Esquema del ojo humano", "Las partes del <strong>ojo humano</strong>: córnea, iris, pupila, cristalino, retina y nervio óptico."),
}
SEMANAS = S
for _n, _img in IMAGENES.items():
    S[_n]["imagen"] = _img


EVALUACIONES = {
    4: dict(tipo="mensual", n=1, titulo="Evaluación mensual 1", semanas=(1, 4),
        consignas=["<strong>Nutrición:</strong> nombrá los cuatro sistemas que intervienen y la función de cada uno.",
                   "<strong>Digestión:</strong> ordená: intestino delgado · boca · estómago · esófago · intestino grueso · faringe.",
                   "<strong>Circulación:</strong> ¿qué diferencia hay entre arterias y venas? ¿Qué hacen los glóbulos rojos?",
                   "<strong>Respiración:</strong> ¿qué gases se intercambian en los alvéolos?",
                   "<strong>Excreción:</strong> ¿qué órganos forman la orina?",
                   "<strong>Experiencia:</strong> contá qué hiciste en la experiencia de la saliva y qué concluiste.",
                   "<strong>Mirada bíblica:</strong> ¿qué nos enseña 1 Corintios 12 sobre los miembros del cuerpo?"],
        claves=["Digestivo (transforma alimentos), respiratorio (oxígeno), circulatorio (transporta), excretor (elimina desechos).",
                "Boca → faringe → esófago → estómago → intestino delgado → intestino grueso.", "Arterias salen del corazón, venas vuelven · llevan oxígeno.",
                "Entra oxígeno a la sangre y sale dióxido de carbono.", "Los riñones.", "La saliva empieza a transformar los alimentos (digestión química).",
                "Que cada miembro es necesario y todos se necesitan."]),
    8: dict(tipo="mensual", n=2, titulo="Evaluación mensual 2", semanas=(5, 8),
        consignas=["<strong>Autótrofos y heterótrofos:</strong> explicá la diferencia con un ejemplo de cada uno.",
                   "<strong>Nutrientes:</strong> completá el cuadro: nutriente · función · dos alimentos (hidratos, proteínas, lípidos, vitaminas).",
                   "<strong>Rótulos:</strong> ¿qué información tiene un rótulo? ¿Qué indican los sellos negros?",
                   "<strong>Alimentación equilibrada:</strong> armá un almuerzo equilibrado según la Gráfica de la alimentación diaria.",
                   "<strong>Conservación:</strong> nombrá cuatro métodos y explicá por qué funcionan.",
                   "📒 <strong>Carpeta de Polimanual:</strong> si no lo hiciste, resolvé la «Evaluación de bloque 1» (págs. 17 y 18).",
                   "<strong>Mirada bíblica:</strong> ¿qué decidió Daniel sobre la comida y qué pasó?"],
        claves=["Autótrofos fabrican su alimento (plantas) · heterótrofos comen otros seres vivos (animales).",
                "Hidratos: energía (pan, arroz) · proteínas: construir (carne, huevo) · lípidos: energía (aceite, nueces) · vitaminas: regular (frutas, verduras).",
                "Ingredientes, vencimiento, información nutricional · exceso de azúcar, grasas o sodio.", "Debe incluir verduras, un cereal o legumbre, una proteína y agua.",
                "Frío, calor, secado, salado: impiden que crezcan los microorganismos.", "Se corrige con los capítulos 1 y 2 del libro de Polimanual.",
                "Comer legumbres y agua · estaban más sanos y Dios los bendijo."]),
    12: dict(tipo="trimestral", n=3, titulo="Integradora del 1.er trimestre", semanas=(1, 12),
        consignas=["<strong>El viaje de una manzana:</strong> contá qué pasa con una manzana desde que la comés hasta que sus nutrientes llegan a las células y se eliminan los desechos. Nombrá los cuatro sistemas.",
                   "<strong>Alimentos:</strong> clasificá en energéticos, constructores y reguladores: fideos, lentejas, naranja, aceite, huevo, zanahoria.",
                   "<strong>Ambientes acuáticos:</strong> armá un cuadro comparativo de río, lago, mar y humedal.",
                   "<strong>Factores:</strong> ¿por qué en el fondo del mar no hay algas?",
                   "<strong>Plantas acuáticas:</strong> explicá una adaptación de una planta flotante.",
                   "<strong>Animales acuáticos:</strong> nombrá tres adaptaciones al medio acuático.",
                   "<strong>Lección oral:</strong> presentá tu ficha de un animal del Mar Argentino.",
                   "<strong>Mirada bíblica:</strong> ¿qué nos muestra Marcos 4:35-41 sobre quién es Jesús?"],
        claves=["Boca y digestión → absorción en el intestino → circulatorio la lleva → respiratorio aporta oxígeno → excretor elimina desechos.",
                "Energéticos: fideos, aceite · constructores: lentejas, huevo · reguladores: naranja, zanahoria.",
                "Se valora: tipo de agua, movimiento, seres vivos y ejemplo.", "Porque no llega la luz y no pueden hacer fotosíntesis.",
                "Tejidos con aire que la hacen flotar (camalote).", "Forma hidrodinámica, aletas, branquias, capa de grasa.",
                "Se valora la claridad y el vocabulario.", "Que es Dios: tiene poder sobre la creación."]),
    16: dict(tipo="mensual", n=4, titulo="Evaluación mensual 4", semanas=(13, 16),
        consignas=["<strong>Hidrósfera:</strong> ¿qué porcentaje del agua es salada y cuánta agua dulce está disponible?",
                   "<strong>Ciclo del agua:</strong> dibujá el ciclo con sus etapas.",
                   "<strong>Paisaje:</strong> explicá qué es la erosión y la sedimentación.",
                   "<strong>Agua potable:</strong> ¿cómo se potabiliza el agua? ¿Qué mostró tu filtro casero?",
                   "<strong>La Luna:</strong> nombrá tres características de la Luna y explicá por qué brilla.",
                   "📒 <strong>Carpeta de Polimanual:</strong> si no lo hiciste, resolvé la «Evaluación de bloque 2» (págs. 19 y 20).",
                   "<strong>Mirada bíblica:</strong> ¿qué agua ofreció Jesús a la mujer samaritana?"],
        claves=["97 % salada · menos del 1 % disponible en ríos y lagos.", "Evaporación → condensación → precipitación → escurrimiento e infiltración.",
                "Erosión: el agua desgasta las rocas · sedimentación: deposita los materiales.", "Filtrado, decantación y cloración · el filtro retiene partículas, pero el agua no queda potable.",
                "Satélite, sin atmósfera, con cráteres · refleja la luz del Sol.", "Se corrige con los capítulos 3 y 4 del libro de Polimanual.", "El agua viva: la vida eterna."]),
    20: dict(tipo="mensual", n=5, titulo="Evaluación mensual 5", semanas=(17, 20),
        consignas=["<strong>Fases:</strong> dibujá y nombrá las cuatro fases principales de la Luna. ¿Cuánto dura el ciclo?",
                   "<strong>Misma cara:</strong> ¿por qué vemos siempre la misma cara de la Luna?",
                   "<strong>Eclipses:</strong> dibujá la posición del Sol, la Tierra y la Luna en un eclipse de Sol y en uno de Luna.",
                   "<strong>Mareas:</strong> ¿qué relación tienen con la Luna?",
                   "<strong>Mezclas:</strong> clasificá en homogéneas y heterogéneas: agua con azúcar, ensalada, aire, agua con aceite, mate cocido, agua con arena.",
                   "<strong>Mirada bíblica:</strong> ¿por qué podemos decir que somos como la Luna?"],
        claves=["Nueva, cuarto creciente, llena, cuarto menguante · unos 29 días y medio.", "Porque tarda lo mismo en girar sobre sí misma que alrededor de la Tierra.",
                "Sol: Sol–Luna–Tierra · Luna: Sol–Tierra–Luna.", "La gravedad de la Luna atrae el agua de los océanos.",
                "Homogéneas: agua con azúcar, aire, mate cocido · heterogéneas: ensalada, agua con aceite, agua con arena.", "Porque no tenemos luz propia: reflejamos la luz de Cristo."]),
    24: dict(tipo="trimestral", n=6, titulo="Integradora del 2.º trimestre", semanas=(13, 24),
        consignas=["<strong>Agua:</strong> explicá por qué hay que cuidar el agua dulce, con datos de su distribución.",
                   "<strong>Luna:</strong> armá un cuadro comparativo de la Tierra y la Luna.",
                   "<strong>Soluciones:</strong> en el agua con sal, ¿cuál es el soluto y cuál el solvente? ¿Cómo separarías la sal?",
                   "<strong>Métodos de separación:</strong> ¿qué método usarías para separar: arena y agua · harina y salvado · clavos y arena · agua y aceite?",
                   "<strong>Luz:</strong> clasificá en transparentes, translúcidos y opacos: vidrio, papel manteca, cartón, agua, madera, bolsa de nailon esmerilada.",
                   "<strong>Reflexión:</strong> ¿cómo es la imagen en un espejo plano? Da un uso de los espejos convexos.",
                   "<strong>Experiencia:</strong> contá el desafío de separación que resolviste y los métodos que usaste.",
                   "<strong>Mirada bíblica:</strong> ¿qué significa que Jesús es la luz del mundo?"],
        claves=["Solo el 3 % es dulce y casi toda está congelada o es subterránea.", "Tamaño, atmósfera, agua, vida, luz propia: la Luna no tiene atmósfera, ni agua líquida, ni vida, ni luz propia.",
                "Soluto: sal · solvente: agua · por evaporación.", "Filtración o decantación · tamización · imantación · decantación.",
                "Transparentes: vidrio, agua · translúcidos: papel manteca, bolsa esmerilada · opacos: cartón, madera.",
                "Del mismo tamaño, invertida de izquierda a derecha · retrovisores o espejos de esquina.", "Se valora el orden de los métodos.",
                "Que nos muestra la verdad, nos guía y nos saca de las tinieblas del pecado."]),
    28: dict(tipo="mensual", n=7, titulo="Evaluación mensual 7", semanas=(25, 28),
        consignas=["<strong>Refracción:</strong> ¿por qué un lápiz parece quebrado dentro de un vaso de agua?",
                   "<strong>Colores:</strong> ¿cómo se forma el arcoíris? Nombrá sus colores en orden.",
                   "<strong>Lentes:</strong> ¿qué tipo de lente es la lupa? ¿Y el cristalino?",
                   "<strong>La vista:</strong> ordená el recorrido de la luz en el ojo.",
                   "<strong>Sonido:</strong> explicá la diferencia entre intensidad, tono y timbre con un ejemplo de cada uno.",
                   "<strong>Propagación:</strong> ¿por qué no hay sonido en el espacio? ¿Qué es el eco?",
                   "<strong>Mirada bíblica:</strong> ¿qué señal eligió Dios para recordar su promesa a Noé?"],
        claves=["Porque la luz se desvía al pasar del agua al aire (refracción).", "La luz se refracta en las gotas · rojo, naranja, amarillo, verde, azul, añil, violeta.",
                "Convergente · convergente.", "Córnea → pupila → cristalino → retina → nervio óptico → cerebro.",
                "Intensidad: fuerte o débil (gritar o susurrar) · tono: agudo o grave (silbato o tambor) · timbre: reconocer la voz de alguien.",
                "Porque no hay un medio material · el sonido que rebota y vuelve.", "El arcoíris."]),
    32: dict(tipo="anual", n=8, titulo="Integradora anual", semanas=(1, 32),
        consignas=["<strong>Nutrición:</strong> explicá con un esquema cómo trabajan juntos los sistemas digestivo, respiratorio, circulatorio y excretor.",
                   "<strong>Alimentación:</strong> armá un menú de un día equilibrado y explicá qué nutrientes aporta.",
                   "<strong>Agua:</strong> describí el ciclo del agua y explicá dos formas de cuidarla en casa.",
                   "<strong>Ambientes acuáticos:</strong> elegí un ambiente y describí sus condiciones, un ser vivo y sus adaptaciones.",
                   "<strong>Luna:</strong> explicá por qué cambian las fases de la Luna.",
                   "<strong>Mezclas:</strong> proponé cómo separar una mezcla de arena, sal y limaduras de hierro.",
                   "<strong>Luz y sonido:</strong> armá un cuadro comparativo: cómo se propagan · velocidad · qué órgano los percibe.",
                   "<strong>Fuerzas:</strong> dibujá con flechas dos fuerzas equilibradas y explicá un ejemplo de rozamiento útil.",
                   "📒 <strong>Carpeta de Polimanual:</strong> si no lo hiciste, terminá la «Evaluación de bloque 4» (págs. 23 y 24).",
                   "<strong>Mirada bíblica:</strong> según Romanos 1:20, ¿qué podemos conocer de Dios al estudiar la creación?"],
        claves=["Digestivo → nutrientes a la sangre · respiratorio → oxígeno · circulatorio los lleva a las células · excretor elimina desechos.",
                "Debe incluir todos los grupos de la Gráfica de la alimentación diaria.", "Evaporación, condensación, precipitación, escurrimiento · cerrar la canilla, duchas cortas, reparar pérdidas.",
                "Respuesta según el ambiente elegido.", "Porque según su posición respecto del Sol y la Tierra vemos iluminada una parte distinta.",
                "Imantación (hierro) → disolver en agua y filtrar (arena) → evaporación (sal).",
                "Luz: en línea recta, también en el vacío, 300.000 km/s, ojo · sonido: necesita un medio, 340 m/s, oído.",
                "Flechas iguales en sentidos opuestos · por ejemplo, caminar sin resbalar o frenar.", "Se corrige con los capítulos 7 y 8 del libro de Polimanual.",
                "Su eterno poder y su deidad."]),
}
