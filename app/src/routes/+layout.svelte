<script lang="ts">
	import { page } from '$app/state';
	import UsuarioConectado from '#lib/componentes/UsuarioConectado.svelte';
	import type { LayoutProps } from './$types';

	let { data, children }: LayoutProps = $props();
	// El panel de administración lo muestra en su barra y la portada, dentro de su menú.
	const mostrar = $derived(
		data.conectado && page.url.pathname !== '/' && !page.url.pathname.startsWith('/admin')
	);
</script>

{#if mostrar && data.conectado}<UsuarioConectado {...data.conectado} />{/if}
{@render children()}
