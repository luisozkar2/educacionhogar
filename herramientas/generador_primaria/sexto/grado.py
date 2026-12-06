"""Configuración de 6.º grado para generar.py."""

GRADO = "6.º grado"
CARPETA = "primaria/sexto"  # carpeta del grado dentro del sitio
PAGINA = "index.html"
BIB = "bibliografia/primaria/sexto/"
DECO = "🎒🔭📐"
FUENTES = "Contenidos elaborados a partir del Diseño Curricular de 6.º grado (CABA) + Yo amo aprender 6 + el Polimanual Miniaturas 6"  # línea de la portada de cada materia

# libros citables: clave → (archivo, nombre corto, desfase de página del PDF)
LIBROS = {
    "PL": ("Polimanual_Lengua_6.pdf", "Polimanual 6 · Prácticas del Lenguaje", 0),
    "CL": ("Polimanual_Lengua_6_carpeta.pdf", "Polimanual 6 · Carpeta de Lengua", 2),
    "PM": ("Polimanual_Matematica_6.pdf", "Polimanual 6 · Matemática", 2),
    "CM": ("Polimanual_Matematica_6_carpeta.pdf", "Polimanual 6 · Carpeta de Matemática", 0),
    "PS": ("Polimanual_Sociales_6.pdf", "Polimanual 6 · Ciencias Sociales", 2),
    "CS": ("Polimanual_Sociales_6_carpeta.pdf", "Polimanual 6 · Carpeta de Ciencias Sociales", 2),
    "PN": ("Polimanual_Naturales_6.pdf", "Polimanual 6 · Ciencias Naturales", 2),
    "CN": ("Polimanual_Naturales_6_carpeta.pdf", "Polimanual 6 · Carpeta de Ciencias Naturales", 2),
    "YA": ("Yo_amo_aprender_6.pdf", "Yo amo aprender 6", 3),
    "YE": ("Yo_amo_ensenar_6.pdf", "Yo amo enseñar 6", 0),
    "IL": ("../comun/Ingles_I_love_learning_6.pdf", "I Love Learning 6 (Student's Book)", 3),
    "LE": ("Ingles_Leer_y_escuchar_7.pdf", "Leer y escuchar en Inglés (cuadernillo)", 3),
}
# Cada materia (salvo Inglés) arma sus descargas con descargas_area(): su libro y su carpeta de Polimanual, más los comunes.
COMUNES = [
    ("Yo_amo_aprender_6.pdf", "Libro", "Yo amo aprender 6 (Ministerio de Educación de la Ciudad)", "Complemento de las cuatro áreas"),
    ("Yo_amo_ensenar_6.pdf", "Guía", "Yo amo enseñar 6", "Orientaciones para el adulto que acompaña"),
    ("Diseno_curricular_6.pdf", "Diseño", "Diseño Curricular · Nivel Primario · 6.º grado", "Ministerio de Educación de la Ciudad"),
    ("../comun/NAP_segundo_ciclo.pdf", "NAP", "Núcleos de Aprendizajes Prioritarios · Segundo ciclo", "Ministerio de Educación de la Nación"),
]
POLI = {
    "lengua": ("Lengua", "Prácticas del Lenguaje"), "matematica": ("Matematica", "Matemática"),
    "sociales": ("Sociales", "Ciencias Sociales"), "naturales": ("Naturales", "Ciencias Naturales"),
}


def descargas_area(clave):
    arch, nombre = POLI[clave]
    return [(f"Polimanual_{arch}_6.pdf", "Libro", f"Polimanual Miniaturas 6 · {nombre} · Libro de estudio", "Libro principal de la materia"),
            (f"Polimanual_{arch}_6_carpeta.pdf", "Carpeta", f"Polimanual Miniaturas 6 · {nombre} · Carpeta de actividades", "Actividades y evaluaciones")] + COMUNES


DESCARGAS = [
    ("Yo_amo_aprender_6.pdf", "Libro", "Yo amo aprender 6 (Ministerio de Educación de la Ciudad)", "Complemento de las cuatro áreas"),
    ("Yo_amo_ensenar_6.pdf", "Guía", "Yo amo enseñar 6", "Orientaciones para el adulto que acompaña"),
    ("Diseno_curricular_6.pdf", "Diseño", "Diseño Curricular · Nivel Primario · 6.º grado", "Ministerio de Educación de la Ciudad"),
    ("../comun/NAP_segundo_ciclo.pdf", "NAP", "Núcleos de Aprendizajes Prioritarios · Segundo ciclo", "Ministerio de Educación de la Nación"),
]
NOTAS_DEF = """<li><strong>Polimanual Miniaturas 6</strong> · Edición nacional, 2025. Libros principales de Lengua, Matemática, Ciencias Sociales y
Ciencias Naturales: un <strong>libro de estudio</strong> y una <strong>carpeta de actividades</strong> por materia. Las actividades de cada semana
y parte de cada evaluación se resuelven en la carpeta. Se citan las páginas impresas; el enlace abre el PDF en esa página.</li>
<li><strong>Yo amo aprender 6</strong> · Ministerio de Educación de la Ciudad de Buenos Aires, 2026. Complemento de distribución gratuita,
alineado con el Diseño Curricular.</li>
<li><strong>Yo amo enseñar 6</strong> · Ministerio de Educación de la Ciudad de Buenos Aires, 2026. Orientaciones para quien enseña.</li>
<li><strong>Diseño Curricular · Nivel Primario · 6.º grado</strong> · Ministerio de Educación de la Ciudad de Buenos Aires.</li>
<li><strong>NAP</strong> · Núcleos de Aprendizajes Prioritarios, segundo ciclo, Ministerio de Educación de la Nación. Los temas de esta
planificación siguen los NAP de 6.º año y el Diseño Curricular.</li>
<li><strong>HM</strong> · <em>Historia mundial</em>, capítulos 1 a 4 (traducción de <em>History of the World in Christian Perspective</em>):
<a href="../../bibliografia/comun/HM_Cap1_El_comienzo.pdf" target="_blank" rel="noopener">HM 1</a>,
<a href="../../bibliografia/comun/HM_Cap2_De_Sumeria_a_Canaan.pdf" target="_blank" rel="noopener">HM 2</a>,
<a href="../../bibliografia/comun/HM_Cap3_Descenso_a_Egipto.pdf" target="_blank" rel="noopener">HM 3</a> y
<a href="../../bibliografia/comun/HM_Cap4_Israel_en_su_tierra.pdf" target="_blank" rel="noopener">HM 4</a>. Se citan por capítulo y página.</li>
<li><strong>Biblia</strong> · Las citas siguen la versión Reina-Valera 1960.</li>
<li><strong>Videos</strong> · Son públicos en YouTube (Canal Encuentro, Paka Paka, Happy Learning, Smile and Learn y otros canales educativos).
<strong>Conviene que un adulto los mire antes.</strong></li>
<li><strong>Imágenes</strong> · Vienen de Wikimedia Commons, un archivo de imágenes libres. Si alguna no carga, el recuadro ofrece
buscarla en Google Imágenes.</li>
"""

MATERIAS = [
    dict(nombre="Lengua", icono="📚", archivo="lengua.html", color="#ff6b6b", suave="#ffe3e3",
         desc="Ciencia ficción, Aladino, mitos, cuento policial, poesía, divulgación, novela de aventuras y opinión, con un circuito anual de lectura."),
    dict(nombre="Matemática", icono="🔢", archivo="matematica.html", color="#4dabf7", suave="#e7f5ff",
         desc="Números grandes, potencias, divisibilidad, fracciones y decimales, porcentajes, áreas, cuerpos y probabilidad."),
    dict(nombre="Ciencias Sociales", icono="🌎", archivo="sociales.html", color="#9775fa", suave="#f3f0ff",
         desc="La Argentina moderna de 1853 a 1930, un mundo en guerra, la población y los ambientes de América Latina."),
    dict(nombre="Ciencias Naturales", icono="🔬", archivo="naturales.html", color="#40c057", suave="#ebfbee",
         desc="El aire y la atmósfera, los ecosistemas, la célula, el sistema solar, la energía, el calor y la electricidad."),
    dict(nombre="Inglés", icono="💬", archivo="ingles.html", color="#ff922b", suave="#fff4e6",
         desc="Parques nacionales, tutoriales, culturas, biografías, el cuidado de la creación y un misterio de Sherlock Holmes."),
]
