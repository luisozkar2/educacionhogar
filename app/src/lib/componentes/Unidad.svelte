<!--
	Una unidad: título, resumen con versículo y sus semanas, con cada evaluación después de su semana.
	En 8.º, la unidad #final agrega la prueba final y las claves.
	Con `base` (índice de la materia) muestra una tarjeta por semana que lleva a su página. Cada tarjeta lleva en
	data-anclas las anclas que quedaron en esa semana, para que plataforma.js redirija los enlaces viejos (materia#p1).
-->
<script lang="ts">
	import type { Evaluacion, SemanaCompleta, Unidad } from '#lib/server/consultas.ts';
	import { urlSemana } from '#lib/rutas.ts';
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
		marcadas = null,
		base = null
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
		/** URL de la materia: en vez de las semanas completas, tarjetas con enlace a cada una */
		base?: string | null;
	} = $props();

	const estilo = $derived(estiloUnidad(u.color));
	const despuesDe = (n: number) => evaluaciones.filter((e) => e.despuesDeSemana === n);
	// en 8.º el título de la evaluación ya empieza con su emoji («📝 Prueba · Unidad 1»): se pasa adelante
	const alTerminar = (titulo: string) => {
		const m = /^([^\p{L}\p{N}]+?)\s+(.*)$/u.exec(titulo);
		return m ? `${m[1]} Al terminar: ${m[2]}` : `📝 Al terminar: ${titulo}`;
	};
	const anclasDe = (s: SemanaCompleta) =>
		[`s${s.n}`, ...s.secciones.map((x) => x.ancla), ...despuesDe(s.n).map((e) => e.ancla)]
			.filter(Boolean)
			.join(' ');
	const sueltas = $derived(
		u.ancla === 'final' ? evaluaciones.filter((e) => e.despuesDeSemana === null) : []
	);
</script>

<section id={u.ancla} class="level1 unidad" data-color={u.color}>
	<h1 class="unidad" data-color={u.color}>
		{formato === 'primaria' ? `Unidad ${u.n} · ${u.titulo}` : u.titulo}
	</h1>
	<blockquote><Html html={u.resumenHtml} /></blockquote>
	{#if base}
		<ul class="semanas-indice">
			{#each semanas as s (s.id)}
				{@const ev = despuesDe(s.n)[0]}
				<li
					id="semana-{s.n}"
					class:hecha={marcadas?.has(s.id)}
					style={estilo}
					data-anclas={anclasDe(s)}
				>
					<a href={urlSemana(base, s.n)}>
						<i>{s.n}</i>
						<span>
							<b>{palabra} {s.n} · {s.titulo}</b>
							{#if s.tema}<small>{s.tema}</small>{/if}
							{#if ev}<small class="ev">{alTerminar(ev.titulo)}</small>{/if}
						</span>
						{#if marcadas?.has(s.id)}<span class="marca" title="Semana hecha">✅</span>{/if}
					</a>
				</li>
			{/each}
		</ul>
	{:else}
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
	{/if}
	{#each sueltas as ev (ev.id)}<Evaluacion_ {ev} {materia} {grado} {donde} {estilo} />{/each}
	{#if u.ancla === 'final' && clavesHtml}<Claves html={clavesHtml} {estilo} />{/if}
</section>
