"""Configuración de 5.º grado para generar.py."""

GRADO = "5.º grado"
CARPETA = "primaria/quinto"  # carpeta del grado dentro del sitio
PAGINA = "index.html"
BIB = "bibliografia/primaria/quinto/"
DECO = "🎒✏️⭐"
FUENTES = "Contenidos elaborados a partir del Diseño Curricular de 5.º grado (CABA) + Yo amo aprender 5 + Siempre Aprendo 5 y Triárea 5"  # línea de la portada de cada materia

# libros citables: clave → (archivo, nombre corto, desfase de página del PDF)
LIBROS = {
    "YA": ("Yo_amo_aprender_5.pdf", "Yo amo aprender 5", 3),
    "SA": ("Siempre_aprendo_5_Manual.pdf", "Siempre Aprendo 5 (Manual)", 2),
    "SC": ("Siempre_aprendo_5_Carpeta.pdf", "Siempre Aprendo 5 (Carpeta)", 2),
    "TR": ("Triarea_5.pdf", "Triárea 5", 0),
    "YE": ("Yo_amo_ensenar_5.pdf", "Yo amo enseñar 5", 0),
    "IL": ("../comun/Ingles_I_love_learning_6.pdf", "I Love Learning 6 (Student's Book)", 3),
    "LE": ("Ingles_Leer_y_escuchar_4.pdf", "Leer y escuchar en Inglés (cuadernillo)", 3),
}
DESCARGAS = [
    ("Yo_amo_aprender_5.pdf", "Libro", "Yo amo aprender 5 (Ministerio de Educación de la Ciudad)", "Libro principal de las cuatro áreas"),
    ("Yo_amo_ensenar_5.pdf", "Guía", "Yo amo enseñar 5", "Orientaciones para el adulto que acompaña"),
    ("Siempre_aprendo_5_Manual.pdf", "Libro", "Siempre Aprendo 5 · Manual (Edibá)", "Complemento"),
    ("Siempre_aprendo_5_Carpeta.pdf", "Carpeta", "Siempre Aprendo 5 · Carpeta de actividades (Edibá)", "Complemento"),
    ("Triarea_5.pdf", "Libro", "Triárea 5 (Kapelusz)", "Complemento"),
    ("Diseno_curricular_5.pdf", "Diseño", "Diseño Curricular · Nivel Primario · 5.º grado", "Ministerio de Educación de la Ciudad"),
    ("../comun/NAP_segundo_ciclo.pdf", "NAP", "Núcleos de Aprendizajes Prioritarios · Segundo ciclo", "Ministerio de Educación de la Nación"),
]
NOTAS_DEF = """<li><strong>Yo amo aprender 5</strong> · Ministerio de Educación de la Ciudad de Buenos Aires, 2026. Libro principal, de distribución
gratuita, alineado con el Diseño Curricular. Se citan las páginas del libro impreso; el enlace abre el PDF en esa página.</li>
<li><strong>Yo amo enseñar 5</strong> · Ministerio de Educación de la Ciudad de Buenos Aires, 2026. Orientaciones para quien enseña.</li>
<li><strong>Diseño Curricular · Nivel Primario · 5.º grado</strong> · Ministerio de Educación de la Ciudad de Buenos Aires.</li>
<li><strong>NAP</strong> · Núcleos de Aprendizajes Prioritarios, segundo ciclo, Ministerio de Educación de la Nación. Los temas de esta
planificación siguen los NAP de 5.º año y el Diseño Curricular.</li>
<li><strong>Siempre Aprendo 5</strong> (Edibá), Manual y Carpeta de actividades, y <strong>Triárea 5</strong> (Kapelusz) · Complementos.</li>
<li><strong>HM</strong> · <em>Historia mundial</em>, capítulos 1 a 4 (traducción de <em>History of the World in Christian Perspective</em>):
<a href="../../bibliografia/comun/HM_Cap1_El_comienzo.pdf" target="_blank" rel="noopener">HM 1</a>,
<a href="../../bibliografia/comun/HM_Cap2_De_Sumeria_a_Canaan.pdf" target="_blank" rel="noopener">HM 2</a>,
<a href="../../bibliografia/comun/HM_Cap3_Descenso_a_Egipto.pdf" target="_blank" rel="noopener">HM 3</a> y
<a href="../../bibliografia/comun/HM_Cap4_Israel_en_su_tierra.pdf" target="_blank" rel="noopener">HM 4</a>. Se citan por capítulo y página.</li>
<li><strong>Biblia</strong> · Las citas siguen la versión Reina-Valera 1960.</li>
<li><strong>Videos</strong> · Son públicos en YouTube (Paka Paka, Canal Encuentro, Happy Learning y otros canales educativos).
<strong>Conviene que un adulto los mire antes.</strong></li>
<li><strong>Imágenes</strong> · Vienen de Wikimedia Commons, un archivo de imágenes libres. Si alguna no carga, el recuadro ofrece
buscarla en Google Imágenes.</li>
"""
MATERIAS = [
    dict(nombre="Lengua", icono="📚", archivo="lengua.html", color="#ff6b6b", suave="#ffe3e3",
         desc="Leer, escribir y hablar mejor, con un circuito anual de lectura de novelas y biografías de misioneros."),
    dict(nombre="Matemática", icono="🔢", archivo="matematica.html", color="#4dabf7", suave="#e7f5ff",
         desc="El millón, las operaciones, las fracciones y decimales, los triángulos, la proporcionalidad y las medidas."),
    dict(nombre="Ciencias Sociales", icono="🌎", archivo="sociales.html", color="#9775fa", suave="#f3f0ff",
         desc="La Revolución de Mayo, la independencia, la organización nacional, los recursos naturales y el mapa de América."),
    dict(nombre="Ciencias Naturales", icono="🔬", archivo="naturales.html", color="#40c057", suave="#ebfbee",
         desc="Los ambientes acuáticos, el agua y las mezclas, la nutrición, la Luna, la luz y el sonido."),
    dict(nombre="Inglés", icono="💬", archivo="ingles.html", color="#ff922b", suave="#fff4e6",
         desc="Vocabulario, canciones, diálogos y lecturas para animarse a hablar en inglés."),
]
