#!/usr/bin/env bash
# Servicio «tests»: lo mismo que corre el workflow de despliegue antes de publicar.
set -euo pipefail
cd /app
echo "▶ npm run check" && npm run check
echo "▶ npm run lint" && npm run lint
echo "▶ npm test" && npm test
echo "▶ npm run build" && npm run build
echo "✅ Todo en verde"
