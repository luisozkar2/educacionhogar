<script lang="ts">
	import Plataforma from '#lib/componentes/Plataforma.svelte';
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();
</script>

<Plataforma d={data.d} hechas={data.hechas} semana={data.n} />
