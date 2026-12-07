<!-- 📖 Para leer (primaria): imagen de Commons, párrafos, «Para recordar» y páginas del libro. Como semana() de generar.py. -->
<script lang="ts">
	import type { Libro } from '#lib/libros.ts';
	import Html from './Html.svelte';
	import Libros from './Libros.svelte';
	import ParaRecordar from './ParaRecordar.svelte';

	let {
		n,
		imagen,
		leer,
		recordar,
		libros
	}: {
		n: number;
		imagen: { archivo: string; alt: string; pie: string } | null;
		leer: string[];
		recordar: string[] | null;
		libros: { libro: Libro; desde: number; hasta: number }[];
	} = $props();

	// urllib.parse.quote de Python: codifica todo salvo letras, números, _.-~ y la barra
	const quote = (s: string) =>
		encodeURIComponent(s)
			.replace(/%2F/g, '/')
			.replace(/[!'()*]/g, (c) => '%' + c.charCodeAt(0).toString(16).toUpperCase());
	const src = $derived(
		imagen
			? `https://commons.wikimedia.org/wiki/Special:FilePath/${quote(imagen.archivo.replaceAll(' ', '_'))}?width=900`
			: ''
	);
</script>

<section id="para-leer-s{n}" class="level3">
	<h3>📖 Para leer</h3>
	{#if imagen}
		<figure class="foto">
			<div class="foto-marco">
				<img loading="lazy" {src} alt={imagen.alt} /><a
					class="foto-fallback"
					href="https://www.google.com/search?tbm=isch&q={quote(imagen.alt)}"
					target="_blank"
					rel="noopener"
				>
					🖼️<span>Ver imagen en Google</span>
				</a>
			</div>
			<figcaption>
				<Html html={imagen.pie} /> <span class="glink">(Imagen: Wikimedia Commons)</span>
			</figcaption>
		</figure>
	{/if}
	{#each leer as p, i (i)}<p><Html html={p} /></p>{/each}
	{#if recordar?.length}<ParaRecordar items={recordar} />{/if}
	<p>Leé también en el libro:</p>
	<Libros {libros} />
</section>
