"""Configuración de 4.º grado para generar.py.

Libros principales: Polimanual Miniaturas 4 (edición nacional, 2025): libro de estudio y carpeta de actividades de
Lengua, Matemática, Ciencias Sociales y Ciencias Naturales (en todos, página del PDF = impresa + 2).
Complementos: Yo amo aprender 4 (PDF = impresa + 3) y Yo amo enseñar 4 (guía para el adulto).
Inglés: English is fun 1 · Student's booklet (Ministerio de Educación del Chubut, 2026; PDF = impresa + 2), que no se aloja
porque su reproducción está prohibida: se enlaza la URL oficial. Y Leer y escuchar en Inglés 4.º (Ciudad de Buenos Aires;
PDF = impresa + 3), que ya está en bibliografia/primaria/quinto/.
"""

GRADO = "4.º grado"
CARPETA = "primaria/cuarto"  # carpeta del grado dentro del sitio
PAGINA = "index.html"
BIB = "bibliografia/primaria/cuarto/"
DECO = "🚀📒🧭"
FUENTES = "Contenidos elaborados a partir del Diseño Curricular de 4.º grado (CABA) + Yo amo aprender 4 + el Polimanual Miniaturas 4"  # línea de la portada de cada materia

EF_URL = "https://chubut.edu.ar/wp-content/uploads/2026/02/4th_grade_students_booklet_2nd_edition.pdf"

# libros citables: clave → (archivo, nombre corto, desfase de página del PDF)
LIBROS = {
    "PL": ("Polimanual_Lengua_4.pdf", "Polimanual 4 · Prácticas del Lenguaje", 2),
    "CL": ("Polimanual_Lengua_4_carpeta.pdf", "Polimanual 4 · Carpeta de Lengua", 2),
    "PM": ("Polimanual_Matematica_4.pdf", "Polimanual 4 · Matemática", 2),
    "CM": ("Polimanual_Matematica_4_carpeta.pdf", "Polimanual 4 · Carpeta de Matemática", 2),
    "PS": ("Polimanual_Sociales_4.pdf", "Polimanual 4 · Ciencias Sociales", 2),
    "CS": ("Polimanual_Sociales_4_carpeta.pdf", "Polimanual 4 · Carpeta de Ciencias Sociales", 2),
    "PN": ("Polimanual_Naturales_4.pdf", "Polimanual 4 · Ciencias Naturales", 2),
    "CN": ("Polimanual_Naturales_4_carpeta.pdf", "Polimanual 4 · Carpeta de Ciencias Naturales", 2),
    "YA": ("Yo_amo_aprender_4.pdf", "Yo amo aprender 4", 3),
    "EF": (EF_URL, "English is fun 1 · Student's booklet (Chubut)", 2),
    "LE": ("../quinto/Ingles_Leer_y_escuchar_4.pdf", "Leer y escuchar en Inglés 4.º (cuadernillo)", 3),
}
# Cada materia (salvo Inglés) arma sus descargas con descargas_area(): su libro y su carpeta de Polimanual, más los comunes.
COMUNES = [
    ("Yo_amo_aprender_4.pdf", "Libro", "Yo amo aprender 4 (Ministerio de Educación de la Ciudad)", "Complemento de las cuatro áreas"),
    ("Yo_amo_ensenar_4.pdf", "Guía", "Yo amo enseñar 4", "Orientaciones para el adulto que acompaña"),
    ("Diseno_curricular_4.pdf", "Diseño", "Diseño Curricular · Nivel Primario · 4.º grado", "Ministerio de Educación de la Ciudad"),
    ("../comun/NAP_segundo_ciclo.pdf", "NAP", "Núcleos de Aprendizajes Prioritarios · Segundo ciclo", "Ministerio de Educación de la Nación"),
]
POLI = {
    "lengua": ("Lengua", "Prácticas del Lenguaje"), "matematica": ("Matematica", "Matemática"),
    "sociales": ("Sociales", "Ciencias Sociales"), "naturales": ("Naturales", "Ciencias Naturales"),
}


def descargas_area(clave):
    arch, nombre = POLI[clave]
    return [(f"Polimanual_{arch}_4.pdf", "Libro", f"Polimanual Miniaturas 4 · {nombre} · Libro de estudio", "Libro principal de la materia"),
            (f"Polimanual_{arch}_4_carpeta.pdf", "Carpeta", f"Polimanual Miniaturas 4 · {nombre} · Carpeta de actividades", "Actividades y evaluaciones")] + COMUNES


DESCARGAS = COMUNES
NOTAS_DEF = """<li><strong>Polimanual Miniaturas 4</strong> · Estación Mandioca, edición nacional, 2025. Libros principales de Lengua, Matemática,
Ciencias Sociales y Ciencias Naturales: un <strong>libro de estudio</strong> y una <strong>carpeta de actividades</strong> por materia. Las actividades
de cada semana y parte de cada evaluación se resuelven en la carpeta. Se citan las páginas impresas; el enlace abre el PDF en esa página.</li>
<li><strong>Yo amo aprender 4</strong> · Ministerio de Educación de la Ciudad de Buenos Aires, 2026. Complemento de distribución gratuita,
alineado con el Diseño Curricular.</li>
<li><strong>Yo amo enseñar 4</strong> · Ministerio de Educación de la Ciudad de Buenos Aires, 2026. Orientaciones para quien enseña.</li>
<li><strong>Diseño Curricular · Nivel Primario · 4.º grado</strong> · Ministerio de Educación de la Ciudad de Buenos Aires. Es la guía principal
de los temas de esta planificación, junto con los NAP.</li>
<li><strong>NAP</strong> · Núcleos de Aprendizajes Prioritarios, segundo ciclo, Ministerio de Educación de la Nación.</li>
<li><strong>Biblia</strong> · Las citas siguen la versión Reina-Valera 1960.</li>
<li><strong>Videos</strong> · Son públicos en YouTube (Happy Learning, Smile and Learn, Paka Paka, Canal Encuentro y otros canales educativos).
<strong>Conviene que un adulto los mire antes.</strong></li>
<li><strong>Imágenes</strong> · Vienen de Wikimedia Commons, un archivo de imágenes libres. Si alguna no carga, el recuadro ofrece
buscarla en Google Imágenes.</li>
"""

MATERIAS = [
    dict(nombre="Lengua", icono="📚", archivo="lengua.html", color="#ff6b6b", suave="#ffe3e3",
         desc="Cuento de autor, leyenda, noticia, historieta, textos expositivos, teatro, poesía y cartas, con un circuito anual de lectura: Narnia y misioneros."),
    dict(nombre="Matemática", icono="🔢", archivo="matematica.html", color="#4dabf7", suave="#e7f5ff",
         desc="Números hasta el millón, las cuatro operaciones, fracciones, decimales, proporcionalidad, circunferencias, ángulos, figuras, cuerpos y medidas."),
    dict(nombre="Ciencias Sociales", icono="🌎", archivo="sociales.html", color="#9775fa", suave="#f3f0ff",
         desc="La Argentina y sus provincias, sus ambientes rurales y urbanos, los pueblos originarios, la conquista de América y la vida en la colonia."),
    dict(nombre="Ciencias Naturales", icono="🔬", archivo="naturales.html", color="#40c057", suave="#ebfbee",
         desc="Los seres vivos y su desarrollo, los ambientes, el esqueleto y los músculos, el Sol en el cielo, los materiales, la electricidad, los imanes y la Tierra."),
    dict(nombre="Inglés", icono="💬", archivo="ingles.html", color="#ff922b", suave="#fff4e6",
         desc="Saludos, el tiempo, los números, los colores, la comida, los animales, la familia, la casa, la rutina, recetas y hábitos saludables."),
]
