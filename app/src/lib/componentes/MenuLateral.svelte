<!-- Menú lateral (nav#side): marca, materia, introducción, unidades, semanas, evaluaciones y claves. -->
<script lang="ts">
	import type { MateriaCompleta } from '#lib/server/consultas.ts';
	import { EMOJI_EVALUACION } from '#lib/textos.ts';

	let { d, marcadas = null }: { d: MateriaCompleta; marcadas?: Set<string> | null } = $props();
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
	<a href="#top">⬆️ Portada</a>
	<a class="nav-s nav-x" href="#intro">{primaria ? '¡Bienvenido!' : m.bienvenida}</a>
	<a class="nav-s nav-x" href="#descargas">📥 Descargar bibliografía</a>
	{#each d.unidades as u (u.id)}
		<a class="nav-u" href="#{u.ancla}">
			{#if u.etiqueta}<b>{u.etiqueta}</b>
			{/if}{u.corto}
		</a>
		{#each semanasDe(u.id) as s (s.id)}
			<a class="nav-s" class:hecha={marcadas?.has(s.id)} href="#s{s.n}">
				<i>{s.n}</i>{textoSemana(s)}
			</a>
			{#each evalsDespues(s.n) as e (e.id)}<a class="nav-s nav-x" href="#{e.ancla}">
					{textoEval(e)}
				</a>{/each}
		{/each}
		{#if u.ancla === 'final'}
			{#each d.evaluaciones.filter((e) => e.despuesDeSemana === null) as e (e.id)}
				<a class="nav-s nav-x" href="#{e.ancla}">{textoEval(e)}</a>
			{/each}
			{#if m.clavesHtml}<a class="nav-s nav-x" href="#claves">{tituloClaves}</a>{/if}
		{/if}
	{/each}
	{#if primaria}
		{#if m.anexo}
			<a class="nav-u" href="#{m.anexo.id}">{m.anexo.corto}</a>
			{#each m.anexo.nav ?? [] as [id, t] (id)}<a class="nav-s nav-x" href="#{id}">{t}</a>{/each}
		{/if}
		<a class="nav-u" href="#final">Claves de corrección</a>
		<a class="nav-s nav-x" href="#claves">🔑 Claves (para el adulto)</a>
	{/if}
</nav>
