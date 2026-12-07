import { isAPIError } from 'better-auth/api';
import { MENSAJE_DESHABILITADA, MENSAJE_PENDIENTE } from './crear';

/** Mensaje para la persona a partir de un error de Better Auth (o null si no es de Better Auth). */
export function mensajeDeError(e: unknown): string | null {
	if (!isAPIError(e)) return null;
	const codigo = (e.body as { code?: string } | undefined)?.code ?? '';
	switch (codigo) {
		case 'BANNED_USER':
			return MENSAJE_DESHABILITADA;
		case 'CUENTA_PENDIENTE':
			return MENSAJE_PENDIENTE;
		case 'INVALID_EMAIL_OR_PASSWORD':
		case 'INVALID_EMAIL':
		case 'INVALID_PASSWORD':
		case 'CREDENTIAL_ACCOUNT_NOT_FOUND':
			return 'Email o contraseña incorrectos.';
		case 'PASSWORD_TOO_SHORT':
			return 'La contraseña tiene que tener al menos 8 caracteres.';
		case 'PASSWORD_TOO_LONG':
			return 'La contraseña es demasiado larga.';
		case 'INVALID_CODE':
			return 'El código no es correcto. Fijate que sea el de «Educación Libre» y que la hora del celular esté bien.';
		case 'INVALID_BACKUP_CODE':
			return 'Ese código de respaldo no es válido (cada uno sirve una sola vez).';
		case 'INVALID_TWO_FACTOR_COOKIE':
			return 'Pasó demasiado tiempo o ya se usó este ingreso. Volvé a escribir tu email y contraseña.';
		case 'TOO_MANY_ATTEMPTS_REQUEST_NEW_CODE':
		case 'ACCOUNT_TEMPORARILY_LOCKED':
			return 'Demasiados códigos incorrectos. Esperá unos minutos y volvé a ingresar.';
		case 'TOTP_ALREADY_ENABLED':
			return 'La verificación en dos pasos ya está activada.';
		case 'TOTP_NOT_ENABLED':
		case 'TWO_FACTOR_NOT_ENABLED':
			return 'La verificación en dos pasos no está activada.';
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
