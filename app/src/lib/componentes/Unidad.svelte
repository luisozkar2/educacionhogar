<!--
	Una unidad: título, resumen con versículo y sus semanas, con cada evaluación después de su semana.
	En 8.º, la unidad #final agrega la prueba final y las claves.
-->
<script lang="ts">
	import type { Evaluacion, SemanaCompleta, Unidad } from '#lib/server/consultas.ts';
	import { estiloUnidad } from '#lib/textos.ts';
	import Claves from './Claves.svelte';
	import Evaluacion_ from './Evaluacion.svelte';
	import Html from './Html.svelte';
	import Semana from './Semana.svelte';

	let {
		u,
		semanas,
		evaluaciones,
		formato,
		palabra,
		anchos,
		donde,
		materia,
		grado,
		clavesHtml,
		marcadas = null
	}: {
		u: Unidad;
		semanas: SemanaCompleta[];
		evaluaciones: Evaluacion[];
		formato: 'primaria' | 'octavo';
		palabra: string;
		anchos: string[] | null;
		donde: string;
		materia: string;
		grado: string;
		clavesHtml: string | null;
		marcadas?: Set<string> | null;
	} = $props();

	const estilo = $derived(estiloUnidad(u.color));
	const despuesDe = (n: number) => evaluaciones.filter((e) => e.despuesDeSemana === n);
	const sueltas = $derived(
		u.ancla === 'final' ? evaluaciones.filter((e) => e.despuesDeSemana === null) : []
	);
</script>

<section id={u.ancla} class="level1 unidad" data-color={u.color}>
	<h1 class="unidad" data-color={u.color}>
		{formato === 'primaria' ? `Unidad ${u.n} · ${u.titulo}` : u.titulo}
	</h1>
	<blockquote><Html html={u.resumenHtml} /></blockquote>
	{#each semanas as s (s.id)}
		{@const evs = despuesDe(s.n)}
		<Semana
			{s}
			{formato}
			{palabra}
			{anchos}
			{donde}
			evaluacion={formato === 'primaria' ? evs[0] : undefined}
			{estilo}
			hecha={marcadas ? marcadas.has(s.id) : null}
		/>
		{#each evs as ev (ev.id)}<Evaluacion_ {ev} {materia} {grado} {donde} {estilo} />{/each}
	{/each}
	{#each sueltas as ev (ev.id)}<Evaluacion_ {ev} {materia} {grado} {donde} {estilo} />{/each}
	{#if u.ancla === 'final' && clavesHtml}<Claves html={clavesHtml} {estilo} />{/if}
</section>
