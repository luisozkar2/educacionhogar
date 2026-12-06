"""Arma los dos PDF de Inglés 5.º a partir de quinto/ingles.py:
  Ingles_5_manual_teorico.pdf  · tapa + una lección por página (Lesson n = página n + 1)
  Ingles_5_cuadernillo.pdf     · tapa + una ficha por página (Worksheet n = página n + 1) + claves al final
Se escriben en planificaciones/bibliografia/primaria/quinto/.

Uso (desde herramientas/generador_primaria/, con PyMuPDF instalado; -E y no -I, porque PyMuPDF está en el site del usuario):
    python -E quinto/libros_ingles.py
Volvé a correrlo cada vez que cambies leer, recordar, vocab o ejercicios de una semana en quinto/ingles.py.
"""
import importlib.util
import io
import re
from pathlib import Path

import pymupdf

AQUI = Path(__file__).resolve().parent
DESTINO = AQUI.parents[2] / "planificaciones" / "bibliografia" / "primaria" / "quinto"
spec = importlib.util.spec_from_file_location("ingles5", AQUI / "ingles.py")
ING = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ING)

A4 = pymupdf.paper_rect("a4")
COLORES = ["#ff922b", "#40c057", "#4dabf7", "#9775fa"]  # una por unidad
CSS = """
* { font-family: sans-serif; }
body { font-size: 11pt; color: #222; line-height: 1.35; }
h1 { font-size: 20pt; margin: 0 0 2pt 0; }
h2 { font-size: 13pt; margin: 10pt 0 4pt 0; }
p { margin: 0 0 6pt 0; }
.tema { font-size: 10pt; color: #555; margin-bottom: 8pt; }
.caja { border: 1pt solid #bbb; background-color: #f6f6f6; padding: 6pt; margin: 6pt 0; }
table { border-collapse: collapse; width: 100%; }
td { border: 0.5pt solid #ccc; padding: 2pt 5pt; font-size: 10pt; }
li { margin-bottom: 3pt; }
.linea { color: #999; }
.verso { font-size: 10pt; font-style: italic; }
"""


def limpio(txt):
    """Saca las etiquetas que no son de formato simple."""
    return re.sub(r"<(?!/?(strong|em|b|i|br)\b)[^>]*>", "", txt)


def unidad(n):
    for k, u in enumerate(ING.MATERIA["unidades"]):
        if n in u["semanas"]:
            return k, u
    return 0, ING.MATERIA["unidades"][0]


def cabecera(page, color, arriba, titulo):
    page.insert_htmlbox(pymupdf.Rect(36, 14, A4.width - 36, 60),
                        f'<div style="background-color:{color};color:white;padding:6pt 10pt;">'
                        f'<span style="font-size:9pt;">{arriba}</span><br><b style="font-size:15pt;">{titulo}</b></div>', css=CSS)


def pie(page, txt):
    page.insert_htmlbox(pymupdf.Rect(36, A4.height - 34, A4.width - 36, A4.height - 16),
                        f'<p style="font-size:8pt;color:#777;text-align:center;">{txt}</p>', css=CSS)


def tapa(doc, titulo, sub):
    p = doc.new_page(width=A4.width, height=A4.height)
    p.draw_rect(pymupdf.Rect(0, 0, A4.width, 300), color=None, fill=(1, 0.573, 0.169))
    p.insert_htmlbox(pymupdf.Rect(50, 90, A4.width - 50, 290),
                     f'<h1 style="color:white;font-size:34pt;">{titulo}</h1><p style="color:white;font-size:15pt;">{sub}</p>', css=CSS)
    indice = "".join(f'<li><b>{u["titulo"]}</b> · semanas {u["semanas"][0]} a {u["semanas"][-1]}<br><span style="font-size:9pt;color:#555;">{u["resumen"]}</span></li>'
                     for u in ING.MATERIA["unidades"])
    p.insert_htmlbox(pymupdf.Rect(50, 330, A4.width - 50, A4.height - 60),
                     f'<h2>Contenido</h2><ul>{indice}</ul><p style="font-size:9pt;color:#555;">Educación en el Hogar · www.educacionhogar.com.ar · 2026. '
                     f'Material de uso libre para familias. Versículos: King James Version y Reina-Valera 1960.</p>', css=CSS)


def manual():
    doc = pymupdf.open()
    tapa(doc, "Inglés 5 · Manual teórico", "English Explorers · 5.º grado<br>Una lección por semana, con las explicaciones en castellano")
    for n in range(1, 33):
        s = ING.SEMANAS[n]
        k, u = unidad(n)
        p = doc.new_page(width=A4.width, height=A4.height)
        cabecera(p, COLORES[k], f"Unit {k + 1} · {u['titulo']}", f"Lesson {n} · {s['titulo']}")
        vocab = "".join(f"<tr><td><b>{en}</b></td><td>{es}</td></tr>" for en, es in s["vocab"])
        b = s["biblia"]
        html = (f'<p class="tema">{s["tema"]}</p>' + "".join(f"<p>{limpio(x)}</p>" for x in s["leer"]) +
                '<div class="caja"><b>💡 Para recordar</b><ul>' + "".join(f"<li>{limpio(r)}</li>" for r in s["recordar"]) + "</ul></div>" +
                f"<h2>Vocabulary</h2><table>{vocab}</table>" +
                f'<div class="caja"><p class="verso">{limpio(b["texto"][0])}</p></div>')
        p.insert_htmlbox(pymupdf.Rect(40, 80, A4.width - 40, A4.height - 44), html.replace("💡 ", ""), css=CSS, scale_low=0)
        pie(p, f"Inglés 5 · Manual teórico · Lesson {n}")
    return doc


def cuadernillo():
    doc = pymupdf.open()
    tapa(doc, "Inglés 5 · Cuadernillo de actividades", "English Explorers · 5.º grado<br>Una ficha por semana · las respuestas están al final")
    for n in range(1, 33):
        s = ING.SEMANAS[n]
        k, u = unidad(n)
        p = doc.new_page(width=A4.width, height=A4.height)
        cabecera(p, COLORES[k], f"Unit {k + 1} · {u['titulo']}", f"Worksheet {n} · {s['titulo']}")
        html = '<p class="tema">Name: ______________________________ &nbsp; Date: ______________</p>'
        for i, (consigna, items, _r) in enumerate(s["ejercicios"], 1):
            html += f"<h2>{i}. {consigna}</h2><ol>" + "".join(f"<li>{it} &nbsp;<span class='linea'>______________________</span></li>" for it in items) + "</ol>"
        html += ("<h2>✏️ My own sentences (Mis propias oraciones)</h2><p>" + h_txt(s["carpeta"][0]) + "</p>" +
                 "<p class='linea'>" + "<br><br>".join(["_" * 78] * 4) + "</p>")
        p.insert_htmlbox(pymupdf.Rect(40, 80, A4.width - 40, A4.height - 44), html.replace("✏️ ", ""), css=CSS, scale_low=0)
        pie(p, f"Inglés 5 · Cuadernillo de actividades · Worksheet {n}")
    # claves: texto corrido, en varias páginas
    claves = "<h1>Answer key · Claves</h1><p class='tema'>Para el adulto que corrige. «Respuesta personal» indica que hay muchas respuestas correctas.</p>"
    for n in range(1, 33):
        s = ING.SEMANAS[n]
        claves += f"<h2>Worksheet {n} · {s['titulo']}</h2>"
        for i, (_c, _it, resp) in enumerate(s["ejercicios"], 1):
            claves += f"<p><b>{i}.</b> " + " · ".join(f"{j + 1}) {r}" for j, r in enumerate(resp)) + "</p>"
    buf = io.BytesIO()
    escritor = pymupdf.DocumentWriter(buf)
    story = pymupdf.Story(claves, user_css=CSS)
    marco = pymupdf.Rect(40, 40, A4.width - 40, A4.height - 44)
    mas = True
    while mas:
        dispositivo = escritor.begin_page(A4)
        mas, _ = story.place(marco)
        story.draw(dispositivo)
        escritor.end_page()
    escritor.close()
    doc.insert_pdf(pymupdf.open("pdf", buf.getvalue()))
    return doc


def h_txt(x):
    return limpio(x)


if __name__ == "__main__":
    DESTINO.mkdir(parents=True, exist_ok=True)
    for nombre, fn in (("Ingles_5_manual_teorico.pdf", manual), ("Ingles_5_cuadernillo.pdf", cuadernillo)):
        d = fn()
        d.set_metadata({"title": nombre[:-4].replace("_", " "), "author": "Educación en el Hogar"})
        d.save(DESTINO / nombre, garbage=4, deflate=True)
        print(nombre, d.page_count, "páginas")
