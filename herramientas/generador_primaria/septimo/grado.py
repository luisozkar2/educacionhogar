"""Configuración de 7.º grado para generar.py."""

GRADO = "7.º grado"
CARPETA = "primaria/septimo"  # carpeta del grado dentro del sitio
PAGINA = "index.html"
BIB = "bibliografia/primaria/septimo/"
DECO = "🎓🧭📚"

WTG = "https://eco.colombiaaprende.edu.co/download/"
WTG_SB = WTG + "469/student-books/6272/way-to-go-2-students-book.pdf"
WTG_WB = WTG + "585/stu_works_books/6573/way-to-go-2-workbook.pdf"
WTG_TB = WTG + "584/teachers_workbook/6275/way-to-go-2-teachers-book.pdf"
WTG_AU = WTG + "584/teachers_workbook/6571/way-to-go-2-audios-2.mp3"

# libros citables: clave → (archivo, nombre corto, desfase de página del PDF)
LIBROS = {
    "YA": ("Yo_amo_aprender_7.pdf", "Yo amo aprender 7", 3),
    "RP": ("Ronda_de_palabras_7.pdf", "Ronda de palabras 7", -4),
    "MT": ("Matetubers_7.pdf", "Matetubers 7", 2),
    "BC": ("Biciencias_7.pdf", "Biciencias 7", 0),
    "YE": ("Yo_amo_ensenar_7.pdf", "Yo amo enseñar 7", 0),
    "WS": (WTG_SB, "Way to Go! 2 · Student's Book", 0),
    "WW": (WTG_WB, "Way to Go! 2 · Workbook", 0),
}
DESCARGAS = [
    ("Yo_amo_aprender_7.pdf", "Libro", "Yo amo aprender 7 (Ministerio de Educación de la Ciudad)", "Libro principal de las cuatro áreas"),
    ("Yo_amo_ensenar_7.pdf", "Guía", "Yo amo enseñar 7", "Orientaciones para el adulto que acompaña"),
    ("Ronda_de_palabras_7.pdf", "Libro", "Ronda de palabras 7 (Kapelusz)", "Complemento de Lengua"),
    ("Matetubers_7.pdf", "Libro", "Matetubers 7 (Tinta Fresca)", "Complemento de Matemática"),
    ("Biciencias_7.pdf", "Libro", "Biciencias 7 · Ciencias Sociales y Naturales (Santillana)", "Complemento de Sociales y Naturales"),
    ("Diseno_curricular_7.pdf", "Diseño", "Diseño Curricular · Nivel Primario · 7.º grado", "Ministerio de Educación de la Ciudad"),
    ("NAP_septimo.pdf", "NAP", "Núcleos de Aprendizajes Prioritarios · 7.º año", "Ministerio de Educación de la Nación"),
]
NOTAS_DEF = """<li><strong>Yo amo aprender 7</strong> · Ministerio de Educación de la Ciudad de Buenos Aires, 2026. Libro principal, de distribución
gratuita, alineado con el Diseño Curricular. Se citan las páginas del libro impreso; el enlace abre el PDF en esa página.</li>
<li><strong>Yo amo enseñar 7</strong> · Ministerio de Educación de la Ciudad de Buenos Aires, 2026. Orientaciones para quien enseña.</li>
<li><strong>Complementos</strong> · <em>Ronda de palabras 7</em> (Lengua), <em>Matetubers 7</em> (Matemática) y <em>Biciencias 7</em> (Ciencias Sociales y
Naturales). Los tres están escaneados. En <em>Biciencias</em> las páginas del escaneo no siguen el orden del libro: se cita la página del PDF.</li>
<li><strong>Diseño Curricular · Nivel Primario · 7.º grado</strong> · Ministerio de Educación de la Ciudad de Buenos Aires.</li>
<li><strong>NAP</strong> · Núcleos de Aprendizajes Prioritarios de 7.º año, Ministerio de Educación de la Nación. Los temas de esta
planificación siguen los NAP y el Diseño Curricular.</li>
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
         desc="El fantasma de Canterville, cuentos orientales, policiales, fantásticos y de iniciación, microrrelatos, poesía, teatro y fantasy, con un circuito anual de lectura."),
    dict(nombre="Matemática", icono="🔢", archivo="matematica.html", color="#4dabf7", suave="#e7f5ff",
         desc="Números hasta el billón, operaciones combinadas, potencias y raíces, combinatoria, racionales, proporcionalidad, probabilidad, cuerpos y áreas."),
    dict(nombre="Ciencias Sociales", icono="🌎", archivo="sociales.html", color="#9775fa", suave="#f3f0ff",
         desc="Un mundo en guerra, la Argentina de 1930 a 2001, Malvinas, la democracia, la globalización y los circuitos productivos."),
    dict(nombre="Ciencias Naturales", icono="🔬", archivo="naturales.html", color="#40c057", suave="#ebfbee",
         desc="Ecosistemas, nutrición y relación en el cuerpo humano, defensas y vacunas, los astros, la energía y las transformaciones de los materiales."),
    dict(nombre="Inglés", icono="💬", archivo="ingles.html", color="#ff922b", suave="#fff4e6",
         desc="Way to Go! 2: hábitos saludables, juegos e historias, la convivencia, la naturaleza y las culturas del mundo."),
]
