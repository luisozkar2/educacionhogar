<!--
	Evaluación o prueba. Primaria: hoja con nombre y fecha, y consignas (como evaluacion() de generar.py).
	8.º: el cuerpo de la prueba tal como está en el original.
-->
<script lang="ts">
	import type { Evaluacion } from '#lib/server/consultas.ts';
	import { EMOJI_EVALUACION } from '#lib/textos.ts';
	import Html from './Html.svelte';

	let {
		ev,
		materia,
		grado,
		donde,
		estilo
	}: { ev: Evaluacion; materia: string; grado: string; donde: string; estilo: string } = $props();
</script>

<section id={ev.ancla} class="level2 prueba" style={estilo}>
	{#if ev.html !== null}
		<h2 class="prueba">{ev.titulo}</h2>
		<Html html={ev.html} />
	{:else}
		<h2 class="prueba">
			{EMOJI_EVALUACION[ev.tipo] ?? '📝'}
			{ev.titulo} · Semanas {ev.semanaDesde} a {ev.semanaHasta}
		</h2>
		<p class="hoja">
			<span>{materia} · {grado}</span><span>Nombre: ______________________</span><span>
				Fecha: ________
			</span>
		</p>
		<p>Resolvé en {donde}, con letra clara. Leé cada consigna dos veces antes de responder.</p>
		<ol>
			{#each ev.consignas ?? [] as c, i (i)}<li><Html html={c} /></li>{/each}
		</ol>
	{/if}
</section>
