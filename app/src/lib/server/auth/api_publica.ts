/**
 * Qué parte de la API HTTP de Better Auth (`/api/auth/*`) queda abierta. La app no la usa desde el navegador:
 * ingreso, salida, cambio y reseteo de contraseña pasan por formularios que llaman a `auth().api` en el servidor.
 * Solo hace falta el enlace del mail «Cambiar tu contraseña» (GET /api/auth/reset-password/<token>), que valida
 * el token y redirige a /restablecer.
 */
export function apiAuthPermitida(metodo: string, ruta: string): boolean {
	return (
		(metodo === 'GET' || metodo === 'HEAD') &&
		/^\/api\/auth\/reset-password\/[A-Za-z0-9_-]+$/.test(ruta)
	);
}
