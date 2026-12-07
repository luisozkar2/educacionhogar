#!/usr/bin/env bash
# Sube los archivos del sitio actual (planificaciones/bibliografia y planificaciones/recursos) al bucket
# R2 PRIVADO de producción, con la misma ruta como clave (bibliografia/…, recursos/…), como hace
# r2_seed_local.ts con el R2 local.
#
# Por defecto NO sube nada: lista lo que subiría (dry run). Para subir de verdad, agregá --subir.
# Lo corre el administrador con wrangler logueado (`npx wrangler login`) o con CLOUDFLARE_API_TOKEN.
#
# Uso (desde app/):
#   bash scripts/subir_archivos_r2.sh                                  # lista todo
#   bash scripts/subir_archivos_r2.sh --solo bibliografia/primaria/quinto
#   bash scripts/subir_archivos_r2.sh --subir                          # sube todo
#   bash scripts/subir_archivos_r2.sh --subir --solo recursos/
set -euo pipefail

BUCKET="educacionhogar-privado"
LIMITE=$((300 * 1024 * 1024)) # `wrangler r2 object put` no acepta archivos de más de 300 MiB

cd "$(dirname "$0")/.."
ORIGEN="../planificaciones"

subir=0
solo=""
while [ $# -gt 0 ]; do
	case "$1" in
	--subir) subir=1 ;;
	--solo)
		solo="${2:?falta el prefijo después de --solo}"
		shift
		;;
	*)
		echo "Opción desconocida: $1" >&2
		exit 2
		;;
	esac
	shift
done

tipo() {
	case "${1,,}" in
	*.pdf) echo "application/pdf" ;;
	*.jpg | *.jpeg) echo "image/jpeg" ;;
	*.png) echo "image/png" ;;
	*.webp) echo "image/webp" ;;
	*.svg) echo "image/svg+xml" ;;
	*.mp4) echo "video/mp4" ;;
	*.doc) echo "application/msword" ;;
	*.docx) echo "application/vnd.openxmlformats-officedocument.wordprocessingml.document" ;;
	*) echo "application/octet-stream" ;;
	esac
}

total=0
bytes=0
grandes=()
while IFS= read -r -d '' archivo; do
	clave="${archivo#"$ORIGEN"/}"
	# Mismas exclusiones que r2_seed_local.ts: las fotos originales de las tutoras no se publican.
	case "$clave" in
	"recursos/tutoras/nuevas fotos/"*) continue ;;
	recursos/tutoras/*/*) ;;
	recursos/tutoras/*) continue ;;
	esac
	[ -n "$solo" ] && [[ "$clave" != "$solo"* ]] && continue

	tam=$(wc -c <"$archivo")
	if [ "$tam" -gt "$LIMITE" ]; then
		grandes+=("$clave")
		continue
	fi
	total=$((total + 1))
	bytes=$((bytes + tam))
	mb=$(awk -v b="$tam" 'BEGIN { printf "%.1f", b / 1048576 }')

	if [ "$subir" -eq 1 ]; then
		echo "↑ $clave ($mb MB)"
		npx wrangler r2 object put "$BUCKET/$clave" --file "$archivo" --content-type "$(tipo "$clave")" --remote
	else
		echo "  $clave ($mb MB, $(tipo "$clave"))"
	fi
done < <(find "$ORIGEN/bibliografia" "$ORIGEN/recursos" -type f \
	\( -iname '*.pdf' -o -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.png' -o -iname '*.svg' \
	-o -iname '*.webp' -o -iname '*.mp4' -o -iname '*.doc' -o -iname '*.docx' \) -print0 | sort -z)

mbtotal=$(awk -v b="$bytes" 'BEGIN { printf "%.0f", b / 1048576 }')
if [ "$subir" -eq 1 ]; then
	echo "Listo: $total archivos ($mbtotal MB) subidos a $BUCKET."
else
	echo "Dry run: $total archivos ($mbtotal MB). Para subirlos a $BUCKET, repetí con --subir."
fi
if [ ${#grandes[@]} -gt 0 ]; then
	echo "Atención: estos archivos pasan de 300 MiB y wrangler no los sube; usá rclone o la API S3 de R2 (multipart):" >&2
	printf '  %s\n' "${grandes[@]}" >&2
fi
