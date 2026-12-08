/** Textos de tiempo relativo para el panel («hace 3 minutos», «hace 2 días»). */

export function haceCuanto(fecha: Date, ahora = Date.now()): string {
	const s = Math.max(0, Math.round((ahora - fecha.getTime()) / 1000));
	if (s < 60) return 'hace menos de un minuto';
	const min = Math.floor(s / 60);
	if (min < 60) return min === 1 ? 'hace 1 minuto' : `hace ${min} minutos`;
	const h = Math.floor(min / 60);
	if (h < 24) return h === 1 ? 'hace 1 hora' : `hace ${h} horas`;
	const d = Math.floor(h / 24);
	if (d < 60) return d === 1 ? 'ayer' : `hace ${d} días`;
	const meses = Math.floor(d / 30);
	return `hace ${meses} meses`;
}

/** Fecha y hora cortas en la hora de Argentina («08/12/2026 14:35»). */
export function fechaHora(fecha: Date): string {
	return fecha.toLocaleString('es-AR', {
		timeZone: 'America/Argentina/Buenos_Aires',
		day: '2-digit',
		month: '2-digit',
		year: 'numeric',
		hour: '2-digit',
		minute: '2-digit'
	});
}
