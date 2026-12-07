<!--
	Página de una materia («plataforma»): la misma estructura y las mismas clases que las páginas del sitio original,
	con la variante de primaria (letra más grande y paleta alegre) cuando el formato es «primaria».
	El comportamiento (menú en el celular, progreso, menú activo, claves plegables, descargar todo, miniaturas diferidas
	y fotos que no cargan) está en static/js/plataforma.js: estas páginas se renderizan solo en el servidor.
-->
<script lang="ts">
	import '#lib/estilos/plataforma.css';
	import '#lib/estilos/primaria.css';
	import '#lib/estilos/seguimiento.css';
	import type { MateriaCompleta } from '#lib/server/consultas.ts';
	import { dondeEscribir, estiloUnidad } from '#lib/textos.ts';
	import CabeceraMateria from './CabeceraMateria.svelte';
	import Claves from './Claves.svelte';
	import Descargas from './Descargas.svelte';
	import Html from './Html.svelte';
	import IntroPrimaria from './IntroPrimaria.svelte';
	import MenuLateral from './MenuLateral.svelte';
	import Unidad from './Unidad.svelte';

	// hechas: ids de las semanas marcadas como hechas, o null si el grado no tiene seguimiento.
	let { d, hechas = null }: { d: MateriaCompleta; hechas?: string[] | null } = $props();
	const marcadas = $derived(hechas ? new Set(hechas) : null);
	const m = $derived(d.materia);
	const primaria = $derived(m.formato === 'primaria');
	const donde = $derived(dondeEscribir(d.grado.cuaderno));
	const paleta = $derived(
		(m.paleta ?? []).map(([c, s], i) => `--u${i + 1}:${c};--u${i + 1}s:${s}`).join(';')
	);
	const tituloPagina = $derived(
		primaria ? `${m.titulo} · ${d.grado.nombre}` : `${m.titulo} · ${m.heroH1}`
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
	<MenuLateral {d} {marcadas} />
	<main>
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
	</main>
	<a class="arriba" href="#top" title="Volver arriba">↑</a>
</div>
