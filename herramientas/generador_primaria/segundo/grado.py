"""Configuración de 2.º grado para generar.py.

Libros principales: Yo amo aprender 2 (Lengua, Matemática y Conocimiento del Mundo; PDF = impresa + 3).
Complementos: Súper Árbol verde limón 2 (Kapelusz; PDF = impresa + 2; no tiene Matemática) y su fichero
(se cita por número de ficha, dos fichas por página: PDF = base + (ficha + 1) // 2).
Para la familia: Iniciando la vida cristiana (Cuaderno N.º 1; PDF = impresa − 2).
Inglés: material oficial y gratuito de Colombia Aprende (Ministerio de Educación Nacional de Colombia y British Council),
que no se aloja en el sitio: Bunny Bonita (guía con las lecciones explicadas en español) y Animales locos (actividades).
"""

GRADO = "2.º grado"
CARPETA = "primaria/segundo"  # carpeta del grado dentro del sitio
PAGINA = "index.html"
BIB = "bibliografia/primaria/segundo/"
DECO = "🐣🖍️🌈"
FUENTES = "Contenidos elaborados a partir del Diseño Curricular de 2.º grado (CABA) + Yo amo aprender 2 + el manual Súper Árbol verde limón 🍋 2"  # línea de la portada de cada materia
CUADERNO = "cuaderno"

CA = "https://eco.colombiaaprende.edu.co/"
BB_GUIA = CA + "wp-content/uploads/2021/06/Bunny-Bonita_Guia_docente_Editado-con-logo-2021.pdf"
BB_POSTERS = CA + "wp-content/uploads/2021/04/BUNNY-BONITA_POSTERS.pdf"
ABC_ANIMALES = CA + "download/403/abc/4915/animales-locos-my-abc-english-kit.pdf"
ABC_FLASH = CA + "download/403/abc/4914/flashcards-my-abc-english-kit.pdf"
ABC_GUIA = CA + "download/403/abc/4913/guia-metodologica-my-abc-english-kit.pdf"

# libros citables: clave → (archivo, nombre corto, desfase de página del PDF[, modo])
LIBROS = {
    "YL": ("Yo_amo_aprender_2_Lengua.pdf", "Yo amo aprender 2 · Lengua", 3),
    "YM": ("Yo_amo_aprender_2_Matematica.pdf", "Yo amo aprender 2 · Matemática", 3),
    "YC": ("Yo_amo_aprender_2_Conocimiento.pdf", "Yo amo aprender 2 · Conocimiento del Mundo", 3),
    "SA": ("Super_arbol_2.pdf", "Súper Árbol verde limón 2", 2),
    "FL": ("Super_arbol_2_fichero.pdf", "Fichero Súper Árbol 2 · Lengua", 34, "fichas"),
    "FM": ("Super_arbol_2_fichero.pdf", "Fichero Súper Árbol 2 · Matemática", 74, "fichas"),
    "FN": ("Super_arbol_2_fichero.pdf", "Fichero Súper Árbol 2 · Naturales", 114, "fichas"),
    "FS": ("Super_arbol_2_fichero.pdf", "Fichero Súper Árbol 2 · Sociales", 126, "fichas"),
    "IV": ("Iniciando_la_vida_cristiana.pdf", "Guía para la familia · Iniciando la vida cristiana", -2),
    "BB": (BB_GUIA, "Guía Bunny Bonita (lecciones en español)", 0, "pdf"),
    "BP": (BB_POSTERS, "Bunny Bonita · Posters", 0, "pdf"),
    "AL": (ABC_ANIMALES, "Animales locos · My ABC English Kit (actividades)", 0, "pdf"),
    "FK": (ABC_FLASH, "My ABC English Kit · Flashcards", 0, "pdf"),
}
DESCARGAS = [
    ("Yo_amo_aprender_2_Lengua.pdf", "Libro", "Yo amo aprender 2 · Lengua (Ministerio de Educación de la Ciudad)", "Libro principal de Lengua"),
    ("Yo_amo_aprender_2_Matematica.pdf", "Libro", "Yo amo aprender 2 · Matemática", "Libro principal de Matemática"),
    ("Yo_amo_aprender_2_Conocimiento.pdf", "Libro", "Yo amo aprender 2 · Conocimiento del Mundo", "Libro principal de Conocimiento del Mundo"),
    ("Super_arbol_2.pdf", "Libro", "Súper Árbol verde limón 2 (Kapelusz)", "Complemento de Lengua y Conocimiento del Mundo · 93 MB"),
    ("Super_arbol_2_fichero.pdf", "Fichero", "Fichero Súper Árbol verde limón 2", "Fichas de Lengua, Matemática, Naturales y Sociales"),
    ("Iniciando_la_vida_cristiana.pdf", "Guía", "Iniciando la vida cristiana · Cuaderno N.º 1", "Para la familia: el Evangelio, lección por lección"),
    ("Diseno_curricular_2.pdf", "Diseño", "Diseño Curricular · Nivel Primario · 2.º grado", "Ministerio de Educación de la Ciudad"),
    ("../comun/NAP_primer_ciclo.pdf", "NAP", "Núcleos de Aprendizajes Prioritarios · Primer ciclo", "Ministerio de Educación de la Nación"),
]
NOTAS_DEF = """<li><strong>Yo amo aprender 2</strong> · Ministerio de Educación de la Ciudad de Buenos Aires. Tres libros (Lengua, Matemática y
Conocimiento del Mundo) de distribución gratuita, alineados con el Diseño Curricular. Se citan las páginas del libro impreso; el enlace abre el PDF en esa página.</li>
<li><strong>Súper Árbol verde limón 2</strong> y su <strong>fichero</strong> · Kapelusz. Complementos de Lengua y Conocimiento del Mundo; del fichero se citan
los números de ficha.</li>
<li><strong>Iniciando la vida cristiana</strong> · Cuaderno N.º 1 (Puerta, Camino, Meta). Es una guía para los padres: explica el reino de Dios, el señorío
de Cristo, el arrepentimiento, el bautismo y el propósito eterno de Dios, para conversarlos con los chicos con palabras sencillas.</li>
<li><strong>Diseño Curricular · Nivel Primario · 2.º grado</strong> · Ministerio de Educación de la Ciudad de Buenos Aires.</li>
<li><strong>NAP</strong> · Núcleos de Aprendizajes Prioritarios, primer ciclo, Ministerio de Educación de la Nación (2.º año: Matemática, pág. 18 del PDF;
Lengua, pág. 26; Ciencias Sociales, pág. 34; Ciencias Naturales, pág. 38). Los temas de esta planificación siguen los NAP y el Diseño Curricular.</li>
<li><strong>Biblia</strong> · Las citas siguen la versión Reina-Valera 1960.</li>
<li><strong>Videos</strong> · Son públicos en YouTube (Paka Paka, Canal Encuentro, Happy Learning, Smile and Learn y otros canales educativos).
<strong>Conviene que un adulto los mire antes.</strong></li>
<li><strong>Imágenes</strong> · Vienen de Wikimedia Commons, un archivo de imágenes libres. Si alguna no carga, el recuadro ofrece
buscarla en Google Imágenes.</li>
"""

MATERIAS = [
    dict(nombre="Lengua", icono="📚", archivo="lengua.html", color="#ff6b6b", suave="#ffe3e3",
         desc="Adivinanzas, fábulas, trabalenguas, recetas, cartas, poesías y textos informativos; letra cursiva, sílabas y ortografía, con un circuito anual de lectura."),
    dict(nombre="Matemática", icono="🔢", archivo="matematica.html", color="#4dabf7", suave="#e7f5ff",
         desc="Números hasta el 1000, sumas y restas, el espacio y los planos, figuras y cuerpos, multiplicación, reparto y medidas."),
    dict(nombre="Conocimiento del Mundo", icono="🌎", archivo="conocimiento.html", color="#40c057", suave="#ebfbee",
         desc="Mi cuerpo y mi salud, Buenos Aires colonial y la luz, trabajos y servicios, las fechas patrias, la producción, los ambientes, animales, plantas y el cielo."),
    dict(nombre="Inglés", icono="💬", archivo="ingles.html", color="#ff922b", suave="#fff4e6",
         desc="Bunny Bonita: saludos, instrucciones, comida, cumpleaños, el cuerpo, la familia, sentimientos, animales y colores. Explicado en español para la familia."),
]
