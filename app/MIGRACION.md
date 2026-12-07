# Migración al nuevo stack

Rama `mig_nuevo_stack`. El sitio estático (`../planificaciones/`) pasa a ser una aplicación SvelteKit en Cloudflare Workers con D1, R2 privado y Better Auth. Las carpetas de origen (`planificaciones/`, `herramientas/`, `material_original/`, `documentos/`) no se modifican.

## Stack

| Capa              | Tecnología                                                      |
| ----------------- | --------------------------------------------------------------- |
| Lenguaje          | TypeScript (strict)                                             |
| Framework         | SvelteKit 3 con `@sveltejs/adapter-cloudflare`                  |
| Ejecución         | Cloudflare Workers con static assets                            |
| Base de datos     | Cloudflare D1                                                   |
| ORM y migraciones | Drizzle ORM + drizzle-kit (las migraciones las aplica wrangler) |
| Archivos          | Cloudflare R2, bucket privado `educacionhogar-privado`          |
| Autenticación     | Better Auth (email y contraseña) con el plugin `admin`          |
| Colas             | Binding `COLA_CORRECCION` (solo productor, sin lógica)          |
| Mails             | Interfaz `Mailer`: consola (desarrollo) y Resend (producción)   |
| CI/CD             | GitHub Actions con `wrangler deploy` (solo `workflow_dispatch`) |

## Decisiones

_(se completa en cada fase)_

## Pendientes y dudas

_(se completa en cada fase)_
