<!-- «Leé también en el libro»: enlaces que abren cada PDF en la página citada (#page=N). Como libro_lista() de generar.py. -->
<script lang="ts">
	import { citar, seDescarga, tipoDeLibro, urlLibro, type Libro } from '#lib/libros.ts';

	let { libros }: { libros: { libro: Libro; desde: number; hasta: number }[] } = $props();
</script>

<ul class="descargas">
	{#each libros as { libro, desde, hasta }, i (i)}
		{@const cita = citar(libro, desde, hasta)}
		<li>
			<a href="{urlLibro(libro)}#page={cita.pagina}" target="_blank" rel="noopener">
				<b>{tipoDeLibro(libro.titulo)}</b> · {libro.titulo}<small>
					{cita.paginas} · {seDescarga(libro)
						? 'se descarga el PDF: buscá esa página'
						: 'se abre en esa página'}
				</small>
			</a>
		</li>
	{/each}
</ul>
