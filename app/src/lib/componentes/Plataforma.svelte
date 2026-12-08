<!--
	Página de una materia («plataforma»): la misma estructura y las mismas clases que las páginas del sitio original,
	con la variante de primaria (letra más grande y paleta alegre) cuando el formato es «primaria».
	El comportamiento (menú en el celular, progreso, menú activo, claves plegables, descargar todo, miniaturas diferidas
	y fotos que no cargan) está en static/js/plataforma.js: estas páginas se renderizan solo en el servidor.
	Sin `semana` es el índice (introducción, tarjetas de las semanas y claves); con `semana`, la página de esa
	semana (con su evaluación, el botón para marcarla y la navegación a la anterior y la siguiente).
	Igual en primaria y en 8.º.
-->
<script lang="ts">
	import '#lib/estilos/plataforma.css';
	import '#lib/estilos/primaria.css';
	import '#lib/estilos/seguimiento.css';
	import '#lib/estilos/semanas.css';
	import type { MateriaCompleta } from '#lib/server/consultas.ts';
	import { dondeEscribir, estiloUnidad } from '#lib/textos.ts';
	import CabeceraMateria from './CabeceraMateria.svelte';
	import Claves from './Claves.svelte';
	import Descargas from './Descargas.svelte';
	import Html from './Html.svelte';
	import Evaluacion from './Evaluacion.svelte';
	import IntroPrimaria from './IntroPrimaria.svelte';
	import MarcarSemana from './MarcarSemana.svelte';
	import MenuLateral from './MenuLateral.svelte';
	import Semana from './Semana.svelte';
	import Unidad from './Unidad.svelte';
	import { urlMateria, urlSemana } from '#lib/rutas.ts';

	// hechas: ids de las semanas marcadas como hechas, o null si el grado no tiene seguimiento.
	// semana: número de la semana de esta página; null en el índice de la materia.
	let {
		d,
		hechas = null,
		semana = null
	}: { d: MateriaCompleta; hechas?: string[] | null; semana?: number | null } = $props();
	const marcadas = $derived(hechas ? new Set(hechas) : null);
	const m = $derived(d.materia);
	const primaria = $derived(m.formato === 'primaria');
	const donde = $derived(dondeEscribir(d.grado.cuaderno));
	const paleta = $derived(
		(m.paleta ?? []).map(([c, s], i) => `--u${i + 1}:${c};--u${i + 1}s:${s}`).join(';')
	);
	const base = $derived(urlMateria(d.grado.nivelId, d.grado.id, m.clave));
	const i = $derived(semana === null ? -1 : d.semanas.findIndex((x) => x.n === semana));
	const sem = $derived(i >= 0 ? d.semanas[i] : null);
	const anterior = $derived(i > 0 ? d.semanas[i - 1] : null);
	const siguiente = $derived(i >= 0 && i < d.semanas.length - 1 ? d.semanas[i + 1] : null);
	const unidad = $derived(sem ? d.unidades.find((u) => u.id === sem.unidadId) : undefined);
	const evs = $derived(sem ? d.evaluaciones.filter((e) => e.despuesDeSemana === sem.n) : []);
	const tituloPagina = $derived(
		sem
			? `${m.palabraSemana} ${sem.n} · ${sem.titulo} · ${m.titulo} · ${d.grado.nombre}`
			: primaria
				? `${m.titulo} · ${d.grado.nombre}`
				: `${m.titulo} · ${m.heroH1}`
	);
</script>

<svelte:head>
	<title>{tituloPagina}</title>
	<script src="/js/plataforma.js" defer></script>
	{#if marcadas}<script src="/js/seguimiento.js" defer></script>{/if}
</svelte:head>

<div class="plataforma" class:primaria style={paleta}>
	<button id="burger" aria-label="Menú">☰</button>
	<div id="mtop">{m.icono} {m.titulo}</div>
	<div id="progress"><div></div></div>
	<MenuLateral {d} {marcadas} paginas={{ base, actual: semana }} />
	<main>
		{#if sem}
			{@const color = unidad?.color ?? 'u1'}
			{@const estilo = estiloUnidad(color)}
			<div class="wrap pagina-semana" id="top">
				<p class="migas">
					<a href={base}>{m.icono} {m.titulo}</a> ›
					{#if unidad}<a href="{base}#{unidad.ancla}">
							{primaria ? `Unidad ${unidad.n} · ${unidad.titulo}` : unidad.titulo}
						</a>{/if}
				</p>
				<section id={unidad?.ancla} class="level1 unidad" data-color={color}>
					<Semana
						s={sem}
						formato={m.formato}
						palabra={m.palabraSemana}
						anchos={m.cuadroAnchos}
						{donde}
						evaluacion={evs[0]}
						{estilo}
						hecha={marcadas ? marcadas.has(sem.id) : null}
					/>
					{#each evs as ev (ev.id)}
						<Evaluacion {ev} materia={m.nombre} grado={d.grado.nombre} {donde} {estilo} />
					{/each}
					{#if marcadas}<MarcarSemana semana={sem.id} hecha={marcadas.has(sem.id)} />{/if}
				</section>
				<nav class="entre-semanas" aria-label="Otras semanas">
					{#if anterior}
						<a class="anterior" href={urlSemana(base, anterior.n)}>
							<small>← Anterior</small>{m.palabraSemana}
							{anterior.n} · {anterior.titulo}
						</a>
					{:else}<span></span>{/if}
					<a class="indice" href="{base}#semana-{sem.n}">Todas las semanas</a>
					{#if siguiente}
						<a class="siguiente" href={urlSemana(base, siguiente.n)}>
							<small>Siguiente →</small>{m.palabraSemana}
							{siguiente.n} · {siguiente.titulo}
						</a>
					{:else}<span></span>{/if}
				</nav>
			</div>
		{:else}
			<CabeceraMateria {m} grado={d.grado} />
			<div class="wrap">
				{#if primaria}
					<IntroPrimaria {d} />
				{:else}
					<section id="intro" class="level2">
						<h2>{m.bienvenida}</h2>
						<Html html={m.introHtml} />
						<Descargas descargas={d.descargas} texto={m.descargasTexto} formato="octavo" />
					</section>
				{/if}
				{#each d.unidades as u (u.id)}
					<Unidad
						{u}
						semanas={d.semanas.filter((s) => s.unidadId === u.id)}
						evaluaciones={d.evaluaciones}
						formato={m.formato}
						palabra={m.palabraSemana}
						anchos={m.cuadroAnchos}
						{donde}
						materia={m.nombre}
						grado={d.grado.nombre}
						clavesHtml={m.clavesHtml}
						{marcadas}
						{base}
					/>
				{/each}
				{#if primaria}
					{#if m.anexo}
						{@const color = `u${m.anexo.color ?? 3}`}
						<section id={m.anexo.id} class="level1 unidad" data-color={color}>
							<h1 class="unidad" data-color={color}>{m.anexo.titulo}</h1>
							<blockquote><p><em>{m.anexo.resumen}</em></p></blockquote>
							<Html html={m.anexo.html} />
						</section>
					{/if}
					<section id="final" class="level1 unidad" data-color="u5">
						<h1 class="unidad" data-color="u5">{m.finalTitulo}</h1>
						<blockquote>
							<p><em>Respuestas esperadas de las evaluaciones, para el adulto que acompaña.</em></p>
						</blockquote>
						<Claves evaluaciones={d.evaluaciones} estilo={estiloUnidad('u5')} />
					</section>
				{/if}
			</div>
		{/if}
	</main>
	<a class="arriba" href="#top" title="Volver arriba">↑</a>
</div>
