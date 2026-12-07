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
	// En los tests, sin pre-bundling de dependencias: si Vite descubre una nueva en la primera corrida,
	// recarga y el archivo de test falla con «Cannot read properties of undefined (reading 'config')».
	ssr: process.env.VITEST ? { optimizeDeps: { noDiscovery: true, include: [] } } : undefined,
	optimizeDeps: process.env.VITEST ? { noDiscovery: true, include: [] } : undefined,
	test: {
		expect: { requireAssertions: true },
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
