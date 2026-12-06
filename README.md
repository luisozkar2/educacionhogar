# Educación en el Hogar · carpeta de trabajo

Herramientas, material original y documentos del sitio **Educación en el Hogar** ([www.educacionhogar.com.ar](https://www.educacionhogar.com.ar)): planificaciones anuales para familias que educan en casa, con mirada cristiana.

Hoy el sitio tiene **5.º, 6.º y 7.º grado de primaria** (Lengua, Matemática, Ciencias Sociales, Ciencias Naturales e Inglés) y **8.º grado** (1.º año de la NES, CABA, con nueve materias y un staff de tutoras).

## Un solo repositorio

Todo vive en este repositorio privado, en la rama `master`. La carpeta `planificaciones/` es el sitio. Su historial, que antes estaba en el repo `planificaciones-8vo` (hoy en desuso), se incorporó acá.

**Publicación:** cada push a `master` que cambia algo en `planificaciones/` dispara la Action [Publicar el sitio](.github/workflows/publicar-sitio.yml), que sube **solo esa carpeta** a Cloudflare Pages (los PDF de más de 25 MiB van al bucket R2 `educacionhogar-archivos`). Las herramientas, el material original y los documentos no se publican.

## Estructura

```
educacionhogar/
  .github/workflows/        publicar-sitio.yml: publica planificaciones/ en Cloudflare Pages
  planificaciones/          el sitio (ver su CLAUDE.md)
  herramientas/
    generador_primaria/     genera las páginas de 5.º, 6.º y 7.º
    video_tutorial/         genera el video «Cómo usar la plataforma» de la portada
    octavo_historicos/      scripts que armaron 8.º una sola vez: NO volver a correrlos
  material_original/        los PDF tal como llegaron, sin tocar
  documentos/               plan para sumar los demás grados
```

## Generar las páginas de primaria

Las páginas de `planificaciones/primaria/` se generan: se edita el `.py` del grado y se regenera, nunca el HTML. Cada grado es una carpeta (`segundo/`, `cuarto/`, `quinto/`, `sexto/`, `septimo/`) con un `grado.py` y un módulo por materia.

Desde `herramientas/generador_primaria/`:

```
python -I verificar.py <grado> <materia>     # comprueba imágenes y videos, y llena videos_cache.json
python -I generar.py <grado> lengua matematica sociales naturales ingles
```

El generador toma el diseño de `planificaciones/secundaria/octavo/historia.html`, así que un cambio de diseño en 8.º llega a primaria al regenerar.

## Video tutorial

Se arma en `herramientas/video_tutorial/generador/` con capturas de Edge, narración de `edge-tts` y ffmpeg. Los pasos están en su `LEEME.txt`. El video terminado va a `planificaciones/recursos/video/` y se muestra en la portada, en «Cómo trabajamos».

Requisitos: Microsoft Edge, Node.js, Python con `edge-tts` y ffmpeg.

## Material original

Los PDF de `material_original/` no se modifican. Lo que se publica se copia a `planificaciones/bibliografia/` con nombres en minúscula, sin espacios ni tildes. GitHub no acepta archivos de más de 100 MB: los PDF más pesados se comprimen con PyMuPDF.

La carpeta vieja `C:\wks_planificacion\` es un backup: no se modifica.
