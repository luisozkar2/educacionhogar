# Educación Libre · aplicación web

Versión nueva del sitio www.educacionhogar.com.ar: SvelteKit + TypeScript en Cloudflare Workers, con el contenido en D1, los archivos en un bucket R2 privado y el ingreso con Better Auth. El sitio estático de `../planificaciones/` sigue publicándose desde `master` mientras tanto.

Detalles de la migración, el modelo de datos, las decisiones y los pendientes: [MIGRACION.md](MIGRACION.md).

## Requisitos

- Node.js 22 o más nuevo (se probó con 26) y npm.
- Python 3.10 o más nuevo (solo para `npm run importar:primaria`).
- El repositorio completo: los importadores leen `../herramientas/generador_primaria/` y `../planificaciones/`.

Todo corre en local: wrangler simula D1, R2 y Queues en `.wrangler/state/`. No hace falta cuenta de Cloudflare.

## Levantar todo en local desde cero

Desde esta carpeta (`app/`):

```sh
npm ci
cp .dev.vars.example .dev.vars        # secretos de desarrollo (no se suben a git)

npm run db:migrate:local              # crea las tablas en la D1 local
npm run importar:primaria             # opcional: vuelve a exportar primaria desde los .py (los seeds ya están en git)
npm run importar:octavo               # opcional: vuelve a leer los HTML de 8.º
npm run importar:portada              # opcional: vuelve a leer las tarjetas de la portada
npm run db:seed:local                 # carga catálogo, planificaciones y usuarios de prueba
npm run r2:seed:local                 # copia PDF, fotos y video de ../planificaciones al R2 local (1,6 GB; tarda unos minutos)

npm run dev                           # http://localhost:5173
```

Usuarios de prueba: ver `.dev.vars.example` (admin, docente de Historia de 8.º, familia con un hijo en 5.º, alumno de 5.º y una cuenta deshabilitada). Para probar el registro, pedí una cuenta en `/registrarse` y aprobala desde `/admin/solicitudes`. El panel `/admin` exige la verificación en dos pasos: la primera vez que entres como admin te pide activarla en «Mi cuenta» con una app de autenticación del celular (queda guardada mientras no se vuelva a crear la base local). Si la perdés: `npm run admin:quitar-dos-pasos -- --email admin@local.test`. Los mails (reseteo de contraseña) se imprimen en la terminal de `npm run dev`.

Panel de administración: `/admin` con el usuario admin (alta de cuentas, vínculos, bajas, importar familias por CSV con el ejemplo `seed/ejemplo_familias.csv`, tutoras).

Para cargar solo los PDF de un grado: `npm run r2:seed:local -- --solo bibliografia/primaria/quinto`.

Para probar con el runtime real de Workers (en vez del servidor de Vite): `npm run preview` (http://localhost:4173).

## Con Docker

Sin instalar Node: `docker compose up --build -d` y abrir http://localhost:8787 (la primera vez tarda unos minutos en copiar los archivos). Verificaciones: `docker compose run --rm tests`. Detalles en [docker/LEEME.md](docker/LEEME.md).

## Comandos

| Comando                     | Qué hace                                                                                                   |
| --------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `npm run dev`               | Servidor de desarrollo con D1/R2 locales                                                                   |
| `npm run build`             | Compila para Workers (`.svelte-kit/cloudflare`)                                                            |
| `npm run preview`           | Compila y levanta `wrangler dev --local`                                                                   |
| `npm run check`             | Tipos de wrangler + `svelte-check`                                                                         |
| `npm run lint`              | Prettier + ESLint                                                                                          |
| `npm test`                  | Vitest (reglas de acceso, importadores, endpoint de archivos…)                                             |
| `npm run gen`               | Regenera `worker-configuration.d.ts` después de cambiar `wrangler.jsonc`                                   |
| `npm run db:generate`       | Genera una migración SQL en `drizzle/` a partir de `src/lib/server/db/schema.ts`                           |
| `npm run db:migrate:local`  | Aplica las migraciones a la D1 local                                                                       |
| `npm run db:seed:local`     | Carga `seed/*.sql` y los usuarios de prueba en la D1 local                                                 |
| `npm run r2:seed:local`     | Copia los archivos de `../planificaciones/` al R2 local                                                    |
| `npm run importar:primaria` | Exporta primaria desde los `.py` del generador → `seed/primaria/*.json` y `seed/primaria.sql`              |
| `npm run importar:octavo`   | Lee los HTML de 8.º → `seed/octavo/*.json`, `seed/octavo.sql` y `seed/octavo/reporte.md`                   |
| `npm run importar:portada`  | Lee las tarjetas de `planificaciones/index.html` → `seed/portada.json` y `seed/portada.sql`                |
| `npm run crear:admin`       | Crea una cuenta admin con contraseña generada (`-- --email … --nombre "…" --apellido "…" [--remoto]`)      |
| `npm run base:copiar`       | Copia la D1 local (Docker, o `-- --dev` la de `npm run dev`) a `copias/*.sqlite`, para abrirla con DBeaver |
| `npm run comparar`          | Con `npm run dev` corriendo: capturas lado a lado (original y nueva) en `comparacion/`                     |

En Windows, si Vitest falla con «Vitest failed to find the runner» en todos los archivos, cerrá `npm run dev` (bloquea archivos de caché) y repetí `npm test`.

Para empezar de cero la base local: borrá `.wrangler/state/v3/d1` y repetí `db:migrate:local` y `db:seed:local`.

## Estructura

```
src/
  hooks.server.ts            redirecciones viejas, sesión y control de acceso
  lib/componentes/           componentes del diseño (Semana, MiradaBiblica, Video…)
  lib/estilos/               CSS del sitio original, encapsulado por página (lo genera scripts/extraer_estilos.ts)
  lib/server/db/             esquema Drizzle y consultas
  lib/server/auth/           Better Auth (email y contraseña, plugin admin) y hash PBKDF2
  lib/server/admin/          panel: usuarios, contraseñas generadas, importación CSV
  lib/server/archivos/       servir archivos de R2 (Range, ETag, permisos)
  lib/server/acceso.ts       reglas de alcance por rol
  lib/server/mail/           interfaz de mail (consola / Resend)
  routes/                    páginas, /archivos/[...ruta], /admin
drizzle/                     migraciones SQL (las aplica wrangler)
scripts/                     importadores, seeds y utilidades
seed/                        datos exportados (JSON y SQL) y reportes
static/js/                   JS chico del navegador (menú, progreso, desplegables), igual al del sitio viejo
```

## Despliegue

Lo hace el workflow `.github/workflows/desplegar-app.yml` (solo a mano, con «Run workflow»). Los archivos se suben a R2 con `bash scripts/subir_archivos_r2.sh` (sin `--subir` solo lista lo que subiría). Los pasos para crear los recursos de Cloudflare y el pase a producción están en [MIGRACION.md](MIGRACION.md#pase-a-producción).
