/**
 * Configuración de Better Auth: email y contraseña (sin el registro de Better Auth: las cuentas las crea el admin
 * o se piden en /registrarse y quedan «pendientes» hasta que un admin las aprueba),
 * hash PBKDF2 de WebCrypto, plugin admin con los cuatro roles, verificación en dos pasos (obligatoria para admins)
 * y reseteo de contraseña por mail.
 * No depende de SvelteKit ni de cloudflare:workers, para poder usarla en tests y scripts.
 */
import { betterAuth, type BetterAuthPlugin } from 'better-auth';
import { APIError } from 'better-auth/api';
import { eq } from 'drizzle-orm';
import { drizzleAdapter } from 'better-auth/adapters/drizzle';
import { admin, twoFactor as dosFactores } from 'better-auth/plugins';
import { createAccessControl } from 'better-auth/plugins/access';
import { adminAc, defaultStatements } from 'better-auth/plugins/admin/access';
import type { Db } from '../db/cliente';
import { account, session, twoFactor, user, verification } from '../db/schema';
import type { Mailer } from '../mail';
import { CONFIANZA_SEGUNDOS } from './confianza';
import { hashear, verificar } from './hash';

const ac = createAccessControl(defaultStatements);

/** Roles: solo admin administra usuarios; los demás no tienen permisos sobre el plugin. */
export const rolesAuth = {
	admin: adminAc,
	docente: ac.newRole({ user: [], session: [] }),
	familia: ac.newRole({ user: [], session: [] }),
	alumno: ac.newRole({ user: [], session: [] })
};

export interface OpcionesAuth {
	db: Db;
	secreto: string;
	url: string;
	mailer: Mailer;
	/** Plugins extra (en la app: sveltekitCookies, para que las form actions dejen la cookie de sesión). */
	plugins?: BetterAuthPlugin[];
}

export const DIAS_SESION = 30;
export const MENSAJE_DESHABILITADA =
	'Tu cuenta está deshabilitada. Si creés que es un error, escribinos.';
export const MENSAJE_PENDIENTE =
	'Tu cuenta todavía no fue aprobada. Te avisamos por mail cuando esté lista.';

export function crearAuth({ db, secreto, url, mailer, plugins = [] }: OpcionesAuth) {
	return betterAuth({
		appName: 'Educación Libre',
		secret: secreto,
		baseURL: url,
		basePath: '/api/auth',
		database: drizzleAdapter(db, {
			provider: 'sqlite',
			schema: { user, session, account, verification, twoFactor },
			transaction: false // D1 no tiene transacciones interactivas
		}),
		emailAndPassword: {
			enabled: true,
			disableSignUp: true,
			minPasswordLength: 8,
			password: { hash: hashear, verify: verificar },
			revokeSessionsOnPasswordReset: true,
			resetPasswordTokenExpiresIn: 60 * 60,
			sendResetPassword: async ({ user: u, url: enlace }) => {
				await mailer.enviar({
					para: u.email,
					asunto: 'Cambiar tu contraseña · Educación Libre',
					texto: [
						`Hola, ${u.name}:`,
						'',
						'Pediste cambiar la contraseña de Educación Libre. Entrá a este enlace para elegir una nueva (vale por una hora):',
						enlace,
						'',
						'Si no fuiste vos, ignorá este mensaje: tu contraseña sigue igual.'
					].join('\n')
				});
			}
		},
		session: {
			expiresIn: 60 * 60 * 24 * DIAS_SESION,
			updateAge: 60 * 60 * 24
		},
		user: {
			additionalFields: {
				role: { type: 'string', required: false, defaultValue: 'familia', input: false },
				apellido: { type: 'string', required: false, input: false },
				celular: { type: 'string', required: false, input: false },
				estado: { type: 'string', required: false, defaultValue: 'activa', input: false }
			}
		},
		databaseHooks: {
			session: {
				create: {
					// Las cuentas que se registraron solas no entran hasta que un admin las apruebe.
					before: async (s) => {
						const [u] = await db
							.select({ estado: user.estado })
							.from(user)
							.where(eq(user.id, s.userId));
						if (u?.estado === 'pendiente')
							throw new APIError('FORBIDDEN', {
								code: 'CUENTA_PENDIENTE',
								message: MENSAJE_PENDIENTE
							});
					}
				}
			}
		},
		plugins: [
			admin({
				ac,
				roles: rolesAuth,
				defaultRole: 'familia',
				adminRoles: ['admin'],
				bannedUserMessage: MENSAJE_DESHABILITADA
			}),
			// Verificación en dos pasos con app de autenticación (TOTP, 6 dígitos cada 30 s) y 10 códigos de
			// respaldo. Obligatoria para el rol admin (lo exige hooks.server.ts); se activa en /cuenta.
			dosFactores({ issuer: 'Educación Libre', trustDeviceMaxAge: CONFIANZA_SEGUNDOS }),
			...plugins
		]
	});
}

export type Auth = ReturnType<typeof crearAuth>;
