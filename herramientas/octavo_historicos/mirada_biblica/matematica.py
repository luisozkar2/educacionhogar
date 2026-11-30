"""Mirada bíblica de Matemática 1 (citas: Reina-Valera 1960)."""

HERO = "Todo, mirado con los anteojos de la Biblia."
INTRO = ("La matemática descubre el orden que Dios puso en su creación: los números, las formas y las medidas no los "
         "inventamos, los encontramos.")
ANTEOJOS = [
    "El orden, la medida y el número en la creación; la capacidad de razonar, que es parte de la imagen de Dios",
    "Las balanzas falsas, las estadísticas engañosas, el cálculo usado para el egoísmo",
    "Jesús perdona nuestra deuda (Colosenses 2:14); Dios es fiel y no cambia, como una ley que siempre se cumple",
    "Medir con justicia, administrar bien, planificar antes de construir (Lucas 14:28)",
]
UNIDADES = {
    "u1": ("Él cuenta el número de las estrellas; A todas ellas llama por sus nombres", "Salmo 147:4"),
    "u2": ("Enséñanos de tal modo a contar nuestros días, Que traigamos al corazón sabiduría", "Salmo 90:12"),
    "u3": ("pues Dios no es Dios de confusión, sino de paz", "1 Corintios 14:33"),
    "u4": ("No os engañéis; Dios no puede ser burlado: pues todo lo que el hombre sembrare, eso también segará", "Gálatas 6:7"),
    "u5": ("Cuando formaba los cielos, allí estaba yo; Cuando trazaba el círculo sobre la faz del abismo", "Proverbios 8:27"),
    "u6": ("¿Quién midió las aguas con el hueco de su mano y los cielos con su palmo, con tres dedos juntó el polvo de la "
           "tierra, y pesó los montes con balanza y con pesas los collados?", "Isaías 40:12"),
    "u7": ("Reconócelo en todos tus caminos, Y él enderezará tus veredas", "Proverbios 3:6"),
    "u8": ("La suerte se echa en el regazo; Mas de Jehová es la decisión de ella", "Proverbios 16:33"),
}
S = {}
S[1] = dict(ref="Génesis 15:5 · Salmo 147:4 · HM 1, p. 2", titulo="Contar las estrellas",
    texto=["Dios sacó a Abraham afuera de noche y le dijo: “Mira ahora los cielos, y cuenta las estrellas, si las puedes "
           "contar” (Génesis 15:5). Abraham no podía, pero Dios sí: “Él cuenta el número de las estrellas; A todas ellas "
           "llama por sus nombres” (Salmo 147:4).",
           "Contar, ordenar y comparar es algo propio del ser humano, porque fuimos creados con pensamiento (HM 1, p. 2). "
           "La jerarquía de las operaciones también es un orden: si cada uno resolviera en el orden que quisiera, nadie "
           "llegaría al mismo resultado."],
    conversar="¿Por qué hace falta que todos respeten el mismo orden al resolver un cálculo? ¿Dónde más hace falta un orden común?")
S[2] = dict(ref="Mateo 18:23-35 · Colosenses 2:14", titulo="Deudas y perdón",
    texto=["Los números negativos sirven para representar deudas. Jesús contó la historia de un siervo que debía diez mil "
           "talentos, una cifra imposible de pagar, y el rey se la perdonó entera. Pero ese mismo siervo no quiso "
           "perdonarle a un compañero una deuda de cien denarios (Mateo 18:23-35).",
           "La Biblia dice que nuestra deuda con Dios era así de grande, y que Jesús la canceló en la cruz, “anulando el "
           "acta de los decretos que había contra nosotros” (Colosenses 2:14). Una deuda de −10 000 que pasa a 0: eso es "
           "la gracia."],
    conversar="En la parábola, ¿cuánto más grande era la deuda perdonada que la que el siervo no quiso perdonar? ¿Qué nos enseña?")
S[3] = dict(ref="Mateo 18:21-22 · Génesis 22:17 · HM 3, p. 1", titulo="Setenta veces siete",
    texto=["Pedro preguntó si había que perdonar hasta siete veces, y Jesús respondió: “No te digo hasta siete, sino aun "
           "hasta setenta veces siete” (Mateo 18:22). No era para llevar la cuenta, sino para decir: siempre.",
           "Las potencias muestran cómo algo crece muy rápido. Dios le prometió a Abraham multiplicar su descendencia “como "
           "las estrellas del cielo y como la arena que está a la orilla del mar” (Génesis 22:17). En Egipto, la familia "
           "de Israel pasó de 70 personas a una nación de más de dos millones (HM 3, p. 1)."],
    conversar="Calculá 70 · 7. ¿Te parece que Jesús quería que contáramos las veces que perdonamos?")
S[4] = dict(ref="Lucas 14:28-30 · Proverbios 21:5", titulo="Calcular antes de construir",
    texto=["Jesús dio un ejemplo muy matemático: “¿quién de vosotros, queriendo edificar una torre, no se sienta primero y "
           "calcula los gastos, a ver si tiene lo que necesita para acabarla?” (Lucas 14:28). Planificar y calcular es "
           "una forma de sabiduría.",
           "Proverbios lo confirma: los pensamientos del diligente llevan a la abundancia, pero el apresurado termina en "
           "pobreza (Proverbios 21:5). Repasar la unidad y revisar cada cuenta antes de la evaluación es parte de esa "
           "diligencia."],
    conversar="¿En qué situación de tu vida hace falta «calcular los gastos» antes de empezar algo?")
S[5] = dict(ref="Juan 6:5-13 · Génesis 14:20 · HM 2", titulo="Panes, peces y fracciones",
    texto=["Cinco panes y dos peces para cinco mil hombres: ninguna división alcanzaba. Pero Jesús los repartió, todos "
           "comieron, y sobraron doce cestas (Juan 6:5-13). La matemática describe lo normal; Dios puede hacer más.",
           "La Biblia usa fracciones desde muy temprano: Abraham dio a Melquisedec “los diezmos de todo” (Génesis 14:20), "
           "es decir, la décima parte: 1/10 o 0,1. Abraham venía de Ur, en Sumeria, donde se registraban medidas y "
           "cuentas en tablillas de arcilla (HM 2, p. 5)."],
    conversar="Si alguien gana $45 000 y da el diezmo, ¿cuánto da? Escribilo como fracción y como decimal.")
S[6] = dict(ref="Mateo 25:14-30", titulo="Los talentos y la buena administración",
    texto=["En la parábola de los talentos, un señor reparte 5, 2 y 1 talento entre tres siervos. Los dos primeros "
           "duplican lo recibido: ganan el 100 %. El tercero entierra su talento por miedo y no gana nada (Mateo 25:14-30).",
           "Las operaciones con fracciones y decimales nos ayudan a administrar: repartir, calcular porcentajes, comparar "
           "precios. La parábola enseña que lo que tenemos (dinero, tiempo, capacidades) es un regalo de Dios para "
           "hacerlo crecer con responsabilidad."],
    conversar="Si los siervos hubieran ganado la mitad de lo recibido, ¿cuánto tendría cada uno? ¿Qué «talentos» te dio Dios a vos?")
S[7] = dict(ref="Jeremías 33:22 · Salmo 147:4", titulo="Números demasiado grandes",
    texto=["La notación científica sirve para escribir números enormes, como la cantidad de estrellas o de granos de "
           "arena. La Biblia usa esas mismas imágenes para hablar de lo incontable: “Como no puede ser contado el ejército "
           "del cielo, ni la arena del mar se puede medir” (Jeremías 33:22).",
           "Hoy se estima que hay más de 10<sup>22</sup> estrellas en el universo. Para nosotros es un número imposible de "
           "imaginar; para Dios, cada una tiene nombre (Salmo 147:4). La grandeza de los números nos recuerda la grandeza "
           "de Dios."],
    conversar="Escribí en notación científica un número muy grande que conozcas. ¿Qué te hace pensar sobre Dios?")
S[8] = dict(ref="Salmo 90:4,12", titulo="Contar nuestros días",
    texto=["Moisés oró: “Enséñanos de tal modo a contar nuestros días, Que traigamos al corazón sabiduría” (Salmo 90:12). "
           "No se trata solo de saber cuántos días tiene el año, sino de usar bien el tiempo.",
           "En el mismo salmo dice que mil años, para Dios, son “como el día de ayer” (Salmo 90:4). Las fracciones nos "
           "ayudan a ver cómo usamos el tiempo: ¿qué parte del día dormimos, estudiamos, jugamos, ayudamos en casa?"],
    conversar="Hacé la cuenta: ¿qué fracción de tu día (24 horas) dedicás a cada actividad? ¿Cambiarías algo?")
S[9] = dict(ref="Apocalipsis 22:13 · HM 4, p. 7", titulo="Letras que representan",
    texto=["En álgebra usamos letras para representar números. Muchas vienen del alfabeto griego, que los griegos "
           "desarrollaron a partir del alfabeto fenicio (HM 4, p. 7): pi (π), alfa (α), delta (Δ).",
           "Jesús usó dos letras griegas para hablar de sí mismo: “Yo soy el Alfa y la Omega, el principio y el fin, el "
           "primero y el último” (Apocalipsis 22:13). Alfa es la primera letra del alfabeto y omega la última: Jesús está "
           "al principio y al final de todo."],
    conversar="Traducí al lenguaje simbólico: «el doble de un número más tres». ¿Qué otras letras griegas conocés en matemática?")
S[10] = dict(ref="Proverbios 11:1 · Daniel 5:27", titulo="La balanza justa",
    texto=["Una ecuación es como una balanza: lo que hacemos de un lado lo tenemos que hacer del otro para que siga en "
           "equilibrio. La Biblia valora mucho las balanzas justas: “El peso falso es abominación a Jehová; Mas la pesa "
           "cabal le agrada” (Proverbios 11:1).",
           "Hacer trampa en una balanza era robar sin que se notara. Dios ve lo que otros no ven. Al rey Belsasar le "
           "dijo: “Pesado has sido en balanza, y fuiste hallado falto” (Daniel 5:27)."],
    conversar="Resolvé x + 7 = 15 explicando cada paso como si fuera una balanza. ¿Por qué no se puede sacar de un solo lado?")
S[11] = dict(ref="Lucas 21:1-4 · 2 Corintios 9:7", titulo="La ofrenda de la viuda",
    texto=["Jesús miró a los ricos echar grandes ofrendas, y a una viuda pobre que echó dos moneditas. Y dijo que ella "
           "había echado más que todos (Lucas 21:1-4). ¿Cómo puede ser, si dos monedas son menos?",
           "Porque Jesús no mide en cantidades sino en <strong>fracciones</strong>: los ricos dieron una parte pequeña de "
           "lo que les sobraba; ella dio todo lo que tenía, es decir, 1 de 1. Las desigualdades matemáticas dependen de "
           "qué estamos comparando. “Dios ama al dador alegre” (2 Corintios 9:7)."],
    conversar="Si un rico tiene 1000 y da 100, y la viuda tiene 2 y da 2, ¿qué fracción dio cada uno? ¿Quién dio «más»?")
S[12] = dict(ref="Romanos 12:2 · Hechos 2:44-45", titulo="Comprobar y demostrar",
    texto=["Esta semana usamos el álgebra para demostrar: no alcanza con probar algunos ejemplos, hay que mostrar que "
           "algo vale siempre. Pablo habla de renovar el entendimiento “para que comprobéis cuál sea la buena voluntad de "
           "Dios, agradable y perfecta” (Romanos 12:2).",
           "La propiedad distributiva reparte una multiplicación entre los términos de una suma. Los primeros cristianos "
           "también repartían: compartían sus bienes y los distribuían “según la necesidad de cada uno” (Hechos 2:44-45)."],
    conversar="¿Qué diferencia hay entre comprobar con ejemplos y demostrar? ¿Por qué la demostración da más seguridad?")
S[13] = dict(ref="Salmo 103:12", titulo="Tan lejos como el oriente del occidente",
    texto=["En los ejes cartesianos, cada punto tiene una ubicación exacta, y podemos medir distancias. La Biblia usa una "
           "imagen de distancia para hablar del perdón: “Cuanto está lejos el oriente del occidente, Hizo alejar de "
           "nosotros nuestras rebeliones” (Salmo 103:12).",
           "Si caminamos hacia el este, nunca llegamos a un punto donde empecemos a ir hacia el oeste: esa distancia no "
           "tiene fin. Así de lejos pone Dios nuestros pecados cuando nos perdona."],
    conversar="Ubicá en un eje los puntos (−5, 0) y (5, 0). ¿Qué distancia hay? ¿Qué pasaría si el eje no terminara nunca?")
S[14] = dict(ref="2 Corintios 9:6 · Gálatas 6:7", titulo="Lo que se siembra y lo que se cosecha",
    texto=["Una función relaciona dos variables: a cada valor de x le corresponde un valor de y. La Biblia describe una "
           "relación así: “El que siembra escasamente, también segará escasamente; y el que siembra generosamente, "
           "generosamente también segará” (2 Corintios 9:6).",
           "Lo que cosechamos depende de lo que sembramos (Gálatas 6:7). Pasa en el campo, en el estudio y en las "
           "relaciones: la constancia y la generosidad dan fruto con el tiempo."],
    conversar="Armá una tabla: si cada semilla da 3 frutos, ¿cuántos frutos dan 1, 2, 5 y 10 semillas? ¿Es una función lineal?")
S[15] = dict(ref="Nehemías 4:6 · 6:15 · Eclesiastés 4:9", titulo="Muchas manos, menos días",
    texto=["Cuando Nehemías reconstruyó el muro de Jerusalén, todo el pueblo trabajó junto, “porque el pueblo tuvo ánimo "
           "para trabajar” (Nehemías 4:6), y el muro se terminó en solo 52 días (Nehemías 6:15).",
           "Es un ejemplo de proporcionalidad inversa: cuantas más personas trabajan, menos tiempo hace falta. “Mejores son "
           "dos que uno; porque tienen mejor paga de su trabajo” (Eclesiastés 4:9)."],
    conversar="Si 10 personas tardan 12 días en una tarea, ¿cuánto tardarían 20? ¿Y 5? ¿Por qué es proporcionalidad inversa?")
S[16] = dict(ref="Hebreos 13:8 · Malaquías 3:6", titulo="Una función constante",
    texto=["Algunas funciones son <strong>constantes</strong>: cambie lo que cambie la x, la y siempre vale lo mismo. Su "
           "gráfico es una recta horizontal. La Biblia dice algo así de Jesús: “Jesucristo es el mismo ayer, y hoy, y por "
           "los siglos” (Hebreos 13:8).",
           "Todo cambia: las modas, los gobiernos, nosotros mismos. Dios no: “Porque yo Jehová no cambio” (Malaquías 3:6). "
           "Por eso podemos confiar en sus promesas."],
    conversar="Dibujá el gráfico de y = 3. ¿Qué tiene de especial? ¿Por qué es bueno que Dios «no cambie»?")
S[17] = dict(ref="Isaías 40:22 · Deuteronomio 1:17", titulo="El círculo y la mediatriz",
    texto=["La circunferencia es el conjunto de puntos a la misma distancia del centro. Isaías dice que Dios “está sentado "
           "sobre el círculo de la tierra” (Isaías 40:22), y Proverbios lo muestra trazando el círculo sobre el abismo "
           "(Proverbios 8:27).",
           "La mediatriz está formada por los puntos que están a igual distancia de dos extremos: no favorece a ninguno. Es "
           "una buena imagen de la justicia: “No hagáis distinción de persona en el juicio” (Deuteronomio 1:17)."],
    conversar="Trazá la mediatriz de un segmento con compás. ¿Por qué podría ser una imagen de la justicia?")
S[18] = dict(ref="Génesis 1:14 · HM 2, p. 9", titulo="Medir el tiempo y los ángulos",
    texto=["Medimos los ángulos en grados, minutos y segundos, y el tiempo en horas, minutos y segundos. Ese sistema de "
           "base 60 viene de la Mesopotamia: los babilonios lograron avances en aritmética y astronomía (HM 2, p. 9).",
           "Para medir el tiempo, todos los pueblos miraron el cielo, que Dios puso con ese propósito: “Haya lumbreras en "
           "la expansión de los cielos para separar el día de la noche; y sirvan de señales para las estaciones, para días "
           "y años” (Génesis 1:14)."],
    conversar="¿Cuántos segundos tiene un grado? ¿Y una hora? ¿Por qué creés que se usa el mismo sistema?")
S[19] = dict(ref="Salmo 118:22 · Efesios 2:20", titulo="La piedra del ángulo",
    texto=["En la construcción antigua, la <strong>piedra del ángulo</strong> era la que se ponía en la esquina y "
           "definía la dirección de las dos paredes: si estaba torcida, todo el edificio quedaba mal.",
           "La Biblia dice: “La piedra que desecharon los edificadores Ha venido a ser cabeza del ángulo” (Salmo 118:22), y "
           "el Nuevo Testamento explica que esa piedra es Jesús (Efesios 2:20). Él es quien da la dirección correcta a toda "
           "la vida."],
    conversar="¿Qué pasa con las paredes si el ángulo de la esquina no es recto? ¿Qué quiere decir que Jesús sea la piedra del ángulo?")
S[20] = dict(ref="Job 38:4-5", titulo="¿Quién extendió el cordel?",
    texto=["Esta semana integramos las construcciones con regla, escuadra, compás y transportador. Dios le preguntó a Job: "
           "“¿Dónde estabas tú cuando yo fundaba la tierra?... ¿Quién ordenó sus medidas, si lo sabes? ¿O quién extendió "
           "sobre ella cordel?” (Job 38:4-5).",
           "El cordel era la herramienta del constructor para medir y trazar líneas rectas. La Biblia presenta a Dios como "
           "el gran arquitecto del universo, que hizo todo con medida y precisión."],
    conversar="¿Qué instrumentos usaste esta unidad? ¿Para qué sirve cada uno? ¿Qué te hace pensar Job 38?")
S[21] = dict(ref="Eclesiastés 4:12", titulo="El cordón de tres dobleces",
    texto=["El triángulo es la figura más rígida: si sus lados son firmes, no se deforma. Por eso los puentes, techos y "
           "torres usan estructuras de triángulos.",
           "La Biblia tiene una imagen parecida: “Y si alguno prevaleciere contra uno, dos le resistirán; y cordón de tres "
           "dobleces no se rompe pronto” (Eclesiastés 4:12). Las relaciones de apoyo mutuo, como una familia unida con Dios "
           "en el centro, son firmes."],
    conversar="Armá un cuadrado y un triángulo con palitos y gomitas. ¿Cuál se deforma? ¿Por qué?")
S[22] = dict(ref="Éxodo 25:9,40", titulo="Hacerlo conforme al modelo",
    texto=["Dos triángulos son iguales cuando tienen las mismas medidas: son copias exactas. Dios le dio a Moisés "
           "instrucciones precisas para construir el tabernáculo: “Conforme a todo lo que yo te muestre, el diseño del "
           "tabernáculo, y el diseño de todos sus utensilios, así lo haréis” (Éxodo 25:9).",
           "Los artesanos tenían que seguir el modelo con exactitud. Los criterios de igualdad nos permiten saber si dos "
           "figuras son iguales sin medir todo: alcanza con algunos datos."],
    conversar="¿Qué datos alcanzan para asegurar que dos triángulos son iguales? ¿Por qué Dios pidió tanta precisión?")
S[23] = dict(ref="Apocalipsis 21:16 · Éxodo 27:1", titulo="Figuras de cuatro lados",
    texto=["En la Biblia aparecen muchos cuadriláteros: el altar del tabernáculo era cuadrado, de cinco codos por cinco "
           "(Éxodo 27:1). Y la ciudad celestial que describe Apocalipsis es perfecta en sus medidas: “La ciudad se halla "
           "establecida en cuadro, y su longitud es igual a su anchura” (Apocalipsis 21:16).",
           "El cuadrado, con todos sus lados y ángulos iguales, transmite equilibrio y perfección. Clasificar cuadriláteros "
           "según sus propiedades es reconocer ese orden."],
    conversar="¿Qué propiedades tiene un cuadrado que no tiene un rectángulo? ¿Por qué Apocalipsis usaría esa forma?")
S[24] = dict(ref="1 Reyes 7:23", titulo="El mar de bronce y el número π",
    texto=["En el templo de Salomón había una gran fuente redonda de bronce: “un mar de diez codos de un lado al otro, "
           "perfectamente redondo; su altura era de cinco codos, y lo ceñía alrededor un cordón de treinta codos” "
           "(1 Reyes 7:23).",
           "¡Ahí está la relación entre la circunferencia y el diámetro! 30 dividido 10 da 3, una aproximación de π "
           "(3,14…). Salomón invirtió su riqueza en grandes construcciones (HM 4, p. 5), y sus artesanos usaban la "
           "geometría."],
    conversar="Calculá la circunferencia de un círculo de 10 codos de diámetro usando π = 3,14. ¿Cuánto se aleja de 30?")
S[25] = dict(ref="Mateo 7:13-14 · Isaías 40:3-4", titulo="Dos caminos que no se cruzan",
    texto=["Dos rectas paralelas nunca se cortan, por más que se prolonguen. Jesús habló de dos caminos: uno ancho, que "
           "lleva a la perdición, y uno angosto, que lleva a la vida (Mateo 7:13-14). Son caminos distintos: no se puede ir "
           "por los dos al mismo tiempo.",
           "Isaías anunció la llegada del Señor con una imagen de geometría: “lo torcido se enderece, y lo áspero se "
           "allane” (Isaías 40:4). Dios endereza los caminos."],
    conversar="Si dos paralelas son cortadas por una transversal, ¿qué ángulos son iguales? ¿Qué «transversal» une dos caminos distintos?")
S[26] = dict(ref="Daniel 5:27 · Proverbios 16:2", titulo="Encontrar lo que falta",
    texto=["Plantear una ecuación con ángulos es encontrar un valor desconocido a partir de lo que sabemos: por ejemplo, "
           "que los ángulos de un triángulo suman 180°. A Belsasar, Dios le dijo: “Pesado has sido en balanza, y fuiste "
           "hallado falto” (Daniel 5:27): algo le faltaba para estar a la altura.",
           "“Todos los caminos del hombre son limpios en su propia opinión; Pero Jehová pesa los espíritus” "
           "(Proverbios 16:2). La matemática nos enseña a no conformarnos con una impresión: hay que comprobar."],
    conversar="Si dos ángulos de un triángulo miden 50° y 70°, ¿cuánto mide el tercero? ¿Cómo lo comprobás?")
S[27] = dict(ref="Mateo 22:37-39 · Hebreos 12:13", titulo="La cruz: dos rectas perpendiculares",
    texto=["Dos rectas perpendiculares se cortan formando cuatro ángulos rectos. La cruz tiene esa forma, y muchos la usan "
           "como imagen de lo que Jesús resumió: amar a Dios (la línea vertical) y amar al prójimo (la horizontal) "
           "(Mateo 22:37-39).",
           "“Y haced sendas derechas para vuestros pies” (Hebreos 12:13). Graficar una recta con precisión pide cuidado: "
           "un pequeño error en la pendiente cambia todo el camino."],
    conversar="Graficá dos rectas perpendiculares. ¿Qué relación tienen sus pendientes? ¿Qué te hace pensar la forma de la cruz?")
S[28] = dict(ref="Romanos 11:33", titulo="Números que nunca terminan",
    texto=["Algunos números, como la diagonal de un cuadrado de lado 1 (√2), son <strong>irracionales</strong>: sus "
           "decimales siguen para siempre sin repetirse. Nunca los podemos escribir completos, pero sabemos que existen y "
           "dónde están en la recta.",
           "Algo así pasa con Dios: podemos conocerlo de verdad, pero nunca abarcarlo del todo. “¡Oh profundidad de las "
           "riquezas de la sabiduría y de la ciencia de Dios! ¡Cuán insondables son sus juicios, e inescrutables sus "
           "caminos!” (Romanos 11:33). El teorema de Pitágoras, además, es una verdad que se descubrió, no que se inventó."],
    conversar="¿Por qué el teorema de Pitágoras vale para todos los triángulos rectángulos, en cualquier lugar y época?")
S[29] = dict(ref="Génesis 6:14-16 · HM 1, p. 5", titulo="El arca: un prisma gigante",
    texto=["Dios le dio a Noé las medidas exactas del arca: “de trescientos codos la longitud del arca, de cincuenta codos "
           "su anchura, y de treinta codos su altura” (Génesis 6:15). Con fe, Noé obedeció y construyó (HM 1, p. 5).",
           "El arca tenía forma de prisma rectangular. Si un codo mide unos 45 cm, medía unos 135 m de largo, 22,5 m de "
           "ancho y 13,5 m de alto: un volumen enorme para guardar a su familia y a los animales."],
    conversar="Calculá el volumen del arca en codos cúbicos (300 · 50 · 30). ¿Y en metros cúbicos, con 1 codo = 0,45 m?")
S[30] = dict(ref="Levítico 19:35-36 · Deuteronomio 25:15", titulo="Medidas justas",
    texto=["La ley de Dios exigía medidas honestas: “No hagáis injusticia en juicio, en medida de tierra, en peso ni en "
           "otra medida. Balanzas justas, pesas justas y medidas justas tendréis” (Levítico 19:35-36).",
           "Medir capacidad, volumen y peso con exactitud no es solo un tema de la escuela: es un tema de justicia. Vender "
           "un kilo que pesa 900 gramos es robar. “Pesa exacta y justa tendrás” (Deuteronomio 25:15)."],
    conversar="Si un comerciante usa una balanza que marca 1 kg cuando hay 900 g, ¿qué porcentaje está robando en cada venta?")
S[31] = dict(ref="Números 1:1-3 · Éxodo 20:16", titulo="Censos y datos honestos",
    texto=["La Biblia tiene un libro que se llama Números porque empieza con un censo: Dios le mandó a Moisés contar a los "
           "israelitas por familias (Números 1:2-3). Organizar datos sirve para planificar y para cuidar a un pueblo.",
           "Pero las estadísticas también se pueden usar para engañar: elegir solo los datos que convienen, o hacer un "
           "gráfico que exagere. “No hablarás contra tu prójimo falso testimonio” (Éxodo 20:16) también vale para los "
           "números."],
    conversar="Buscá un gráfico en un diario o en internet. ¿Representa bien los datos o podría engañar?")
S[32] = dict(ref="Proverbios 16:33 · Mateo 10:29-30", titulo="Azar y providencia",
    texto=["La probabilidad estudia lo que no podemos predecir con certeza: el resultado de un dado, de una moneda. "
           "Proverbios dice: “La suerte se echa en el regazo; Mas de Jehová es la decisión de ella” (Proverbios 16:33).",
           "Para nosotros, algunas cosas son azar; para Dios nada se escapa de su cuidado: “Con todo, ni uno de ellos cae a "
           "tierra sin vuestro Padre. Pues aun vuestros cabellos están todos contados” (Mateo 10:29-30)."],
    conversar="¿Cuál es la probabilidad de sacar un 6 con un dado? ¿Qué quiere decir que Dios cuida incluso lo que nos parece azar?")
SEMANAS = S
