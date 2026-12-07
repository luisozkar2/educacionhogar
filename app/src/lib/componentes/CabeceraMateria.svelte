<!-- Portada de la materia (header.hero): chip, título, bajada, fuentes (primaria) y números. -->
<script lang="ts">
	import type { Grado, Materia } from '#lib/server/consultas.ts';

	let { m, grado }: { m: Materia; grado: Grado } = $props();
	const fuentes = $derived(
		m.formato === 'primaria' && m.nombre !== 'Inglés' ? grado.fuentes : null
	);
</script>

<header class="hero" id="top">
	<div class="deco">{m.deco}</div>
	<div class="wrap">
		<span class="chip">{m.chip}</span>
		<h1>{m.heroH1}</h1>
		<p>{m.heroP}</p>
		{#if fuentes}<p class="fuentes">📚 {fuentes}</p>{/if}
		<div class="stats">
			{#each m.stats ?? [] as st, i (i)}<div><b>{st.n}</b>{st.texto}</div>{/each}
		</div>
	</div>
</header>
