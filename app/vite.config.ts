import { defineConfig } from 'vitest/config';
import adapter from '@sveltejs/adapter-cloudflare';
import { sveltekit } from '@sveltejs/kit/vite';

export default defineConfig({
	plugins: [
		sveltekit({
			compilerOptions: {
				// Fuerza runes en el proyecto (salvo librerías). Se puede quitar con Svelte 6.
				runes: ({ filename }) =>
					filename.split(/[/\\]/).includes('node_modules') ? undefined : true
			},
			adapter: adapter({ platformProxy: { persist: true } })
		})
	],
	test: {
		expect: { requireAssertions: true },
		// Sin caché de módulos en disco: con archivos nuevos quedaba vieja y la primera corrida fallaba
		// («Vitest failed to find the runner» / «reading 'config'»).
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
