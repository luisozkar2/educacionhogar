<script lang="ts">
	import Tutoras from '#lib/componentes/Tutoras.svelte';
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();
</script>

<svelte:head><title>Staff de tutoras · Planificación 8vo año</title></svelte:head>

<Tutoras tutoras={data.tutoras} whatsapp={data.whatsappGeneral} volver="/secundaria/{data.grado}" />
