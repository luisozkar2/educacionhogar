/**
 * Límite de intentos para los formularios públicos (fuerza bruta de contraseñas, spam de solicitudes y de mails).
 * Usa el Rate Limiting de Workers (bindings `ratelimits` en wrangler.jsonc). Los contadores son por ubicación de
 * Cloudflare y aproximados: alcanza para frenar ataques automáticos, no para contar exacto.
 * El limitador de Better Auth no sirve acá: vive en la memoria de cada instancia y no ve las llamadas que la app
 * hace desde el servidor (los formularios llaman a `auth().api` directamente).
 */

export interface Limitador {
	limit(opciones: { key: string }): Promise<{ success: boolean }>;
}

export interface Limitadores {
	LIMITE_INGRESO?: Limitador;
	LIMITE_IP?: Limitador;
	LIMITE_MAILS?: Limitador;
}

type Regla = { limitador: keyof Limitadores; clave: (ip: string, email: string) => string };

/** Qué contadores suma cada formulario (solo POST). */
const REGLAS: Record<string, Regla[]> = {
	'/ingresar': [
		{ limitador: 'LIMITE_INGRESO', clave: (ip, email) => `ingreso:${ip}:${email}` },
		{ limitador: 'LIMITE_IP', clave: (ip) => `ip:${ip}` }
	],
	// código de la verificación en dos pasos (Better Auth además corta a los 5 intentos por ingreso)
	'/ingresar/codigo': [
		{ limitador: 'LIMITE_INGRESO', clave: (ip) => `codigo:${ip}` },
		{ limitador: 'LIMITE_IP', clave: (ip) => `ip:${ip}` }
	],
	'/restablecer': [
		{ limitador: 'LIMITE_INGRESO', clave: (ip) => `restablecer:${ip}` },
		{ limitador: 'LIMITE_IP', clave: (ip) => `ip:${ip}` }
	],
	'/olvide': [
		{ limitador: 'LIMITE_MAILS', clave: (ip) => `olvide:${ip}` },
		{ limitador: 'LIMITE_IP', clave: (ip) => `ip:${ip}` }
	],
	'/registrarse': [
		{ limitador: 'LIMITE_MAILS', clave: (ip) => `registro:${ip}` },
		{ limitador: 'LIMITE_IP', clave: (ip) => `ip:${ip}` }
	],
	'/cuenta': [{ limitador: 'LIMITE_IP', clave: (ip) => `ip:${ip}` }]
};

export const tieneLimite = (metodo: string, ruta: string) => metodo === 'POST' && ruta in REGLAS;

/**
 * `true` si el pedido puede seguir. Lee el email de una copia del cuerpo (el original queda para la acción).
 * Sin bindings (tests, scripts) no limita.
 */
export async function dentroDelLimite(request: Request, ruta: string, lim: Limitadores) {
	if (!tieneLimite(request.method, ruta)) return true;
	const ip = request.headers.get('cf-connecting-ip') ?? 'local';
	let email = '';
	if (ruta === '/ingresar') {
		try {
			const f = await request.clone().formData();
			const v = f.get('email');
			email = typeof v === 'string' ? v.trim().toLowerCase().slice(0, 200) : '';
		} catch {
			// cuerpo que no es un formulario: cuenta igual por IP
		}
	}
	for (const r of REGLAS[ruta]) {
		const l = lim[r.limitador];
		if (l && !(await l.limit({ key: r.clave(ip, email) })).success) return false;
	}
	return true;
}

export const PAGINA_DEMASIADOS = `<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Esperá un momento · Educación Libre</title><body style="font-family:system-ui,sans-serif;max-width:560px;margin:15vh auto;padding:0 20px;color:#1d2233"><h1>⏳ Probaste muchas veces</h1><p>Por seguridad, esperá un minuto y volvé a intentar.</p><p><a href="/ingresar">Volver a ingresar</a> · <a href="/">Inicio</a></p></body></html>`;
