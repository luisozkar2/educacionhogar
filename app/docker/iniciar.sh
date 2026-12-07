#!/usr/bin/env bash
# Arranque del contenedor «app»: migra la D1 local, la carga la primera vez, copia los archivos al R2 local
# (si está montada la carpeta planificaciones/) y sirve el Worker compilado con wrangler dev.
# El estado (D1 y R2) vive en el volumen montado en /app/.wrangler, así que sobrevive a los reinicios.
set -euo pipefail
cd /app

URL="${BETTER_AUTH_URL:-http://localhost:8787}"
sed -i "s#^BETTER_AUTH_URL=.*#BETTER_AUTH_URL=${URL}#" .dev.vars

echo "▶ Migraciones de la D1 local"
npx wrangler d1 migrations apply DB --local

MARCA=.wrangler/state/.sembrado
if [ ! -f "$MARCA" ] || [ "${RESEMBRAR:-0}" = "1" ]; then
	echo "▶ Carga del catálogo, las planificaciones y los usuarios de prueba"
	npm run db:seed:local
	mkdir -p "$(dirname "$MARCA")" && touch "$MARCA"
else
	echo "▶ La D1 ya estaba cargada (RESEMBRAR=1 para volver a cargarla)"
fi

if [ "${CARGAR_ARCHIVOS:-1}" = "1" ] && [ -d /planificaciones/bibliografia ]; then
	echo "▶ Archivos al R2 local (solo los que faltan; la primera vez tarda unos minutos)"
	npm run r2:seed:local
else
	echo "▶ Sin archivos: no está montada ../planificaciones o CARGAR_ARCHIVOS=0"
fi

echo "▶ App en ${URL}"
exec npx wrangler dev --local --ip 0.0.0.0 --port 8787 --show-interactive-dev-session=false
