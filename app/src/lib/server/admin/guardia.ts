/**
 * Guardia del panel de administración. Las form actions de SvelteKit NO ejecutan los `load` del layout antes
 * de correr, así que el chequeo de `admin/+layout.server.ts` no alcanza: sin esto, cualquier cuenta con sesión
 * podía mandar el formulario a mano (crear un admin, cambiar emails, borrar solicitudes…).
 *
 * Dos barreras: `hooks.server.ts` corta todo `/admin` para quien no es admin (con `accesoAdmin`), y cada archivo
 * de acciones envuelve sus acciones con `soloAdmin` por si algún día cambia el hook.
 * tests/seguridad.test.ts verifica que todas las acciones del panel usen `soloAdmin`.
 */
import { error } from '@sveltejs/kit';

interface ConUsuario {
	usuario: { role: string; dosFactores?: boolean } | null;
}

export const MENSAJE_ACTIVAR_DOS_PASOS =
	'Para usar el panel de administración activá la verificación en dos pasos en «Mi cuenta».';
/** Adónde se manda a un admin que todavía no activó la verificación en dos pasos. */
export const RUTA_ACTIVAR_DOS_PASOS = '/cuenta?activar=dos-pasos#dos-pasos';

export const esRutaAdmin = (ruta: string) => ruta === '/admin' || ruta.startsWith('/admin/');

/**
 * Qué hacer con un pedido a una ruta: seguir, mandar a ingresar, prohibir, o pedirle a un admin que active
 * la verificación en dos pasos (sin ella, una contraseña robada alcanzaría para manejar todo).
 */
export function accesoAdmin(
	ruta: string,
	usuario: ConUsuario['usuario']
): 'sigue' | 'ingresar' | 'prohibido' | 'activar' {
	if (!esRutaAdmin(ruta)) return 'sigue';
	if (!usuario) return 'ingresar';
	if (usuario.role !== 'admin') return 'prohibido';
	return usuario.dosFactores ? 'sigue' : 'activar';
}

export function exigirAdmin(locals: ConUsuario): void {
	if (locals.usuario?.role !== 'admin') error(403, 'Esta sección es solo para administradores.');
	if (!locals.usuario.dosFactores) error(403, MENSAJE_ACTIVAR_DOS_PASOS);
}

/**
 * Envuelve cada acción del panel con `exigirAdmin`. Es genérica y sin restricciones para que el tipo `Actions`
 * de cada página (`export const actions: Actions = soloAdmin({...})`) siga tipando los parámetros.
 */
export function soloAdmin<T extends object>(acciones: T): T {
	type Accion = (e: { locals: ConUsuario }) => unknown;
	return Object.fromEntries(
		Object.entries(acciones as Record<string, Accion>).map(([nombre, accion]) => [
			nombre,
			(e: { locals: ConUsuario }) => {
				exigirAdmin(e.locals);
				return accion(e);
			}
		])
	) as T;
}
