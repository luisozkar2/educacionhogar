<!--
	Menú lateral (nav#side): marca, materia, introducción, unidades, semanas, evaluaciones y claves.
	Con `paginas` cada semana es su propia página: las semanas llevan a semana-N y el resto de los enlaces,
	al índice de la materia. Sin `paginas` todo son anclas de la misma página.
-->
<script lang="ts">
	import type { MateriaCompleta } from '#lib/server/consultas.ts';
	import { urlSemana } from '#lib/rutas.ts';
	import { EMOJI_EVALUACION } from '#lib/textos.ts';

	let {
		d,
		marcadas = null,
		paginas = null
	}: {
		d: MateriaCompleta;
		marcadas?: Set<string> | null;
		/** base: URL del índice de la materia; actual: semana de esta página (null en el índice) */
		paginas?: { base: string; actual: number | null } | null;
	} = $props();
	/** Ancla del índice: en el índice queda «#x»; desde una semana, «<base>#x». */
	const enIndice = (ancla: string) =>
		paginas && paginas.actual !== null ? `${paginas.base}#${ancla}` : `#${ancla}`;
	const aSemana = (n: number, ancla?: string) =>
		paginas ? `${urlSemana(paginas.base, n)}${ancla ? `#${ancla}` : ''}` : `#${ancla ?? `s${n}`}`;
	const cuantas = $derived(marcadas ? d.semanas.filter((s) => marcadas.has(s.id)).length : 0);
	const m = $derived(d.materia);
	const primaria = $derived(m.formato === 'primaria');
	const semanasDe = (u: string) => d.semanas.filter((s) => s.unidadId === u);
	const evalsDespues = (n: number) => d.evaluaciones.filter((e) => e.despuesDeSemana === n);
	const textoEval = (e: MateriaCompleta['evaluaciones'][number]) =>
		primaria ? `${EMOJI_EVALUACION[e.tipo] ?? '📝'} ${e.titulo}` : (e.tituloMenu ?? e.titulo);
	// en 8.º, si el título del menú es distinto, quedó en semana.tema
	const textoSemana = (s: MateriaCompleta['semanas'][number]) =>
		primaria ? s.titulo : (s.tema ?? s.titulo);
	const tituloClaves = $derived(
		(m.clavesHtml?.match(/<h2[^>]*>([\s\S]*?)<\/h2>/)?.[1] ?? '')
			.replace(/<[^>]+>/g, '')
			.replace(/\s+/g, ' ')
			.trim()
	);
</script>

<nav id="side">
	<a class="marca" href="/"><img src="/logo-blanco.svg" alt="" />Educación Libre</a>
	<div class="logo">
		<span>{m.icono}</span>
		<div><b>{m.nombre}</b><small>{m.subtitulo}</small></div>
	</div>
	{#if marcadas}
		<div class="avance" data-total={d.semanas.length}>
			✅ <b>{cuantas}</b> de {d.semanas.length} semanas hechas
		</div>
	{/if}
	{#if primaria}
		<a href="/primaria/{d.grado.id}">🎒 Materias de {d.grado.nombre}</a>
	{:else}
		<a href="/secundaria/{d.grado.id}">📚 Todas las materias</a>
	{/if}
	<a href={enIndice('top')}>⬆️ Portada</a>
	<a class="nav-s nav-x" href={enIndice('intro')}>{primaria ? '¡Bienvenido!' : m.bienvenida}</a>
	<a class="nav-s nav-x" href={enIndice('descargas')}>📥 Descargar bibliografía</a>
	{#each d.unidades as u (u.id)}
		<a class="nav-u" href={enIndice(u.ancla)}>
			{#if u.etiqueta}<b>{u.etiqueta}</b>
			{/if}{u.corto}
		</a>
		{#each semanasDe(u.id) as s (s.id)}
			<a
				class="nav-s"
				class:hecha={marcadas?.has(s.id)}
				class:on={paginas?.actual === s.n}
				aria-current={paginas?.actual === s.n ? 'page' : undefined}
				data-semana={s.id}
				href={aSemana(s.n)}
			>
				<i>{s.n}</i>{textoSemana(s)}
			</a>
			{#each evalsDespues(s.n) as e (e.id)}<a class="nav-s nav-x" href={aSemana(s.n, e.ancla)}>
					{textoEval(e)}
				</a>{/each}
		{/each}
		{#if u.ancla === 'final'}
			{#each d.evaluaciones.filter((e) => e.despuesDeSemana === null) as e (e.id)}
				<a class="nav-s nav-x" href={enIndice(e.ancla)}>{textoEval(e)}</a>
			{/each}
			{#if m.clavesHtml}<a class="nav-s nav-x" href={enIndice('claves')}>{tituloClaves}</a>{/if}
		{/if}
	{/each}
	{#if primaria}
		{#if m.anexo}
			<a class="nav-u" href={enIndice(m.anexo.id)}>{m.anexo.corto}</a>
			{#each m.anexo.nav ?? [] as [id, t] (id)}<a class="nav-s nav-x" href={enIndice(id)}>
					{t}
				</a>{/each}
		{/if}
		<a class="nav-u" href={enIndice('final')}>Claves de corrección</a>
		<a class="nav-s nav-x" href={enIndice('claves')}>🔑 Claves (para el adulto)</a>
	{/if}
</nav>
