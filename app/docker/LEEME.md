# Ambiente de pruebas en Docker

Levanta la app tal como corre en Cloudflare (el runtime `workerd`, con D1 y R2 locales) sin instalar Node ni nada más que Docker Desktop. No usa ninguna cuenta ni recurso de Cloudflare.

Todo se corre desde la carpeta `app/`.

## Levantar la app

```sh
docker compose up --build -d
docker compose logs -f app        # para ver cómo va (Ctrl+C deja de mirar, la app sigue)
```

La primera vez:

1. aplica las migraciones a la D1 local;
2. carga el catálogo, las planificaciones y los usuarios de prueba;
3. copia los PDF, las fotos y el video de `../planificaciones` al R2 local (1,6 GB: unos minutos).

Cuando el log dice `Ready on http://0.0.0.0:8787`, abrí **http://localhost:8787**. Las veces siguientes arranca en segundos: la D1 y el R2 quedan en el volumen `educacionhogar_estado`.

Usuarios de prueba (los mismos de `.dev.vars.example`):

| Email              | Contraseña         | Qué ve                         |
| ------------------ | ------------------ | ------------------------------ |
| admin@local.test   | Admin-Local-2026   | todo, más `/admin`             |
| docente@local.test | Docente-Local-2026 | Historia de 8.º                |
| familia@local.test | Familia-Local-2026 | 5.º grado                      |
| alumno@local.test  | Alumno-Local-2026  | 5.º grado                      |
| baja@local.test    | Baja-Local-2026    | no entra (cuenta dada de baja) |

Los mails (reseteo de contraseña) se imprimen en `docker compose logs app`.

## Correr las verificaciones

```sh
docker compose run --rm tests
```

Corre `check`, `lint`, `test` y `build` en Linux, igual que el workflow de despliegue.

## Comandos útiles

| Qué                                            | Comando                                                                                            |
| ---------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| Parar la app (conserva los datos)              | `docker compose down`                                                                              |
| Volver a compilar después de cambiar el código | `docker compose up --build -d`                                                                     |
| Volver a cargar catálogo y usuarios de prueba  | `RESEMBRAR=1 docker compose up -d`                                                                 |
| Arrancar sin copiar los archivos al R2         | `CARGAR_ARCHIVOS=0 docker compose up -d`                                                           |
| Usar otro puerto (si el 8787 está ocupado)     | `PUERTO=8080 docker compose up -d` → http://localhost:8080                                         |
| Empezar de cero (borra D1, R2 y progreso)      | `docker compose down -v`                                                                           |
| Consola dentro del contenedor                  | `docker compose exec app bash`                                                                     |
| Consulta a la D1                               | `docker compose exec app npx wrangler d1 execute DB --local --command "select count(*) from user"` |

Las variables (`RESEMBRAR`, `CARGAR_ARCHIVOS`, `PUERTO`) van así en Git Bash. En PowerShell: `$env:RESEMBRAR=1; docker compose up -d` (y después `Remove-Item Env:RESEMBRAR` para que no quede puesta).

## Ver la base con DBeaver

La base (D1) es SQLite: un archivo, sin servidor, usuario ni contraseña. Para mirarla:

```sh
npm run base:copiar
```

Deja una copia en `copias/educacionhogar-docker.sqlite`. En DBeaver: **Nueva conexión → SQLite → Path:** ese archivo. Es una foto del momento: para ver cambios nuevos, repetí el comando y refrescá. Lo que se modifique en la copia no llega a la app (para eso, el panel `/admin` o `docker compose exec app npx wrangler d1 execute DB --local --command "…"`).

No conviene abrir en vivo el archivo del contenedor desde Windows: el bloqueo de archivos de SQLite no funciona bien entre los dos sistemas y se puede dañar la base.

## Cómo está armado

- [Dockerfile](../Dockerfile): etapa `base` (Node 26 y `npm ci`) y etapa `app` (`npm run build`).
- [compose.yaml](../compose.yaml): servicio `app` (puerto 8787 **solo en esta PC** (`127.0.0.1`): las contraseñas de prueba son públicas, así que no se abre a la red local; volumen `estado` en `/app/.wrangler`, `../planificaciones` montada **de solo lectura**) y servicio `tests` (perfil `tests`).
- [iniciar.sh](iniciar.sh): migraciones, carga inicial, archivos y `wrangler dev --local`.
- `BETTER_AUTH_URL` se arma con el puerto: tiene que coincidir con la dirección del navegador, porque Better Auth rechaza los formularios que llegan desde otro origen.
- La imagen no lleva los PDF ni secretos: usa `.dev.vars.example`.
