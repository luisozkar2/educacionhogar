<!--
	🔑 Claves de corrección. Se muestran plegadas detrás de un botón (lo agrega static/js/plataforma.js,
	como hacía la plantilla original). En 8.º viene el HTML completo (con su h2); en primaria se arma con las claves.
-->
<script lang="ts">
	import type { Evaluacion } from '#lib/server/consultas.ts';
	import { EMOJI_EVALUACION } from '#lib/textos.ts';
	import Html from './Html.svelte';

	let {
		html = null,
		evaluaciones = [],
		estilo
	}: { html?: string | null; evaluaciones?: Evaluacion[]; estilo: string } = $props();
</script>

<section id="claves" class="level2 claves" style={estilo}>
	{#if html}
		<Html {html} />
	{:else}
		<h2 class="claves">🔑 Claves de corrección (para el adulto que acompaña)</h2>
		<p>
			En las preguntas abiertas hay más de una respuesta posible: se valora que el chico explique
			con sus palabras y use lo que estudió. Las evaluaciones son una oportunidad para ver qué hay
			que repasar, no solo para poner una nota.
		</p>
		{#each evaluaciones as ev (ev.id)}
			<h3>{EMOJI_EVALUACION[ev.tipo] ?? '📝'} {ev.titulo}</h3>
			<ol>
				{#each ev.claves ?? [] as c, i (i)}<li><Html html={c} /></li>{/each}
			</ol>
		{/each}
	{/if}
</section>
