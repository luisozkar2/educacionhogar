import { defineConfig } from 'vitest/config';
import adapter from '@sveltejs/adapter-cloudflare';
import { sveltekit } from '@sveltejs/kit/vite';

// Los tests son TypeScript puro (sin componentes): no cargan el plugin de SvelteKit, que al aparecer
// archivos nuevos en src/ regenera .svelte-kit y reinicia Vite en medio de la corrida
// («Cannot read properties of undefined (reading 'config')» en la primera corrida).
const enTests = Boolean(process.env.VITEST);

export default defineConfig({
	plugins: enTests
		? []
		: [
				sveltekit({
					compilerOptions: {
						// Fuerza runes en el proyecto (salvo librerías). Se puede quitar con Svelte 6.
						runes: ({ filename }) =>
							filename.split(/[/\\]/).includes('node_modules') ? undefined : true
					},
					adapter: adapter({ platformProxy: { persist: true } })
				})
			],
	// El entorno ssr lo arma @cloudflare/vite-plugin y no hereda la exclusión que SvelteKit pone en el
	// cliente: sin esto Vite pre-empaqueta una segunda copia de @sveltejs/kit y los redirect()/error()
	// lanzados por la app no se reconocen (salen como 500 «[object Object]»).
	// En los tests no hace falta (y pre-empaquetar en medio de la corrida la rompe).
	environments: enTests
		? {}
		: {
				ssr: {
					optimizeDeps: {
						exclude: ['@sveltejs/kit'],
						// Pre-empaquetadas al arrancar: si Vite las descubre en medio de un pedido, recarga y ese
						// pedido falla («Cannot read properties of null (reading 'function')»).
						include: [
							'better-auth',
							'better-auth/adapters/drizzle',
							'better-auth/api',
							'better-auth/plugins',
							'better-auth/plugins/access',
							'better-auth/plugins/admin/access',
							'better-auth/svelte-kit',
							'drizzle-orm',
							'drizzle-orm/d1',
							'drizzle-orm/sqlite-core',
							'sanitize-html',
							'valibot'
						]
					}
				}
			},
	test: {
		expect: { requireAssertions: true },
		fsModuleCache: false,
		environment: 'node',
		include: [
			'src/**/*.{test,spec}.ts',
			'tests/**/*.{test,spec}.ts',
			'scripts/**/*.{test,spec}.ts'
		],
		testTimeout: 60_000,
		hookTimeout: 120_000
	}
});
