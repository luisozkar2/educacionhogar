"""Inserta la mirada bíblica en las plataformas generadas (Lengua, Matemática, Biología, Música y Arte).

Uso: python insertar.py            (procesa las cinco)
     python insertar.py lengua     (solo una)
Los textos están en los módulos de esta carpeta (lengua.py, matematica.py, ...). Si una página ya tiene la
mirada bíblica, se saltea (no la duplica).
"""
import importlib
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
REPO = Path(r"C:\wks_homeschool\educacionhogar\planificaciones")
sys.path.insert(0, str(AQUI))

MATERIAS = {"lengua": "Lengua1_Plataforma.html", "matematica": "Matematica1_Plataforma.html",
            "biologia": "Biologia1_Plataforma.html", "musica": "Musica1_Plataforma.html", "arte": "Arte1_Plataforma.html", "ingles": "Ingles1_Plataforma.html"}

HM = ("<li><strong>HM</strong> · <em>Historia mundial</em>, Unidad 1 «Del Edén a Israel» (traducción al español de "
      "<em>History of the World in Christian Perspective</em>). Se cita por capítulo y página del archivo: "
      '<a href="bibliografia/comun/HM_Cap1_El_comienzo.pdf" target="_blank" rel="noopener">HM 1 «El comienzo»</a>, '
      '<a href="bibliografia/comun/HM_Cap2_De_Sumeria_a_Canaan.pdf" target="_blank" rel="noopener">HM 2 «De Sumeria a Canaán»</a>, '
      '<a href="bibliografia/comun/HM_Cap3_Descenso_a_Egipto.pdf" target="_blank" rel="noopener">HM 3 «Descenso a Egipto»</a> y '
      '<a href="bibliografia/comun/HM_Cap4_Israel_en_su_tierra.pdf" target="_blank" rel="noopener">HM 4 «Israel en su tierra»</a>. '
      "Esos capítulos usan una cronología corta, basada en las genealogías bíblicas; cuando una fecha no coincide con la "
      "de un libro de texto, conviene compararlas.</li>\n")
BIBLIA = ("<li><strong>Biblia</strong> · Las citas siguen la versión <strong>Reina-Valera 1960</strong>. Cuando no es cita "
          "textual, se indica la referencia para que el estudiante la busque y la lea.</li>\n")
COMO = ("<li><strong>🕊️ Mirada bíblica:</strong> un recuadro que relaciona el tema de la semana con la Biblia, y una "
        "pregunta para conversar en familia.</li>\n")


def anteojos(filas, materia):
    cuerpo = "".join(
        f'<tr class="{"odd" if k % 2 == 0 else "even"}">\n<td>{ico} <strong>{nom}</strong></td>\n<td>{preg}</td>\n<td>{ej}</td>\n</tr>\n'
        for k, ((ico, nom, preg), ej) in enumerate(zip(
            [("🌱", "Creación", "¿Qué hay de bueno en esto, que refleja que fuimos hechos a imagen de Dios?"),
             ("💔", "Caída", "¿Dónde aparece el orgullo, el error o el mal uso de lo que Dios nos dio?"),
             ("✝️", "Redención", "¿Cómo obra Dios para rescatar y restaurar?"),
             ("👑", "Propósito", "¿Qué me enseña esto para vivir hoy?")], filas)))
    return (f'<section id="los-cuatro-anteojos-de-la-cosmovisión-bíblica" class="level3">\n'
            f"<h3>Los cuatro anteojos de la cosmovisión bíblica</h3>\n"
            f"<p>En cada semana vas a encontrar un recuadro <strong>🕊️ Mirada bíblica</strong>. {materia} Para leerlo "
            f"usamos cuatro «anteojos»:</p>\n<table>\n<thead>\n<tr class=\"header\">\n<th>Anteojo</th>\n"
            f"<th>Qué pregunta hacemos</th>\n<th>Ejemplo en {'esta materia'}</th>\n</tr>\n</thead>\n<tbody>\n{cuerpo}"
            f"</tbody>\n</table>\n</section>\n")


def recuadro(n, w):
    parrafos = "".join(f"<p>{p}</p>\n" for p in w["texto"])
    return (f'<section id="mirada-biblica-s{n}" class="level3">\n<h3>🕊️ Mirada bíblica</h3>\n<div class="biblia">\n'
            f'<p><strong>{w["titulo"]}</strong></p>\n{parrafos}<p><strong>Para conversar:</strong> {w["conversar"]}</p>\n'
            f"</div>\n</section>\n")


def procesar(clave):
    archivo = REPO / MATERIAS[clave]
    d = importlib.import_module(clave)
    h = archivo.read_text(encoding="utf-8")
    if 'id="mirada-biblica-s' in h:
        print(f"{archivo.name}: ya tiene la mirada bíblica, se saltea")
        return
    # portada
    i = h.index('<header class="hero"')
    j = h.index("</p>", h.index("<p>", i))
    h = h[:j] + " " + d.HERO + h[j:]
    # introducción: anteojos, cómo está organizada, notas
    k = h.index('<section id="cómo-está-organizada-cada-semana"')
    h = h[:k] + anteojos(d.ANTEOJOS, d.INTRO) + h[k:]
    k = h.index('<section id="cómo-está-organizada-cada-semana"')
    fin_sec = h.index("</section>", k)
    fin = h.find("</ul>", k, fin_sec)
    if fin >= 0:
        h = h[:fin] + COMO + h[fin:]
    else:  # sin lista (Música): va como párrafo al final de la sección
        h = h[:fin_sec] + "<p>" + COMO[4:-6] + "</p>\n" + h[fin_sec:]
    k = h.index('<section id="descargas"')
    fin = h.rindex("</ul>", 0, k)
    h = h[:fin] + BIBLIA + HM + h[fin:]
    # versículo de cada unidad
    for uid, (cita, ref) in d.UNIDADES.items():
        i = h.index(f'<section id="{uid}" class="level1')
        j = h.index("</p>\n</blockquote>", i)
        h = h[:j] + f" <strong>Versículo de la unidad:</strong> “{cita}” ({ref})." + h[j:]
    # cada semana: fila en el cuadro y recuadro después de la primera subsección
    for n, w in sorted(d.SEMANAS.items()):
        i = h.index(f'<section id="s{n}" class="level2">')
        t = h.index("</tbody>\n</table>", i)
        filas = h.count("<tr class=", i, t)
        fila = f'<tr class="{"odd" if filas % 2 == 0 else "even"}">\n<td><strong>Mirada bíblica</strong></td>\n<td>{w["ref"]}</td>\n</tr>\n'
        h = h[:t] + fila + h[t:]
        s3 = h.index('<section id="', h.index("</table>", i))
        cierre = h.index("</section>\n", s3) + len("</section>\n")
        h = h[:cierre] + recuadro(n, w) + h[cierre:]
    faltan = [n for n in range(1, 40) if f'<section id="s{n}" class="level2">' in h and n not in d.SEMANAS]
    assert not faltan, f"semanas sin mirada bíblica: {faltan}"
    archivo.write_text(h, encoding="utf-8", newline="\n")
    print(f"{archivo.name}: {len(d.SEMANAS)} semanas, {len(d.UNIDADES)} unidades")


for c in (sys.argv[1:] or MATERIAS):
    procesar(c)
