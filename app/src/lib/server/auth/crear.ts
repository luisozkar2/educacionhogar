/**
 * Configuración de Better Auth: email y contraseña (sin registro abierto: las cuentas las crea el admin),
 * hash PBKDF2 de WebCrypto, plugin admin con los cuatro roles, y reseteo de contraseña por mail.
 * No depende de SvelteKit ni de cloudflare:workers, para poder usarla en tests y scripts.
 */
import { betterAuth, type BetterAuthPlugin } from 'better-auth';
import { drizzleAdapter } from 'better-auth/adapters/drizzle';
import { admin } from 'better-auth/plugins';
import { createAccessControl } from 'better-auth/plugins/access';
import { adminAc, defaultStatements } from 'better-auth/plugins/admin/access';
import type { Db } from '../db/cliente';
import { account, session, user, verification } from '../db/schema';
import type { Mailer } from '../mail';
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

export function crearAuth({ db, secreto, url, mailer, plugins = [] }: OpcionesAuth) {
	return betterAuth({
		appName: 'Educación Libre',
		secret: secreto,
		baseURL: url,
		basePath: '/api/auth',
		database: drizzleAdapter(db, {
			provider: 'sqlite',
			schema: { user, session, account, verification },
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
				role: { type: 'string', required: false, defaultValue: 'familia', input: false }
			}
		},
		plugins: [
			admin({
				ac,
				roles: rolesAuth,
				defaultRole: 'familia',
				adminRoles: ['admin'],
				bannedUserMessage: 'Tu cuenta está dada de baja. Si creés que es un error, escribinos.'
			}),
			...plugins
		]
	});
}

export type Auth = ReturnType<typeof crearAuth>;
