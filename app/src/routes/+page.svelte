<script lang="ts">
	import Portada from '#lib/componentes/Portada.svelte';
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();
</script>

<svelte:head><title>Educación Libre</title></svelte:head>

<Portada
	niveles={data.niveles}
	totalMaterias={data.totalMaterias}
	admin={data.admin}
	conectado={data.conectado}
/>
