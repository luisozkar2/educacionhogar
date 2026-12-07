import { isAPIError } from 'better-auth/api';

/** Mensaje para la persona a partir de un error de Better Auth (o null si no es de Better Auth). */
export function mensajeDeError(e: unknown): string | null {
	if (!isAPIError(e)) return null;
	const codigo = (e.body as { code?: string } | undefined)?.code ?? '';
	switch (codigo) {
		case 'BANNED_USER':
			return 'Tu cuenta está dada de baja. Si creés que es un error, escribinos.';
		case 'INVALID_EMAIL_OR_PASSWORD':
		case 'INVALID_EMAIL':
		case 'INVALID_PASSWORD':
		case 'CREDENTIAL_ACCOUNT_NOT_FOUND':
			return 'Email o contraseña incorrectos.';
		case 'PASSWORD_TOO_SHORT':
			return 'La contraseña tiene que tener al menos 8 caracteres.';
		case 'PASSWORD_TOO_LONG':
			return 'La contraseña es demasiado larga.';
		case 'INVALID_TOKEN':
			return 'El enlace para cambiar la contraseña venció o ya se usó. Pedí uno nuevo.';
		default:
			return 'No se pudo completar. Probá de nuevo en un rato.';
	}
}

/** Destino interno después de ingresar: solo rutas del sitio (evita redirigir a otro dominio). */
export function destinoSeguro(volver: string | null): string {
	if (!volver || !volver.startsWith('/') || volver.startsWith('//') || volver.startsWith('/\\'))
		return '/';
	if (/^\/(ingresar|salir|api\/)/.test(volver)) return '/';
	return volver;
}
