/** Contraseñas iniciales y emails de alumnos sin correo (panel de administración). */

// Sin letras ni números que se confundan al dictarlos o copiarlos (0/O, 1/l/I).
const LETRAS = 'abcdefghjkmnpqrstuvwxyz';
const DIGITOS = '23456789';

function azar(n: number): number {
	const max = Math.floor(0x1_0000_0000 / n) * n; // sin sesgo de módulo
	const b = new Uint32Array(1);
	do crypto.getRandomValues(b);
	while (b[0] >= max);
	return b[0] % n;
}

/** Contraseña para entregar: «Abcd-efgh-2345» (14 caracteres, ~60 bits). */
export function generarClave(): string {
	const parte = (n: number, alfabeto: string) =>
		Array.from({ length: n }, () => alfabeto[azar(alfabeto.length)]).join('');
	const p1 = parte(4, LETRAS);
	return `${p1[0].toUpperCase()}${p1.slice(1)}-${parte(4, LETRAS)}-${parte(4, DIGITOS)}`;
}

/** Dominio reservado (RFC 2606): nunca recibe mails. */
export const DOMINIO_SIN_EMAIL = 'alumnos.educacionhogar.invalid';

export function sinEmailReal(email: string): boolean {
	return email.endsWith('@' + DOMINIO_SIN_EMAIL);
}

/** «Juana Pérez» → «juana.perez.7k3m@alumnos.educacionhogar.invalid» (el sufijo evita choques). */
export function emailDeAlumno(nombre: string): string {
	const base =
		nombre
			.normalize('NFD')
			.replace(/[̀-ͯ]/g, '')
			.toLowerCase()
			.replace(/[^a-z0-9]+/g, '.')
			.replace(/^\.+|\.+$/g, '')
			.slice(0, 40) || 'alumno';
	const sufijo = Array.from({ length: 4 }, () => (LETRAS + DIGITOS)[azar(31)]).join('');
	return `${base}.${sufijo}@${DOMINIO_SIN_EMAIL}`;
}

export function emailValido(email: string): boolean {
	return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) && email.length <= 254;
}
