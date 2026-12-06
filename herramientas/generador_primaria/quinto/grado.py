"""Configuración de 5.º grado para generar.py.

Libros principales: Polimanual Miniaturas 5 (Estación Mandioca, edición nacional, 2025): libro de estudio y carpeta de
actividades de Lengua, Matemática, Ciencias Sociales y Ciencias Naturales. Desfases (página del PDF = impresa + n):
Lengua libro 0 · todos los demás + 2.
Complementos: Yo amo aprender 5 (PDF = impresa + 3) y Yo amo enseñar 5 (guía para el adulto).
Inglés: material propio (IT manual teórico e IA cuadernillo, PDF = lección + 1), armado con libros_ingles.py.
"""

GRADO = "5.º grado"
CARPETA = "primaria/quinto"  # carpeta del grado dentro del sitio
PAGINA = "index.html"
BIB = "bibliografia/primaria/quinto/"
DECO = "🎒✏️⭐"
FUENTES = "Contenidos elaborados a partir del Diseño Curricular de 5.º grado (CABA) + Yo amo aprender 5 + el Polimanual Miniaturas 5"  # línea de la portada de cada materia

# libros citables: clave → (archivo, nombre corto, desfase de página del PDF)
LIBROS = {
    "PL": ("Polimanual_Lengua_5.pdf", "Polimanual 5 · Prácticas del Lenguaje", 0),
    "CL": ("Polimanual_Lengua_5_carpeta.pdf", "Polimanual 5 · Carpeta de Lengua", 2),
    "PM": ("Polimanual_Matematica_5.pdf", "Polimanual 5 · Matemática", 2),
    "CM": ("Polimanual_Matematica_5_carpeta.pdf", "Polimanual 5 · Carpeta de Matemática", 2),
    "PS": ("Polimanual_Sociales_5.pdf", "Polimanual 5 · Ciencias Sociales", 2),
    "CS": ("Polimanual_Sociales_5_carpeta.pdf", "Polimanual 5 · Carpeta de Ciencias Sociales", 2),
    "PN": ("Polimanual_Naturales_5.pdf", "Polimanual 5 · Ciencias Naturales", 2),
    "CN": ("Polimanual_Naturales_5_carpeta.pdf", "Polimanual 5 · Carpeta de Ciencias Naturales", 2),
    "YA": ("Yo_amo_aprender_5.pdf", "Yo amo aprender 5", 3),
    "IT": ("Ingles_5_manual_teorico.pdf", "Inglés 5 · Manual teórico", 1),
    "IA": ("Ingles_5_cuadernillo.pdf", "Inglés 5 · Cuadernillo de actividades", 1),
}
# Cada materia (salvo Inglés) arma sus descargas con descargas_area(): su libro y su carpeta de Polimanual, más los comunes.
COMUNES = [
    ("Yo_amo_aprender_5.pdf", "Libro", "Yo amo aprender 5 (Ministerio de Educación de la Ciudad)", "Complemento de las cuatro áreas"),
    ("Yo_amo_ensenar_5.pdf", "Guía", "Yo amo enseñar 5", "Orientaciones para el adulto que acompaña"),
    ("Diseno_curricular_5.pdf", "Diseño", "Diseño Curricular · Nivel Primario · 5.º grado", "Ministerio de Educación de la Ciudad"),
    ("../comun/NAP_segundo_ciclo.pdf", "NAP", "Núcleos de Aprendizajes Prioritarios · Segundo ciclo", "Ministerio de Educación de la Nación"),
]
POLI = {
    "lengua": ("Lengua", "Prácticas del Lenguaje"), "matematica": ("Matematica", "Matemática"),
    "sociales": ("Sociales", "Ciencias Sociales"), "naturales": ("Naturales", "Ciencias Naturales"),
}


def descargas_area(clave):
    arch, nombre = POLI[clave]
    return [(f"Polimanual_{arch}_5.pdf", "Libro", f"Polimanual Miniaturas 5 · {nombre} · Libro de estudio", "Libro principal de la materia"),
            (f"Polimanual_{arch}_5_carpeta.pdf", "Carpeta", f"Polimanual Miniaturas 5 · {nombre} · Carpeta de actividades", "Actividades y evaluaciones")] + COMUNES


DESCARGAS = COMUNES
NOTAS_DEF = """<li><strong>Polimanual Miniaturas 5</strong> · Estación Mandioca, edición nacional, 2025. Libros principales de Lengua, Matemática,
Ciencias Sociales y Ciencias Naturales: un <strong>libro de estudio</strong> y una <strong>carpeta de actividades</strong> por materia. Las actividades
de cada semana y parte de cada evaluación se resuelven en la carpeta. Se citan las páginas impresas; el enlace abre el PDF en esa página.</li>
<li><strong>Yo amo aprender 5</strong> · Ministerio de Educación de la Ciudad de Buenos Aires, 2026. Complemento de distribución gratuita,
alineado con el Diseño Curricular.</li>
<li><strong>Yo amo enseñar 5</strong> · Ministerio de Educación de la Ciudad de Buenos Aires, 2026. Orientaciones para quien enseña.</li>
<li><strong>Diseño Curricular · Nivel Primario · 5.º grado</strong> · Ministerio de Educación de la Ciudad de Buenos Aires. Es la guía principal
de los temas de esta planificación, junto con los NAP.</li>
<li><strong>NAP</strong> · Núcleos de Aprendizajes Prioritarios, segundo ciclo, Ministerio de Educación de la Nación.</li>
<li><strong>Biblia</strong> · Las citas siguen la versión Reina-Valera 1960.</li>
<li><strong>Videos</strong> · Son públicos en YouTube (Pakapaka, Canal Encuentro, Happy Learning, Smile and Learn y otros canales educativos).
<strong>Conviene que un adulto los mire antes.</strong></li>
<li><strong>Imágenes</strong> · Vienen de Wikimedia Commons, un archivo de imágenes libres. Si alguna no carga, el recuadro ofrece
buscarla en Google Imágenes.</li>
"""

MATERIAS = [
    dict(nombre="Lengua", icono="📚", archivo="lengua.html", color="#ff6b6b", suave="#ffe3e3",
         desc="Cuentos realistas, fantásticos y con enseñanza, entrevistas, reseñas, teatro, poesía y biografías, con un circuito anual de lectura: Narnia y misioneros."),
    dict(nombre="Matemática", icono="🔢", archivo="matematica.html", color="#4dabf7", suave="#e7f5ff",
         desc="Números grandes, operaciones y propiedades, múltiplos y divisores, fracciones y decimales, proporcionalidad, ángulos, triángulos, cuadriláteros, cuerpos, medidas y estadística."),
    dict(nombre="Ciencias Sociales", icono="🌎", archivo="sociales.html", color="#9775fa", suave="#f3f0ff",
         desc="El territorio y la organización política de la Argentina, sus ambientes, recursos, campos y ciudades, y la historia desde el Virreinato hasta la época de Rosas."),
    dict(nombre="Ciencias Naturales", icono="🔬", archivo="naturales.html", color="#40c057", suave="#ebfbee",
         desc="La nutrición y los alimentos, los ambientes acuáticos, la hidrósfera, las mezclas, la Luna, la luz, el sonido y las fuerzas."),
    dict(nombre="Inglés", icono="💬", archivo="ingles.html", color="#ff922b", suave="#fff4e6",
         desc="Un año para leer, escuchar, hablar y escribir en inglés, con las explicaciones en castellano para la familia."),
]
