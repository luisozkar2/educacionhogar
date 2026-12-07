# Reporte de la importación de 8.º grado

Generado por `npm run importar:octavo`. Compara lo que se cuenta en el HTML original (`planificaciones/secundaria/octavo/<materia>.html`, dentro de `<main>`) con lo extraído al esquema (todo el HTML guardado más las filas de `descarga` y `semana_video`). En negrita, original → extraído.

**Diferencias: 0.**

| Materia | Semanas | Enlaces a PDF | Videos | Miradas bíblicas | Otros enlaces de YouTube | Imágenes | Diferencias |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| historia | 16 | 9 | 32 | 17 | 0 | 21 | ✅ 0 |
| geografia | 16 | 7 | 31 | 17 | 0 | 25 | ✅ 0 |
| fec | 16 | 9 | 32 | 17 | 0 | 21 | ✅ 0 |
| lengua | 32 | 125 | 69 | 32 | 0 | 0 | ✅ 0 |
| matematica | 32 | 107 | 142 | 32 | 0 | 0 | ✅ 0 |
| biologia | 30 | 35 | 30 | 30 | 0 | 0 | ✅ 0 |
| musica | 12 | 4 | 3 | 12 | 4 | 0 | ✅ 0 |
| arte | 12 | 18 | 0 | 12 | 0 | 4 | ✅ 0 |
| ingles | 30 | 37 | 50 | 30 | 1 | 0 | ✅ 0 |

- *Videos*: enlaces `a.video` (miniatura y título). Se guardan en `semana_video` y el enlace queda en su lugar dentro de la sección.
- *Miradas bíblicas*: recuadros `div.biblia` (incluye el de la introducción). Los de cada semana también se copian a los campos `biblia_*` de `semana`.
- *Otros enlaces de YouTube*: búsquedas o videos enlazados como texto (Música, Inglés); quedan como enlaces.

## Mirada bíblica por semana

| Materia | Semanas | Con recuadro | Con título | Con «Para conversar» |
| --- | ---: | ---: | ---: | ---: |
| historia | 16 | 16 | 16 | 2 |
| geografia | 16 | 16 | 16 | 16 |
| fec | 16 | 16 | 16 | 16 |
| lengua | 32 | 32 | 32 | 32 |
| matematica | 32 | 32 | 32 | 32 |
| biologia | 30 | 30 | 30 | 30 |
| musica | 12 | 12 | 12 | 12 |
| arte | 12 | 12 | 12 | 12 |
| ingles | 30 | 30 | 30 | 30 |

## Subsecciones por tipo

| Materia | Tipos |
| --- | --- |
| historia | leer 16 · fuente 16 · actividad 16 · videos 16 · preguntas 16 |
| geografia | leer 16 · fuente 16 · actividad 16 · videos 16 · preguntas 16 |
| fec | leer 16 · fuente 16 · actividad 16 · videos 16 · preguntas 16 |
| lengua | leer 31 · biblia 32 · teoria 24 · videos 30 · actividad 32 · ficha 32 |
| matematica | otra 32 · biblia 32 · teoria 32 · videos 32 · ficha 32 |
| biologia | leer 30 · biblia 30 · videos 30 · preguntas 30 |
| musica | teoria 8 · biblia 12 · actividad 15 · videos 6 · leer 4 |
| arte | leer 6 · biblia 12 · actividad 13 · otra 4 · teoria 3 · preguntas 3 |
| ingles | leer 30 · biblia 30 · videos 28 · otra 5 · actividad 30 |

## Reglas por materia

- **historia**: 4 unidades de 4 semanas, prueba por unidad y prueba final integradora (#pf) en #final, con las claves.
- **geografia**: Igual que Historia; la fuente de cada semana se titula «📚 Notas bibliográficas».
- **fec**: Igual que Historia, con unidades de 5, 4, 5 y 2 semanas.
- **lengua**: Anual: 31 semanas en tres bloques y la semana 32 dentro de #final, junto a las claves. Las «pruebas» son 6 diagnósticos intercalados. Las subsecciones llevan sufijo -sN.
- **matematica**: 8 unidades de 4 semanas (las 5 a 8 repiten los colores u1…u4). #final contiene solo #claves (el solucionario).
- **biologia**: 30 semanas en tres secciones, sin #final ni claves.
- **musica**: 12 semanas en tres meses. La teoría está en la página. Tres «videos» son búsquedas de YouTube: quedan como enlaces dentro de su sección.
- **arte**: 12 semanas en tres unidades; trabajos prácticos con imágenes de ejemplo (bibliografia/secundaria/octavo/arte/img/).
- **ingles**: 5 unidades del programa y la 6 de repaso (Workbook). Los 7 diagnósticos solo describen qué evalúan.

## Tutoras

- Lore Sosa (`loreS`, Lore): con WhatsApp
- Lore Taibo (`loreT`, Lore): con WhatsApp
- Jesi Medina (`jesi`, Jesi): con WhatsApp
- Noe Ojeda (`noe`, Noe): con WhatsApp
- Lau Divano (`lau`, Lau): con WhatsApp
- Ale Fernández (`ale`, Ale): con WhatsApp
- Caro Gauna (`caro`, Caro): con WhatsApp
- Cris Puccio (`cris`, Cris): con WhatsApp
- Agus Divano (`agus`, Agus): con WhatsApp
- Andrea Guerrero (`andrea`, Andrea): con WhatsApp
- Debi Gómez (`debi`, Debi): con WhatsApp

## Títulos del menú distintos del título de la página

- lengua p1: menú «📝 Diagnóstico 1» · título «📝 Diagnóstico 1 · Semanas 1 a 4»
- lengua p2: menú «📝 Diagnóstico 2» · título «📝 Diagnóstico 2 · Semanas 5 a 8»
- lengua p3: menú «📝 Diagnóstico 3» · título «📝 Diagnóstico 3 · Semanas 9 a 12»
- lengua p4: menú «📝 Diagnóstico 4» · título «📝 Diagnóstico 4 · Semanas 16 a 19»
- lengua p5: menú «📝 Diagnóstico 5» · título «📝 Diagnóstico 5 · Semanas 20 a 23»
- lengua p6: menú «📝 Diagnóstico 6» · título «📝 Diagnóstico 6 · Semanas 24 a 29»
- ingles p1: menú «📝 Diagnóstico 1» · título «📝 Diagnóstico 1 · Week 4»
- ingles p2: menú «📝 Diagnóstico 2» · título «📝 Diagnóstico 2 · Week 8»
- ingles p3: menú «📝 Diagnóstico 3» · título «📝 Diagnóstico 3 · Week 12»
- ingles p4: menú «📝 Diagnóstico 4» · título «📝 Diagnóstico 4 · Week 16»
- ingles p5: menú «📝 Diagnóstico 5» · título «📝 Diagnóstico 5 · Week 20»
- ingles p6: menú «📝 Diagnóstico 6» · título «📝 Diagnóstico 6 · Week 25»
- ingles p7: menú «📝 Diagnóstico 7» · título «📝 Diagnóstico 7 · Week 30»

Se conservan los dos: en las semanas, el del menú queda en `semana.tema`; en las pruebas, en `evaluacion.titulo_menu`.

## Enlaces extra del menú lateral

Ninguno.

## Archivos de descarga que no están en planificaciones/

Ninguno.

## No mapeado

Nada: todos los nodos del contenido se asignaron a una tabla.
