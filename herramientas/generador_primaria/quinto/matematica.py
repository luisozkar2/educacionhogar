"""Matemática · 5.º grado · 32 semanas (datos para generar.py).

Libros: PM = Polimanual Miniaturas 5 · Matemática, libro de estudio (PDF = impresa + 2), 10 capítulos de 2 páginas (4 a 23) ·
CM = Polimanual Miniaturas 5 · Carpeta de actividades de Matemática (PDF = +2): cap. 1 5-12 · 2 13-18 · 3 19-24 · 4 25-30 ·
5 31-36 · 6 37-50 (fracciones 37-44, decimales 45-48) · 7 51-56 · 8 57-62 · 9 63-66 · 10 67-70 · repaso final 71-72;
las dos últimas páginas de cada capítulo son «Repasando, ando…» ·
YA = Yo amo aprender 5 (PDF = +3), páginas de Matemática 106-211, como complemento.
Citas bíblicas: Reina-Valera 1960.
"""

MATERIA = dict(
    clave="matematica", archivo="matematica.html", nombre="Matemática", icono="🔢",
    titulo="Matemática 5", hero_h1="Contar, medir y descubrir el orden de Dios",
    hero_p="Números grandes, operaciones y propiedades, múltiplos y divisores, fracciones y decimales, proporcionalidad, geometría, medidas y estadística: un año para pensar con orden y resolver problemas de la vida real.",
    deco="🔢📐🧮",
    paleta=[("#4dabf7", "#e7f5ff"), ("#ff922b", "#fff4e6"), ("#40c057", "#ebfbee"), ("#9775fa", "#f3f0ff"), ("#ff6b6b", "#ffe3e3")],
    intro_texto=[
        "Este año vamos a leer y escribir números de millones, conocer los sistemas de numeración de otros pueblos, usar las propiedades de las operaciones, "
        "encontrar múltiplos y divisores, trabajar con fracciones y números decimales, resolver problemas de proporcionalidad, construir triángulos y cuadriláteros, "
        "medir longitudes, pesos, capacidades, tiempos y superficies, y leer gráficos.",
        "La matemática no la inventamos nosotros: la descubrimos en la creación. Dios hizo «todas las cosas con medida, número y peso» y le dio al ser humano "
        "una mente capaz de entender ese orden. Cada problema que resolvemos con paciencia es una manera de cuidar y administrar bien lo que Él nos confió.",
    ],
    rutina=("<p>El año tiene <strong>32 semanas</strong>. En Matemática conviene trabajar <strong>un rato todos los días</strong> (40 a 60 minutos):</p>\n<ol>\n"
            "<li><strong>Lunes:</strong> leer «📖 Para leer» y la página del <strong>libro de estudio</strong>; mirar el video y copiar «🧠 Para recordar».</li>\n"
            "<li><strong>Martes y miércoles:</strong> resolver las páginas de la <strong>carpeta de actividades de Polimanual</strong> y de <em>Yo amo aprender 5</em> que indica la semana.</li>\n"
            "<li><strong>Jueves:</strong> hacer las «✏️ Actividades»: problemas de la casa, juegos, construcciones, cuadros y trabajos prácticos.</li>\n"
            "<li><strong>Viernes:</strong> responder «📝 Para escribir en la carpeta», explicar en voz alta cómo resolviste un problema (<strong>lección oral</strong>) y conversar la «🕊️ Mirada bíblica».</li>\n</ol>\n"
            "<p>Vas a necesitar <strong>regla, escuadra, transportador y compás</strong>, papel cuadriculado y una calculadora para controlar resultados. "
            "Muchos problemas se pueden hacer con cosas de la casa: el mercado, la receta, el viaje, la huerta o los ahorros. "
            "Cuando una consigna del libro hable del aula o de la escuela, pensala con tu familia o tu barrio.</p>"),
    anteojos=["El orden, la medida y el número en la creación, que reflejan a un Dios ordenado y fiel",
              "El desorden, el engaño en las cuentas y las balanzas falsas que Dios aborrece",
              "Jesús, por quien todas las cosas fueron hechas y en quien todas subsisten",
              "Usar los números con honestidad, administrar bien, compartir y servir a los demás"],
    unidades=[
        dict(id="u1", titulo="Los números y sus secretos", corto="Números y operaciones",
             resumen="El sistema de numeración decimal y los números grandes; los sistemas romano y egipcio; multiplicación y división; múltiplos, divisores, divisibilidad, números primos, DCM y MCM; propiedades de las operaciones.",
             versiculo=("Él cuenta el número de las estrellas; A todas ellas llama por sus nombres", "Salmo 147:4"),
             semanas=list(range(1, 9))),
        dict(id="u2", titulo="Calcular y construir", corto="Cálculo y geometría",
             resumen="Operaciones combinadas y cálculo mental; rectas paralelas y perpendiculares, circunferencia, ángulos y triángulos; mediatriz; cuadriláteros y paralelogramos.",
             versiculo=("Cuando formaba los cielos, allí estaba yo; Cuando trazaba el círculo sobre la faz del abismo", "Proverbios 8:27"),
             semanas=list(range(9, 17))),
        dict(id="u3", titulo="Partes de un entero", corto="Fracciones y decimales",
             resumen="Fracciones en repartos y medidas, equivalencias, comparación, suma y resta, fracción de un número; expresiones decimales y operaciones con decimales; el comienzo de la proporcionalidad.",
             versiculo=("El que es fiel en lo muy poco, también en lo más es fiel", "Lucas 16:10"),
             semanas=list(range(17, 25))),
        dict(id="u4", titulo="Medir, comparar y organizar", corto="Proporción, medida y datos",
             resumen="Proporcionalidad directa; unidades de longitud, peso, capacidad y tiempo; perímetro y área; cuerpos geométricos y sus desarrollos; tablas, gráficos y probabilidad.",
             versiculo=("Pero hágase todo decentemente y con orden", "1 Corintios 14:40"),
             semanas=list(range(25, 33))),
    ],
)

from grado import descargas_area  # noqa: E402  (grado.py está en la misma carpeta)
MATERIA["descargas"] = descargas_area("matematica")
MATERIA["descargas_texto"] = "Los libros que usamos en Matemática este año: el libro de estudio y la carpeta de actividades de Polimanual Miniaturas 5, y los complementos."

S = {}


def sem(titulo, tema, libro, leer, recordar, actividades, carpeta, videos, biblia):
    return dict(titulo=titulo, tema=tema, libro=libro, leer=leer, recordar=recordar, actividades=actividades,
                carpeta=carpeta, videos=videos, biblia=biblia)


def bib(ref, titulo, texto, conversar):
    return dict(ref=ref, titulo=titulo, texto=texto, conversar=conversar)


CARP = "📒 <strong>Carpeta de actividades de Polimanual:</strong> "

# ------------------------------------------------------------------ Unidad 1 · Los números y sus secretos
# Capítulo 1 · Números y operaciones (PM 4-5 · CM 5-12)
S[1] = sem("Números grandes: millones", "Leer, escribir y comparar números de hasta nueve cifras",
    [("PM", 4, 4), ("CM", 5, 6), ("YA", 106, 111)],
    ["Nuestro sistema de numeración es <strong>decimal</strong>: diez unidades de un orden forman una del orden siguiente (10 unidades = 1 decena, 10 decenas = 1 centena…). "
     "También es <strong>posicional</strong>: el valor de cada cifra depende del lugar que ocupa. En 4<strong>5</strong>0.000 el 5 vale 50.000; en 4.000.<strong>5</strong>00, vale 500.",
     "Para leer números grandes los separamos en grupos de tres cifras desde la derecha: <em>unidades, miles, millones</em>. "
     "Así, 12.408.300 se lee «doce millones cuatrocientos ocho mil trescientos». Para comparar dos números, primero miramos cuántas cifras tienen; si tienen las mismas, comparamos de izquierda a derecha."],
    ["Sistema decimal: 10 unidades de un orden = 1 del orden siguiente.", "Sistema posicional: la cifra vale según su lugar.", "Clases: unidades, miles y millones (de tres en tres)."],
    [CARP + "resolvé las primeras actividades del capítulo 1, sobre lectura, escritura y comparación de números (págs. 5 y 6).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de números grandes (págs. 106 a 111).",
     "<strong>Investigación en casa:</strong> buscá con un adulto, en un diario o en internet, la población de tu provincia, de la Argentina y de otros dos países. Escribí los números en cifras y en letras y ordenalos de menor a mayor.",
     "<strong>Juego:</strong> con tarjetas del 0 al 9, armá el mayor y el menor número de 7 cifras sin repetir. Jugá con un familiar a quién arma el número más cercano a 5.000.000."],
    ["Escribí en letras: 3.040.500 y 17.200.009.", "¿Cuánto vale el 7 en 2.703.000? ¿Y en 7.020.000?", "Ordená de menor a mayor: 1.099.999 · 1.100.000 · 999.999 · 1.010.000."],
    ["EhFa0wnKutU", "OwcbKpwJnyA"],
    bib("Génesis 15:5", "Contar las estrellas", ["Dios sacó a Abram afuera de noche y le dijo: “Mira ahora los cielos, y cuenta las estrellas, si las puedes contar […]. Así será tu descendencia” (Génesis 15:5).",
        "Hoy los astrónomos calculan que hay miles de millones de estrellas solo en nuestra galaxia. Lo que para nosotros es incontable, para Dios no lo es: “Él cuenta el número de las estrellas” (Salmo 147:4)."],
        "Si Dios conoce cada estrella por su nombre, ¿qué nos dice eso de cómo nos conoce a nosotros?"))

S[2] = sem("Valor posicional y otros sistemas de numeración", "Descomponer números; los sistemas romano y egipcio",
    [("PM", 4, 4), ("CM", 7, 8), ("YA", 112, 119)],
    ["Un número se puede <strong>descomponer</strong> de muchas maneras: 3.452.000 = 3.000.000 + 400.000 + 50.000 + 2.000, o también 3 × 1.000.000 + 4 × 100.000 + 5 × 10.000 + 2 × 1.000. "
     "La descomposición nos ayuda a calcular mentalmente y a entender por qué funcionan las cuentas.",
     "No todos los pueblos escribieron los números igual. Los <strong>egipcios</strong> usaban dibujos (un bastón para el 1, un arco para el 10, una soga enrollada para el 100…) y los <strong>sumaban</strong>: no era posicional. "
     "Los <strong>romanos</strong> usaban letras: I, V, X, L, C, D y M. Si una letra menor está a la izquierda de una mayor, se resta (IV = 4); si está a la derecha, se suma (VI = 6)."],
    ["Descomponer: 3.452 = 3 × 1.000 + 4 × 100 + 5 × 10 + 2.", "Egipcio: aditivo, no posicional.", "Romano: I=1, V=5, X=10, L=50, C=100, D=500, M=1.000."],
    [CARP + "resolvé las actividades de descomposición y de otros sistemas de numeración (págs. 7 y 8).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de valor posicional y de sistemas de numeración (págs. 112 a 119).",
     "<strong>Cuadro comparativo:</strong> sistema egipcio, romano y decimal: ¿qué símbolos usa?, ¿es posicional?, ¿tiene el cero?, ¿cómo se escribe 1.324?",
     "<strong>Búsqueda en casa:</strong> encontrá números romanos en relojes, capítulos de libros, nombres de reyes o papas, o en la fecha de una piedra fundamental. Sacales foto o copialos y traducilos.",
     "<strong>Lección oral:</strong> explicale a un familiar por qué nuestro sistema necesita el cero y el egipcio no."],
    ["Descomponé de dos maneras: 6.080.400.", "Escribí en romanos: 14, 49, 2026.", "¿Qué ventaja tiene el sistema posicional sobre el egipcio?"],
    ["8KKaL63puKo", "ptnoVl3835I"],
    bib("Números 1:1-3", "Un libro que se llama «Números»", ["El cuarto libro de la Biblia se llama <em>Números</em> porque empieza con un censo: Dios mandó contar a los israelitas “por sus familias […] conforme a la cuenta de los nombres” (Números 1:2).",
        "En ese censo, cada persona contaba y tenía nombre: no eran solo cifras."],
        "¿Por qué te parece que Dios quería que se contara a su pueblo «por sus nombres»?"))

S[3] = sem("Multiplicar y dividir para resolver problemas", "Multiplicación y división con números grandes; problemas; relación entre dividendo, divisor, cociente y resto",
    [("PM", 5, 5), ("CM", 9, 10), ("YA", 120, 127)],
    ["La <strong>multiplicación</strong> sirve para sumar muchas veces la misma cantidad, para calcular combinaciones (3 remeras y 4 pantalones dan 3 × 4 = 12 conjuntos) y para organizar en filas y columnas. "
     "La <strong>división</strong> sirve para repartir en partes iguales y para saber cuántas veces entra un número en otro.",
     "En toda división se cumple que <strong>dividendo = divisor × cociente + resto</strong>, y el resto siempre es <strong>menor que el divisor</strong>. "
     "Con esta relación podemos controlar si una cuenta está bien. Para multiplicar o dividir por 10, 100 o 1.000 agregamos o sacamos ceros."],
    ["D = d × c + r, con r menor que d.", "Combinaciones: se multiplican las opciones.", "× 10, 100, 1.000: se agregan ceros; ÷ 10, 100, 1.000: se sacan (si es exacta)."],
    [CARP + "resolvé los problemas de multiplicación y división del capítulo 1 (págs. 9 y 10).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de operaciones (págs. 120 a 127).",
     "<strong>Problema de la casa:</strong> averiguá cuánto gasta la familia en pan por semana y calculá cuánto gastaría en un mes y en un año.",
     "<strong>Trabajo práctico:</strong> inventá tres problemas de reparto con frutas, figuritas o ahorros, uno con resto 0 y dos con resto distinto de 0. Resolvelos y controlá con D = d × c + r.",
     "Jugá a armar todas las combinaciones de un desayuno con 3 bebidas y 4 comidas, con un diagrama de árbol."],
    ["Resolvé 4.536 ÷ 12 y controlá con la relación D = d × c + r.", "¿Cuántas combinaciones hay con 5 sabores de helado y 3 tipos de cucurucho?", "Si el resto de una división por 8 fuera 9, ¿estaría bien? ¿Por qué?"],
    ["DbHI7aENo7Y", "u8Ggh4t44c8"],
    bib("Juan 6:5-13", "Cinco panes y dos peces", ["Jesús le preguntó a Felipe dónde comprar pan para la multitud; Felipe calculó: “Doscientos denarios de pan no bastarían para que cada uno de ellos tomase un poco” (Juan 6:7).",
        "Jesús tomó cinco panes y dos peces, dio gracias y alimentó a unos cinco mil hombres. Al final, “llenaron doce cestas de pedazos” que sobraron (Juan 6:13)."],
        "Felipe hizo bien la cuenta, pero se olvidó de algo. ¿De qué? ¿Qué nos enseña este milagro cuando lo que tenemos parece poco?"))

S[4] = sem("Repasando, ando: números y operaciones", "Repaso del capítulo 1 y evaluación mensual",
    [("PM", 4, 5), ("CM", 11, 12)],
    ["Esta semana repasamos todo el capítulo: leer, escribir y comparar números grandes, descomponerlos, los sistemas egipcio y romano, y los problemas de multiplicación y división.",
     "Antes de la evaluación, armá una <strong>ficha de estudio</strong> con un ejemplo resuelto de cada tema. Explicar en voz alta cómo resolvemos algo es la mejor manera de darnos cuenta de si lo entendimos."],
    ["Leer de a tres cifras: millones, miles, unidades.", "Romano: se suma a la derecha y se resta a la izquierda.", "Controlar la división: d × c + r = D."],
    [CARP + "resolvé «Repasando, ando…» del capítulo 1 (págs. 11 y 12).",
     "<strong>Ficha de estudio:</strong> un ejemplo resuelto de cada tema del capítulo en una hoja doblada en cuatro.",
     "<strong>Lección oral:</strong> explicá a un familiar cómo leer un número de ocho cifras y cómo controlar una división.",
     "Resolvé la evaluación mensual."],
    ["¿Qué significa que nuestro sistema sea decimal y posicional?", "Escribí un problema que se resuelva con una división con resto.", "¿Qué tema del capítulo te costó más? ¿Qué hiciste para entenderlo?"],
    ["rplQVzV8NsQ", "iA0fP4tL67s"],
    bib("Salmo 90:12", "Contar nuestros días", ["Moisés oró: “Enséñanos de tal modo a contar nuestros días, Que traigamos al corazón sabiduría” (Salmo 90:12).",
        "Contar no es solo para números grandes: también contamos el tiempo que Dios nos regala para aprender, ayudar y amar."],
        "¿Cómo podemos usar bien los días de esta semana?"))

# Capítulo 2 · Múltiplos y divisores (PM 6-7 · CM 13-18)
S[5] = sem("Múltiplos, divisores y divisibilidad", "Múltiplos y divisores; criterios de divisibilidad por 2, 3, 5, 9 y 10",
    [("PM", 6, 6), ("CM", 13, 14), ("YA", 128, 130)],
    ["Los <strong>múltiplos</strong> de un número son los que se obtienen al multiplicarlo por 0, 1, 2, 3…: los múltiplos de 6 son 0, 6, 12, 18, 24… Son infinitos. "
     "Un número es <strong>divisor</strong> de otro si lo divide con resto 0: los divisores de 12 son 1, 2, 3, 4, 6 y 12.",
     "Los <strong>criterios de divisibilidad</strong> permiten saber sin hacer la cuenta si un número es divisible: por <strong>2</strong>, si termina en cifra par; por <strong>5</strong>, si termina en 0 o 5; "
     "por <strong>10</strong>, si termina en 0; por <strong>3</strong>, si la suma de sus cifras es múltiplo de 3; por <strong>9</strong>, si la suma de sus cifras es múltiplo de 9."],
    ["Múltiplos de a: a × 0, a × 1, a × 2… (infinitos).", "b es divisor de a si a ÷ b da resto 0.", "Criterios de divisibilidad: 2, 3, 5, 9 y 10."],
    [CARP + "resolvé las actividades de múltiplos, divisores y criterios de divisibilidad (págs. 13 y 14).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de múltiplos y divisores (págs. 128 a 130).",
     "<strong>Cuadro:</strong> armá una tabla con los criterios de divisibilidad por 2, 3, 5, 9 y 10, la regla y dos ejemplos de cada uno.",
     "<strong>Problema de la casa:</strong> hay 36 huevos para guardar en cajas iguales sin que sobre ninguno. ¿De cuántos huevos pueden ser las cajas? Encontrá todas las posibilidades."],
    ["Escribí los primeros diez múltiplos de 7 y todos los divisores de 30.", "¿Es 2.415 divisible por 3? ¿Y por 5? Explicá cómo lo sabés.", "¿Por qué los múltiplos de un número son infinitos y los divisores no?"],
    ["YW_04Esg4QQ", "9OAzUJD8Yr0"],
    bib("Génesis 1:24-25", "Cada uno según su especie", ["Dios creó los animales “según su especie” y “vio Dios que era bueno” (Génesis 1:25). En la creación hay familias, grupos y patrones que se repiten.",
        "Los múltiplos de un número también forman una familia que sigue una regla. Descubrir esas reglas es descubrir el orden que Dios puso en todo."],
        "¿Qué patrones que se repiten encontrás en la naturaleza (en las flores, las estaciones, los días)?"))

S[6] = sem("Números primos, divisor común mayor y múltiplo común menor", "Números primos y compuestos; DCM y MCM en problemas",
    [("PM", 6, 7), ("CM", 15, 16)],
    ["Un número es <strong>primo</strong> si tiene exactamente dos divisores: el 1 y él mismo (2, 3, 5, 7, 11, 13…). Si tiene más de dos, es <strong>compuesto</strong>. El 1 no es primo ni compuesto.",
     "El <strong>divisor común mayor (DCM)</strong> de dos números es el mayor número que divide a los dos: sirve para <em>repartir o cortar en partes iguales lo más grandes posible</em>. "
     "El <strong>múltiplo común menor (MCM)</strong> es el menor múltiplo (distinto de 0) que tienen en común: sirve para saber <em>cuándo vuelven a coincidir</em> dos cosas que se repiten."],
    ["Primo: dos divisores (1 y él mismo).", "DCM: el mayor divisor común → repartir en partes iguales.", "MCM: el menor múltiplo común → cuándo vuelven a coincidir."],
    [CARP + "resolvé las actividades de números primos, DCM y MCM (págs. 15 y 16).",
     "<strong>Criba de Eratóstenes:</strong> en una cuadrícula del 1 al 100, tachá los múltiplos de 2, 3, 5 y 7 (sin tachar esos números). Los que quedan, salvo el 1, son primos. Pegala en la carpeta.",
     "<strong>Problema de la casa:</strong> un tío viene cada 6 días y una prima cada 8. Si hoy vinieron los dos, ¿dentro de cuántos días vuelven a coincidir?",
     "<strong>Problema de la huerta:</strong> hay dos tablas de 24 cm y 36 cm para cortar en trozos iguales lo más largos posible, sin que sobre madera. ¿De qué largo serán?"],
    ["Escribí los números primos menores que 30.", "Calculá el DCM y el MCM de 12 y 18.", "Inventá un problema que se resuelva con el MCM."],
    ["nyf0TC0vjW8", "-SCa4B7VoAs"],
    bib("Eclesiastés 3:1-8", "Todo tiene su tiempo", ["“Todo tiene su tiempo, y todo lo que se quiere debajo del cielo tiene su hora” (Eclesiastés 3:1). Las estaciones, las lunas y las fiestas vuelven una y otra vez.",
        "Dios ordenó a Israel fiestas que se repetían cada semana, cada mes y cada año. Encontrar cuándo coinciden los ciclos es buscar un múltiplo común."],
        "¿Qué cosas buenas se repiten en tu familia cada semana o cada año?"))

S[7] = sem("Repasando, ando: múltiplos y divisores", "Repaso del capítulo 2 con problemas",
    [("PM", 6, 7), ("CM", 17, 18)],
    ["Repasamos múltiplos y divisores, criterios de divisibilidad, números primos y compuestos, y los problemas de DCM y MCM. "
     "La clave es <strong>leer bien el problema</strong>: si hay que repartir o cortar en partes iguales, buscamos divisores; si hay algo que se repite y vuelve a coincidir, buscamos múltiplos.",
     "Recordá controlar siempre la respuesta: ¿tiene sentido?, ¿responde a lo que se preguntó?"],
    ["Repartir o agrupar → divisores (DCM).", "Coincidir o repetir → múltiplos (MCM).", "Leer el problema dos veces antes de resolver."],
    [CARP + "resolvé «Repasando, ando…» del capítulo 2 (págs. 17 y 18).",
     "<strong>Cuadro comparativo:</strong> múltiplo y divisor, primo y compuesto, DCM y MCM: definición, ejemplo y para qué sirve.",
     "<strong>Juego del primo:</strong> con dos dados, armá números de dos cifras. Si el número es primo, ganás un punto. Jugá con la familia.",
     "<strong>Lección oral:</strong> explicá los criterios de divisibilidad con ejemplos."],
    ["¿Qué es un número primo? Da cinco ejemplos.", "Un número es divisible por 2 y por 5. ¿En qué cifra termina? ¿Por qué?", "Resolvé: hay 40 lápices y 24 gomas para armar paquetes iguales con lo mismo en cada uno, sin que sobre nada. ¿Cuántos paquetes, como máximo?"],
    ["Z8Qd9Yx2fdc", "0rM2i0Qd300"],
    bib("Mateo 18:21-22", "Setenta veces siete", ["Pedro preguntó cuántas veces debía perdonar: ¿hasta siete? Jesús le respondió: “No te digo hasta siete, sino aun hasta setenta veces siete” (Mateo 18:22).",
        "Setenta veces siete son 490, pero Jesús no quería que lleváramos la cuenta: quería decir que hay que perdonar siempre."],
        "¿Por qué Jesús usó un número tan grande? ¿Hay alguien a quien necesites perdonar?"))

# Capítulo 3 · Operaciones y propiedades (PM 8-9 · CM 19-24)
S[8] = sem("Las propiedades de las operaciones", "Propiedades conmutativa, asociativa y distributiva; cálculo mental",
    [("PM", 8, 8), ("CM", 19, 20), ("YA", 131, 137)],
    ["Las operaciones tienen <strong>propiedades</strong> que facilitan el cálculo. La <strong>conmutativa</strong>: el orden de los sumandos o factores no cambia el resultado (4 × 25 = 25 × 4). "
     "La <strong>asociativa</strong>: podemos agrupar como nos convenga (2 × 7 × 5 = 7 × (2 × 5) = 70).",
     "La <strong>distributiva</strong>: para multiplicar una suma o una resta, multiplicamos cada término: 6 × 23 = 6 × 20 + 6 × 3 = 120 + 18 = 138. "
     "Es la que usamos sin darnos cuenta al hacer cuentas mentalmente. La resta y la división <strong>no</strong> son conmutativas: 10 − 4 no es igual a 4 − 10."],
    ["Conmutativa: a + b = b + a; a × b = b × a.", "Asociativa: (a × b) × c = a × (b × c).", "Distributiva: a × (b + c) = a × b + a × c."],
    [CARP + "resolvé las actividades de propiedades de las operaciones (págs. 19 y 20).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de división y cálculo (págs. 131 a 137).",
     "<strong>Cálculo mental en el mercado:</strong> calculá con la propiedad distributiva cuánto cuestan 6 paquetes de fideos o 12 litros de leche a un precio real.",
     "<strong>Afiche:</strong> armá un cartel con las tres propiedades, un dibujo y un ejemplo de cada una para colgar donde estudiás.",
     "Resolvé la evaluación mensual."],
    ["Escribí un ejemplo de cada propiedad.", "Calculá usando la distributiva: 8 × 45 y 7 × 98.", "¿Por qué la resta no es conmutativa? Da un ejemplo."],
    ["2hAMYWM5cUw", "k6H8f6oZm7M"],
    bib("Romanos 12:4-5", "Muchos miembros, un cuerpo", ["“Porque de la manera que en un cuerpo tenemos muchos miembros, pero no todos los miembros tienen la misma función, así nosotros, siendo muchos, somos un cuerpo en Cristo” (Romanos 12:4-5).",
        "En la propiedad distributiva, un mismo número llega a cada parte. Así el amor de Cristo llega a cada miembro de su iglesia."],
        "¿Qué tarea podés hacer vos en tu familia o en tu iglesia?"))

# ------------------------------------------------------------------ Unidad 2 · Calcular y construir
S[9] = sem("Operaciones combinadas", "Separar en términos; jerarquía de las operaciones; uso del paréntesis",
    [("PM", 8, 9), ("CM", 21, 22)],
    ["Cuando en un cálculo hay varias operaciones, primero <strong>separamos en términos</strong>: los signos + y − separan términos; × y ÷ no. "
     "Después resolvemos las multiplicaciones y divisiones de cada término, y al final las sumas y restas.",
     "Si hay <strong>paréntesis</strong>, lo de adentro se resuelve primero. Por ejemplo: 5 + 3 × 4 = 5 + 12 = 17, pero (5 + 3) × 4 = 8 × 4 = 32. "
     "Muchos problemas de la vida se escriben así: «compro 3 kilos de papas a $900 y 2 de cebollas a $1.200» → 3 × 900 + 2 × 1.200."],
    ["Primero se separa en términos con + y −.", "Orden: paréntesis → × y ÷ → + y −.", "Un problema con varios pasos se puede escribir en un solo cálculo."],
    [CARP + "resolvé las actividades de operaciones combinadas (págs. 21 y 22).",
     "<strong>Ticket del mercado:</strong> con un ticket real de compras, escribí el total como un cálculo combinado y resolvelo.",
     "<strong>Desafío en familia:</strong> con los números 2, 3, 4 y 5 y las cuatro operaciones (con paréntesis), ¿cuántos resultados del 1 al 20 pueden armar?",
     "Escribí un cálculo combinado para cada situación: el precio de 4 entradas con un descuento de $500; repartir $12.000 entre 3 hermanos después de gastar $1.800."],
    ["Resolvé: 48 − 6 × 5 + 12 ÷ 4.", "Resolvé: (48 − 6) × 5 + 12 ÷ 4. ¿Por qué cambia el resultado?", "Escribí un problema que se resuelva con 3 × 250 + 4 × 120."],
    ["RZzyWljhMEw", "sGLxMPAGJZc"],
    bib("Lucas 14:28-30", "Calcular antes de construir", ["Jesús dijo: “¿Quién de vosotros, queriendo edificar una torre, no se sienta primero y calcula los gastos, a ver si tiene lo que necesita para acabarla?” (Lucas 14:28).",
        "Hacer bien las cuentas, en orden y paso por paso, es parte de la sabiduría. Jesús lo usa para enseñar que seguirlo es una decisión pensada."],
        "¿Qué cosas de tu vida hay que pensar con calma antes de empezar?"))

S[10] = sem("Repasando, ando: operaciones y propiedades", "Repaso del capítulo 3; problemas de varios pasos",
    [("PM", 8, 9), ("CM", 23, 24)],
    ["Repasamos las propiedades de las operaciones, el cálculo mental y las operaciones combinadas. "
     "Para resolver un problema de varios pasos conviene: 1) leer y subrayar los datos; 2) escribir qué se pregunta; 3) planear las cuentas; 4) resolver; 5) controlar y escribir la respuesta.",
     "Un buen hábito: <strong>estimar</strong> antes de calcular. Si 6 × 49 «da cerca de 6 × 50 = 300», un resultado de 2.940 seguro está mal."],
    ["Pasos: datos → pregunta → plan → cálculo → respuesta.", "Estimar antes de calcular para controlar.", "Distributiva para el cálculo mental."],
    [CARP + "resolvé «Repasando, ando…» del capítulo 3 (págs. 23 y 24).",
     "<strong>Trabajo práctico:</strong> planificá con un adulto una merienda para 8 personas. Hacé la lista, averiguá precios y escribí el gasto total en un cálculo combinado.",
     "<strong>Lección oral:</strong> explicá cómo resolviste el problema de la merienda y qué propiedad usaste.",
     "Inventá un problema de varios pasos para que lo resuelva un familiar, y corregilo vos."],
    ["Escribí los cinco pasos para resolver un problema.", "Estimá y después calculá: 9 × 198.", "Resolvé: 3 × (250 − 80) + 600 ÷ 6."],
    ["TvV-mTlvoV8", "zfMYSSek5BI"],
    bib("Proverbios 21:5", "Los pensamientos del diligente", ["“Los pensamientos del diligente ciertamente tienden a la abundancia; Mas todo el que se apresura alocadamente, de cierto va a la pobreza” (Proverbios 21:5).",
        "Resolver con orden, sin apuro, y revisar lo que hicimos es ser diligente."],
        "¿Qué pasa cuando hacemos las tareas apurados y sin revisar?"))

# Capítulo 4 · Rectas, ángulos y triángulos (PM 10-11 · CM 25-30)
S[11] = sem("Rectas, circunferencia y ángulos", "Rectas paralelas y perpendiculares; circunferencia y círculo; medir y construir ángulos",
    [("PM", 10, 10), ("CM", 25, 26), ("YA", 170, 171)],
    ["Dos rectas son <strong>paralelas</strong> si nunca se cortan, como los rieles del tren. Son <strong>perpendiculares</strong> si se cortan formando cuatro ángulos rectos, como las esquinas de una hoja. "
     "La <strong>circunferencia</strong> es la línea formada por todos los puntos que están a la misma distancia (el <strong>radio</strong>) de un centro; el <strong>círculo</strong> es la circunferencia con su interior. El <strong>diámetro</strong> mide dos radios.",
     "Un <strong>ángulo</strong> es la abertura entre dos semirrectas con el mismo origen. Se mide en <strong>grados</strong> con el <strong>transportador</strong>. "
     "Hay ángulos <strong>agudos</strong> (menos de 90°), <strong>rectos</strong> (90°), <strong>obtusos</strong> (entre 90° y 180°) y <strong>llanos</strong> (180°)."],
    ["Paralelas: no se cortan · perpendiculares: forman 90°.", "Diámetro = 2 × radio.", "Ángulos: agudo, recto, obtuso, llano."],
    [CARP + "resolvé las actividades de rectas, circunferencias y ángulos (págs. 25 y 26).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de rectas paralelas y circunferencia (págs. 170 y 171).",
     "<strong>Collage de geometría:</strong> buscá en revistas o sacá fotos en tu casa y en el barrio de rectas paralelas, perpendiculares, círculos y ángulos de cada tipo. Armá un collage con epígrafes.",
     "Con el compás, dibujá un diseño de circunferencias (una flor, un sol, una rueda) y medí con el transportador tres ángulos que se formen."],
    ["¿Qué diferencia hay entre circunferencia y círculo?", "Dibujá y medí un ángulo agudo, uno recto y uno obtuso.", "Nombrá dos objetos de tu casa con rectas paralelas y dos con rectas perpendiculares."],
    ["xZmIgZ3Aaow", "hF4gTrdrBlo"],
    bib("Proverbios 8:27-29", "Cuando trazaba el círculo", ["La Sabiduría de Dios dice: “Cuando formaba los cielos, allí estaba yo; Cuando trazaba el círculo sobre la faz del abismo; […] Cuando establecía los fundamentos de la tierra” (Proverbios 8:27, 29).",
        "La Biblia describe a Dios como un constructor que traza, mide y pone límites. Las formas que dibujamos con el compás nos recuerdan su sabiduría."],
        "¿Qué formas perfectas encontrás en la creación (el Sol, la Luna, las gotas, los panales)?"))

S[12] = sem("Triángulos", "Clasificación de triángulos; propiedad triangular; suma de los ángulos interiores; construcciones",
    [("PM", 10, 11), ("CM", 27, 28), ("YA", 138, 147)],
    ["Según sus <strong>lados</strong>, los triángulos son <strong>equiláteros</strong> (tres lados iguales), <strong>isósceles</strong> (dos iguales) o <strong>escalenos</strong> (todos distintos). "
     "Según sus <strong>ángulos</strong>, son <strong>acutángulos</strong> (tres ángulos agudos), <strong>rectángulos</strong> (uno recto) u <strong>obtusángulos</strong> (uno obtuso).",
     "No con cualquier medida se puede construir un triángulo: cada lado tiene que ser <strong>menor que la suma de los otros dos</strong> (propiedad triangular). "
     "Y en todo triángulo, la suma de los tres ángulos interiores es <strong>180°</strong>."],
    ["Por lados: equilátero, isósceles, escaleno.", "Por ángulos: acutángulo, rectángulo, obtusángulo.", "Cada lado < suma de los otros dos · ángulos: 180°."],
    [CARP + "resolvé las actividades de triángulos (págs. 27 y 28).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de triángulos (págs. 138 a 147).",
     "<strong>Experimento:</strong> recortá un triángulo de papel, cortale las tres puntas y juntalas: ¿qué ángulo forman? Pegalo en la carpeta y explicá.",
     "<strong>Cuadro de doble entrada:</strong> por lados (filas) y por ángulos (columnas). Dibujá un triángulo en cada casillero posible. ¿Hay algún casillero imposible?",
     "Con palitos de 3, 4, 5 y 9 cm, probá qué triángulos se pueden armar y cuáles no."],
    ["¿Se puede construir un triángulo con lados de 4 cm, 5 cm y 10 cm? ¿Por qué?", "Un triángulo tiene ángulos de 50° y 70°. ¿Cuánto mide el tercero? ¿Qué tipo de triángulo es?", "¿Puede un triángulo tener dos ángulos rectos? Explicá."],
    ["MextPb4-wsA", "0cbqoEysowU"],
    bib("Eclesiastés 4:12", "El cordón de tres dobleces", ["“Y si alguno prevaleciere contra uno, dos le resistirán; y cordón de tres dobleces no se rompe pronto” (Eclesiastés 4:12).",
        "El triángulo es la figura más firme: por eso se usa en puentes, techos y torres. Tres hilos trenzados son más fuertes que uno solo."],
        "¿Quiénes te ayudan a mantenerte firme? ¿A quién podés ayudar vos?"))

S[13] = sem("La mediatriz y otras construcciones", "Mediatriz de un segmento; construcción de triángulos con regla, compás y transportador; repaso del capítulo 4",
    [("PM", 11, 11), ("CM", 29, 30)],
    ["La <strong>mediatriz</strong> de un segmento es la recta perpendicular que pasa por su punto medio. Todos sus puntos están a la misma distancia de los dos extremos. "
     "Se construye con el compás: desde cada extremo se traza un arco con la misma abertura (mayor que la mitad del segmento), y se unen los dos puntos donde se cortan los arcos.",
     "Con el compás también podemos <strong>copiar segmentos</strong> y construir un triángulo conociendo sus tres lados: se traza un lado y, desde sus extremos, arcos con las medidas de los otros dos. "
     "Donde se cortan los arcos está el tercer vértice."],
    ["Mediatriz: perpendicular por el punto medio.", "Sus puntos están a igual distancia de los extremos.", "Triángulo con tres lados: regla + compás."],
    [CARP + "resolvé «Repasando, ando…» del capítulo 4 (págs. 29 y 30).",
     "Trazá con compás la mediatriz de tres segmentos de distintas medidas y comprobá con la regla que corta en el punto medio.",
     "<strong>Problema del barrio:</strong> marcá en un plano dos casas de familiares. ¿Dónde podría estar una plaza que quede a la misma distancia de las dos? Usá la mediatriz.",
     "<strong>Lección oral:</strong> explicá paso a paso cómo construiste un triángulo de lados 6 cm, 5 cm y 4 cm."],
    ["¿Qué es la mediatriz de un segmento?", "Escribí los pasos para construir una mediatriz con compás.", "Construí un triángulo equilátero de 5 cm de lado y explicá cómo lo hiciste."],
    ["ZvVMRQu4HJc", "mim05Nfu5KM"],
    bib("1 Reyes 6:7", "Piedras preparadas con precisión", ["Para el templo de Salomón, “se edificó de piedras que traían ya acabadas, de tal manera que cuando la edificaban, ni martillos ni hachas se oyeron en la casa” (1 Reyes 6:7).",
        "Las piedras se medían y cortaban con tanta precisión que encajaban en silencio. Pedro dice que nosotros somos “piedras vivas” que Dios edifica (1 Pedro 2:5)."],
        "¿Cómo te está «dando forma» Dios a vos para encajar en su casa?"))

# Capítulo 5 · Cuadriláteros (PM 12-13 · CM 31-36)
S[14] = sem("Los cuadriláteros", "Elementos y clasificación de los cuadriláteros; trapecios y paralelogramos",
    [("PM", 12, 12), ("CM", 31, 32), ("YA", 172, 176)],
    ["Un <strong>cuadrilátero</strong> es una figura de cuatro lados. Sus elementos son los <strong>lados</strong>, los <strong>vértices</strong>, los <strong>ángulos</strong> y las <strong>diagonales</strong> (segmentos que unen vértices opuestos).",
     "Según sus lados paralelos se clasifican en <strong>paralelogramos</strong> (dos pares de lados paralelos: cuadrado, rectángulo, rombo y romboide), "
     "<strong>trapecios</strong> (un solo par de lados paralelos) y <strong>trapezoides</strong> (ningún par de lados paralelos)."],
    ["Elementos: lados, vértices, ángulos, diagonales.", "Paralelogramos: 2 pares de lados paralelos.", "Trapecio: 1 par · trapezoide: ninguno."],
    [CARP + "resolvé las actividades de cuadriláteros (págs. 31 y 32).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de cuadriláteros (págs. 172 a 176).",
     "<strong>Cuadro sinóptico:</strong> clasificación de los cuadriláteros, con un dibujo de cada uno.",
     "<strong>Búsqueda en casa:</strong> encontrá cinco cuadriláteros en muebles, baldosas, ventanas o carteles. Dibujalos y clasificalos."],
    ["¿Qué diferencia hay entre un trapecio y un paralelogramo?", "Nombrá los cuatro paralelogramos y una característica de cada uno.", "Dibujá un cuadrilátero y marcá sus diagonales."],
    ["GBl62iBnQzg", "DSgvxKRzz_s"],
    bib("Apocalipsis 21:16", "Una ciudad medida", ["En la visión de la nueva Jerusalén, un ángel midió la ciudad con una caña de oro: “La ciudad se halla establecida en cuadro, y su longitud es igual a su anchura” (Apocalipsis 21:16).",
        "La Biblia termina describiendo una ciudad perfecta, medida y preparada por Dios para su pueblo."],
        "¿Qué te imaginás cuando pensás en la ciudad que Dios está preparando?"))

S[15] = sem("Propiedades de los paralelogramos", "Lados, ángulos y diagonales de los paralelogramos; suma de los ángulos interiores de un cuadrilátero",
    [("PM", 12, 13), ("CM", 33, 34)],
    ["En todo <strong>paralelogramo</strong>, los lados opuestos son iguales y paralelos, los ángulos opuestos son iguales y las diagonales se cortan en su punto medio. "
     "El <strong>rectángulo</strong> tiene cuatro ángulos rectos; el <strong>rombo</strong>, cuatro lados iguales y diagonales perpendiculares; el <strong>cuadrado</strong> tiene todo: es rectángulo y rombo a la vez.",
     "La suma de los ángulos interiores de cualquier cuadrilátero es <strong>360°</strong>: si trazamos una diagonal, queda dividido en dos triángulos, y 180° + 180° = 360°."],
    ["Paralelogramo: lados y ángulos opuestos iguales.", "El cuadrado es rectángulo y rombo a la vez.", "Ángulos interiores de un cuadrilátero: 360°."],
    [CARP + "resolvé las actividades de propiedades de los paralelogramos (págs. 33 y 34).",
     "<strong>Construcción:</strong> con regla, escuadra y compás, construí un rectángulo de 6 × 4 cm, un cuadrado de 5 cm y un rombo con diagonales de 6 y 4 cm.",
     "<strong>Cuadro comparativo:</strong> cuadrado, rectángulo, rombo y romboide: lados, ángulos y diagonales.",
     "<strong>Mosaico:</strong> diseñá un mosaico para un piso o una colcha con cuadriláteros de colores. Pintalo y pegalo en la carpeta."],
    ["¿Por qué un cuadrado es también un rombo?", "Un cuadrilátero tiene ángulos de 90°, 90° y 120°. ¿Cuánto mide el cuarto?", "Escribí dos propiedades de las diagonales del rombo."],
    ["ge_E7fQcdpk", "IxAX7MxLIpA"],
    bib("Éxodo 26:15-30", "El tabernáculo según el modelo", ["Dios le dio a Moisés medidas exactas para el tabernáculo: tablas de diez codos de largo, basas de plata, barras que unían todo. Y le dijo: “Alzarás el tabernáculo conforme al modelo que te fue mostrado en el monte” (Éxodo 26:30).",
        "Cada pieza tenía su lugar y su medida. Obedecer a Dios incluye hacer las cosas con cuidado."],
        "¿Por qué crees que a Dios le importaban tanto los detalles del tabernáculo?"))

S[16] = sem("Repasando, ando: cuadriláteros", "Repaso del capítulo 5 y evaluación mensual",
    [("PM", 12, 13), ("CM", 35, 36)],
    ["Repasamos la clasificación de los cuadriláteros, las propiedades de los paralelogramos y la suma de los ángulos interiores. "
     "En geometría, las palabras exactas importan: no es lo mismo «lados iguales» que «lados paralelos».",
     "Para estudiar, armá un <strong>glosario geométrico</strong> con las palabras de esta unidad y un dibujo al lado de cada una."],
    ["Paralelogramo, trapecio, trapezoide.", "Rectángulo, rombo, cuadrado y romboide.", "Triángulo 180° · cuadrilátero 360°."],
    [CARP + "resolvé «Repasando, ando…» del capítulo 5 (págs. 35 y 36).",
     "<strong>Glosario geométrico:</strong> 15 palabras de la unidad con su definición y un dibujo.",
     "<strong>Lección oral:</strong> explicá a la familia, con dibujos, en qué se parecen y en qué se diferencian el rombo y el cuadrado.",
     "Resolvé la evaluación mensual."],
    ["¿Todos los rectángulos son paralelogramos? ¿Todos los paralelogramos son rectángulos?", "Dibujá un trapecio y un trapezoide.", "¿Cuánto suman los ángulos de un cuadrilátero? ¿Por qué?"],
    ["_4HxJlHaj9I", "vJskILrx5Kw"],
    bib("Isaías 28:16", "La piedra angular", ["“He aquí que yo he puesto en Sion por fundamento una piedra, piedra probada, angular, preciosa, de cimiento estable” (Isaías 28:16).",
        "La <em>piedra angular</em> era la que daba la escuadra exacta a toda la construcción. El Nuevo Testamento dice que esa piedra es Jesucristo (Efesios 2:20)."],
        "¿Qué quiere decir que Jesús es la piedra angular de nuestra vida?"))

# ------------------------------------------------------------------ Unidad 3 · Partes de un entero
# Capítulo 6 · Racionales (PM 14-15 · CM 37-50)
S[17] = sem("Fracciones en repartos y medidas", "Las fracciones para repartir y medir; fracciones mayores y menores que el entero; números mixtos",
    [("PM", 14, 14), ("CM", 37, 38), ("YA", 180, 185)],
    ["Usamos <strong>fracciones</strong> cuando repartimos en partes iguales o medimos algo que no da justo. En 3/4, el <strong>denominador</strong> (4) dice en cuántas partes iguales se divide el entero, "
     "y el <strong>numerador</strong> (3) cuántas partes tomamos.",
     "Si el numerador es menor que el denominador, la fracción es <strong>menor que 1</strong>. Si es mayor, es <strong>mayor que 1</strong> y se puede escribir como <strong>número mixto</strong>: 7/4 = 1 3/4. "
     "Repartir 7 alfajores entre 4 personas da 7/4 a cada una: un alfajor entero y tres cuartos."],
    ["Numerador: partes que se toman · denominador: partes del entero.", "Numerador > denominador → mayor que 1.", "7/4 = 1 + 3/4 = 1 3/4."],
    [CARP + "resolvé las primeras actividades de fracciones (págs. 37 y 38).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de fracciones (págs. 180 a 185).",
     "<strong>En la cocina:</strong> con un adulto, prepará una receta que use 1/2 taza, 3/4 de taza o 1/4 kg. Anotá las fracciones de la receta y qué significa cada una.",
     "<strong>Trabajo práctico:</strong> repartí 5 tortas dibujadas entre 4, 3 y 6 personas. Escribí cuánto le toca a cada una como fracción y como número mixto."],
    ["Repartí 9 pizzas entre 4 personas. ¿Cuánto le toca a cada una?", "Escribí como número mixto: 11/3 y 9/2.", "¿Por qué 5/5 es igual a 1?"],
    ["c9cTIjBqFTw", "KDV0ew78vdU"],
    bib("Génesis 47:23-24", "Un quinto para el rey", ["José, administrador de Egipto en tiempos de hambre, dio semilla al pueblo y estableció: “De los frutos daréis el quinto a Faraón, y las cuatro partes serán vuestras para sembrar las tierras y para vuestro mantenimiento” (Génesis 47:24).",
        "José usó fracciones para administrar con sabiduría y salvar a muchas personas del hambre."],
        "Si una familia cosecha 100 bolsas de trigo, ¿cuántas da y cuántas guarda? ¿Qué te enseña José sobre administrar?"))

S[18] = sem("Fracciones equivalentes y comparación", "Fracciones equivalentes; simplificar y amplificar; comparar y ordenar fracciones; la recta numérica",
    [("PM", 14, 14), ("CM", 39, 40)],
    ["Dos fracciones son <strong>equivalentes</strong> si representan la misma cantidad: 1/2 = 2/4 = 4/8. Para obtener una equivalente, multiplicamos (<strong>amplificamos</strong>) o dividimos (<strong>simplificamos</strong>) "
     "el numerador y el denominador por el mismo número.",
     "Para <strong>comparar</strong> fracciones: si tienen igual denominador, es mayor la de mayor numerador; si tienen igual numerador, es mayor la de <em>menor</em> denominador (1/3 es más que 1/5). "
     "Si no, las convertimos en equivalentes con el mismo denominador. En la recta numérica, cada fracción tiene su lugar entre los números naturales."],
    ["Equivalentes: × o ÷ numerador y denominador por el mismo número.", "Igual numerador: mayor la de menor denominador.", "Para comparar, igualar denominadores."],
    [CARP + "resolvé las actividades de fracciones equivalentes y comparación (págs. 39 y 40).",
     "<strong>Material concreto:</strong> doblá tiras de papel del mismo largo en 2, 4, 8, 3 y 6 partes. Pintá y compará: ¿qué fracciones son equivalentes?",
     "Dibujá una recta numérica del 0 al 2 y ubicá: 1/2, 3/4, 1 1/4, 3/2 y 7/4.",
     "<strong>Juego de la guerra de fracciones:</strong> con tarjetas de fracciones, cada jugador da vuelta una; gana la mayor."],
    ["Escribí tres fracciones equivalentes a 2/3.", "Simplificá: 12/18 y 20/25.", "Ordená de menor a mayor: 3/4, 2/3, 5/6, 1/2."],
    ["4NHEhe7jz0o", "9UsapfZZc3w"],
    bib("Lucas 21:1-4", "La ofrenda de la viuda", ["Jesús vio a los ricos que echaban grandes ofrendas, y a una viuda pobre que echó dos blancas. Dijo: “En verdad os digo, que esta viuda pobre echó más que todos” (Lucas 21:3).",
        "Los ricos dieron una fracción muy pequeña de lo que tenían; ella dio todo su sustento, el entero. Para Dios, lo que cuenta no es la cantidad sino el corazón."],
        "¿Cómo puede ser que dos monedas valgan más que muchas? ¿Qué le importa a Dios cuando damos?"))

S[19] = sem("Suma y resta de fracciones", "Sumar y restar fracciones de igual y distinto denominador; problemas",
    [("PM", 15, 15), ("CM", 41, 42), ("YA", 190, 193)],
    ["Para sumar o restar fracciones con el <strong>mismo denominador</strong>, sumamos o restamos los numeradores y dejamos el mismo denominador: 2/7 + 3/7 = 5/7.",
     "Si los denominadores son <strong>distintos</strong>, primero buscamos fracciones equivalentes con un denominador común (sirve el MCM): 1/2 + 1/3 = 3/6 + 2/6 = 5/6. "
     "Muchas veces podemos calcular mentalmente: 1/2 + 1/4 = 3/4, porque media es lo mismo que dos cuartos."],
    ["Igual denominador: se suman los numeradores.", "Distinto denominador: buscar equivalentes con denominador común.", "El MCM de los denominadores sirve de denominador común."],
    [CARP + "resolvé las actividades de suma y resta de fracciones (págs. 41 y 42).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de operaciones con fracciones (págs. 190 a 193).",
     "<strong>Problema de la huerta:</strong> la familia sembró 1/3 de la huerta con tomates y 1/4 con lechuga. ¿Qué parte sembraron? ¿Qué parte queda libre? Dibujalo.",
     "<strong>Lección oral:</strong> explicá con dibujos por qué 1/2 + 1/3 no es 2/5."],
    ["Calculá: 3/8 + 2/8 y 5/6 − 1/6.", "Calculá: 1/2 + 2/5 y 3/4 − 1/3.", "Juan comió 2/8 de una torta y su hermana 3/8. ¿Qué parte comieron? ¿Cuánto queda?"],
    ["RkRI22TED88", "qJtoI1ipxs8"],
    bib("Hechos 2:44-45", "Tenían en común todas las cosas", ["Los primeros cristianos “tenían en común todas las cosas; y vendían sus propiedades y sus bienes, y lo repartían a todos según la necesidad de cada uno” (Hechos 2:44-45).",
        "Sumar lo de cada uno y repartir según la necesidad es una manera de vivir el amor de Cristo."],
        "¿Qué podés compartir esta semana con alguien que lo necesita?"))

S[20] = sem("Fracción de un número y multiplicación", "Calcular la fracción de una cantidad; multiplicar una fracción por un número natural",
    [("PM", 15, 15), ("CM", 43, 44), ("YA", 194, 197)],
    ["Para calcular la <strong>fracción de un número</strong>, dividimos por el denominador y multiplicamos por el numerador: 3/4 de 20 = (20 ÷ 4) × 3 = 15. "
     "Así calculamos «la mitad de los invitados», «un cuarto del camino» o «dos tercios de la cosecha».",
     "Multiplicar una fracción por un número natural es sumarla varias veces: 3 × 2/5 = 2/5 + 2/5 + 2/5 = 6/5. Multiplicamos el número por el numerador y dejamos el denominador."],
    ["a/b de N: N ÷ b × a.", "n × a/b = (n × a)/b.", "Media = 1/2 · cuarto = 1/4 · tercio = 1/3."],
    [CARP + "resolvé las actividades de fracción de un número (págs. 43 y 44).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de fracciones (págs. 194 a 197).",
     "<strong>Receta por tres:</strong> elegí una receta con fracciones y calculá los ingredientes para hacerla tres veces más grande.",
     "<strong>Encuesta familiar:</strong> preguntá a 12 familiares su fruta preferida y expresá los resultados como fracción del total.",
     "Resolvé la evaluación mensual."],
    ["Calculá: 2/3 de 45 y 3/5 de 100.", "Calculá: 4 × 3/8 y escribilo como número mixto.", "En un viaje de 240 km, ya recorrimos 3/4. ¿Cuántos km faltan?"],
    ["oiZ9sOUqZU8", "YoVxVy3-u0A"],
    bib("Malaquías 3:10", "El diezmo", ["“Traed todos los diezmos al alfolí y haya alimento en mi casa; y probadme ahora en esto, dice Jehová de los ejércitos, si no os abriré las ventanas de los cielos” (Malaquías 3:10).",
        "El <em>diezmo</em> es la décima parte, 1/10. Israel devolvía a Dios una fracción de lo que recibía, para reconocer que todo viene de Él."],
        "Si recibieras $5.000, ¿cuánto sería 1/10? ¿Por qué dar a Dios es una manera de agradecer?"))

S[21] = sem("Fracciones decimales y números decimales", "Fracciones decimales; décimos, centésimos y milésimos; leer, escribir y comparar decimales",
    [("PM", 14, 14), ("CM", 45, 46), ("YA", 186, 189)],
    ["Las <strong>fracciones decimales</strong> tienen denominador 10, 100, 1.000…: 3/10, 25/100. Se pueden escribir como <strong>números decimales</strong>: 3/10 = 0,3 (tres décimos); 25/100 = 0,25 (veinticinco centésimos); 7/1.000 = 0,007 (siete milésimos).",
     "Usamos decimales con el dinero ($12,50), las medidas (1,75 m) y los pesos (0,5 kg). Para <strong>comparar</strong>, miramos primero la parte entera y después los décimos, centésimos y milésimos: "
     "0,5 es mayor que 0,45, porque 5 décimos es más que 4 décimos."],
    ["Décimos 1/10 = 0,1 · centésimos 1/100 = 0,01 · milésimos 1/1.000 = 0,001.", "0,5 = 0,50 = 0,500.", "Comparar: parte entera, después décimos, centésimos…"],
    [CARP + "resolvé las actividades de expresiones decimales (págs. 45 y 46).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de números decimales (págs. 186 a 189).",
     "<strong>Decimales en casa:</strong> buscá en paquetes, tickets y etiquetas diez números decimales (precios, pesos, litros). Escribilos como fracción decimal y ordenalos.",
     "<strong>Cuadro:</strong> fracción decimal · número decimal · cómo se lee, para 8 ejemplos."],
    ["Escribí como decimal: 7/10, 35/100, 4/1.000.", "Ordená de menor a mayor: 0,7 · 0,07 · 0,77 · 0,707.", "¿Por qué 0,5 es igual a 1/2?"],
    ["K5gBz7WflAM", "zBAOT2vUFPI"],
    bib("Ezequiel 45:10", "Balanzas justas", ["Dios ordenó: “Balanzas justas, efa justo, y bato justo tendréis” (Ezequiel 45:10). Y en Proverbios: “El peso falso es abominación a Jehová; Mas la pesa cabal le agrada” (Proverbios 11:1).",
        "Una diferencia de pocos centésimos en la balanza puede parecer poco, pero engañar es pecado. Dios quiere que seamos honestos en todo, también con los números."],
        "¿Por qué a Dios le importa que las balanzas y los precios sean justos?"))

S[22] = sem("Operaciones con números decimales", "Sumar y restar decimales; multiplicar y dividir decimales por números naturales y por 10, 100 y 1.000",
    [("PM", 15, 15), ("CM", 47, 48), ("YA", 198, 203)],
    ["Para <strong>sumar y restar</strong> decimales, encolumnamos la coma: décimos con décimos, centésimos con centésimos. Si falta alguna cifra, completamos con ceros: 3,5 − 1,25 = 3,50 − 1,25 = 2,25.",
     "Para <strong>multiplicar un decimal por un natural</strong>, multiplicamos como si no hubiera coma y después separamos tantas cifras decimales como tenía el decimal: 2,35 × 4 = 9,40. "
     "Para <strong>dividir</strong> un decimal por un natural, ponemos la coma en el cociente cuando bajamos la primera cifra decimal. Al multiplicar por 10, 100 o 1.000, la coma se corre a la derecha 1, 2 o 3 lugares; al dividir, a la izquierda."],
    ["Sumar y restar: encolumnar la coma.", "× natural: se cuentan las cifras decimales.", "× 10, 100, 1.000: la coma va a la derecha; ÷: a la izquierda."],
    [CARP + "resolvé las actividades de operaciones con decimales (págs. 47 y 48).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de operaciones con decimales (págs. 198 a 203).",
     "<strong>El almacén de la familia:</strong> armá una lista de compras con precios reales con centavos. Calculá el total, el vuelto de un billete y el precio de 3 unidades de cada producto.",
     "<strong>Trabajo práctico:</strong> medí la altura de cuatro familiares en metros (por ejemplo, 1,62 m). Calculá la diferencia entre el más alto y el más bajo, y el promedio."],
    ["Calculá: 12,5 + 3,75 y 10 − 4,36.", "Calculá: 3,25 × 6 y 15,6 ÷ 4.", "Calculá: 0,45 × 100 y 37,2 ÷ 10."],
    ["zRyZ_XPo_SE", "Hs_ONgx84Jg"],
    bib("Mateo 25:14-21", "Los talentos", ["En la parábola de los talentos, el señor entregó a sus siervos cinco, dos y un talento. Los que trabajaron con ellos los duplicaron, y el señor les dijo: “Bien, buen siervo y fiel; sobre poco has sido fiel, sobre mucho te pondré” (Mateo 25:21).",
        "Dios nos confía dones, tiempo y bienes. Él espera que los administremos con fidelidad y los hagamos rendir."],
        "¿Qué «talentos» te confió Dios? ¿Cómo los podés hacer rendir?"))

S[23] = sem("Repasando, ando: fracciones y decimales", "Repaso del capítulo 6; relación entre fracciones y decimales",
    [("PM", 14, 15), ("CM", 49, 50)],
    ["Repasamos todo el capítulo de números racionales: fracciones en repartos y medidas, equivalencias, comparación, suma y resta, fracción de un número, decimales y sus operaciones. "
     "Recordá que una misma cantidad se puede escribir de muchas maneras: 1/2 = 2/4 = 5/10 = 0,5 = 0,50.",
     "Para pasar una fracción a decimal, dividimos el numerador por el denominador: 3/4 = 3 ÷ 4 = 0,75."],
    ["1/2 = 0,5 · 1/4 = 0,25 · 3/4 = 0,75 · 1/5 = 0,2.", "Fracción → decimal: numerador ÷ denominador.", "Una cantidad, muchas escrituras."],
    [CARP + "resolvé «Repasando, ando…» del capítulo 6 (págs. 49 y 50).",
     "<strong>Memotest:</strong> armá 12 tarjetas con parejas fracción-decimal (1/2 y 0,5; 3/4 y 0,75…) y jugá con la familia.",
     "<strong>Lección oral:</strong> explicá tres maneras distintas de escribir la misma cantidad.",
     "<strong>Cuadro comparativo:</strong> fracciones y decimales: cómo se suman, cómo se comparan y cuándo conviene usar cada uno."],
    ["Escribí como decimal: 1/4, 3/5 y 7/20.", "Escribí como fracción: 0,6 y 0,125.", "Resolvé: Ana tenía $2.500 y gastó 2/5. ¿Cuánto le queda?"],
    ["pOm1azhMuYM", "nz8MZQWrHI0"],
    bib("Juan 6:12", "Que no se pierda nada", ["Después de alimentar a la multitud, Jesús dijo a sus discípulos: “Recoged los pedazos que sobraron, para que no se pierda nada” (Juan 6:12).",
        "Jesús, que había multiplicado el pan, también cuidó los pedazos. Las partes pequeñas también importan."],
        "¿Qué «pedacitos» de comida, tiempo o materiales podemos aprovechar mejor en casa?"))

# Capítulo 7 · Proporcionalidad (PM 16-17 · CM 51-56)
S[24] = sem("La proporcionalidad directa", "Relaciones de proporcionalidad directa; tablas; constante de proporcionalidad",
    [("PM", 16, 16), ("CM", 51, 52), ("YA", 148, 153)],
    ["Dos magnitudes son <strong>directamente proporcionales</strong> si, cuando una se duplica, la otra también se duplica; si una se reduce a la mitad, la otra también. "
     "Por ejemplo, la cantidad de kilos de manzanas y lo que pagamos: si 1 kg cuesta $2.000, 2 kg cuestan $4.000 y 3 kg, $6.000.",
     "En una tabla de proporcionalidad directa, si dividimos cada valor de la segunda fila por el de la primera, siempre da el mismo número: la <strong>constante de proporcionalidad</strong>. "
     "En el ejemplo, la constante es 2.000, el precio por kilo."],
    ["Si una se duplica, la otra se duplica.", "Constante = valor de abajo ÷ valor de arriba.", "Se pueden sumar columnas de la tabla."],
    [CARP + "resolvé las actividades de proporcionalidad directa (págs. 51 y 52).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de proporcionalidad (págs. 148 a 153).",
     "<strong>Tabla de la receta:</strong> armá una tabla con los ingredientes de una receta para 2, 4, 6 y 10 personas.",
     "Resolvé la evaluación integradora del 2.º trimestre."],
    ["Si 3 cuadernos cuestan $9.000, ¿cuánto cuestan 7? Hacé una tabla.", "¿Cuál es la constante de proporcionalidad de tu tabla?", "Inventá una situación de proporcionalidad directa de la vida en casa."],
    ["nP9SwAqhVTI", "TyLl03BXNps"],
    bib("Lucas 12:48", "A quien mucho se le da", ["Jesús enseñó: “A todo aquel a quien se haya dado mucho, mucho se le demandará” (Lucas 12:48).",
        "Es como una proporción: cuanto más recibimos de Dios, más responsabilidad tenemos de usarlo bien y compartirlo."],
        "¿Qué cosas recibiste de Dios? ¿Qué responsabilidad viene con ellas?"))

# ------------------------------------------------------------------ Unidad 4 · Medir, comparar y organizar
S[25] = sem("¿Proporcional o no?", "Distinguir relaciones proporcionales y no proporcionales; problemas con tablas",
    [("PM", 16, 17), ("CM", 53, 54), ("YA", 154, 157)],
    ["No todas las relaciones son proporcionales. La edad y la altura de una persona, por ejemplo, no lo son: a los 2 años no medimos la mitad que a los 4. "
     "Tampoco el precio de una promoción «lleve 3, pague 2». Para saber si una relación es proporcional, comprobamos si la constante es siempre la misma.",
     "En los problemas de proporcionalidad podemos usar el <strong>valor de la unidad</strong> (cuánto cuesta uno) o las <strong>propiedades</strong>: el doble, la mitad, sumar columnas."],
    ["Proporcional: la constante es siempre igual.", "No proporcional: la edad y la altura, las promociones.", "Valor de la unidad: dividir y después multiplicar."],
    [CARP + "resolvé las actividades de relaciones proporcionales y no proporcionales (págs. 53 y 54).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de proporcionalidad (págs. 154 a 157).",
     "<strong>Investigación en el almacén:</strong> comparé con un adulto el precio de un producto en paquete chico y grande. ¿El precio es proporcional al peso? ¿Cuál conviene?",
     "<strong>Cuadro comparativo:</strong> tres situaciones proporcionales y tres que no lo son, con una tabla de cada una."],
    ["¿Es proporcional la edad de una persona y su peso? ¿Por qué?", "Un auto recorre 80 km por hora. ¿Cuánto recorre en 2 horas y media?", "¿Cómo te das cuenta de si una tabla es de proporcionalidad directa?"],
    ["8srvGOluSvk", "kwlMJA1I_go"],
    bib("Mateo 13:31-32", "El grano de mostaza", ["Jesús comparó el reino de los cielos con un grano de mostaza, “el más pequeño de todas las semillas”, que crece y se hace árbol, “de tal manera que vienen las aves del cielo y hacen nidos en sus ramas” (Mateo 13:32).",
        "El crecimiento del reino de Dios no es proporcional a lo que se ve al principio: de lo muy pequeño Dios hace algo grande."],
        "¿Qué cosa pequeña que hiciste puede usar Dios para algo grande?"))

S[26] = sem("Repasando, ando: proporcionalidad", "Repaso del capítulo 7; escalas y planos",
    [("PM", 16, 17), ("CM", 55, 56)],
    ["Repasamos la proporcionalidad directa, la constante y cómo reconocer cuándo una relación no es proporcional. "
     "Una aplicación muy útil es la <strong>escala</strong> de los planos y mapas: si la escala es 1 : 100, cada centímetro del plano representa 100 cm (1 m) de la realidad.",
     "Las escalas son relaciones de proporcionalidad directa: si en el plano una pared mide 4 cm, en la realidad mide 4 m."],
    ["Escala 1 : 100 → 1 cm del plano = 1 m real.", "Plano y realidad son proporcionales.", "Constante = valor de la unidad."],
    [CARP + "resolvé «Repasando, ando…» del capítulo 7 (págs. 55 y 56).",
     "<strong>Trabajo práctico, plano de mi casa:</strong> medí con una cinta métrica dos ambientes de tu casa y dibujalos en escala 1 : 100 en papel cuadriculado.",
     "<strong>Lección oral:</strong> mostrá tu plano y explicá cómo usaste la escala.",
     "Calculá con un mapa de la Argentina y su escala la distancia en línea recta entre tu ciudad y otra."],
    ["En un plano 1 : 100, una habitación mide 4 cm × 3 cm. ¿Cuánto mide en la realidad?", "Completá una tabla de proporcionalidad con constante 150.", "Explicá con tus palabras qué es una escala."],
    ["nP9SwAqhVTI", "8srvGOluSvk"],
    bib("Génesis 6:14-16", "El plano del arca", ["Dios le dio a Noé las medidas del arca: “De trescientos codos la longitud del arca, de cincuenta codos su anchura, y de treinta codos su altura” (Génesis 6:15).",
        "Noé construyó obedeciendo un plano dado por Dios. Esas proporciones hacían que el arca fuera estable en el agua."],
        "¿Qué habría pasado si Noé hubiera cambiado las medidas a su gusto? ¿Por qué conviene obedecer el plan de Dios?"))

# Capítulo 8 · Medida (PM 18-19 · CM 57-62)
S[27] = sem("Medidas de longitud, peso y capacidad", "El sistema métrico; unidades de longitud, peso y capacidad y sus equivalencias",
    [("PM", 18, 18), ("CM", 57, 58), ("YA", 204, 209)],
    ["El <strong>Sistema Métrico Legal Argentino</strong> (SIMELA) usa unidades que se relacionan de 10 en 10, igual que nuestro sistema de numeración. "
     "La unidad de <strong>longitud</strong> es el <strong>metro</strong> (km, hm, dam, m, dm, cm, mm); la de <strong>peso</strong>, el <strong>gramo</strong> (kg, g, mg); la de <strong>capacidad</strong>, el <strong>litro</strong> (l, dl, cl, ml).",
     "Para pasar de una unidad mayor a una menor, multiplicamos (2,5 km = 2.500 m); de una menor a una mayor, dividimos (750 g = 0,75 kg). "
     "Hay medidas antiguas que todavía se usan, como la <em>legua</em> o la <em>pulgada</em>, y en la Biblia se medía con el <em>codo</em>, el <em>palmo</em> y el <em>efa</em>."],
    ["1 km = 1.000 m · 1 m = 100 cm · 1 cm = 10 mm.", "1 kg = 1.000 g · 1 l = 1.000 ml.", "Mayor → menor: × · menor → mayor: ÷."],
    [CARP + "resolvé las actividades de unidades de medida (págs. 57 y 58).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de medidas (págs. 204 a 209).",
     "<strong>Laboratorio de medidas en casa:</strong> estimá y después medí el largo de la mesa, el peso de una bolsa de papas y la capacidad de una jarra. Armá un cuadro: objeto · estimación · medida real · diferencia.",
     "<strong>Medidas bíblicas:</strong> averiguá cuánto mide un codo (unos 45 cm) y medí tu propio codo. ¿Cuánto mediría el arca de Noé en metros?"],
    ["Expresá en metros: 3,4 km, 250 cm y 8 dm.", "Expresá en kilos: 2.300 g y 450 g.", "¿Cuántos vasos de 250 ml se llenan con una botella de 1,5 l?"],
    ["kzrplJ1jvko", "zfhQUYzDkvY"],
    bib("Proverbios 16:11", "Peso y balanzas justas son de Jehová", ["“Peso y balanzas justas son de Jehová; Obra suya son todas las pesas de la bolsa” (Proverbios 16:11).",
        "Las medidas comunes nos permiten confiar unos en otros cuando compramos y vendemos. Medir con honestidad es amar al prójimo."],
        "¿Qué pasaría en un mercado donde cada uno midiera como quisiera?"))

S[28] = sem("El tiempo, el perímetro y el área", "Medidas de tiempo; perímetro y área de figuras; unidades de superficie",
    [("PM", 19, 19), ("CM", 59, 60), ("YA", 210, 211)],
    ["El <strong>tiempo</strong> no se mide de 10 en 10: 1 hora = 60 minutos, 1 minuto = 60 segundos, 1 día = 24 horas, 1 año = 365 días (366 en los bisiestos). "
     "Un siglo son 100 años.",
     "El <strong>perímetro</strong> es la medida del <em>borde</em> de una figura: sumamos sus lados. El <strong>área</strong> es la medida de la <em>superficie</em>: cuántos cuadraditos entran. "
     "El área de un rectángulo es <strong>base × altura</strong> y se mide en unidades cuadradas: cm², m². Dos figuras pueden tener el mismo perímetro y distinta área."],
    ["1 h = 60 min · 1 min = 60 s · 1 día = 24 h.", "Perímetro: suma de los lados (borde).", "Área del rectángulo: base × altura (cm², m²)."],
    [CARP + "resolvé las actividades de tiempo, perímetro y área (págs. 59 y 60).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de medidas (págs. 210 y 211).",
     "<strong>Trabajo práctico en el patio o la huerta:</strong> medí un cantero o una habitación. Calculá cuánto alambre hace falta para cercarlo (perímetro) y cuánta tierra o cerámica para cubrirlo (área).",
     "<strong>Mi semana en minutos:</strong> calculá cuántos minutos por semana dedicás a estudiar, a leer la Biblia, a jugar y a ayudar en casa. Representalo en una tabla.",
     "Resolvé la evaluación mensual."],
    ["¿Cuántos minutos hay en 3 horas y cuarto?", "Calculá el perímetro y el área de un rectángulo de 8 m × 5 m.", "Dibujá dos rectángulos con perímetro 20 cm y distinta área."],
    ["d3rI0ONOMMY", "U4sUAKqReoY"],
    bib("Efesios 5:15-16", "Aprovechando bien el tiempo", ["“Mirad, pues, con diligencia cómo andéis, no como necios sino como sabios, aprovechando bien el tiempo” (Efesios 5:15-16).",
        "Todos tenemos las mismas 24 horas por día. Dios nos invita a usarlas con sabiduría."],
        "Mirando tu tabla de minutos, ¿hay algo que te gustaría cambiar?"))

S[29] = sem("Repasando, ando: medidas", "Repaso del capítulo 8; problemas de medida",
    [("PM", 18, 19), ("CM", 61, 62)],
    ["Repasamos las unidades de longitud, peso, capacidad y tiempo, y el cálculo de perímetro y área. "
     "Antes de resolver un problema de medida, fijate que todas las cantidades estén en la <strong>misma unidad</strong>: no se pueden sumar metros con centímetros sin convertirlos.",
     "Estimar también es importante: una puerta mide unos 2 m, una botella grande tiene 2 l y un kilo de harina pesa… 1 kg."],
    ["Todas las medidas en la misma unidad antes de operar.", "Perímetro (m) y área (m²) no son lo mismo.", "Estimar para controlar."],
    [CARP + "resolvé «Repasando, ando…» del capítulo 8 (págs. 61 y 62).",
     "<strong>Entrevista:</strong> preguntale a un adulto que trabaje con medidas (albañil, costurera, cocinero, carpintero, agricultor) qué unidades usa, con qué instrumentos y por qué es importante medir bien. Escribí la entrevista.",
     "<strong>Collage de instrumentos de medida:</strong> buscá imágenes de reloj, balanza, cinta métrica, jarra medidora, termómetro y regla. Pegalas con un epígrafe que diga qué miden.",
     "<strong>Lección oral:</strong> contá lo que aprendiste en la entrevista."],
    ["Ordená de menor a mayor: 1,2 km · 1.050 m · 120.000 cm.", "Una cinta de 3 m se corta en trozos de 25 cm. ¿Cuántos trozos salen?", "¿Qué instrumento usarías para medir la fiebre, el peso de un bebé y el largo de una sábana?"],
    ["kzrplJ1jvko", "d3rI0ONOMMY"],
    bib("Job 38:4-5", "¿Quién ordenó sus medidas?", ["Dios le preguntó a Job: “¿Dónde estabas tú cuando yo fundaba la tierra? […] ¿Quién ordenó sus medidas, si lo sabes? ¿O quién extendió sobre ella cordel?” (Job 38:4-5).",
        "Nosotros medimos con reglas y balanzas; Dios diseñó las medidas de todo el universo."],
        "¿Qué sentís al pensar en el tamaño de la creación y en el cuidado de Dios por los detalles?"))

# Capítulo 9 · Cuerpos geométricos (PM 20-21 · CM 63-66)
S[30] = sem("Los cuerpos geométricos", "Poliedros y cuerpos redondos; prismas y pirámides; caras, aristas y vértices; desarrollos planos",
    [("PM", 20, 21), ("CM", 63, 66), ("YA", 177, 179)],
    ["Los <strong>cuerpos geométricos</strong> ocupan un lugar en el espacio. Los <strong>poliedros</strong> tienen todas sus caras planas (cubo, prismas, pirámides); "
     "los <strong>cuerpos redondos</strong> tienen al menos una superficie curva (cilindro, cono, esfera).",
     "Los poliedros tienen <strong>caras</strong>, <strong>aristas</strong> (donde se juntan dos caras) y <strong>vértices</strong> (donde se juntan las aristas). "
     "Los <strong>prismas</strong> tienen dos bases iguales y paralelas y caras laterales rectangulares; las <strong>pirámides</strong> tienen una base y caras triangulares que se juntan en un vértice. "
     "Si desarmamos un cuerpo y lo apoyamos en el plano, obtenemos su <strong>desarrollo plano</strong>."],
    ["Poliedros: caras planas · redondos: superficie curva.", "Prisma: 2 bases · pirámide: 1 base y un vértice.", "Caras, aristas y vértices."],
    [CARP + "resolvé las actividades de cuerpos geométricos y «Repasando, ando…» del capítulo 9 (págs. 63 a 66).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de cuerpos geométricos (págs. 177 a 179).",
     "<strong>Trabajo práctico:</strong> desarmá cajas de remedios, de té o de alfajores y pegá su desarrollo plano. Después dibujá el desarrollo de una pirámide de base cuadrada, recortalo y armalo.",
     "<strong>Cuadro:</strong> cubo, prisma triangular, pirámide cuadrangular y pirámide triangular: cantidad de caras, aristas y vértices. ¿Ves alguna relación entre los números?",
     "Construí un cubo y una pirámide con palitos y bolitas de plastilina."],
    ["¿Qué diferencia hay entre un prisma y una pirámide?", "¿Cuántas caras, aristas y vértices tiene un prisma de base hexagonal?", "Nombrá tres objetos de tu casa con forma de cuerpo redondo."],
    ["5GLduNQ5kA4", "ep31rCheGTg"],
    bib("Juan 14:2-3", "Voy a preparar lugar", ["Jesús dijo: “En la casa de mi Padre muchas moradas hay; […] voy, pues, a preparar lugar para vosotros” (Juan 14:2).",
        "Las casas, los graneros y los templos se construyen con cuerpos geométricos. Jesús, que era carpintero, prometió preparar un lugar para los que creen en Él."],
        "¿Cómo te imaginás la casa del Padre? ¿Qué te da saber que Jesús prepara un lugar para vos?"))

# Capítulo 10 · Datos y probabilidad (PM 22-23 · CM 67-70)
S[31] = sem("Tablas, gráficos y probabilidad", "Organizar datos en tablas; gráficos de barras, pictogramas y gráficos circulares; promedio; sucesos seguros, posibles e imposibles",
    [("PM", 22, 23), ("CM", 67, 70), ("YA", 158, 169)],
    ["La <strong>estadística</strong> nos ayuda a organizar información. Primero recolectamos datos (con una encuesta, por ejemplo), los ordenamos en una <strong>tabla de frecuencias</strong> y los mostramos en un <strong>gráfico</strong>: "
     "de <strong>barras</strong>, <strong>pictograma</strong> o <strong>circular</strong> (de torta), que muestra cómo se reparte un total.",
     "La <strong>probabilidad</strong> estudia qué tan posible es que algo pase. Un suceso es <strong>seguro</strong> si pasa siempre, <strong>imposible</strong> si no puede pasar y <strong>posible</strong> si puede pasar o no. "
     "Al tirar un dado, sacar un número menor que 7 es seguro; sacar un 8 es imposible; sacar un 6 es posible: 1 de 6 casos."],
    ["Datos → tabla → gráfico → conclusiones.", "Barras, pictograma, circular.", "Seguro, posible, imposible: casos favorables / casos posibles."],
    [CARP + "resolvé las actividades de estadística y probabilidad y «Repasando, ando…» del capítulo 10 (págs. 67 a 70).",
     "Resolvé en <em>Yo amo aprender 5</em> las actividades de gráficos (págs. 158 a 169).",
     "<strong>Encuesta familiar:</strong> preguntá a 20 familiares, amigos o vecinos su libro de la Biblia favorito, su comida preferida o su deporte. Armá la tabla y un gráfico de barras y uno circular.",
     "<strong>Experimento:</strong> tirá un dado 30 veces y anotá los resultados. ¿Salieron todos los números la misma cantidad de veces?",
     "<strong>Lección oral:</strong> presentá los gráficos de tu encuesta y explicá tres conclusiones."],
    ["¿Para qué sirve un gráfico circular?", "Escribí un suceso seguro, uno posible y uno imposible al sacar una bolita de una bolsa con 3 rojas y 2 azules.", "Escribí tres conclusiones de tu encuesta."],
    ["dGsln9kdR8g", "FRvbjh2gy_w"],
    bib("Proverbios 16:33", "Dios gobierna lo que parece azar", ["“La suerte se echa en el regazo; Mas de Jehová es la decisión de ella” (Proverbios 16:33).",
        "Para nosotros, el resultado de un dado es incierto. Pero para Dios nada sucede por casualidad: Él gobierna todas las cosas y cuida a sus hijos."],
        "¿Qué diferencia hay entre «tener suerte» y confiar en que Dios cuida tu vida?"))

S[32] = sem("Repaso final y evaluación integradora anual", "Repaso de todo el año",
    [("CM", 71, 72)],
    ["¡Llegamos al final del año! Esta semana repasamos los grandes temas: números grandes y sistemas de numeración, operaciones y propiedades, múltiplos y divisores, geometría (ángulos, triángulos y cuadriláteros), "
     "fracciones y decimales, proporcionalidad, medidas, cuerpos y estadística.",
     "Mirá tu carpeta desde el principio: fijate cuánto aprendiste. Elegí el tema que más te gustó y el que más te costó, y repasalos con una ficha."],
    ["Números · operaciones · múltiplos y divisores.", "Geometría · fracciones · decimales.", "Proporcionalidad · medidas · cuerpos · datos."],
    [CARP + "resolvé el repaso final (págs. 71 y 72).",
     "<strong>Feria de matemática en casa:</strong> elegí tres trabajos del año (el plano, el mosaico, la encuesta, los desarrollos de cuerpos) y presentalos a la familia como en una muestra.",
     "<strong>Carta:</strong> escribile una carta a un chico o chica de 4.º contándole qué va a aprender en 5.º y dándole un consejo para estudiar matemática.",
     "Resolvé la evaluación integradora anual."],
    ["¿Qué tema de matemática aprendiste este año que antes no sabías?", "Escribí un problema que combine fracciones y medidas, y resolvelo.", "¿En qué situaciones de la vida en casa usás la matemática?"],
    ["4G4aOfXFwoc", "hB0-9G9P7Us"],
    bib("Salmo 104:24", "Todo lo hiciste con sabiduría", ["“¡Cuán innumerables son tus obras, oh Jehová! Hiciste todas ellas con sabiduría; La tierra está llena de tus beneficios” (Salmo 104:24).",
        "Los números, las formas y las medidas que estudiamos este año nos muestran la sabiduría del Creador. Todo lo que aprendemos es para darle gloria."],
        "¿Qué cosa de la creación te hizo pensar en la sabiduría de Dios mientras estudiabas matemática este año?"))

IMAGENES = {
    1: ("Milky Way Arch.jpg", "La Vía Láctea", "La <strong>Vía Láctea</strong>, nuestra galaxia: tiene miles de millones de estrellas. «Él cuenta el número de las estrellas» (Salmo 147:4)."),
    2: ("Colosseum in Rome, Italy - April 2007.jpg", "El Coliseo de Roma", "El <strong>Coliseo</strong> de Roma. Sobre sus puertas todavía se ven números romanos."),
    11: ("Drawing-a-circle-with-the-compasses.jpg", "Un compás", "El <strong>compás</strong>: sirve para trazar circunferencias, copiar medidas y construir la mediatriz."),
    12: ("Protractor katomierz.jpg", "Un transportador", "El <strong>transportador</strong>: mide los ángulos en grados. Los ángulos de todo triángulo suman 180°."),
    17: ("Pizza-3007395.jpg", "Una pizza", "Una pizza cortada en porciones iguales: cada porción es una <strong>fracción</strong> del entero."),
    21: ("Moneda 10 centavos - Peso Moneda Nacional - 1949 - Argentina.png", "Moneda argentina de 10 centavos", "Una antigua moneda argentina de <strong>10 centavos</strong>: 10 centavos son $0,10, un décimo de peso."),
    27: ("2023 Elektroniczna waga kuchenna.jpg", "Una balanza de cocina", "Una <strong>balanza</strong> de cocina, para pesar en gramos y kilogramos."),
    30: ("Platonic solids.jpg", "Cuerpos geométricos", "Algunos <strong>poliedros</strong>: cuerpos con todas sus caras planas."),
    32: ("Sunflower head 2011 G1.jpg", "La cabeza de un girasol", "Las semillas del <strong>girasol</strong> forman espirales que siguen un orden matemático asombroso."),
}
SEMANAS = S
for _n, _img in IMAGENES.items():
    S[_n]["imagen"] = _img


def _rep(cap, p1, p2):
    return f"📒 <strong>Carpeta de Polimanual:</strong> si no lo hiciste, resolvé «Repasando, ando…» del capítulo {cap} (págs. {p1} y {p2}) como parte de la evaluación."


EVALUACIONES = {
    4: dict(tipo="mensual", n=1, titulo="Evaluación mensual 1", semanas=(1, 4),
        consignas=["<strong>Números grandes:</strong> escribí en letras 4.508.020 y en cifras «doce millones trescientos mil cinco».",
                   "<strong>Valor posicional:</strong> ¿cuánto vale el 3 en 2.305.000? Descomponé ese número como suma de multiplicaciones por 10, 100, 1.000…",
                   "<strong>Otros sistemas:</strong> escribí en romanos 29 y 1816. ¿Por qué el sistema egipcio no necesitaba el cero?",
                   "<strong>Problema:</strong> una familia guarda 1.250 frascos de dulce en cajas de 24. ¿Cuántas cajas llena? ¿Cuántos frascos sobran? Controlá con D = d × c + r.",
                   "<strong>Combinaciones:</strong> ¿cuántos desayunos distintos se arman con 4 bebidas y 3 tipos de pan?",
                   _rep(1, 11, 12),
                   "<strong>Mirada bíblica:</strong> ¿qué le faltó tener en cuenta a Felipe cuando calculó el pan para la multitud?"],
        claves=["Cuatro millones quinientos ocho mil veinte · 12.300.005.", "300.000 · 2 × 1.000.000 + 3 × 100.000 + 5 × 1.000.",
                "XXIX · MDCCCXVI · porque no era posicional: cada símbolo valía siempre lo mismo y se sumaban.",
                "52 cajas y sobran 2 frascos: 24 × 52 + 2 = 1.250.", "4 × 3 = 12 desayunos.", "Se corrige con el capítulo 1 del libro de Polimanual.",
                "El poder de Jesús, que con poco puede alimentar a muchos."]),
    8: dict(tipo="mensual", n=2, titulo="Evaluación mensual 2", semanas=(5, 8),
        consignas=["<strong>Múltiplos y divisores:</strong> escribí cinco múltiplos de 9 y todos los divisores de 24.",
                   "<strong>Divisibilidad:</strong> sin hacer la cuenta, decí si 3.420 es divisible por 2, 3, 5, 9 y 10. Explicá.",
                   "<strong>Primos:</strong> ¿cuáles son primos? 17, 21, 29, 33, 41.",
                   "<strong>DCM y MCM:</strong> un colectivo pasa cada 15 minutos y otro cada 20. Si salieron juntos a las 8, ¿a qué hora vuelven a coincidir?",
                   "<strong>Propiedades:</strong> calculá con la distributiva 7 × 36 y escribí un ejemplo de la propiedad asociativa.",
                   "📒 <strong>Carpeta de Polimanual:</strong> si no lo hiciste, resolvé «Repasando, ando…» del capítulo 2 (págs. 17 y 18).",
                   "<strong>Mirada bíblica:</strong> ¿qué quiso enseñar Jesús con «setenta veces siete»?"],
        claves=["Por ejemplo: 9, 18, 27, 36, 45 · 1, 2, 3, 4, 6, 8, 12, 24.",
                "Por 2 sí (termina en 0, par) · por 3 sí (3+4+2+0 = 9) · por 5 sí · por 9 sí (suma 9) · por 10 sí (termina en 0).",
                "17, 29 y 41 · 21 = 3 × 7 y 33 = 3 × 11 son compuestos.", "MCM(15, 20) = 60 → a las 9.", "7 × 30 + 7 × 6 = 210 + 42 = 252 · por ejemplo (2 × 5) × 8 = 2 × (5 × 8).",
                "Se corrige con el capítulo 2 del libro de Polimanual.", "Que hay que perdonar siempre, sin llevar la cuenta."]),
    12: dict(tipo="trimestral", n=3, titulo="Integradora del 1.er trimestre", semanas=(1, 12),
        consignas=["<strong>Números:</strong> ordená de mayor a menor 3.050.000 · 3.500.000 · 3.005.000 · 305.000 y escribí en letras el mayor.",
                   "<strong>Operaciones combinadas:</strong> resolvé 120 − 8 × 7 + 45 ÷ 9 y (120 − 8) × 7.",
                   "<strong>Problema de varios pasos:</strong> la familia compra 3 kg de yerba a $4.200 el kilo y 6 paquetes de galletitas a $1.350. Paga con $25.000. ¿Cuánto le dan de vuelto? Escribilo en un solo cálculo.",
                   "<strong>Divisibilidad:</strong> hay 48 manzanas y 36 naranjas para armar bolsas iguales, con la misma cantidad de cada fruta y sin que sobre nada. ¿Cuántas bolsas como máximo?",
                   "<strong>Geometría:</strong> dibujá dos rectas paralelas y una perpendicular a ellas. Medí y clasificá un ángulo de 125°.",
                   "<strong>Triángulos:</strong> ¿se puede construir un triángulo de 3, 4 y 8 cm? Un triángulo tiene ángulos de 90° y 35°: ¿cuánto mide el tercero y cómo se clasifica?",
                   "<strong>Cuadro comparativo:</strong> múltiplo, divisor y número primo: definición y ejemplo.",
                   "<strong>Mirada bíblica:</strong> elegí uno de los pasajes del trimestre y explicá qué nos enseña sobre Dios."],
        claves=["3.500.000 > 3.050.000 > 3.005.000 > 305.000 · tres millones quinientos mil.", "120 − 56 + 5 = 69 · 112 × 7 = 784.",
                "25.000 − (3 × 4.200 + 6 × 1.350) = 25.000 − 20.700 = $4.300.", "DCM(48, 36) = 12 bolsas, con 4 manzanas y 3 naranjas cada una.",
                "Se valora el uso de la escuadra y el transportador · 125° es obtuso.", "No, porque 3 + 4 = 7 es menor que 8 · 55°; es rectángulo (y escaleno si los lados son distintos).",
                "Múltiplo: resultado de multiplicar el número · divisor: lo divide con resto 0 · primo: solo tiene dos divisores.", "Respuesta personal fundamentada en el pasaje."]),
    16: dict(tipo="mensual", n=4, titulo="Evaluación mensual 4", semanas=(13, 16),
        consignas=["<strong>Mediatriz:</strong> dibujá un segmento de 7 cm y trazá su mediatriz con compás. Explicá los pasos.",
                   "<strong>Construcción:</strong> construí un triángulo de lados 6 cm, 4 cm y 5 cm.",
                   "<strong>Clasificación:</strong> armá un cuadro sinóptico con los cuadriláteros: paralelogramos, trapecios y trapezoides.",
                   "<strong>Propiedades:</strong> escribí dos propiedades del rectángulo y dos del rombo.",
                   "<strong>Ángulos:</strong> un cuadrilátero tiene ángulos de 80°, 100° y 75°. ¿Cuánto mide el cuarto?",
                   "📒 <strong>Carpeta de Polimanual:</strong> si no lo hiciste, resolvé «Repasando, ando…» del capítulo 5 (págs. 35 y 36).",
                   "<strong>Mirada bíblica:</strong> ¿qué significa que Jesús es la piedra angular?"],
        claves=["Arcos con igual abertura desde cada extremo; se unen los dos puntos de corte.", "Se valora la precisión con regla y compás.",
                "Paralelogramos (cuadrado, rectángulo, rombo, romboide) · trapecios · trapezoides.",
                "Rectángulo: 4 ángulos rectos, diagonales iguales · rombo: 4 lados iguales, diagonales perpendiculares.", "360° − 255° = 105°.",
                "Se corrige con el capítulo 5 del libro de Polimanual.", "Que Él es el fundamento que da firmeza y forma a nuestra vida."]),
    20: dict(tipo="mensual", n=5, titulo="Evaluación mensual 5", semanas=(17, 20),
        consignas=["<strong>Repartos:</strong> se reparten 11 alfajores entre 4 hermanos en partes iguales. ¿Cuánto le toca a cada uno? Escribilo como fracción y como número mixto.",
                   "<strong>Equivalentes:</strong> escribí dos fracciones equivalentes a 3/5 y simplificá 18/24.",
                   "<strong>Comparar:</strong> ordená de menor a mayor 2/3, 3/4, 1/2 y 5/12.",
                   "<strong>Operaciones:</strong> calculá 2/5 + 1/5, 3/4 − 1/2 y 1/3 + 1/6.",
                   "<strong>Fracción de un número:</strong> en una huerta hay 60 plantas; 2/3 son tomates. ¿Cuántas plantas de tomate hay?",
                   "<strong>Mirada bíblica:</strong> ¿por qué Jesús dijo que la viuda dio más que todos?"],
        claves=["11/4 = 2 3/4.", "Por ejemplo 6/10 y 9/15 · 18/24 = 3/4.", "5/12 < 1/2 < 2/3 < 3/4 (6/12 < 8/12 < 9/12).",
                "3/5 · 1/4 · 1/2 (2/6 + 1/6 = 3/6).", "60 ÷ 3 × 2 = 40 plantas.", "Porque dio todo lo que tenía; Dios mira el corazón."]),
    24: dict(tipo="trimestral", n=6, titulo="Integradora del 2.º trimestre", semanas=(13, 24),
        consignas=["<strong>Geometría:</strong> construí un rombo con diagonales de 8 cm y 6 cm. ¿Cómo se cortan las diagonales?",
                   "<strong>Fracciones:</strong> en una familia, 1/4 del sueldo se usa en comida y 1/3 en el alquiler. ¿Qué parte se usa en total? ¿Qué parte queda?",
                   "<strong>Decimales:</strong> escribí como decimal 3/4, 7/10 y 15/100. Ordenalos de menor a mayor.",
                   "<strong>Operaciones con decimales:</strong> compraste 2,5 kg de papas a $1.200 el kilo y una lechuga de $850,50. ¿Cuánto gastaste? ¿Cuánto te dan de vuelto de $5.000?",
                   "<strong>× y ÷ por la unidad seguida de ceros:</strong> 3,45 × 100 · 72,5 ÷ 10 · 0,8 × 1.000.",
                   "<strong>Proporcionalidad:</strong> completá la tabla: 2 frascos → 500 g; 4 frascos → ?; 7 frascos → ?; ? frascos → 2.500 g. ¿Cuál es la constante?",
                   "<strong>Cuadro comparativo:</strong> fracciones y decimales: cómo se escriben, cómo se comparan y un ejemplo de uso en casa.",
                   "<strong>Mirada bíblica:</strong> ¿qué enseña la parábola de los talentos sobre administrar lo que Dios nos da?"],
        claves=["Se cortan en su punto medio y son perpendiculares.", "1/4 + 1/3 = 7/12 · quedan 5/12.", "0,75 · 0,7 · 0,15 → 0,15 < 0,7 < 0,75.",
                "2,5 × 1.200 = 3.000; 3.000 + 850,50 = $3.850,50 · vuelto $1.149,50.", "345 · 7,25 · 800.",
                "1.000 g · 1.750 g · 10 frascos · constante 250 g por frasco.", "Se valora la claridad de los ejemplos.",
                "Que debemos usar con fidelidad y hacer rendir los dones que Dios nos confía."]),
    28: dict(tipo="mensual", n=7, titulo="Evaluación mensual 7", semanas=(25, 28),
        consignas=["<strong>¿Proporcional?</strong> Decí si es proporcional y por qué: a) kilos de pan y precio; b) edad y altura de una persona.",
                   "<strong>Escala:</strong> en un plano 1 : 100 la cocina mide 3,5 cm × 4 cm. ¿Cuánto mide en la realidad?",
                   "<strong>Medidas:</strong> expresá 4,2 km en metros, 350 g en kilos y 2,5 l en mililitros.",
                   "<strong>Tiempo:</strong> el viaje a la casa de los abuelos dura 2 h 45 min. Si salen a las 9:30, ¿a qué hora llegan? ¿Cuántos minutos son?",
                   "<strong>Perímetro y área:</strong> una huerta rectangular mide 6 m × 4 m. ¿Cuánto alambre se necesita para cercarla? ¿Cuál es su área?",
                   "<strong>Mirada bíblica:</strong> ¿qué nos enseña Efesios 5:16 sobre el tiempo?"],
        claves=["a) Sí, el precio por kilo es constante · b) No: no crece siempre en la misma proporción.", "3,5 m × 4 m.", "4.200 m · 0,35 kg · 2.500 ml.",
                "A las 12:15 · 165 minutos.", "Perímetro 20 m · área 24 m².", "A aprovechar bien el tiempo, con sabiduría."]),
    32: dict(tipo="anual", n=8, titulo="Integradora anual", semanas=(1, 32),
        consignas=["<strong>Números y operaciones:</strong> escribí en cifras «siete millones ochenta mil quinientos» y resolvé 2.400 ÷ 16 + 35 × 4.",
                   "<strong>Múltiplos y divisores:</strong> calculá el MCM y el DCM de 8 y 12 e inventá un problema para cada uno.",
                   "<strong>Geometría:</strong> dibujá un triángulo isósceles obtusángulo y un trapecio. Escribí cuánto suman los ángulos interiores de cada uno.",
                   "<strong>Fracciones y decimales:</strong> calculá 3/4 de 360 · 2/3 + 1/4 · 4,75 + 2,6 · 1,25 × 8.",
                   "<strong>Proporcionalidad:</strong> si 5 kg de harina cuestan $6.500, ¿cuánto cuestan 8 kg? ¿Y 1,5 kg?",
                   "<strong>Medidas:</strong> una pieza rectangular de 4,5 m × 3 m se cubre con cerámicas. ¿Cuántos m² hacen falta? ¿Cuánto zócalo, en metros, va alrededor?",
                   "<strong>Cuerpos:</strong> ¿cuántas caras, aristas y vértices tiene una pirámide de base cuadrada? Dibujá su desarrollo plano.",
                   "<strong>Datos:</strong> en una encuesta a 20 personas, 8 eligieron fútbol, 5 vóley, 4 natación y 3 básquet. Armá un gráfico de barras y decí qué fracción eligió fútbol.",
                   "📒 <strong>Carpeta de Polimanual:</strong> si no lo hiciste, resolvé el repaso final (págs. 71 y 72) como parte de la evaluación.",
                   "<strong>Mirada bíblica:</strong> elegí un versículo de este año que relacione la matemática con Dios y explicá por qué te gustó."],
        claves=["7.080.500 · 150 + 140 = 290.", "MCM 24 · DCM 4 · problemas personales (coincidir / repartir).", "Triángulo: 180° · trapecio: 360°.",
                "270 · 11/12 · 7,35 · 10.", "Constante 1.300 por kg → $10.400 · $1.950.", "13,5 m² · 15 m de zócalo.",
                "5 caras, 8 aristas, 5 vértices · un cuadrado con cuatro triángulos.", "Se valora el título y los ejes del gráfico · 8/20 = 2/5.",
                "Se corrige con el repaso final de la carpeta de Polimanual.", "Respuesta personal fundamentada en el versículo."]),
}
